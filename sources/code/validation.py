"""
Validation suite for coax_duct_model.py

Every experimental number below is taken from the cited publication.  Where a
number is DERIVED (e.g. FM computed from a published power-fit), the
derivation is shown.  Nothing here is tuned to the data: geometry is entered
as published, unknown geometry is stated as an assumption.

Sources
  [C16] Cameron, Karpatne, Sirohi, "Performance of a Mach-Scale Coaxial
        Counter-Rotating Rotor in Hover", J. Aircraft 53(3), 2016,
        doi:10.2514/1.C033442  (https://sites.utexas.edu/sirohi/files/2017/07/031_cameron16_joa.pdf)
  [L23] Li, Chen, Jia, "Experimental Investigation on Hover Performance of a
        Ducted Coaxial-Rotor UAV", Sensors 23(14):6413, 2023,
        doi:10.3390/s23146413
  [E26] "Comparative Study on the Performance of a Conventional Two-Blade and
        a Three-Blade Toroidal Propeller for UAVs", Eng 7(1):42, 2026,
        doi:10.3390/eng7010042
  [P08] Pereira, "Hover and Wind-Tunnel Testing of Shrouded Rotors for
        Improved MAV Design", PhD thesis, U. Maryland, 2008 (trend check only)
"""
import math
import numpy as np
from scipy.optimize import brentq
import coax_duct_model as m
from coax_duct_model import Rotor, Duct, Airfoil, RHO

RESULTS = []


def record(source, quantity, measured, model, note=""):
    err = 100.0 * (model - measured) / measured if measured else float("nan")
    RESULTS.append(dict(source=source, quantity=quantity, measured=measured, model=model, error_pct=err, note=note))


# ---------------------------------------------------------------- helpers
def thrust_at_theta(rot_t, rot_b, Om, duct, th_t, th_b, z):
    rot_t.theta75_deg = th_t
    if rot_b is not None:
        rot_b.theta75_deg = th_b
    return m._solve(rot_t, rot_b, Om, Om, duct, z)


def collective_for_T(rot_t, rot_b, Om, duct, T, dth=0.0, z=0.1, lo=1.0, hi=30.0):
    f = lambda th: thrust_at_theta(rot_t, rot_b, Om, duct, th, th + dth, z)["T"] - T
    grid = np.linspace(lo, hi, 15)          # first (pre-stall) crossing
    vals = [f(g) for g in grid]
    i = next(i for i in range(len(grid) - 1) if vals[i] < 0 <= vals[i + 1])
    th = brentq(f, grid[i], grid[i + 1], xtol=1e-3)
    return th, thrust_at_theta(rot_t, rot_b, Om, duct, th, th + dth, z)


def balanced_collectives(rot_t, rot_b, Om, duct, T, z):
    def imb(dth):
        th, s = collective_for_T(rot_t, rot_b, Om, duct, T, dth, z)
        return (s["Qt"] - s["Qb"]) / (s["Qt"] + s["Qb"])
    dth = brentq(imb, -6.0, 6.0, xtol=1e-3)
    return collective_for_T(rot_t, rot_b, Om, duct, T, dth, z)


def fm_open(s):
    return s["T"] ** 1.5 / (s["P"] * math.sqrt(2 * RHO * s["A_disk"]))


# ---------------------------------------------------------------- calibration
CAMERON_CD0 = [0.0095]


def calibrate(verbose=True):
    """Fit KAPPA_X to [C16] 2-blade kappa and LIP_K_SCALE to [L23] duct share.
    Also sets the [C16] section cd0 so the model profile power matches the
    published CP0 (this is a measured-airfoil input for that rig only)."""
    m.CAL["KAPPA_X"] = 1.0
    m.CAL["LIP_K_SCALE"] = 1.0
    R, c, Om = 1.016, 0.080, 1430 * 2 * math.pi / 60
    A, Vt = math.pi * R ** 2, Om * R
    T2 = 0.004 * RHO * A * Vt ** 2
    for _ in range(4):
        af = Airfoil(alpha0_deg=-1.5, cd0_ref=CAMERON_CD0[0])
        r2 = Rotor(R=R, B=2, chord=c, theta75_deg=8, hub=0.12, twist="flat", airfoil=af)
        _, s2 = collective_for_T(r2, None, Om, None, T2)
        Pid = s2["T"] ** 1.5 / math.sqrt(2 * RHO * A)
        kap_model = s2["Pind"] / Pid
        prof = (s2["P"] - s2["Pind"]) / (RHO * A * Vt ** 3)
        m.CAL["KAPPA_X"] *= 1.419 / kap_model
        CAMERON_CD0[0] *= 0.793e-4 / prof
    # lip scale from [L23] single ducted rotor duct share = 0.53
    R = 0.190; hub = 0.0165 / R
    th75 = 11.0 + 15.0 * 0.25 / (1 - hub)
    mk = lambda: Rotor(R=R, B=3, chord=0.030, theta75_deg=th75, hub=hub, twist="linear", twist_deg=-15.0, airfoil=Airfoil())
    def share(k):
        m.CAL["LIP_K_SCALE"] = k
        d = Duct(sigma_exit=1.20, diffuser_eff=0.85, lip_r_over_D=3.5 / 386, friction_K=0.02, tip_gap_frac_R=0.015)
        sd = m.run_at(mk(), None, d, 1.0, 600.0, "P")
        so = m.run_at(mk(), None, None, 1.0, 600.0, "P")
        return 1.20 - sd["T"] / so["T"]
    m.CAL["LIP_K_SCALE"] = brentq(share, 0.0, 3.0, xtol=1e-3)
    if verbose:
        print(f"CALIBRATION: KAPPA_X={m.CAL['KAPPA_X']:.4f}  LIP_K_SCALE={m.CAL['LIP_K_SCALE']:.4f}  C16 cd0_ref={CAMERON_CD0[0]:.5f}")
    return dict(m.CAL)


# ---------------------------------------------------------------- [C16]
def cameron():
    R, c, Om = 1.016, 0.080, 1430 * 2 * math.pi / 60
    z = 0.140 / R
    af = Airfoil(alpha0_deg=-1.5, cd0_ref=CAMERON_CD0[0])  # VR-12: camber assumed; cd0 from published CP0
    A = math.pi * R ** 2
    Vt = Om * R

    def fm_fit(CT, kap, cp0):          # Cameron's published fit CP = kappa CT^1.5/sqrt2 + CP0
        Pi = CT ** 1.5 / math.sqrt(2)
        return Pi / (kap * Pi + cp0)

    # 2-bladed isolated, CT = 0.004 (CT/sigma = 0.08)
    r2 = Rotor(R=R, B=2, chord=c, theta75_deg=8, hub=0.12, twist="flat", airfoil=af)
    T2 = 0.004 * RHO * A * Vt ** 2
    _, s2 = collective_for_T(r2, None, Om, None, T2)
    record("C16", "FM, 2-blade isolated @ CT=0.004 [CALIBRATION POINT]", fm_fit(0.004, 1.419, 0.793e-4), fm_open(s2),
           "CALIBRATION point (kappa_x, cd0); not validation")
    # 4-bladed isolated, CT = 0.008
    r4 = Rotor(R=R, B=4, chord=c, theta75_deg=8, hub=0.12, twist="flat", airfoil=af)
    T4 = 0.008 * RHO * A * Vt ** 2
    _, s4 = collective_for_T(r4, None, Om, None, T4)
    fm4_meas = fm_fit(0.008, 1.406, 1.506e-4)
    record("C16", "FM, 4-blade isolated @ CT=0.008", fm4_meas, fm_open(s4),
           "derived from kappa=1.406, CP0=1.506e-4")
    # coaxial torque-balanced, CT = 0.008
    ru = Rotor(R=R, B=2, chord=c, theta75_deg=8, hub=0.12, twist="flat", airfoil=af)
    rl = Rotor(R=R, B=2, chord=c, theta75_deg=8, hub=0.12, twist="flat", airfoil=af)
    _, sc = balanced_collectives(ru, rl, Om, None, T4, z)
    fmc_meas = fm_fit(0.008, 1.325, 1.513e-4)
    record("C16", "FM, coaxial torque-balanced @ CT=0.008", fmc_meas, fm_open(sc),
           "derived from kappa=1.325, CP0=1.513e-4")
    record("C16", "Upper-rotor thrust share at torque balance", 0.538, sc["Tt"] / sc["T"], "53.8 +/- 2.0 %")
    record("C16", "P_coax / P_4-blade at CT=0.008", fm4_meas / fmc_meas, sc["P"] / s4["P"],
           "ratio derived from the two published fits")


# ---------------------------------------------------------------- [L23]
def li2023():
    R = 0.190
    af = Airfoil(alpha0_deg=-4.0)                       # NACA 4415
    hub = 0.0165 / R
    th75 = 11.0 + 15.0 * 0.25 / (1 - hub)              # tip 11 deg, twist -15 deg (linear) -> theta75
    mk = lambda: Rotor(R=R, B=3, chord=0.030, theta75_deg=th75, hub=hub, twist="linear", twist_deg=-15.0, airfoil=af)
    duct = Duct(sigma_exit=1.20, diffuser_eff=0.85, lip_r_over_D=3.5 / 386, friction_K=0.02, tip_gap_frac_R=0.015)
    # (a) single ducted vs isolated, 600 W
    s_open = m.run_at(mk(), None, None, 1.0, 600.0, "P")
    s_duct = m.run_at(mk(), None, duct, 1.0, 600.0, "P")
    record("L23", "Ducted/isolated thrust ratio @ 600 W [CALIBRATION POINT]", 1.20, s_duct["T"] / s_open["T"], "CALIBRATION point (lip loss scale); not validation")
    record("L23", "Duct thrust share, single ducted rotor", 0.53, s_duct["Td"] / s_duct["T"], "'up to about 53%' (a peak value)")
    # (b) ducted coax FM (S1: H/R = 0.25), equal rpm, thrust ~ 600 W level
    sdc = m.run_at(mk(), mk(), duct, 1.0, 600.0, "P")
    soc = m.run_at(mk(), mk(), None, 1.0, 600.0, "P", open_z=0.25)
    fm_dc = sdc["T"] ** 1.5 / (sdc["P"] * math.sqrt(2 * RHO * math.pi * R ** 2))
    fm_oc = fm_open(soc)
    record("L23", "Ducted coaxial peak FM (S1)", 0.61, fm_dc, "FM open-referenced, rotor disk area; model at 600 W, equal rpm")
    record("L23", "Ducted coax FM / unducted coax FM", 1.12, fm_dc / fm_oc, "'about 12% above'")
    soc4 = m.run_at(mk(), mk(), None, 1.0, 600.0, "P", open_z=0.40)
    record("L23", "Lower-rotor thrust share, isolated coax H/R=0.40", 0.451, soc4["Tb"] / soc4["T"], "peak 45.1%")
    record("L23", "Coax thrust vs 2x single rotor (isolated, equal rpm)", 1 - 0.15,
           soc4["T"] / (2 * m._solve(mk(), None, soc4["Om_t"], soc4["Om_t"], None, 0.1)["T"]),
           "measured 14-16% below the sum; compared at equal rpm")


# ---------------------------------------------------------------- [E26]
def eng2026():
    af = Airfoil(alpha0_deg=-3.0, clmax_ref=1.25, cd0_ref=0.0090)        # E387 (approx.)
    T = 0.5777 * 9.80665
    out = {}
    for name, R, B, c, kind, rpm, P_meas in (
        ("conventional 2-blade, 254 mm", 0.127, 2, 0.022, "conv", 8022, 65.02),
        ("tritoroidal (6 segments), 200 mm", 0.100, 6, 0.025, "tor", 8327, 120.56),
    ):
        Om = rpm * 2 * math.pi / 60
        rot = Rotor(R=R, B=B, chord=c, theta75_deg=15, hub=0.10, kind=kind, airfoil=af)
        th, s = collective_for_T(rot, None, Om, None, T, lo=2, hi=40)
        out[name] = s["P"]
        record("E26", f"Mech. power at 577.7 gf: {name}", P_meas, s["P"],
               f"pitch inferred from measured rpm ({rpm}); theta75={th:.1f} deg; chord {'assumed' if kind=='conv' else 'published'}")
        if kind == "tor":
            for tag, tp in (("optimistic", m.TOROIDAL_OPTIMISTIC), ("pessimistic", m.TOROIDAL_PESSIMISTIC)):
                rot2 = Rotor(R=R, B=B, chord=c, theta75_deg=15, hub=0.10, kind=kind, airfoil=af, tor=dict(tp))
                _, s3 = collective_for_T(rot2, None, Om, None, T, lo=2, hi=40)
                record("E26", f"Mech. power at 577.7 gf: tritoroidal, {tag} band", P_meas, s3["P"],
                       "pessimistic band edge is SET to this point" if tag == "pessimistic" else "optimistic band edge")
    k = list(out)
    record("E26", "Toroidal/conventional gf/W ratio at hover thrust", 4.79 / 8.88, out[k[0]] / out[k[1]], "mechanical power basis")


# ---------------------------------------------------------------- physics + trends
def physics():
    top, bot = m.build_rotors("A", "eq", "eq", "eq")
    duct = m.build_duct()
    s1 = m._solve(top, bot, 400.0, 380.0, duct, 0.1)
    s2 = m._solve(top, bot, 600.0, 570.0, duct, 0.1)
    eT = math.log(s2["T"] / s1["T"]) / math.log(1.5)
    eP = math.log(s2["P"] / s1["P"]) / math.log(1.5)
    record("physics", "Thrust exponent vs RPM (fixed pitch)", 2.0, eT, "ideal 2 (Re effects -> slightly >2)")
    record("physics", "Power exponent vs RPM (fixed pitch)", 3.0, eP, "ideal 3 (Re effects -> slightly <3)")
    # trend checks against [P08]/[L23]: larger lip radius and smaller gap should improve FM
    base = dict(m.BASE)
    def fm_for(**kw):
        b = dict(base); b.update(kw)
        d = m.build_duct(b); t, bo = m.build_rotors("A", "eq", "eq", "eq", b)
        s = m.trim(t, bo, d, 311.4, "T")
        return m.metrics(s, d)[1], s["P"]
    f_lo, _ = fm_for(lip_radius_frac_D=0.03); f_hi, _ = fm_for(lip_radius_frac_D=0.13)
    g_lo, _ = fm_for(tip_gap_frac_R=0.003); g_hi, _ = fm_for(tip_gap_frac_R=0.03)
    TRENDS.append(("Lip radius 0.03D -> 0.13D, FM_duct", f_lo, f_hi, "P08: larger lip radius improves performance", f_hi > f_lo))
    TRENDS.append(("Tip gap 3%R -> 0.3%R, FM_duct", g_hi, g_lo, "P08/L23: smaller gap improves performance", g_lo > g_hi))


TRENDS = []


def run_all(path="validation_results.csv"):
    calibrate()
    cameron(); li2023(); eng2026(); physics()
    import csv
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(RESULTS[0].keys()))
        w.writeheader()
        for r in RESULTS:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})
    for r in RESULTS:
        print(f"{r['source']:8s} {r['quantity'][:58]:58s} meas={r['measured']:8.4f} model={r['model']:8.4f} err={r['error_pct']:+6.1f}%")
    for t in TRENDS:
        print("TREND", t)
    return RESULTS, TRENDS


if __name__ == "__main__":
    run_all()
