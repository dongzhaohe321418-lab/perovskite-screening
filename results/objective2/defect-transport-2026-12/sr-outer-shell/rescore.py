"""Evaluate an independent potential on the same saved MACE band geometries."""
from pathlib import Path
import json,sys
import torch
import numpy as np
from ase.io import read
from orb_models.forcefield import pretrained
from orb_models.forcefield.calculator import ORBCalculator
torch.set_num_threads(2)
model=pretrained.ORB_PRETRAINED_MODELS['orb-v3-conservative-inf-omat'](weights_path=sys.argv[1],device='cpu',precision='float64')
calc=ORBCalculator(model,device='cpu')
out=Path(__file__).resolve().parent
for path in map(Path,sys.argv[2:]):
    e=[]
    for atoms in read(path,index=':'):
        atoms.calc=calc
        e.append(float(atoms.get_potential_energy()))
    row=dict(band=path.stem,energies_eV=e,kra=max(e)-(e[0]+e[-1])/2,fwd=max(e)-e[0],rev=max(e)-e[-1],peak=int(np.argmax(e)))
    (out/(path.stem+'-orb.json')).write_text(json.dumps(row,indent=2))
