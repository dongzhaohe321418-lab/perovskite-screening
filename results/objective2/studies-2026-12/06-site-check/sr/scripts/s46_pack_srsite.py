#!/usr/bin/env python3
"""Inputs, checks and table of tranche 8 (Sr site). No DFT is run.  s46_pack_srsite.py <out> <folder with bulk SrI2 inputs>"""
import sys, os, json, hashlib, gzip, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, s3lib as L, s07_inputs as S
R = os.path.join(L.CELLS, 'T8'); out, bulk = sys.argv[1:3]; os.makedirs(out, exist_ok=True); rows = []
tm = lambda m: gzip.open(os.path.join(L.C3B, 'raw', 's2_%s_host.in.gz' % m), 'rb').read().decode()
for m in ('m02', 'm12', 'm16', 'm26'):       # writer control, Sr species row included
    for w, lab, q in (('s2_%s_host' % m, 's2_%s_host' % m, 0), ('s2_%s_Sr124p0_novac' % m, 's2_%s_Sr124o0_novac' % m, 0)):
        assert S.write_input(L.arch_cell(w), lab, q, tm(m)) == gzip.open(os.path.join(L.C3B, 'raw', lab + '.in.gz'), 'rb').read().decode(), lab
NEL = {'Sri': 1070 + 10 - 2, 'SrFA': 1070 - 19 + 10 - 1, 'SrCs': 1070 - 9 + 10 - 1, 'SrFA_VFA': 1070 - 38 + 10}
for n in sorted(os.listdir(R)):
    me = L.read_meta(n, R); at = L.read_geom(n, 'relaxed', R); r = json.load(open(os.path.join(R, n, 'relax.json'))); host = L.arch_cell('s2_%s_host' % me['member'])
    L.assert_fixed_at_host(at, me['hmap'], me['free'], host); z, ne = S.n_electrons(at, me['tot_charge']); k = n.split('_', 2)[2]; k = 'Sri' if k.startswith('Sri') else k; assert ne == NEL[k], (n, ne); assert r['converged']
    txt = S.write_input(at, n, me['tot_charge'], tm(me['member'])); open(os.path.join(out, n + '.in'), 'w').write(txt)
    s = L.syms(at); d = at.get_all_distances(mic=True); np.fill_diagonal(d, 9); h = np.isin(s, ['Sr', 'Pb', 'I', 'Cs']); i = int(np.flatnonzero(s == 'Sr')[0])
    rows.append(dict(cell=n, charge=me['tot_charge'], nat=len(at), electrons=ne, free=me['n_free'], fmax=r['fmax_final_free_eVA'], E_mace=r['E_mace_eV'], min_heavy_A=round(float(d[np.ix_(h, h)].min()), 2), min_any_A=round(float(d.min()), 2),
                     Sr_I_A=[round(float(x), 2) for x in np.sort(d[i][s == 'I'])[:7]], Sr_Pb_A=round(float(d[i][s == 'Pb'].min()), 2), Sr_N_A=round(float(d[i][s == 'N'].min()), 2))); print(rows[-1])
o = ['s8_bulk_SrI2_exp', 's8_bulk_SrI2_vcr'] + sorted((r['cell'] for r in rows), key=lambda n: ('m02' not in n, n))
for n in o[:2]: shutil.copy(os.path.join(bulk, n + '.in'), out)
open(os.path.join(out, 'ORDER_RUN'), 'w').write('\n'.join(o) + '\n'); open(os.path.join(out, 'SHA256SUMS'), 'w').write(''.join('%s  %s.in\n' % (hashlib.sha256(open(os.path.join(out, n + '.in'), 'rb').read()).hexdigest(), n) for n in o))
json.dump(rows, open(os.path.join(out, 'inputs.json'), 'w'), indent=1); print(len(o), 'inputs')
