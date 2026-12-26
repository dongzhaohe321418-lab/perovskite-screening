"""Where the Bi shift comes from, with ORB (free). A: dopant put into the frozen host geometries (direct term); B: full. C: Bi cell geometry with Pb put back (strain left behind)."""
import warnings;warnings.filterwarnings('ignore')
from lib import *
import torch;torch.set_num_threads(4)
from orb_models.forcefield import pretrained
from orb_models.forcefield.calculator import ORBCalculator
c=ORBCalculator(pretrained.ORB_PRETRAINED_MODELS['orb-v3-conservative-inf-mpa'](weights_path='/root/w/m/orbmpa.ckpt',device='cpu',precision='float32-high',compile=False),device='cpu')
def E(a,k=None,z=None):
    a=a.copy()
    if k is not None:
        n=a.numbers.copy();n[k]=z;a.numbers=n
    a.calc=c;return 1e3*float(a.get_potential_energy())
K=lambda e:(e[1]-(e[0]+e[2])/2,e[2]-e[0])
for h in PATHS:
    H=[read(f'out/{h}/host_{x}.extxyz') for x in('ini','ts','fin')];eh=[E(a) for a in H]
    for l,z in(('Bi_S2',83),('Bi_F',83),('Sr_F',38)):
        k=json.load(open(f'out/{h}/{l}.json'))['index232'];D=[read(f'out/{h}/{l}_{x}.extxyz') for x in('ini','ts','fin')]
        d=lambda e:'%+6.1f %+6.1f'%tuple(np.subtract(K(e),K(eh)))
        ed=[E(a) for a in D];er=[E(a,k,82) for a in D];ef=[E(a,k,z) for a in H]
        print(h,l,'full',d(ed),'| dopant in frozen host',d(ef),'| Pb in relaxed dopant cell',d(er),'| relax gain',np.round(np.subtract(ed,ef),0),flush=True)
