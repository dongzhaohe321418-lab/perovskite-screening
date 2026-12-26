#!/usr/bin/env python3
"""Recompute pair_readings.json from files in this repository, and stop if a value differs by more than 0.1 meV.
usage: python check_pairs.py   (standard library only)

Pair cells of m12, m16, m26: outputs/. Pair cells of m02 and all single Na and Bi cells: the QE batches in
../../defect-transport-2026-12/qe/. Host, vacancy and single-Sr cells: DFT energies in mlip_benchmark_cells.csv (their raw outputs are
in a private archive)."""
import csv, gzip, glob, json, os, re, tarfile

HERE = os.path.dirname(os.path.abspath(__file__)); DT = os.path.join(HERE, '../../defect-transport-2026-12'); RY = 13605.693122994
E = {}


def add(name, text):
    e = re.findall(r'^!\s+total energy\s+=\s+(-?\d+\.\d+)', text, re.M)
    if len(e) == 1 and 'JOB DONE' in text and 'convergence NOT achieved' not in text:
        E[name] = float(e[0]) * RY


for p in glob.glob(f'{HERE}/outputs/*.out.gz'):
    add(os.path.basename(p)[:-7], gzip.open(p, 'rt', errors='replace').read())
for b in ('b1', 'b2', 'b4', 'b6', 'b8'):
    with tarfile.open(f'{DT}/qe/{b}.tar.gz') as t:
        for m in t:
            if m.name.endswith('.out'):
                add(os.path.basename(m.name)[:-4], t.extractfile(m).read().decode(errors='replace'))
for r in csv.DictReader(open(f'{DT}/science/mlip-benchmark/mlip_benchmark_cells.csv')):
    for k in (r['work_id'], r['label']):
        E.setdefault(k, float(r['E_dft_Ry']) * RY)

J = json.load(open(f'{HERE}/pair_readings.json')); n = 0
for h, els in J.items():
    p = 's3' if h == 'm02' else 's6'; H = E[f's2_{h}_host']
    for el, want in els.items():
        def one(j, v):
            return E[f"s2_{h}_Sr{j}o0_{'vac' if v else 'novac'}"] if el == 'Sr' else E[f"s3_{h}_{el}Pb{j}{'_V127' if v else ''}"]
        b = {j: one(j, 1) - one(j, 0) - E[f's2_{h}_VB{j}'] + H for j in (124, 136, 76, 172)}; far = (b[76] + b[172]) / 2
        D2, T = E[f'{p}_{h}_{el}2Pb124_136'], E[f'{p}_{h}_{el}2Pb124_136_V127']
        eb2 = T - D2 - E[f'{p}_{h}_V127u'] + H; s = b[124] + b[136]
        got = dict(Eb2=eb2, sum_singles=s, excess=eb2 - s, E1=s / 2 - far, E2=eb2 - 2 * far, Edd=D2 + H - one(124, 0) - one(136, 0),
                   Eadd=sum(T + H - one(i, 1) - one(j, 0) for i, j in ((124, 136), (136, 124))) / 2)
        for k, v in got.items():
            assert abs(v - want[k]) < .1, (h, el, k, v, want[k]); n += 1
        print(h, el, ' '.join(f'{k} {v:+.1f}' for k, v in got.items()))
print(n, 'values reproduced')
