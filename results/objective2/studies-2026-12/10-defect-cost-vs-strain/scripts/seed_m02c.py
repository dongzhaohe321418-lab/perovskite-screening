#!/usr/bin/env python3
"""Second host in its lower minimum (m02c): hosts at 0 and +1 % from m02b, start geometries of the four zero-strain defects from the relaxed m02b ones."""
import sys, os, shutil, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s8_strain as X
from ase import Atoms
L = X.L; B, C = X.ROOT8('m02b'), X.ROOT8('m02c'); os.makedirs(C, exist_ok=True)
for a, b in ((B + '/back/s8_m02b_z_host_from_e1', 's8_m02c_z_host'), (B + '/s8_m02b_e1_host', 's8_m02c_e1_host')):
    shutil.copytree(a, os.path.join(C, b))
h, h0 = X.host_of('m02c'), X.host_of('m02b')
e = L.read_geom('s8_m02c_e1_host', 'relaxed', C); print('stretched host against the new zero host: largest FA turn %.1f deg' % max(v[0] for v in L.fa_rotations(e, list(range(X.N)), h).values()))
for d in ('V127', 'Ii175', 'VA', 'VPb'):
    n0 = X.name('m02b', 'z', d); a0 = L.read_geom(n0, 'relaxed', B); me = L.read_meta(n0, B); hm, free = me['hmap'], me['free']; fs = set(free); pos = np.empty((len(a0), 3))
    for i, k in enumerate(hm):
        b, b0 = (h.positions[k], h0.positions[k]) if k >= 0 else (X.bridge(h, X.KI)[0], X.bridge(h0, X.KI)[0]); pos[i] = b + (L.mic(a0.positions[i] - b0, h0.cell.array)[0] if i in fs else 0.0)
    L.new_cell(X.name('m02c', 'z', d), Atoms(numbers=a0.numbers.copy(), positions=pos, cell=h.cell.array.copy(), pbc=True), hm, free, {'member': 'm02c', 'strain': 0.0, 'defect': d, 'tot_charge': X.Q[d], 'built_from': 'm02c zero host + displacements of ' + n0}, root=C)
print(sorted(os.listdir(C)))
