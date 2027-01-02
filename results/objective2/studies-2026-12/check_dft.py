#!/usr/bin/env python3
"""Recompute the DFT results of studies 02, 03, 04, 06, 07, 09 and 10 from raw Quantum ESPRESSO outputs, and stop if one has changed.
usage: python check_dft.py      (numpy and scipy). With --write it rewrites true_saddle_dft.csv (02), na_site_readings.csv (06), la_y_table.csv (09) and strain_defects.csv (10).

Raw outputs: the outputs folders of the studies and the batches in ../defect-transport-2026-12/qe/. Host, vacancy and single-Sr cells:
DFT energies in mlip_benchmark_cells.csv (their raw outputs are in a private archive). Study 01 has its own check_pairs.py."""
import csv, glob, gzip, json, os, re, sys, tarfile
import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__)); DT = f'{HERE}/../defect-transport-2026-12'; RY = 13605.693122994
sys.dont_write_bytecode = True; sys.path.insert(0, f'{HERE}/06-site-check/scripts'); import analyse_nasite as site, s54_final_na as final
HOPS = ('m00p0', 'm01p0', 'm02p0', 'm02p1'); HOSTS = ('m02', 'm12', 'm16', 'm26'); E = {}


def add(name, text, relaxed=False):
    e = re.findall(r'^!\s+total energy\s+=\s+(-?\d+\.\d+)', text, re.M)
    if 'JOB DONE' in text and 'convergence NOT achieved' not in text and (len(e) == 1 or relaxed and e):
        E[name] = float(e[-1]) * RY


for p in sorted(glob.glob(f'{HERE}/0[23467]-*/**/*.out.gz', recursive=True) + glob.glob(f'{HERE}/09-*/outputs/*.out.gz') + glob.glob(f'{HERE}/10-*/outputs/*.out.gz')):
    if 'outputs_relaxed' in p: continue            # the Bi relaxations of 07 are read on their own below
    n = re.sub(r'(\.p1)?\.out\.gz$', '', os.path.basename(p)); add(n, gzip.open(p, 'rt', errors='replace').read(), 'bulk' in n)
expected = 39 + 27 + 24 + 16 + 28 + 12 + 15 + 8 + 14 + 28      # 09 also holds two LaI3 relaxations that ran out of time; they are not counted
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
# Bi, against the host in the same FA state: a 'match' cell replaces a host point where an FA turned near Bi
def matched(h, q):
    p = [E.get(f's8_{h}_match_Bi_{q}_{x}', E[f's8_{h}_host_{x}']) for x in ('ini', 'ts', 'fin')]; return p[1] - (p[0] + p[2]) / 2, p


bi = {(h, q): barrier(f's8_{h}_Bi_{q}') - matched(h, q)[0] for h in HOPS for q in ('S2', 'F')}
check('shift by Bi, second shell', [bi[h, 'S2'] for h in HOPS], (17.0, -6.7, -3.5, 20.8)); check('shift by Bi, far', [bi[h, 'F'] for h in HOPS], (-46.8, 49.4, 3.0, 15.0))
check('Bi, second shell, mean and 95 %, 4 hops', interval([bi[h, 'S2'] for h in HOPS]), (6.9, -15.4, 29.2)); check('Bi, far, mean and 95 %, 4 hops', interval([bi[h, 'F'] for h in HOPS]), (5.1, -58.2, 68.5))
for q, want in (('S2', (6.3, -23.5, 36.2)), ('F', (3.9, -116, 124))):
    check(f'Bi, {q}, 3 hosts, m02 averaged', interval([bi['m00p0', q], bi['m01p0', q], (bi['m02p0', q] + bi['m02p1', q]) / 2]), want, .06 if q == 'S2' else .51)
tilt = [E[f's8_{h}_Bi_{q}_ts'] - E[f's8_{h}_Bi_{q}_{x}'] - matched(h, q)[1][1] + matched(h, q)[1][i] for h in HOPS for q in ('S2', 'F') for x, i in (('ini', 0), ('fin', 2))]; check('Bi, largest change of a one-way barrier', max(map(abs, tilt)), 99, .51)
orb = {(r['hop'], r['position']): float(r['dKRA_matched_meV']) for r in csv.DictReader(open(f'{HERE}/02-true-saddles/true_saddle_orb.csv')) if r['dopant'] == 'Bi'}
check('Bi, largest difference between potential and DFT', max(abs(orb[k] - bi[k]) for k in bi), 12.7, .06)
path = f'{HERE}/02-true-saddles/true_saddle_dft.csv'
if '--write' not in sys.argv:
    for r in csv.DictReader(open(path)):
        h = r['hop']; got = (old[h], host[h], sr[h, 'S2'], sr[h, 'F'], bi[h, 'S2'], bi[h, 'F']); assert len(r) == 7 and np.allclose([float(v) for v in list(r.values())[1:]], got, atol=.006), (r, got)
    print('ok  true_saddle_dft.csv agrees with the outputs')
else:
    with open(path, 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['hop', 'KRA_old_top_meV', 'KRA_true_saddle_meV', 'Sr_shift_second_shell_meV', 'Sr_shift_far_meV', 'Bi_shift_second_shell_meV', 'Bi_shift_far_meV'])
        for h in HOPS: w.writerow([h] + [f'{v:.2f}' for v in (old[h], host[h], sr[h, 'S2'], sr[h, 'F'], bi[h, 'S2'], bi[h, 'F'])])

print('\n03 barrier against strain (meV)')
rows = {(r['hop'], int(r['strain_pct'])): float(r['KRA_dft']) for r in csv.DictReader(open(f'{HERE}/03-barrier-vs-strain/strain_dft.csv'))}
K = {(h, s): host[h] if s == 0 else barrier(f's10_{h}_' + {-1: 'c1', 1: 'e1'}[s]) for h in HOPS for s in (-1, 0, 1)}
for k in K: assert abs(K[k] - rows[k]) < .06, k
squeeze = [K[h, -1] - K[h, 0] for h in HOPS]; stretch = [K[h, 1] - K[h, 0] for h in HOPS]
check('1 % compression, by hop', squeeze, (38.4, 40.4, 38.2, 41.3), .11); check('1 % stretch, by hop', stretch, (-43.0, -40.8, -46.6, -50.7), .11)
check('1 % compression, mean and 95 %', interval(squeeze), (39.6, 37.1, 42.1), .11); check('1 % stretch, mean and 95 %', interval(stretch), (-45.3, -52.2, -38.4), .11)
assert np.mean(squeeze) >= 25 and min(squeeze) > 0; print('rule fixed beforehand (mean at least 25, all four positive): confirmed')

D = json.load(open(f'{HERE}/03-barrier-vs-strain/d3_barrier_meV.json')); D = {k: K[k] + D[f'{k[0]}_{k[1]:+d}'] for k in K}      # D3(BJ) at fixed geometry
check('with dispersion: 1 % compression and stretch, mean', [np.mean([D[h, s] - D[h, 0] for h in HOPS]) for s in (-1, 1)], (37.0, -41.9), .11)
P = json.load(open(f'{HERE}/03-barrier-vs-strain/in-plane/inplane.json')); ratio = np.mean([P['elastic'][m + '_relaxed']['ratio'] for m in ('m00', 'm01')])
for h in P['hops'].values(): assert abs(sum(h['per_axis']) - h['iso']) < .1 * h['iso']        # the three axes add up to the equal-strain slope
check('film squeezed 1 % in its plane (DFT slope x elastic response from the potential; Poisson ratio 0.3)', [np.mean(squeeze) * (2 - x) / 3 for x in (ratio, .6 / .7)], (18.3, 15.1), .11)

print('\n04 Sr on 300 K frames, DFT against the potential (meV)')
Z = np.load(f'{HERE}/04-sr-at-300K/dft-check/orb_ef.npz'); frames = sorted(k[2:-6] for k in Z.files if k.startswith('E_') and k.endswith('_Sr124')); assert len(frames) == 8
dft = np.array([E[f + '_Sr124'] - E[f + '_Sr76'] for f in frames]); orb = np.array([1000 * float(Z[f'E_{f}_Sr124'] - Z[f'E_{f}_Sr76']) for f in frames])
check('near minus far, mean over 8 frames: DFT, potential', (dft.mean(), orb.mean()), (115.5, 120.5)); check('mean error, RMSE, largest error', ((orb - dft).mean(), ((orb - dft) ** 2).mean() ** .5, abs(orb - dft).max()), (5.0, 18.2, 31), .06)
assert abs((orb - dft).mean()) <= 25 and ((orb - dft) ** 2).mean() ** .5 <= 40; print('rule fixed beforehand (mean error at most 25, RMSE at most 40): passed')

print('\n06 site of Na')
near = {}
for h in HOSTS:
    a, b = ('s3_m02_Nai_V127', 's3_m02_Nai_V175') if h == 'm02' else (f's7_{h}_Nainear_V127', f's7_{h}_Naifar_V127')
    c, d = ('s3_m02_Nai', 's3_m02_Nai') if h == 'm02' else (f's7_{h}_Nainear', f's7_{h}_Naifar')
    v = E['s2_m02_VX53'] - E['s3_m02_V175'] if h == 'm02' else 0; near[h] = E[a] - E[c] - E[b] + E[d] - v
check('interstitial Na, near minus far (meV)', [near[h] for h in HOSTS], (304, 360, 261, 97), .51)
eV = {k: v / 1000 for k, v in E.items()}
DISP = json.load(open(f'{HERE}/06-site-check/results/disp.json')); cells = [n for n in DISP['d4'] if n in eV]       # dispersion energies at the DFT geometries
NAMES = {'PBE': None, 'PBE+D3(0)': 'd3zero', 'PBE+D4': 'd4', 'PBE+D3(BJ)': 'd3bj'}
# Second set: for interstitial Na the force-corrected geometry went past the minimum, so the energy rose. A cubic through both energies and both slopes gives the lowest point on the line.


def forces(p):
    t = gzip.open(p, 'rt').read(); x = [[float(v) for v in m] for m in re.findall(r'^\s+atom\s+\d+\s+type\s+\d+\s+force =\s+(\S+)\s+(\S+)\s+(\S+)', t, re.M)]
    n = int(re.search(r'number of atoms/cell\s+=\s+(\d+)', t).group(1)); alat = float(re.search(r'alat\)\s+=\s+(\S+)', t).group(1)) * .529177210903
    cell = alat * np.array([[float(v) for v in m] for m in re.findall(r'a\(\d\) = \(\s*(\S+)\s+(\S+)\s+(\S+)\s*\)', t)[:3]])
    pos = alat * np.array([[float(v) for v in m] for m in re.findall(r'tau\(\s*\d+\) = \(\s*(\S+)\s+(\S+)\s+(\S+)', t)[:n]]); return pos, np.array(x[:n]) * RY / .529177210903, cell


rise, low = [], []
for a, b in (('s3_m02_Nai', 's9_m02_Nai'), ('s7_m26_Naifar', 's9_m26_Nai')):
    (x0, F0, cell), (x1, F1, _) = forces(f'{HERE}/06-site-check/outputs/{a}.out.gz'), forces(f'{HERE}/06-site-check/second/outputs/{b}.out.gz')
    u = x1 - x0; u -= np.round(u @ np.linalg.inv(cell)) @ cell; g0, g1, dE = -(F0 * u).sum(), -(F1 * u).sum(), E[b] - E[a]; s = np.linspace(0, 1, 1001)
    rise.append(dE); low.append((g0 * s + (3 * dE - 2 * g0 - g1) * s ** 2 + (g0 + g1 - 2 * dE) * s ** 3).min())
check('interstitial Na at the corrected geometry, m02 and m26 (meV; a fall was predicted)', rise, (65, 27), .51); check('lowest point on the line between the two geometries', low, (-111, -158), .51)
# Falls against the host in eV, from 06-site-check/scripts/s55_line.py. The host and the first Na-on-Pb and vacancy geometries are in the private archive, so these are read, not recomputed.
FALL = {'m02': dict(Na_i=-.067, Na_Pb=-.030, V_I=-.006), 'm26': dict(Na_i=-.120, Na_Pb=-.015, V_I=-.059)}; FALL['m12'] = FALL['m16'] = {k: (FALL['m02'][k] + FALL['m26'][k]) / 2 for k in FALL['m02']}


def shares(e, h, fall):
    """400 K, 1 % Na or saturation, eps = 10. Only Na on Pb, interstitial Na and the vacancy are host-specific."""
    X = final.model(e, h, fall[h] if fall else dict.fromkeys(FALL['m02'], 0.)); out = []
    for d in (-.2, -.15, -.1, -.05, 0.):
        s = site.solve(X, site.potentials(e, d), .01); out.append((d, 100 * s['share']['Pb'], (s['conc']['V_I'] + s['conc']['NaPb-V_I']) / min(.01, s['soluble']), 100 * min(.01, s['soluble'])))
    return out


want = {'m02': ((99, 95, 80), (.99, .90, .60)), 'm12': ((98, 85, 64), (.95, .70, .28)), 'm16': ((77, 59, 52), (.54, .18, .05)), 'm26': ((61, 53, 51), (.21, .06, .03))}
rows = []; owner = {(r['disp'], r['geom'], r['host']): r for r in json.load(open(f'{HERE}/06-site-check/results/disp_sites.json'))}
for m, key in NAMES.items():
    e = {n: eV[n] + (DISP[key][n] if key else 0) for n in cells}; v = site.assoc(e); near = [v[h]['near_minus_far'] for h in HOSTS]; assert min(near) > 0
    print(f'ok  {m}: interstitial Na, near minus far ' + ', '.join(f'{x:+.0f}' for x in near) + ' meV, repels in all four hosts')
    for g, fall in (('first', None), ('best', FALL)):
        for h in HOSTS:
            a = shares(e, h, fall); rows += [(m, g, h, *x) for x in a]; o = owner[key or 'PBE', 'first geometry' if g == 'first' else 'line minimum', h]
            assert np.allclose([x[1] / 100 for x in a[::2]], o['f_Pb'], atol=1e-4) and np.allclose([x[2] for x in a[::2]], o['V_per_Na'], atol=1e-4), (m, g, h)
            if g == 'first': continue
            check(f'{h}, {m}: share of Na on Pb in % at d = -0.2, -0.1, 0 eV', [x[1] for x in a[::2]], want[h][0] if m == 'PBE' else (56, 51, 50) if (m, h) == ('PBE+D4', 'm02') else (50, 50, 50), .51)
            check(f'{h}, {m}: vacancies per dissolved Na', [x[2] for x in a[::2]], want[h][1] if m == 'PBE' else (.12, .03, .01) if (m, h) == ('PBE+D4', 'm02') else (0, 0, 0), .0052)
path = f'{HERE}/06-site-check/results/na_site_readings.csv'; head = ['method', 'geometry', 'host', 'mu_PbI2_eV', 'share_on_Pb_pct', 'vacancies_per_Na', 'Na_in_model_pct']; text = [[m, g, h, f'{d:.2f}', f'{p:.2f}', f'{v:.5f}', f'{n:.4f}'] for m, g, h, d, p, v, n in rows]
if '--write' in sys.argv:
    with open(path, 'w', newline='') as f: csv.writer(f, lineterminator='\n').writerows([head] + text)
assert list(csv.reader(open(path))) == [head] + text, 'na_site_readings.csv differs'; print('ok  na_site_readings.csv agrees with the outputs')

print('\n06 site of Sr')
sys.path.insert(0, f'{HERE}/06-site-check/sr/scripts'); import analyse_srsite as srsite, s58_sr_final as srfinal
t = gzip.open(f'{HERE}/06-site-check/sr/outputs/s8_bulk_SrI2_exp.out.gz', 'rt', errors='replace').read(); e = [float(x) * RY for x in re.findall(r'^!\s+total energy\s+=\s+(-?\d+\.\d+)', t, re.M)]
assert 'JOB DONE' not in t and abs(e[-1] - e[-2]) < .1        # stopped by its time limit; the last step changed the energy by 0.03 meV
eV['s8_bulk_SrI2_exp'] = e[-1] / 1000; eV['s8_bulk_SrI2_vcr'] = e[-1] / 1000 - 8 * srsite.SRI2_GAIN
rise, low = [], []
for h in ('m02', 'm12'):
    a, b = f's8_{h}_Sria', f's9_{h}_Sria'; (x0, F0, cell), (x1, F1, _) = forces(f'{HERE}/06-site-check/sr/outputs/{a}.out.gz'), forces(f'{HERE}/06-site-check/sr/second/outputs/{b}.out.gz')
    u = x1 - x0; u -= np.round(u @ np.linalg.inv(cell)) @ cell; g0, g1, dE = -(F0 * u).sum(), -(F1 * u).sum(), E[b] - E[a]; s = np.linspace(0, 1, 1001)
    rise.append(dE); low.append((g0 * s + (3 * dE - 2 * g0 - g1) * s ** 2 + (g0 + g1 - 2 * dE) * s ** 3).min())
check('interstitial Sr at the corrected geometry, m02 and m12 (meV)', rise, (545, -32), .51); check('lowest point on the line between the two geometries', low, (-404, -241), .51)
# The model uses this gain minus that of the host in the same region. The first host outputs are private, so the end point stands in for the host's lowest point here.
check('the same relative to the host, against the values used (-359, -199)', [x - E[f's9_{h}_Sria_host'] + E[f's2_{h}_host'] for x, h in zip(low, ('m02', 'm12'))], (-359, -199), 3)
SRF = srfinal.read_out(eV, DISP, show=lambda *a: None); own = json.load(open(f'{HERE}/06-site-check/sr/results/sr_final.json')); assert len(SRF) == len(own) == 16
for a, b in zip(SRF, own):
    assert (a['disp'], a['host']) == (b['disp'], b['host']) and np.allclose([a[k] for k in ('f_Pb_min', 'margin_i', 'margin_A', 'dH', 'to_i', 'to_FA')], [b[k] for k in ('f_Pb_min', 'margin_i', 'margin_A', 'dH', 'to_i', 'to_FA')], atol=1e-6)
    for k in b['acceptor']: assert np.allclose(a['acceptor'][k], b['acceptor'][k], atol=1e-6)
print('ok  sr_final.json agrees with the outputs (4 methods, 4 hosts)')
assert min(a['f_Pb_min'] for a in SRF) > .99999; print('ok  share of Sr on the Pb site without other charged dopants: above 99.999 % in all 16 cases')
check('further fall needed before that share drops below 90 %: interstitial, A site (eV; smallest and largest)', [f(-a[k] for a in SRF) for k in ('margin_i', 'margin_A') for f in (min, max)], (1.25, 1.83, 1.14, 1.62), .006)
check('SrI2 + Pb -> Sr on Pb + PbI2 (eV): PBE, with dispersion (lowest, highest)', [f(a['dH'] for a in SRF if (a['disp'] == 'PBE') == p) for p in (True, False) for f in (min, max)], (-.09, -.08, -.02, .04), .006)
S1 = [100 * np.exp(-(x + mu['PbI2'] - mu['SrI2'] + .15) / srsite.kT) for m, key in NAMES.items() for e in [{n: eV[n] + (DISP[key][n] if key and n in DISP[key] else 0) for n in eV}] for mu in [srsite.pots(e if not key else {**e, 's8_bulk_SrI2_vcr': eV['s8_bulk_SrI2_vcr'] + DISP[key]['s8_bulk_SrI2_exp']}, 0, 'vcr')] for h in HOSTS for x in [np.mean(srsite.srpb(e, h))]]
check('upper limit of dissolved Sr (% per Pb) if this costs 0.15 eV more: lowest in PBE, lowest with dispersion', (min(S1[:4]), min(S1[4:])), (13.4, .43), .06)
for na, pbe, dis in (('1e-05', .9999, .9995), ('0.001', .9998, .95), ('0.01', .98, .5)):
    v = [[c[0] for a in SRF if (a['disp'] == 'PBE') == p for c in a['acceptor'][na]] for p in (True, False)]; assert min(v[0]) >= pbe and min(v[1]) >= dis - 5e-4, (na, min(v[0]), min(v[1]))
    print(f'ok  {na} fixed acceptors per Pb, 1 % Sr: on Pb {100 * min(v[0]):.1f} to {100 * max(v[0]):.1f} % (PBE), {100 * min(v[1]):.1f} to {100 * max(v[1]):.1f} % (with dispersion)')

print('\n07 Na and Bi in host m30, fixed geometry, and Bi relaxed (meV)')
R = json.load(open(f'{HERE}/07-m30-relaxation/fixed_readout.json'))
v = {el: [E[f's4_m30_{el}{j}o0_vac'] - E[f's4_m30_{el}{j}o0_novac'] for j in (136, 76)] for el in ('Na', 'Bi')}
# the reference cells of m30 are private; they are the same for Na and Bi, so only the difference can be recomputed here
check('Bi minus Na, near minus far', v['Bi'][0] - v['Bi'][1] - v['Na'][0] + v['Na'][1], R['Bi']['near_minus_far_meV'] - R['Na']['near_minus_far_meV'])
def last(pattern):
    t = ''.join(gzip.open(p, 'rt', errors='replace').read() for p in sorted(glob.glob(pattern))); assert 'bfgs converged' in t and 'JOB DONE' in t and 'convergence NOT achieved' not in t, pattern
    return float(re.findall(r'^!\s+total energy\s+=\s+(-?\d+\.\d+)', t, re.M)[-1]) * RY
C2 = {k: last(f'{HERE}/../s2/c2/raw/s2r_m30_{k}.p*.out.gz') for k in ('hostB136', 'VB136', 'hostB76', 'VB76')}
bi = [last(f'{HERE}/07-m30-relaxation/outputs_relaxed/s4r_m30_Bi{j}o0_vac.p1.out.gz') - last(f'{HERE}/07-m30-relaxation/outputs_relaxed/s4r_m30_Bi{j}o0_novac.p1.out.gz') - C2[f'VB{j}'] + C2[f'hostB{j}'] for j in (136, 76)]
check('Bi relaxed in DFT, 70 or 100 atoms free: near, far, near minus far', (*bi, bi[0] - bi[1]), (223.8, 89.3, 134.5)); own = json.load(open(f'{HERE}/07-m30-relaxation/relaxed_readout.json'))['Bi']
assert own['valid_136'] and own['valid_76'] and abs(own['near_minus_far_meV'] - bi[0] + bi[1]) < .01; print('ok  relaxed_readout.json agrees, all four Bi cells valid (the far reference VB76 failed its own check, see the README)')
srr = [last(f'{HERE}/../s2/c2/raw/s2r_m30_Sr{j}o0_vac.p*.out.gz') - last(f'{HERE}/../s2/c2/raw/s2r_m30_Sr{j}o0_novac.p*.out.gz') - C2[f'VB{j}'] + C2[f'hostB{j}'] for j in (136, 76)]
check('Sr relaxed near, near minus far; Bi minus Sr relaxed (needs no reference cell)', (srr[0], srr[0] - srr[1], bi[0] - bi[1] - srr[0] + srr[1]), (132.3, 116.0, 18.5))
print('\n10 cost of iodide defects against strain (meV per vacancy, for 1 % compression)')
P = f'{HERE}/10-defect-cost-vs-strain'; D3 = json.load(open(f'{P}/d3_energies_eV.json')); own = json.load(open(f'{P}/strain_result.json')); LAB = dict(h='host', V='V127', I='Ii175', A='VA', Pb='VPb')
SUM = {'F': (lambda e: e['V'] + e['I'] - 2 * e['h'], 2), 'P': (lambda e: 2 * e['V'] + e['Pb'] - 3 * e['h'], 3), 'A': (lambda e: e['V'] + e['A'] - 2 * e['h'], 2)}
gain = {'PBE': np.mean(squeeze), 'PBE+D3': np.mean([D[h, -1] - D[h, 0] for h in HOPS])}; G, rows = {}, []


def defects(h, s, d3):
    n = {k: f's8_{h}_' + {-1: 'c1', 0: 'z', 1: 'e1'}[s] + '_' + v for k, v in LAB.items()}
    if (h, s) == ('m26', 0): n.update(h='s2_m26_host', V='s2_m26_VB124')          # archived; their outputs are private, the energies public
    return {k: E[v] + (1000 * D3[v] if d3 else 0) for k, v in n.items()}


for m in ('PBE', 'PBE+D3'):
    for h in ('m26', 'm02c'):
        for q, (f, k) in SUM.items():
            x = [f(defects(h, s, m != 'PBE')) for s in (-1, 0, 1)]; slope, c = (x[0] - x[2]) / 2, x[0] + x[2] - 2 * x[1]; bad = abs(c) > 2 * abs(slope) and abs(c) > 40; o = own[m]['readings'][f'{h} {q}']
            assert abs(slope / k - o['g']) < .1 and abs(c - o['curvature']) < .2 and bad == o['unresolved'] and not o['failed_gate'], (m, h, q)
            G[m, h, q] = slope / k; rows.append([m, h, q, f'{slope / k:.1f}', f'{(x[0] - x[1]) / k:.1f}', f'{(x[1] - x[2]) / k:.1f}', f'{c:.1f}', 'no' if bad else 'yes'])
for m, want in (('PBE', (40.2, 69.9, 36.1, 41.0, -11.8, 0)), ('PBE+D3', (45.4, 73.3, 60.6, 64.1, 20.5, 31.1))):
    check(f'{m}: with interstitial, PbI2 leaves, FAI leaves (m26, m02c each)', [G[m, h, q] for q in SUM for h in ('m26', 'm02c')], want, .11)
check('with interstitial, one side at a time: smallest and largest', [f(float(r[i]) for r in rows if r[2] == 'F' for i in (4, 5)) for f in (min, max)], (25.9, 75.3), .11)
check('smallest sum of this change and the barrier gain', min(gain[k[0]] + v for k, v in G.items()), 27.8, .11)
full = {m: all(r[7] == 'yes' for r in rows if r[0] == m) for m in gain}; assert not any(full.values())                    # the curvature test fails somewhere in both readings
assert not any(all(G[m, h, q] <= -10 and [r for r in rows if r[:3] == [m, h, q]][0][7] == 'yes' for h in ('m26', 'm02c')) for m in gain for q in SUM); print('ok  rules fixed beforehand: none of "compete", "drop", "reinforce", "neutral" is met: not settled')
path = f'{P}/strain_defects.csv'; head = ['method', 'host', 'reaction', 'change_per_vacancy_meV', 'from_-1_to_0_only_meV', 'from_0_to_+1_only_meV', 'curvature_meV', 'resolved']
if '--write' in sys.argv:
    with open(path, 'w', newline='') as f: csv.writer(f, lineterminator='\n').writerows([head] + rows)
assert list(csv.reader(open(path))) == [head] + rows, 'strain_defects.csv differs'; print('ok  strain_defects.csv agrees with the outputs')
print('\n09 La and Y')
P = f'{HERE}/09-la-y-donors'; sys.path.insert(0, f'{P}/scripts'); import analyse_lay as lay
for b in ('b9', 'b10'):                                      # La and Y on Pb in m02
    with tarfile.open(f'{DT}/qe/{b}.tar.gz') as t:
        for m in t:
            if re.search(r'/s3_m02_(La|Y)Pb\d+\.out$', m.name): add(os.path.basename(m.name)[:-4], t.extractfile(m).read().decode(errors='replace'))
units = {}                                                   # formula units in each bulk cell, from the outputs: the first reading had this wrong for LaI3 and YI3
for n, size in (('06-site-check/outputs/s7_bulk_PbI2_vcr', 3), ('06-site-check/outputs/s7_bulk_CsI_vcr', 2), ('09-la-y-donors/outputs/s9_bulk_LaI3_vcrsp', 4), ('09-la-y-donors/outputs/s9_bulk_LaI3_expsp', 4), ('09-la-y-donors/outputs/s9_bulk_YI3_vcr', 4), ('09-la-y-donors/outputs/s9_bulk_YI3_exp', 4)):
    units[n.split('bulk_')[1]] = int(re.search(r'number of atoms/cell\s+=\s+(\d+)', gzip.open(f'{HERE}/{n}.out.gz', 'rt', errors='replace').read()).group(1)) / size
assert units == {'PbI2_vcr': 1, 'CsI_vcr': 1, 'LaI3_vcrsp': 2, 'LaI3_expsp': 2, 'YI3_vcr': 2, 'YI3_exp': 2}, units; print('ok  formula units per bulk cell: PbI2 1, CsI 1, LaI3 2, YI3 2')
eL = {k: v / 1000 for k, v in E.items()}; dL = {**json.load(open(f'{HERE}/10-defect-cost-vs-strain/d3_energies_eV.json')), **DISP['d3bj'], **json.load(open(f'{P}/d3_energies_eV.json'))}
for q in (eL, dL): q.update({f's9_bulk_LaI3_{v}': q[f's9_bulk_LaI3_{v}sp'] for v in ('vcr', 'exp')})
assert np.isclose(lay.potentials(eL, 'm02', 'La', 0, 'vcr')['M'], eL['s9_bulk_LaI3_vcrsp'] / units['LaI3_vcrsp']) and np.isclose(lay.potentials(eL, 'm02', 'Y', 0, 'vcr')['M'], eL['s9_bulk_YI3_vcr'] / units['YI3_vcr'])
own = json.load(open(f'{P}/lay_result.json')); rows, C = [], {}
for m, e in (('PBE', eL), ('PBE+D3', {k: eL[k] + dL[k] for k in dL if k in eL})):
    for el in ('La', 'Y'):
        for h in ('m02', 'm26'):
            v, w, X, _, bind = lay.verdict(e, h, el); o = own[f'{m} {el} {h}']; assert v == o['central'] and abs(bind - o['bind']) < 1e-4 and all(abs(np.log(a['c_max'] / b['c_max'])) < .01 for a, b in zip(w, o['window'])); C[m, el, h] = w[5]['c_max']
            for d in (-.2, -.1, 0.):
                for v0 in (4.9e-5, 1.1e-3):
                    q = lay.at_measured(e, h, el, v0, d); D0 = min(q['c_max'], 1e-3); V = v0 / q['R']; rows.append([m, el, h, f'{d:.1f}', f'{v0:.1e}', f"{q['c_max']:.1e}", f"{q['R']:.2f}"])
                    assert abs((V + D0) * V ** 2 / v0 ** 3 - 1) < (.12 if d < 0 else .6), rows[-1]               # what charge balance with Pb vacancies alone gives
check('dissolved at d = -0.1 eV in 1e-5 per Pb, PBE (La m02, La m26, Y m02, Y m26)', [1e5 * C['PBE', el, h] for el in ('La', 'Y') for h in ('m02', 'm26')], (360, 610, 7.0, 21), 6)
check('the same with dispersion', [1e5 * C['PBE+D3', el, h] for el in ('La', 'Y') for h in ('m02', 'm26')], (3.1, 5.1, 3.5, 9.9), .06)
R = {(r[0], r[1], r[2], float(r[3]), float(r[4])): float(r[6]) for r in rows}
for m, v0, want in (('PBE', 4.9e-5, (4.5, 4.5, 1.4, 2.1)), ('PBE+D3', 4.9e-5, (1.1, 1.3, 1.2, 1.6)), ('PBE', 1.1e-3, (1.3, 1.3, 1, 1)), ('PBE+D3', 1.1e-3, (1, 1, 1, 1))):
    check(f'{m}: vacancies fall by, from {v0:.1e} per Pb, d = -0.1 eV', [R[m, el, h, -.1, v0] for el in ('La', 'Y') for h in ('m02', 'm26')], want, .055)
check('largest fall anywhere in the window: from 4.9e-5, from 1.1e-3', [max(v for k, v in R.items() if k[4] == v0) for v0 in (4.9e-5, 1.1e-3)], (4.54, 1.30), .006)
check('dissolved dopant needed for a tenfold fall from 4.9e-5 per Pb (%)', 100 * (4.9e-5 ** 3 / 4.9e-6 ** 2 - 4.9e-6), .49, .006)
for m, want in (('PBE', 'not settled'), ('PBE+D3', 'drop')): assert {o['final'] for k, o in own.items() if k.startswith(m + ' ')} == {want}
print('ok  rules fixed beforehand (lay_result.json): PBE not settled, with dispersion drop: depends on dispersion')
path = f'{P}/la_y_table.csv'; head = ['method', 'dopant', 'host', 'mu_PbI2_eV', 'undoped_vacancies_per_Pb', 'dissolved_per_Pb', 'vacancies_fall_by']
if '--write' in sys.argv:
    with open(path, 'w', newline='') as f: csv.writer(f, lineterminator='\n').writerows([head] + rows)
assert list(csv.reader(open(path))) == [head] + rows, 'la_y_table.csv differs'; print('ok  la_y_table.csv agrees with the outputs')
print('\nall DFT results reproduced')
