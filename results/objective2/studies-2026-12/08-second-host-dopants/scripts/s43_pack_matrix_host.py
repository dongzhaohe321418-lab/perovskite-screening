#!/usr/bin/env python3
"""Inputs, geometry gates and run order of the nine-element matrix in a second host. No DFT and no potential evaluation.
  s43_pack_matrix_host.py <member> <output folder>
"""
import gzip, hashlib, json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s3lib as L, s07_inputs as S, s21_sub as T
from s23_matrix import EL
from s41_matrix_host import ORDER, SITES, FIRST, VI, tv, name
from s42_repair_matrix_host import choose, LIMIT
RUN = ('K', 'Ca', 'Sn', 'Tl', 'Sb', 'Ba', 'Y', 'La', 'Ag')      # smallest values in m02 first: they decide the rules soonest
m, outd = sys.argv[1:3]; os.makedirs(outd, exist_ok=True)
for el, (q, f, z) in EL.items():
    assert S.ZVAL.get(el, z) == z and S.UPF.get(el, f) == f; S.UPF[el] = f; S.ZVAL[el] = z
host = L.arch_cell('s2_%s_host' % m); mols = L.molecules(host); tmpl = T.template(m); sym = L.syms(host); EH = L.record('s2_%s_host' % m)['relax']['E_mace_eV']
for wid in ('s2_%s_host' % m, 's2_%s_Sr124p0_vac' % m, 's2_%s_VB76' % m):      # the writer must reproduce archived inputs byte for byte
    lab = L.record(wid)['labels'][0]; raw = gzip.open(os.path.join(L.C3B, 'raw', lab + '.in.gz'), 'rb').read().decode()
    assert S.write_input(L.arch_cell(wid), lab, {'host': 0, 'V': 1, 'DV': 1}[L.record(wid)['cell_kind']], tmpl) == raw, lab
rows, quart = [], []
for el in RUN:
    for j in SITES:
        rD, rX, um, uc = choose(m, el, j, host, mols); g = {}
        six = [int(i) for i in np.flatnonzero((sym == 'I') & (L.dist_to(host, host.positions[j]) < 3.8))]; assert len(six) == 6, (j, len(six))
        for vac, root in ((False, rD), (True, rX)):
            n = name(m, el, j, vac); me = L.read_meta(n, root); at = L.read_geom(n, 'relaxed', root); r = json.load(open(os.path.join(root, n, 'relax.json')))
            L.assert_fixed_at_host(at, me['hmap'], me['free'], host)
            txt = S.write_input(at, n, me['tot_charge'], tmpl); open(os.path.join(outd, n + '.in'), 'w').write(txt)
            z, ne = S.n_electrons(at, me['tot_charge']); assert ne % 2 == 0
            k = tv(j) if vac else j; assert L.syms(at)[k] == el
            nb = [tv(i) if vac else i for i in six if not (vac and i == VI)]; dMI = L.dist_to(at, at.positions[k])[nb]
            g[vac] = dict(at=at, k=k, E=r['E_mace_eV'], disp=float(np.linalg.norm(L.mic(at.positions[k] - host.positions[j], host.cell.array))))
            dm = at.get_all_distances(mic=True); ii = np.flatnonzero(L.syms(at) == 'I'); np.fill_diagonal(dm, 99)
            rows.append(dict(cell=n, el=el, site=j, vacancy=vac, tot_charge=me['tot_charge'], nat=len(at), electrons=ne, n_free=me['n_free'], converged=r['converged'], steps=r['steps'],
                             fmax=r['fmax_final_free_eVA'], off_site_A=g[vac]['disp'], M_I_min_A=float(dMI.min()), M_I_max_A=float(dMI.max()), shortest_contact_A=float(dm.min()), I_I_min_A=float(dm[np.ix_(ii, ii)].min()),
                             E_mace_eV=r['E_mace_eV'], repaired='T7R' in root, sha256=hashlib.sha256(txt.encode()).hexdigest()))
        x = g[True]; dv = L.dist_to(x['at'], host.positions[VI]); I = L.syms(x['at']) == 'I'
        V = L.record('s2_%s_VB%d' % (m, j))['relax']['E_mace_eV']
        fail = [s for s, bad in (('not converged', not (rows[-1]['converged'] and rows[-2]['converged'])), ('refilled', dv[I].min() <= 1.2),
                                 ('off-centre', max(g[False]['disp'], x['disp']) >= 1.0), ('unmatched', um >= LIMIT)) if bad]
        quart.append(dict(el=el, site=j, near=j in FIRST, unmatched_FA_deg=um, carbon=uc, off_site_A=[g[False]['disp'], x['disp']],
                          dopant_shift_A=float(np.linalg.norm(L.mic(x['at'].positions[x['k']] - g[False]['at'].positions[g[False]['k']], host.cell.array))),
                          d_dopant_vacancy_A=float(dv[x['k']]), nearest_I_to_vacancy_A=float(dv[I].min()), Eb_potential_meV=1000 * (x['E'] - g[False]['E'] - V + EH),
                          repaired='T7R' in rD + rX, fail=fail))
bad = {(q['el'], q['site']) for q in quart if q['fail']}
tested = [el for el in RUN if all(any(q['el'] == el and q['near'] == n and not q['fail'] for q in quart) for n in (True, False))]
order = sorted(rows, key=lambda r: (r['el'] not in tested or (r['el'], r['site']) in bad))      # stable
nmain = sum(not (r['el'] not in tested or (r['el'], r['site']) in bad) for r in rows)
open(os.path.join(outd, 'ORDER_RUN'), 'w').write(''.join(r['cell'] + '\n' for r in order[:nmain]))
open(os.path.join(outd, 'ORDER_OPTIONAL'), 'w').write(''.join(r['cell'] + '\n' for r in order[nmain:]))
open(os.path.join(outd, 'SHA256SUMS'), 'w').write(''.join('%s  %s.in\n' % (r['sha256'], r['cell']) for r in rows))
json.dump(dict(host=m, tested=tested, rows=rows, quartets=quart), open(os.path.join(outd, 'inputs.json'), 'w'), indent=1)
print(len(rows), 'inputs;', nmain, 'in the main order; tested elements', tested, '; all converged', all(r['converged'] for r in rows))
for q in quart:
    print('%-2s %3d FA %5.1f off %.2f %.2f shift %.2f d(V) %5.2f I-V %.2f Eb(potential) %7.1f %s %s' % (q['el'], q['site'], q['unmatched_FA_deg'], *q['off_site_A'], q['dopant_shift_A'], q['d_dopant_vacancy_A'], q['nearest_I_to_vacancy_A'], q['Eb_potential_meV'], 'repaired' if q['repaired'] else '', ' '.join(q['fail'])))
