"""fea_struts.py - FEA of one core half of the 6 in stand nacelle (struts, motor plate, centre-body shell, duct wall) in PETG HF.
Geometry rebuilt in gmsh/OCC from the DLC_6in_Nacelle.FCMacro parameters. Local coords: joint face z = 0, motor on the z = T_PLATE face.
Bottom half = same local shape with the lead window at 120 deg and the rotor plane at 20.8 mm (the macro mirrors it about z = 0).
Motor + rotor = stiff column bonded to the plate on the motor-base annulus (r 5-11.5 mm); loads applied on the column section at the rotor plane.
Fixed at the joint flange (r >= 82 mm on z = 0). Units mm, N, MPa, t/mm^3. CalculiX 2.24, C3D10.
Dec 20, 2026 (design log section 13, "Strut FEA"). Needs gmsh (python-gmsh), numpy and ccx on PATH; about 16 GB RAM for the modal runs.
Run one stage per process (frees gmsh/ccx memory):  python drive.py '<json params>' mesh|static|modal
Variants used (BASE plus):  baseline = BASE;  ch_only = WIN None;  boss = BOSS dict(w=21, r1=24, r2=36, z=14), WIN_Z0 4;
  final (recommended) = boss + STRUT_HALF 13;  boss_d13_t9 = final + STRUT_T 9, BOSS w 23;  bottom halves: top False;
  modes with realistic rotor inertia: ROTOR_R 48, ROTOR_RHO 3.534e-10 (22 g);  PAHT-CF core: E 3860, RHO 1.06e-9.
Post-process: R = analyse(tag, 'mesh_<tag>.npz'); full_throttle(R, top) -> worst rotor-plane motion and stresses."""
import gmsh, numpy as np, math, os, subprocess, time
E, NU, RHO = 1810.0, 0.38, 1.28e-9          # PETG HF, Bambu datasheet X-Y (as the Dec 7 FEA)
STR_XY, STR_Z = 34.0, 23.0
TET_MAP = [0,1,2,3,4,5,6,7,9,8]
RI = 76.2; R_TIP = RI/1.0075; HUB_R = 0.26*R_TIP
BASE = dict(name='baseline', top=True, WALL=4.0, JF_R=94.0, JF_T=6.0, EF_R=90.0, EF_T=6.0, T_PLATE=4.0,
            SHELL_RI=18.0, SHELL_TOP=15.0, STRUT_ANG=(0.0,120.0,240.0), STRUT_HALF=11.0, STRUT_T=7.0,
            STRUT_R0=18.5, CH=(3.0,4.0), CH_ANG=(0.0,120.0), CH_R0=13.0,
            WIN=(15.5,21.5,16.0,12.0), WIN_Z0=-1.0, WIN_ANG=None, CENTRE_HOLE=10.0, MOUNT_R=9.5, MOUNT_D=3.4, MOUNT_N=8,
            MOTOR_CONTACT=(5.0,11.5), H_MOTOR=20.5, HUB_TOP=33.1, BOSS=None, H=1.2)

def prism(occ, pts, z0, z1):
    """vertical prism from a plan polygon [(x,y),...]"""
    P = [occ.addPoint(x,y,z0) for x,y in pts]
    L = [occ.addLine(P[i],P[(i+1)%len(P)]) for i in range(len(P))]
    s = occ.addPlaneSurface([occ.addCurveLoop(L)])
    ex = occ.extrude([(2,s)],0,0,z1-z0)
    return [e for e in ex if e[0]==3]

def geom(p):
    occ = gmsh.model.occ
    RO = RI + p['WALL']; top = p['top']
    ZR = 27.8 if top else 20.8; L = ZR + 15.0
    win_ang = p['WIN_ANG'] if p['WIN_ANG'] is not None else (0.0 if top else 120.0)
    ch = p['EF_R'] - RO
    prof = [(RI,0),(p['JF_R'],0),(p['JF_R'],p['JF_T']),(RO,p['JF_T']),(RO,L-p['EF_T']-ch),(p['EF_R'],L-p['EF_T']),(p['EF_R'],L),(RI,L)]
    pts = [occ.addPoint(r,0,z) for r,z in prof]
    lines = [occ.addLine(pts[i],pts[(i+1)%len(pts)]) for i in range(len(pts))]
    s = occ.addPlaneSurface([occ.addCurveLoop(lines)])
    wall = [d for d in occ.revolve([(2,s)],0,0,0,0,0,1,2*math.pi) if d[0]==3]
    plate = occ.addCylinder(0,0,0,0,0,p['T_PLATE'],HUB_R)
    sh_o = occ.addCylinder(0,0,0,0,0,p['SHELL_TOP'],HUB_R); sh_i = occ.addCylinder(0,0,-1,0,0,p['SHELL_TOP']+2,p['SHELL_RI'])
    shell,_ = occ.cut([(3,sh_o)],[(3,sh_i)])
    parts = wall + [(3,plate)] + shell
    for a in p['STRUT_ANG']:
        d = occ.addDisk(0,0,0,p['STRUT_HALF'],p['STRUT_T']/2)
        occ.rotate([(2,d)],0,0,0,0,1,0,-math.pi/2)                 # ellipse major axis -> z
        occ.translate([(2,d)],p['STRUT_R0'],0,0)
        v = [e for e in occ.extrude([(2,d)],(RO-0.5)-p['STRUT_R0'],0,0) if e[0]==3]
        box = occ.addBox(0,-25,0,200,50,p['STRUT_HALF'])
        st,_ = occ.intersect(v,[(3,box)])                          # half-ellipse: this half carries z 0..STRUT_HALF
        occ.rotate(st,0,0,0,0,0,1,math.radians(a)); parts += st
    if p['BOSS']:                    # root boss around each strut root: plan trapezoid w at r <= r1 tapering to the strut at r2, height z
        b = p['BOSS']; t2 = p['STRUT_T']/2
        for a in p['STRUT_ANG']:
            pr = [(p['SHELL_RI']+0.2,-b['w']/2),(b['r1'],-b['w']/2),(b['r2'],-t2*0.8),(b['r2'],t2*0.8),(b['r1'],b['w']/2),(p['SHELL_RI']+0.2,b['w']/2)]
            v = prism(occ, pr, 0.0, b['z'])
            occ.rotate(v,0,0,0,0,0,1,math.radians(a)); parts += v
    body,_ = occ.fuse([parts[0]], parts[1:])
    cuts = [occ.addCylinder(0,0,-1,0,0,p['T_PLATE']+2,p['CENTRE_HOLE']/2)]
    for k in range(p['MOUNT_N']):
        a = math.radians(22.5+45*k)
        cuts.append(occ.addCylinder(p['MOUNT_R']*math.cos(a),p['MOUNT_R']*math.sin(a),-1,0,0,p['T_PLATE']+2,p['MOUNT_D']/2))
    cuts.append(occ.addCylinder(0,0,-1,0,0,p['SHELL_TOP']+2,p['SHELL_RI']))     # keep the shell bore clear of bosses
    for a in (p['CH_ANG'] or ()):
        bx = occ.addBox(p['CH_R0'],-p['CH'][0]/2,-1,95-p['CH_R0'],p['CH'][0],p['CH'][1]+1)
        occ.rotate([(3,bx)],0,0,0,0,0,1,math.radians(a)); cuts.append(bx)
    if p['WIN']:
        r0,r1,w,h = p['WIN']; z0 = p['WIN_Z0']
        bx = occ.addBox(r0,-w/2,z0,r1-r0,w,h-z0)
        occ.rotate([(3,bx)],0,0,0,0,0,1,math.radians(win_ang)); cuts.append(bx)
    # the bore cylinder above also removes the plate inside r 18: put the plate back
    core,_ = occ.cut(body,[(3,c) for c in cuts])
    plate2 = occ.addCylinder(0,0,0,0,0,p['T_PLATE'],p['SHELL_RI']+0.01)
    pc = [occ.addCylinder(0,0,-1,0,0,p['T_PLATE']+2,p['CENTRE_HOLE']/2)]
    for k in range(p['MOUNT_N']):
        a = math.radians(22.5+45*k)
        pc.append(occ.addCylinder(p['MOUNT_R']*math.cos(a),p['MOUNT_R']*math.sin(a),-1,0,0,p['T_PLATE']+2,p['MOUNT_D']/2))
    for a in (p['CH_ANG'] or ()):
        bx = occ.addBox(p['CH_R0'],-p['CH'][0]/2,-1,95-p['CH_R0'],p['CH'][0],p['CH'][1]+1)
        occ.rotate([(3,bx)],0,0,0,0,0,1,math.radians(a)); pc.append(bx)
    if p['WIN'] and p['WIN_Z0'] < 0:
        r0,r1,w,h = p['WIN']
        bx = occ.addBox(r0,-w/2,-1,r1-r0,w,h+1)
        occ.rotate([(3,bx)],0,0,0,0,0,1,math.radians(win_ang)); pc.append(bx)
    plate2,_ = occ.cut([(3,plate2)],[(3,c) for c in pc])
    core,_ = occ.fuse(core, plate2)
    c0,c1 = p['MOTOR_CONTACT']; zp = p['T_PLATE']
    stub_o = occ.addCylinder(0,0,zp,0,0,1.0,c1); stub_i = occ.addCylinder(0,0,zp-0.5,0,0,2.0,c0)
    stub,_ = occ.cut([(3,stub_o)],[(3,stub_i)])
    mot = occ.addCylinder(0,0,zp+1.0,0,0,p['H_MOTOR']-1.0,17.0)
    rot = occ.addCylinder(0,0,zp+p['H_MOTOR'],0,0,p['HUB_TOP']-zp-p['H_MOTOR'],p.get('ROTOR_R',17.0))   # ROTOR_R 48: rotor's real rocking inertia
    motor,_ = occ.fuse(stub,[(3,mot)])
    sec = occ.addDisk(0,0,ZR,17.0,17.0)
    out,omap = occ.fragment(core+motor+[(3,rot)],[(2,sec)])
    occ.synchronize()
    nc = len(core); nm = len(motor)
    vc = sorted({t for d in omap[:nc] for dd,t in d if dd==3})
    vr = sorted({t for d in omap[nc+nm:nc+nm+1] for dd,t in d if dd==3})
    vm = sorted({t for d in omap[nc:nc+nm] for dd,t in d if dd==3} - set(vr))
    return dict(core=vc, motor=vm, rotor=vr, ZR=ZR, L=L, win_ang=win_ang)

def mesh(p, path):
    gmsh.initialize(); gmsh.option.setNumber('General.Terminal',0); gmsh.model.add(p['name'])
    g = geom(p); h = p['H']
    angs = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in p['STRUT_ANG']]
    zcap = max(p['STRUT_HALF'], (p['BOSS'] or {}).get('z', 0)) + 3.0
    def size(dim, tag, x, y, z, lc):
        r = math.hypot(x, y)
        if r < 17.05 and z > p['T_PLATE'] + 0.5:
            return 3.0                                   # motor / rotor column
        s = h + 0.5*max(r - 25.0, 0.0) + 0.5*max(z - 17.0, 0.0)
        for ca, sa in angs:
            d = abs(-sa*x + ca*y)
            if ca*x + sa*y > 0:
                s = min(s, h + 0.5*max(d - 6.0, 0.0) + 0.5*max(z - zcap, 0.0))
        return min(s, 3.5)
    gmsh.model.mesh.setSizeCallback(size)
    for k,v in [('Mesh.MeshSizeExtendFromBoundary',0),('Mesh.MeshSizeFromPoints',0),('Mesh.MeshSizeFromCurvature',0),
                ('Mesh.MeshSizeMax',3.5),('Mesh.MeshSizeMin',0.4),('Mesh.ElementOrder',2),('Mesh.Algorithm3D',10),
                ('Mesh.HighOrderOptimize',0),('General.NumThreads',2)]:
        gmsh.option.setNumber(k,v)
    gmsh.model.mesh.generate(3)
    ntag, xyz, _ = gmsh.model.mesh.getNodes(); xyz = xyz.reshape(-1,3)
    idx = {int(t):i for i,t in enumerate(ntag)}
    def tets(vols):
        out=[]
        for v in vols:
            for t_,e_,n_ in zip(*gmsh.model.mesh.getElements(3, v)):
                if t_==11: out.append(np.array([idx[int(n)] for n in n_]).reshape(-1,10))
        return np.vstack(out)
    T = dict(core=tets(g['core']), motor=tets(g['motor']), rotor=tets(g['rotor']))
    vol = sum(gmsh.model.occ.getMass(3,v) for v in g['core'])
    gmsh.finalize()
    used = np.unique(np.concatenate([T[k].ravel() for k in T]))
    remap = -np.ones(len(xyz),int); remap[used]=np.arange(len(used))
    xyz = xyz[used]; T = {k:remap[v] for k,v in T.items()}
    np.savez_compressed(path, xyz=xyz, **T, ZR=g['ZR'], L=g['L'], vol=vol)
    return xyz, T, g

def write_deck(job, xyz, T, ZR, cases, modal=False, nmodes=6, E_petg=E, rho_core=RHO, rotor_rho=2.82e-9):
    r = np.hypot(xyz[:,0], xyz[:,1])
    fix = np.where((np.abs(xyz[:,2])<1e-6) & (r>=82.0))[0]
    col = np.unique(np.concatenate([T['motor'].ravel(),T['rotor'].ravel()]))
    sec = col[np.abs(xyz[col,2]-ZR)<1e-5]
    with open(job+'.inp','w') as f:
        w = f.write
        w('*NODE\n'); w(''.join('%d,%.6f,%.6f,%.6f\n'%(i+1,x,y,z) for i,(x,y,z) in enumerate(xyz)))
        eid=1
        for k in ('core','motor','rotor'):
            w('*ELEMENT,TYPE=C3D10,ELSET=E%s\n'%k.upper())
            for t in T[k]:
                w('%d,'%eid + ','.join(str(t[j]+1) for j in TET_MAP) + '\n'); eid+=1
        w('*NSET,NSET=NFIX\n' + '\n'.join(str(i+1) for i in fix) + '\n')
        w('*MATERIAL,NAME=PETG\n*ELASTIC\n%g,%g\n*DENSITY\n%g\n'%(E_petg,NU,rho_core))
        w('*MATERIAL,NAME=MOTOR\n*ELASTIC\n70000,0.33\n*DENSITY\n3.27e-9\n')     # 59 g over the motor stand-in volume
        w('*MATERIAL,NAME=ROTOR\n*ELASTIC\n70000,0.33\n*DENSITY\n%g\n' % rotor_rho)   # 22 g over the rotor stand-in volume
        w('*SOLID SECTION,ELSET=ECORE,MATERIAL=PETG\n*SOLID SECTION,ELSET=EMOTOR,MATERIAL=MOTOR\n*SOLID SECTION,ELSET=EROTOR,MATERIAL=ROTOR\n')
        w('*BOUNDARY\nNFIX,1,3\n')
        if modal:
            w('*STEP\n*FREQUENCY\n%d\n*NODE FILE\nU\n*END STEP\n'%nmodes)
        else:
            xs, ys = xyz[sec,0], xyz[sec,1]; n=len(sec); r2 = (xs**2+ys**2).sum()
            for name,(fx,fy,fz,mz) in cases:
                w('*STEP\n*STATIC,SOLVER=SPOOLES\n*CLOAD,OP=NEW\n')
                for i,j in enumerate(sec):
                    vx = fx/n - mz*ys[i]/r2; vy = fy/n + mz*xs[i]/r2; vz = fz/n
                    for dof,v in ((1,vx),(2,vy),(3,vz)):
                        if v: w('%d,%d,%.9e\n'%(j+1,dof,v))
                w('*NODE FILE\nU,S\n*END STEP\n')
    return fix, sec

def run_ccx(job, threads=2):
    t0=time.time()
    r=subprocess.run(['ccx','-i',job],capture_output=True,text=True,env=dict(os.environ,OMP_NUM_THREADS=str(threads)))
    open(job+'.log','w').write(r.stdout+r.stderr)
    return r.returncode, time.time()-t0, (r.stdout+r.stderr)[-800:]

def read_frd(path):
    steps=[]; cur=None
    with open(path) as f:
        for Lr in f:
            if Lr.startswith(' -4'):
                cur={'name':Lr[3:13].strip(),'ids':[],'vals':[]}; steps.append(cur); continue
            if cur is not None and Lr.startswith(' -1'):
                cur['ids'].append(int(Lr[3:13])); n=(len(Lr.rstrip('\n'))-13)//12
                cur['vals'].append([float(Lr[13+12*k:25+12*k]) for k in range(n)])
            elif Lr.startswith(' -3'): cur=None
    return [(b['name'],np.array(b['ids']),np.array(b['vals'])) for b in steps]

def read_freqs(dat):
    txt=open(dat).read().split('E I G E N V A L U E   O U T P U T')
    fr=[]
    if len(txt)>1:
        for Lr in txt[1].splitlines():
            s=Lr.split()
            if len(s)==5 and s[0].isdigit(): fr.append(float(s[3]))
    return fr

def vm_principal(S):
    xx,yy,zz,xy,yz,zx=S.T
    vm=np.sqrt(0.5*((xx-yy)**2+(yy-zz)**2+(zz-xx)**2)+3*(xy**2+yz**2+zx**2))
    Tn=np.zeros((len(S),3,3)); Tn[:,0,0]=xx;Tn[:,1,1]=yy;Tn[:,2,2]=zz;Tn[:,0,1]=Tn[:,1,0]=xy;Tn[:,1,2]=Tn[:,2,1]=yz;Tn[:,0,2]=Tn[:,2,0]=zx
    return vm, np.linalg.eigvalsh(Tn)[:,2], zz

def rigid_fit(X, Uc):
    n=len(X); A=np.zeros((3*n,6)); b=Uc.reshape(-1)
    A[0::3,0]=1; A[1::3,1]=1; A[2::3,2]=1
    x,y,z=X.T
    A[0::3,4]=z;  A[0::3,5]=-y
    A[1::3,3]=-z; A[1::3,5]=x
    A[2::3,3]=y;  A[2::3,4]=-x
    sol,*_=np.linalg.lstsq(A,b,rcond=None); return sol[:3], sol[3:]

T_FT, Q_FT = 13.2, 383.0       # full throttle per rotor: 0.383 N.m motor maximum (log s.13); thrust by the CFD top-rotor T/Q (7.66 N / 0.222 N.m)
W_LAT = 0.084*9.81             # motor 59 g + rotor <= 22.8 g + nut, side load with the thrust axis horizontal
CASES = [('Fz',(0,0,1.0,0)),('Mz',(0,0,0,1.0)),('Fx',(1.0,0,0,0)),('Fy',(0,1.0,0,0))]
NAMES = [c[0] for c in CASES]

def analyse(job, meshfile):
    d = np.load(meshfile); xyz=d['xyz']; T={k:d[k] for k in ('core','motor','rotor')}; ZR=float(d['ZR'])
    blocks = read_frd(job+'.frd')
    U = [v[:, :3] for n,_,v in blocks if n.startswith('DISP')]
    S = [v[:, :6] for n,_,v in blocks if n.startswith('STRESS')]
    col = np.unique(np.concatenate([T['motor'].ravel(), T['rotor'].ravel()]))
    corenodes = np.unique(T['core'].ravel())
    cn = np.setdiff1d(corenodes, col)               # PETG nodes not on the motor interface (stresses there are averaged with the column)
    rig = {n: rigid_fit(xyz[col], U[k][col]) for k,n in enumerate(NAMES)}
    rc = {n: rig[n][0] + np.cross(rig[n][1], [0,0,ZR]) for n in NAMES}
    C = np.array([[rc['Fx'][0], rc['Fy'][0]],[rc['Fx'][1], rc['Fy'][1]]])
    sv = np.linalg.svd(C, compute_uv=False)
    out = dict(axial_um_per_N=1e3*rc['Fz'][2], lat_from_thrust_um_per_N=1e3*np.hypot(*rc['Fz'][:2]),
               tilt_from_thrust_mrad_per_N=1e3*np.hypot(*rig['Fz'][1][:2]),
               lat_um_per_N_max=1e3*sv[0], lat_um_per_N_min=1e3*sv[1],
               lat_from_torque_um_per_Nm=1e6*np.hypot(*rc['Mz'][:2]), twist_mrad_per_Nm=1e6*rig['Mz'][1][2],
               vol_cm3=float(d['vol'])/1e3, nodes=len(xyz))
    rr_ = np.hypot(xyz[corenodes,0],xyz[corenodes,1])
    rim = corenodes[(np.abs(xyz[corenodes,2]-15.0)<1e-5) & (rr_>17.9) & (rr_<19.8)]
    wall = corenodes[(np.abs(xyz[corenodes,2]-ZR)<0.8) & (np.abs(np.hypot(xyz[corenodes,0],xyz[corenodes,1])-RI)<1e-3)]
    def combo(Tz, Q, glat):
        coef = dict(Fz=Tz, Mz=Q, Fx=glat[0], Fy=glat[1])
        Uc = sum(coef[n]*U[k] for k,n in enumerate(NAMES)); Sc = sum(coef[n]*S[k] for k,n in enumerate(NAMES))
        a = sum(coef[n]*rig[n][0] for n in NAMES); w = sum(coef[n]*rig[n][1] for n in NAMES)
        r_c = a + np.cross(w,[0,0,ZR])
        P = xyz[rim].copy(); P[:,2] = 15.5
        dgap = (a + np.cross(w, P))[:,2] - Uc[rim,2]
        er = xyz[wall,:2]/np.hypot(xyz[wall,0],xyz[wall,1])[:,None]
        tip = (Uc[wall,:2]*er).sum(1) - (r_c[:2]*er).sum(1)
        vm,pr,zz = vm_principal(Sc[cn])
        return dict(r_c=r_c, w=w, dgap=dgap, tip=tip, vm=vm, pr=pr, zz=zz)
    return dict(out=out, combo=combo, ZR=ZR, xyz=xyz, T=T, U=U, S=S, rig=rig, cn=cn)

def full_throttle(R, top=True, Tz=T_FT, Q=Q_FT):
    sT = 1 if top else -1          # local coords: top rotor pulls its plate away (+z); bottom rotor pushes into it (-z)
    best = None; rows=[]
    for sQ in (1,-1):
        for ang in range(0,360,15):
            g = W_LAT*np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))])
            c = R['combo'](sT*Tz, sQ*Q, g)
            rows.append(dict(axial_um=1e3*abs(c['r_c'][2]), lateral_um=1e3*np.hypot(*c['r_c'][:2]), tilt_mrad=1e3*np.hypot(*c['w'][:2]),
                             tipgap_change_um=1e3*np.abs(c['tip']).max(), hubgap_change_um=1e3*np.abs(c['dgap']).max(),
                             vm=c['vm'].max(), pr=c['pr'].max(), szz=np.abs(c['zz']).max(), vm999=np.percentile(c['vm'],99.9)))
    return {k: max(r[k] for r in rows) for k in rows[0]}
