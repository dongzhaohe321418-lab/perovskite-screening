#!/usr/bin/env python3
"""Recompute the numbers behind Figures 1 to 3 from the files in this repository, and stop if one has changed.
usage: python check_numbers.py        (needs numpy and scipy)

From raw pw.x and neb.x outputs (../qe/): the two-substituent energies in m02, the Na and Bi first-shell binding in m02
(Pb124, Pb136), the barrier shifts and the converged NEB. The four-host binding table is read from
../dft-readings/batch8_readings.json, because the raw single points of the hosts, vacancy cells and Sr cells of m12, m16 and
m26 are in the private c3b archive."""
import csv, gzip, io, json, os, re, sys, tarfile
import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__)); QE = os.path.join(HERE, '..', 'qe'); RY = 13605.693122994
E = {}


def add(name, text):
    e = re.findall(r'^!\s+total energy\s+=\s+(-?\d+\.\d+)', text, re.M)
    if e:
        assert 'JOB DONE' in text and 'convergence NOT achieved' not in text, name
        assert len(e) == 1, name
        E[name] = float(e[0]) * RY


for b in ('b3', 'b4', 'b5', 'b6', 'b7'):
    with tarfile.open(f'{QE}/{b}.tar.gz') as t:
        for m in t:
            if m.isfile() and m.name.endswith('.out'):
                add(os.path.basename(m.name)[:-4], t.extractfile(m).read().decode('latin1'))
for f in os.listdir(f'{QE}/references'):
    if f.endswith('.out.gz'):
        add(f[:-7], gzip.open(f'{QE}/references/{f}', 'rt', encoding='latin1').read())


def close(name, value, expected, tol=0.06):
    assert abs(value - expected) <= tol, f'{name}: {value:.3f}, expected {expected}'
    print(f'ok  {name}: {value:+.2f}')


def ci(x):
    x = np.asarray(x, float); h = stats.t.ppf(.975, len(x) - 1) * x.std(ddof=1) / len(x) ** .5
    return x.mean(), x.mean() - h, x.mean() + h


# Figure 1
eb = json.load(open(f'{HERE}/../dft-readings/batch8_readings.json'))['hosts']; H = ('m02', 'm12', 'm16', 'm26')
A = {el: np.array([(eb[h]['Eb'][el]['124'] + eb[h]['Eb'][el]['136'] - eb[h]['Eb'][el]['76'] - eb[h]['Eb'][el]['172']) / 2 for h in H])
     for el in ('Na', 'Sr', 'Bi')}
for r in csv.DictReader(open(f'{HERE}/fig1_data.csv')):
    if r['host'] in H:
        close(f"Fig 1 {r['host']} {r['substituent']}", A[r['substituent']][H.index(r['host'])], float(r['first_minus_far_meV']), .006)
for el, exp in (('Na', (-131.77, -165.3, -98.2)), ('Sr', (138.07, 95.7, 180.4)), ('Bi', (208.97, 158.6, 259.3))):
    for n, v, x in zip(('mean', 'low', 'high'), ci(A[el]), exp): close(f'Fig 1 {el} {n}', v, x)
for n, v, x in zip(('mean', 'low', 'high'), ci(A['Bi'] - A['Sr']), (70.9, -10.7, 152.5)): close(f'Bi minus Sr, paired, {n}', v, x)

# two substituents beside one vacancy, m02
for el, pair, singles in (('Na', -523.31, -297.85), ('Bi', 435.7, 583.6)):
    b2 = E[f's3_m02_{el}2Pb124_136_V127'] - E[f's3_m02_{el}2Pb124_136'] - E['s3_m02_V127u'] + E['s2_m02_host']
    s = [E[f's3_m02_{el}Pb{j}_V127'] - E[f's3_m02_{el}Pb{j}'] - E[f's2_m02_VB{j}'] + E['s2_m02_host'] for j in (124, 136)]
    close(f'{el} pair', b2, pair); close(f'{el} sum of singles', sum(s), singles)
    for j, v in zip(('124', '136'), s): close(f'{el} raw against readings, Pb{j}', v, eb['m02']['Eb'][el][j], .01)
    if el == 'Na': close('Na pair relative to far sites (E2 of the model)', b2 - eb['m02']['Eb'][el]['76'] - eb['m02']['Eb'][el]['172'], -501.75)

# Figure 2
P = ('m00p0', 'm01p0', 'm02p0', 'm02p1'); K = {}
for p in P:
    for q in ('host', 'S2', 'F', 'N'):
        n = f"orbneb{'A' if p[2] in '01' else 'B'}_{p}_{q}_"; K[p, q] = E[n + 'ci3'] - (E[n + 'ini0'] + E[n + 'fin6']) / 2
for h in ('m00', 'm01'):
    for q in ('host', 'S2', 'F'): K['fixed', h, q] = E[f'{h}-0-{q}-2'] - (E[f'{h}-0-{q}-0'] + E[f'{h}-0-{q}-4']) / 2
KEY = {'nearest': 'N', 'second shell': 'S2', 'far': 'F'}; neb = {}
with tarfile.open(f'{QE}/m00-converged-NEB.tar.gz') as t:
    for k in ('host', 'S2'):
        a = np.loadtxt(io.BytesIO(t.extractfile(f'{k}/m00ref_{k}.dat').read())); neb[k] = 1e3 * (a[:, 1].max() - (a[0, 1] + a[-1, 1]) / 2)
for r in csv.DictReader(open(f'{HERE}/fig2_data.csv')):
    p, q = r['hop'], KEY[r['Sr_position']]
    v = neb['S2'] - neb['host'] if 'NEB' in r['series'] else K['fixed', p[:3], q] - K['fixed', p[:3], 'host'] if 'fixed' in r['series'] else K[p, q] - K[p, 'host']
    close(f"Fig 2 {r['series']}, {p}, {r['Sr_position']}", v, float(r['barrier_shift_meV']), .01)
close('NEB barrier without Sr', neb['host'], 413.2); close('NEB barrier with second-shell Sr', neb['S2'], 406.7)
d = np.array([K[p, 'S2'] - K[p, 'F'] for p in P])
for n, v, x in zip(('mean', 'low', 'high'), ci(d), (-5.4, -10.1, -.7)): close(f'second shell minus far, 4 hops, {n}', v, x)
for n, v, x in zip(('mean', 'low', 'high'), ci([d[0], d[1], d[2:].mean()]), (-5.5, -14.5, 3.4)): close(f'second shell minus far, 3 hosts, {n}', v, x)
# Figure 3c. Importing the model prints its table; CS_WORKDIR keeps it from redrawing the figure.
os.chdir(HERE); os.environ.setdefault('CS_WORKDIR', HERE); sys.path.insert(0, HERE); import na_threshold_model as M
for r in csv.DictReader(open(f'{HERE}/fig3_threshold_vs_native.csv')):
    v = float(r['native_cm3']) * M.VOL if 'device' in r['source_of_content'] else float(r['native_per_fu'])
    close(f"Fig 3c threshold at {r['native_per_fu']}", M.threshold(v), float(r['threshold_percent']), .01)
# Figure 3, thresholds by host. The pair energies themselves are recomputed by ../../studies-2026-12/01-two-na-pairs/check_pairs.py.
P2 = {r['host']: r for r in csv.DictReader(open(f'{HERE}/fig3_pair_energies.csv')) if r['element'] == 'Na'}
for r in csv.DictReader(open(f'{HERE}/fig3_thresholds_by_host.csv')):
    if r['case'].startswith(('Random Na: pair', 'One-Na and pair')):
        p = P2[r['host_or_end']]; e1 = M.E1 if r['case'].startswith('Random') else float(p['E_1_meV'])
        for v0, k in ((1e-5, 'threshold_pct_native_1e-5'), (5e-5, 'threshold_pct_native_5e-5')):
            close(f"Fig 3 {r['case']}, {r['host_or_end']}, native {v0}", M.threshold(v0, e1, float(p['E_2_meV'])), float(r[k]), .011)
print('all numbers reproduced')
