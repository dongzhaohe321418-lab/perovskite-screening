#!/usr/bin/env python3
"""Inputs, checks and tables of the pair cells (hosts m12, m16, m26; m02 as control). No DFT is run.
  s32_pack_pairs.py <output folder> <member>[,<member>...]      cells not relaxed yet are listed as missing
"""
import sys, os, json, hashlib, gzip, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s21_sub as T, s07_inputs as S
from s31_pairs_hosts import ROOT6
L = T.L
outd, members = sys.argv[1], sys.argv[2].split(',')
os.makedirs(outd, exist_ok=True); rows, missing = [], []
ELS = ('Na', 'Sr', 'Bi')
for m in members:
    root = ROOT6(m); host = L.arch_cell('s2_%s_host' % m); mols = L.molecules(host); tmpl = T.template(m)
    for wid in ('s2_%s_host' % m, 's2_%s_Sr124p0_vac' % m, 's2_%s_VB76' % m):      # the writer must reproduce archived inputs byte for byte
        lab = L.record(wid)['labels'][0]; raw = gzip.open(os.path.join(L.C3B, 'raw', lab + '.in.gz'), 'rb').read().decode()
        assert S.write_input(L.arch_cell(wid), lab, {'host': 0, 'V': 1, 'DV': 1}[L.record(wid)['cell_kind']], tmpl) == raw, lab
    for n in ['s6_%s_V127u' % m] + ['s6_%s_%s2Pb124_136%s' % (m, el, s) for el in ELS for s in ('', '_V127')]:
        if not os.path.exists(os.path.join(root, n, 'relax.json')):
            missing.append(n); continue
        me = L.read_meta(n, root); at = L.read_geom(n, 'relaxed', root); r = json.load(open(os.path.join(root, n, 'relax.json')))
        L.assert_fixed_at_host(at, me['hmap'], me['free'], host)
        txt = S.write_input(at, n, me['tot_charge'], tmpl); open(os.path.join(outd, n + '.in'), 'w').write(txt)
        z, ne = S.n_electrons(at, me['tot_charge']); assert ne % 2 == 0
        row = dict(cell=n, host=m, el=me['el'], charge=me['tot_charge'], nat=len(at), electrons=ne, free=me['n_free'], steps=r['steps'],
                   converged=r['converged'], fmax=r['fmax_final_free_eVA'], E_mace=r['E_mace_eV'], sha256=hashlib.sha256(txt.encode()).hexdigest())
        if me['kind'] == 'DX':
            q = T.quartet(m, root, n, host, mols); row.update(Eb_mace_meV=q['Eb_meV'], fa_unmatched_deg=q['unmatched'][0], nearest_to_vacancy=q['refill'], dopant_vacancy_A=q['d_dopant_vac'], dopant_shift_A=q['shift'])
        rows.append(row)
new = [r for r in rows if r['host'] != 'm02']
open(os.path.join(outd, 'SHA256SUMS'), 'w').write(''.join('%s  %s.in\n' % (r['sha256'], r['cell']) for r in rows))
new.sort(key=lambda r: ({None: 0, 'Na': 0, 'Sr': 1, 'Bi': 2}[r['el']]))      # stable: vacancy cells and Na of all hosts first, then Sr, then Bi
open(os.path.join(outd, 'ORDER_RUN'), 'w').write(''.join(r['cell'] + '\n' for r in new))
json.dump({'rows': rows, 'missing': missing}, open(os.path.join(outd, 'inputs.json'), 'w'), indent=1)
print(len(rows), 'cells written; missing', missing, '; all converged', all(r['converged'] for r in rows))
for r in rows:
    print('%-28s q%+d ne %d free %d steps %d fmax %.4f' % (r['cell'], r['charge'], r['electrons'], r['free'], r['steps'], r['fmax']),
          ('Eb %.1f FA %.1f refill %s d %s' % (r['Eb_mace_meV'], r['fa_unmatched_deg'], r['nearest_to_vacancy'], ['%.2f' % x for x in r['dopant_vacancy_A']])) if 'Eb_mace_meV' in r else '')
