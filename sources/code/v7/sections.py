"""Blade sections for the 6 in stand rotors (A top, B bottom) and the full-size flight blades, as designed and as printed.

Geometry (same as DLC_6in_Rotors.FCMacro v6 and DuctedFanPropeller.FCMacro):
  NACA 4-digit 4% camber at 40%, t/c 16% root -> 9% tip (linear from the hub), chord tapered linearly from the hub,
  helical pitch theta(r) = atan(tan(theta75) * 0.75 R / r).
Trailing-edge (TE) treatments, all keep the camber line and the closed-TE thickness distribution and only add thickness:
  'flight'  : the flight macro's open NACA (-0.1015 coefficient; TE about 0.2% c, effectively sharp)
  'v6'      : v6 stand macro, closed NACA (-0.1036) + 0.5 * te * x, te = 3.5% c (linear over the whole chord)
  'lin'     : same linear opening, te = max(3.5% c, TE_ABS mm) (absolute minimum for a 0.4 mm nozzle)
  'bead'    : v7 final: te = 1.15 x MIN_BEAD x sin(build inclination) / c, added as 'aft' (the thinnest edge that prints as
              one bead per layer on the inclined stand blade; 0.12-0.32 mm along the span)
  'aft'     : closed NACA + 0.5 * te * b(x), b = smoothstep-like ramp from x0 to 1 (C1 at x0), te as 'lin';
              the forward airfoil (LE, maximum thickness) is unchanged
As printed (slicer emulation in the chordwise plane, which contains the build direction for both cases):
  The section is placed at its build inclination beta (stand: rotor printed flat, layers normal to the rotor axis,
  so the chord is inclined at the local pitch; flight blade: printed flat, chord horizontal at the station).
  Each layer of height h is sliced at mid-height; its horizontal extent is printed as a bead stack with rounded
  sides (stadium, end radius h/2). Extents narrower than MIN_FEATURE are dropped, narrower than MIN_BEAD are widened
  (Bambu Studio / Arachne defaults for a 0.4 mm nozzle: min feature 25%, min bead 85% of nozzle).
Units: mm unless noted."""
import math
import numpy as np
from shapely.geometry import Polygon, box, Point
from shapely.ops import unary_union
from shapely import affinity

CAMBER, CAMBER_POS, STACK = 0.04, 0.40, 0.25
TC_ROOT, TC_TIP = 0.16, 0.09
NOZZLE = 0.40
MIN_BEAD = 0.85 * NOZZLE
MIN_FEATURE = 0.25 * NOZZLE

STAND_S = 6.0 / 20.5
R_FULL = 20.5 * 25.4 / 2 / 1.0075               # 258.41 mm
R_STAND = 152.4 / 2 / 1.0075                    # 75.63 mm
ROT = {  # blades, rect.-equivalent chord / R, theta75, taper root/tip factors (x rect chord)
    "A": dict(B=4, cR=0.168, th75=25.5),
    "B": dict(B=8, cR=0.112, th75=22.5),
}
TAPER_ROOT, TAPER_TIP = 1.385, 0.830


def station(rotor, x, scale):
    """Local chord (mm), t/c, pitch (deg) at x = r/R for the stand (scale < 1) or the flight blade (scale = 1)."""
    p = ROT[rotor]
    if scale < 0.99:      # stand macro: hub 0.26 R, chord from rect.-equivalent x taper factors
        R, xh = R_STAND, 0.26
        c_rect = p["cR"] * R
        cr, ct = TAPER_ROOT * c_rect, TAPER_TIP * c_rect
    else:                 # flight blade (design log section 6): hub 0.20 R; top 60.1 -> 36.0, bottom 40.0 -> 24.0 mm
        R, xh = R_FULL, 0.20
        cr, ct = (60.1, 36.0) if rotor == "A" else (40.0, 24.0)
    f = (x - xh) / (1 - xh)
    c = cr + (ct - cr) * f
    tc = TC_ROOT + (TC_TIP - TC_ROOT) * f
    th = math.degrees(math.atan(math.tan(math.radians(p["th75"])) * 0.75 / x))
    return dict(R=R, r=x * R, c=c, tc=tc, theta=th)


def _yt_closed(x, tc, a4=-0.1036):
    return 5 * tc * (0.2969 * np.sqrt(x) - 0.1260 * x - 0.3516 * x ** 2 + 0.2843 * x ** 3 + a4 * x ** 4)


def _ramp(x, x0):
    t = np.clip((x - x0) / (1 - x0), 0, 1)
    return t * t          # zero value and slope at x0, 1 at the TE


def section(tc, c, treat="flight", te_abs=0.40, te_frac=0.035, x0=0.6, n=160, beta=None, margin=1.15):
    """Closed polygon (x along chord from LE, y normal), mm, TE(upper) -> LE -> TE(lower)."""
    b = np.linspace(0, math.pi, n + 1)
    x = 0.5 * (1 - np.cos(b))
    if treat == "flight":
        yt = _yt_closed(x, tc, -0.1015)
        te = 0.0
    else:
        yt = _yt_closed(x, tc, -0.1036)
        if treat == "bead":     # v7: thinnest TE that prints as one bead in a layer: margin * MIN_BEAD * sin(build inclination)
            te = margin * MIN_BEAD * math.sin(math.radians(beta)) / c
        else:
            te = te_frac if treat == "v6" else max(te_frac, te_abs / c)
        yt = yt + 0.5 * te * (x if treat in ("v6", "lin") else _ramp(x, x0))
    p, m_ = CAMBER_POS, CAMBER
    yc = np.where(x < p, m_ / p ** 2 * (2 * p * x - x ** 2), m_ / (1 - p) ** 2 * ((1 - 2 * p) + 2 * p * x - x ** 2))
    dy = np.where(x < p, 2 * m_ / p ** 2 * (p - x), 2 * m_ / (1 - p) ** 2 * (p - x))
    th = np.arctan(dy)
    xu, yu = x - yt * np.sin(th), yc + yt * np.cos(th)
    xl, yl = x + yt * np.sin(th), yc - yt * np.cos(th)
    X = np.concatenate([xu[::-1], xl[1:]]) * c
    Y = np.concatenate([yu[::-1], yl[1:]]) * c
    return np.column_stack([X, Y]), te * c


def place(poly, beta_deg, chord):
    """Rotate the section by the build inclination: LE up (as on the stand rotor, LE toward +Z), suction side up.
    Returns coordinates with horizontal X and vertical Z (build direction), Z min = 0."""
    b = math.radians(beta_deg)
    s = poly[:, 0] - STACK * chord
    n_ = poly[:, 1]
    X = s * math.cos(b) + n_ * math.sin(b)
    Z = -s * math.sin(b) + n_ * math.cos(b)
    return np.column_stack([X, Z - Z.min()]), float(Z.min())


def unplace(xz, beta_deg, chord, zoff=0.0):
    b = math.radians(beta_deg)
    X, Z = xz[:, 0], xz[:, 1] + zoff
    s = X * math.cos(b) - Z * math.sin(b)
    n_ = X * math.sin(b) + Z * math.cos(b)
    return np.column_stack([s + STACK * chord, n_])


def printed(poly, beta_deg, h, chord):
    """Slicer emulation: returns the printed outline in section coordinates (x along chord, y normal)."""
    xz, zoff = place(poly, beta_deg, chord)
    P = Polygon(xz).buffer(0)
    zmax = xz[:, 1].max()
    nl = int(math.ceil(zmax / h))
    pieces = []
    for i in range(nl):
        zc = (i + 0.5) * h
        if zc > zmax:
            break
        line = box(xz[:, 0].min() - 1, zc - 1e-9, xz[:, 0].max() + 1, zc + 1e-9)
        cut = P.intersection(line)
        geoms = getattr(cut, "geoms", [cut])
        for g in geoms:
            if g.is_empty:
                continue
            x0_, x1_ = g.bounds[0], g.bounds[2]
            w = x1_ - x0_
            if w < MIN_FEATURE:
                continue
            if w < MIN_BEAD:
                xm = 0.5 * (x0_ + x1_); x0_, x1_ = xm - MIN_BEAD / 2, xm + MIN_BEAD / 2
            rr = h / 2
            ov = 1e-4 * h                     # tiny vertical overlap so neighbouring layers fuse into one outline
            core = box(x0_ + rr, zc - rr - ov, x1_ - rr, zc + rr + ov) if x1_ - x0_ > 2 * rr else Point(0.5 * (x0_ + x1_), zc).buffer(rr)
            st = unary_union([core, Point(x0_ + rr, zc).buffer(rr, 24), Point(x1_ - rr, zc).buffer(rr, 24)])
            pieces.append(st)
    U = unary_union(pieces).buffer(0)
    if U.geom_type != "Polygon":
        U = max(U.geoms, key=lambda g: g.area)
    out = np.array(U.exterior.coords)[:-1]
    return unplace(out, beta_deg, chord, zoff)


def build_beta(rotor, x, kind):
    """Build inclination of the chord: stand rotor printed flat -> local pitch; flight blade printed flat -> 0."""
    if kind == "stand":
        return station(rotor, x, STAND_S)["theta"]
    return 0.0


def roughness_stats(poly_design, poly_printed):
    """Deviation of the printed outline from the design outline (normal distance), mm: mean |d|, max |d|."""
    D = Polygon(poly_design).exterior
    d = np.array([D.distance(Point(p)) for p in poly_printed])
    return dict(mean=float(d.mean()), p95=float(np.percentile(d, 95)), max=float(d.max()))
