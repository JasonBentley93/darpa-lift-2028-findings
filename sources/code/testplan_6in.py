"""6 in static stand: 5 rotor designs, 5 x 5 = 25 top/bottom pairs.

Each design is built in both hands (CCW for the top position, CW for the bottom).
Model: coax_duct_model.py unchanged; s = 6/20.5, Mach scaling, hub 0.26 R (stand),
tip gap 0.75% R. Conventional designs are run with the rectangular-equivalent chord
of the tapered blade (same thrust-weighted solidity; planform moves thrust < 1%).
Run: python3 testplan_6in.py   -> prints the table, writes testplan_6in.csv
     python3 testplan_6in.py --runsheet [rho]   -> Dec 14 first test campaign (design log section 16): 23 runs with
     set points and expected results, writes testplan_6in_runsheet_rho<rho>.csv (needs duct_variants_6in.py)
"""
import csv, math, sys
import coax_duct_model as m
import subscale as ss

S = 6.0 / 20.5
RPM = 60 / (2 * math.pi)
HUB = 0.26
RPM_LIMIT = 21000          # 2807 1300KV near hover torque on 6S; VESC 150k ERPM / 7 pole pairs = 21,400
Q_MAX = 0.383              # N·m, 2807 1300KV estimate
FM_HI = 1.314              # FM 0.80 torque factor (upper end)

# name: (kind, blades or segments, chord/R, theta75 deg, note)
DESIGNS = {
    "A": ("conv", 4, 0.168, 25.5, "practical-pick top: 4 blades, 25.5 deg, chord 0.168 R"),
    "B": ("conv", 8, 0.112, 22.5, "practical-pick bottom: 8 blades, 22.5 deg, chord 0.112 R"),
    "C": ("conv", 6, 0.140, 24.0, "reference: 6 blades, 24.0 deg, chord 0.140 R (trade-study base)"),
    "D": ("conv", 4, 0.168, 28.5, "high pitch: design A + 3 deg (lower tip speed)"),
    "E": ("tor", 6, 0.140, 24.0, "toroidal: 3 closed loops (6 segments), 24.0 deg, chord 0.140 R"),
}
TOR = {"nom": m.TOROIDAL_NOMINAL, "opt": m.TOROIDAL_OPTIMISTIC, "pess": m.TOROIDAL_PESSIMISTIC}


def setup(rho=1.225):
    m.RHO = rho
    b = ss.base_at(S)
    b["hub_frac_R"] = HUB
    duct = m.build_duct(b)
    R = b["duct_inner_dia_in"] * 0.0254 / 2 / (1 + b["tip_gap_frac_R"])
    return b, duct, R


def rotor(key, R, tor="nom"):
    kind, B, c, th, _ = DESIGNS[key]
    return m.Rotor(R=R, B=B, chord=c * R, theta75_deg=th, hub=HUB, kind=kind, tor=dict(TOR[tor]))


def case(top, bot, rho=1.225, tor="nom"):
    b, duct, R = setup(rho)
    t, bo = rotor(top, R, tor), rotor(bot, R, tor)
    W = ss.W_LOAD * S * S * rho / 1.225          # same thrust coefficient at the same tip speed
    P0 = ss.P0 * S * S * rho / 1.225
    h = m.trim(t, bo, duct, W, "T")
    p = m.trim(t, bo, duct, P0, "P")
    fm = h["T"] ** 1.5 / (h["P"] * math.sqrt(2 * m.RHO * h["A_disk"]))
    n_t, n_b = h["Om_t"] * RPM, h["Om_b"] * RPM
    return dict(pair=f"{top}/{bot}", top=top, bottom=bot,
                rpm_top=n_t, rpm_bot=n_b, k=h["Om_b"] / h["Om_t"],
                Q_model=h["Qt"], Q_fm080=FM_HI * h["Qt"], P_hover_W=h["P"], FM_open=fm,
                duct_share=h["Td"] / h["T"], stall_top=h["stall_t"], stall_bot=h["stall_b"],
                T_at_P0_N=p["T"], rpm_max_fm080=1.095 * max(n_t, n_b),
                rpm_ok=1.095 * max(n_t, n_b) <= RPM_LIMIT, torque_ok=FM_HI * h["Qt"] <= Q_MAX)


def main(rho=1.225):
    rows = [case(t, b, rho) for t in DESIGNS for b in DESIGNS]
    ref = next(r for r in rows if r["pair"] == "A/B")
    for r in rows:
        r["dT_vs_AB_pct"] = 100 * (r["T_at_P0_N"] / ref["T_at_P0_N"] - 1)
        r["dP_vs_AB_pct"] = 100 * (r["P_hover_W"] / ref["P_hover_W"] - 1)
    # toroidal band for any pair containing E
    for r in rows:
        if "E" in (r["top"], r["bottom"]):
            for tag in ("opt", "pess"):
                x = case(r["top"], r["bottom"], rho, tag)
                r[f"dT_{tag}_pct"] = 100 * (x["T_at_P0_N"] / ref["T_at_P0_N"] - 1)
                r[f"ok_{tag}"] = x["rpm_ok"] and x["torque_ok"]
    print(f"rho {rho} kg/m^3; hover-equivalent thrust {ss.W_LOAD*S*S*rho/1.225:.1f} N; reference pair A/B")
    print("pair  rpm top/bot     k     Q model/FM0.8 N·m  P hov W  dT@P0   dP hov  duct  stall t/b  feasible   toroidal band dT")
    for r in rows:
        band = f"{r['dT_opt_pct']:+.1f} to {r['dT_pess_pct']:+.1f}%" if "dT_opt_pct" in r else ""
        ok = "yes" if r["rpm_ok"] and r["torque_ok"] else ("rpm" if not r["rpm_ok"] else "torque")
        print(f"{r['pair']:4s} {r['rpm_top']:6.0f}/{r['rpm_bot']:6.0f} {r['k']:5.2f}  {r['Q_model']:.3f}/{r['Q_fm080']:.3f}"
              f"       {r['P_hover_W']:5.0f}  {r['dT_vs_AB_pct']:+5.1f}%  {r['dP_vs_AB_pct']:+5.1f}%  {r['duct_share']:.2f}"
              f"  {r['stall_top']:.2f}/{r['stall_bot']:.2f}    {ok:6s}   {band}")
    out = f"testplan_6in_rho{rho:.3f}.csv"
    keys = sorted({k for r in rows for k in r}, key=lambda k: list(rows[0]).index(k) if k in rows[0] else 99)
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        for r in rows:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})
    print("->", out)


# ---------------------------------------------------------------------------------------------------------------------
# Dec 14, 2026: first test campaign (design log section 16, "Stand test plan"). 13 configurations in 23 runs, in place of
# all 6 ducts x 25 pairs (150 configurations, about 180 runs): most pair differences are within about +-1%, below what the
# model or the stand resolves. Run: python3 testplan_6in.py --runsheet [rho]  -> prints the run sheet and writes
# testplan_6in_runsheet_rho<rho>.csv
# Rotor sets: "v7" = PAHT-CF A_top_CCW and B_bottom_CW (0.4 mm nozzle, bead-limited trailing edge); "v6" = the ten PETG HF
# rotors (0.2 mm nozzle, 3.5% c trailing edge). Every rotor is sanded except the v7 pair in runs 2.1-2.2.
# Duct = core / lip / diffuser (core "base" or "G2"; lips D0, L1, L3; diffusers D0, X0, X2).
# Expectations: "model" = this BEMT model for pairs and ducts, or the v7 study's printed-surface model for finish and trailing
# edge; "CFD" = steady 3D CFD of the 6 in nacelle (design log section 13). Power changes are at equal thrust.
V7_STUDY = {  # rotor-level model, stand loaded hover, against the smooth design (v7 study, "Rotor level")
    "v6": dict(dP=1.8, dk=-0.005), "v7": dict(dP=0.2, dk=-0.003), "v7 unsanded": dict(dP=4.2, dk=-0.022)}
CFD_K = {"v6": 1.063, "v7": 1.045}           # rough balanced k from the 3D CFD (A/B on D0), design log section 13
DUCT_OF = {"D0": "D0 baseline", "L1": "L1 small lip 0.03D", "L3": "L3 large lip 0.13D", "X0": "X0 no diffuser",
           "X2": "X2 diffuser 1.25", "G2": "G2 tip gap 2% R"}
CFD_DUCT = {"L1": "+15.8%", "G2": "+4.4%"}   # CFD power at equal thrust against D0 (v4 rotors, Dec 7)
# (run, phase, top, bottom, rotor set, duct variant, k sweep, purpose)
CAMPAIGN = [
    ("1.1", "1 Reference and repeatability", "A", "B", "v6", "D0", True, "Reference pair for phase 4"),
    ("1.2", "1 Reference and repeatability", "A", "B", "v6", "D0", False, "Repeat, same mounting, after cool-down"),
    ("1.3", "1 Reference and repeatability", "A", "B", "v6", "D0", False, "Repeat, rotors removed and refitted"),
    ("2.1", "2 v7 checks", "A", "B", "v7 unsanded", "D0", True, "Printed surface, before sanding"),
    ("2.2", "2 v7 checks", "A", "B", "v7 unsanded", "D0", False, "Repeat"),
    ("2.3", "2 v7 checks", "A", "B", "v7", "D0", True, "Same pair sanded: finish (vs 2.1), balanced k, trailing edge (vs 1.x)"),
    ("2.4", "2 v7 checks", "A", "B", "v7", "D0", False, "Repeat"),
    ("2.5", "2 v7 checks", "A", "B", "v6", "D0", False, "Bracket: v6 reference"),
    ("3.1", "3 Ducts with the sanded v7 pair", "A", "B", "v7", "L1", False, "Small lip 0.03 D"),
    ("3.2", "3 Ducts with the sanded v7 pair", "A", "B", "v7", "L3", False, "Large lip 0.13 D"),
    ("3.3", "3 Ducts with the sanded v7 pair", "A", "B", "v7", "D0", False, "Bracket: D0 lip back on"),
    ("3.4", "3 Ducts with the sanded v7 pair", "A", "B", "v7", "X0", False, "Straight exit, sigma 1.00"),
    ("3.5", "3 Ducts with the sanded v7 pair", "A", "B", "v7", "X2", False, "Diffuser sigma 1.25"),
    ("3.6", "3 Ducts with the sanded v7 pair", "A", "B", "v7", "D0", False, "Bracket: D0 diffuser back on"),
    ("3.7", "3 Ducts with the sanded v7 pair", "A", "B", "v7", "G2", True, "Tip gap 2% R (motors moved to the G2 core)"),
    ("3.8", "3 Ducts with the sanded v7 pair", "A", "B", "v7", "D0", False, "Bracket: motors back in the base core"),
    ("4.1", "4 Rotor designs (v6, D0)", "B", "A", "v6", "D0", True, "Blade counts swapped between positions"),
    ("4.2", "4 Rotor designs (v6, D0)", "C", "C", "v6", "D0", True, "Equal 6-blade split"),
    ("4.3", "4 Rotor designs (v6, D0)", "D", "B", "v6", "D0", True, "High pitch on top"),
    ("4.4", "4 Rotor designs (v6, D0)", "A", "B", "v6", "D0", False, "Bracket: v6 reference"),
    ("4.5", "4 Rotor designs (v6, D0)", "A", "D", "v6", "D0", True, "High pitch at the bottom: stall check"),
    ("4.6", "4 Rotor designs (v6, D0)", "E", "E", "v6", "D0", True, "Toroidal pair"),
    ("4.7", "4 Rotor designs (v6, D0)", "A", "B", "v6", "D0", False, "Bracket: v6 reference"),
]


def stand_trims(top, bot, dkey, rho=1.225):
    """Model trims (torque balanced) at the three stand points for one pair in one duct variant."""
    import duct_variants_6in as dv
    lip, sig, gap = dv.DUCTS[DUCT_OF[dkey]]
    m.RHO = rho
    duct = m.Duct(sigma_exit=sig, diffuser_eff=0.85, lip_r_over_D=lip, friction_K=0.02, tip_gap_frac_R=gap)
    t, b = rotor(top, dv.R_TIP), rotor(bot, dv.R_TIP)
    f = rho / 1.225
    out = {}
    for tag, target, mode in (("unl", ss.W_UNL * S * S * f, "T"), ("hov", ss.W_LOAD * S * S * f, "T"),
                              ("10kW", ss.P0 * S * S * f, "P")):
        h = m.trim(t, b, duct, target, mode)
        out[tag] = dict(T=h["T"], P=h["P"], rpm_t=h["Om_t"] * RPM, rpm_b=h["Om_b"] * RPM, k=h["Om_b"] / h["Om_t"],
                        stall=max(h["stall_t"], h["stall_b"]), Q=h["Qt"])
    return out


def runsheet(rho=1.225):
    cache = {}
    get = lambda top, bot, d: cache.setdefault((top, bot, d), stand_trims(top, bot, d, rho))
    ref = get("A", "B", "D0")
    rows = []
    for run, phase, top, bot, rs, dk, sweep, purpose in CAMPAIGN:
        r = get(top, bot, dk)
        h = r["hov"]
        dP_model = 100 * (h["P"] / ref["hov"]["P"] - 1)
        exp_model, exp_cfd = "", ""
        if dk != "D0":
            exp_model = f"power {dP_model:+.1f}% vs D0"
            exp_cfd = f"power {CFD_DUCT[dk]} vs D0" if dk in CFD_DUCT else "not run"
        elif (top, bot) != ("A", "B"):
            exp_model = f"power {dP_model:+.1f}% vs v6 A/B; k {h['k']:.3f}; stalled span {100 * h['stall']:.0f}%"
        else:
            v = V7_STUDY[rs]
            k = ref["hov"]["k"] + v["dk"]
            if rs == "v7 unsanded":
                exp_model = f"power {v['dP'] - V7_STUDY['v7']['dP']:+.1f}% vs sanded (2.3); k {k:.3f}"
            elif rs == "v7":
                exp_model = f"k {k:.3f}; power {v['dP'] - V7_STUDY['v6']['dP']:+.1f}% vs v6 A/B"
                exp_cfd = f"k about {CFD_K['v7']:.3f}; power -3.5% vs v6 A/B"
            else:
                exp_model = f"k {k:.3f}"
                exp_cfd = f"k about {CFD_K['v6']:.3f}"
        rows.append(dict(run=run, phase=phase, pair=f"{top}/{bot}", top=f"{top}_top_CCW", bottom=f"{bot}_bottom_CW",
                         rotors=rs, core="G2" if dk == "G2" else "base", lip=dk if dk in ("L1", "L3") else "D0",
                         diffuser=dk if dk in ("X0", "X2") else "D0", k_sweep="+-10% at loaded hover" if sweep else "",
                         purpose=purpose,
                         unl_T_N=r["unl"]["T"], unl_rpm_top=r["unl"]["rpm_t"], unl_rpm_bot=r["unl"]["rpm_b"],
                         hov_T_N=h["T"], hov_rpm_top=h["rpm_t"], hov_rpm_bot=h["rpm_b"], hov_P_W=h["P"],
                         p10_P_W=r["10kW"]["P"], p10_rpm_top=r["10kW"]["rpm_t"], p10_rpm_bot=r["10kW"]["rpm_b"],
                         k_model=h["k"], expect_model=exp_model, expect_cfd=exp_cfd))
    print(f"rho {rho} kg/m^3. Points: unloaded-hover equivalent, loaded-hover equivalent (both thrust), 10 kW equivalent "
          f"(shaft power). rpm are the model's torque-balanced starting values; trim each point to zero net torque.")
    print("run  pair rotors       core/lip/diff  sweep  unl N  rpm t/b      hov N  rpm t/b      10kW W  rpm t/b       expect: model | CFD")
    for x in rows:
        print(f"{x['run']:4s} {x['pair']:4s} {x['rotors']:12s} {x['core']:4s}/{x['lip']}/{x['diffuser']}   "
              f"{'yes' if x['k_sweep'] else '   '}    {x['unl_T_N']:4.1f}  {x['unl_rpm_top']:5.0f}/{x['unl_rpm_bot']:5.0f}"
              f"  {x['hov_T_N']:4.1f}  {x['hov_rpm_top']:5.0f}/{x['hov_rpm_bot']:5.0f}  {x['p10_P_W']:5.0f}  "
              f"{x['p10_rpm_top']:5.0f}/{x['p10_rpm_bot']:5.0f}   {x['expect_model']} | {x['expect_cfd']}")
    out = f"testplan_6in_runsheet_rho{rho:.3f}.csv"
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        for x in rows:
            w.writerow({k: (round(v, 3) if isinstance(v, float) else v) for k, v in x.items()})
    print("->", out)
    return rows


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    rho = float(args[0]) if args else 1.225
    if "--runsheet" in sys.argv:
        runsheet(rho)
    else:
        main(rho)
