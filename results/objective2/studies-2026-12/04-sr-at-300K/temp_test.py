"""Full-step against mid-step kinetic temperature. usage: temp_test.py RUNDIR OUT.npz file1 file2 ..."""
import sys,os,warnings;warnings.filterwarnings('ignore')
import numpy as np,torch
from ase import Atoms,units
from ase.data import atomic_masses
from orb_models.forcefield import pretrained
from orb_models.forcefield.calculator import ORBCalculator
torch.set_num_threads(1); R,out,fs=sys.argv[1],sys.argv[2],sys.argv[3:]
c=ORBCalculator(pretrained.ORB_PRETRAINED_MODELS['orb-v3-conservative-inf-omat'](weights_path=os.environ['MODEL'],device='cpu',precision='float32-high',compile=False),device='cpu')
DT=3*units.fs;T=300*units.kB;c1=np.exp(-0.002/units.fs*DT);c2=np.sqrt(1-c1**2);res={}
for f in fs:
    z=np.load(f'{R}/{f}.npz');n=z['numbers'];M=np.where(n==1,4.,atomic_masses[n])[:,None];x=z['x'].copy();v=z['v'].copy();rng=np.random.default_rng(abs(hash(f))%2**31)
    a=Atoms(n,x,cell=z['cell'],pbc=True)
    def F():
        a.positions=x;c.calculate(a,['energy','forces']);return np.array(c.results['forces'],float)
    g=F();r=[];K=lambda v:[(M*v*v)[np.isin(n,e)].mean()/units.kB for e in ([1],[6,7],[53,82,38])]
    for i in range(40):
        v+=.5*DT*g/M;h0=K(v);x=x+.5*DT*v;v=c1*v+c2*np.sqrt(T/M)*rng.normal(size=x.shape);h1=K(v);x=x+.5*DT*v;g=F();v+=.5*DT*g/M;r.append([np.add(h0,h1)/2,K(v)])
    res[f]=np.mean(r,0);print(f,'mid (H, CN, heavy)',np.round(res[f][0]),'full',np.round(res[f][1]),flush=True);np.savez(out,**res)
