"""One-blade cyclic-sector FEA of the 6 in stand rotors (gmsh OCC geometry + CalculiX 2.21), centrifugal + aerodynamic
pressure, geometric nonlinearity. Same sector, constraints, element type and mesh sizes as claude/code/fea/fea_rotor.py
(design log section 13, Dec 7-8), with two differences:
  * geometry: built here in gmsh's OpenCASCADE kernel from the rotor macro's own section functions (conv_sections,
    conv_stations, hub_plan) instead of importing the FreeCAD STEP: one blade + hub, same loft (ThruSections through
    interpolating splines + straight TE segment), same trims and cuts;
  * aerodynamic load: the BEMT model's spanwise thrust and torque distribution at the trimmed point, scaled so each rotor's
    totals match the Dec 7 D0 CFD (A 7.66 N / 0.222 N m, B 5.43 N / 0.182 N m at hover), applied as a chordwise-uniform
    pressure difference: suction side -2/3 dp, pressure side +1/3 dp, dp = force per unit span / chord, scaled with rpm^2
    (the CFD surface-pressure file is on the laptop). Checked against the recorded v6 results before use.
Units: mm, N, MPa, tonne/mm^3, s."""
import os, sys, math, time, re, json, subprocess, pickle
import numpy as np
import gmsh

TET_MAP = [0, 1, 2, 3, 4, 5, 6, 7, 9, 8]
FACES = [(0, 1, 2), (0, 3, 1), (1, 3, 2), (2, 3, 0)]
MID = [(4, 0, 1), (5, 1, 2), (6, 2, 0), (7, 3, 0), (8, 2, 3), (9, 1, 3)]
CFD_TOT = {"A": dict(T=7.66, Q=0.222, rpm=15230.0), "B": dict(T=5.43, Q=0.182, rpm=15016.8)}
FIXZ = {"A": (-3.3, 3.7), "B": (-10.7, -3.7)}
ROTCFG = {"A": dict(nb=4, chord_R=0.168, th75=25.5, sgn=1.0, pocket=-1),
          "B": dict(nb=8, chord_R=0.112, th75=22.5, sgn=-1.0, pocket=+1)}

MATERIALS = {
    # E (MPa, X-Y), nu, rho (t/mm^3), strength X-Y and Z (MPa, tensile), source
    "PETG_HF": dict(E=1810.0, nu=0.38, rho=1.28e-9, sxy=34.0, sz=23.0, src="Bambu PETG HF TDS (as Dec 7 FEA)"),
    "PAHT_CF": dict(E=3860.0, nu=0.35, rho=1.06e-9, sxy=92.0, sz=47.0,
                    src="Bambu PAHT-CF TDS v3 (dry, annealed): E X-Y 3860, tensile X-Y 92, Z 47 MPa; nu assumed 0.35"),
}


def load_macro(path, **over):
    os.environ["DLC_GEOM_TEST"] = "1"
    g = {"__name__": "macro"}
    exec(open(path).read(), g)
    g.update(over)
    return g


def build_sector(M, key, h_blade=0.45, h_hub=1.5):
    c = ROTCFG[key]; nb = c["nb"]
    rf = M["ROOT_FILLET"].get(nb, 0.0)
    stations = M["conv_stations"](rf)
    secs = M["conv_sections"](c["chord_R"], c["th75"], c["sgn"], rf, stations, c["pocket"])
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0); gmsh.model.add(key)
    occ = gmsh.model.occ
    wires = []
    for pts in secs:
        tags = [occ.addPoint(*p) for p in pts]
        sp = occ.addSpline(tags)
        ln = occ.addLine(tags[-1], tags[0])
        wires.append(occ.addWire([sp, ln]))
    blade = occ.addThruSections(wires, makeSolid=True, makeRuled=False)
    R_TIP, HUB_R = M["R_TIP"], M["HUB_R"]
    cyl = occ.addCylinder(0, 0, -100, 0, 0, 200, R_TIP)
    bl, _ = occ.intersect(blade, [(3, cyl)])
    H, pocket, web, cb = M["hub_plan"](*M["HUB_ENVELOPE"])
    zb = M["HUB_ENVELOPE"][0] - M["HUB_MARGIN"]; zt = zb + H
    long_hub = occ.addCylinder(0, 0, zb - 10, 0, 0, H + 20, HUB_R)
    fu, _ = occ.fuse([(3, long_hub)], bl)
    lim = occ.addCylinder(0, 0, zb, 0, 0, H, R_TIP + 5)
    fu, _ = occ.intersect(fu, [(3, lim)])
    cut = [occ.addCylinder(0, 0, zb - 1, 0, 0, H + 2, M["BORE_D"] / 2)]
    if c["pocket"] < 0:
        cut.append(occ.addCylinder(0, 0, zb - 1, 0, 0, pocket + 1, M["POCKET_D"] / 2))
        if cb > 0: cut.append(occ.addCylinder(0, 0, zt - cb, 0, 0, cb + 1, M["NUT_CB_D"] / 2))
    else:
        cut.append(occ.addCylinder(0, 0, zt - pocket, 0, 0, pocket + 1, M["POCKET_D"] / 2))
        if cb > 0: cut.append(occ.addCylinder(0, 0, zb - 1, 0, 0, cb + 1, M["NUT_CB_D"] / 2))
    fu, _ = occ.cut(fu, [(3, t) for t in cut])
    occ.synchronize()
    vols = gmsh.model.getEntities(3)
    full_vol = sum(occ.getMass(3, v[1]) for v in vols)
    # blade azimuth: centroid of the blade outside the hub
    bx, by = [], []
    for pts in secs:
        for p in pts:
            if math.hypot(p[0], p[1]) > HUB_R + 3:
                bx.append(p[0]); by.append(p[1])
    centre = math.atan2(np.mean(by), np.mean(bx))
    dphi = 2 * math.pi / nb; phi0 = centre - dphi / 2
    wedge = occ.addCylinder(0, 0, -20, 0, 0, 40, 100, angle=dphi)
    occ.rotate([(3, wedge)], 0, 0, 0, 0, 0, 1, phi0)
    occ.intersect(vols, [(3, wedge)])
    occ.synchronize()
    vols = gmsh.model.getEntities(3); assert len(vols) == 1, vols
    sec_vol = occ.getMass(3, vols[0][1])
    hub_only = (math.pi * HUB_R ** 2 * H - math.pi * (M["BORE_D"] / 2) ** 2 * H - math.pi * (M["POCKET_D"] / 2) ** 2 * pocket
                - (math.pi * (M["NUT_CB_D"] / 2) ** 2 - math.pi * (M["BORE_D"] / 2) ** 2) * cb) / nb
    info = {}
    for d, f in gmsh.model.getBoundary(vols, oriented=False):
        cm = occ.getCenterOfMass(2, f); t = gmsh.model.getType(2, f); r = math.hypot(cm[0], cm[1]); ang = math.atan2(cm[1], cm[0])
        da = lambda a, b: abs((a - b + math.pi) % (2 * math.pi) - math.pi)
        if t == "Plane" and da(ang, phi0) < 1e-3 and r > 1: k = "lo"
        elif t == "Plane" and da(ang, phi0 + dphi) < 1e-3 and r > 1: k = "hi"
        elif t == "Cylinder" and r < 3.0: k = "bore"
        elif t == "Plane" and any(abs(cm[2] - z) < 0.05 for z in FIXZ[key]): k = "clamp"
        else: k = "wet"
        info.setdefault(k, []).append(f)
    assert len(info["lo"]) == 1 and len(info["hi"]) == 1 and len(info["clamp"]) == 2, {k: len(v) for k, v in info.items()}
    R = [math.cos(dphi), -math.sin(dphi), 0, 0, math.sin(dphi), math.cos(dphi), 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]
    gmsh.model.mesh.setPeriodic(2, info["hi"], info["lo"], R)

    def rmax(f):
        bb = gmsh.model.getBoundingBox(2, f); return max(abs(x) for x in bb[:2] + bb[3:5])
    bl_f = [f for f in info["wet"] if rmax(f) > 25]
    fd = gmsh.model.mesh.field.add("Distance"); gmsh.model.mesh.field.setNumbers(fd, "SurfacesList", bl_f)
    gmsh.model.mesh.field.setNumber(fd, "Sampling", 60)
    ft = gmsh.model.mesh.field.add("Threshold"); gmsh.model.mesh.field.setNumber(ft, "InField", fd)
    for k_, v_ in (("SizeMin", h_blade), ("SizeMax", h_hub), ("DistMin", 1.0), ("DistMax", 5.0)):
        gmsh.model.mesh.field.setNumber(ft, k_, v_)
    gmsh.model.mesh.field.setAsBackgroundMesh(ft)
    for k_, v_ in (("Mesh.MeshSizeFromPoints", 0), ("Mesh.MeshSizeFromCurvature", 0), ("Mesh.MeshSizeExtendFromBoundary", 0),
                   ("Mesh.ElementOrder", 2), ("Mesh.SecondOrderLinear", 0), ("Mesh.HighOrderOptimize", 0),
                   ("Mesh.Algorithm3D", 10), ("General.NumThreads", 2)):
        gmsh.option.setNumber(k_, v_)
    t0 = time.time(); gmsh.model.mesh.generate(3)
    ntags, coord, _ = gmsh.model.mesh.getNodes(); X = coord.reshape(-1, 3)
    et, _, en = gmsh.model.mesh.getElements(3, vols[0][1]); i = list(et).index(11)
    tets = np.array(en[i]).reshape(-1, 10).astype(np.int64)
    surf = {}
    for k, fl_ in info.items():
        tris = []; nodes = set()
        for f in fl_:
            t_, _, e2 = gmsh.model.mesh.getElements(2, f); j = list(t_).index(9)
            tris.append(np.array(e2[j]).reshape(-1, 6).astype(np.int64))
            nn, _, _ = gmsh.model.mesh.getNodes(2, f, includeBoundary=True); nodes |= set(nn.astype(np.int64).tolist())
        surf[k] = (np.vstack(tris), np.array(sorted(nodes)))
    gmsh.finalize()
    return dict(key=key, ntags=ntags.astype(np.int64), X=X, tets=tets, surf=surf, nb=nb, centre=centre,
                full_vol=full_vol, sector_vol=sec_vol, rotor_vol=(sec_vol * nb), mesh_s=time.time() - t0,
                secs_r=[pts[0][1] for pts in secs], chord_R=ROTCFG[key]["chord_R"], th75=ROTCFG[key]["th75"],
                sgn=ROTCFG[key]["sgn"], R_TIP=R_TIP, HUB_R=HUB_R, M_TAPER=(M["TAPER_ROOT"], M["TAPER_TIP"]))


def face_index(tets):
    d = {}
    for e, t in enumerate(tets):
        for k, (a, b, c) in enumerate(FACES):
            d[tuple(sorted((t[a], t[b], t[c])))] = (e, k)
    return d


def aero_dist(key, bemt):
    """Per-blade normal force per unit span (N/mm) vs r (mm) at the BEMT hover trim, scaled to the CFD totals."""
    r = np.array(bemt["r"]) * 1000; dr = np.gradient(r)
    dT = np.array(bemt["dT"]); dQ = np.array(bemt["dQ"])
    sT = CFD_TOT[key]["T"] / dT.sum(); sQ = CFD_TOT[key]["Q"] / dQ.sum()
    nb = ROTCFG[key]["nb"]
    fax = sT * dT / nb / dr                       # N/mm, axial
    ftan = sQ * dQ / nb / (r / 1000) / dr         # N/mm, tangential (dQ in N m)
    return r, np.hypot(fax, ftan)


def write_deck(m, path, rpm, mat, bemt, nl=True):
    key = m["key"]; ntags, X, tets = m["ntags"], m["X"], m["tets"]
    fidx = face_index(tets); id2i = {t: i for i, t in enumerate(ntags)}
    sc = (rpm / CFD_TOT[key]["rpm"]) ** 2
    rr, fn = aero_dist(key, bemt)
    R_TIP, HUB_R = m["R_TIP"], m["HUB_R"]
    tr, cr = m["M_TAPER"]
    c_rect = m["chord_R"] * R_TIP
    tri = m["surf"]["wet"][0]
    P0 = X[np.vectorize(id2i.get)(tri[:, 0])]; P1 = X[np.vectorize(id2i.get)(tri[:, 1])]; P2 = X[np.vectorize(id2i.get)(tri[:, 2])]
    cen = (P0 + P1 + P2) / 3; nrm = np.cross(P1 - P0, P2 - P0); nrm /= np.linalg.norm(nrm, axis=1)[:, None]
    # outward normal check: tet face order gives outward normals for gmsh boundary tris? orient by blade-local section normal
    rad = np.hypot(cen[:, 0], cen[:, 1])
    loads = []
    cphi, sphi = math.cos(m["centre"] - math.pi / 2), math.sin(m["centre"] - math.pi / 2)
    for k_ in range(len(tri)):
        r = rad[k_]
        if r < HUB_R + 0.3 or r > R_TIP - 0.05:
            continue
        x = r / R_TIP; xh = HUB_R / R_TIP
        f = (x - xh) / (1 - xh); chord = (tr + (cr - tr) * f) * c_rect
        th = math.atan(math.tan(math.radians(m["th75"])) * 0.75 / x)
        # section normal (suction side) in the blade-local frame (blade along +Y), rotated to the face's azimuth
        az = math.atan2(cen[k_, 1], cen[k_, 0]) - math.pi / 2
        nl_ = np.array([m["sgn"] * math.sin(th), 0.0, math.cos(th)])
        nsec = np.array([nl_[0] * math.cos(az) - nl_[1] * math.sin(az), nl_[0] * math.sin(az) + nl_[1] * math.cos(az), nl_[2]])
        dp = float(np.interp(r, rr, fn)) / chord * sc
        e, kf = fidx[tuple(sorted(tri[k_, :3]))]
        # outward normal of the tet face = away from the tet's 4th node
        t = tets[e]; opp = X[id2i[t[[i for i in range(4) if i not in FACES[kf]][0]]]]
        n_out = nrm[k_] if np.dot(nrm[k_], cen[k_] - opp) > 0 else -nrm[k_]
        dd = float(np.dot(n_out, nsec))
        if dd > 0.5:      # suction side: p = -2/3 dp (outward pull)
            loads.append((e + 1, kf + 1, -2.0 / 3.0 * dp))
        elif dd < -0.5:   # pressure side: p = +1/3 dp
            loads.append((e + 1, kf + 1, 1.0 / 3.0 * dp))
    slave = set(m["surf"]["hi"][1].tolist())
    fix = np.unique(np.concatenate([m["surf"][k][1] for k in ("bore", "clamp")])); fix = [n for n in fix if n not in slave]
    with open(path, "w") as f:
        f.write("*HEADING\nrotor %s %g rpm\n*NODE, NSET=NALL\n" % (key, rpm))
        for t, x in zip(ntags, X): f.write("%d,%.6f,%.6f,%.6f\n" % (t, *x))
        f.write("*ELEMENT, TYPE=C3D10, ELSET=EALL\n")
        for e, t in enumerate(tets[:, TET_MAP]): f.write("%d," % (e + 1) + ",".join(str(n) for n in t) + "\n")
        for nm, arr in (("NFIX", fix), ("NSLAVE", sorted(slave))):
            f.write("*NSET, NSET=%s\n" % nm)
            for i in range(0, len(arr), 12): f.write(",".join(str(n) for n in arr[i:i + 12]) + "\n")
        f.write("*SURFACE, NAME=SSLAVE, TYPE=NODE\nNSLAVE\n*SURFACE, NAME=SMASTER\n")
        for trm in m["surf"]["lo"][0]:
            e, k = fidx[tuple(sorted(trm[:3]))]; f.write("%d,S%d\n" % (e + 1, k + 1))
        f.write("*TIE, NAME=CYC, CYCLIC SYMMETRY\nSSLAVE, SMASTER\n*CYCLIC SYMMETRY MODEL, N=%d, NGRAPH=1, TIE=CYC\n0.,0.,0.,0.,0.,1.\n" % m["nb"])
        f.write("*MATERIAL, NAME=MAT\n*ELASTIC\n%g,%g\n*DENSITY\n%g\n*SOLID SECTION, ELSET=EALL, MATERIAL=MAT\n*BOUNDARY\nNFIX,1,3\n"
                % (mat["E"], mat["nu"], mat["rho"]))
        f.write("*STEP, NLGEOM, INC=200\n*STATIC\n1.0,1.0,1e-5,1.0\n" if nl else "*STEP\n*STATIC\n")
        f.write("*DLOAD\nEALL,CENTRIF,%.6e,0.,0.,0.,0.,0.,1.\n" % ((rpm * 2 * math.pi / 60) ** 2))
        for l in loads: f.write("%d,P%d,%.6e\n" % l)
        f.write("*NODE FILE\nU\n*EL FILE\nS\n*END STEP\n")
    return len(loads), len(tri)


def run_ccx(run, job):
    t0 = time.time()
    r = subprocess.run(["ccx", "-i", job], cwd=run, capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS="2", CCX_NPROC_EQUATION_SOLVER="2", CCX_NPROC_STIFFNESS="2"))
    open(os.path.join(run, job + ".log"), "w").write(r.stdout + r.stderr)
    return r.returncode, time.time() - t0


def read_frd(path):
    blocks = []; cur = None
    with open(path) as f:
        for L in f:
            if L.startswith(" -4"):
                cur = {"name": L[3:13].strip(), "ids": [], "vals": []}; blocks.append(cur); continue
            if cur is not None and L.startswith(" -1"):
                cur["ids"].append(int(L[3:13])); n = (len(L.rstrip("\n")) - 13) // 12
                cur["vals"].append([float(L[13 + 12 * k:25 + 12 * k]) for k in range(n)])
            elif L.startswith(" -3"):
                cur = None
    return [(b["name"], np.array(b["ids"]), np.array(b["vals"])) for b in blocks]


def stress_fields(S):
    xx, yy, zz, xy, yz, zx = S.T
    vm = np.sqrt(0.5 * ((xx - yy) ** 2 + (yy - zz) ** 2 + (zz - xx) ** 2) + 3 * (xy ** 2 + yz ** 2 + zx ** 2))
    T = np.zeros((len(S), 3, 3)); T[:, 0, 0] = xx; T[:, 1, 1] = yy; T[:, 2, 2] = zz
    T[:, 0, 1] = T[:, 1, 0] = xy; T[:, 1, 2] = T[:, 2, 1] = yz; T[:, 0, 2] = T[:, 2, 0] = zx
    ev = np.linalg.eigvalsh(T); return vm, ev[:, 2], zz


def metrics(m, run, job):
    from scipy.spatial import cKDTree
    X = m["X"]; id2i = {t: i for i, t in enumerate(m["ntags"])}; fr = read_frd(os.path.join(run, job + ".frd"))
    D = [b for b in fr if b[0] == "DISP"][-1]; S = [b for b in fr if b[0] == "STRESS"][-1]
    Uf = np.zeros((len(X), 3)); Uf[[id2i[j] for j in D[1]]] = D[2][:, :3]
    Sf = np.zeros((len(X), 6)); Sf[[id2i[j] for j in S[1]]] = S[2][:, :6]
    vm, p1, szz = stress_fields(Sf); r = np.hypot(X[:, 0], X[:, 1]); th = np.arctan2(X[:, 1], X[:, 0])
    ur = Uf[:, 0] * np.cos(th) + Uf[:, 1] * np.sin(th)
    clamp = np.zeros(len(X), bool); clamp[[id2i[j] for j in np.concatenate([m["surf"]["bore"][1], m["surf"]["clamp"][1]])]] = True
    d, _ = cKDTree(X[clamp]).query(X); jn = (r <= 30) & (d > 1.0); bl = r > 30; i = int(np.argmax(np.where(jn, p1, -1e9)))
    tip = r > m["R_TIP"] - 0.33
    return dict(job=job, nodes=len(X), blade_p1=float(p1[bl].max()), junc_p1=float(p1[jn].max()),
                junc_p1_999=float(np.percentile(p1[jn], 99.9)), junc_vm=float(vm[jn].max()), szz=float(szz[jn].max()),
                peak_at=[round(float(r[i]), 1), round(math.degrees(th[i]), 1), round(float(X[i, 2]), 1)],
                tip_growth=float(ur[tip].max()), tip_flap=float(Uf[tip, 2].max()))


def straighten(m, elems):
    id2i = {t: i for i, t in enumerate(m["ntags"])}
    for e in elems:
        t = m["tets"][e - 1]
        for k, a, b in MID:
            m["X"][id2i[t[k]]] = 0.5 * (m["X"][id2i[t[a]]] + m["X"][id2i[t[b]]])


def solve(m, run, job, rpm, mat, bemt, tries=6):
    for it in range(tries):
        nl, nw = write_deck(m, os.path.join(run, job + ".inp"), rpm, mat, bemt)
        rc, ts = run_ccx(run, job)
        log = open(os.path.join(run, job + ".log")).read()
        bad = sorted(set(int(x) for x in re.findall(r"determinant in element\s+(\d+)", log)))
        if rc == 0 and not bad and os.path.exists(os.path.join(run, job + ".frd")):
            out = metrics(m, run, job); out.update(rpm=rpm, loaded_faces=nl, wet_faces=nw, ccx_s=round(ts, 1)); return out
        if not bad:
            raise RuntimeError(job + " failed: " + log[-400:])
        straighten(m, bad)
    raise RuntimeError(job + " still failing")
