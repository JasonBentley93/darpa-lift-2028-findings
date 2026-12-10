# Fold/crease check on the blade-root faces (r < 30 mm). Each B-spline face is sampled on a 200 x 200 (u, v) grid.
# fold cells: grid cells whose surface normal (from the finite-difference tangents) points opposite to a neighbour's,
#             i.e. the surface turns back on itself; a smooth surface has none.
# sharpest bend: largest angle between neighbouring normals per mm of surface, in deg/mm (radius of curvature = 57.3 / value);
#             the 0.3-0.6 mm leading-edge radius of the root sections alone gives about 100-200 deg/mm.
import FreeCAD as App, Part, math, sys
import numpy as np
def scan(step, label):
    s = Part.read(step); folds = 0; bends = []
    for i, f in enumerate(s.Faces):
        if f.Surface.TypeId in ("Part::GeomPlane", "Part::GeomCylinder"):
            continue
        u0, u1, v0, v1 = f.ParameterRange; N = 200
        P = np.array([[tuple(f.Surface.value(u, v)) for v in np.linspace(v0, v1, N)] for u in np.linspace(u0, u1, N)])
        r = np.hypot(P[..., 0], P[..., 1])
        if r.min() > 30:
            continue
        Pu = P[1:, :-1] - P[:-1, :-1]; Pv = P[:-1, 1:] - P[:-1, :-1]
        n = np.cross(Pu, Pv); L = np.linalg.norm(n, axis=-1); ok = L > 1e-12
        n = n / np.where(ok, L, 1)[..., None]
        rc = r[:-1, :-1]; inner = (rc < 30) & ok
        for a, b in ((n[1:], n[:-1]), (n[:, 1:], n[:, :-1])):
            dot = np.sum(a * b, -1)
            m = (inner[1:] & inner[:-1]) if a.shape[0] < n.shape[0] else (inner[:, 1:] & inner[:, :-1])
            folds += int(np.sum((dot < 0) & m))
            ang = np.degrees(np.arccos(np.clip(dot, -1, 1)))
            step_ = np.linalg.norm((Pu[1:] if a.shape[0] < n.shape[0] else Pv[:, 1:]), axis=-1)
            q = np.where(m & (step_ > 1e-4), ang / np.maximum(step_, 1e-4), 0)
            bends.append(q.max())
    print("%s: fold cells %d, sharpest bend %.0f deg/mm" % (label, folds, max(bends)))
for lab, p in zip(("v5 A", "v6 A", "v5 B", "v6 B"), sys.argv[-4:]):
    scan(p, lab)
