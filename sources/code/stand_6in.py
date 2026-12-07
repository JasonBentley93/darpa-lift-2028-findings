"""6 in sub-scale stand: requirement, hub size, tip-gap sensitivity, motor check.

Uses coax_duct_model.py and subscale.py unchanged. Mach scaling (same tip speed and
disk loading as full size): s = 6 / 20.5 = 0.2927.
Run: python3 stand_6in.py
"""
import math
import subscale as ss
import coax_duct_model as m

S = 6.0 / 20.5
RPM = 60 / (2 * math.pi)
FM_LO, FM_HI = 1.20, 1.314          # FM 0.80 band on model torque (motor study)


def run(hub=0.20, gap=0.0075, mode="T", tgt=None):
    b = ss.base_at(S)
    b["hub_frac_R"], b["tip_gap_frac_R"] = hub, gap
    duct = m.build_duct(b)
    top, bot = m.build_rotors(*ss.PRACTICAL, b)
    return m.trim(top, bot, duct, tgt, mode), top


POINTS = (("loaded hover", ss.W_LOAD), ("1.21x turn", 1.21 * ss.W_LOAD),
          ("1.3x control", 1.3 * ss.W_LOAD), ("unloaded hover", ss.W_UNL))

print(f"scale {S:.4f}: duct ID 6.00 in")
for hub in (0.20, 0.26):
    r0, top = run(hub, mode="P", tgt=ss.P0 * S * S)
    print(f"\nhub {hub:.2f} R = {2*hub*top.R*1000:.1f} mm, R = {top.R*1000:.1f} mm; "
          f"10 kW-equiv: {r0['Qt']:.3f} N·m @ {r0['Om_t']*RPM:.0f} rpm, {r0['T']:.1f} N per pod")
    for lab, T in POINTS:
        r, _ = run(hub, tgt=T * S * S)
        Q, n = r["Qt"], max(r["Om_t"], r["Om_b"]) * RPM
        print(f"  {lab:15s} model {Q:.3f} N·m @ {n:5.0f} rpm, {r['Om_t']*Q:4.0f} W/rotor, pod {r['P']:.0f} W"
              f" | FM 0.80: {FM_LO*Q:.3f}-{FM_HI*Q:.3f} N·m @ {n:5.0f}-{1.095*n:5.0f} rpm")

print("\ntip-gap sensitivity, hub 0.26 R, loaded-hover thrust:")
base = None
for g in (0.0075, 0.0132, 0.02, 0.03):
    r, top = run(0.26, g, tgt=ss.W_LOAD * S * S)
    base = base or r["P"]
    print(f"  gap {100*g:.2f}% R = {g*top.R*1000:.2f} mm: pod power {r['P']:.1f} W ({100*(r['P']/base-1):+.1f}%)")

# Motor check. Torque per amp = 0.92 x theory (ratio seen on C8030 and AT4130 data).
r, _ = run(0.26, tgt=ss.W_LOAD * S * S)
Qh = (FM_LO * r["Qt"], FM_HI * r["Qt"], r["Qt"])
print("\nmotor check (hub 0.26 R = 39.3 mm):")
for name, kv, i_max, od in (("Hobbywing XRotor 2807 1300KV, 6S", 1300, 56.7, 34.0),
                            ("T-Motor Velox V2306 V3 1750KV, 6S", 1750, 34.9, 27.9),
                            ("T-Motor F60 Pro V 1750KV, 6S", 1750, 40.5, 26.8)):
    kt = 0.92 * 60 / (2 * math.pi * kv)
    qmax = kt * i_max
    print(f"  {name:36s} OD {od} mm, Kt {kt:.5f} N·m/A, Qmax ≈ {qmax:.3f} N·m at {i_max} A;"
          f" headroom FM 0.80 {qmax/Qh[1]:.2f}-{qmax/Qh[0]:.2f}x, model {qmax/Qh[2]:.2f}x;"
          f" hover phase current {Qh[0]/kt:.0f}-{Qh[1]/kt:.0f} A")
print(f"  flight-motor cap to emulate: 11.0 x s^3 = {11.0*S**3:.3f} N·m")
