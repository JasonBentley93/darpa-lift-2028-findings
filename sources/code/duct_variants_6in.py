"""6 in static stand: duct variants (one factor at a time from the practical baseline).

coax_duct_model.py unchanged; rotor tip radius fixed at 75.63 mm (rotors are shared), hub 0.26 R,
Mach-scaled set points as in stand_6in.py. Pairs: A/B (practical pick), C/C, D/B, A/D, B/A, E/E.
Built duct set (Dec 6, DLC_6in_Nacelle.FCMacro): D0, L1, L3, X0, X2, G2. Design log section 13.
Run: python3 duct_variants_6in.py
"""
import math
import coax_duct_model as m
import subscale as ss
import testplan_6in as tp

S = 6.0 / 20.5
R_TIP = 6.0 * 0.0254 / 2 / 1.0075            # 75.63 mm, fixed by the printed rotors
RPM = 60 / (2 * math.pi)
DUCTS = {   # name: (lip r/D, sigma_exit, tip gap / R)
    "D0 baseline":        (0.07, 1.10, 0.0075),
    "L1 small lip 0.03D": (0.03, 1.10, 0.0075),
    "L3 large lip 0.13D": (0.13, 1.10, 0.0075),
    "X0 no diffuser":     (0.07, 1.00, 0.0075),
    "X2 diffuser 1.25":   (0.07, 1.25, 0.0075),
    "G2 tip gap 2% R":    (0.07, 1.10, 0.020),
    "X3 diffuser 1.35":   (0.07, 1.35, 0.0075),   # run Dec 6 but not built (11.6 deg half-angle over 60 mm)
}
PAIRS = [("A", "B"), ("C", "C"), ("D", "B"), ("A", "D"), ("B", "A"), ("E", "E")]


def run(duct_key, top, bot, rho=1.225):
    lip, sig, gap = DUCTS[duct_key]
    m.RHO = rho
    duct = m.Duct(sigma_exit=sig, diffuser_eff=0.85, lip_r_over_D=lip, friction_K=0.02, tip_gap_frac_R=gap)
    t, b = tp.rotor(top, R_TIP), tp.rotor(bot, R_TIP)
    W = ss.W_LOAD * S * S
    h = m.trim(t, b, duct, W, "T")
    p = m.trim(t, b, duct, ss.P0 * S * S, "P")
    return dict(P=h["P"], T0=p["T"], k=h["Om_b"] / h["Om_t"], duct=h["Td"] / h["T"], rpm=h["Om_t"] * RPM,
                Q=h["Qt"], stall=max(h["stall_t"], h["stall_b"]))


if __name__ == "__main__":
    base = {pr: run("D0 baseline", *pr) for pr in PAIRS}
    print("duct                 pair   hover P W  dP vs D0   T@858W N  dT vs D0   duct share  k     top rpm  Q N·m")
    for dk in DUCTS:
        for pr in PAIRS:
            r = run(dk, *pr) if dk != "D0 baseline" else base[pr]
            b0 = base[pr]
            print(f"{dk:20s} {pr[0]}/{pr[1]}   {r['P']:7.1f}   {100*(r['P']/b0['P']-1):+6.1f}%   {r['T0']:7.2f}  {100*(r['T0']/b0['T0']-1):+6.1f}%"
                  f"    {r['duct']:.3f}   {r['k']:.3f}  {r['rpm']:6.0f}  {r['Q']:.3f}")
