# Write the v6 rotor FEA surface results (all blades, by cyclic symmetry) as ParaView .vtu files; run after run_v6.py.
import os, math, pickle, numpy as np, meshio
RUN = os.environ.get('FEA_DIR', os.getcwd())
exec(open(RUN + '/_helpers.py').read())
os.makedirs('fea_v6', exist_ok=True)

def surface_vtu(mesh_pkl, jobs, out):
    m = pickle.load(open(RUN + '/' + mesh_pkl, 'rb'))
    X = m['X']; id2i = {t: i for i, t in enumerate(m['ntags'])}; nb = m['nb']
    tris = np.vstack([m['surf'][k][0][:, :3] for k in m['surf'] if k not in ('lo', 'hi')])
    tri_i = np.vectorize(id2i.get)(tris)
    used = np.unique(tri_i); remap = -np.ones(len(X), int); remap[used] = np.arange(len(used))
    loc_tri = remap[tri_i]; P0 = X[used]; fields = {}
    for case, job in jobs:
        fr = read_frd(RUN + '/' + job + '.frd')
        D = [b for b in fr if b[0] == 'DISP'][-1]; S = [b for b in fr if b[0] == 'STRESS'][-1]
        Uf = np.zeros((len(X), 3)); Uf[[id2i[j] for j in D[1]]] = D[2]
        Sf = np.zeros((len(X), 6)); Sf[[id2i[j] for j in S[1]]] = S[2]
        vm, p1, szz = stress_fields(Sf); fields[case] = (Uf[used], vm[used], p1[used], szz[used])
    pts = []; cells = []; pd = {}
    for k in range(nb):
        a = 2 * math.pi * k / nb; R = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
        pts.append(P0 @ R.T); cells.append(loc_tri + k * len(P0))
        for case, (Uu, vm, p1, szz) in fields.items():
            for nm, v in (('U_' + case, Uu @ R.T), ('vonMises_' + case, vm), ('maxPrincipal_' + case, p1), ('Szz_layer_' + case, szz)):
                pd.setdefault(nm, []).append(v)
    pd = {k: np.concatenate(v).astype(np.float32) for k, v in pd.items()}
    mesh = meshio.Mesh(np.vstack(pts).astype(np.float32), [('triangle', np.vstack(cells))], point_data=pd)
    mesh.write(out, compression='zlib')
    print(out, len(mesh.points), 'points', {c: round(float(pd['maxPrincipal_' + c].max()), 1) for c in fields})

if __name__ == '__main__':
    surface_vtu('mesh_A6.pkl', [('hover', 'A6_hover'), ('10kW', 'A6_10kW'), ('proof', 'A6_proof')], 'fea_v6/rotor_A_top_v6_surface.vtu')
    surface_vtu('mesh_B6.pkl', [('hover', 'B6_hover'), ('10kW', 'B6_10kW'), ('proof', 'B6_proof')], 'fea_v6/rotor_B_bottom_v6_surface.vtu')
