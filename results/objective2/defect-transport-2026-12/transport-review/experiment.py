"""Run both agreed tests locally. Energy in eV, temperature 300 K."""
import csv
from pathlib import Path
import numpy as np
from network import KT, lattice, solve

out = Path(__file__).resolve().parent
def save(name, rows):
    with (out/name).open('w',newline='') as file:
        writer = csv.DictWriter(file,fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)

def traps():
    rows = []
    L = 128
    N = L**3
    x = .01
    w = np.exp(.2/KT)
    reference = out.parent/'transport-pilot'/'trap_convergence_samples.csv'
    if not reference.exists():
        reference = out.parent/'transport-pilot-20261126'/'trap_convergence_samples.csv'
    with reference.open() as file:
        archive = list(csv.DictReader(file))
    expected = {(int(r['seed']),r['rule']):float(r['D']) for r in archive if r['L']=='128'}
    for group,size,stream in [('original',32,813),('new',128,814),('fixed',128,815)]:
        for seed in range(size):
            rng = np.random.default_rng([20261126,stream,L,seed])
            if group == 'fixed':
                mask = np.zeros(N,bool)
                mask[rng.choice(N, round(x*N),replace=False)] = True
                mask = mask.reshape((L,L,L))
            else:
                mask = rng.random((L,L,L)) < x
            count = int(mask.sum())
            pairs = sum(np.count_nonzero(mask & np.roll(mask,1,axis=a)) for a in range(3))
            singles = 6*count - 2*pairs
            for rule in ('additive','saturated'):
                z = 1 + (singles*(w-1) + pairs*((w*w if rule=='additive' else w)-1))/(3*N)
                if group == 'original':
                    assert abs(1/z-expected[seed,rule]) < 2e-15
                rows.append(dict(group=group,seed=seed,rule=rule,L=L,dopants=count,double_neighbours=pairs,D=1/z,Z=z))
    save('trap_counts.csv',rows)

def barriers():
    rows = []
    for L in (10,12):
        i,j,dr,shared,near = lattice(L)
        zero=np.zeros(len(near))
        assert abs(solve(zero,zero[i],i,j,dr)[0]-1)<1e-11
        for x in (.01,.05):
            for seed in range(8):
                rng = np.random.default_rng([20261126,816,L,int(100*x),seed])
                dop=np.zeros(L**3,bool)
                dop[rng.choice(L**3, round(x*L**3),replace=False)]=True
                counts=dop[near].sum(axis=1)
                E=.124*counts
                Z=np.exp(-E/KT).mean()
                saddle=np.maximum(E[i],E[j])
                ratios=[]
                for geometry,extra in [('baseline',np.zeros(len(i))),('shared',.1*dop[shared]),('endpoint',.1*((counts[i]>0)|(counts[j]>0)))]:
                    d,res=solve(E,saddle+extra,i,j,dr)
                    ratios.append(d)
                    rows.append(dict(L=L,x=x,actual_x=dop.mean(),seed=seed,geometry=geometry,delta_eV=extra.max(),G=d*Z,Z=Z,D=d,residual=res))
                assert ratios[0]+1e-10 >= ratios[1] >= ratios[2]-1e-10
            print('completed',L,x,flush=True)
    save('barrier_samples.csv',rows)

if __name__=='__main__':
    traps()
    barriers()
