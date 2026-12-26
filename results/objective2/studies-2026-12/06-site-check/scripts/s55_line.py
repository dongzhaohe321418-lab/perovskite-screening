"""Energy along the line from the first geometry to the force-corrected one: cubic through both DFT energies and both DFT slopes. Gives a lower bound on the gain."""
import sys, os, re, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, s42_delta as DL, s49_d3 as S, analyse_nasite as A, s3lib as L
E = A.read('/home/user/w/data'); P = {}
for d, _, fs in os.walk('/home/user/w/data', followlinks=True):
    for f in fs:
        m = re.match(r'(s\d\w*?_.*?)(\.p\d)?\.out(\.gz)?$', f)
        if m and not f.startswith('._'): P.setdefault(m.group(1), os.path.join(d, f))
import gzip
rd = lambda p: gzip.open(p, 'rt').read() if p.endswith('.gz') else open(p).read()
for n in sorted(x for x in E if x.startswith('s9_')):
    c = json.load(open('cells/%s/%s/corr.json' % ('T9' if os.path.exists('cells/T9/' + n) else 'T10', n))); a, b = S.last_geom(rd(P[c['source']])), S.last_geom(rd(P[n])); u = L.mic(b.positions - a.positions, a.cell.array)
    F0, F1 = DL.dft_forces(P[c['source']], len(a)), DL.dft_forces(P[n], len(b)); g0, g1 = -(F0 * u).sum(), -(F1 * u).sum(); dE = E[n] - E[c['source']]
    t = np.linspace(0, 1.5, 1501); h = g0 * t + (3 * dE - 2 * g0 - g1) * t ** 2 + (g0 + g1 - 2 * dE) * t ** 3; i = int(np.argmin(h[:1001])); w = np.linalg.norm(u, axis=1); k = np.argsort(-w)[:4]; q = np.argsort(-np.linalg.norm(F1, axis=1))[:3]
    print('%-18s dE %+4.0f slope0 %+5.0f slope1 %+5.0f meV | min on line %+4.0f at t=%.2f | moved most' % (n, 1000 * dE, 1000 * g0, 1000 * g1, 1000 * h[i], t[i]), [(a.symbols[j] + str(j), round(float(w[j]), 2)) for j in k], 'forces', [(a.symbols[j] + str(j), round(float(np.linalg.norm(F1[j])), 2)) for j in q])
