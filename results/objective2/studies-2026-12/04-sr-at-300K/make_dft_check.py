"""Build 16 single points on 300 K frames: hosts x steps 660, 1155 x Sr on site 124 (near) or 76 (far), same frame.
usage: make_dft_check.py C3B_RAW_DIR RUNDIR OUTDIR"""
import sys,gzip,os,re,numpy as np
raw,run,out=sys.argv[1:4]; os.makedirs(out,exist_ok=True); order=[]
S={1:'H',6:'C',7:'N',53:'I',55:'Cs',82:'Pb',38:'Sr'}
for h in ('m02','m12','m16','m26'):
    z=np.load(f'{run}/{h}_V.npz'); ref=gzip.open(f'{raw}/s2_{h}_Sr124o0_vac.in.gz','rt').read()
    head,rest=ref.split('ATOMIC_POSITIONS angstrom\n'); cell=np.array([l.split() for l in head.split('CELL_PARAMETERS angstrom\n')[1].split('\n')[:3]],float)
    assert np.allclose(cell,z['cell'],atol=1e-9)
    refs=sorted(l.split()[0] for l in rest.strip().split('\n')); k=list(z['step'])
    for st in (660,1155):
        x=z['pos'][k.index(st)].astype(float)
        for s in (124,76):
            n=z['numbers'].copy(); assert n[s]==82; n[s]=38; sy=[S[i] for i in n]; assert sorted(sy)==refs
            name=f'thermal_{h}_f{st}_Sr{s}'
            t=re.sub(r"prefix\s*=.*",f"prefix           = '{name}'",head)
            o=[f'{a} {p[0]:.10f} {p[1]:.10f} {p[2]:.10f}' for q in ('Pb','Sr','I','Cs','C','N','H') for a,p in zip(sy,x) if a==q]
            open(f'{out}/{name}.in','w').write(t+'ATOMIC_POSITIONS angstrom\n'+'\n'.join(o)+'\n'); order.append(name)
open(f'{out}/ORDER_RUN','w').write('\n'.join(order)+'\n')
