"""Stand (6 in, s = 6/20.5) and full-size set-up for coax_duct_model.py, as in testplan_6in.py / subscale.py.
Also: section operating conditions (alpha, W, Re, Mach) along the span at a trimmed point, and an Airfoil
subclass that applies as-printed corrections (delta cd, delta alpha0, lift-slope factor) to the model's polar."""
import math, copy
import numpy as np
import coax_duct_model as m

LBF = m.LBF
S = 6.0 / 20.5
W_LOAD = 280 * LBF / 4          # N per pod, full size
P0 = 10000.0                    # W shaft per pod, full size
HUB_STAND, HUB_FULL = 0.26, 0.20
# name: blades, chord/R (rectangular equivalent), theta75
DESIGNS = {"A": (4, 0.168, 25.5), "B": (8, 0.112, 22.5)}


def setup(scale):
    b = dict(m.BASE)
    b["duct_inner_dia_in"] = m.BASE["duct_inner_dia_in"] * scale
    b["hub_frac_R"] = HUB_STAND if scale < 0.99 else HUB_FULL
    duct = m.build_duct(b)
    R = b["duct_inner_dia_in"] * 0.0254 / 2 / (1 + b["tip_gap_frac_R"])
    return b, duct, R


def rotor(key, R, hub, airfoil=None):
    B, c, th = DESIGNS[key]
    r = m.Rotor(R=R, B=B, chord=c * R, theta75_deg=th, hub=hub)
    if airfoil is not None:
        r.airfoil = airfoil
    return r


def pair(scale, af_top=None, af_bot=None):
    b, duct, R = setup(scale)
    return rotor("A", R, b["hub_frac_R"], af_top), rotor("B", R, b["hub_frac_R"], af_bot), duct, R


def hover(scale, af_top=None, af_bot=None, k=None):
    t, bo, duct, R = pair(scale, af_top, af_bot)
    W = W_LOAD * scale ** 2
    if k is None:
        s = m.trim(t, bo, duct, W, "T")
    else:
        s = m.run_at(t, bo, duct, k, W, "T")
        s["k"] = k
    return s, t, bo, duct


def at_power(scale, af_top=None, af_bot=None, k=None):
    t, bo, duct, R = pair(scale, af_top, af_bot)
    P = P0 * scale ** 2
    if k is None:
        s = m.trim(t, bo, duct, P, "P")
    else:
        s = m.run_at(t, bo, duct, k, P, "P")
        s["k"] = k
    return s, t, bo, duct


def sections(s, top, bot, duct):
    """Re-run the solver at the trimmed speeds and return per-annulus alpha, W, Re, M for both rotors."""
    rec = {}
    orig = m.blade_elements

    def spy(rot, r, dr, Ut, Va, gb):
        out = orig(rot, r, dr, Ut, Va, gb)
        W = np.sqrt(Ut ** 2 + Va ** 2)
        rec[id(rot)] = dict(r=r.copy(), x=r / rot.R, alpha_deg=np.degrees(out[3]), W=W,
                            Re=m.RHO * W * rot.chord / m.MU, M=W / m.A_SOUND,
                            phi_deg=np.degrees(np.arctan2(Va, Ut)), theta_deg=np.degrees(rot.theta(r / rot.R)),
                            dT=np.array(out[0]).copy(), dQ=np.array(out[1]).copy())
        return out

    m.blade_elements = spy
    try:
        m.solve_ducted(top, bot, s["Om_t"], s["Om_b"], duct)
    finally:
        m.blade_elements = orig
    return rec[id(top)], rec[id(bot)]


class PrintedAirfoil(m.Airfoil):
    """Model polar with as-printed corrections:
    cd -> cd * cd_factor + dcd ; alpha0 -> alpha0 + dalpha0 ; lift slope * cla_factor ; clmax + dclmax."""
    def __init__(self, cd_factor=1.0, dcd=0.0, dalpha0_deg=0.0, cla_factor=1.0, dclmax=0.0):
        super().__init__()
        self.alpha0_deg = self.alpha0_deg + dalpha0_deg
        self.cl_alpha = self.cl_alpha * cla_factor
        self.clmax_ref = self.clmax_ref + dclmax
        self._cdf, self._dcd = cd_factor, dcd

    def polar(self, alpha, Re, M):
        cl, cd, st = super().polar(alpha, Re, M)
        return cl, cd * self._cdf + self._dcd, st
