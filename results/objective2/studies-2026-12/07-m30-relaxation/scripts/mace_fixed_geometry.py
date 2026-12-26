"""Fixed-geometry (MACE-MP-0) Na/Bi cells in m30 by the tranche-4 procedure: archived Sr start cell with Sr -> X, archived free set,
FIRE (ASE defaults) to 0.01 eV/A. usage: mace_fixed_geometry.py <c1 cells dir> <refs dir> <model> <out dir> <job> [<job> ...]
job = X:site:leg, for example Na:136:vac. A Sr job is a control against the archived relaxed cell."""
import json, os, re, sys, time
import numpy as np, torch
torch.set_num_threads(2)
torch.serialization.add_safe_globals([slice])
from ase.io import read, write
from ase.constraints import FixAtoms
from ase.optimize import FIRE
from mace.calculators import MACECalculator
cells, refs, model, out = sys.argv[1:5]
calc = MACECalculator(model_paths=model, device='cpu', default_dtype='float64')
for job in sys.argv[5:]:
    X, j, leg = job.split(':'); j = int(j); vac = leg == 'vac'; d = f'{cells}/s2_m30_Sr{j}p0_{leg}'
    a = read(f'{d}/start.extxyz'); a.calc = None; s = j - (1 if vac and j > 127 else 0)
    assert [i for i, x in enumerate(a.get_chemical_symbols()) if x == 'Sr'] == [s]
    a.symbols[s] = X
    free = json.load(open(f'{refs}/m30_B{j}.json'))['free']; h = [i for i in range(233) if not (vac and i == 127)]
    fr = [i for i, x in enumerate(h) if x in set(free)]
    a.set_constraint(FixAtoms(indices=[i for i in range(len(a)) if i not in set(fr)])); a.calc = calc
    t = time.time(); opt = FIRE(a, logfile=None); ok = bool(opt.run(fmax=0.01, steps=10000))
    f = float(np.linalg.norm(a.get_forces(), axis=1).max())
    r = dict(job=job, steps=opt.get_number_of_steps(), converged=ok, fmax=f, E_mace_eV=float(a.get_potential_energy()), n_free=len(fr), wall_s=round(time.time() - t))
    if X == 'Sr':
        b = read(f'{d}/relaxed.extxyz'); r['max_dev_from_archive_A'] = float(np.linalg.norm(a.positions - b.positions, axis=1).max())
    b = a.copy(); b.set_constraint(); b.info = {}; b.arrays = {k: v for k, v in b.arrays.items() if k in ('numbers', 'positions')}
    write(f'{out}/{X}{j}_{leg}.extxyz', b, format='extxyz'); json.dump(r, open(f'{out}/{X}{j}_{leg}.json', 'w')); print(json.dumps(r), flush=True)
