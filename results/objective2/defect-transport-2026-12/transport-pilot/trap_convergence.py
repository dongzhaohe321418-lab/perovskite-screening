"""Finite-size test of analytic trap model for iid B-site dopants."""
import csv
from pathlib import Path
import numpy as np
out=Path(__file__).resolve().parent
kT=8.617333262e-5*300; x=.01; u=-.2; t=np.exp(-u/kT)
rows=[]
for L in (8,16,32,64,128):
 for seed in range(32):
  d=np.random.default_rng([20261126,813,L,seed]).random((L,L,L))<x
  counts=np.zeros(3,dtype=np.int64)
  for axis in range(3):
   n=d.astype(np.int8)+np.roll(d,1,axis=axis)
   counts+=np.bincount(n.ravel(),minlength=3)
  p=counts/counts.sum()
  for rule in ('additive','saturated'):
   z=p@[1,t,t*t if rule=='additive' else t]
   rows.append(dict(L=L,seed=seed,rule=rule,Z=z,D=1/z,p2=p[2]))
with (out/'trap_convergence_samples.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
summary=[]
for L in (8,16,32,64,128):
 for rule in ('additive','saturated'):
  rr=[r for r in rows if r['L']==L and r['rule']==rule]
  exact=1/((1-x+x*t)**2 if rule=='additive' else (1-(1-(1-x)**2)+(1-(1-x)**2)*t))
  summary.append(dict(L=L,rule=rule,mean_D=np.mean([r['D'] for r in rr]),sd_D=np.std([r['D'] for r in rr],ddof=1),inverse_mean_Z=1/np.mean([r['Z'] for r in rr]),infinite_limit=exact,n=32))
with (out/'trap_convergence_summary.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=summary[0]);w.writeheader();w.writerows(summary)
for r in summary: print(r)
