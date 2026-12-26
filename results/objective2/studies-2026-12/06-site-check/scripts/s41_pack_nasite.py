#!/usr/bin/env python3
"""Inputs, checks and table of tranche 7. No DFT is run.   s41_pack_nasite.py <out folder> <folder with bulk inputs> <archived s3_m02_Nai.in>"""
import sys, os, json, hashlib, gzip, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, s3lib as L, s07_inputs as S
R7 = os.path.join(L.CELLS, 'T7'); out, bulk, nai = sys.argv[1:4]; os.makedirs(out, exist_ok=True); rows = []
tm = lambda m: gzip.open(os.path.join(L.C3B, 'raw', 's2_%s_host.in.gz' % m), 'rb').read().decode()
for m in ('m02', 'm12', 'm16', 'm26'):       # the writer must reproduce archived inputs byte for byte
    for w, q in (('s2_%s_host' % m, 0), ('s2_%s_VX53' % m, 1)):
        assert S.write_input(L.arch_cell(w), w, q, tm(m)) == gzip.open(os.path.join(L.C3B, 'raw', w + '.in.gz'), 'rb').read().decode(), w
for n in sorted(os.listdir(R7)):
    if not os.path.exists(os.path.join(R7, n, 'relax.json')): print('MISSING', n); continue
    me = L.read_meta(n, R7); at = L.read_geom(n, 'relaxed', R7); r = json.load(open(os.path.join(R7, n, 'relax.json'))); host = L.arch_cell('s2_%s_host' % me['member'])
    L.assert_fixed_at_host(at, me['hmap'], me['free'], host); z, ne = S.n_electrons(at, me['tot_charge']); assert ne % 2 == 0, n
    txt = S.write_input(at, n, me['tot_charge'], tm(me['member'])); open(os.path.join(out, n + '.in'), 'w').write(txt)
    s = L.syms(at); d = at.get_all_distances(mic=True) if len(at) < 400 else None; np.fill_diagonal(d, 9); heavy = np.isin(s, ['Na', 'Pb', 'I', 'Cs']); hh = d[np.ix_(heavy, heavy)].min()
    row = dict(cell=n, charge=me['tot_charge'], nat=len(at), electrons=ne, free=me['n_free'], converged=r['converged'], fmax=r['fmax_final_free_eVA'], E_mace=r['E_mace_eV'], min_heavy_A=float(hh), min_any_A=float(d.min()))
    if (s == 'Na').any():
        i = int(np.flatnonzero(s == 'Na')[-1]); k = np.argsort(np.where(s == 'I', d[i], 99))[:6]; row['Na_I_A'] = [round(float(d[i][j]), 2) for j in k]; row['d_V127_site_A'] = round(float(L.dist_to(at, host.positions[127])[i]), 2)
    if n.endswith('_V127'):
        p = L.read_geom(me['partners']['D'], 'relaxed', R7); row['Na_shift_A'] = round(float(np.linalg.norm(L.mic(at.positions[-1] - p.positions[-1], host.cell.array))), 2)
        dv = L.dist_to(at, host.positions[127]); row['nearest_to_vacancy'] = [str(s[int(np.argmin(dv))]), round(float(dv.min()), 2)]
        mols = L.molecules(host); X = L.arch_cell(me['partners']['X']); KEEP = [i for i in range(233) if i != 127]
        rot = [L.fa_rotations(a, h, host, mols) for a, h in ((p, L.read_meta(me['partners']['D'], R7)['hmap']), (X, KEEP), (at, me['hmap']))]
        row['fa_unmatched_deg'] = round(max(L.angle_deg(rot[2][c][1] @ (rot[0][c][1] @ rot[1][c][1]).T) for c in mols), 1)
        E = [L.record(me['partners'][k])['relax']['E_mace_eV'] for k in ('X', 'host')]; row['Eb_mace_meV'] = round(1000 * (r['E_mace_eV'] - json.load(open(os.path.join(R7, me['partners']['D'], 'relax.json')))['E_mace_eV'] - E[0] + E[1]), 1)
    row['sha256'] = hashlib.sha256(txt.encode()).hexdigest(); rows.append(row); print({k: v for k, v in row.items() if k != 'sha256'})
shutil.copy(nai, os.path.join(out, 's3_m02_Nai.in'))
b = sorted(f for f in os.listdir(bulk) if f.endswith('.in'))
for f in b: shutil.copy(os.path.join(bulk, f), out)
names = [r['cell'] for r in rows]; m2 = ['s7_m02_NaiW10', 's7_m02_NaiW05', 's3_m02_Nai', 's7_m02_NaFA', 's7_m02_NaCs', 's7_m02_VFA', 's7_m02_VCs', 's7_m02_VPb124', 's7_m02_NaPb124_Nai13', 's7_m02_NaiW10_V127']
o = [f[:-3] for f in b] + [n for n in m2 if n in names or n == 's3_m02_Nai'] + sorted((n for n in names if '_m02_' not in n), key=lambda n: ('_V127' in n, 'far' in n, n)); assert len(set(o)) == len(o) == len(rows) + 1 + len(b)
open(os.path.join(out, 'ORDER_RUN'), 'w').write('\n'.join(o) + '\n')
open(os.path.join(out, 'SHA256SUMS'), 'w').write(''.join('%s  %s.in\n' % (hashlib.sha256(open(os.path.join(out, n + '.in'), 'rb').read()).hexdigest(), n) for n in o))
json.dump(rows, open(os.path.join(out, 'inputs.json'), 'w'), indent=1); print(len(o), 'inputs')
