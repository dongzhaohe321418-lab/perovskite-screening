"""D3(BJ)-PBE added to the barriers at fixed geometry. usage: d3.py SET_DIR PARTA_INPUTS OUT.json"""
import sys,json,csv,numpy as np
from ase.io import read
from dftd3.ase import DFTD3
D,A,O=sys.argv[1:4];H=['m00p0','m01p0','m02p0','m02p1'];K={}
for h in H:
    for s,t in((-1,'c1'),(0,None),(1,'e1')):
        e={}
        for x in('ini','ts','fin'):
            a=read(f'{D}/inputs/s10_{h}_{t}_{x}.in' if t else f'{A}/s8_{h}_host_{x}.in',format='espresso-in');a.set_constraint();a.calc=DFTD3(method='PBE',damping='d3bj');e[x]=a.get_potential_energy()*1e3
        K[h,s]=e['ts']-(e['ini']+e['fin'])/2
P={(r['hop'],int(r['strain_pct'])):float(r['KRA_dft']) for r in csv.DictReader(open(D+'/results.csv'))}
f=lambda v:'%s mean %.1f'%([round(x,1) for x in v],np.mean(v))
print('D3 part of the barrier at 0:',f([K[h,0] for h in H]))
for n,Q in(('D3 part',K),('PBE',P),('PBE+D3',{k:P[k]+K[k] for k in K})): print(n,'barrier 0',f([Q[h,0] for h in H]),'| C',f([Q[h,-1]-Q[h,0] for h in H]),'| T',f([Q[h,1]-Q[h,0] for h in H]))
json.dump({f'{h}_{s:+d}':K[h,s] for h,s in K},open(O,'w'),indent=1)
