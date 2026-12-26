#!/usr/bin/env python3
"""Tranche 7 (2026-12-25): the dopant matrix of tranche 5 (s23_matrix.py, host m02) in a second host, nine elements.

Same recipe and functions: archived Sr starts of the host with Sr -> element, archived free set of the site, every other atom at its
relaxed-host position, MACE-MP-0 medium, project's relax_frozen, FIRE to 0.01 eV/A, step cap 3000, vacancy at I127. No DFT is run.
  s41_matrix_host.py build <member>
  s41_matrix_host.py relax <member> <threads> <cell> ...        resumable: a cell with relaxed.extxyz is skipped
  s41_matrix_host.py control <member> <threads> <cell>          relax an archived tranche-4 cell again and compare; writes nothing
"""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s3lib as L
from s23_matrix import EL, SITES, FIRST, VI, KEEP, CAP, tv
ORDER = ('K', 'Tl', 'Ag', 'Ca', 'Ba', 'Sn', 'Y', 'Sb', 'La')
ROOT = lambda m: os.path.join(L.CELLS, 'T7_' + m)
name = lambda m, el, j, vac: 's7_%s_%sPb%d' % (m, el, j) + ('_V127' if vac else '')
cells = lambda m, els=ORDER: [name(m, el, j, v) for el in els for j in SITES for v in (False, True)]


def build(m):
    host = L.arch_cell('s2_%s_host' % m); assert host.symbols[VI] == 'I'
    for el in ORDER:
        q = EL[el][0]
        for j in SITES:
            assert host.symbols[j] == 'Pb'
            for leg in ('novac', 'vac'):
                wid = 's2_%s_Sr%dp0_%s' % (m, j, leg); rec = L.record(wid)
                at = L.arch_cell(wid, 'start'); k = [i for i, s in enumerate(L.syms(at)) if s == 'Sr']
                par = host if leg == 'novac' else L.arch_cell('s2_%s_VB%d' % (m, j))
                assert len(k) == 1 and k[0] == (j if leg == 'novac' else tv(j)) and np.array_equal(at.positions, par.positions)
                reg = json.load(open(os.path.join(L.C3B, 'regions', '%s_B%d.json' % (m, j))))['free']
                assert rec['free'] == (reg if leg == 'novac' else L.record('s2_%s_VB%d' % (m, j))['free'])
                at.symbols[k[0]] = el
                info = {'member': m, 'kind': 'D' if leg == 'novac' else 'DX', 'el': el, 'sites': [j], 'q_el': q, 'tot_charge': q + (0 if leg == 'novac' else 1),
                        'built_from': wid + '/start (Sr -> %s)' % el, 'free_from': 'archived region %s_B%d (record %s)' % (m, j, wid)}
                if leg == 'vac':
                    info['partners'] = {'D': name(m, el, j, False), 'X': 's2_%s_VB%d' % (m, j), 'host': 's2_%s_host' % m}
                L.new_cell(name(m, el, j, leg == 'vac'), at, list(range(233)) if leg == 'novac' else KEEP, rec['free'], info, root=ROOT(m))
    print(len(os.listdir(ROOT(m))), 'cells')


def relax(m, names, control=False):
    host = L.arch_cell('s2_%s_host' % m); calc, info = L.mace_calc(); root = os.path.join(L.CELLS, 'T4_' + m) if control else ROOT(m)
    for n in names:
        d = L.cdir(n, root)
        if os.path.exists(os.path.join(d, 'relaxed.extxyz')) and not control:
            continue
        me = L.read_meta(n, root); at = L.read_geom(n, 'start', root); L.assert_fixed_at_host(at, me['hmap'], me['free'], host)
        snap, rec = L.relax(at, calc, me['free'], 0.01, logfile=None if control else os.path.join(d, 'fire.log'), steps=CAP)
        if control:
            old = json.load(open(os.path.join(d, 'relax.json'))); dx = np.abs(snap.positions - L.read_geom(n, 'relaxed', root).positions).max()
            print('CONTROL', n, 'steps', rec['steps'], old['steps'], 'dE %.2e eV' % (rec['E_mace_eV'] - old['E_mace_eV']), 'max dx %.2e A' % dx, '%.0fs' % rec['wall_s'], flush=True)
            continue
        L.write_geom(n, 'relaxed', snap, root)
        rec.update({'name': n, 'calculator': {x: info[x] for x in ('sha256', 'file', 'dtype', 'threads', 'versions')}})
        json.dump(rec, open(os.path.join(d, 'relax.json'), 'w'), indent=1)
        print(n, rec['steps'], rec['converged'], '%.5f' % rec['E_mace_eV'], '%.4f' % rec['fmax_final_free_eVA'], '%.0fs' % rec['wall_s'], flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'build':
        build(sys.argv[2])
    else:
        L.THREADS = int(sys.argv[3]); relax(sys.argv[2], sys.argv[4:], control=sys.argv[1] == 'control')
