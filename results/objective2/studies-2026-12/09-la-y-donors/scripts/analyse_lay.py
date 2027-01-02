#!/usr/bin/env python3
"""Reads the La/Y set by the rules of la-y-donor/PRESPEC.md (written before any of its DFT results existed).
analyse_lay.py <na-site-check/scripts> <out.json> <folder with pw.x outputs> [more folders]
Folders needed: archived s2/s3 outputs, na-site-check/outputs, la-y-donor/outputs, defect-strain/outputs (V_FA, V_Pb, I_i of m26).
Energies: PBE, and PBE + D3(BJ) at the same geometry. Per Pb: sites Pb 1, I 3, FA 0.95, Cs 0.05, dopant-interstitial pair 6."""
import sys, os, re, gzip, json, math
import numpy as np
sys.path.insert(0, sys.argv[1] if __name__ == '__main__' else os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../06-site-check/scripts')); import analyse_nasite as A, s49_d3 as S
KT = A.KB * 400.; IC = -A.KE * A.XI / 2.          # image term q^2 IC / eps
SITES = (124, 136, 76, 172); LOW = {('m26', 'La'): .028, ('m26', 'Y'): .025}
#        q, sites per Pb, change in atoms
DEF = {'V_I': (1, 3, dict(I=-1)), 'I_i': (-1, 3, dict(I=1)), 'V_FA': (-1, .95, dict(FA=-1)), 'V_Cs': (-1, .05, dict(Cs=-1)), 'V_Pb': (-2, 1, dict(Pb=-1)),
       'M_Pb': (1, 1, dict(M=1, Pb=-1)), 'M_Pb-I_i': (0, 6, dict(M=1, Pb=-1, I=1))}


def boltz(v): v = np.array(v); return float(v.min() - KT * math.log(np.mean(np.exp(-(v - v.min()) / KT))))


def defects(E, m, el, skip124=False, low124=False):
    """X = E[cell] - E[host] for host m, dopant el."""
    h = E['s2_%s_host' % m]; g = lambda L: [E[x] - h for x in L if x in E]
    X = {'V_I': np.mean(g(['s2_%s_VX%d' % (m, j) for j in (53, 90, 175, 222, 126, 138)]))}
    if m == 'm02':
        X['V_I'] = (X['V_I'] + g(['s3_m02_V175'])[0]) / 2          # two sites: I127 (six cells), I175
        X.update({'I_i': np.mean(g(['s3_m02_Ii49', 's3_m02_Ii175', 's3_m02_Ii222'])), 'V_FA': g(['s7_m02_VFA'])[0], 'V_Cs': g(['s7_m02_VCs'])[0], 'V_Pb': g(['s7_m02_VPb124'])[0]})
    else: X.update({'I_i': g(['s8_m26_z_Ii175'])[0], 'V_FA': g(['s8_m26_z_VA'])[0], 'V_Pb': g(['s8_m26_z_VPb'])[0]})      # no V_Cs cell in m26
    pre = 's3' if m == 'm02' else 's7'; L = {j: E['%s_%s_%sPb%d' % (pre, m, el, j)] - h for j in SITES}
    if skip124: L.pop(124)
    if low124: L[124] -= LOW.get((m, el), 0)
    X['M_Pb'] = boltz(list(L.values()))
    bind = E['s9_m02_%sPb124_Ii49' % el] - E['s3_m02_%sPb124' % el] - E['s3_m02_Ii49'] + E['s2_m02_host']
    X['M_Pb-I_i'] = X['M_Pb'] + X['I_i'] + bind
    return {k: float(v) for k, v in X.items()}, L, bind


def potentials(E, m, el, d, w):      # the LaI3 and YI3 cells hold two formula units, PbI2 and CsI one
    mu = dict(Pb=E['s7_bulk_PbI2_' + w] + d, Cs=E['s7_bulk_CsI_' + w], M=E['s9_bulk_%sI3_%s' % (el, w)] / 2); mu['FA'] = (E['s2_%s_host' % m] - mu['Cs'] - 20 * mu['Pb']) / 19; return mu


VAL = dict(M=3, Pb=2, FA=1, Cs=1)


def solve(X, mu, cM, eps=10.):
    """Contents per Pb at dopant content cM (or the solubility). phi = E_F + mu(I). cM = 0: undoped."""
    g = {}
    for d, x in X.items():
        q, s, dn = DEF[d]; assert dn.get('I', 0) - sum(VAL[k] * n for k, n in dn.items() if k != 'I') == -q, d
        if cM or 'M' not in dn: g[d] = (x + q * q * IC / eps - sum(n * mu[k] for k, n in dn.items() if k != 'I'), q, s, dn.get('M', 0))
    def conc(p, dm): return {d: s * math.exp(min(60., max(-600., -(f + q * p - n * dm) / KT))) for d, (f, q, s, n) in g.items()}
    c0 = -(g['V_I'][0] - g['I_i'][0]) / 2
    def neutral(dm):
        lo, hi = c0 - 8, c0 + 8
        for _ in range(80):
            p = (lo + hi) / 2; c = conc(p, dm); lo, hi = (p, hi) if sum(g[k][1] * c[k] for k in c) > 0 else (lo, p)
        return conc((lo + hi) / 2, dm)
    tot = lambda c: sum(g[k][3] * c[k] for k in c)
    c = neutral(0.); sol = tot(c)
    if cM and sol > cM:
        lo, hi = -6., 0.
        for _ in range(60):
            dm = (lo + hi) / 2; lo, hi = (lo, dm) if tot(neutral(dm)) > cM else (dm, hi)
        c = neutral((lo + hi) / 2)
    return c, sol


def read_one(X, mu, eps=10., cap=.001):
    c0, _ = solve(X, mu, 0, eps); c, sol = solve(X, mu, cap, eps); mob = lambda q: q['V_I'] + q['I_i']
    return dict(c_max=sol, R=c0['V_I'] / c['V_I'], M=mob(c) / mob(c0), V0=c0['V_I'], I0=c0['I_i'], conc=c)


def at_measured(E, m, el, target, d=-.1, w='vcr'):
    """R and M when E(V_I) is shifted until the undoped vacancy content equals the target (PRESPEC.md, validity of the undoped number)."""
    X, _, _ = defects(E, m, el); mu = potentials(E, m, el, d, w); lo, hi = -4., 4.
    for _ in range(60):
        s = (lo + hi) / 2; lo, hi = (s, hi) if solve(dict(X, V_I=X['V_I'] + s), mu, 0)[0]['V_I'] > target else (lo, s)
    return dict(shift_eV=s, **{k: v for k, v in read_one(dict(X, V_I=X['V_I'] + s), mu).items() if k in ('c_max', 'R', 'M', 'V0')})


W = np.round(np.arange(-.2, .001, .02), 3)


def verdict(E, m, el, w='vcr', eps=10., shift=None, **kw):
    X, L, bind = defects(E, m, el, **kw); shift = shift or {}
    for k, v in shift.items():
        X[k] += v
        if k in ('M_Pb', 'I_i'): X['M_Pb-I_i'] += v
    r = [read_one(X, potentials(E, m, el, d, w), eps) for d in W]
    go = np.mean([a['c_max'] >= 1e-3 and a['R'] >= 10 and a['M'] <= .5 for a in r]) >= .5
    drop = all(a['M'] > 1 for a in r) or all(a['c_max'] < 1e-4 for a in r)
    return ('go on' if go else 'drop' if drop else 'not settled'), r, X, L, bind


if __name__ == '__main__':
    roots = sys.argv[3:]; E = {}
    for p in roots: E.update({k: v for k, v in A.read(p).items() if k not in E})
    for v in ('vcr', 'exp'):      # Amendment 4: single points stand in for the unfinished LaI3 relaxations
        if 's9_bulk_LaI3_%ssp' % v in E: E.setdefault('s9_bulk_LaI3_' + v, E['s9_bulk_LaI3_%ssp' % v])
    P = {}
    for root in roots:
        for d, _, fs in os.walk(root, followlinks=True):
            for f in fs:
                q = re.match(r'(s\d\w*?_.*?)(\.p\d)?\.out(\.gz)?$', f)
                if q and not f.startswith('._') and q.group(1) in E: P.setdefault(q.group(1), os.path.join(d, f))
    for v in ('vcr', 'exp'):
        if 's9_bulk_LaI3_%ssp' % v in P: P['s9_bulk_LaI3_' + v] = P['s9_bulk_LaI3_%ssp' % v]      # D3 at the same geometry as the energy
    want = [k for k in P if re.match(r's2_(m02|m26)_(host|VX(53|90|175|222|126|138))$|s3_m02_(V175|Ii49|Ii175|Ii222|(La|Y)Pb\d+)$|s7_m02_V(FA|Cs|Pb124)$|s8_m26_z_|s7_bulk_(PbI2|CsI)|s7_m26_(La|Y)Pb\d+$|s9_', k)]
    D = dict(S.one((k, P[k]))[:2] for k in want); out = {}
    for fn, e in (('PBE', E), ('PBE+D3', {k: E[k] + D[k] for k in D})):
        for el in ('La', 'Y'):
            vs = {}
            for m in ('m02', 'm26'):
                v, r, X, L, b = verdict(e, m, el); alt = {}
                for nm, kw in dict(Ii_down=dict(shift={'I_i': -.2}), M_up=dict(shift={'M_Pb': .2}), VPb_down=dict(shift={'V_Pb': -.2}), VPb_up=dict(shift={'V_Pb': .2}), exp_lattice=dict(w='exp'), eps5=dict(eps=5.), eps25=dict(eps=25.)).items(): alt[nm] = verdict(e, m, el, **kw)[0]
                if m == 'm26': alt.update(no124=verdict(e, m, el, skip124=True)[0], low124=verdict(e, m, el, low124=True)[0])
                final = v
                if v == 'go on' and 'drop' in (alt['Ii_down'], alt['M_up']): final = 'not settled'
                if any(alt[k] != v for k in ('VPb_down', 'VPb_up', 'no124', 'low124') if k in alt): final = 'not settled'
                vs[m] = final; i = [0, len(W) // 2, -1]
                print('\n%s %s %s: central %s -> %s | pair binding %.3f eV | site spread %.0f meV' % (fn, el, m, v, final, b, 1e3 * (max(L.values()) - min(L.values())))); print('  variants', alt)
                for k in i: a = r[k]; print('  d=%+.2f c_max %.1e R %.2g M %.2g undoped V_I %.1e I_i %.1e | doped %s' % (W[k], a['c_max'], a['R'], a['M'], a['V0'], a['I0'], {q: '%.1e' % z for q, z in a['conc'].items()}))
                cal = {str(t): at_measured(e, m, el, t) for t in (4.9e-5, 1.1e-3)}; print('  undoped number set to the measured range (d=-0.1):', {t: 'c_max %.1e R %.2g M %.2g' % (z['c_max'], z['R'], z['M']) for t, z in cal.items()})
                out['%s %s %s' % (fn, el, m)] = dict(central=v, final=final, variants=alt, X=X, sites=L, bind=b, at_measured=cal, window=[dict(d=float(d), **a) for d, a in zip(W, r)])
            print('RULE 4 %s %s: %s' % (fn, el, vs['m02'] if vs['m02'] == vs['m26'] else 'depends on the host %s' % vs))
    json.dump(out, open(sys.argv[2], 'w'), indent=1)
