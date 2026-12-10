
import numpy as np, pickle, os, math, re, time, subprocess, pandas as pd
from scipy.spatial import cKDTree
RUN = os.environ.get('FEA_DIR', os.getcwd())          # folder with these scripts; meshes, decks and results are written here
U = os.environ.get('STAND_DIR', os.path.join(os.path.expanduser('~'), 'Documents', 'DLC_6in_stand')) + os.sep   # stand folder (cfd/fea/D0_rotors_p.csv, rotors_v6/)
E, NU, RHO = 1810.0, 0.38, 1.28e-9
STR_XY, STR_Z = 34.0, 23.0
TET_MAP=[0,1,2,3,4,5,6,7,9,8]
FACES=[(0,1,2),(0,3,1),(1,3,2),(2,3,0)]
def face_index(tets):
    d={}
    for e,t in enumerate(tets):
        for k,(a,b,c) in enumerate(FACES): d[tuple(sorted((t[a],t[b],t[c])))]=(e,k)
    return d
def run_ccx(job):
    t0=time.time()
    r=subprocess.run(['ccx','-i',job],cwd=RUN,capture_output=True,text=True,env=dict(os.environ,OMP_NUM_THREADS='2'))
    open(RUN+'/'+job+'.log','w').write(r.stdout+r.stderr)
    print(job,'ccx rc',r.returncode,round(time.time()-t0,1),'s'); print((r.stdout+r.stderr)[-600:]); return r.returncode
def read_frd(path):
    blocks=[]; cur=None
    with open(path) as f:
        for L in f:
            if L.startswith(' -4'): cur={'name':L[3:13].strip(),'ids':[],'vals':[]}; blocks.append(cur); continue
            if cur is not None and L.startswith(' -1'):
                cur['ids'].append(int(L[3:13])); n=(len(L.rstrip('\n'))-13)//12
                cur['vals'].append([float(L[13+12*k:25+12*k]) for k in range(n)])
            elif L.startswith(' -3'): cur=None
    return [(b['name'],np.array(b['ids']),np.array(b['vals'])) for b in blocks]
def stress_fields(S):
    xx,yy,zz,xy,yz,zx=S.T
    vm=np.sqrt(0.5*((xx-yy)**2+(yy-zz)**2+(zz-xx)**2)+3*(xy**2+yz**2+zx**2))
    T=np.zeros((len(S),3,3)); T[:,0,0]=xx;T[:,1,1]=yy;T[:,2,2]=zz;T[:,0,1]=T[:,1,0]=xy;T[:,1,2]=T[:,2,1]=yz;T[:,0,2]=T[:,2,0]=zx
    ev=np.linalg.eigvalsh(T); return vm, ev[:,2], zz
