#!/usr/bin/env python3
"""Gate 3 of PRESPEC.md: one repair of quartets with an unmatched FA turn of 10 degrees or more (MACE-MP-0, no DFT).
  s42_repair_matrix_host.py list <member>                       unmatched turn of every finished quartet (no energies printed)
  s42_repair_matrix_host.py run <member> <threads> <el>:<site> ...
D restart = relaxed D+V with I127 put back at its host position; D+V restart = relaxed D without I127. Stored in cells/T7R_<member>.
"""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s3lib as L
from s41_matrix_host import ROOT, ORDER, SITES, VI, KEEP, CAP, name
RROOT = lambda m: os.path.join(L.CELLS, 'T7R_' + m)
LIMIT = 10.0
done = lambda root, n: os.path.exists(os.path.join(root, n, 'relax.json'))
energy = lambda root, n: json.load(open(os.path.join(root, n, 'relax.json')))['E_mace_eV']


def unmatched(m, el, j, rootD, rootX, host, mols):
    """Largest FA rotation in D+V that is not the product of the rotations in D and in the archived vacancy cell (as s21_sub.quartet)."""
    aD = L.read_geom(name(m, el, j, False), 'relaxed', rootD); aX = L.read_geom(name(m, el, j, True), 'relaxed', rootX); aV = L.arch_cell('s2_%s_VB%d' % (m, j))
    rD, rV, rX = (L.fa_rotations(a, h, host, mols) for a, h in ((aD, list(range(233))), (aV, KEEP), (aX, KEEP)))
    d = np.minimum(L.dist_to(host, host.positions[VI]), L.dist_to(host, host.positions[j]))
    return max((L.angle_deg(rX[c][1] @ (rD[c][1] @ rV[c][1]).T), c) for c in mols if d[c] < 6.0)


def choose(m, el, j, host, mols):
    """(root of D, root of D+V, unmatched turn, carbon) by the rule of gate 3."""
    A, R = ROOT(m), RROOT(m); u0 = unmatched(m, el, j, A, A, host, mols)
    if u0[0] < LIMIT or not done(R, name(m, el, j, False)) or not done(R, name(m, el, j, True)):
        return (A, A) + u0
    c = [(energy(a, name(m, el, j, False)) + energy(b, name(m, el, j, True)), a, b) + unmatched(m, el, j, a, b, host, mols) for a in (A, R) for b in (A, R)]
    ok = [x for x in c if x[3] < LIMIT]
    return min(ok, key=lambda x: x[0])[1:] if ok else (A, A) + u0


def run(m, todo):
    host = L.arch_cell('s2_%s_host' % m); calc, info = L.mace_calc(); A, R = ROOT(m), RROOT(m)
    for t in todo:
        el, j = t.split(':'); j = int(j); nD, nX = name(m, el, j, False), name(m, el, j, True)
        mD, mX = L.read_meta(nD, A), L.read_meta(nX, A); aD, aX = L.read_geom(nD, 'relaxed', A), L.read_geom(nX, 'relaxed', A)
        sD = aD.copy(); sD.positions[KEEP] = aX.positions; sD.positions[VI] = host.positions[VI]
        sX = aX.copy(); sX.positions[:] = aD.positions[KEEP]
        for n, at, me, src in ((nD, sD, mD, nX + ' relaxed, I127 put back'), (nX, sX, mX, nD + ' relaxed, I127 removed')):
            if done(R, n):
                continue
            L.assert_fixed_at_host(at, me['hmap'], me['free'], host)
            L.new_cell(n, at, me['hmap'], me['free'], dict(me, built_from=src, repair=True), root=R)
            d = L.cdir(n, R); snap, rec = L.relax(at, calc, me['free'], 0.01, logfile=os.path.join(d, 'fire.log'), steps=CAP)
            L.write_geom(n, 'relaxed', snap, R); rec['name'] = n
            rec['calculator'] = {x: info[x] for x in ('sha256', 'file', 'dtype', 'threads', 'versions')}
            json.dump(rec, open(os.path.join(d, 'relax.json'), 'w'), indent=1); print('REPAIR', n, rec['steps'], rec['converged'], flush=True)


if __name__ == '__main__':
    m = sys.argv[2]
    if sys.argv[1] == 'run':
        L.THREADS = int(sys.argv[3]); run(m, sys.argv[4:])
    else:
        host = L.arch_cell('s2_%s_host' % m); mols = L.molecules(host)
        for el in ORDER:
            for j in SITES:
                if done(ROOT(m), name(m, el, j, False)) and done(ROOT(m), name(m, el, j, True)):
                    x = choose(m, el, j, host, mols); print(el, j, 'unmatched %.1f deg (C%d)' % x[2:], 'repaired' if 'T7R' in x[0] + x[1] else '', '<-- REPAIR' if x[2] >= LIMIT else '')
