"""300 K dynamics with ORB v3 conservative-inf (omat); every `every` steps the energy change of swapping Pb<->Sr.
usage: md_gap.py HOST KIND STEPS OUTDIR   KIND = V (all Pb; gap of every Pb site) | Sr<index> (Sr on that Pb; gap of Sr->Pb there)
Restartable: state is saved at every gap frame."""
import sys,os,time,warnings;warnings.filterwarnings('ignore')
import numpy as np,torch
from ase.io import read
from ase import units
from orb_models.forcefield import pretrained,atomic_system
from orb_models.forcefield.calculator import ORBCalculator
host,kind,steps,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
torch.set_num_threads(int(os.environ.get('NT','1')))
ST=os.environ['CELLS']; MODEL=os.environ['MODEL']
DT=float(os.environ.get('DTFS','3.0'))*units.fs; T=300*units.kB; GAMMA=0.002/units.fs; EVERY=int(os.environ.get('EVERY','33')); MH=4.0
at=read(f'{ST}/s2_{host}_VB124/relaxed.extxyz'); at.set_constraint(); at.calc=None
sym=at.get_chemical_symbols(); pb=[i for i,s in enumerate(sym) if s=='Pb']
if kind!='V':
    s=int(kind[2:]); assert sym[s]=='Pb'; sym[s]='Sr'; at.set_chemical_symbols(sym); sites=[s]; new='Pb'
else: sites=pb; new='Sr'
m=np.where(at.numbers==1,MH,at.get_masses()); at.set_masses(m)
ff=pretrained.ORB_PRETRAINED_MODELS['orb-v3-conservative-inf-omat'](weights_path=MODEL,device='cpu',precision='float32-high',compile=False)
calc=ORBCalculator(ff,device='cpu')
def force(): 
    calc.calculate(at,['energy','forces']); return calc.results['energy'],np.array(calc.results['forces'],float)
def e_only(b):
    c2=ORBCalculator(ff,device='cpu'); c2.calculate(b,['energy']); return float(c2.results['energy'])
os.makedirs(out,exist_ok=True); fn=f'{out}/{host}_{kind}{os.environ.get("TAG","")}.npz'
rng=np.random.default_rng([int(host[1:]),0 if kind=='V' else sites[0]]); M=m[:,None]
sv=f'{out}/{host}_V.npz'
if not os.path.exists(fn) and kind!='V':   # stage 2 starts from the end of stage 1
    z=np.load(sv); rec=dict(step=[],E=[],Tkin=[],gap=[],pos=[],Tsp=[]); x=z['x'];v=z['v']; n0=0; v[s]*=np.sqrt(207.2/87.62)
elif os.path.exists(fn):
    z=np.load(fn); rec={k:list(z[k]) for k in ('step','E','Tkin','gap','pos','Tsp')}; x=z['x'];v=z['v'];n0=int(z['step'][-1]) if len(z['step']) else 0; rng=np.random.default_rng([n0,int(host[1:])])
else:
    rec=dict(step=[],E=[],Tkin=[],gap=[],pos=[],Tsp=[]); x=at.positions.copy(); v=rng.normal(size=x.shape)*np.sqrt(2*T/M); n0=0
at.positions=x; E,F=force(); c1=np.exp(-GAMMA*DT); c2=np.sqrt(1-c1**2); t0=time.time(); ek=[]; es=[]
for n in range(n0+1,steps+1):               # BAOAB Langevin
    v+=0.5*DT*F/M; x=x+0.5*DT*v; v=c1*v+c2*np.sqrt(T/M)*rng.normal(size=x.shape); x=x+0.5*DT*v
    at.positions=x; E,F=force(); v+=0.5*DT*F/M; ek.append((M*v*v).sum()/(3*len(at)*units.kB)); es.append([(M*v*v)[at.numbers==a].mean()/units.kB for a in (1,6,7,53,82)])
    if n%EVERY==0:
        th=np.mean(es,0)
        g=[]
        for s in sites:
            b=at.copy(); q=b.get_chemical_symbols(); q[s]=new; b.set_chemical_symbols(q); g.append(e_only(b)-E)
        for k,a in zip(('step','E','Tkin','gap','pos','Tsp'),(n,E,np.mean(ek),g,x.astype('f4'),th)): rec[k].append(a)
        ek=[]; es=[]; np.savez(fn+'.tmp.npz',**{k:np.array(a) for k,a in rec.items()},x=x,v=v,sites=sites,numbers=at.numbers,cell=np.array(at.cell)); os.replace(fn+'.tmp.npz',fn)
        print(n,round(n*DT/units.fs/1000,2),'ps T',round(rec['Tkin'][-1]),'T(H,C,N,I,Pb)',np.round(th),'E',round(E,3),'gap',np.round(np.array(g[:3]),3),round(time.time()-t0),'s',flush=True)
