import sys, json
sys.path.insert(0,'.')
import fea_struts as F, numpy as np
p = json.loads(sys.argv[1]); stage = sys.argv[2]
for k in ('STRUT_ANG','CH','CH_ANG','WIN','MOTOR_CONTACT'):
    if p.get(k) is not None: p[k] = tuple(p[k])
tag = p['name'] + ('_top' if p['top'] else '_bot')
if stage == 'mesh':
    xyz, T, g = F.mesh(p, 'mesh_%s.npz' % tag); print('nodes', len(xyz))
else:
    d = np.load('mesh_%s.npz' % tag); xyz=d['xyz']; T={k:d[k] for k in ('core','motor','rotor')}
    job = tag if stage=='static' else tag+'_modal'
    F.write_deck(job, xyz, T, float(d['ZR']), F.CASES, modal=(stage=='modal'), nmodes=int(p.get('NMODES',6)), E_petg=float(p.get('E',F.E)),
                 rho_core=float(p.get('RHO',F.RHO)), rotor_rho=float(p.get('ROTOR_RHO',2.82e-9)))
    del xyz, T, d
    rc, dt, tail = F.run_ccx(job); print('ccx', stage, rc, round(dt,1))
    if rc: print(tail)
