# ORB forces vs archived DFT forces at the same (MACE) geometries, m02 b4 + b6; argv: list of outs
import sys,re,os,warnings,json;warnings.filterwarnings('ignore')
import numpy as np,torch;torch.set_num_threads(1)
from ase import Atoms
from orb_models.forcefield import pretrained
from orb_models.forcefield.calculator import ORBCalculator
Z=['Pb','I','C','H','N','Sr','Cs','Na','Bi'];BO=.529177210903;RY=13.605693122994
def rd(p):
    t=open(p,errors='replace').read();al=float(re.search(r'celldm\(1\)=\s*([\d.]+)',t)[1])*BO
    c=np.array([[float(x) for x in m] for m in re.findall(r'a\(\d\) = \(\s*(\S+)\s+(\S+)\s+(\S+)\s*\)',t)[:3]])*al
    s=re.findall(r'^\s+\d+\s+([A-Z][a-z]?)\S*\s+tau\(\s*\d+\) = \(\s*(\S+)\s+(\S+)\s+(\S+)\s*\)',t,re.M)
    f=np.array([[float(x) for x in m] for m in re.findall(r'atom\s+\d+ type\s+\d+\s+force =\s+(\S+)\s+(\S+)\s+(\S+)',t)][:len(s)])*RY/BO
    e=float(re.search(r'^!\s+total energy\s+=\s+(\S+)',t,re.M)[1])*RY
    return Atoms([x[0] for x in s],np.array([[float(y) for y in x[1:]] for x in s])*al,cell=c,pbc=True),f,e
if __name__=='__main__':
    m=pretrained.ORB_PRETRAINED_MODELS['orb-v3-conservative-inf-mpa'](weights_path='/root/w/m/orbmpa.ckpt',device='cpu',precision='float32-high',compile=False);c=ORBCalculator(m,device='cpu')
    for p in sys.argv[1:]:
        a,f,e=rd(p);a.calc=c;eo=float(a.get_potential_energy());g=a.get_forces();n=os.path.basename(p)[:-4]
        d=[i for i,s in enumerate(a.get_chemical_symbols()) if s in('Bi','Na','Sr')];D=g-f
        r=dict(n=n,Edft=e,Eorb=eo,rmse=float(np.sqrt((D**2).mean())),maxdft=float(np.linalg.norm(f,axis=1).max()))
        if d:
            x=a.get_distances(d[0],range(len(a)),mic=True);ino=[i for i in range(len(a)) if a.symbols[i]=='I' and x[i]<3.9]
            r.update(dop_dft=float(np.linalg.norm(f[d[0]])),dop_err=float(np.linalg.norm(D[d[0]])),I_dft=float(np.linalg.norm(f[ino],axis=1).mean()),I_err=float(np.linalg.norm(D[ino],axis=1).mean()),I_errmax=float(np.linalg.norm(D[ino],axis=1).max()))
        print(json.dumps(r),flush=True)
