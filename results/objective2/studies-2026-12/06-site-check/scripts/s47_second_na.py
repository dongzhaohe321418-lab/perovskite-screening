#!/usr/bin/env python3
"""Second Na set (PRESPEC, second step): force-corrected geometries (k = 0.3 eV/A^2) of each defect and of its host in the same free region.
  s47_second_na.py <member> <label:defect cell> [...]   writes cells/T9/s9_<member>_<label> and s9_<member>_<label>_host"""
import sys, os, gzip, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, s42_delta as DL, s3lib as L
L.THREADS = 1; L.load_s46(); L.mace_calc()
import torch; torch.set_num_threads(1)
from mace.calculators import mace_mp
base = mace_mp(model='medium', device='cpu', default_dtype='float32'); R9 = os.path.join(L.CELLS, 'T9'); K = .3
IDX = {os.path.basename(p): p for r in ('/home/user/w/data/raw', '/home/user/w/data/b', '/home/user/w/data/s7', '/home/user/w/data/s8') for d, _, fs in os.walk(r, followlinks=True) for p in [os.path.join(d, f) for f in fs if not f.startswith('._')]}
find = lambda n, e: next(IDX[n + x] for x in ('.%s.gz' % e, '.%s' % e) if n + x in IDX)


T4 = '/home/user/w/s3/s3_tranche34_geometries/cells/T4_m26'


def geom(n, host):
    if os.path.exists(os.path.join(T4, n, 'relaxed.extxyz')):       # m26 dopant cells: geometry file, checked against the positions printed by DFT
        a = L.read_geom(n, 'relaxed', T4); t = open(find(n, 'out')).read(); al = float(re.search(r'alat\)\s+=\s+(\S+)', t).group(1)) * .529177210903
        x = np.array([[float(v) for v in r] for r in re.findall(r'tau\(\s*\d+\) = \(\s*(\S+)\s+(\S+)\s+(\S+)', t)[:len(a)]]) * al
        assert np.abs(L.mic(x - a.positions, a.cell.array)).max() < 1e-4, n; return a
    p = find(n, 'in') if any(n + x in IDX for x in ('.in', '.in.gz')) else 'PROJECT_FILES/na-site-check/%sinputs/%s.in' % ('sr/' if n.startswith('s8') else '', n)
    t = gzip.open(p, 'rt').read() if p.endswith('.gz') else open(p).read(); rows = [x.split() for x in t[t.index('ATOMIC_POSITIONS'):].split('\n')[1:]]; rows = rows[:next((i for i, r in enumerate(rows) if len(r) < 4), len(rows))]
    return L.Atoms([r[0] for r in rows], positions=[[float(v) for v in r[1:4]] for r in rows], cell=host.cell.array, pbc=True)


if '--sr' in sys.argv: sys.argv.remove('--sr'); R9 = os.path.join(L.CELLS, 'T10')      # Sr: prediction only, no DFT
m = sys.argv[1]; host = L.arch_cell('s2_%s_host' % m); hg = geom('s2_%s_host' % m, host); assert np.abs(L.mic(hg.positions - host.positions, host.cell.array)).max() < 1e-5
for a in sys.argv[2:]:
    lab, c = a.split(':'); at = geom(c, host); D = L.mic((at.positions[:, None] - host.positions[None]).reshape(-1, 3), host.cell.array).reshape(len(at), len(host), 3); d = np.linalg.norm(D, axis=2); same = L.syms(at)[:, None] == L.syms(host)[None]
    fixed = {i: int(np.flatnonzero((d[i] < 1e-4) & same[i])[0]) for i in range(len(at)) if ((d[i] < 1e-4) & same[i]).any()}
    free = [i for i in range(len(at)) if i not in fixed]; hfree = sorted(set(range(len(host))) - set(fixed.values()))
    for name, geo, fr, src in (('s9_%s_%s' % (m, lab), at, free, c), ('s9_%s_%s_host' % (m, lab), hg, hfree, 's2_%s_host' % m)):
        if os.path.exists(os.path.join(R9, name, 'corr.json')): continue
        x, r = DL.run(find(src, 'out'), geo, fr, fmax=.015, steps=300, base=base, k=K); os.makedirs(os.path.join(R9, name), exist_ok=True); x.info = {}
        r.update(cell=name, source=src, k=K, free=fr, n_free=len(fr)); L.write_geom(name, 'relaxed', x, R9); json.dump(r, open(os.path.join(R9, name, 'corr.json'), 'w'), indent=1); print({k: v for k, v in r.items() if k != 'free'}, flush=True)
