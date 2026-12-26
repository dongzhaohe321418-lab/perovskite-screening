#!/usr/bin/env python3
"""Tranche 6 (2026-12-25): the two-neighbour test of tranche 3 (s21_sub.py A, host m02) in further hosts.

Same protocol, same functions: MACE-MP-0 medium, project's relax_frozen, FIRE to 0.01 eV/A, free atoms = union of the archived
regions B124 and B136 of the host, V_I at I127. No DFT is run.
  s31_pairs_hosts.py run <member> <el>[,<el>...]
Cells per host: s6_<m>_V127u, s6_<m>_<el>2Pb124_136, s6_<m>_<el>2Pb124_136_V127. m02 is the control against tranche 3.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s21_sub as T
import numpy as np
L = T.L
ROOT6 = lambda m: os.path.join(L.CELLS, 'T6_' + m)


def run(m, els):
    host = L.arch_cell('s2_%s_host' % m); root = ROOT6(m)
    u = sorted(set(T.reg(m, 124)['free']) | set(T.reg(m, 136)['free']))
    assert u == L.region(host, [host.positions[T.VI], host.positions[124], host.positions[136]]), 'union region differs from the rule'
    for j in (124, 136):
        assert host.symbols[j] == 'Pb'
        assert L.dist_to(host, host.positions[T.VI])[j] < 3.6, 'Pb%d does not neighbour I127' % j
    assert host.symbols[T.VI] == 'I'
    vs = L.arch_cell('s2_%s_VB124' % m, 'start'); assert np.array_equal(vs.positions, host.positions[T.KEEP])
    fv = [T.tv(h) for h in u if h != T.VI]
    v = 's6_%s_V127u' % m
    L.new_cell(v, vs, T.KEEP, fv, {'member': m, 'kind': 'X', 'tot_charge': 1, 'sites': [], 'el': None,
               'built_from': 's2_%s_VB124/start (relaxed host minus I127); free set: union of regions B124 and B136' % m}, root=root)
    T.relax_all(root, [v], host)
    vr = L.read_geom(v, 'relaxed', root)
    for el in els:
        d = 's6_%s_%s2Pb124_136' % (m, el)
        at = host.copy(); at.symbols[124] = el; at.symbols[136] = el
        L.new_cell(d, at, list(range(233)), u, {'member': m, 'kind': 'D', 'el': el, 'sites': [124, 136], 'tot_charge': 2 * T.Q[el],
                   'built_from': 's2_%s_host relaxed, Pb124 and Pb136 -> %s' % (m, el)}, root=root)
        at = vr.copy(); at.symbols[T.tv(124)] = el; at.symbols[T.tv(136)] = el
        L.new_cell(d + '_V127', at, T.KEEP, fv, {'member': m, 'kind': 'DX', 'el': el, 'sites': [124, 136], 'tot_charge': 2 * T.Q[el] + 1,
                   'built_from': v + ' relaxed, Pb124 and Pb136 -> ' + el, 'partners': {'D': d, 'X': v, 'host': 's2_%s_host' % m}}, root=root)
        T.relax_all(root, [d, d + '_V127'], host)


if __name__ == '__main__':
    run(sys.argv[2], sys.argv[3].split(','))
