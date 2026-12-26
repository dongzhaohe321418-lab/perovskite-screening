#!/usr/bin/env python3
"""Inputs of the second Na set.   s48_pack_second_na.py <out>"""
import sys, os, json, hashlib, gzip
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, s3lib as L, s07_inputs as S
R = os.path.join(L.CELLS, 'T9'); out = sys.argv[1]; os.makedirs(out, exist_ok=True); rows = []
Q = dict(V=(1, 1062), NaPb=(-1, 1066), Nai=(1, 1078))
tm = lambda m: gzip.open(os.path.join(L.C3B, 'raw', 's2_%s_host.in.gz' % m), 'rb').read().decode()
order = ['s9_%s_%s' % (m, x) for x in ('Nai', 'Nai_host', 'V', 'V_host', 'NaPb', 'NaPb_host') for m in ('m02', 'm26')]
for n in order:
    _, m, lab = n.split('_', 2); q, ne0 = (0, 1070) if lab.endswith('_host') else Q[lab]; at = L.read_geom(n, 'relaxed', R); r = json.load(open(os.path.join(R, n, 'corr.json'))); assert r['converged']
    z, ne = S.n_electrons(at, q); assert ne == ne0, (n, ne, ne0)
    h = L.arch_cell('s2_%s_host' % m); fixed = np.setdiff1d(np.arange(len(at)), r['free']); D = [L.dist_to(h, at.positions[i]).min() for i in fixed]; assert max(D) < 1e-4, n
    d = at.get_all_distances(mic=True); np.fill_diagonal(d, 9); s = L.syms(at); hv = np.isin(s, ['Na', 'Pb', 'I', 'Cs'])
    t = S.write_input(at, n, q, tm(m)); assert ("tot_charge" in t) == (q != 0) or q == 0; open(os.path.join(out, n + '.in'), 'w').write(t)
    rows.append(dict(cell=n, charge=q, nat=len(at), electrons=ne, gain_pred_meV=round(r['predicted_gain_meV'], 1), min_heavy_A=round(float(d[np.ix_(hv, hv)].min()), 2), min_any_A=round(float(d.min()), 2), max_dr_A=round(r['max_dr_A'], 2)))
    if (s == 'Na').any(): i = int(np.flatnonzero(s == 'Na')[-1]); rows[-1]['Na_I_A'] = [round(float(x), 2) for x in np.sort(d[i][s == 'I'])[:6]]
    print(rows[-1])
open(os.path.join(out, 'ORDER_RUN'), 'w').write('\n'.join(order) + '\n')
open(os.path.join(out, 'SHA256SUMS'), 'w').write(''.join('%s  %s.in\n' % (hashlib.sha256(open(os.path.join(out, n + '.in'), 'rb').read()).hexdigest(), n) for n in order)); json.dump(rows, open(os.path.join(out, 'inputs.json'), 'w'), indent=1)
