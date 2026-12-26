#!/usr/bin/env python3
"""How much can a dopant slow vacancies if it only acts on the iodide sites around it? Lattice model, 300 K.

usage: python blocking_limit.py     writes blocking_limit.csv (numpy, scipy; about a minute)
Uses ../../defect-transport-2026-12/science/transport/lattice_model.py, a 12 x 12 x 12 cell and four dopant arrangements per row."""
import csv, importlib.util, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('lm', os.path.join(HERE, '../../defect-transport-2026-12/science/transport/lattice_model.py'))
lm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lm)
kT = 0.025852
L = 12
N, I, J, D, Bn, An = lm.build(L)
pos = np.zeros((N, 3))
for i in range(L):
    for j in range(L):
        for k in range(L):
            for a in range(3):
                s = ((i * L + j) * L + k) * 3 + a
                pos[s] = [i, j, k]
                pos[s, a] += .5
rng = np.random.default_rng(20261225)
rows = []


def run(label, x, fn, ns=4):
    v = []
    for _ in range(ns):
        E, n, delta = fn(x)
        G, Z = lm.deff(E, 'trap' if delta is None else 'max', kT, N, I, J, D, delta or 0.0, n)
        v.append(G / Z)
    rows.append((label, x, np.mean(v), np.std(v, ddof=1) / ns ** .5 if ns > 1 else float('nan')))
    print(f'{label:46s} x={x:5.3f} D/D0={np.mean(v):.4f} +- {rows[-1][3]:.4f}')


def shell(kind, E1, delta):
    def f(x):
        E, n = lm.site_energy(kind, x, E1, N, L, I, J, Bn, An, rng, 'saturating')
        return E, n, delta
    return f


def two_shells(x):
    """All 30 iodide sites within the second shell of a B-site dopant closed: 6 at 0.5 a and 24 at sqrt(1.25) a."""
    hit = np.zeros(N, bool)
    for d in np.flatnonzero(rng.permutation(L ** 3) < round(x * L ** 3)):
        r = pos - np.array([d // (L * L), (d // L) % L, d % L])
        r -= L * np.round(r / L)
        hit |= (r ** 2).sum(1) < 1.3
    return np.where(hit, 0.6, 0.), hit.astype(int), 0.0


for x in (0.01, 0.03, 0.05, 0.10):
    run('no dopant check (E=0)', x, shell('B', 0.0, 0.0), 1)
    run('Sr-like: +124 meV first shell', x, shell('B', 0.124, 0.0))
    run('B site, first shell fully closed (+0.6 eV)', x, shell('B', 0.6, 0.0))
    run('A site, first shell fully closed (+0.6 eV)', x, shell('A', 0.6, 0.0))
    run('B site, first+second shell closed (30 iodides)', x, two_shells)
with open(os.path.join(HERE, 'blocking_limit.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['case', 'dopant_fraction', 'D_over_D0_300K', 'se'])
    w.writerows(rows)
