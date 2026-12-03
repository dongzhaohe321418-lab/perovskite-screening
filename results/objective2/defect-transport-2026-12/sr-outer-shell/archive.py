"""Classify independently archived Sr bands by Sr distance from both hop endpoints."""
from pathlib import Path
import csv,sys
import numpy as np
from ase.io import read
from ase.geometry import find_mic
p=Path(sys.argv[1]); out=Path(__file__).resolve().parent
table=list(csv.DictReader((p/'wp2b_frames.csv').open()))
rows=[]
for folder in sorted((p/'raw').glob('m*_Sr')):
    host=folder.name.split('_')[0]
    a,b=[read(folder/f'{host}_Sr_img{k}.in.gz',format='espresso-in') for k in (0,6)]
    iod=np.where(a.numbers==53)[0]
    shifts=find_mic(b.positions[iod]-a.positions[iod],a.cell,pbc=True)[1]
    moving=int(iod[np.argmax(shifts)]); sr=int(np.where(a.numbers==38)[0][0])
    dist=[at.get_distance(moving,sr,mic=True) for at in (a,b)]
    row=dict(host=host,iodide=moving,hop_A=max(shifts),start_A=dist[0],end_A=dist[1],outer_both=min(dist)>5)
    for key in ('E_dft','E_mace'):
        values=[]
        for system in ('Sr','undoped'):
            profile={int(r['image']):float(r[key]) for r in table if r['host']==host and r['system']==system}
            values.append(max(profile[k] for k in (2,3,4))-(profile[0]+profile[6])/2)
        row[key+'_paired_sampled_KRA_meV']=(values[0]-values[1])*1000
    rows.append(row);print(row)
with (out/'historical_path_check.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
