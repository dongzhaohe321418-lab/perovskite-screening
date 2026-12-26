#!/usr/bin/env python3
"""Recompute the DFT results of studies 02, 03, 06 and 07 from raw Quantum ESPRESSO outputs, and stop if one has changed.
usage: python check_dft.py      (numpy and scipy). With --write it rewrites true_saddle_dft.csv (02) and na_site_readings.csv (06).

Raw outputs: the outputs folders of the studies and the batches in ../defect-transport-2026-12/qe/. Host, vacancy and single-Sr cells:
DFT energies in mlip_benchmark_cells.csv (their raw outputs are in a private archive). Study 01 has its own check_pairs.py."""
import csv, glob, gzip, json, os, re, sys, tarfile
import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__)); DT = f'{HERE}/../defect-transport-2026-12'; RY = 13605.693122994
sys.dont_write_bytecode = True; sys.path.insert(0, f'{HERE}/06-site-check/scripts'); import analyse_nasite as site
HOPS = ('m00p0', 'm01p0', 'm02p0', 'm02p1'); HOSTS = ('m02', 'm12', 'm16', 'm26'); E = {}


def add(name, text, relaxed=False):
    e = re.findall(r'^!\s+total energy\s+=\s+(-?\d+\.\d+)', text, re.M)
    if 'JOB DONE' in text and 'convergence NOT achieved' not in text and (len(e) == 1 or relaxed and e):
        E[name] = float(e[-1]) * RY


for p in sorted(glob.glob(f'{HERE}/0[2367]-*/**/*.out.gz', recursive=True)):
    n = re.sub(r'(\.p1)?\.out\.gz$', '', os.path.basename(p)); add(n, gzip.open(p, 'rt', errors='replace').read(), 'bulk' in n)
expected = 39 + 24 + 28 + 8
assert len(E) == expected, f'{len(E)} converged outputs, expected {expected}'
for b in ('b1', 'b2', 'b4', 'b6', 'b8', 'b11'):
    with tarfile.open(f'{DT}/qe/{b}.tar.gz') as t:
        for m in t:
            if m.name.endswith('.out'): add(os.path.basename(m.name)[:-4], t.extractfile(m).read().decode(errors='replace'))
for r in csv.DictReader(open(f'{DT}/science/mlip-benchmark/mlip_benchmark_cells.csv')):
    for k in (r['work_id'], r['label']): E.setdefault(k, float(r['E_dft_Ry']) * RY)


def interval(v):
    v = np.array(v, float); h = stats.t.ppf(.975, len(v) - 1) * v.std(ddof=1) / len(v) ** .5
    return v.mean(), v.mean() - h, v.mean() + h


def check(name, values, quoted, tol=.06):
    values, quoted = np.atleast_1d(values), np.atleast_1d(quoted)
    assert len(values) == len(quoted) and (abs(values - quoted) <= tol).all(), f'{name}: computed {values}, quoted {quoted}'
    print(f'ok  {name}: ' + ', '.join(f'{v:+.2f}' if abs(v) < 10 else f'{v:+.1f}' for v in values))


def barrier(prefix): return E[prefix + '_ts'] - (E[prefix + '_ini'] + E[prefix + '_fin']) / 2


print(f'{expected} new DFT outputs, all converged\n\n02 barriers at true saddles (meV)')
host = {h: barrier(f's8_{h}_host') for h in HOPS}; sr = {(h, q): barrier(f's8_{h}_Sr_{q}') - host[h] for h in HOPS for q in ('S2', 'F')}
old = {}                                  # the same barrier at the old tops: four DFT bands on ORB paths, batches b5 and b7
for b in ('b5', 'b7'):
    with tarfile.open(f'{DT}/qe/{b}.tar.gz') as t:
        for m in t:
            if '_host_' in m.name and m.name.endswith('.out'): add(os.path.basename(m.name)[:-4], t.extractfile(m).read().decode(errors='replace'))
for h in HOPS:
    n = f"orbneb{'A' if h[2] in '01' else 'B'}_{h}_host_"; old[h] = E[n + 'ci3'] - (E[n + 'ini0'] + E[n + 'fin6']) / 2
check('old tops, no dopant', [old[h] for h in HOPS], (414, 234, 269, 325), .51)
check('true saddles, no dopant', [host[h] for h in HOPS], (224.7, 177.4, 249.5, 293.0))
check('shift by Sr, second shell', [sr[h, 'S2'] for h in HOPS], (-8.5, 8.0, -4.6, 5.1)); check('shift by Sr, far', [sr[h, 'F'] for h in HOPS], (13.2, 9.7, .4, 6.3))
check('second shell, mean and 95 %, 4 hops', interval([sr[h, 'S2'] for h in HOPS]), (0, -12.4, 12.4)); check('far, mean and 95 %, 4 hops', interval([sr[h, 'F'] for h in HOPS]), (7.4, -1.2, 16.1))
for q, want in (('S2', (-.1, -20.6, 20.4)), ('F', (8.8, -3.6, 21.1))):
    check(f'{q}, 3 hosts, m02 averaged', interval([sr['m00p0', q], sr['m01p0', q], (sr['m02p0', q] + sr['m02p1', q]) / 2]), want)
oneway = [E[f's8_{h}_Sr_{q}_ts'] - E[f's8_{h}_Sr_{q}_{x}'] - E[f's8_{h}_host_ts'] + E[f's8_{h}_host_{x}'] for h in HOPS for q in ('S2', 'F') for x in ('ini', 'fin')]
check('largest change of a one-way barrier', max(map(abs, oneway)), 23.7)
path = f'{HERE}/02-true-saddles/true_saddle_dft.csv'
if '--write' not in sys.argv:
    for r in csv.DictReader(open(path)):
        h = r['hop']; got = (old[h], host[h], sr[h, 'S2'], sr[h, 'F']); assert np.allclose([float(v) for v in list(r.values())[1:]], got, atol=.006), (r, got)
    print('ok  true_saddle_dft.csv agrees with the outputs')
else:
    with open(path, 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['hop', 'KRA_old_top_meV', 'KRA_true_saddle_meV', 'Sr_shift_second_shell_meV', 'Sr_shift_far_meV'])
        for h in HOPS: w.writerow([h] + [f'{v:.2f}' for v in (old[h], host[h], sr[h, 'S2'], sr[h, 'F'])])

print('\n03 barrier against strain (meV)')
rows = {(r['hop'], int(r['strain_pct'])): float(r['KRA_dft']) for r in csv.DictReader(open(f'{HERE}/03-barrier-vs-strain/strain_dft.csv'))}
K = {(h, s): host[h] if s == 0 else barrier(f's10_{h}_' + {-1: 'c1', 1: 'e1'}[s]) for h in HOPS for s in (-1, 0, 1)}
for k in K: assert abs(K[k] - rows[k]) < .06, k
squeeze = [K[h, -1] - K[h, 0] for h in HOPS]; stretch = [K[h, 1] - K[h, 0] for h in HOPS]
check('1 % compression, by hop', squeeze, (38.4, 40.4, 38.2, 41.3), .11); check('1 % stretch, by hop', stretch, (-43.0, -40.8, -46.6, -50.7), .11)
check('1 % compression, mean and 95 %', interval(squeeze), (39.6, 37.1, 42.1), .11); check('1 % stretch, mean and 95 %', interval(stretch), (-45.3, -52.2, -38.4), .11)
assert np.mean(squeeze) >= 25 and min(squeeze) > 0; print('rule fixed beforehand (mean at least 25, all four positive): confirmed')

print('\n06 site of Na')
near = {}
for h in HOSTS:
    a, b = ('s3_m02_Nai_V127', 's3_m02_Nai_V175') if h == 'm02' else (f's7_{h}_Nainear_V127', f's7_{h}_Naifar_V127')
    c, d = ('s3_m02_Nai', 's3_m02_Nai') if h == 'm02' else (f's7_{h}_Nainear', f's7_{h}_Naifar')
    v = E['s2_m02_VX53'] - E['s3_m02_V175'] if h == 'm02' else 0; near[h] = E[a] - E[c] - E[b] + E[d] - v
check('interstitial Na, near minus far (meV)', [near[h] for h in HOSTS], (304, 360, 261, 97), .51)
eV = {k: v / 1000 for k, v in E.items()}
D3 = json.load(open(f'{HERE}/06-site-check/results/d3_energies_eV.json')); eD = {k: eV[k] + D3[k] for k in D3 if k in eV}   # dispersion added at fixed geometry


def shares(e, h):
    """As in 06-site-check/scripts/hosts_na.py: 1 % Na or saturation, 400 K, eps = 10. Only Na on Pb, interstitial Na and the vacancy are host-specific."""
    T0 = site.table(e); X0 = site.Xset(e, T0); T = site.table(e, h); X = dict(X0); X['Na_Pb'], X['V_I'], X['Na_i'] = np.mean(T['Na_Pb']), np.mean(T['V_I']), min(T['Na_i'])
    X['NaPb-V_I'] += X['Na_Pb'] + X['V_I'] - X0['Na_Pb'] - X0['V_I']; X['NaPb-Na_i'] += X['Na_Pb'] + X['Na_i'] - X0['Na_Pb'] - X0['Na_i']; out = []
    for d in (-.2, -.15, -.1, -.05, 0.):
        s = site.solve(X, site.potentials(e, d), .01); n = min(.01, s['soluble'])
        out.append((d, 100 * s['share']['Pb'], (s['conc']['V_I'] + s['conc']['NaPb-V_I']) / n, 100 * n))
    return out


want = {'m02': ((99, 93, 83), (.99, .86, .65)), 'm12': ((98, 87, 73), (.96, .74, .46)), 'm16': ((79, 60, 55), (.57, .20, .10)), 'm26': ((61, 55, 52), (.22, .11, .04))}
rows = []
for h in HOSTS:
    a, b = shares(eV, h), shares(eD, h); rows += [(m, h, *v) for m, x in (('PBE', a), ('PBE+D3', b)) for v in x]
    check(f'{h}, PBE: share of Na on Pb in % at d = -0.2, -0.1, 0 eV', [v[1] for v in a[::2]], want[h][0], .6)
    check(f'{h}, PBE: vacancies per dissolved Na', [v[2] for v in a[::2]], want[h][1], .006)
    check(f'{h}, PBE+D3: share of Na on Pb in %', [v[1] for v in b[::2]], (50, 50, 50), .6)
    assert max(v[2] for v in b) < .01; print(f'ok  {h}, PBE+D3: vacancies per dissolved Na at most {max(v[2] for v in b):.4f}')
path = f'{HERE}/06-site-check/results/na_site_readings.csv'; head = ['method', 'host', 'mu_PbI2_eV', 'share_on_Pb_pct', 'vacancies_per_Na', 'Na_dissolved_pct']; text = [[m, h, f'{d:.2f}', f'{p:.2f}', f'{v:.5f}', f'{n:.4f}'] for m, h, d, p, v, n in rows]
if '--write' in sys.argv:
    with open(path, 'w', newline='') as f: csv.writer(f, lineterminator='\n').writerows([head] + text)
assert list(csv.reader(open(path))) == [head] + text, 'na_site_readings.csv differs'; print('ok  na_site_readings.csv agrees with the outputs')

print('\n07 Na and Bi in host m30, fixed geometry (meV)')
R = json.load(open(f'{HERE}/07-m30-relaxation/fixed_readout.json'))
v = {el: [E[f's4_m30_{el}{j}o0_vac'] - E[f's4_m30_{el}{j}o0_novac'] for j in (136, 76)] for el in ('Na', 'Bi')}
# the reference cells of m30 are private; they are the same for Na and Bi, so only the difference can be recomputed here
check('Bi minus Na, near minus far', v['Bi'][0] - v['Bi'][1] - v['Na'][0] + v['Na'][1], R['Bi']['near_minus_far_meV'] - R['Na']['near_minus_far_meV'])
print('\nall DFT results reproduced')
