#!/usr/bin/env python3
"""Read the pair test against PRESPEC.md.
  analyse_pairs.py <folder with the pw.x outputs of b4, b6, b8 and this batch> <c3b raw folder (gzipped archived outputs)>
Outputs are searched for by name below the first folder. A cell without exactly one final energy and JOB DONE stops the script.
"""
import sys, os, re, gzip, json
import numpy as np
from scipy.stats import t as tdist
RY = 13605.693122994
top, raw = sys.argv[1:3]
idx = {f[:-4]: os.path.join(d, f) for d, _, fs in os.walk(top) for f in fs if f.endswith('.out') and not f.startswith('._')}


def E(n):
    t = open(idx[n], errors='replace').read() if n in idx else gzip.open(os.path.join(raw, n + '.out.gz'), 'rt').read()
    e = re.findall(r'^!\s+total energy\s+=\s+(-?\d+\.\d+)', t, re.M)
    assert len(e) == 1 and 'JOB DONE' in t and 'convergence NOT achieved' not in t, n
    return float(e[0]) * RY


def host(m):
    p = 's3' if m == 'm02' else 's6'; H = E('s2_%s_host' % m); VU = E('%s_%s_V127u' % (p, m)); out = {}
    for el in ('Na', 'Sr', 'Bi'):
        one = (lambda j, v: E('s2_%s_Sr%do0_%s' % (m, j, 'vac' if v else 'novac'))) if el == 'Sr' else (lambda j, v: E('s3_%s_%sPb%d%s' % (m, el, j, '_V127' if v else '')))
        pair = '%s_%s_%s2Pb124_136' % (p, m, el)
        if pair not in idx or pair + '_V127' not in idx:
            continue
        D2, T = E(pair), E(pair + '_V127')
        b = {j: one(j, 1) - one(j, 0) - E('s2_%s_VB%d' % (m, j)) + H for j in (124, 136, 76, 172)}
        far = (b[76] + b[172]) / 2; b2 = T - D2 - VU + H
        out[el] = dict(Eb2=b2, sum_singles=b[124] + b[136], excess=b2 - b[124] - b[136], E1=(b[124] + b[136]) / 2 - far, E2=b2 - 2 * far,
                       Eadd=np.mean([T + H - one(i, 1) - one(j, 0) for i, j in ((124, 136), (136, 124))]),
                       Edd=D2 + H - one(124, 0) - one(136, 0))
    return out


def ci(x):
    x = np.array(x); h = tdist.ppf(.975, len(x) - 1) * x.std(ddof=1) / len(x) ** .5 if len(x) > 1 else float('nan')
    return x.mean(), x.mean() - h, x.mean() + h


R = {}
for m in ('m02', 'm12', 'm16', 'm26'):
    if m == 'm02' or 's6_%s_V127u' % m in idx:
        R[m] = host(m)
for m, o in R.items():
    for el, v in o.items():
        print(m, el, ' '.join('%s %+.1f' % (k, x) for k, x in v.items()))
new = [m for m in R if m != 'm02' and 'Na' in R[m]]
if len(new) == 3:
    g = lambda k, el='Na', ms=new: [R[m][el][k] for m in ms]
    for k in ('excess', 'E2', 'Eadd'):
        print('Na', k, 'new hosts: mean %.1f, 95 %% interval %.1f to %.1f' % ci(g(k)), '| all four: %.1f, %.1f to %.1f' % ci(g(k, ms=list(R))))
    print('Rule 1 replicated:', all(x < 0 for x in g('excess')))
    print('Rule 2 E2 below -380 in all:', all(x < -380 for x in g('E2')), '; pair claim withdrawn:', any(R[m]['Na']['E2'] >= 2 * R[m]['Na']['E1'] for m in new))
    e = g('Eadd'); print('Rule 3:', 'ordering must be stated' if max(e) < -200 else 'no statement' if max(e) > -100 else 'host-dependent')
    if all('Sr' in R[m] for m in new): print('Rule 4 Sr control within 50:', {m: abs(R[m]['Sr']['excess']) <= 50 for m in new})
json.dump(R, open('pair_readings.json', 'w'), indent=1)
