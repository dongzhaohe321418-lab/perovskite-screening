"""Paired differences and path integrity checks from each completed band."""
import csv,json
from pathlib import Path
import numpy as np
from ase.io import read
from ase.geometry import find_mic
out=Path(__file__).resolve().parent
rows=[]
for method in ('arc','neb'):
    records=[json.loads(line) for line in (out/f'{method}.jsonl').read_text().splitlines()]
    for host,path in sorted({(r['host'],r['path']) for r in records}):
        group={r['class_name']:r for r in records if (r['host'],r['path'])==(host,path)}
        if not {'host','S2','F'}<=group.keys(): continue
        for name,r in group.items():
            extra={}
            if method=='neb':
                band=read(out/f'{host}-{path}-{name}.extxyz',index=':')
                parent=read(out/f'{host}.extxyz')
                i,j=r['i'],r['j']
                ref=parent.positions.copy()
                keep=np.arange(len(parent))!=j
                h=i-int(j<i)
                ion=np.array([b.positions[h] for b in band])
                shifts=[]
                fixed=[]
                dists=[]
                for k,b in enumerate(band):
                    d=find_mic(b.positions-ref[keep],b.cell,pbc=True)[1]
                    fixed.append(float(d[np.isin(b.numbers,[1,6,7,55])].max()))
                    if k in (0,len(band)-1):
                        target=parent.positions[i if k==0 else j]
                        shifts.append(float(find_mic(b.positions[h]-target,b.cell,pbc=True)[1]))
                    if r['sub'] is not None:
                        dists.append(float(b.get_distance(h,r['sub']-int(j<r['sub']),mic=True)))
                extra=dict(endpoint_shift_max_A=max(shifts),FA_Cs_drift_A=max(fixed),min_Sr_I_path_A=min(dists) if dists else '',converged=all(r['endpoints_ok']) and r['band_ok'],neb_fmax=r['neb_fmax'])
            delta={f'{v}_minus_{label}_meV':1000*(r[v]-group[label][v]) for v in ['kra','fwd','rev'] for label in ('host','F')}
            rows.append(dict(method=method,host=host,path=path,placement=name,KRA_eV=r['kra'],**delta,**extra))
with (out/'paired.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)))
    w.writeheader();w.writerows(rows)
for r in rows:
    if r['placement']=='S2': print(r)
