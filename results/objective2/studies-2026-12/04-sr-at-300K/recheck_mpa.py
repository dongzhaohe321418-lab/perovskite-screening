"""Pb->Sr gaps of 8 stage-1 frames per host with ORB mpa, against the stored omat gaps. usage: recheck_mpa.py RUNDIR MPA_CKPT HOST"""
import sys,warnings;warnings.filterwarnings('ignore')
import numpy as np,torch
from ase import Atoms
from orb_models.forcefield import pretrained
from orb_models.forcefield.calculator import ORBCalculator
R,W,h=sys.argv[1:4]; torch.set_num_threads(1)
c=ORBCalculator(pretrained.orb_v3_conservative_inf_mpa(weights_path=W,device='cpu',precision='float32-high',compile=False),device='cpu')
def e(n,p,cell): a=Atoms(n,p,cell=cell,pbc=True); c.calculate(a,['energy']); return float(c.results['energy'])
z=np.load(f'{R}/{h}_V.npz'); s=list(z['sites']); near=[s.index(124),s.index(135)]; far=[i for i in range(len(s)) if i not in near]
ks=np.where(z['step']>=264)[0]; ks=ks[np.linspace(0,len(ks)-1,8).round().astype(int)]; A=[]
for k in ks:
    n=z['numbers']; p=z['pos'][k].astype(float); e0=e(n,p,z['cell']); g=[]
    for i in s: m=n.copy(); m[i]=38; g.append(e(m,p,z['cell'])-e0)
    A.append(g)
A=np.array(A)*1e3; B=z['gap'][ks]*1e3; f=lambda g:g[:,near].mean(1)-g[:,far].mean(1); a,b=f(A),f(B)
print(h,'mean near-far gap mpa %.1f omat %.1f | per-frame RMS difference %.1f | per-site r %.3f'%(a.mean(),b.mean(),np.sqrt(((a-b)**2).mean()),np.corrcoef((A-A.mean()).ravel(),(B-B.mean()).ravel())[0,1]))
