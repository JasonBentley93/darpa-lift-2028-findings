"""6 in static stand: 5 rotor designs, 5 x 5 = 25 top/bottom pairs.

Each design is built in both hands (CCW for the top position, CW for the bottom).
Model: coax_duct_model.py unchanged; s = 6/20.5, Mach scaling, hub 0.26 R (stand),
tip gap 0.75% R. Conventional designs are run with the rectangular-equivalent chord
of the tapered blade (same thrust-weighted solidity; planform moves thrust < 1%).
Run: python3 testplan_6in.py   -> prints the table, writes testplan_6in.csv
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


if __name__ == "__main__":
    main(float(sys.argv[1]) if len(sys.argv) > 1 else 1.225)
