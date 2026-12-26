"""Iodide-vacancy hop barrier against isotropic lattice strain, ORB v3 conservative-inf-mpa (no charge information).
usage: strain_neb.py PATH OUT CKPT BANDS SCRIPTS   (PATH e.g. m02p0). Strains 0, -1 %, +1 % of the lattice parameter.
Start: archived undoped 7-image climbing band. FA cations are moved as rigid bodies, all other atoms affinely.
Mobile set as archived. End points: BFGS to 0.005 eV/A. Band: FIRE, climbing image, SAME fixed number of steps at each strain."""
import sys,os,json,time,warnings;warnings.filterwarnings('ignore')
import numpy as np,torch
if not hasattr(torch.jit,'script'): torch.jit.script=lambda f=None,**k:f if f is not None else (lambda g:g)   # removed in recent torch; only a speed-up
torch.set_num_threads(int(os.environ.get('NT','1')))
pk,out,ck,bands,scr=sys.argv[1:6]; sys.path.insert(0,scr)
from nebcommon import setup_path,fa_rot,mic
from ase.io import read,write
from ase.constraints import FixAtoms
from ase.optimize import BFGS,FIRE
from ase.mep import NEB
from ase.calculators.singlepoint import SinglePointCalculator
from orb_models.forcefield import pretrained
from orb_models.forcefield.calculator import ORBCalculator
P=json.load(open(scr+'/paths.json'))[pk]; NS=int(os.environ.get('NEBSTEPS','60'))
model=pretrained.ORB_PRETRAINED_MODELS['orb-v3-conservative-inf-mpa'](weights_path=ck,device='cpu',precision='float32-high',compile=False)
C=lambda:ORBCalculator(model,device='cpu')
host=read(f'{bands}/hosts/{P["host"]}.extxyz'); s=setup_path(host,P['i'],P['j'],P['sites']); fix=FixAtoms(mask=~s['mobile'])
ref=read(f'{bands}/{pk}/host_band_f64.extxyz',index=':'); assert len(ref)==7 and len(ref[0])==232
def strained(a,e):
    b=a.copy(); b.set_constraint(); p=a.positions; q=p*(1+e)
    for m in s['mols']:
        u=p[m[0]]+mic(a.cell,p[m]-p[m[0]]); c=u.mean(0); q[m]=u-c+c*(1+e)
    b.set_cell(np.array(a.cell)*(1+e),scale_atoms=False); b.positions=q; return b
os.makedirs(out,exist_ok=True); fn=f'{out}/{pk}.json'; R=json.load(open(fn)) if os.path.exists(fn) else {}
t0=time.time()
_a=ref[3].copy(); _a.calc=C(); t1=time.time(); _e=_a.get_potential_energy(); print(pk,'check: image 3 energy here',_e,'archived',ref[3].info.get('e_eV',ref[3].info),round(time.time()-t1,1),'s',flush=True)
for e in (0.0,-0.01,0.01):
    if str(e) in R: continue
    b=[strained(a,e) for a in ref]; old=[b[0].positions.copy(),b[-1].positions.copy()]; ep={}
    for k,n in (('ini',0),('fin',-1)):
        a=b[n]; a.set_constraint(fix); a.calc=C(); o=BFGS(a,logfile=None,maxstep=.1); ok=bool(o.run(fmax=.005,steps=250))
        ep[k]=dict(ok=ok,steps=int(o.nsteps),fmax=float(np.linalg.norm(a.get_forces(),axis=1).max()),E=float(a.get_potential_energy()),
                   maxrot_vs_ref=max(fa_rot(a,ref[n],s['mols'],s['mobile_mols']).values()))
        print(pk,e,k,ep[k],round(time.time()-t0),'s',flush=True)
    for n in range(1,6):
        t=n/6; b[n].positions+=(1-t)*(b[0].positions-old[0])+t*(b[-1].positions-old[1]); b[n].set_constraint(fix); b[n].calc=C()
    for n in (0,-1):
        E=b[n].get_potential_energy(); F=b[n].get_forces(apply_constraint=False).copy(); b[n].calc=SinglePointCalculator(b[n],energy=E,forces=F)
    neb=NEB(b,climb=True,method='improvedtangent'); tr=[]
    o=FIRE(neb,logfile=None); o.attach(lambda:tr.append([float(x) for x in neb.energies]+[float(neb.get_residual())])); o.run(fmax=0.0,steps=NS)
    En=np.array([x.get_potential_energy() for x in b]); kra=lambda v:1e3*(max(v[1:6])-(v[0]+v[6])/2)
    R[str(e)]=dict(ends=ep,E=En.tolist(),KRA=kra(En),fwd=1e3*(En.max()-En[0]),rev=1e3*(En.max()-En[-1]),KRA_trace=[kra(x[:7]) for x in tr[::10]],resid=float(neb.get_residual()))
    write(f'{out}/{pk}_{e:+.2f}.extxyz',[x.copy() for x in b],write_results=False); json.dump(R,open(fn,'w'),indent=1)
    print(pk,e,'KRA',round(kra(En),1),'trace',np.round(R[str(e)]['KRA_trace'],1),'resid',round(R[str(e)]['resid'],3),round(time.time()-t0),'s',flush=True)
