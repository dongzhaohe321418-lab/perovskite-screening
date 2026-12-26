#!/usr/bin/env python3
"""Read the nine-dopant set against PRESPEC.md.
  analyse_matrix_host.py <member> <folder with pw.x outputs, searched recursively> <c3b raw folder> [inputs.json]
Without inputs.json every quartet with outputs is used (control run on m02: member m02, outputs of batches 9 and 10).
"""
import sys, os, re, gzip, json
import numpy as np
RY = 13605.693122994; RYB = 13.605693122994 / 0.529177210903
m, top, raw = sys.argv[1:4]; meta = json.load(open(sys.argv[4])) if len(sys.argv) > 4 else None
Q = {'K': -1, 'Tl': -1, 'Ag': -1, 'Ca': 0, 'Ba': 0, 'Sn': 0, 'Y': 1, 'Sb': 1, 'La': 1}
NEL = {'K': 9, 'Tl': 13, 'Ag': 11, 'Ca': 10, 'Ba': 10, 'Sn': 14, 'Y': 11, 'Sb': 5, 'La': 11, 'In': 13}
M02 = dict(K=-106.65, Tl=-147.49, Ag=-292.94, Ca=51.96, Ba=194.84, Sn=-57.02, Y=269.88, Sb=145.49, La=444.28, Na=-138.14, Sr=155.03, Bi=233.34)
M02_136 = dict(Y=262.28, La=432.06)      # same three sites, where Pb124 failed the geometry gates (PRESPEC.md, amendment)
M26 = dict(Na=-101.46, Sr=166.47, Bi=162.88); RES = 30.
idx = {f[:-4]: os.path.join(d, f) for d, _, fs in os.walk(top) for f in fs if f.endswith('.out') and not f.startswith('._')}
pre = 's3' if m == 'm02' else 's7'


def read(n):
    t = open(idx[n], errors='replace').read() if n in idx else gzip.open(os.path.join(raw, n + '.out.gz'), 'rt').read()
    e = re.findall(r'^!\s+total energy\s+=\s+(-?\d+\.\d+)', t, re.M)
    assert len(e) == 1 and 'JOB DONE' in t and 'convergence NOT achieved' not in t, n
    return float(e[0]) * RY, t


def iodide_force(t, el):
    """RMS force (eV/A) on the six iodides nearest to the dopant in a dopant-only cell."""
    al = float(re.search(r'lattice parameter \(alat\)\s+=\s+([\d.]+)', t)[1]) * 0.529177210903
    c = np.array([[float(x) for x in r.split()] for r in re.findall(r'a\(\d\) = \(([^)]*)\)', t)[:3]]) * al
    at = re.findall(r'^\s+\d+\s+([A-Z][a-z]?)\s+tau\(\s*\d+\) = \(([^)]*)\)', t, re.M); s = [a for a, _ in at]; p = np.array([[float(x) for x in b.split()] for _, b in at]) * al
    f = np.array([[float(x) for x in r] for r in re.findall(r'^\s+atom\s+\d+ type\s+\d+\s+force =\s+(\S+)\s+(\S+)\s+(\S+)', t, re.M)[:len(s)]]) * RYB
    d = p - p[s.index(el)]; q = d @ np.linalg.inv(c); q -= np.round(q)
    sh = np.array([[i, j, k] for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1)])
    r = np.linalg.norm((q[:, None] + sh) @ c, axis=2).min(1); six = sorted((i for i in range(len(s)) if s[i] == 'I'), key=lambda i: r[i])[:6]
    return float(np.sqrt((f[six] ** 2).sum(1).mean()))


H = read('s2_%s_host' % m)[0]; NH = 1070; out = {}
for el in Q:
    b, fr = {}, {}
    for j in (124, 136, 76, 172):
        n = '%s_%s_%sPb%d' % (pre, m, el, j)
        if n not in idx or n + '_V127' not in idx or (meta and next(q for q in meta['quartets'] if q['el'] == el and q['site'] == j)['fail']):
            continue
        (eD, tD), (eX, tX) = read(n), read(n + '_V127')
        for t, v in ((tD, 0), (tX, 1)):
            ne = float(re.search(r'number of electrons\s+=\s+([\d.]+)', t)[1]); assert ne == NH - 14 + NEL[el] - Q[el] - v * 8, (n, ne)
        b[j] = eX - eD - read('s2_%s_VB%d' % (m, j))[0] + H; fr[j] = iodide_force(tD, el)
    near = [b[j] for j in (124, 136) if j in b]; far = [b[j] for j in (76, 172) if j in b]
    if near and far:
        if 124 not in b and el in M02_136: M02[el] = M02_136[el]
        A = np.mean(near) - np.mean(far); ok = max(fr.values()) <= .25
        st = 'force gate failed' if not ok else 'unresolved' if abs(A) < RES else 'holds' if A * M02[el] > 0 else 'changed'
        out[el] = dict(A=A, m02=M02[el], Eb=b, iodide_rms_force=fr, passes=ok, sign=st)
        print('%-2s %+d A %+7.1f (m02 %+7.1f) %-18s Eb %s  I force %s' % (el, Q[el], A, M02[el], st, {k: round(v, 1) for k, v in b.items()}, {k: round(v, 2) for k, v in fr.items()}))
P = {k: v['A'] for k, v in out.items() if v['passes']}
if m != 'm02' and P:
    ch = [e for e in P if Q[e]]; bad = [e for e in ch if out[e]['sign'] == 'changed']; un = [e for e in ch if out[e]['sign'] == 'unresolved']
    print('Rule 1 charged:', 'charge-sign statement withdrawn: %s' % bad if bad else 'holds' if len(un) <= 1 else 'too many unresolved: %s' % un, '| elements read', ch)
    print('Rule 1 neutral:', {e: out[e]['sign'] for e in P if not Q[e]})
    k = [e for e in P if e != 'Ag']; r = np.sqrt(np.mean([(P[e] - M02[e]) ** 2 for e in k])); print('Rule 2 RMS difference to m02 %.1f meV over %s:' % (r, k), 'values may be quoted' if r <= 60 else 'signs and orders only')
    X = dict(P, **M26); g = {'%s<%s' % (a, c): X[c] - X[a] for a, c in (('Ca', 'Sr'), ('Sr', 'Ba'), ('Y', 'La'), ('Na', 'K')) if a in X and c in X}
    print('Rule 3 gaps', {a: round(c, 1) for a, c in g.items()}, 'size trend kept:', len(g) >= 3 and min(g.values()) > -RES and sum(c >= RES for c in g.values()) >= 3)
json.dump(out, open('matrix_%s_readings.json' % m, 'w'), indent=1)
