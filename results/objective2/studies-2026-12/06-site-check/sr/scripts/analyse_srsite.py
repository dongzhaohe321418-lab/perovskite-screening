#!/usr/bin/env python3
"""Read-out of the Sr site check (tranche 8). Rules: sr/PRESPEC_SR.md.  analyse_srsite.py <folder with all outputs> [--json f]
Same model as analyse_nasite.py; Sr brings mu(SrI2)."""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, analyse_nasite as A
kT = A.KB * 400
D = {k: v for k, v in A.D.items() if 'Na' not in k}
D.update({'Sr_Pb': (0, 1, dict(Sr=1, Pb=-1)), 'Sr_i': (2, 3, dict(Sr=1)), 'Sr_FA': (1, .95, dict(Sr=1, FA=-1)), 'Sr_Cs': (1, .05, dict(Sr=1, Cs=-1)), 'SrFA-V_FA': (0, 6 * .95 ** 2, dict(Sr=1, FA=-2))})
VAL = dict(Sr=2, Pb=2, FA=1, Cs=1); SALT = dict(Sr='SrI2', Pb='PbI2', FA='FAI', Cs='CsI')


def solve(X, mu, c0, eps=10., shift=None):
    shift = shift or {}; ic = -A.KE * A.XI / (2 * eps); g = {}
    for d, x in X.items():
        q, s, dn = D[d]; assert dn.get('I', 0) - sum(VAL[e] * n for e, n in dn.items() if e != 'I') == -q, d
        g[d] = (x + shift.get(d, 0) + q * q * ic - sum(n * mu[SALT[e]] for e, n in dn.items() if e not in ('I', 'Sr')), q, s, dn.get('Sr', 0))
    P0 = -(g['V_I'][0] - g['V_FA'][0]) / 2
    def conc(p, m): return {d: s * math.exp(min(60., -(f + q * p - n * m) / kT)) for d, (f, q, s, n) in g.items()}
    def eq(m):
        lo, hi = P0 - 8, P0 + 8
        for _ in range(80):
            p = (lo + hi) / 2; c = conc(p, m); lo, hi = (p, hi) if sum(g[d][1] * c[d] for d in c) > 0 else (lo, p)
        c = conc((lo + hi) / 2, m); return sum(g[d][3] * c[d] for d in c), c
    m = mu['SrI2']; sat, c = eq(m)
    if sat > c0:
        lo, hi = m - 4, m
        for _ in range(60):
            m = (lo + hi) / 2; lo, hi = (m, hi) if eq(m)[0] < c0 else (lo, m)
        _, c = eq(m)
    n = sum(g[d][3] * c[d] for d in c); return dict(Pb=c['Sr_Pb'] / n, i=c['Sr_i'] / n, A=(c['Sr_FA'] + c['Sr_Cs'] + c['SrFA-V_FA']) / n, saturation=sat, conc=c)


def srpb(E, m): return [E[k] - E['s2_%s_host' % m] for k in ('s2_%s_Sr%do0_novac' % (m, j) for j in (124, 136, 76, 172)) if k in E]


def pots(E, d, w): mu = A.potentials(E, d, w); mu['SrI2'] = E['s8_bulk_SrI2_' + w] / 8; return mu


def report(E):
    T = A.table(E); h = E['s2_m02_host']; r = {'reaction_eV': {}, 'scan': []}
    X = {k: float(np.mean(T[k])) for k in ('V_I', 'I_i', 'V_Cs', 'V_FA', 'V_Pb')}; g = lambda k: E['s8_m02_' + k] - h
    X.update(Sr_Pb=float(np.mean(srpb(E, 'm02'))), Sr_i=min(g(k) for k in ('Sria', 'Srib')), Sr_FA=g('SrFA'), Sr_Cs=g('SrCs')); X['SrFA-V_FA'] = g('SrFA_VFA')
    for w in ('vcr', 'exp'):
        mu = pots(E, 0, w); r['dH_%s_eV' % w] = {m: [x + mu['PbI2'] - mu['SrI2'] for x in srpb(E, m)] for m in ('m02', 'm12', 'm16', 'm26')}
        print(w, 'SrI2 + Pb -> Sr_Pb + PbI2, eV per site:', {m: [round(x, 3) for x in v] for m, v in r['dH_%s_eV' % w].items()})
    mu = pots(E, 0, 'vcr')
    for m in ('m02', 'm12', 'm16', 'm26'):
        hh = E['s2_%s_host' % m]; s = np.mean(srpb(E, m)); v = np.mean(A.table(E, m)['V_I']); i = E.get('s8_%s_Sria' % m); a = E.get('s8_%s_SrFA' % m)
        r['reaction_eV'][m] = dict(to_i=i and i - hh - s - 2 * v - mu['PbI2'], to_FA=a and a - hh + mu['FAI'] - s - v - mu['PbI2']); print(m, r['reaction_eV'][m])
    O = ('Sr_i', 'Sr_FA', 'Sr_Cs', 'SrFA-V_FA')
    for w in ('vcr', 'exp'):
        for name, sh, eps in (('central', {}, 10), ('others -0.15', {k: -.15 for k in O}, 10), ('Sr_Pb -0.15', {'Sr_Pb': -.15}, 10), ('eps 5', {}, 5), ('eps 25', {}, 25)):
            for c in (.002, .01, .05):
                row = [solve(X, pots(E, d, w), c, eps, sh) for d in np.arange(-.4, .001, .05)]; r['scan'] += [dict(bulk=w, case=name, cSr=c, d=round(-.4 + .05 * k, 2), **s) for k, s in enumerate(row)]
                if w == 'vcr': print('%-13s Sr %.1f%% Pb/i/A %% d=-0.4..0:' % (name, 100 * c), ' '.join('%.0f/%.0f/%.0f' % tuple(100 * s[k] for k in ('Pb', 'i', 'A')) for s in row), '| saturation d=-0.2, 0: %.1e %.1e' % (row[4]['saturation'], row[8]['saturation']))
    return r


# SrI2 (exp lattice) was stopped by its time limit after 18 BFGS steps: last step 2.3e-6 Ry, total force 6.1e-4 Ry/bohr. Energy of that step.
# SrI2 at the PBE lattice was not run. Its gain is estimated as c P^2 V from the residual pressure (10.35 kbar, 834 bohr^3 per SrI2), with
# c = 4.5, 3.9 and 4.4e-4 meV/(kbar^2 bohr^3) measured on NaI, CsI and PbI2 of the Na set: 38 +- 3 meV per SrI2.
SRI2_EXP_RY, SRI2_GAIN = -1098.20209869, 0.038


def read_sr(root):
    E = A.read(root); E.setdefault('s8_bulk_SrI2_exp', SRI2_EXP_RY * A.RY); E.setdefault('s8_bulk_SrI2_vcr', E['s8_bulk_SrI2_exp'] - 8 * SRI2_GAIN); return E


if __name__ == '__main__':
    r = report(read_sr(sys.argv[1]))
    if '--json' in sys.argv: json.dump(r, open(sys.argv[sys.argv.index('--json') + 1], 'w'), indent=1, default=float)
