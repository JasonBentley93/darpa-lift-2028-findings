"""Motor requirement runs for the pod (uses coax_duct_model.py solver unchanged)."""
import math, json
import coax_duct_model as m

LBF = m.LBF
RPM = 60 / (2 * math.pi)
base = dict(m.BASE)
duct = m.build_duct(base)
W_load = 280 * LBF / 4      # 311.4 N per pod
W_unl = 55 * LBF / 4        # 61.2 N per pod

CASES = {
    "practical": ("A", "top<bot", "top>bot", "top>bot"),
    "best": ("A", "top<bot", "top<bot", "top>bot"),
}

def row(s, label):
    return dict(point=label, T_lbf=s["T"] / LBF, P_kW=s["P"] / 1000,
                rpm_t=s["Om_t"] * RPM, rpm_b=s["Om_b"] * RPM,
                Q_t=s["Qt"], Q_b=s["Qb"], P_t_kW=s["Om_t"] * s["Qt"] / 1000, P_b_kW=s["Om_b"] * s["Qb"] / 1000,
                stall_t=s["stall_t"], stall_b=s["stall_b"], swirl_W=s["swirl_loss"])

out = {}
for name, c in CASES.items():
    top, bot = m.build_rotors(*c, base)
    rows = [row(m.trim(top, bot, duct, 10000.0, "P"), "10 kW shaft")]
    for lab, T in (("loaded hover 70 lbf", W_load), ("1.3x control 91 lbf", 1.3 * W_load),
                   ("1.5x 105 lbf", 1.5 * W_load), ("unloaded hover 13.75 lbf", W_unl)):
        rows.append(row(m.trim(top, bot, duct, T, "T"), lab))
    out[name] = rows

# Torque-split sweep: unequal top/bottom torque at fixed 70 lbf (practical-pick geometry and best case)
split = {}
for name, c in CASES.items():
    top, bot = m.build_rotors(*c, base)
    res = []
    for k in (0.70, 0.80, 0.90, 1.00, 1.10, 1.20):
        s = m.run_at(top, bot, duct, k, W_load, "T", 470.0)
        r = row(s, f"k={k}")
        r["k"] = k
        r["Qb_over_Qt"] = s["Qb"] / s["Qt"]
        res.append(r)
    split[name] = res

# Hub size sweep (motor diameter = 2 * hub radius), practical pick, 70 lbf
hub = []
for hf in (0.20, 0.25, 0.29, 0.33):
    b2 = dict(base); b2["hub_frac_R"] = hf
    top, bot = m.build_rotors(*CASES["practical"], b2)
    s = m.trim(top, bot, duct, W_load, "T")
    R = top.R
    hub.append(dict(hub_frac=hf, hub_dia_mm=2 * hf * R * 1000, P_kW=s["P"] / 1000,
                    rpm_t=s["Om_t"] * RPM, Q_t=s["Qt"], stall_b=s["stall_b"]))

json.dump(dict(cases=out, split=split, hub=hub, R_mm=top.R * 1000), open("motor_req.json", "w"), indent=1)
for name, rows in out.items():
    print("\n==", name)
    for r in rows:
        print(f"{r['point']:26s} T={r['T_lbf']:6.1f} P={r['P_kW']:6.2f}  rpm {r['rpm_t']:5.0f}/{r['rpm_b']:5.0f}"
              f"  Q {r['Q_t']:5.2f}/{r['Q_b']:5.2f} N·m  P {r['P_t_kW']:.2f}/{r['P_b_kW']:.2f} kW  stall {r['stall_t']:.2f}/{r['stall_b']:.2f}")
for name, res in split.items():
    print("\n== torque split,", name)
    for r in res:
        print(f"k={r['k']:.2f} Qb/Qt={r['Qb_over_Qt']:.2f} P={r['P_kW']:.3f} kW rpm {r['rpm_t']:.0f}/{r['rpm_b']:.0f}"
              f" Q {r['Q_t']:.2f}/{r['Q_b']:.2f} stall_b {r['stall_b']:.2f} swirl {r['swirl_W']:.0f} W")
print("\n== hub sweep")
for h in hub:
    print(h)
