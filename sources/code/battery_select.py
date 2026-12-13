"""battery_select.py: lightest battery for the CD-1 circuit mission (Dec 13, 2026).

Run: python3 battery_select.py   (needs circuit_design.py in the same folder; writes battery_select.csv)

Mission and aircraft as in circuit_design.py (design log section 15): racetrack with 300 m straights,
turn radius 150-500 m at up to 15 deg of bank, both legs, 20% energy reserve, battery power
1.10 x loaded hover = 47.5 kW, rule-cap gross 280 lb. CD-1 wing 2.75 m2 unless stated.

Battery data at pack level, all on one basis (my assumptions, flagged):
  - power = rated current x NOMINAL cell voltage / cell mass x pack factor (voltage sag under load
    lowers every option by roughly 10%, so the ranking holds but absolute masses are optimistic);
  - pack factor 0.85 for packs built from bare cells (BMS, busbars, case); 0.80 for Amprius pouch cells
    (30 psi compression fixture); 1.0 for packs sold as packs (masses as listed).
  - energy = listed Wh/kg (at a low discharge rate) x pack factor.
Sizing: pack mass = max(47.5 kW / burst kW/kg, worst-radius energy with reserve / Wh/kg).
A burst rating is used only where its duration covers one hover block (about 20 s per takeoff
or landing block; about 32 s above 0.7 x hover per loaded leg in all); otherwise the continuous rating.
"""
import csv, math
import circuit_design as cd

PH = cd.P_MARGIN * cd.hover_power() / 1e3          # kW, 47.5
RADII = cd.RADII
SPEEDS = range(45, 90, 5)


def cell(e_cell, i_cont, i_pulse, v, m_g, pf):
    """pack Wh/kg, continuous kW/kg, pulse kW/kg from cell data"""
    return e_cell * pf, i_cont * v / m_g * pf, (i_pulse * v / m_g * pf if i_pulse else None)


B = []
def add(key, name, kind, avail, e, pc, pb, burst_ok, note):
    B.append(dict(key=key, name=name, kind=kind, avail=avail, e=e, pc=pc, pb=pb, burst_ok=burst_ok, note=note))

e, pc, pb = cell(267, 100, 150, 3.6, 70.0, 0.85)
add("rc50t", "Rincell RC50T 21700 (5.2 Ah, 70 g, tabless)", "Li-ion, Si-graphite", "shipping (Sep 2026)", e, pc, pb, False,
    "100 A continuous, 150 A pulse (duration not stated)")
e, pc, pb = cell(365, 102, 153, 3.45, 96.5, 0.80)
add("sa88", "Amprius SiCore SA88 pouch (10.2 Ah, 96.5 g)", "Li-ion, silicon anode", "in catalog (Q4 2026)", e, pc, pb, True,
    "102 A (10C) continuous, 153 A (15C) for up to 30 s; needs 30 psi compression")
e, pc, pb = cell(257, 60, None, 3.6, 70.0, 0.85)
add("p50b", "Molicel P50B 21700 (5.0 Ah, 70 g)", "Li-ion", "shipping", e, pc, pb, False,
    "60 A continuous to an 80 C cut-off; no pulse rating")
add("lipo", "Tattu 6S 22 Ah 25C LiPo (2.544 kg, 488 Wh)", "LiPo", "shipping", 488.4 / 2.544,
    25 * 488.4 / 2544, 50 * 488.4 / 2544, False, "25C continuous, 50C burst (duration not stated)")
add("liion6", "Generic high-power Li-ion (verified-findings assumption)", "Li-ion", "assumption", 210, 6.0, 6.0, True,
    "210 Wh/kg, 6 kW/kg; not tied to a product")
add("geb", "GEB-HL-24S40000-SS semi-solid (previous CD-1 pick)", "semi-solid", "shipping", 3552 / 15.2,
    600 * 88.8 / 15.2 / 1000, None, False, "15C continuous; 25C burst unconfirmed")
e, pc, pb = cell(340, 210, None, 3.6, 74.1, 0.85)
add("p70x", "Molicel P70X 21700 (7.0 Ah, about 74 g)", "Li-ion", "announced Jul 2026; no availability stated", e, pc, pb, False,
    "30C continuous; 900 W for 5 s; mass from 340 Wh/kg x 7 Ah x 3.6 V")


def p_use(b, pulse_if_unstated=False):
    if b["pb"] and (b["burst_ok"] or pulse_if_unstated):
        return b["pb"]
    return b["pc"]


_E = {}
def e_res(S, R):
    """least mission energy with reserve (kWh) on radius R, any cruise speed"""
    k = (S, R)
    if k not in _E:
        best = None
        for v in SPEEDS:
            ld, ud, lap, Vt = cd.mission(S, v * cd.MPH, R)
            E = (ld.E + ud.E) / 3.6e6 * cd.RESERVE
            best = E if best is None else min(best, E)
        _E[k] = best
    return _E[k]


def fixed(S):
    return cd.M_MOTORS + cd.M_ESC + cd.M_WIRING + cd.M_DUCTS + cd.M_REST_EXCL_WING + cd.WING_KG_PER_M2 * S


if __name__ == "__main__":
    print("Peak power for sizing: %.1f kW" % PH)
    Ew = max(e_res(2.75, R) for R in RADII)
    E250 = max(e_res(2.75, R) for R in RADII if R >= 250)
    print("CD-1 (2.75 m2) energy with reserve: worst radius %.2f kWh; radii >= 250 m %.2f kWh" % (Ew, E250))
    print()
    print("Battery options on one basis (pack level, nominal voltage):")
    rows = []
    for b in B:
        pu = p_use(b); pu2 = p_use(b, True)
        mp = PH / pu; mp2 = PH / pu2
        me = Ew / (b["e"] / 1e3); me250 = E250 / (b["e"] / 1e3)
        m = max(mp, me); m2 = max(mp2, me); m250 = max(mp, me250); m250b = max(mp2, me250)
        tot = (fixed(2.75) + m) / cd.LB
        rows.append(dict(b=b, mp=mp, me=me, m=m, m2=m2, m250=m250, m250b=m250b, tot=tot))
        print("  %-55s %5.0f Wh/kg  cont %.2f  pulse %s kW/kg | power %.1f kg, energy %.1f kg -> %.1f kg (%s) | "
              "if pulse counts %.1f kg | radius>=250: %.1f kg (%.1f if pulse counts) | aircraft %.1f lb"
              % (b["name"], b["e"], b["pc"], "%.2f" % b["pb"] if b["pb"] else "  -  ", mp, me, m,
                 "power" if mp >= me else "energy", m2, m250, m250b, tot))
    print()
    # lightest battery for every wing area, all radii
    print("Battery and aircraft by wing area, all radii 150-500 m (rated basis; RC50T and LiPo on continuous rating):")
    with open("battery_select.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["battery", "wing_m2", "E_res_worst_kWh", "battery_kg", "limit", "aircraft_lb", "battery_kg_if_pulse_counts", "aircraft_lb_if_pulse_counts"])
        for b in B:
            line = "  %-7s" % b["key"]
            for S in [1.5 + 0.25 * i for i in range(11)]:
                E = max(e_res(S, R) for R in RADII)
                mp = PH / p_use(b); mp2 = PH / p_use(b, True); me = E / (b["e"] / 1e3)
                m = max(mp, me); m2 = max(mp2, me)
                w.writerow([b["key"], S, round(E, 3), round(m, 2), "power" if mp >= me else "energy",
                            round((fixed(S) + m) / cd.LB, 1), round(m2, 2), round((fixed(S) + m2) / cd.LB, 1)])
                if S in (2.0, 2.75, 3.25, 3.75, 4.0):
                    line += "  S %.2f: %.1f kg / %.1f lb" % (S, m, (fixed(S) + m) / cd.LB)
            print(line)
    print()
    for S in (2.0, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75, 4.0):
        print("  wing %.2f m2: worst-radius energy with reserve %.2f kWh (150 m); span at AR 9 %.1f m; wing %.1f kg"
              % (S, max(e_res(S, R) for R in RADII), math.sqrt(9 * S), cd.WING_KG_PER_M2 * S))
    print()
    # SA88 pack build at 12S
    b = [x for x in B if x["key"] == "sa88"][0]
    m = max(PH / b["pb"], Ew / (b["e"] / 1e3))
    ncell = m * 0.80 / 0.0965
    p_par = math.ceil(ncell / 12)
    print("SA88 pack: %.1f kg -> %.0f cells at 0.80 pack factor; 12S%dP = %d cells, %.1f kg cells, %.1f kg pack, "
          "%.2f kWh nominal, %.1f kW at 15C, %.1f kW at 10C, current at 15C %.0f A"
          % (m, ncell, p_par, 12 * p_par, 12 * p_par * 0.0965, 12 * p_par * 0.0965 / 0.80,
             12 * p_par * 10.2 * 3.45 / 1e3, 12 * p_par * 153 * 3.45 / 1e3, 12 * p_par * 102 * 3.45 / 1e3, p_par * 153))
    b = [x for x in B if x["key"] == "rc50t"][0]
    for P_ in (14, 22, 25):
        print("RC50T 12S%dP: %d cells, %.1f kg pack, %.2f kWh, %.1f kW at 100 A, %.1f kW at 150 A"
              % (P_, 12 * P_, 12 * P_ * 0.070 / 0.85, 12 * P_ * 18.7 / 1e3, 12 * P_ * 100 * 3.6 / 1e3, 12 * P_ * 150 * 3.6 / 1e3))
    print()
    # Build at 12S with whole cells, then the smallest wing (0.25 m2 steps) whose worst radius fits the pack
    print("Packs built from whole cells at 12S (pack factor as above), and the wing each needs:")
    builds = [("sa88", 0.0965, 10.2 * 3.45, 153 * 3.45, 102 * 3.45, 0.80, "15C pulse <=30 s"),
              ("rc50t", 0.070, 18.7, 150 * 3.6, 100 * 3.6, 0.85, "150 A pulse, duration not stated")]
    for key, mc, wh, wp, wc, pf, basis in builds:
        for P_ in range(4, 30):
            n = 12 * P_; mass = n * mc / pf; kwh = n * wh / 1e3; kw_p = n * wp / 1e3; kw_c = n * wc / 1e3
            if kw_p >= PH:
                break
        for label, rset in (("all radii", RADII), ("radius >= 250 m", [R for R in RADII if R >= 250])):
            wing = None
            for S in [1.0 + 0.25 * i for i in range(13)]:
                if max(e_res(S, R) for R in rset) <= kwh:
                    wing = S; break
            print("  %-6s 12S%dP: %d cells, %.1f kg, %.2f kWh, %.1f kW (%s), %.1f kW continuous | %s: smallest wing %s -> aircraft %s"
                  % (key, P_, n, mass, kwh, kw_p, basis, kw_c, label, "%.2f m2" % wing if wing else "> 4.0 m2",
                     "%.1f lb" % ((fixed(wing) + mass) / cd.LB) if wing else "-"))
        # this build with the CD-1 wing
        print("         with the CD-1 wing (2.75 m2): aircraft %.1f lb; energy margin at the worst radius %.0f%%"
              % ((fixed(2.75) + mass) / cd.LB, 100 * (kwh / Ew - 1)))
