"""2D section CFD (OpenFOAM v1912 simpleFoam) of smooth and as-printed blade sections (design log section 13, "Rotors v7").
models: "SA" Spalart-Allmaras, fully turbulent (the comparison model); "SSTLM" Langtry-Menter transition (untripped smooth
      reference); "SST" k-omega SST, with ks= for wall functions (smooth nutkWallFunction at ks=0, nutkRoughWallFunction above).
Forces are integrated here from the written wall-cell fields (the Debian v1912 build crashes on any function object).

mesh: gmsh 2D triangles, wall cell size s0 (about y+ 1 at the first cell centre) growing with distance d as s0 + g d,
      far field circle of radius 20 chords, extruded one cell (prisms), converted with gmshToFoam.
flow: freestream at speed W and angle alpha to the chord (the rotor's section condition at hover, from the BEMT model),
      nu = 1.81e-5 / 1.225, Tu 1%, nut/nu 10 at the far field. Incompressible (section Mach 0.28-0.36).
out:  Cl, Cd (per unit span, chord reference), averaged over the last NAVG iterations, and the spread over them.
Units: geometry in mm on input, SI in OpenFOAM."""
import os, sys, json, math, subprocess, shutil, time
import numpy as np

NU = 1.81e-5 / 1.225
NITER, NAVG = 3000, 400
NSNAP, NSNAP_EVERY = 5, 100      # forces are averaged over the last NSNAP written iterations, NSNAP_EVERY apart


def mesh(poly_mm, chord, case, s0=0.004, g=0.18, smooth=True, R_far=20.0):
    import gmsh
    os.makedirs(case, exist_ok=True)
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0); gmsh.model.add("sec")
    geo = gmsh.model.geo
    P = np.asarray(poly_mm, float)
    if not smooth:  # printed outline: drop vertices closer than s0/3 to the previous one (they extrude to degenerate faces)
        keep = [0]
        for i in range(1, len(P)):
            if np.hypot(*(P[i] - P[keep[-1]])) >= s0 / 3:
                keep.append(i)
        if np.hypot(*(P[keep[-1]] - P[0])) < s0 / 3:
            keep.pop()
        P = P[keep]
    xc = 0.5 * chord
    pts = [geo.addPoint(float(x), float(y), 0.0) for x, y in P]
    if smooth:      # open polygon TE(upper) -> LE -> TE(lower): one spline + TE segment
        curves = [geo.addSpline(pts), geo.addLine(pts[-1], pts[0])]
    else:           # printed outline: closed polyline
        curves = [geo.addLine(pts[i], pts[(i + 1) % len(pts)]) for i in range(len(pts))]
    Rf = R_far * chord
    c0 = geo.addPoint(xc, 0, 0)
    q = [geo.addPoint(xc + Rf * math.cos(a), Rf * math.sin(a), 0) for a in (0, math.pi / 2, math.pi, 1.5 * math.pi)]
    arcs = [geo.addCircleArc(q[i], c0, q[(i + 1) % 4]) for i in range(4)]
    lo = geo.addCurveLoop(arcs); li = geo.addCurveLoop(curves)
    surf = geo.addPlaneSurface([lo, li])
    geo.synchronize()
    f1 = gmsh.model.mesh.field.add("Distance")
    gmsh.model.mesh.field.setNumbers(f1, "CurvesList", curves)
    perim = float(np.sum(np.hypot(*np.diff(np.vstack([P, P[:1]]), axis=0).T)))
    # Distance samples every s0/2 along the wall (a sparse sampling makes the wall cells far larger than s0)
    gmsh.model.mesh.field.setNumber(f1, "Sampling", int(perim / (0.5 * s0)) if smooth else max(4, int(perim / len(curves) / (0.5 * s0)) + 2))
    f2 = gmsh.model.mesh.field.add("MathEval")
    gmsh.model.mesh.field.setString(f2, "F", "%g + %g*F%d" % (s0, g, f1))
    f3 = gmsh.model.mesh.field.add("MathEval")
    gmsh.model.mesh.field.setString(f3, "F", "%g" % (0.08 * Rf))
    fm = gmsh.model.mesh.field.add("Min"); gmsh.model.mesh.field.setNumbers(fm, "FieldsList", [f2, f3])
    gmsh.model.mesh.field.setAsBackgroundMesh(fm)
    for k, v in (("Mesh.MeshSizeFromPoints", 0), ("Mesh.MeshSizeFromCurvature", 0), ("Mesh.MeshSizeExtendFromBoundary", 0),
                 ("Mesh.Algorithm", 5), ("Mesh.MshFileVersion", 2.2), ("General.NumThreads", 1)):
        gmsh.option.setNumber(k, v)
    dz = 0.1 * chord
    ex = geo.extrude([(2, surf)], 0, 0, dz, numElements=[1], recombine=True)
    geo.synchronize()
    back = ex[0][1]; vol = ex[1][1]
    side = [e[1] for e in ex[2:]]
    nfar = 4
    gmsh.model.addPhysicalGroup(2, [surf], name="front")
    gmsh.model.addPhysicalGroup(2, [back], name="back")
    gmsh.model.addPhysicalGroup(2, side[:nfar], name="farfield")
    gmsh.model.addPhysicalGroup(2, side[nfar:], name="wall")
    gmsh.model.addPhysicalGroup(3, [vol], name="fluid")
    t0 = time.time()
    gmsh.model.mesh.generate(3)
    ncell = len(gmsh.model.mesh.getElements(3)[1][0])
    gmsh.write(os.path.join(case, "sec.msh"))
    gmsh.finalize()
    return ncell, dz, time.time() - t0


def sh(cmd, case, log):
    with open(os.path.join(case, log), "w") as f:
        r = subprocess.run(". /usr/share/openfoam/etc/bashrc >/dev/null 2>&1; " + cmd, shell=True, cwd=case, stdout=f,
                           stderr=subprocess.STDOUT, executable="/bin/bash")
    if r.returncode:
        raise RuntimeError("%s failed in %s (see %s)" % (cmd, case, log))


def write(case, rel, txt):
    p = os.path.join(case, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(txt)


HDR = "FoamFile { version 2.0; format ascii; class %s; object %s; }\n"


def setup(case, chord_mm, dz_mm, W, alpha_deg, niter=NITER, model="SST", Tu=0.01, ks=None):
    c, dz = chord_mm * 1e-3, dz_mm * 1e-3
    a = math.radians(alpha_deg)
    U = (W * math.cos(a), W * math.sin(a), 0.0)
    k = 1.5 * (Tu * W) ** 2
    om = k / (10 * NU)
    bf = "front { type empty; } back { type empty; }"
    write(case, "constant/transportProperties", HDR % ("dictionary", "transportProperties") + "transportModel Newtonian;\nnu %g;\n" % NU)
    write(case, "constant/turbulenceProperties", HDR % ("dictionary", "turbulenceProperties") +
          "simulationType RAS;\nRAS { RASModel %s; turbulence on; printCoeffs off; }\n"
          % {"SSTLM": "kOmegaSSTLM", "SA": "SpalartAllmaras"}.get(model, "kOmegaSST"))
    if model == "SA":        # fully turbulent: nuTilda = 3 nu at the far field, 0 at the wall (Spalart-Allmaras practice)
        write(case, "0/nuTilda", HDR % ("volScalarField", "nuTilda") + "dimensions [0 2 -1 0 0 0 0];\ninternalField uniform %g;\n"
              "boundaryField { farfield { type inletOutlet; inletValue uniform %g; value uniform %g; }"
              " wall { type fixedValue; value uniform 0; } %s }\n" % (3 * NU, 3 * NU, 3 * NU, bf))
    if model == "SSTLM":     # Langtry-Menter transition: freestream Re_theta_t from Tu (Langtry & Menter 2009, Tu <= 1.3%)
        tu = 100 * Tu
        ret = 1173.51 - 589.428 * tu + 0.2196 / tu ** 2
        for fld, val in (("ReThetat", ret), ("gammaInt", 1.0)):
            write(case, "0/" + fld, HDR % ("volScalarField", fld) + "dimensions [0 0 0 0 0 0 0];\ninternalField uniform %g;\n"
                  "boundaryField { farfield { type inletOutlet; inletValue uniform %g; value uniform %g; }"
                  " wall { type zeroGradient; } %s }\n" % (val, val, val, bf))
    bf = "front { type empty; } back { type empty; }"
    write(case, "0/U", HDR % ("volVectorField", "U") + "dimensions [0 1 -1 0 0 0 0];\ninternalField uniform (%g %g 0);\n"
          "boundaryField { farfield { type freestreamVelocity; freestreamValue uniform (%g %g 0); }"
          " wall { type noSlip; } %s }\n" % (U[0], U[1], U[0], U[1], bf))
    write(case, "0/p", HDR % ("volScalarField", "p") + "dimensions [0 2 -2 0 0 0 0];\ninternalField uniform 0;\n"
          "boundaryField { farfield { type freestreamPressure; freestreamValue uniform 0; } wall { type zeroGradient; } %s }\n" % bf)
    write(case, "0/k", HDR % ("volScalarField", "k") + "dimensions [0 2 -2 0 0 0 0];\ninternalField uniform %g;\n"
          "boundaryField { farfield { type inletOutlet; inletValue uniform %g; value uniform %g; }"
          " wall { type kqRWallFunction; value uniform 1e-12; } %s }\n" % (k, k, k, bf))
    write(case, "0/omega", HDR % ("volScalarField", "omega") + "dimensions [0 0 -1 0 0 0 0];\ninternalField uniform %g;\n"
          "boundaryField { farfield { type inletOutlet; inletValue uniform %g; value uniform %g; }"
          " wall { type omegaWallFunction; value uniform %g; } %s }\n" % (om, om, om, om, bf))
    write(case, "0/nut", HDR % ("volScalarField", "nut") + "dimensions [0 2 -1 0 0 0 0];\ninternalField uniform %g;\n"
          "boundaryField { farfield { type calculated; value uniform %g; }"
          " wall { %s } %s }\n" % (10 * NU, 10 * NU,
          "type nutUSpaldingWallFunction; value uniform 0;" if ks is None else
          ("type nutkWallFunction; value uniform 0;" if ks <= 0 else
           "type nutkRoughWallFunction; Ks uniform %g; Cs uniform 0.5; value uniform 0;" % ks), bf))
    write(case, "system/controlDict", HDR % ("dictionary", "controlDict") +
          "application simpleFoam;\nstartFrom startTime;\nstartTime 0;\nstopAt endTime;\nendTime %d;\ndeltaT 1;\n"
          "writeControl timeStep;\nwriteInterval %d;\npurgeWrite %d;\nwriteFormat ascii;\nwritePrecision 8;\nrunTimeModifiable false;\n"
          "functions { }\n"
          % (niter, NSNAP_EVERY, NSNAP))
    write(case, "system/fvSchemes", HDR % ("dictionary", "fvSchemes") +
          "ddtSchemes { default steadyState; }\ngradSchemes { default cellLimited Gauss linear 1; }\n"
          "divSchemes { default none; div(phi,U) bounded Gauss linearUpwind grad(U); div(phi,k) bounded Gauss upwind;"
          " div(phi,omega) bounded Gauss upwind; div(phi,nuTilda) bounded Gauss linearUpwind grad(nuTilda); div(phi,ReThetat) bounded Gauss upwind; div(phi,gammaInt) bounded Gauss upwind;"
          " div((nuEff*dev2(T(grad(U))))) Gauss linear; }\n"
          "laplacianSchemes { default Gauss linear limited corrected 0.5; }\ninterpolationSchemes { default linear; }\n"
          "snGradSchemes { default limited corrected 0.5; }\nwallDist { method meshWave; }\n")
    write(case, "system/fvSolution", HDR % ("dictionary", "fvSolution") +
          "solvers { p { solver GAMG; smoother GaussSeidel; tolerance 1e-8; relTol 0.05; }\n"
          " \"(U|k|omega|nuTilda|ReThetat|gammaInt)\" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-9; relTol 0.1; } }\n"
          "SIMPLE { nNonOrthogonalCorrectors 1; consistent yes; residualControl { p 1e-6; U 1e-7; \"(k|omega|nuTilda)\" 1e-7; } }\n"
          "relaxationFactors { equations { U 0.7; \".*\" 0.6; } fields { p 0.4; } }\n")


def run(case, poly_mm, chord, W, alpha_deg, smooth=True, s0=0.004, g=0.18, niter=NITER, model="SST", ks=None):
    if os.path.isdir(case):
        shutil.rmtree(case)
    ncell, dz, tm = mesh(poly_mm, chord, case, s0=s0, g=g, smooth=smooth)
    setup(case, chord, dz, W, alpha_deg, niter, model, ks=ks)
    json.dump(dict(W=W, alpha=alpha_deg, chord=chord, dz=dz, ncell=ncell), open(os.path.join(case, "meta.json"), "w"))
    sh("gmshToFoam sec.msh -case .", case, "log.gmshToFoam")
    sh("transformPoints -scale '(0.001 0.001 0.001)' -case .", case, "log.transform")
    for p, t in (("front", "empty"), ("back", "empty"), ("wall", "wall"), ("farfield", "patch")):
        sh("foamDictionary -entry entry0/%s/type -set %s constant/polyMesh/boundary" % (p, t), case, "log.fd_" + p)
    t0 = time.time()
    sh("simpleFoam -case .", case, "log.simpleFoam")
    return dict(ncell=ncell, mesh_s=tm, solve_s=time.time() - t0, **coeffs(case))


def _read_list(path, dtype=float, vec=False):
    txt = open(path).read()
    body = txt[txt.index("FoamFile"):]
    body = body[body.index("}") + 1:]
    import re
    m = re.search(r"\n(\d+)\s*\n\(", body)
    n = int(m.group(1)); start = m.end()
    end = body.rindex(")")
    chunk = body[start:end]
    if vec:
        a = np.array(chunk.replace("(", " ").replace(")", " ").split(), dtype=dtype)
        return a.reshape(n, -1)
    return np.array(chunk.split(), dtype=dtype)[:n]


def _read_faces(path):
    txt = open(path).read()
    body = txt[txt.index("FoamFile"):]; body = body[body.index("}") + 1:]
    import re
    m = re.search(r"\n(\d+)\s*\n\(", body); n = int(m.group(1))
    out = []
    for mm in re.finditer(r"(\d+)\(([\d ]+)\)", body[m.end():]):
        out.append([int(v) for v in mm.group(2).split()])
        if len(out) == n:
            break
    return out


def _patch(case, name):
    import re
    b = open(os.path.join(case, "constant/polyMesh/boundary")).read()
    blk = b[b.index(name):]
    nF = int(re.search(r"nFaces\s+(\d+);", blk).group(1)); sF = int(re.search(r"startFace\s+(\d+);", blk).group(1))
    return sF, nF


def _field_internal(path, vec=False):
    import re
    txt = open(path).read()
    m = re.search(r"internalField\s+nonuniform\s+List<\w+>\s*(\d+)\s*\(", txt)
    n = int(m.group(1)); i = m.end(); j = txt.index("\n)", i)
    chunk = txt[i:j]
    if vec:
        return np.array(chunk.replace("(", " ").replace(")", " ").split(), float).reshape(n, 3)
    return np.array(chunk.split(), float)


def _field_patch(path, patch, n):
    import re
    txt = open(path).read()
    blk = txt[txt.index("boundaryField"):]; blk = blk[blk.index(patch):]
    m = re.search(r"value\s+nonuniform\s+List<scalar>\s*(\d+)\s*\(", blk[:2000000])
    if m and m.start() < blk.index("}"):
        k = m.end(); j = blk.index(")", k)
        return np.array(blk[k:j].split(), float)
    m = re.search(r"value\s+uniform\s+([\d.eE+-]+)", blk)
    return np.full(n, float(m.group(1)) if m else 0.0)


def coeffs(case, W=None, alpha_deg=None, chord_mm=None, dz_mm=None):
    """Integrate wall pressure and shear (first cell) from the last NSNAP snapshots."""
    meta = json.load(open(os.path.join(case, "meta.json")))
    W, a, c, dz = meta["W"], math.radians(meta["alpha"]), meta["chord"] * 1e-3, meta["dz"] * 1e-3
    pm = os.path.join(case, "constant/polyMesh")
    P = _read_list(os.path.join(pm, "points"), vec=True)
    F = _read_faces(os.path.join(pm, "faces"))
    own = _read_list(os.path.join(pm, "owner"), dtype=int)
    nei = _read_list(os.path.join(pm, "neighbour"), dtype=int)
    sF, nF = _patch(case, "wall")
    # cell centres of the wall cells (vertex average of the cell's faces)
    cells = own[sF:sF + nF]
    want = set(cells.tolist()); pts_of = {ci: set() for ci in want}
    for fi, ci in enumerate(own):
        if ci in want:
            pts_of[ci].update(F[fi])
    for fi, ci in enumerate(nei):
        if ci in want:
            pts_of[ci].update(F[fi])
    Cc = np.array([P[list(pts_of[ci])].mean(0) for ci in cells])
    Sf = np.zeros((nF, 3)); Cf = np.zeros((nF, 3))
    for k in range(nF):
        v = P[F[sF + k]]; c0 = v.mean(0); Cf[k] = c0
        s = np.zeros(3)
        for i in range(len(v)):
            s += np.cross(v[i] - c0, v[(i + 1) % len(v)] - c0)
        Sf[k] = 0.5 * s
    nhat = Sf / np.linalg.norm(Sf, axis=1)[:, None]
    dist = np.einsum("ij,ij->i", Cf - Cc, nhat)
    times = sorted([d for d in os.listdir(case) if d.replace(".", "").isdigit() and d != "0"], key=float)[-NSNAP:]
    lift, drag = np.array([-math.sin(a), math.cos(a), 0]), np.array([math.cos(a), math.sin(a), 0])
    q = 0.5 * 1.225 * W * W * c * dz
    res = []
    for t in times:
        p = _field_internal(os.path.join(case, t, "p"))[cells]
        U = _field_internal(os.path.join(case, t, "U"), vec=True)[cells]
        nutw = _field_patch(os.path.join(case, t, "nut"), "wall", nF)
        Ut = U - np.einsum("ij,ij->i", U, nhat)[:, None] * nhat
        tau = 1.225 * (NU + nutw)[:, None] * Ut / dist[:, None]
        Fp = (1.225 * p[:, None] * Sf).sum(0)
        Fv = (tau * np.linalg.norm(Sf, axis=1)[:, None]).sum(0)
        Ft = Fp + Fv
        ustar = np.sqrt(np.linalg.norm(tau, axis=1) / 1.225); yplus = ustar * dist / NU
        res.append((float(t), Ft @ lift / q, Ft @ drag / q, Fp @ drag / q, Fv @ drag / q, float(yplus.mean()), float(yplus.max())))
    R = np.array(res)
    return dict(iters=int(R[-1, 0]), Cl=float(R[:, 1].mean()), Cd=float(R[:, 2].mean()), Cd_p=float(R[:, 3].mean()),
                Cd_f=float(R[:, 4].mean()), Cl_spread=float(np.ptp(R[:, 1])), Cd_spread=float(np.ptp(R[:, 2])),
                yplus_mean=float(R[-1, 5]), yplus_max=float(R[-1, 6]))


if __name__ == "__main__":
    # batch: python3 cfd2d.py cases.json results.jsonl  (each case: name, poly (mm), chord, W, alpha, smooth, s0)
    out = sys.argv[2]
    while True:     # re-read the case list and the results each time, so the queue can be reordered while it runs
        cases = json.load(open(sys.argv[1]))
        done = {json.loads(L)["name"] for L in open(out) if L.strip()} if os.path.exists(out) else set()
        todo = [c for c in cases if c["name"] not in done]
        if not todo:
            break
        cs = todo[0]
        try:
            r = run(os.path.join(os.path.dirname(os.path.abspath(out)), "cases2d", cs["name"]), cs["poly"], cs["chord"],
                    cs["W"], cs["alpha"], cs.get("smooth", True), cs.get("s0", 0.004), cs.get("g", 0.18), cs.get("niter", NITER),
                    cs.get("model", "SST"), cs.get("ks"))
        except Exception as e:
            r = dict(error=str(e))
        r.update({k: v for k, v in cs.items() if k != "poly"})
        with open(out, "a") as f:
            f.write(json.dumps(r) + "\n")
        print(cs["name"], {k: r.get(k) for k in ("Cl", "Cd", "ncell", "solve_s", "error")}, flush=True)
