#!/usr/bin/env python3
"""Diagnostic: take a strained relaxed defect back to zero strain and relax. Same minimum as the zero-strain cell = the molecule turns smoothly with strain. back.py <member> <tag> <defect>"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s8_strain as X
from ase import Atoms
L = X.L; m, t, d = sys.argv[1:4]; root = X.ROOT8(m); L.THREADS = 2; calc, _ = L.mace_calc(); g = lambda q: L.read_geom(q, 'relaxed', root)
h, h0, a0, me = X.host_of(m), g(X.name(m, t, 'host')), g(X.name(m, t, d)), L.read_meta(X.name(m, t, d), root); hm, free = me['hmap'], me['free']; fs = set(free); pos = np.empty((len(a0), 3))
for i, k in enumerate(hm):
    b, b0 = (h.positions[k], h0.positions[k]) if k >= 0 else (X.bridge(h, X.KI)[0], X.bridge(h0, X.KI)[0]); pos[i] = b + (L.mic(a0.positions[i] - b0, h0.cell.array)[0] if i in fs else 0.0)
r2 = root + '/back'; os.makedirs(r2, exist_ok=True); n = '%s_from_%s' % (X.name(m, 'z', d), t)
L.new_cell(n, Atoms(numbers=a0.numbers.copy(), positions=pos, cell=h.cell.array.copy(), pbc=True), hm, free, {'member': m, 'defect': d, 'tot_charge': X.Q[d], 'diagnostic': True}, root=r2)
X.do_relax(r2, n, calc, h, wall=(X.KI, X.N) if d == 'Ii175' else None)
z = g(X.name(m, 'z', d)); b = L.read_geom(n, 'relaxed', r2); mol = L.molecules(h); r = L.fa_rotations(b, hm, h, mol); q = L.fa_rotations(z, hm, h, mol); e = lambda p: json.load(open(p + '/relax.json'))['E_mace_eV']
print('against the zero-strain cell: dE %.1f meV, largest FA difference %.1f deg' % (1e3 * (e(L.cdir(n, r2)) - e(L.cdir(X.name(m, 'z', d), root))), max(L.angle_deg(r[c][1] @ q[c][1].T) for c in r)), flush=True)
