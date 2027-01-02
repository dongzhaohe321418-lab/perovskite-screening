#!/usr/bin/env python3
"""Inputs and gates of the strained defect cells (and of the La/Y pairs). No DFT is run.
s8_pack.py defects <OUT> <member>[,<member>]  |  s8_pack.py pairs <OUT>"""
import sys, os, json, hashlib, gzip, re
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s3lib as L, s07_inputs as S, s8_strain as X
S.UPF['Y'] = 'Y.pbe-spn-rrkjus_psl.1.0.0.UPF'; S.ZVAL['Y'] = 11
RAW = os.path.join(L.C3B, 'raw')
tmpl = lambda m: gzip.open(os.path.join(RAW, 's2_%s_host.in.gz' % m.rstrip('bc')), 'rb').read().decode()
def with_cell(text, cell):
    """Same text with the CELL_PARAMETERS rows replaced."""
    i = text.index('CELL_PARAMETERS'); j = text.index('\n', i) + 1; rows = text[j:].split('\n')
    old = np.array([[float(x) for x in r.split()] for r in rows[:3]]); fmt = lambda v: ' '.join('%.12f' % x for x in v)
    return text[:j] + '\n'.join(fmt(v) for v in cell) + '\n' + '\n'.join(rows[3:]), old
def check_text(t, at):
    from ase.io import read; import io
    b = read(io.StringIO(t), format='espresso-in'); assert np.allclose(b.cell.array, at.cell.array, atol=1e-9) and np.allclose(b.positions, at.positions, atol=1e-9) and list(b.symbols) == list(at.symbols)
def emit(at, n, q, m, out, host0, rows, extra):
    t = S.write_input(at, n, q, tmpl(m))
    if not np.allclose(at.cell.array, host0.cell.array, atol=1e-12): t, old = with_cell(t, at.cell.array); assert np.allclose(old, host0.cell.array, atol=1e-7)
    check_text(t, at); z, ne = S.n_electrons(at, q); assert ne % 2 == 0
    open(os.path.join(out, n + '.in'), 'w').write(t); rows.append(dict(cell=n, charge=q, nat=len(at), electrons=ne, sha256=hashlib.sha256(t.encode()).hexdigest(), **extra))
def finish(out, rows, order):
    open(out + '/SHA256SUMS', 'w').write(''.join('%s  %s.in\n' % (r['sha256'], r['cell']) for r in rows)); open(out + '/ORDER_RUN', 'w').write(''.join(n + '\n' for n in order)); json.dump(rows, open(out + '/inputs.json', 'w'), indent=1)
    assert sorted(order) == sorted(r['cell'] for r in rows); print(len(rows), 'cells')
if __name__ == '__main__':
    out = sys.argv[2]; os.makedirs(out, exist_ok=True); rows = []; ctl = S.control(S.template()); assert all(v for _, v in ctl); print('writer control passed', len(ctl))
    if sys.argv[1] == 'pairs':
        h = L.host_atoms(); R9 = os.path.join(L.CELLS, 'T9')
        for el in ('La', 'Y'):
            n = 's9_m02_%sPb124_Ii49' % el; at = L.read_geom(n, 'relaxed', R9); me = L.read_meta(n, R9); r = json.load(open(os.path.join(R9, n, 'relax.json'))); L.assert_fixed_at_host(at, me['hmap'], me['free'], h)
            k = me['hmap'].index(124); d = np.linalg.norm(L.mic(at.positions[k] - h.positions[124], h.cell.array)); ii = min(min(c) for c in r['pair_I_contacts_lt_4.2A']); assert d < 1 and ii > 3.6 and r['converged']
            emit(at, n, 0, 'm02', out, h, rows, dict(shift_A=float(d), min_II_A=float(ii), fmax=r['fmax_final_free_eVA'])); print(n, 'shift %.2f' % d, 'I-I %.2f' % ii, 'electrons', rows[-1]['electrons'])
        finish(out, rows, [r['cell'] for r in rows]); sys.exit()
    SITES = json.load(open(os.path.join(L.ROOT, 'SITES.json')))
    for m in sys.argv[3].split(','):
        host0 = X.host_of(m); mols = L.molecules(host0); root = X.ROOT8(m); D = X.DEFECTS.get(m, X.D_ALL); Z = {}; HR = {}
        raw = tmpl(m); assert m in ('m02b', 'm02c') or S.write_input(host0, 's2_%s_host' % m, 0, raw) == raw
        if m in ('m02b', 'm02c'):
            r = json.load(open(os.path.join(L.cdir('s8_%s_z_host' % m, root), 'relax.json'))); assert r['converged']; E = {'z': {'host': r['E_mace_eV']}}
            emit(host0, 's8_%s_z_host' % m, 0, m, out, host0, rows, dict(member=m, strain=0.0, defect='host', max_fa_turn=0.0, E_mace=r['E_mace_eV'], steps=r['steps']))
        else: E = {'z': {'host': L.record('s2_%s_host' % m)['relax']['E_mace_eV']}}
        for t in ('z', 'c1', 'e1'):
            h = host0 if t == 'z' else L.read_geom(X.name(m, t, 'host'), 'relaxed', root); E.setdefault(t, {})
            HR[t] = L.fa_rotations(h, list(range(233)), host0, mols) if t != 'z' else None
            if t != 'z':
                r = json.load(open(os.path.join(L.cdir(X.name(m, t, 'host'), root), 'relax.json'))); assert r['converged']; E[t]['host'] = r['E_mace_eV']
                emit(h, X.name(m, t, 'host'), 0, m, out, host0, rows, dict(member=m, strain=X.STRAIN[t], defect='host', max_fa_turn=max(v[0] for v in HR[t].values()), E_mace=r['E_mace_eV'], steps=r['steps']))
            for d in D:
                if t == 'z':
                    a = X.archived_zero(m, d, SITES); new = a is None
                    if new:
                        n = X.name(m, 'z', d); me = L.read_meta(n, root); a = (L.read_geom(n, 'relaxed', root), me['hmap'], me['free'], n)
                    at, hm, free, src = a; Z[d] = (at, hm, free); r = json.load(open(os.path.join(L.cdir(src, root), 'relax.json'))) if new else (L.record(src)['relax'] if src.startswith('s2_') else None)
                    if r: E['z'][d] = r['E_mace_eV']
                    nm = src
                else:
                    nm = X.name(m, t, d); new = True; at = L.read_geom(nm, 'relaxed', root); me = L.read_meta(nm, root); hm, free = me['hmap'], me['free']; r = json.load(open(os.path.join(L.cdir(nm, root), 'relax.json'))); E[t][d] = r['E_mace_eV']
                    L.assert_fixed_at_host(at, hm, free, h)
                # gates: FA match to the zero-strain defect after removing the turn of the host; vacant site; I...I
                rz = L.fa_rotations(Z[d][0], Z[d][1], host0, {c: v for c, v in mols.items() if c in Z[d][1]}); keep = {c: v for c, v in mols.items() if c in hm}
                ra = L.fa_rotations(at, hm, host0, keep); mm = 0.0
                if t != 'z': mm = max(L.angle_deg(ra[c][1] @ (rz[c][1] @ HR[t][c][1]).T) for c in keep if hm.index(c) in set(free)) if any(hm.index(c) in set(free) for c in keep) else 0.0
                sy = np.array(at.get_chemical_symbols()); ds = {'V127': 127, 'V175': 175, 'VA': SITES[m]['VA'], 'VPb': SITES[m]['VPb']}.get(d)
                vac = float(np.linalg.norm(L.mic(at.positions[sy != 'H'] - h.positions[ds], h.cell.array), axis=1).min()) if ds else None
                ii = None
                if d == 'Ii175':
                    dm = at.get_all_distances(mic=True) + 99 * np.eye(len(at)); I = np.flatnonzero(sy == 'I'); ii = float(min(dm[hm.index(175), I].min(), dm[hm.index(-1), I].min()))
                flag = ('FA ' if mm >= 10 else '') + ('II ' if ii and ii < 3.6 else '') + ('' if not r or r['converged'] else 'CONV')
                print('%-22s FA mismatch %4.1f  nearest heavy atom to vacancy %s  I-I %s  %s' % (nm, mm, vac and '%.2f' % vac, ii and '%.2f' % ii, flag or 'ok'))
                if new: emit(at, nm, X.Q[d], m, out, host0, rows, dict(member=m, strain=X.STRAIN[t], defect=d, fa_mismatch=mm, vacancy_nearest_A=vac, min_II_A=ii, E_mace=r['E_mace_eV'], steps=r['steps'], flag=flag))
        if all('Ii175' in E[t] and 'V127' in E[t] for t in E):
            for nm, f, k in (('g_F', lambda e: e['V127'] + e['Ii175'] - 2 * e['host'], 2), ('g_A', lambda e: e['V127'] + e['VA'] - 2 * e['host'], 2), ('g_P', lambda e: 2 * e['V127'] + e['VPb'] - 3 * e['host'], 3)):
                x = {t: f(E[t]) for t in E}; print(m, 'potential only (neutral, indication)', nm, 'slope per 1 %% compression %.1f meV, curvature %.1f meV' % (1e3 * (x['c1'] - x['e1']) / 2 / k, 1e3 * (x['c1'] + x['e1'] - 2 * x['z'])))
    order = [r['cell'] for t in ('_c1_', '_e1_', '_z_') for r in rows if t in r['cell']]; finish(out, rows, order)
