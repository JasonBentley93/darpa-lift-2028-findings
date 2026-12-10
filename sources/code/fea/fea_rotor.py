# One-blade cyclic-sector FEA of a stand rotor (gmsh + CalculiX): centrifugal + CFD-mapped blade pressure, NLGEOM.
# Material: Bambu PETG HF datasheet (E 1,810 MPa X-Y, 1.28 g/cm3, Poisson 0.38 assumed; strength 34 MPa X-Y, 23 MPa Z).
# Needs gmsh, CalculiX (ccx) on the PATH, numpy, scipy, pandas, meshio. Run order (design log section 13):
#   python3 run_v6.py        -> mesh_A6.pkl, mesh_B6.pkl, <job>.inp/.frd, v6_metrics_AB.json
#   python3 vtu_v6.py        -> fea_v6/rotor_A_top_v6_surface.vtu, rotor_B_bottom_v6_surface.vtu (ParaView: fea_view_v6.py)
#   freecadcmd crease.py <4 STEP files>   -> fold check of the blade-root surfaces
# Environment: FEA_DIR (default: current folder), STAND_DIR (default: ~/Documents/DLC_6in_stand).
import numpy as np, os, math, re, time, subprocess, pickle, pandas as pd, gmsh
from scipy.spatial import cKDTree
RUN = os.environ.get('FEA_DIR', os.getcwd())          # folder with these scripts; meshes, decks and results are written here
U = os.environ.get('STAND_DIR', os.path.join(os.path.expanduser('~'), 'Documents', 'DLC_6in_stand')) + os.sep   # stand folder (cfd/fea/D0_rotors_p.csv, rotors_v6/)
exec(open(RUN+'/_helpers.py').read())
_cfd=pd.read_csv(U+'cfd/fea/D0_rotors_p.csv')
P_CFD=_cfd['p'].values*1.225*1e-6; XYZ_CFD=_cfd[['Points:0','Points:1','Points:2']].values*1000.0
ROT={'A':dict(nb=4,fix_z=(-3.3,3.7),zshift=27.8,sel=XYZ_CFD[:,2]>0,rpm_h=15230.0,centre=80.0),
     'B':dict(nb=8,fix_z=(-10.7,-3.7),zshift=-20.8,sel=XYZ_CFD[:,2]<0,rpm_h=15016.8,centre=97.0)}

def mesh_sector(step, key, h_blade=0.45, h_hub=1.5, h_root=None):
    c=ROT[key]; nb=c['nb']
    gmsh.initialize(); gmsh.option.setNumber('General.Terminal',0); gmsh.model.add(key)
    gmsh.model.occ.importShapes(step); gmsh.model.occ.synchronize()
    rot=gmsh.model.getEntities(3); dphi=2*math.pi/nb; phi0=math.radians(c['centre'])-dphi/2
    cyl=gmsh.model.occ.addCylinder(0,0,-20,0,0,40,100,angle=dphi); gmsh.model.occ.rotate([(3,cyl)],0,0,0,0,0,1,phi0)
    gmsh.model.occ.intersect(rot,[(3,cyl)]); gmsh.model.occ.synchronize()
    vols=gmsh.model.getEntities(3); assert len(vols)==1, vols
    info={}
    for d,f in gmsh.model.getBoundary(vols,oriented=False):
        cm=gmsh.model.occ.getCenterOfMass(2,f); t=gmsh.model.getType(2,f); r=math.hypot(cm[0],cm[1]); ang=math.atan2(cm[1],cm[0])
        if t=='Plane' and abs(ang-phi0)<1e-3 and r>1: k='lo'
        elif t=='Plane' and abs(ang-(phi0+dphi))<1e-3 and r>1: k='hi'
        elif t=='Cylinder' and r<3.0: k='bore'
        elif t=='Plane' and any(abs(cm[2]-z)<0.05 for z in c['fix_z']): k='clamp'
        else: k='wet'
        info.setdefault(k,[]).append(f)
    print(key,{k:len(v) for k,v in info.items()})
    assert len(info['lo'])==1 and len(info['hi'])==1 and len(info['clamp'])==2, info
    R=[math.cos(dphi),-math.sin(dphi),0,0, math.sin(dphi),math.cos(dphi),0,0, 0,0,1,0, 0,0,0,1]
    gmsh.model.mesh.setPeriodic(2,info['hi'],info['lo'],R)
    def rmax(f):
        bb=gmsh.model.getBoundingBox(2,f); return max(abs(x) for x in bb[:2]+bb[3:5])
    bl=[f for f in info['wet'] if rmax(f)>25]
    fd=gmsh.model.mesh.field.add('Distance'); gmsh.model.mesh.field.setNumbers(fd,'SurfacesList',bl); gmsh.model.mesh.field.setNumber(fd,'Sampling',60)
    ft=gmsh.model.mesh.field.add('Threshold'); gmsh.model.mesh.field.setNumber(ft,'InField',fd)
    for k_,v_ in (('SizeMin',h_blade),('SizeMax',h_hub),('DistMin',1.0),('DistMax',5.0)): gmsh.model.mesh.field.setNumber(ft,k_,v_)
    fl=[ft]
    if h_root:
        a=math.radians(c['centre']); fb=gmsh.model.mesh.field.add('Ball')
        for k_,v_ in (('Radius',5.0),('Thickness',1.5),('VIn',h_root),('VOut',h_hub),('XCenter',20*math.cos(a)),('YCenter',20*math.sin(a)),('ZCenter',0.0)): gmsh.model.mesh.field.setNumber(fb,k_,v_)
        fl.append(fb)
    fm=gmsh.model.mesh.field.add('Min'); gmsh.model.mesh.field.setNumbers(fm,'FieldsList',fl); gmsh.model.mesh.field.setAsBackgroundMesh(fm)
    for k_,v_ in (('Mesh.MeshSizeFromPoints',0),('Mesh.MeshSizeFromCurvature',0),('Mesh.MeshSizeExtendFromBoundary',0),
                  ('Mesh.ElementOrder',2),('Mesh.SecondOrderLinear',0),('Mesh.HighOrderOptimize',1),('Mesh.Algorithm3D',10),('General.NumThreads',2)):
        gmsh.option.setNumber(k_,v_)
    t0=time.time(); gmsh.model.mesh.generate(3)
    ntags,coord,_=gmsh.model.mesh.getNodes(); X=coord.reshape(-1,3)
    et,_,en=gmsh.model.mesh.getElements(3,vols[0][1]); i=list(et).index(11); tets=np.array(en[i]).reshape(-1,10).astype(np.int64)
    surf={}
    for k,fl_ in info.items():
        tris=[]; nodes=set()
        for f in fl_:
            t_,_,e2=gmsh.model.mesh.getElements(2,f); j=list(t_).index(9); tris.append(np.array(e2[j]).reshape(-1,6).astype(np.int64))
            nn,_,_=gmsh.model.mesh.getNodes(2,f,includeBoundary=True); nodes|=set(nn.astype(np.int64).tolist())
        surf[k]=(np.vstack(tris),np.array(sorted(nodes)))
    gmsh.finalize()
    print(key,'meshed',len(ntags),'nodes',len(tets),'tets',round(time.time()-t0),'s')
    return dict(key=key,ntags=ntags.astype(np.int64),X=X,tets=tets,surf=surf,nb=nb)

def write_deck(m, path, rpm, nl=True, aero=True):
    c=ROT[m['key']]; ntags,X,tets=m['ntags'],m['X'],m['tets']; fidx=face_index(tets); id2i={t:i for i,t in enumerate(ntags)}
    loads=[]
    if aero:
        tree=cKDTree(XYZ_CFD[c['sel']]); pc=P_CFD[c['sel']]; sc=(rpm/c['rpm_h'])**2
        tri=m['surf']['wet'][0]; cen=X[np.vectorize(id2i.get)(tri[:,:3])].mean(1)+np.array([0,0,c['zshift']])
        # CFD rotor is the v4 part at the same azimuths; the sector may sit on any blade, so map by rotating into each blade position
        best=None
        for k in range(m['nb']):
            a=2*math.pi*k/m['nb']; Rm=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]])
            dd,jj=tree.query(cen@Rm.T,k=3)
            if best is None or np.median(dd[:,0])<np.median(best[0][:,0]): best=(dd,jj)
        dd,jj=best
        for tr,d3,j3 in zip(tri,dd,jj):
            if d3[0]<0.4:
                e,k=fidx[tuple(sorted(tr[:3]))]; loads.append((e+1,k+1,float(pc[j3].mean())*sc))
        print('  wet faces',len(tri),'with CFD pressure',len(loads))
    slave=set(m['surf']['hi'][1].tolist()); fix=np.unique(np.concatenate([m['surf'][k][1] for k in ('bore','clamp')])); fix=[n for n in fix if n not in slave]
    with open(path,'w') as f:
        f.write('*HEADING\nrotor %s %g rpm\n*NODE, NSET=NALL\n'%(m['key'],rpm)); [f.write('%d,%.6f,%.6f,%.6f\n'%(t,*x)) for t,x in zip(ntags,X)]
        f.write('*ELEMENT, TYPE=C3D10, ELSET=EALL\n'); [f.write('%d,'%(e+1)+','.join(str(n) for n in t)+'\n') for e,t in enumerate(tets[:,TET_MAP])]
        for nm,arr in (('NFIX',fix),('NSLAVE',sorted(slave))):
            f.write('*NSET, NSET=%s\n'%nm); [f.write(','.join(str(n) for n in arr[i:i+12])+'\n') for i in range(0,len(arr),12)]
        f.write('*SURFACE, NAME=SSLAVE, TYPE=NODE\nNSLAVE\n*SURFACE, NAME=SMASTER\n')
        for tr in m['surf']['lo'][0]: e,k=fidx[tuple(sorted(tr[:3]))]; f.write('%d,S%d\n'%(e+1,k+1))
        f.write('*TIE, NAME=CYC, CYCLIC SYMMETRY\nSSLAVE, SMASTER\n*CYCLIC SYMMETRY MODEL, N=%d, NGRAPH=1, TIE=CYC\n0.,0.,0.,0.,0.,1.\n'%m['nb'])
        f.write('*MATERIAL, NAME=PETGHF\n*ELASTIC\n%g,%g\n*DENSITY\n%g\n*SOLID SECTION, ELSET=EALL, MATERIAL=PETGHF\n*BOUNDARY\nNFIX,1,3\n'%(E,NU,RHO))
        f.write('*STEP, NLGEOM, INC=200\n*STATIC\n0.2,1.0,1e-5,0.5\n' if nl else '*STEP\n*STATIC\n')
        f.write('*DLOAD\nEALL,CENTRIF,%.6e,0.,0.,0.,0.,0.,1.\n'%((rpm*2*math.pi/60)**2)); [f.write('%d,P%d,%.6e\n'%l) for l in loads]
        f.write('*NODE FILE\nU\n*EL FILE\nS\n*END STEP\n')

def metrics(m, job):
    X=m['X']; id2i={t:i for i,t in enumerate(m['ntags'])}; fr=read_frd(RUN+'/'+job+'.frd')
    D=[b for b in fr if b[0]=='DISP'][-1]; S=[b for b in fr if b[0]=='STRESS'][-1]
    Uf=np.zeros((len(X),3)); Uf[[id2i[j] for j in D[1]]]=D[2]; Sf=np.zeros((len(X),6)); Sf[[id2i[j] for j in S[1]]]=S[2]
    vm,p1,szz=stress_fields(Sf); r=np.hypot(X[:,0],X[:,1]); th=np.arctan2(X[:,1],X[:,0]); ur=Uf[:,0]*np.cos(th)+Uf[:,1]*np.sin(th)
    clamp=np.zeros(len(X),bool); clamp[[id2i[j] for j in np.concatenate([m['surf']['bore'][1],m['surf']['clamp'][1]])]]=True
    d,_=cKDTree(X[clamp]).query(X); jn=(r<=30)&(d>1.0); bl=r>30; i=np.argmax(np.where(jn,p1,-1e9)); tip=r>75.3
    return dict(job=job,nodes=len(X),blade_p1=p1[bl].max(),junc_p1=p1[jn].max(),junc_p1_999=np.percentile(p1[jn],99.9),junc_vm=vm[jn].max(),
                szz=szz[jn].max(),peak_at=str(np.round([r[i],math.degrees(th[i]),X[i,2]],1).tolist()),tip_growth=ur[tip].max(),tip_flap=Uf[tip,2].max()), dict(U=Uf,vm=vm,p1=p1,szz=szz)

def solve(m, job, rpm, **kw):
    write_deck(m,RUN+'/'+job+'.inp',rpm,**kw); run_ccx(job); return metrics(m,job)
