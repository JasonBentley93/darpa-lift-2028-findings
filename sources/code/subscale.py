"""Sub-scale test-stand sizing for the ducted coaxial pod.

Uses coax_duct_model.py unchanged. Geometric scale s on duct diameter (R, chord,
tip gap and hub scale with it; all fractions unchanged). Operating points are
Mach-scaled: same disk loading and same tip speed as full size, so
thrust and power scale with s^2, rpm with 1/s, torque with s^3.
The model's Reynolds-dependent polar then shows what the low Re does.

Run: python3 subscale.py [--rank]
"""
import math, sys, json, itertools, time
import coax_duct_model as m

LBF = m.LBF
RPM = 60 / (2 * math.pi)
W_LOAD = 280 * LBF / 4          # 311.4 N per pod, full size
W_UNL = 55 * LBF / 4            # 61.2 N per pod, full size
P0 = 10000.0                    # W shaft per pod, full size
PRACTICAL = ("A", "top<bot", "top>bot", "top>bot")
BEST = ("A", "top<bot", "top<bot", "top>bot")


def base_at(s):
    b = dict(m.BASE)
    b["duct_inner_dia_in"] = m.BASE["duct_inner_dia_in"] * s
    return b


def Re75(rot, Om, v):
    r = 0.75 * rot.R
    W = math.hypot(Om * r, v)
    return m.RHO * W * rot.chord / m.MU


def point(s, case, target, mode):
    b = base_at(s)
    duct = m.build_duct(b)
    top, bot = m.build_rotors(*case, b)
    r = m.trim(top, bot, duct, target, mode)
    v = r["v_mean"]
    return dict(
        T_N=r["T"], T_lbf=r["T"] / LBF, P_W=r["P"],
        rpm_t=r["Om_t"] * RPM, rpm_b=r["Om_b"] * RPM,
        Q_t=r["Qt"], Q_b=r["Qb"], Pt_W=r["Om_t"] * r["Qt"], Pb_W=r["Om_b"] * r["Qb"],
        duct_share=r["Td"] / r["T"], k=r["k"],
        Re_t=Re75(top, r["Om_t"], v), Re_b=Re75(bot, r["Om_b"], v),
        tipM=max(r["Om_t"], r["Om_b"]) * top.R / m.A_SOUND,
        stall_t=r["stall_t"], stall_b=r["stall_b"],
        R_mm=top.R * 1000, hub_dia_mm=2 * top.hub * top.R * 1000,
        chord_t_mm=top.chord * 1000, chord_b_mm=bot.chord * 1000,
        FM_open=r["T"] ** 1.5 / (r["P"] * math.sqrt(2 * m.RHO * r["A_disk"])),
    )


def table(scales):
    out = {}
    for s in scales:
        rows = {}
        rows["P0"] = point(s, PRACTICAL, P0 * s * s, "P")
        rows["hover"] = point(s, PRACTICAL, W_LOAD * s * s, "T")
        rows["ctl13"] = point(s, PRACTICAL, 1.3 * W_LOAD * s * s, "T")
        rows["unl"] = point(s, PRACTICAL, W_UNL * s * s, "T")
        out[s] = rows
        h = rows["hover"]
        print(f"\n=== scale {s:.3f}: duct ID {20.5*s:.2f} in, R {h['R_mm']:.1f} mm, hub dia {h['hub_dia_mm']:.1f} mm,"
              f" chord top/bot {h['chord_t_mm']:.1f}/{h['chord_b_mm']:.1f} mm")
        for k, lab in (("P0", "10 kW-equiv"), ("hover", "loaded hover"), ("ctl13", "1.3x control"), ("unl", "unloaded hover")):
            r = rows[k]
            print(f"  {lab:15s} T={r['T_N']:7.1f} N ({r['T_lbf']:5.2f} lbf) P={r['P_W']:7.0f} W  rpm {r['rpm_t']:6.0f}/{r['rpm_b']:6.0f}"
                  f"  Q {r['Q_t']:.3f}/{r['Q_b']:.3f} N·m  Re75 {r['Re_t']/1e3:4.0f}k/{r['Re_b']/1e3:4.0f}k  M_tip {r['tipM']:.3f}"
                  f"  FMopen {r['FM_open']:.3f}  duct {r['duct_share']:.3f}  stall {r['stall_t']:.2f}/{r['stall_b']:.2f}")
    return out


def rank_check(scales):
    """27 conventional cases at the 10 kW-equivalent point: does the ranking survive scaling?"""
    cases = [("A", b, p, c) for b in m.REL for p in m.REL for c in m.REL]
    res = {}
    for s in scales:
        t0 = time.time()
        res[s] = {"-".join(c): point(s, c, P0 * s * s, "P")["T_N"] / (s * s) for c in cases}
        print(f"scale {s}: {time.time()-t0:.0f} s", file=sys.stderr)
    full = res[scales[0]]
    order_full = sorted(full, key=lambda k: -full[k])
    for s in scales:
        d = res[s]
        order = sorted(d, key=lambda k: -d[k])
        rk = {k: i for i, k in enumerate(order)}
        rf = {k: i for i, k in enumerate(order_full)}
        n = len(d)
        rho = 1 - 6 * sum((rk[k] - rf[k]) ** 2 for k in d) / (n * (n * n - 1))
        spread = (max(d.values()) - min(d.values())) / max(d.values())
        # ratio of each case to the practical pick, full vs scale
        pp = "-".join(PRACTICAL)
        dev = max(abs(d[k] / d[pp] - full[k] / full[pp]) for k in d)
        print(f"scale {s:.3f}: Spearman vs full {rho:.3f}; thrust spread {100*spread:.2f}%;"
              f" max change in thrust ratio to practical pick {100*dev:.2f} pts; thrust/full {d[pp]/full[pp]:.4f}")
    return res


if __name__ == "__main__":
    scales = [1.0, 0.6, 0.5, 0.4, 0.3]
    out = table(scales)
    json.dump({str(k): v for k, v in out.items()}, open("subscale.json", "w"), indent=1)
    if "--rank" in sys.argv:
        rank_check([1.0, 0.5, 0.4, 0.3])
