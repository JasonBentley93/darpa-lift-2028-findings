# v6 rotor FEA: mesh one-blade sectors of the v6 STEPs (rotor A top, rotor B bottom), solve hover / 10 kW / proof
# (proof = 1.2 x the 10 kW-equivalent speed), same loads, material and constraints as v4 and v5.
import os, json, pickle, re, math, numpy as np, gmsh
RUN = os.environ.get('FEA_DIR', os.getcwd())
exec(open(RUN + '/fea_rotor.py').read())
STEP = os.path.join(U, 'rotors_v6') + os.sep
KEYS = os.environ.get('V6_KEYS', 'AB')
OUTJ = RUN + '/v6_metrics_%s.json' % KEYS

_orig_setNumber = gmsh.option.setNumber
def _setNumber(k, v):            # gmsh's high-order optimiser crashed on rotor A (v5); straighten bad elements instead
    if k == 'Mesh.HighOrderOptimize':
        v = 0
    return _orig_setNumber(k, v)
gmsh.option.setNumber = _setNumber

# gmsh 10-node tet: corners 0-3, mid-side nodes 4:(0,1) 5:(1,2) 6:(2,0) 7:(3,0) 8:(2,3) 9:(1,3)
MID = [(4, 0, 1), (5, 1, 2), (6, 2, 0), (7, 3, 0), (8, 2, 3), (9, 1, 3)]
def straighten(m, elems):
    id2i = {t: i for i, t in enumerate(m['ntags'])}
    for e in elems:
        t = m['tets'][e - 1]
        for k, a, b in MID:
            m['X'][id2i[t[k]]] = 0.5 * (m['X'][id2i[t[a]]] + m['X'][id2i[t[b]]])
def solve_fix(m, job, rpm, tries=6):
    for it in range(tries):
        write_deck(m, RUN + '/' + job + '.inp', rpm)
        rc = run_ccx(job)
        log = open(RUN + '/' + job + '.log').read()
        bad = sorted(set(int(x) for x in re.findall(r'determinant in element\s+(\d+)', log)))
        if rc == 0 and not bad:
            return metrics(m, job)
        if not bad:
            raise RuntimeError(job + ' failed without element errors')
        print('straightening', len(bad), 'elements'); straighten(m, bad)
    raise RuntimeError(job + ' still failing')

meshes = {}
for key, lab in [kl for kl in (('A', 'A_top_CCW'), ('B', 'B_bottom_CW')) if kl[0] in KEYS]:
    pk = RUN + '/mesh_%s6.pkl' % key
    if os.path.exists(pk):
        meshes[key] = pickle.load(open(pk, 'rb'))
    else:
        meshes[key] = mesh_sector(STEP + lab + '.step', key)
        pickle.dump(meshes[key], open(pk, 'wb'))
res = json.load(open(OUTJ)) if os.path.exists(OUTJ) else []
done = {r['job'] for r in res}
for job, key, rpm in (('B6_hover', 'B', 15016.8), ('A6_hover', 'A', 15230.0), ('B6_10kW', 'B', 16545.0),
                      ('A6_10kW', 'A', 16780.0), ('B6_proof', 'B', 1.2 * 16545.0), ('A6_proof', 'A', 1.2 * 16780.0)):
    if job in done or key not in KEYS:
        continue
    r, _ = solve_fix(meshes[key], job, rpm); r['rpm'] = rpm
    print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()})
    res.append(r); json.dump(res, open(OUTJ, 'w'), indent=1, default=float)
[pickle.dump(meshes[k], open(RUN + '/mesh_%s6.pkl' % k, 'wb')) for k in meshes]
print('v6 FEA done')
