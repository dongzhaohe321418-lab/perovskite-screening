"""Paired Sr substitution on iodide hops. Pass the installed MACE checkpoint as argv[1]."""
import sys, json
from copy import copy
from pathlib import Path
from itertools import combinations
import numpy as np
import torch
from ase.io import read,write
from ase.geometry import find_mic
from ase.constraints import FixAtoms
from ase.optimize import BFGS
from ase.mep import NEB
from mace.calculators import MACECalculator
torch.set_num_threads(2)
out=Path(__file__).resolve().parent
calc=MACECalculator(model_paths=sys.argv[1],device='cpu',default_dtype='float64')

def mic(a,v):
    return find_mic(v,a.cell,pbc=True)[0]

def select(a):
    pb=np.where(a.numbers==82)[0]
    iod=np.where(a.numbers==53)[0]
    db=a.get_all_distances(mic=True)
    nearest={i:set(pb[np.argsort(db[i,pb])[:2]]) for i in iod}
    chosen=[]
    for anchor in [0,7,14]:
        b=pb[anchor]
        options=[]
        for i,j in combinations([k for k in iod if b in nearest[k]],2):
            if nearest[i]&nearest[j]!={b} or not 3.8<db[i,j]<5.1: continue
            options.append((abs(db[i,j]-4.55),i,j))
        _,i,j=min(options)
        sep=np.minimum(db[i,pb],db[j,pb])
        nonlocal_mask=np.array([k not in nearest[i]|nearest[j] for k in pb])
        s2=pb[np.argmin(np.where(nonlocal_mask,sep,np.inf))]
        far=pb[np.argmax(sep)]
        assert min(db[i,s2],db[j,s2])>5 and min(db[i,far],db[j,far])>8
        chosen.append((int(i),int(j),dict(host=None,N=int(b),S2=int(s2),F=int(far))))
    return chosen

def make(a,i,j,sub,b,t):
    im=a.copy()
    if sub is not None: im[sub].symbol='Sr'
    # Arc around the shared B with linearly interpolated Pb-I distance
    v0,v1=mic(a,a.positions[[i,j]]-a.positions[b])
    v=(1-t)*v0+t*v1
    im.positions[i]=a.positions[b]+v/np.linalg.norm(v)*((1-t)*np.linalg.norm(v0)+t*np.linalg.norm(v1))
    del im[j]
    im.calc=calc
    return im

def metrics(energy):
    peak=max(energy)
    return dict(fwd=peak-energy[0],rev=peak-energy[-1],kra=peak-(energy[0]+energy[-1])/2,peak=int(np.argmax(energy)))

def run(mode):
    dest=out/(mode+'.jsonl')
    with dest.open('w') as f:
        for host in ('m00','m01'):
            a=read(out/(host+'.extxyz'))
            for path,(i,j,sites) in enumerate(select(a)):
                if mode=='neb' and path!=0: continue
                b=sites['N']
                for label,sub in sites.items():
                    if mode=='neb' and label=='N': continue
                    ts=np.linspace(0,1,7 if mode=='arc' else 5)
                    band=[make(a,i,j,sub,b,t) for t in ts]
                    extra={}
                    if mode=='neb':
                        # Common mobile subset in every treatment: inorganic neighbours
                        # of the two sites and the Sr positions, including far-control strain.
                        db=a.get_all_distances(mic=True)
                        mobile=(np.min(db[[i,j]],axis=0)<4.2)|(np.min(db[[sites['S2'],sites['F']]],axis=0)<3.9)
                        mobile &= np.isin(a.numbers,[53,82])
                        mobile=np.delete(mobile,j)
                        for im in band:
                            im.set_constraint(FixAtoms(mask=~mobile))
                            im.calc=copy(calc)
                            im.calc.reset()
                        ok=[]
                        for im in (band[0],band[-1]):
                            ok.append(bool(BFGS(im,logfile=None,maxstep=.12).run(fmax=.045,steps=100)))
                        # Unwrapped straight interpolation plus original arc deviation
                        for t,im in zip(ts[1:-1],band[1:-1]):
                            im.positions+=(1-t)*(band[0].positions-make(a,i,j,sub,b,0).positions)+t*(band[-1].positions-make(a,i,j,sub,b,1).positions)
                        neb=NEB(band,climb=True,allow_shared_calculator=True,method='improvedtangent')
                        from ase.optimize import FIRE
                        opt=FIRE(neb,logfile=None,dt=.09)
                        success=bool(opt.run(fmax=.055,steps=160))
                        extra=dict(endpoints_ok=ok,band_ok=success,steps=opt.nsteps,mobile=int(sum(mobile)),residual=float(neb.get_residual()),neb_fmax=float(np.linalg.norm(neb.get_forces(),axis=1).max()))
                        write(out/f'{host}-{path}-{label}.extxyz',band,write_results=False)
                    energy=[float(im.get_potential_energy()) for im in band]
                    result=dict(host=host,path=path,i=i,j=j,class_name=label,sub=sub,dist_A=[] if sub is None else a.get_distances(sub,[i,j],mic=True).tolist(),e_eV=energy,**metrics(energy),**extra)
                    f.write(json.dumps(result)+'\n');f.flush()
                    print(host,path,label,round(result['kra'],5),extra,flush=True)
run(sys.argv[2])
