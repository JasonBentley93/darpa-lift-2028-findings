#!/usr/bin/env python3
"""
Dual-rotor (coaxial) ducted-fan trade study  --  DARPA Lift Challenge 2028 pod
=============================================================================

First-principles model:
  * Blade-element momentum theory (BEMT), annulus by annulus, hover / static.
  * Ducted mode: both rotors sit in one constant-area duct, so they share the
    same axial velocity v(r) (continuity).  Momentum/energy closure per annulus:
        static dp_top + static dp_bottom = 1/2 rho w^2 + K_loss * 1/2 rho v^2
        w = v / sigma_eff            (exit velocity set by diffuser area ratio)
        T_total = sum(rho v w dA)    (exit at ambient static pressure)
        T_duct  = T_total - T_top - T_bottom
  * Swirl: the upper rotor's swirl u1 (from its torque, angular momentum) is
    seen by the counter-rotating lower rotor as extra tangential velocity
    (Ut_lower = Omega_l r + u1 - du2/2).  Residual exit swirl is lost energy.
  * Tip gap: Prandtl tip loss blended toward zero as the gap closes.
  * Inlet lip loss: pipe-entrance loss coefficient vs lip radius (proxy).
  * Diffuser: effective area ratio 1 + eta_d (sigma - 1).
  * Open (unducted) mode, used for validation only: classic hover BEMT, with
    the lower rotor's inner region in the contracted upper wake (Landgrebe
    contraction, continuity) and the upper rotor in the lower rotor's
    upstream induced field (actuator-disk on-axis decay).
  * Toroidal rotors: a toroidal rotor with N loops is modelled as 2N blade
    segments with (a) reduced tip loss (closed loop, no free tip vortex),
    (b) intra-loop interference lift penalty, (c) extra wetted-area/junction
    profile drag, (d) a low-lift tip bend region.  These four parameters are
    ASSUMPTIONS, not derived; see TOROIDAL_* below and the sensitivity band.

Trim: fixed-pitch rotors, yaw trimmed by differential RPM (torque balance
Q_top = Q_bottom).  Each case is evaluated at
   (1) fixed total shaft power P0          -> thrust at equal power
   (2) loaded hover thrust per pod         -> power required, FM
   (3) unloaded hover thrust per pod       -> power required, FM
   (4) equal RPM at P0                     -> natural torque imbalance

Run:
   python3 coax_duct_model.py                    # full 108-case study
   python3 coax_duct_model.py --w-thrust 0.3 --w-eff 0.5 --w-unloaded 0.2
   python3 coax_duct_model.py --validate         # validation suite only
Units: SI internally (m, N, W, rad/s); CSV also gives lbf / rpm.
"""
from __future__ import annotations
import argparse, csv, itertools, math, json, sys, time
from dataclasses import dataclass, field, replace
import numpy as np

# --------------------------------------------------------------------------
# Atmosphere
# --------------------------------------------------------------------------
RHO = 1.225       # kg/m^3, ISA sea level (5,000 ft density alt -> 1.056)
MU = 1.81e-5      # Pa s
A_SOUND = 340.3   # m/s
LBF = 4.44822     # N per lbf

# --------------------------------------------------------------------------
# BASELINE -- edit these
# --------------------------------------------------------------------------
BASE = dict(
    payload_lb=225.0,          # mission payload (fixed constraint)
    aircraft_lb=55.0,          # empty aircraft incl. battery (rule cap)
    n_pods=4,
    duct_inner_dia_in=20.5,    # project baseline (verified-findings doc)
    tip_gap_frac_R=0.0075,     # ~2 mm at 20.5 in
    hub_frac_R=0.20,           # motor / centre body
    sigma_exit=1.10,           # diffuser exit / throat area ratio
    diffuser_eff=0.85,         # fraction of ideal area ratio realised
    lip_radius_frac_D=0.07,    # inlet lip radius / D
    friction_K=0.02,           # duct wall + struts total-pressure loss / (1/2 rho v^2)
    spacing_frac_D=0.20,       # rotor spacing (only enters OPEN-mode model)
    P0_shaft_W=10000.0,        # equal-power comparison point, per pod (shaft)
    base_blades=6,             # per rotor, 'equal' option
    blade_delta=2,             # top>bottom -> 8/4, top<bottom -> 4/8
    base_theta75_deg=24.0,     # collective at 0.75 R, helical (constant-pitch) twist
    pitch_delta_deg=1.5,       # top>bottom -> +1.5/-1.5 (3 deg difference)
    base_chord_frac_R=0.14,    # chord/R (constant chord); 6 blades -> sigma 0.27
    chord_ratio=0.20,          # top>bottom -> 1.2c / 0.8c
    tip_mach_limit=0.60,
)

# Empirical calibration (see validation.py, each fitted to ONE published point)
#   KAPPA_X: non-ideal induced-loss multiplier missing from BEMT (non-uniform
#            inflow, tip-vortex proximity). Fitted to Cameron et al. 2016
#            2-blade isolated rotor kappa = 1.419.  In a duct it is blended
#            toward 1 with the same tip-gap blend used for tip loss.
#   LIP_K_SCALE: scale on the pipe-entrance loss table, fitted to Li et al.
#            2023 single ducted rotor: thrust +20% vs isolated at 600 W.
CAL = dict(KAPPA_X=1.3306, LIP_K_SCALE=0.4488)   # from validation.calibrate()

# Toroidal assumptions (nominal, optimistic, pessimistic)
TOROIDAL_NOMINAL = dict(tip_recovery=0.70, interference=0.12, drag_factor=1.30, bend_frac=0.10, bend_lift_tip=0.2)
TOROIDAL_OPTIMISTIC = dict(tip_recovery=0.90, interference=0.05, drag_factor=1.10, bend_frac=0.07, bend_lift_tip=0.4)
TOROIDAL_PESSIMISTIC = dict(tip_recovery=0.50, interference=0.20, drag_factor=2.45, bend_frac=0.13, bend_lift_tip=0.0)
# Pessimistic drag_factor (2.45) is set so the model reproduces the measured hover power of the
# Eng 2026 tritoroidal propeller (120.6 W at 577.7 gf). Optimistic ~ MIT LL "comparable thrust at similar power".

# Pipe-entrance loss vs rounding r/D (Crane TP-410 style table), used as a
# proxy for duct-lip separation loss in hover.
LIP_TABLE_X = np.array([0.0, 0.02, 0.04, 0.06, 0.10, 0.15, 1.0])
LIP_TABLE_K = np.array([0.50, 0.28, 0.24, 0.15, 0.09, 0.04, 0.04])


def lip_loss_K(r_over_D: float) -> float:
    return CAL["LIP_K_SCALE"] * float(np.interp(r_over_D, LIP_TABLE_X, LIP_TABLE_K))


# --------------------------------------------------------------------------
# Airfoil (generic cambered section, ~NACA 4412 / Clark-Y class)
# --------------------------------------------------------------------------
@dataclass
class Airfoil:
    cl_alpha: float = 5.70          # 1/rad (0.9 * 2 pi)
    alpha0_deg: float = -4.0        # zero-lift angle
    clmax_ref: float = 1.35         # at Re_ref
    clmin: float = -0.6
    cd0_ref: float = 0.0095         # at Re_ref
    k_cd: float = 0.012             # cd = cd0 + k (cl - cl_md)^2
    cl_md: float = 0.40
    Re_ref: float = 1.0e6
    re_exp_cd: float = -0.20        # turbulent-ish Re scaling
    re_exp_clmax: float = 0.10

    def polar(self, alpha, Re, M):
        beta = np.sqrt(np.maximum(1.0 - M * M, 0.36))
        a = self.cl_alpha / beta
        a0 = math.radians(self.alpha0_deg)
        Rex = np.maximum(Re, 2.0e4) / self.Re_ref
        clmax = self.clmax_ref * Rex ** self.re_exp_clmax
        cd0 = self.cd0_ref * Rex ** self.re_exp_cd
        cl_lin = a * (alpha - a0)
        alpha_s = a0 + clmax / a
        over = alpha - alpha_s
        stalled = over > 0
        drop = np.clip(over / math.radians(12.0), 0.0, 1.0)
        cl_post = clmax * (1.0 - 0.45 * drop)
        cl = np.where(stalled, cl_post, np.maximum(cl_lin, self.clmin))
        cd = cd0 + self.k_cd * (np.minimum(cl, clmax) - self.cl_md) ** 2
        cd = cd + np.where(stalled, 1.8 * np.sin(np.maximum(over, 0)) ** 2 + 0.02 * drop, 0.0)
        return cl, cd, stalled


AIRFOIL = Airfoil()


# --------------------------------------------------------------------------
# Rotor
# --------------------------------------------------------------------------
@dataclass
class Rotor:
    R: float
    B: int                      # blades (conventional) or blade SEGMENTS (toroidal = 2 x loops)
    chord: float                # m, constant
    theta75_deg: float
    hub: float                  # r_hub / R
    kind: str = "conv"          # 'conv' | 'tor'
    twist: str = "helical"      # 'helical' | 'linear' | 'flat'
    twist_deg: float = 0.0      # for 'linear': theta_tip - theta_root (negative = washout)
    airfoil: Airfoil = field(default_factory=Airfoil)
    tor: dict = field(default_factory=lambda: dict(TOROIDAL_NOMINAL))

    def theta(self, x):
        t75 = math.radians(self.theta75_deg)
        if self.twist == "helical":
            return np.arctan(math.tan(t75) * 0.75 / x)
        if self.twist == "linear":
            return t75 + math.radians(self.twist_deg) * (x - 0.75) / (1.0 - self.hub)
        return np.full_like(x, t75)

    def solidity(self):
        return self.B * self.chord / (math.pi * self.R)

    def section_factors(self, x):
        """Lift and drag multipliers along span."""
        if self.kind == "conv":
            return np.ones_like(x), np.ones_like(x)
        t = self.tor
        L = np.full_like(x, 1.0 - t["interference"])
        x0 = 1.0 - t["bend_frac"]
        ramp = np.clip((x - x0) / t["bend_frac"], 0, 1)
        L = L * (1.0 - ramp * (1.0 - t["bend_lift_tip"]))
        D = np.full_like(x, t["drag_factor"])
        return L, D

    def tip_loss(self, x, phi, gap_blend):
        """gap_blend: 1 = open rotor, 0 = zero-gap duct."""
        f = 0.5 * self.B * (1.0 - x) / (x * np.maximum(np.sin(phi), 1e-3))
        F_open = (2.0 / math.pi) * np.arccos(np.clip(np.exp(-f), 0.0, 1.0))
        loss = (1.0 - F_open) * gap_blend
        if self.kind == "tor":
            loss = loss * (1.0 - self.tor["tip_recovery"])
        return 1.0 - loss


def blade_elements(rot: Rotor, r, dr, Ut, Va, gap_blend):
    x = r / rot.R
    W2 = Ut * Ut + Va * Va
    W = np.sqrt(W2)
    phi = np.arctan2(Va, Ut)
    alpha = rot.theta(x) - phi
    Re = RHO * W * rot.chord / MU
    M = W / A_SOUND
    cl, cd, st = rot.airfoil.polar(alpha, Re, M)
    Lf, Df = rot.section_factors(x)
    F = rot.tip_loss(x, phi, gap_blend)
    clF = cl * Lf * F
    cdD = cd * Df
    q = 0.5 * RHO * W2 * rot.chord * rot.B * dr
    dT = q * (clF * np.cos(phi) - cdD * np.sin(phi))
    dQ = q * (clF * np.sin(phi) + cdD * np.cos(phi)) * r
    return dT, dQ, st, alpha


# --------------------------------------------------------------------------
# Duct
# --------------------------------------------------------------------------
@dataclass
class Duct:
    sigma_exit: float = 1.10
    diffuser_eff: float = 0.85
    lip_r_over_D: float = 0.07
    friction_K: float = 0.02
    tip_gap_frac_R: float = 0.0075

    @property
    def sigma_eff(self):
        return 1.0 + self.diffuser_eff * (self.sigma_exit - 1.0)

    @property
    def K_total(self):
        s = self.sigma_exit
        K_diff = (1.0 - self.diffuser_eff) * (1.0 - 1.0 / s ** 2)   # unrecovered diffusion
        return lip_loss_K(self.lip_r_over_D) + self.friction_K + K_diff

    @property
    def gap_blend(self):
        # Prandtl tip loss fully present at gap >= 5% R, scaled by sqrt below.
        return min(1.0, math.sqrt(self.tip_gap_frac_R / 0.05))


# --------------------------------------------------------------------------
# Ducted coaxial solver
# --------------------------------------------------------------------------
NANN = 36


def _grid(rot: Rotor):
    edges = np.linspace(rot.hub * rot.R, rot.R, NANN + 1)
    r = 0.5 * (edges[1:] + edges[:-1])
    dr = np.diff(edges)
    return r, dr


def solve_ducted(top: Rotor, bot: Rotor | None, Om_t: float, Om_b: float, duct: Duct):
    r, dr = _grid(top)
    dA = 2.0 * math.pi * r * dr
    gb = duct.gap_blend
    se, K = duct.sigma_eff, duct.K_total
    vlo = np.full_like(r, 0.01)
    vhi = 0.95 * Om_t * r + 5.0
    u1 = np.zeros_like(r)
    du2 = np.zeros_like(r)

    def evaluate(v, u1, du2, nsw):
        for _ in range(nsw):
            dTt, dQt, stt, _ = blade_elements(top, r, dr, Om_t * r - 0.5 * u1, v, gb)
            u1n = np.clip(dQt / (RHO * v * dA * r), 0.0, 0.6 * Om_t * r)
            u1 = 0.5 * u1 + 0.5 * u1n
        dTt, dQt, stt, at = blade_elements(top, r, dr, Om_t * r - 0.5 * u1, v, gb)
        if bot is None:
            return dTt, dQt, stt, at, None, None, None, None, u1, du2
        for _ in range(nsw):
            dTb, dQb, stb, _ = blade_elements(bot, r, dr, Om_b * r + u1 - 0.5 * du2, v, gb)
            dun = np.clip(dQb / (RHO * v * dA * r), 0.0, 0.6 * Om_b * r + u1)
            du2 = 0.5 * du2 + 0.5 * dun
        dTb, dQb, stb, ab = blade_elements(bot, r, dr, Om_b * r + u1 - 0.5 * du2, v, gb)
        return dTt, dQt, stt, at, dTb, dQb, stb, ab, u1, du2

    for it in range(34):
        v = 0.5 * (vlo + vhi)
        out = evaluate(v, u1, du2, 2)
        u1, du2 = out[8], out[9]
        dT = out[0] + (out[4] if bot is not None else 0.0)
        res = dT / dA - (0.5 * RHO * (v / se) ** 2 + K * 0.5 * RHO * v * v)
        pos = res > 0
        vlo = np.where(pos, v, vlo)
        vhi = np.where(pos, vhi, v)
    v = 0.5 * (vlo + vhi)
    out = evaluate(v, u1, du2, 6)
    dTt, dQt, stt, at, dTb, dQb, stb, ab, u1, du2 = out
    w = v / se
    T_tot = float(np.sum(RHO * v * w * dA))
    kx = 1.0 + (CAL["KAPPA_X"] - 1.0) * gb
    Pind_t = float(np.sum(dTt * v))
    Tt = float(dTt.sum()); Qt = float(dQt.sum()) + (kx - 1.0) * Pind_t / Om_t
    Pind_b = float(np.sum(dTb * v)) if bot is not None else 0.0
    Tb = float(dTb.sum()) if bot is not None else 0.0
    Qb = (float(dQb.sum()) + (kx - 1.0) * Pind_b / Om_b) if bot is not None else 0.0
    stall_t = float(np.sum(stt * dr) / np.sum(dr))
    stall_b = float(np.sum(stb * dr) / np.sum(dr)) if bot is not None else 0.0
    u_exit = (du2 - u1) if bot is not None else u1
    swirl_loss = float(np.sum(0.5 * RHO * v * dA * u_exit ** 2))
    return dict(T=T_tot, Tt=Tt, Tb=Tb, Td=T_tot - Tt - Tb, Qt=Qt, Qb=Qb, Pind=kx * (Pind_t + Pind_b),
                P=Om_t * Qt + Om_b * Qb, v_mean=float(np.sum(v * dA) / dA.sum()),
                stall_t=stall_t, stall_b=stall_b, swirl_loss=swirl_loss,
                A_disk=math.pi * (top.R * (1 + duct.tip_gap_frac_R)) ** 2)


# --------------------------------------------------------------------------
# Open (unducted) solver -- validation only
# --------------------------------------------------------------------------
def solve_open(top: Rotor, bot: Rotor | None, Om_t: float, Om_b: float, z_over_R: float = 0.1):
    R = top.R
    r, dr = _grid(top)
    dA = 2.0 * math.pi * r * dr
    gb = 1.0

    def bisect(rot, Om, Vc, u_in, sign_in):
        """Solve annulus induced velocity with climb-like stream Vc and incoming swirl."""
        lo = np.zeros_like(r) + 1e-3
        hi = 0.9 * Om * r + 2.0
        us = np.zeros_like(r)
        for _ in range(34):
            vi = 0.5 * (lo + hi)
            Va = Vc + vi
            for _k in range(2):
                dT, dQ, st, _ = blade_elements(rot, r, dr, Om * r + sign_in * u_in - 0.5 * us, Va, gb)
                us = 0.5 * us + 0.5 * np.clip(dQ / (RHO * Va * dA * r), 0, 0.6 * Om * r)
            res = dT / dA - 2.0 * RHO * Va * vi
            pos = res > 0
            lo = np.where(pos, vi, lo); hi = np.where(pos, hi, vi)
        vi = 0.5 * (lo + hi)
        Va = Vc + vi
        for _k in range(5):
            dT, dQ, st, _ = blade_elements(rot, r, dr, Om * r + sign_in * u_in - 0.5 * us, Va, gb)
            us = 0.5 * us + 0.5 * np.clip(dQ / (RHO * Va * dA * r), 0, 0.6 * Om * r)
        return vi, Va, dT, dQ, us, st

    z = z_over_R
    up_factor = 1.0 - z / math.sqrt(z * z + 1.0)     # lower's induced at upper plane
    Vc_u = np.zeros_like(r)
    zero = np.zeros_like(r)
    for outer in range(6 if bot is not None else 1):
        vi_u, Va_u, dTt, dQt, us_u, stt = bisect(top, Om_t, Vc_u, zero, 0.0)
        if bot is None:
            break
        # Upper wake at lower plane: Landgrebe contraction + continuity
        Tt = dTt.sum()
        CT = Tt / (RHO * math.pi * R ** 2 * (Om_t * R) ** 2)
        vbar = float(np.sum(Va_u * dA) / dA.sum())
        lam = max(vbar / (Om_t * R), 1e-3)
        psi = z / lam
        rc = 0.78 + 0.22 * math.exp(-(0.145 + 27.0 * CT) * psi)
        rsrc = r / rc                                  # radius in upper plane
        inside = rsrc <= R * 0.999
        Vw = np.where(inside, np.interp(rsrc, r, Va_u) / rc ** 2, 0.0)
        uw = np.where(inside, np.interp(rsrc, r, us_u) * (rsrc / r), 0.0)   # angular momentum
        vi_l, Va_l, dTb, dQb, us_l, stb = bisect(bot, Om_b, Vw, uw, 1.0)
        vbar_l = float(np.sum(vi_l * dA) / dA.sum())
        Vc_u = 0.5 * Vc_u + 0.5 * np.full_like(r, up_factor * vbar_l)
    kx = CAL["KAPPA_X"]
    # amplify only each rotor's OWN induced velocity, not the interference stream
    Pind_t = float(np.sum(dTt * vi_u))
    Pind_b = float(np.sum(dTb * vi_l)) if bot is not None else 0.0
    Tt = float(dTt.sum()); Qt = float(dQt.sum()) + (kx - 1.0) * Pind_t / Om_t
    Tb = float(dTb.sum()) if bot is not None else 0.0
    Qb = (float(dQb.sum()) + (kx - 1.0) * Pind_b / Om_b) if bot is not None else 0.0
    return dict(T=Tt + Tb, Tt=Tt, Tb=Tb, Td=0.0, Qt=Qt, Qb=Qb, P=Om_t * Qt + Om_b * Qb, Pind=kx * (Pind_t + Pind_b),
                A_disk=math.pi * R ** 2, stall_t=float(np.mean(stt)), stall_b=0.0)


# --------------------------------------------------------------------------
# Trim
# --------------------------------------------------------------------------
def _solve(top, bot, Om_t, Om_b, duct, open_z):
    if duct is None:
        return solve_open(top, bot, Om_t, Om_b, open_z)
    return solve_ducted(top, bot, Om_t, Om_b, duct)


def run_at(top, bot, duct, k, target, mode, Om_guess=500.0, open_z=0.1):
    """Find Om_t (with Om_b = k Om_t) so that P (mode='P') or T (mode='T') = target."""
    Om = Om_guess
    expo = 1.0 / 3.0 if mode == "P" else 0.5
    for _ in range(14):
        s = _solve(top, bot, Om, k * Om, duct, open_z)
        val = s[mode]
        if val <= 0:
            Om *= 1.5; continue
        ratio = target / val
        Om_new = Om * ratio ** expo
        if abs(ratio - 1) < 2e-4:
            break
        Om = Om_new
    s["Om_t"], s["Om_b"] = Om, k * Om
    return s


def trim(top, bot, duct, target, mode, open_z=0.1):
    """Torque-balanced trim: find k = Om_b/Om_t with Q_t = Q_b."""
    if bot is None:
        return run_at(top, None, duct, 1.0, target, mode, open_z=open_z)
    cache = {}
    guess = [600.0]

    def imb(k):
        s = run_at(top, bot, duct, k, target, mode, guess[0], open_z)
        guess[0] = s["Om_t"]
        cache[k] = s
        return (s["Qt"] - s["Qb"]) / (s["Qt"] + s["Qb"])

    # secant with bracketing
    a, b = 0.85, 1.15
    fa, fb = imb(a), imb(b)
    it = 0
    while fa * fb > 0 and it < 8:
        if abs(fa) < abs(fb):
            a, fa = a - 0.25, imb(a - 0.25)
        else:
            b, fb = b + 0.25, imb(b + 0.25)
        a = max(a, 0.3); it += 1
    for _ in range(20):
        c = b - fb * (b - a) / (fb - fa) if fb != fa else 0.5 * (a + b)
        if not (min(a, b) < c < max(a, b)):
            c = 0.5 * (a + b)
        fc = imb(c)
        if abs(fc) < 1e-4:
            break
        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc
    s = cache[c]
    s["k"] = c
    s["imbalance_resid"] = fc
    return s


def metrics(s, duct):
    T, P, A = s["T"], s["P"], s["A_disk"]
    fm_open = T ** 1.5 / (P * math.sqrt(2 * RHO * A))
    if duct is None:
        fm_d = fm_open
        P_ideal = T ** 1.5 / math.sqrt(2 * RHO * A)
    else:
        sig = duct.sigma_exit
        P_ideal = T ** 1.5 / math.sqrt(4 * RHO * A * sig)
        fm_d = P_ideal / P
    return fm_open, fm_d, P_ideal


# --------------------------------------------------------------------------
# Case construction
# --------------------------------------------------------------------------
CONFIGS = {
    "A": ("conv", "conv"),
    "B": ("conv", "tor"),
    "C": ("tor", "conv"),
    "D": ("tor", "tor"),
}
REL = ["eq", "top>bot", "top<bot"]


def build_rotors(cfg, bl_rel, pi_rel, ch_rel, base=BASE, tor_params=None):
    R_duct = base["duct_inner_dia_in"] * 0.0254 / 2.0
    R = R_duct / (1.0 + base["tip_gap_frac_R"])
    nb, db = base["base_blades"], base["blade_delta"]
    th, dth = base["base_theta75_deg"], base["pitch_delta_deg"]
    c0, dc = base["base_chord_frac_R"] * R, base["chord_ratio"]
    B = {"eq": (nb, nb), "top>bot": (nb + db, nb - db), "top<bot": (nb - db, nb + db)}[bl_rel]
    T = {"eq": (th, th), "top>bot": (th + dth, th - dth), "top<bot": (th - dth, th + dth)}[pi_rel]
    C = {"eq": (c0, c0), "top>bot": (c0 * (1 + dc), c0 * (1 - dc)), "top<bot": (c0 * (1 - dc), c0 * (1 + dc))}[ch_rel]
    kt, kb = CONFIGS[cfg]
    tp = dict(tor_params or TOROIDAL_NOMINAL)
    top = Rotor(R=R, B=B[0], chord=C[0], theta75_deg=T[0], hub=base["hub_frac_R"], kind=kt, tor=dict(tp))
    bot = Rotor(R=R, B=B[1], chord=C[1], theta75_deg=T[1], hub=base["hub_frac_R"], kind=kb, tor=dict(tp))
    return top, bot


def build_duct(base=BASE):
    return Duct(sigma_exit=base["sigma_exit"], diffuser_eff=base["diffuser_eff"],
                lip_r_over_D=base["lip_radius_frac_D"], friction_K=base["friction_K"],
                tip_gap_frac_R=base["tip_gap_frac_R"])


def confidence(cfg, s_hover):
    stalled = max(s_hover["stall_t"], s_hover["stall_b"]) > 0.05
    if cfg != "A":
        return "low"
    return "low" if stalled else "medium"


def run_case(args):
    cfg, bl, pi, ch, base = args
    duct = build_duct(base)
    top, bot = build_rotors(cfg, bl, pi, ch, base)
    W_load = (base["payload_lb"] + base["aircraft_lb"]) * LBF / base["n_pods"]
    W_unl = base["aircraft_lb"] * LBF / base["n_pods"]
    sP = trim(top, bot, duct, base["P0_shaft_W"], "P")
    sH = trim(top, bot, duct, W_load, "T")
    sU = trim(top, bot, duct, W_unl, "T")
    sE = run_at(top, bot, duct, 1.0, base["P0_shaft_W"], "P", sP["Om_t"])
    fmo_P, fmd_P, _ = metrics(sP, duct)
    fmo_H, fmd_H, Pid_H = metrics(sH, duct)
    fmo_U, fmd_U, Pid_U = metrics(sU, duct)
    R = top.R
    tipM = max(sH["Om_t"], sH["Om_b"]) * R / A_SOUND
    row = dict(
        case_id=f"{cfg}-{bl}-{pi}-{ch}",
        config=cfg, top_type=CONFIGS[cfg][0], bottom_type=CONFIGS[cfg][1],
        blade_rel=bl, pitch_rel=pi, chord_rel=ch,
        top_blades=top.B, bottom_blades=bot.B,
        top_theta75_deg=top.theta75_deg, bottom_theta75_deg=bot.theta75_deg,
        top_chord_mm=round(top.chord * 1000, 1), bottom_chord_mm=round(bot.chord * 1000, 1),
        top_solidity=round(top.solidity(), 4), bottom_solidity=round(bot.solidity(), 4),
        # --- equal power, torque balanced
        P0_shaft_kW=base["P0_shaft_W"] / 1000,
        thrust_at_P0_N=sP["T"], thrust_at_P0_lbf=sP["T"] / LBF,
        top_share=sP["Tt"] / sP["T"], bottom_share=sP["Tb"] / sP["T"], duct_share=sP["Td"] / sP["T"],
        rpm_top_P0=sP["Om_t"] * 60 / (2 * math.pi), rpm_bottom_P0=sP["Om_b"] * 60 / (2 * math.pi),
        rpm_ratio_bot_over_top=sP["Om_b"] / sP["Om_t"],
        torque_each_Nm_P0=0.5 * (sP["Qt"] + sP["Qb"]),
        thrust_per_power_N_per_kW=sP["T"] / (sP["P"] / 1000),
        FM_open_ref_P0=fmo_P, FM_duct_ref_P0=fmd_P,
        # --- natural torque imbalance at equal RPM
        torque_imbalance_equal_rpm=(sE["Qt"] - sE["Qb"]) / (0.5 * (sE["Qt"] + sE["Qb"])),
        # --- loaded hover
        hover_thrust_N=W_load, hover_shaft_kW=sH["P"] / 1000,
        hover_ideal_kW=Pid_H / 1000,
        hover_FM_open_ref=fmo_H, hover_FM_duct_ref=fmd_H,
        hover_rpm_top=sH["Om_t"] * 60 / (2 * math.pi), hover_rpm_bottom=sH["Om_b"] * 60 / (2 * math.pi),
        hover_tip_mach=tipM,
        hover_top_share=sH["Tt"] / sH["T"], hover_bottom_share=sH["Tb"] / sH["T"], hover_duct_share=sH["Td"] / sH["T"],
        hover_power_loading_N_per_kW=W_load / (sH["P"] / 1000),
        hover_stall_frac_top=sH["stall_t"], hover_stall_frac_bottom=sH["stall_b"],
        hover_CT_over_sigma_top=sH["Tt"] / (RHO * math.pi * R ** 2 * (sH["Om_t"] * R) ** 2) / top.solidity(),
        hover_CT_over_sigma_bottom=sH["Tb"] / (RHO * math.pi * R ** 2 * (sH["Om_b"] * R) ** 2) / bot.solidity(),
        hover_exit_swirl_loss_W=sH["swirl_loss"],
        # --- unloaded hover
        unloaded_thrust_N=W_unl, unloaded_shaft_kW=sU["P"] / 1000,
        unloaded_FM_duct_ref=fmd_U,
        # --- misc
        blade_passage_coincidence_gcd=math.gcd(top.B, bot.B),
        thrust_margin_at_P0=sP["T"] / W_load,
        physics_FM_duct_lt_1=bool(fmd_H < 1 and fmd_P < 1 and fmd_U < 1),
        physics_P_ge_ideal=bool(sH["P"] >= Pid_H and sU["P"] >= Pid_U),
        trim_residual=max(abs(sP["imbalance_resid"]), abs(sH["imbalance_resid"]), abs(sU["imbalance_resid"])),
    )
    # toroidal sensitivity band (fixed power)
    if cfg != "A":
        for tag, tp in (("opt", TOROIDAL_OPTIMISTIC), ("pess", TOROIDAL_PESSIMISTIC)):
            t2, b2 = build_rotors(cfg, bl, pi, ch, base, tp)
            s2 = trim(t2, b2, duct, base["P0_shaft_W"], "P")
            h2 = trim(t2, b2, duct, W_load, "T")
            row[f"thrust_at_P0_N_tor_{tag}"] = s2["T"]
            row[f"hover_shaft_kW_tor_{tag}"] = h2["P"] / 1000
    else:
        for tag in ("opt", "pess"):
            row[f"thrust_at_P0_N_tor_{tag}"] = sP["T"]
            row[f"hover_shaft_kW_tor_{tag}"] = sH["P"] / 1000
    row["confidence"] = confidence(cfg, sH)
    return row


def score_rows(rows, w_t, w_e, w_u):
    Tm = max(r["thrust_at_P0_N"] for r in rows)
    Em = max(r["hover_FM_duct_ref"] for r in rows)
    Um = min(r["unloaded_shaft_kW"] for r in rows)
    wsum = w_t + w_e + w_u
    for r in rows:
        r["score_thrust"] = r["thrust_at_P0_N"] / Tm
        r["score_eff"] = r["hover_FM_duct_ref"] / Em
        r["score_unloaded"] = Um / r["unloaded_shaft_kW"]
        r["score_combined"] = (w_t * r["score_thrust"] + w_e * r["score_eff"] + w_u * r["score_unloaded"]) / wsum
    order = sorted(rows, key=lambda r: -r["score_combined"])
    for i, r in enumerate(order):
        r["rank_combined"] = i + 1
    for key, name in (("thrust_at_P0_N", "rank_thrust"), ("hover_FM_duct_ref", "rank_eff")):
        for i, r in enumerate(sorted(rows, key=lambda r: -r[key])):
            r[name] = i + 1
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--w-thrust", type=float, default=0.4)
    ap.add_argument("--w-eff", type=float, default=0.4)
    ap.add_argument("--w-unloaded", type=float, default=0.2)
    ap.add_argument("--out", default="coax_duct_cases.csv")
    ap.add_argument("--validate", action="store_true")
    ap.add_argument("--set", action="append", default=[], help="override BASE, e.g. --set P0_shaft_W=12000")
    ap.add_argument("--procs", type=int, default=2)
    a = ap.parse_args()
    base = dict(BASE)
    for kv in a.set:
        k, v = kv.split("=")
        base[k] = type(BASE[k])(float(v)) if isinstance(BASE[k], (int, float)) else v
    if a.validate:
        import validation
        validation.run_all()
        return
    cases = [(c, b, p, ch, base) for c in CONFIGS for b in REL for p in REL for ch in REL]
    t0 = time.time()
    if a.procs > 1:
        from multiprocessing import Pool
        with Pool(a.procs) as pool:
            rows = pool.map(run_case, cases)
    else:
        rows = [run_case(c) for c in cases]
    rows = score_rows(rows, a.w_thrust, a.w_eff, a.w_unloaded)
    keys = list(rows[0].keys())
    with open(a.out, "w", newline="") as f:
        wri = csv.DictWriter(f, fieldnames=keys)
        wri.writeheader()
        for r in rows:
            wri.writerow({k: (round(v, 5) if isinstance(v, float) else v) for k, v in r.items()})
    print(f"{len(rows)} cases in {time.time()-t0:.0f} s -> {a.out}")
    for key, lab in (("thrust_at_P0_N", "thrust"), ("hover_FM_duct_ref", "efficiency"), ("score_combined", "combined")):
        print(f"\nTop 5 by {lab}:")
        for r in sorted(rows, key=lambda r: -r[key])[:5]:
            print(f"  {r['case_id']:28s} T@P0={r['thrust_at_P0_lbf']:6.1f} lbf  Phov={r['hover_shaft_kW']:5.2f} kW "
                  f"FMd={r['hover_FM_duct_ref']:.3f}  Punl={r['unloaded_shaft_kW']:.2f} kW  score={r['score_combined']:.4f} [{r['confidence']}]")


if __name__ == "__main__":
    main()
