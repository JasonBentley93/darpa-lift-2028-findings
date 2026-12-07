"""Sub-scale test-stand motor check: requirement at scale s vs published motor data."""
import math, sys
import subscale as ss
s = float(sys.argv[1]) if len(sys.argv) > 1 else 0.561
FM_P = 1.314            # FM 0.80 power factor on model power (motor study)
pts = {"P0": "10 kW-equiv", "hover": "loaded hover 70 lbf-equiv", "ctl13": "1.3x control", "unl": "unloaded hover 13.75 lbf-equiv"}
print(f"scale {s}: duct ID {20.5*s:.2f} in")
req = {}
for k, lab in pts.items():
    tgt = {"P0": ss.P0 * s * s, "hover": ss.W_LOAD * s * s, "ctl13": 1.3 * ss.W_LOAD * s * s, "unl": ss.W_UNL * s * s}[k]
    r = ss.point(s, ss.PRACTICAL, tgt, "P" if k == "P0" else "T")
    Q, n = r["Q_t"], max(r["rpm_t"], r["rpm_b"])
    if k == "P0":
        lo = hi = (Q, n)
    else:   # FM 0.80 band: all torque (x1.314) or torque x1.20 at rpm x1.095
        lo, hi = (Q * 1.20, n * 1.095), (Q * FM_P, n)
    req[k] = dict(Qm=Q, nm=n, Qa=min(lo[0], hi[0]), Qb=max(lo[0], hi[0]), na=min(lo[1], hi[1]), nb=max(lo[1], hi[1]),
                  Pshaft=r["Pt_W"], Re=(r["Re_t"], r["Re_b"]), T=r["T_N"], hub=r["hub_dia_mm"], R=r["R_mm"])
    q = req[k]
    print(f"  {lab:30s} model {Q:.3f} N·m @ {n:5.0f} rpm, {r['Pt_W']:6.0f} W/rotor | FM0.80: {q['Qa']:.2f}-{q['Qb']:.2f} N·m @ {q['na']:5.0f}-{q['nb']:5.0f} rpm"
          f" | Re75 {r['Re_t']/1e3:.0f}k/{r['Re_b']/1e3:.0f}k | T/pod {r['T_N']:.1f} N")
print(f"  hub dia {req['hover']['hub']:.1f} mm, R {req['hover']['R']:.1f} mm")
# Motor candidates: (name, OD mm, max published torque N·m, rpm at that point, V, A, run note)
M = [("AT4130 KV300 @12S", 50, 2.171, 10572, 43.14, 72.26, "100% 10 min, 85 C surface"),
     ("AT4125 KV250 @12S", 50, 1.723, 8831, 43.58, 47.04, "100% 10 min, 96 C surface"),
     ("AT4130 KV230 @12S", 50, 2.101, 7891, 43.62, 55.63, "100% 10 min, 97 C surface"),
     ("C8030-160KV full size x s^3", 89.1 * s, 11.0 * s**3, 7032 / s, 48, 201, "Hobbywing max point, scaled")]
h = req["hover"]; c = req["ctl13"]
print("\nmotor                        fits hub   Qmax   headroom FM0.80 / model   speed factor   reaches 1.3x rpm?")
for name, od, Q, n, V, I, note in M:
    kf = n / (float(name.split("KV")[1].split()[0]) * V) if "KV" in name and "C8030" not in name else 0.916
    fit = f"{(h['hub']-od)/2:+.1f} mm"
    print(f"  {name:28s} {fit:9s} {Q:.2f}   {Q/h['Qb']:.2f}-{Q/h['Qa']:.2f} / {Q/h['Qm']:.2f}        {kf:.3f}         need {c['nb']:.0f} rpm; at 42 V full-load ≈ "
          + (f"{kf*float(name.split('KV')[1].split()[0])*42:.0f}" if "C8030" not in name else "n/a") + f"  [{note}]")
print(f"\nflight-motor torque cap to emulate: 11.0 x s^3 = {11.0*s**3:.2f} N·m;  Kt(AT4130 KV300, from 100% points) = {2.171/72.26:.4f} N·m/A")
