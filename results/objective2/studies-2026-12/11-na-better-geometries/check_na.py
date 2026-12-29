#!/usr/bin/env python3
"""Recompute the Na energies at the improved geometries from the 48 raw outputs, compare them with the old ones, and apply the rules of PRESPEC.md.
usage: python check_na.py      (numpy and scipy). With --write it rewrites na_better_geometry.csv.

New cells: outputs/. Old cells (atoms where MACE-MP-0 placed them): study 01, the batches in ../../defect-transport-2026-12/qe/ and, for host and vacancy cells,
the public energies in mlip_benchmark_cells.csv. Old and new values here use one vacancy cell per host (V127u) as reference, as the rules say;
figure 1 and study 01 use one per site, which gives old values that differ by up to 7 meV per host in E1 and up to 26 meV in E2."""
import csv, glob, gzip, importlib.util, os, re, sys, tarfile
import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__)); DT = os.path.join(HERE, '../../defect-transport-2026-12'); RY = 13605.693122994
HOSTS = ('m02', 'm12', 'm16', 'm26'); SITES = (124, 136, 76, 172); NEW, OLD = {}, {}


def add(store, name, text):
    e = re.findall(r'^!\s+total energy\s+=\s+(-?\d+\.\d+)', text, re.M)
    if len(e) == 1 and 'JOB DONE' in text and 'convergence NOT achieved' not in text: store[name] = float(e[0]) * RY


for p in glob.glob(f'{HERE}/outputs/*.out.gz'): add(NEW, os.path.basename(p)[4:-7], gzip.open(p, 'rt', errors='replace').read())
assert len(NEW) == 48, len(NEW)
for p in glob.glob(f'{HERE}/../01-two-na-pairs/outputs/*.out.gz'): add(OLD, os.path.basename(p)[:-7], gzip.open(p, 'rt', errors='replace').read())
for b in ('b1', 'b2', 'b4', 'b6', 'b8'):
    with tarfile.open(f'{DT}/qe/{b}.tar.gz') as t:
        for m in t:
            if m.name.endswith('.out'): add(OLD, os.path.basename(m.name)[:-4], t.extractfile(m).read().decode(errors='replace'))
for r in csv.DictReader(open(f'{DT}/science/mlip-benchmark/mlip_benchmark_cells.csv')):
    for k in (r['work_id'], r['label']): OLD.setdefault(k, float(r['E_dft_Ry']) * RY)


def old(h, x):
    p = 's3' if h == 'm02' else 's6'
    if x == 'host': return OLD[f's2_{h}_host']
    if x == 'V127u': return OLD[f'{p}_{h}_V127u']
    if x.startswith('Na2'): return OLD[f'{p}_{h}_Na2Pb124_136' + ('_V127' if x.endswith('_vac') else '')]
    j, leg = x[2:].split('_'); return OLD[f's3_{h}_NaPb{j}' + ('_V127' if leg == 'vac' else '')]


def read(E):
    b = {k: E(f'Na{k}_vac') - E(f'Na{k}_novac') - E('V127u') + E('host') for k in (*SITES, 2)}; far = (b[76] + b[172]) / 2
    return dict(E1=(b[124] + b[136]) / 2 - far, E2=b[2] - 2 * far, excess=b[2] - b[124] - b[136], pair=b[2], singles=b[124] + b[136])


cells = ['host', 'V127u'] + [f'Na{k}_{v}' for k in (*SITES, 2) for v in ('vac', 'novac')]
drop = [old(h, x) - NEW[f'{h}_{x}'] for h in HOSTS for x in cells]; assert len(drop) == 48 and min(drop) > 0
print(f'rule 1 met: all 48 cells converged and lie {min(drop):.0f} to {max(drop):.0f} meV below the old ones')
R = {(h, t): read((lambda x, h=h: old(h, x)) if t == 'old' else (lambda x, h=h: NEW[f'{h}_{x}'])) for h in HOSTS for t in ('old', 'new')}
os.environ.setdefault('CS_WORKDIR', HERE); sys.dont_write_bytecode = True; here = os.getcwd(); os.chdir(f'{DT}/figures-2026-12-25')
spec = importlib.util.spec_from_file_location('M', 'na_threshold_model.py'); M = importlib.util.module_from_spec(spec); so, sys.stdout = sys.stdout, open(os.devnull, 'w')
spec.loader.exec_module(M); sys.stdout = so; os.chdir(here)
mean = {(k, t): np.mean([R[h, t][k] for h in HOSTS]) for k in ('E1', 'E2', 'excess') for t in ('old', 'new')}
trap = {h: 1e-5 / M.occ(1e-5, M.rand(.01), (0, mean['E1', 'new'], R[h, 'new']['E2']))[0] for h in HOSTS}
print('meV, old -> new     E1 (one Na)        E2 (pair)          extra binding of a pair')
for h in HOSTS: print(f'{h}            ' + '   '.join(f"{R[h, 'old'][k]:7.1f} -> {R[h, 'new'][k]:7.1f}" for k in ('E1', 'E2', 'excess')))
print('mean           ' + '   '.join(f"{mean[k, 'old']:7.1f} -> {mean[k, 'new']:7.1f}" for k in ('E1', 'E2', 'excess')))
v = [R[h, 'new']['E1'] for h in HOSTS]; e = stats.t.ppf(.975, 3) * np.std(v, ddof=1) / 2; print(f'new E1: 95 % interval {np.mean(v) - e:.1f} to {np.mean(v) + e:.1f}')
v = [R[h, 'new']['excess'] for h in HOSTS]; e = stats.t.ppf(.975, 3) * np.std(v, ddof=1) / 2; print(f'new extra binding: 95 % interval {np.mean(v) - e:.1f} to {np.mean(v) + e:.1f}')
rel = {h: R[h, 'new']['E2'] / R[h, 'old']['E2'] - 1 for h in HOSTS}; print('E2 changes by ' + ', '.join(f'{h} {100 * x:.0f} %' for h, x in rel.items()))
print('trapping factor of the site model: ' + ', '.join(f'{h} {x:.1f}' for h, x in trap.items()))


def check(name, got, quoted, tol=.06):
    assert np.all(abs(np.atleast_1d(got) - np.atleast_1d(quoted)) <= tol), (name, got, quoted); print('ok ', name)


print('\nrules fixed on 27 December, before the runs')
check('E1 new per host', [R[h, 'new']['E1'] for h in HOSTS], (-44.4, -61.4, -79.1, -40.8)); check('E2 new per host', [R[h, 'new']['E2'] for h in HOSTS], (-271.0, -267.0, -313.4, -111.7))
check('extra binding of a pair, new', [R[h, 'new']['excess'] for h in HOSTS], (-182.3, -144.2, -155.2, -30.0)); check('means of E1, old and new', [mean['E1', t] for t in ('old', 'new')], (-129.4, -56.4))
assert abs(mean['E1', 'new'] - mean['E1', 'old']) > 33 and all(abs(rel[h]) > .25 for h in ('m02', 'm12', 'm16')); print('ok  rule 3: E1 moves by more than 33 meV and E2 by more than 25 %, so the old threshold does not stay')
assert sum(x < 10 for x in trap.values()) >= 2; print('ok  rule 3: the trapping factor is below 10 in two or more hosts, so the threshold is withdrawn, not renewed')
assert mean['E1', 'new'] < -25.7 and sum(R[h, 'new']['E1'] < 0 for h in HOSTS) >= 3; print('ok  rule 4: "Na attracts the vacancy" stays')
rows = [['host', 'quantity', 'old_meV', 'new_meV']] + [[h, k, f"{R[h, 'old'][k]:.1f}", f"{R[h, 'new'][k]:.1f}"] for h in HOSTS for k in ('E1', 'E2', 'excess', 'pair', 'singles')]; path = f'{HERE}/na_better_geometry.csv'
if '--write' in sys.argv:
    with open(path, 'w', newline='') as f: csv.writer(f, lineterminator='\n').writerows(rows)
assert list(csv.reader(open(path))) == rows, 'na_better_geometry.csv differs'; print('ok  na_better_geometry.csv agrees with the outputs')
print('all Na values at the improved geometries reproduced')
