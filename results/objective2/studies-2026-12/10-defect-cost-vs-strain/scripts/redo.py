#!/usr/bin/env python3
"""One restart of a strained defect cell that failed the FA gate, from the relaxed cell of the same defect at another strain (rule in PRESPEC.md). redo.py <member> <failed tag> <defect> <from tag> <SITES.json>. The first attempt is kept in <root>/first/."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s8_strain as X
from ase import Atoms
L = X.L; m, t, d, s = sys.argv[1:5]; root = X.ROOT8(m); L.THREADS = 2; calc, _ = L.mace_calc(); n = X.name(m, t, d); n0 = X.name(m, s, d)
g = lambda q: L.read_geom(q, 'relaxed', root); h, h0, a0, me = g(X.name(m, t, 'host')), (X.host_of(m) if s == 'z' else g(X.name(m, s, 'host'))), g(n0), L.read_meta(n0, root); hm, free = me['hmap'], me['free']; fs = set(free)
os.makedirs(root + '/first', exist_ok=True); assert not os.path.exists(root + '/first/' + n); os.rename(L.cdir(n, root), root + '/first/' + n); pos = np.empty((len(a0), 3))
for i, k in enumerate(hm):
    b, b0 = (h.positions[k], h0.positions[k]) if k >= 0 else (X.bridge(h, X.KI)[0], X.bridge(h0, X.KI)[0]); pos[i] = b + (L.mic(a0.positions[i] - b0, h0.cell.array)[0] if i in fs else 0.0)
L.new_cell(n, Atoms(numbers=a0.numbers.copy(), positions=pos, cell=h.cell.array.copy(), pbc=True), hm, free, {'member': m, 'strain': X.STRAIN[t], 'defect': d, 'tot_charge': X.Q[d], 'built_from': 'restart: %s + displacements of %s' % (X.name(m, t, 'host'), n0)}, root=root)
X.do_relax(root, n, calc, h, wall=(X.KI, X.N) if d == 'Ii175' else None)
