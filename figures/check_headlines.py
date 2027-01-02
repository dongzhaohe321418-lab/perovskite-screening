#!/usr/bin/env python3
"""Recompute the headline numbers of ../README.md and figures/README.md from data files, and stop if one has changed.
usage: python figures/check_headlines.py      (needs numpy and scipy)

What it covers: numbers read from tables in this repository. The DFT tables are themselves
recomputed from raw DFT outputs by check_pairs.py, check_dft.py and check_numbers.py (see ../README.md). The main statements of the two
pages are also searched for in their text, so an edit that changes one of them stops the script."""
import contextlib, csv, io, json, os, re, sys
import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
O2 = os.path.join(HERE, '../results/objective2'); DT = f'{O2}/defect-transport-2026-12'; ST = f'{O2}/studies-2026-12'
count = 0


def table(path):
    return list(csv.DictReader(open(path, encoding='utf-8')))


def interval(v):
    v = np.array(v, float); h = stats.t.ppf(.975, len(v) - 1) * v.std(ddof=1) / len(v) ** .5
    return v.mean(), v.mean() - h, v.mean() + h


def check(name, values, quoted, tol=.51):
    """Quoted values are rounded, so the default tolerance is half a unit of the last digit."""
    global count
    values, quoted = np.atleast_1d(values), np.atleast_1d(quoted)
    assert len(values) == len(quoted) and (abs(values - quoted) <= tol).all(), f'{name}: computed {values}, quoted {quoted}'
    count += len(quoted); print(f'ok  {name}: ' + ', '.join(f'{v:.1f}' for v in values))


hosts = ('m02', 'm12', 'm16', 'm26'); hops = ('m00p0', 'm01p0', 'm02p0', 'm02p1')
rows = table(f'{DT}/figures-2026-12-25/fig1_data.csv')
for el, q in (('Na', (-132, -165, -98)), ('Sr', (138, 96, 180)), ('Bi', (209, 159, 259))):
    v = [float(r['first_minus_far_meV']) for r in rows if r['substituent'] == el and r['host'] in hosts]
    assert len(v) == 4 and len(set(np.sign(v))) == 1; check(f"{el} binding, mean and 95 % (DFT){', old positions, superseded' if el == 'Na' else ''}", interval(v), q)
na = {(r['host'], r['quantity']): (float(r['old_meV']), float(r['new_meV'])) for r in table(f'{ST}/11-na-better-geometries/na_better_geometry.csv')}; na_col = lambda k, i=1: [na[h, k][i] for h in hosts]
check('Na binding at improved positions, mean and 95 % (DFT)', interval(na_col('E1')), (-56, -84, -28)); check('the same, by host', na_col('E1'), (-44, -61, -79, -41)); assert max(na_col('E1')) < 0
check('extra binding of a Na pair, improved positions, by host (DFT)', na_col('excess'), (-182, -144, -155, -30)); check('its mean and 95 %', interval(na_col('excess')), (-128, -235, -21))
check('means with one vacancy cell as reference: one Na old, pair old, pair new', [np.mean(na_col('E1', 0)), np.mean(na_col('E2', 0)), np.mean(na_col('E2'))], (-129, -439, -241))

rows = [r for r in table(f'{DT}/figures-2026-12-25/fig3_pair_energies.csv') if r['element'] == 'Na']
extra = {r['host']: float(r['excess_meV']) for r in rows}
check('extra binding of a Na pair, old positions, superseded (DFT)', [extra[h] for h in hosts], (-225, -213, -206, -79))
check('the same, three later hosts, mean and 95 % (DFT)', interval([extra[h] for h in hosts[1:]]), (-166, -353, 21))

rows = {r['hop']: r for r in table(f'{ST}/02-true-saddles/true_saddle_dft.csv')}
check('old barriers, superseded (DFT)', [float(rows[h]['KRA_old_top_meV']) for h in hops], (414, 234, 269, 325))
check('barriers at true saddles (DFT)', [float(rows[h]['KRA_true_saddle_meV']) for h in hops], (225, 177, 250, 293))
near, far = ([float(rows[h][k]) for h in hops] for k in ('Sr_shift_second_shell_meV', 'Sr_shift_far_meV'))
check('Sr shift, second shell, mean and 95 % (DFT)', interval(near), (0, -12.4, 12.4), .06); check('Sr shift, far, mean and 95 % (DFT)', interval(far), (7.4, -1.2, 16.1), .06)
assert max(map(abs, near + far)) < 14; check('largest Sr shift (DFT)', max(map(abs, near + far)), 13.2, .06)
orb = {(r['hop'], r['position']): float(r['dKRA_matched_meV']) for r in table(f'{ST}/02-true-saddles/true_saddle_orb.csv') if r['dopant'] == 'Sr'}
assert max(abs(orb[h, p] - v) for p, s in (('S2', near), ('F', far)) for h, v in zip(hops, s)) < 8; print('ok  potential against DFT, Sr shifts: within 8 meV'); count += 1
bi7, bi10 = ([float(rows[h][k]) for h in hops] for k in ('Bi_shift_second_shell_meV', 'Bi_shift_far_meV'))
check('Bi shift, second shell, mean and 95 % (DFT)', interval(bi7), (6.9, -15.4, 29.2), .06); check('Bi shift, far, mean and 95 % (DFT)', interval(bi10), (5.1, -58.2, 68.5), .06)
check('largest Bi shift (DFT)', max(map(abs, bi7 + bi10)), 49.4, .06)
orb = {(r['hop'], r['position']): float(r['dKRA_matched_meV']) for r in table(f'{ST}/02-true-saddles/true_saddle_orb.csv') if r['dopant'] == 'Bi'}
assert max(abs(orb[h, p] - v) for p, s in (('S2', bi7), ('F', bi10)) for h, v in zip(hops, s)) < 13; print('ok  potential against DFT, Bi shifts: within 13 meV'); count += 1

rows = table(f'{ST}/03-barrier-vs-strain/strain_dft.csv')
k = {(r['hop'], int(r['strain_pct'])): float(r['KRA_dft']) for r in rows}; o = {(r['hop'], int(r['strain_pct'])): float(r['KRA_orb']) for r in rows}
squeeze = [k[h, -1] - k[h, 0] for h in hops]; stretch = [k[h, 1] - k[h, 0] for h in hops]
check('1 % compression, by hop (DFT)', squeeze, (38, 40, 38, 41)); check('1 % stretch, by hop (DFT)', stretch, (-43, -41, -47, -51))
check('1 % compression, mean and 95 % over hops (DFT)', interval(squeeze), (40, 37, 42)); check('1 % stretch, mean and 95 % over hops (DFT)', interval(stretch), (-45, -52, -38))
check('the same changes in the potential', [np.mean([o[h, s] - o[h, 0] for h in hops]) for s in (-1, 1)], (40, -47))

site = [{**r, **{k: float(r[k]) for k in ('mu_PbI2_eV', 'share_on_Pb_pct', 'vacancies_per_Na', 'Na_in_model_pct')}} for r in table(f'{ST}/06-site-check/results/na_site_readings.csv') if r['geometry'] == 'best']
pbe = [r for r in site if r['method'] == 'PBE']; disp = [r for r in site if r['method'] != 'PBE']; other = [r for r in disp if (r['method'], r['host']) != ('PBE+D4', 'm02')]; assert len(pbe) == 20 and len(disp) == 60
ends = lambda R, k: [f(r[k] for r in R) for f in (min, max)]
check('share of Na on the Pb site in %, lowest and highest (PBE)', ends(pbe, 'share_on_Pb_pct'), (51, 99)); check('the same with dispersion (D3(0), D3(BJ), D4)', ends(disp, 'share_on_Pb_pct'), (50, 56))
check('the same with dispersion, without m02 in D4', ends(other, 'share_on_Pb_pct'), (50, 50))
check('vacancies per dissolved Na, lowest and highest (PBE)', ends(pbe, 'vacancies_per_Na'), (.03, .99), .006); check('highest with dispersion', max(r['vacancies_per_Na'] for r in disp), .12, .006)
a = json.load(open(f'{ST}/06-site-check/results/na_read1.json'))['assoc_meV']
check('interstitial Na and the vacancy (DFT)', [a[h]['near_minus_far'] for h in hosts], (304, 360, 261, 97))
r = json.load(open(f'{ST}/07-m30-relaxation/fixed_readout.json')); check('fifth host m30, Na and Bi (DFT)', [r[e]['near_minus_far_meV'] for e in ('Na', 'Bi')], (-123, 222))

rows = table(f'{ST}/04-sr-at-300K/sr300_by_host.csv')
check('Sr at 300 K, first round, 4 hosts, superseded (potential)', interval([float(r['orb_300K_meV']) for r in rows]), (109, 57, 162))
R2 = json.load(open(f'{ST}/04-sr-at-300K/run/round2_table.json')); assert len(R2) == 8; T = {k: interval([r[k] for r in R2.values()]) for k in ('D', 'bennett', 'second')}; new = [h for h in R2 if h not in hosts]
check('Sr at 300 K, 8 hosts, mean and 95 % (potential)', T['D'], (127, 110, 143)); check('the same, 4 new hosts', interval([R2[h]['D'] for h in new]), (133, 99, 166)); check('the same, without m06', interval([r['D'] for h, r in R2.items() if h != 'm06']), (124, 106, 141))
check('two other methods, means', (T['second'][0], T['bennett'][0]), (113, 141)); assert min(t[1] for t in T.values()) > 51.7
check('300 K minus 0 K, 8 hosts', interval([r['D'] - r['static'] for r in R2.values()]), (-4, -54, 46))
check('Sr at 0 K, mean (potential)', np.mean([float(r['orb_0K_meV']) for r in rows]), 142)

rows = table(f'{ST}/05-dopant-coverage/blocking_limit.csv')
slow = {(r['case'][:6], '30' in r['case'], float(r['dopant_fraction'])): 100 * (1 - float(r['D_over_D0_300K'])) for r in rows}
for key, name, q in ((('B site', False), '6 sites closed', (2, 8, 17)), (('A site', False), '12 sites closed', (4, 21, 40)), (('B site', True), '30 sites closed', (10, 45, 78))):
    check(f'slowing at 1, 5, 10 %, {name} (lattice model)', [slow[(*key, c)] for c in (.01, .05, .1)], q)

rows = [r for r in table(f'{DT}/figures-2026-12-25/fig3_thresholds_by_host.csv') if r['case'].startswith('Random Na: pair')]
t = {r['host_or_end']: (float(r['threshold_pct_native_1e-5']), float(r['threshold_pct_native_5e-5'])) for r in rows}
for h in hosts: check(f'record, withdrawn: Na threshold in %, {h} (site model)', t[h], (.8, 3.1) if h == 'm26' else (3.3, 4.6), .051)
rows = table(f'{ST}/04-sr-at-300K/sr300_by_host.csv')
check('Sr at 300 K with the two-way value for m16', interval([float(r['orb_300K_two_way_one_pair_meV'] if r['host'] == 'm16' else r['orb_300K_meV']) for r in rows]), (113, 64, 163))
# Share of the Na-on-Pb charge met by vacancies (400 K defect model) against the threshold (300 K site model), each at its own Na content
os.environ.setdefault('CS_WORKDIR', HERE); os.chdir(f'{DT}/figures-2026-12-25'); sys.path.insert(0, '.'); sys.dont_write_bytecode = True
with contextlib.redirect_stdout(io.StringIO()): import na_threshold_model as M
E = {r['host']: (float(r['E_1_meV']), float(r['E_2_meV'])) for r in table('fig3_pair_energies.csv') if r['element'] == 'Na'}
above = {}
for r in site:
    if r['mu_PbI2_eV'] not in (-.2, -.1, 0.): continue
    p = r['share_on_Pb_pct'] / 100; share = 100 * r['vacancies_per_Na'] / p; limits = [M.threshold(v, *E[r['host']], c=p * r['Na_in_model_pct'] / 100) for v in (1e-5, 5e-5)]
    above[r['method'], r['host'], r['mu_PbI2_eV']] = [share > x for x in limits]; r['charge'], r['limits'] = share, limits
shares = [r['charge'] for r in pbe if 'charge' in r]; few = [r['charge'] for r in other if 'charge' in r]; d4 = [r['charge'] for r in disp if r not in other and 'charge' in r]
check('charge of Na on Pb met by vacancies in %, lowest and highest (PBE)', [min(shares), max(shares)], (6, 99), .6); assert len(shares) == 12 and all(all(v) for k, v in above.items() if k[0] == 'PBE')
print('ok  record, withdrawn: PBE above the threshold in 12 of 12 cases'); count += 1
assert len(few) == 33 and max(few) < .8 and len(d4) == 3; check('the same in host m02 with D4', d4, (21, 5.7, 1.4), .06)
m02 = [r['limits'] for r in disp if r not in other and r['mu_PbI2_eV'] in (-.2, -.1)]; check('record, withdrawn: its thresholds, for the Na that is on Pb (native 1e-5, 5e-5 at -0.2 eV; the same at -0.1 eV)', sum(m02, []), (2.1, 3.8, 2.0, 3.6), .06)
over = [k for k, v in above.items() if k[0] != 'PBE' and any(v)]; assert over == [('PBE+D4', 'm02', -.2), ('PBE+D4', 'm02', -.1)] and all(all(above[k]) for k in over), over
print(f'ok  record, withdrawn: with dispersion: at most {max(few):.1f} % and below the threshold in 34 of 36 cases; above it only in m02 with D4, at -0.2 and -0.1 eV'); count += 1

SR = json.load(open(f'{ST}/06-site-check/sr/results/sr_final.json')); assert len(SR) == 16 and min(r['f_Pb_min'] for r in SR) > .9999; print('ok  Sr on the Pb site as the only dopant: above 99.99 % in 16 of 16 cases'); count += 1
srp = {(p, k): [100 * c[0] for r in SR if (r['disp'] == 'PBE') == p for c in r['acceptor'][k]] for p in (True, False) for k in ('1e-05', '0.001', '0.01')}
check('the same beside 1 % fixed acceptors (%): PBE, with dispersion', [f(srp[p, '0.01']) for p in (True, False) for f in (min, max)], (98.2, 100, 50, 79.6), .06)
check('beside 0.1 % (%): PBE, with dispersion', [f(srp[p, '0.001']) for p in (True, False) for f in (min, max)], (100, 100, 95, 99.4), .06)
off = [100 - f(srp[False, '0.01']) for f in (max, min)]

W = table(f'{ST}/10-defect-cost-vs-strain/strain_defects.csv'); cost = {q: [float(r['change_per_vacancy_meV']) for r in W if r['reaction'] == q] for q in 'FPA'}
check('cost per vacancy, 1 % compression: with an interstitial, FAI leaves (DFT)', [f(cost[q]) for q in 'FA' for f in (min, max)], (40.2, 73.3, -11.8, 31.1), .11)
assert sum(r['resolved'] == 'no' for r in W) == 3; print('ok  3 of 12 fail the curvature test'); count += 1

Y = table(f'{ST}/09-la-y-donors/la_y_table.csv'); fall = lambda m, v0, d=None: [float(r['vacancies_fall_by']) for r in Y if r['method'] in m and r['undoped_vacancies_per_Pb'] == v0 and d in (None, r['mu_PbI2_eV'])]
both = ('PBE', 'PBE+D3'); check('La and Y: largest fall of the vacancies, few or many at the start', [max(fall(both, v0)) for v0 in ('4.9e-05', '1.1e-03')], (4.5, 1.3), .05)
mid = fall(('PBE+D3',), '4.9e-05', '-0.1'); check('with dispersion, middle PbI2 content', [min(mid), max(mid)], (1.1, 1.6), .055)

# The front page and the caption page must quote the numbers that the data give
n = {}
for el in ('Na', 'Sr', 'Bi'):
    m, lo, hi = interval([float(r['first_minus_far_meV']) for r in table('fig1_data.csv') if r['substituent'] == el and r['host'] in hosts]); n[el] = [round(abs(v)) for v in (m, lo, hi)]
c, s = interval(squeeze), interval(stretch); old = [table(f'{ST}/02-true-saddles/true_saddle_dft.csv')[i] for i in range(4)]
tru, top = ([round(float(r[k])) for r in old] for k in ('KRA_true_saddle_meV', 'KRA_old_top_meV')); a300 = [round(v) for v in T['D']]
n300 = [float(x) for x in re.search(r'mean DFT (\S+) ORB (\S+)', open(f'{ST}/04-sr-at-300K/dft-check/dft_result.txt').read()).groups()]
raw = na_col('excess'); n['Na'] = [round(abs(v)) for v in interval(na_col('E1'))]
b7, b10 = (['{}{:.0f}'.format('−' if v < 0 else '+', abs(v)) for v in interval(s)] for s in (bi7, bi10))
quotes = {'../README.md': [f"falls {max(fall(both, '4.9e-05')):.1f} times at best, and {max(fall(both, '1.1e-03')):.1f} times", f"interstitial costs {min(cost['F']):.0f} to {max(cost['F']):.0f} meV more", f"the change is −{-min(cost['A']):.0f} to +{max(cost['A']):.0f} meV", f'{off[0]:.0f} to {off[1]:.0f} % of the Sr moves', '{} meV [{}, {}] at about 7 Å'.format(*b7), '{} meV [{}, {}] at about 10 Å'.format(*b10), f"attracts it by {n['Na'][0]} meV [95 % interval {n['Na'][2]} to {n['Na'][1]}]", f"repels it by {n['Bi'][0]} meV [{n['Bi'][1]} to {n['Bi'][2]}]", f"by {n['Sr'][0]} meV [{n['Sr'][1]} to {n['Sr'][2]}]",
                           f"adds {-max(raw):.0f} to {-min(raw):.0f} meV of binding", f'are {min(tru)} to {max(tru)} meV', f'values of {min(top)} to {max(top)} meV',
                           f'+{c[0]:.0f} meV [{c[1]:.0f}, {c[2]:.0f}]', f'−{-s[0]:.0f} meV [−{-s[1]:.0f}, −{-s[2]:.0f}]', f"by only {slow['B site', False, .01]:.0f} % at 1 % dopant", f'below {np.ceil(10 * max(few)) / 10:.1f} % of the charge of Na on Pb in 33 of 36 cases', f'{n300[0]} meV in DFT against {n300[1]} meV', f'+{a300[0]} meV [{a300[1]}, {a300[2]}]'],
          'README.md': [f"+{min(cost['F']):.0f} to +{max(cost['F']):.0f} meV. FAI leaves: −{-min(cost['A']):.0f} to +{max(cost['A']):.0f} meV", f"it is {min(srp[False, '0.01']):.0f} to {max(srp[False, '0.01']):.0f} % with dispersion", f"Na −{n['Na'][0]} [−{n['Na'][1]}, −{n['Na'][2]}]", f"Sr +{n['Sr'][0]} [{n['Sr'][1]}, {n['Sr'][2]}]", f"+{n['Bi'][0]} [{n['Bi'][1]}, {n['Bi'][2]}]", 'they are {}, {}, {} and {} meV'.format(*tru), '({}, {}, {}, {} meV)'.format(*top),
                        f'+{c[0]:.0f} meV [{c[1]:.0f}, {c[2]:.0f}]', f'−{-s[0]:.0f} meV [−{-s[1]:.0f}, −{-s[2]:.0f}]', f'+{a300[0]} meV [{a300[1]}, {a300[2]}]']}
for name, phrases in quotes.items():
    text = ' '.join(open(os.path.join(HERE, name), encoding='utf-8').read().split())
    for q in phrases: assert q in text, f'{name} does not say "{q}"'
    print(f'ok  {len(phrases)} statements in {os.path.normpath(os.path.join("figures", name))} quote these values')
bi = [json.load(open(f'{ST}/07-m30-relaxation/{f}_readout.json'))['Bi']['near_minus_far_meV'] for f in ('fixed', 'relaxed')]; check('Bi in host m30, near minus far: fixed, relaxed in DFT', bi, (222, 134), .51)
for name in ('../README.md', '../RESULTS_INDEX.md', 'README.md', '../results/objective2/CURRENT_STATUS.md', '../results/objective2/studies-2026-12/README.md'):
    assert 'aution, 27 December 2026' in (text := open(os.path.join(HERE, name), encoding='utf-8').read()) or '## Caution of 27 December 2026' in text, f'{name}: caution on charged dopants is missing'
assert f'from +{bi[0]:.0f} to +{bi[1]:.0f} meV' in ' '.join(open(os.path.join(HERE, '../README.md'), encoding='utf-8').read().split()); print('ok  the caution on charged dopants is on all five overview pages'); print(f'{count} headline numbers reproduced')
