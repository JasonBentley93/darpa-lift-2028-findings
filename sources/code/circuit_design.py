"""circuit_design.py: mission, battery and mass model of the quad tilt-duct on a DLC-2 circuit course.

Dec 13, 2026. Run: python3 circuit_design.py   (writes circuit_design_sweep.csv)

Course as DARPA described it (Nov 2026): a closed-loop circuit, start and finish at the same place,
curvature for no more than about 15 deg of bank, 8 nm loaded + payload deposition + 2 nm unloaded.
Layout, radius and lap length are NOT published. Assumed here (my picks, flagged):
  - racetrack: two straights of 300 m and two semicircles of radius R; R = 150, 250, 365, 500 m;
    reference case R = 250 m;
  - coordinated turns at no more than 15 deg of bank, so the turn speed is min(V_cruise, sqrt(g R tan 15));
  - distance counted along the flight path; partial laps allowed;
  - the payload is deposited after a landing (hover down, release, take off again).

Kept from the design log and verified findings (no change to pods, rotors, nacelles, motors):
  ISA sea level; four 20.5 in ducted coaxial pods; FM 0.80 (open-rotor referenced) on induced power;
  cruise propulsive efficiency 0.65; drivetrain 0.88; wing AR 9, e 0.8, usable CL 1.1;
  drag areas: wing CD0 0.010 x S, fuselage and booms 0.025 m2, ducts 0.035 m2, faired payload 0.03 m2;
  gross 280 lb loaded (225 lb payload + 55 lb aircraft) and 55 lb unloaded (the rule cap, as in the log);
  battery sized for max(energy x 1.2 reserve, 1.10 x loaded hover power, simulated peak);
  fixed masses: 8 x C8030-160KV 8.92 kg, 8 ESCs 2.2 kg, wiring 1.0 kg, ducts + rotors (20.5 in) 6.4 kg,
  rest of aircraft 7.5 kg of which the wing is 3.2 kg at 2.0 m2 (1.6 kg/m2, scaled with area).
Mission segments per leg: 3 s hover pop, accelerate at 0.2 g to cruise speed, climb 150 ft (potential
energy / (0.65 x 0.88)), laps, decelerate at 0.2 g to hover, 15.5 s hover to land (unloaded: 22.5 s, so
45 s of unloaded hover in all, as in the verified findings). Speed changes before and after turns at 0.15 g.
Not modelled: tilt and transition dynamics, edgewise duct losses, wind, climb and descent drag, the
venue's limits (visual line of sight, the 250 ft ceiling, boundaries).
Units: SI inside; prints use the units shown.
"""
import math, csv

RHO = 1.225; G = 9.80665; LB = 0.45359237; MPH = 0.44704; FT = 0.3048; NM = 1852.0
D = 20.5 * 0.0254; A_POD = math.pi * D * D / 4; NPOD = 4
FM = 0.80; ETA_P = 0.65; ETA_D = 0.88
AR = 9.0; E = 0.8; CL_USE = 1.1
BANK = math.radians(15.0)
M_LOADED = 280 * LB; M_UNLOADED = 55 * LB
H_CRUISE = 150 * FT
STRAIGHT = 300.0          # m, each straight of the racetrack (assumed)
RADII = (150.0, 250.0, 365.0, 500.0)
R_REF = 250.0
RESERVE = 1.2; P_MARGIN = 1.10

# fixed masses, kg (design log section 10, verified findings mass budget)
M_MOTORS = 8.92; M_ESC = 2.2; M_WIRING = 1.0; M_DUCTS = 6.4
M_REST_EXCL_WING = 7.5 - 3.2; WING_KG_PER_M2 = 3.2 / 2.0

# Battery options, pack level. e = Wh/kg; p_cont, p_burst = kW/kg; t_burst = s (None = not limited/stated)
# Cell data are turned into pack data with PACK = 0.85 (my assumption: BMS, wiring, case), Amprius 0.80
# (30 psi compression fixture). Wh/kg at the rated low C-rate; usable energy at 10-15C is lower.
PACK = 0.85
BATT = [
    dict(key="liion", name="High-power Li-ion (current assumption)", chem="Li-ion, liquid electrolyte",
         e=210, p_cont=6.0, p_burst=6.0, t_burst=None, solid=False,
         src="verified findings mass budget: 210 Wh/kg, 6 kW/kg"),
    dict(key="geb", name="GEB-HL-24S40000-SS pack", chem="semi-solid",
         e=3552 / 15.2, p_cont=600 * 88.8 / 15.2 / 1000, p_burst=600 * 88.8 / 15.2 / 1000, t_burst=None, solid=True,
         src="GEB: 24S 40 Ah, 3,552 Wh, ~15.2 kg, 15C cont / 25C burst, 600 A peak (peak current used)"),
    dict(key="geb25", name="GEB-HL-24S40000-SS pack at its 25C burst rating", chem="semi-solid",
         e=3552 / 15.2, p_cont=600 * 88.8 / 15.2 / 1000, p_burst=25 * 3552 / 15.2 / 1000, t_burst=None, solid=True,
         src="GEB: 25C burst, duration not stated; the listed 600 A peak is only 15C, so unconfirmed"),
    dict(key="xingto", name="XINGTO 14S 36 Ah pack", chem="semi-solid",
         e=330, p_cont=330 * 10 / 1000, p_burst=330 * 10 / 1000, t_burst=None, solid=True,
         src="third-party article: 330 Wh/kg, 10C, 360 A peak"),
    dict(key="grepow", name="Grepow 10C cell GRP9067124 (13.7 Ah, 157 g)", chem="semi-solid",
         e=13.7 * 3.7 / 0.157 * PACK, p_cont=60 * 3.7 / 0.157 / 1000 * PACK,
         p_burst=10 * 13.7 * 3.7 / 0.157 / 1000 * PACK, t_burst=15, solid=True,
         src="Grepow: 3.7 V, 60 A cont, 10C peak <=15 s; pack factor 0.85"),
    dict(key="tattu", name="Tattu 380 Wh/kg 15 Ah 8S pack", chem="semi-solid",
         e=380, p_cont=45 * 29.6 / 1.4 / 1000, p_burst=90 * 29.6 / 1.4 / 1000, t_burst=15, solid=True,
         src="Tattu: 444 Wh, 1.40 kg, 45 A cont, 90 A <=15 s"),
    dict(key="amprius", name="Amprius SiCore SA88 (10.2 Ah) - silicon anode, not solid-state", chem="Li-ion, silicon anode",
         e=365 * 0.80, p_cont=102 * 3.45 / 0.0965 / 1000 * 0.80, p_burst=153 * 3.45 / 0.0965 / 1000 * 0.80,
         t_burst=30, solid=False, src="Amprius catalog: 96.5 g, 3.45 V, 102 A cont, 153 A <=30 s; pack factor 0.80"),
]
NO_RATE = [  # all-solid-state cells without a published discharge rate (cannot be power-sized)
    ("ProLogium Gen 3.5 all-solid-state, 185.4 Ah", "381 Wh/kg cell (TUV), mass production Sep 2026, automotive format"),
    ("Ganfeng 500 Wh/kg-class 10 Ah solid-state", "small-batch production 2026"),
    ("Enpower Sky Series (drones)", "403 Wh/kg"),
]


def f_area(S, loaded):
    return 0.010 * S + 0.025 + 0.035 + (0.03 if loaded else 0.0)


def power(m, S, V, a_long=0.0, R=None):
    """Electrical power (W) and total thrust / weight. Level flight at V (m/s), longitudinal accel a_long,
    coordinated turn of radius R (None = straight). The wing carries up to q S CL_USE of the needed lift
    n W; the ducts carry the rest plus drag and acceleration (same induced-power model as lane_energy.py)."""
    W = m * G; q = 0.5 * RHO * V * V
    n = math.sqrt(1 + (V * V / (G * R)) ** 2) if R else 1.0
    Lreq = n * W
    L = min(Lreq, q * S * CL_USE) if V > 0 else 0.0
    CL = L / (q * S) if q > 0 else 0.0
    Dg = q * (f_area(S, m > 100) + S * CL * CL / (math.pi * AR * E))
    Fx = Dg + m * a_long; Fz = Lreq - L
    T = math.hypot(Fx, Fz)
    if T < 1e-6:
        return 0.0, 0.0
    Tp = T / NPOD
    Vpar = V * Fx / T; Vperp = math.sqrt(max(V * V - Vpar * Vpar, 0.0))
    vi = math.sqrt(Tp / (2 * RHO * A_POD))
    for _ in range(80):
        vi = 0.5 * vi + 0.5 * Tp / (2 * RHO * A_POD * math.sqrt(Vperp ** 2 + (Vpar + vi) ** 2))
    P = NPOD * (Tp * max(Vpar, 0.0) / ETA_P + Tp * vi / FM) / ETA_D
    return P, T / W


class Trace:
    def __init__(self):
        self.t = 0.0; self.E = 0.0; self.pk = 0.0; self.tn = 0.0; self.trace = []; self.Tmax = 0.0

    def add(self, P, dt, tw=0.0):
        self.E += P * dt; self.t += dt; self.pk = max(self.pk, P); self.Tmax = max(self.Tmax, tw)
        self.trace.append((self.t, P))


def speed_change(tr, m, S, v0, v1, acc, R=None, dt=0.05):
    s = 1 if v1 > v0 else -1; v = v0; d = 0.0
    while (v1 - v) * s > 1e-9:
        P, tw = power(m, S, v, s * acc, R); tr.add(P, dt, tw); d += v * dt; v += s * acc * dt
    return d


def leg(m, S, dist, Vc, R, t_pop, t_land):
    """One mission leg. Returns (Trace, laps, cruise speed, turn speed)."""
    tr = Trace()
    P0, _ = power(m, S, 0.0); tr.add(P0, t_pop, 1.0)
    d = speed_change(tr, m, S, 0.0, Vc, 0.2 * G)
    tr.E += m * G * H_CRUISE / (ETA_P * ETA_D)              # climb to 150 ft
    Vt = min(Vc, math.sqrt(G * R * math.tan(BANK)))
    Vs = min(Vc, math.sqrt(Vt * Vt + 0.15 * G * STRAIGHT))  # peak speed a 300 m straight allows between turns
    lap = 2 * STRAIGHT + 2 * math.pi * R
    # per lap: two straights at Vc (with speed changes into and out of each turn), two half-turns at Vt
    d_chg = (Vs * Vs - Vt * Vt) / (2 * 0.15 * G)
    rem = dist - d - (Vc * Vc) / (2 * 0.2 * G)                # distance left after acceleration and final deceleration
    laps = rem / lap
    # one representative lap, scaled by laps
    lt = Trace()
    for _ in range(2):
        straight = max(STRAIGHT - 2 * d_chg, 0.0)
        if straight > 0:
            P, tw = power(m, S, Vs); lt.add(P, straight / Vs, tw)
        if Vs > Vt:
            speed_change(lt, m, S, Vs, Vt, 0.15 * G); speed_change(lt, m, S, Vt, Vs, 0.15 * G)
        P, tw = power(m, S, Vt, 0.0, R); lt.add(P, math.pi * R / Vt, tw)
    tr.E += lt.E * laps; tr.t += lt.t * laps; tr.pk = max(tr.pk, lt.pk); tr.Tmax = max(tr.Tmax, lt.Tmax)
    speed_change(tr, m, S, Vc, 0.0, 0.2 * G)
    tr.add(P0, t_land, 1.0)
    return tr, laps, lap, Vt


def mission(S, Vc, R):
    ld, lapsL, lap, Vt = leg(M_LOADED, S, 8 * NM, Vc, R, 3.0, 15.5)
    ud, lapsU, _, Vtu = leg(M_UNLOADED, S, 2 * NM, min(Vc, 65 * MPH), R, 22.5, 22.5)
    return ld, ud, lap, Vt


def hover_power():
    return power(M_LOADED, 2.0, 0.0)[0]


_CACHE = {}


def size(S, Vc, R, b):
    k = (S, round(Vc, 6), R)
    if k not in _CACHE:
        _CACHE[k] = mission(S, Vc, R)
    ld, ud, lap, Vt = _CACHE[k]
    E = (ld.E + ud.E) / 3.6e6                                 # kWh
    Preq = max(P_MARGIN * hover_power(), ld.pk) / 1e3        # kW
    m_e = E * RESERVE / (b["e"] / 1e3)
    m_p = Preq / b["p_burst"]
    m_b = max(m_e, m_p)
    wing = WING_KG_PER_M2 * S
    total = M_MOTORS + M_ESC + M_WIRING + M_DUCTS + M_REST_EXCL_WING + wing + m_b
    return dict(S=S, Vc=Vc / MPH, R=R, Vt=Vt / MPH, lap=lap, E=E, E_res=E * RESERVE, Preq=Preq,
                tL=ld.t / 60, tU=ud.t / 60, EL=ld.E / 3.6e6, EU=ud.E / 3.6e6, Tmax=ld.Tmax,
                m_e=m_e, m_p=m_p, m_b=m_b, limit="power" if m_p >= m_e else "energy",
                wing=wing, total_kg=total, total_lb=total / LB, ld=ld)


def _durations(tr, P):
    out = []; prev = 0.0
    for t, p in tr.trace:
        if p >= P:
            out.append(t - prev)
        prev = t
    return out


if __name__ == "__main__":
    Ph = hover_power()
    print("check: loaded hover 280 lb %.1f kW (log 43.2); unloaded hover 55 lb %.2f kW (log 3.8)"
          % (Ph / 1e3, power(M_UNLOADED, 2.0, 0.0)[0] / 1e3))
    print("check: 275 lb straight at 80 mph, 2.0 m2: %.2f kW (vf 8.1, lane_energy 8.3)" % (power(275 * LB, 2.0, 80 * MPH)[0] / 1e3))
    print("peak power for sizing: 1.10 x hover = %.1f kW" % (P_MARGIN * Ph / 1e3))
    print()
    print("Battery options (pack level):")
    for b in BATT:
        print("  %-62s %5.0f Wh/kg  cont %.2f kW/kg  burst %.2f kW/kg (%s)  -> %.1f kg for %.1f kW"
              % (b["name"], b["e"], b["p_cont"], b["p_burst"], "%d s" % b["t_burst"] if b["t_burst"] else "not limited",
                 P_MARGIN * Ph / 1e3 / b["p_burst"], P_MARGIN * Ph / 1e3))
    print()
    # sweep
    rows = []
    for R in RADII:
        for S in [1.0 + 0.25 * i for i in range(13)]:
            for v in range(45, 90, 5):
                for b in BATT:
                    r = size(S, v * MPH, R, b); r["batt"] = b["key"]; rows.append(r)
    with open("circuit_design_sweep.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["R_m", "wing_m2", "cruise_mph", "turn_mph", "battery", "E_kWh", "E_res_kWh", "P_kW",
                    "t_loaded_min", "t_unloaded_min", "battery_kg", "limit", "aircraft_lb"])
        for r in rows:
            w.writerow([r["R"], r["S"], r["Vc"], round(r["Vt"], 1), r["batt"], round(r["E"], 3), round(r["E_res"], 3),
                        round(r["Preq"], 1), round(r["tL"], 2), round(r["tU"], 2), round(r["m_b"], 2), r["limit"],
                        round(r["total_lb"], 1)])
    # best design per radius and battery: lightest aircraft; ties broken by shorter loaded time
    print("Lightest aircraft per turn radius and battery (wing 1.0-4.0 m2, cruise 45-85 mph):")
    best = {}
    for R in RADII:
        for b in BATT:
            cand = [r for r in rows if r["R"] == R and r["batt"] == b["key"]]
            r = min(cand, key=lambda r: (round(r["total_lb"], 1), r["tL"]))
            best[(R, b["key"])] = r
            print("  R %3.0f m  %-8s wing %.2f m2  cruise %2.0f mph turn %4.1f mph  E %.2f kWh (%.2f w/ reserve)  "
                  "P %.1f kW  batt %.1f kg (%s; energy-sized %.1f)  aircraft %.1f lb  loaded %.1f min"
                  % (R, b["key"], r["S"], r["Vc"], r["Vt"], r["E"], r["E_res"], r["Preq"], r["m_b"], r["limit"],
                     r["m_e"], r["total_lb"], r["tL"]))
    print()
    # reference design detail
    print("Reference circuit R = %.0f m, straights %.0f m:" % (R_REF, STRAIGHT))
    for key in ("liion", "geb", "amprius"):
        r = best[(R_REF, key)]
        ld = r["ld"]
        b = [x for x in BATT if x["key"] == key][0]
        P_cont_pack = b["p_cont"] * r["m_b"] * 1e3
        tac = sum(_durations(ld, P_cont_pack))
        t70 = sum(_durations(ld, 0.7 * Ph))
        print("  %s: wing %.2f m2, cruise %.0f mph, turns %.1f mph; loaded %.2f kWh in %.1f min, unloaded %.2f kWh in %.1f min; "
              "peak %.1f kW; max thrust/weight %.3f; time above pack continuous rating %.0f s; time above 0.7 x hover power %.0f s"
              % (key, r["S"], r["Vc"], r["Vt"], r["EL"], r["tL"], r["EU"], r["tU"], ld.pk / 1e3, r["Tmax"], tac, t70))
    print()
    # wing and speed sensitivity at the reference radius, GEB semi-solid pack
    print("Reference radius, wing x cruise speed: loaded-leg energy kWh / aircraft lb (semi-solid GEB pack)")
    for S in (1.5, 2.0, 2.5, 3.0):
        line = "  S %.1f m2:" % S
        for v in (55, 65, 75, 85):
            r = size(S, v * MPH, R_REF, BATT[1]); line += "  %d mph %.2f / %.1f" % (v, r["EL"], r["total_lb"])
        print(line)
    print()
    # Design rule: one aircraft for every assumed radius. For each battery and wing area, the pack must give
    # 1.10 x hover power and hold the mission energy x 1.2 at the worst radius (cruise speed chosen per radius
    # for least energy). Lightest aircraft wins; equal mass -> larger wing (less energy, more margin).
    print("Design for all assumed radii (150-500 m): lightest aircraft per battery (wing 1.0-4.0 m2)")
    design = {}
    if True:
        for b in BATT:
            cands = []
            for S in [1.0 + 0.25 * i for i in range(13)]:
                worst = max(((min(size(S, v * MPH, R, b)["E_res"] for v in range(45, 90, 5)), R) for R in RADII))
                m_e = worst[0] / (b["e"] / 1e3); m_p = P_MARGIN * Ph / 1e3 / b["p_burst"]
                m_b = max(m_e, m_p)
                tot = M_MOTORS + M_ESC + M_WIRING + M_DUCTS + M_REST_EXCL_WING + WING_KG_PER_M2 * S + m_b
                cands.append((round(tot / LB, 1), -S, S, m_b, "power" if m_p >= m_e else "energy", worst))
            c = min(cands)
            design[b["key"]] = dict(S=c[2], m_b=c[3], limit=c[4], lb=c[0], worstR=c[5][1], Ew=c[5][0])
            print("  %-8s wing %.2f m2  battery %.1f kg (%s-limited)  aircraft %.1f lb  worst radius %.0f m needs %.2f kWh with reserve"
                  % (b["key"], c[2], c[3], c[4], c[0], c[5][1], c[5][0]))
    print()
    print("Chosen design per battery, flown on each radius (cruise speed for least energy):")
    for key in ("liion", "geb", "geb25", "amprius"):
        d = design[key]; b = [x for x in BATT if x["key"] == key][0]
        for R in RADII:
            r = min((size(d["S"], v * MPH, R, b) for v in range(45, 90, 5)), key=lambda r: r["E"])
            ld = r["ld"]
            t70 = sum(_durations(ld, 0.7 * Ph))
            print("  %-8s wing %.2f  R %3.0f m: cruise %2.0f mph, turns %4.1f mph, loaded %.2f kWh %.1f min, unloaded %.2f kWh %.1f min, "
                  "total %.2f kWh (%.2f w/ reserve), peak %.1f kW, max T/W %.3f, %.0f s above 0.7 x hover"
                  % (key, d["S"], R, r["Vc"], r["Vt"], r["EL"], r["tL"], r["EU"], r["tU"], r["E"], r["E_res"], ld.pk / 1e3, r["Tmax"], t70))
    print()
    # Fixed design points: same pods, rotors, nacelles, motors; battery sized to cover every assumed radius.
    DP = [("B", "Li-ion 210 Wh/kg (current assumption), wing 2.0 m2", "liion", 2.0),
          ("B2", "Li-ion 210 Wh/kg (current assumption), wing 2.75 m2", "liion", 2.75),
          ("D2", "semi-solid 15C pack, wing 1.5 m2", "geb", 1.5),
          ("C", "semi-solid 15C pack, wing 2.0 m2 (unchanged)", "geb", 2.0),
          ("D", "semi-solid 15C pack, wing 2.75 m2", "geb", 2.75),
          ("E", "semi-solid pack at a 25C burst (unconfirmed), wing 2.0 m2", "geb25", 2.0),
          ("F", "semi-solid pack at a 25C burst (unconfirmed), wing 2.75 m2", "geb25", 2.75),
          ("G", "Amprius SA88 silicon-anode (not solid-state), wing 2.0 m2", "amprius", 2.0)]
    print("Design points (battery covers R = 150-500 m with 20% reserve; cruise speed per radius for least energy):")
    with open("circuit_design_points.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["point", "battery", "wing_m2", "R_m", "cruise_mph", "turn_mph", "E_loaded_kWh", "E_unloaded_kWh",
                    "E_total_kWh", "E_res_kWh", "t_loaded_min", "t_unloaded_min", "battery_kg", "limit", "aircraft_lb", "pack_kWh"])
        for pid, label, key, S in DP:
            b = [x for x in BATT if x["key"] == key][0]
            per = {R: min((size(S, v * MPH, R, b) for v in range(45, 90, 5)), key=lambda r: r["E"]) for R in RADII}
            m_e = max(per[R]["E_res"] for R in RADII) / (b["e"] / 1e3)
            m_e250 = max(per[R]["E_res"] for R in RADII if R >= 250) / (b["e"] / 1e3)
            m_p = P_MARGIN * Ph / 1e3 / b["p_burst"]
            m_b = max(m_e, m_p); m_b250 = max(m_e250, m_p)
            fixed = M_MOTORS + M_ESC + M_WIRING + M_DUCTS + M_REST_EXCL_WING + WING_KG_PER_M2 * S
            tot = (fixed + m_b) / LB; tot250 = (fixed + m_b250) / LB
            print("  %s %-62s battery %.1f kg (%s-limited), %.2f kWh; aircraft %.1f lb  [if R >= 250 m: battery %.1f kg, %.1f lb]"
                  % (pid, label, m_b, "power" if m_p >= m_e else "energy", m_b * b["e"] / 1e3, tot, m_b250, tot250))
            for R in RADII:
                r = per[R]
                print("      R %3.0f m: cruise %2.0f mph turns %4.1f mph; loaded %.2f kWh %.1f min, unloaded %.2f kWh %.1f min; %.2f kWh with reserve"
                      % (R, r["Vc"], r["Vt"], r["EL"], r["tL"], r["EU"], r["tU"], r["E_res"]))
                w.writerow([pid, key, S, R, r["Vc"], round(r["Vt"], 1), round(r["EL"], 3), round(r["EU"], 3), round(r["E"], 3),
                            round(r["E_res"], 3), round(r["tL"], 2), round(r["tU"], 2), round(m_b, 2),
                            "power" if m_p >= m_e else "energy", round(tot, 1), round(m_b * b["e"] / 1e3, 2)])
    print("  fixed masses: motors %.2f + ESCs %.1f + wiring %.1f + ducts/rotors %.1f + rest excl. wing %.1f kg; wing %.1f kg/m2"
          % (M_MOTORS, M_ESC, M_WIRING, M_DUCTS, M_REST_EXCL_WING, WING_KG_PER_M2))
    print()
    # pack current at 12S
    for V in (44.4, 40.0):
        print("pack current for %.1f kW at %.1f V: %.0f A total, %.0f A per motor" % (P_MARGIN * Ph / 1e3, V, P_MARGIN * Ph / V, P_MARGIN * Ph / V / 8))
    print()
    # gross-weight check: the log sizes at the 280 lb rule-cap gross; at an estimated aircraft weight above 55 lb
    for ac in (74.6, 89.9):
        k = (225 + ac) / 280
        print("at %.1f lb aircraft: gross %.1f lb (x%.3f), thrust %.1f lbf per pod, hover %.1f kW electrical, hover torque x%.3f -> %.1f-%.1f N.m against 11.0 N.m"
              % (ac, 225 + ac, k, 70 * k, Ph * k ** 1.5 / 1e3, k, 9.5 * k, 10.4 * k))
    print()
    print("Lane course for comparison (lane_energy.py, Dec 2): 8.1 kWh, 9.7 kWh with reserve; battery per option:")
    for b in BATT:
        print("  %-10s energy-sized %.1f kg, power-sized %.1f kg" % (b["key"], 9.7 / (b["e"] / 1e3), P_MARGIN * Ph / 1e3 / b["p_burst"]))
    print("All-solid-state cells without a published discharge rate (cannot be power-sized):")
    for n, s in NO_RATE:
        print("  %s: %s" % (n, s))
