#!/usr/bin/env python3
"""Dispersion energies of the Na and Sr cells with three PBE corrections: D3(BJ), D3(0), D4 (charge-dependent C6).  s56_disp_methods.py <d3.json (list of cells)> <out.json>"""
import sys, os, re, gzip, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
from s49_d3 import last_geom, ROOTS


def one(a):
    from dftd3.ase import DFTD3
    from dftd4.interface import DispersionModel, DampingParam
    import numpy as np
    n, p = a; t = gzip.open(p, 'rt', errors='replace').read() if p.endswith('.gz') else open(p, errors='replace').read(); at = last_geom(t); r = {}
    for k, c in (('d3bj', DFTD3(method='PBE', damping='d3bj')), ('d3zero', DFTD3(method='PBE', damping='d3zero'))): at.calc = c; r[k] = float(at.get_potential_energy())
    B = .529177210903; r['d4'] = 27.211386245988 * float(DispersionModel(at.numbers, at.positions / B, 0., at.cell.array / B, np.array([True] * 3)).get_dispersion(DampingParam(method='PBE'), grad=False)['energy'])
    return n, r


if __name__ == '__main__':
    need = set(json.load(open(sys.argv[1]))) | {'s8_bulk_SrI2_exp'}; P = {}
    for d, _, fs in os.walk(ROOTS, followlinks=True):
        for f in fs:
            m = re.match(r'(s\d\w*?_.*?)(\.p\d)?\.out(\.gz)?$', f)
            if m and not f.startswith('._') and m.group(1) in need: P.setdefault(m.group(1), os.path.join(d, f))
    with Pool(4) as pool: D = dict(pool.imap_unordered(one, sorted(P.items())))
    json.dump({k: {n: D[n][k] for n in D} for k in ('d3bj', 'd3zero', 'd4')}, open(sys.argv[2], 'w'), indent=0); print(len(D), 'of', len(need))
