#!/usr/bin/env python3
"""Reads the strained defect cells by the rules of defect-strain/PRESPEC.md (written before any of its DFT results existed).
analyse_strain.py <na-site-check/scripts> <inputs.json> <out.json> <folder with pw.x outputs> [more folders]
Folders: archived s2 outputs (m26 host, V_I) and defect-strain/outputs. PBE, and PBE + D3(BJ) at the same geometry."""
import sys, os, re, json
import numpy as np
sys.path.insert(0, sys.argv[1]); import analyse_nasite as A, s49_d3 as S
DN = {-1: 39.6, 1: -45.3}; BARRIER = {'PBE': 39.6, 'PBE+D3': 37.0}       # DFT barrier change for 1 % compression, barrier-strain-dft
SUM = {'F': (lambda e: e['V'] + e['I'] - 2 * e['h'], 2, ('V', 'I')), 'A': (lambda e: e['V'] + e['VA'] - 2 * e['h'], 2, ('V', 'VA')), 'P': (lambda e: 2 * e['V'] + e['VPb'] - 3 * e['h'], 3, ('V', 'VPb'))}


def cells(m):
    z = {'h': 's2_m26_host', 'V': 's2_m26_VB124', 'I': 's8_m26_z_Ii175', 'VA': 's8_m26_z_VA', 'VPb': 's8_m26_z_VPb'} if m == 'm26' else {k: 's8_m02c_z_' + n for k, n in NAMES.items()}
    return {-1: {k: 's8_%s_c1_%s' % (m, n) for k, n in NAMES.items()}, 0: z, 1: {k: 's8_%s_e1_%s' % (m, n) for k, n in NAMES.items()}}


NAMES = {'h': 'host', 'V': 'V127', 'I': 'Ii175', 'VA': 'VA', 'VPb': 'VPb'}


def read(E, flags, barrier):
    """g (meV per vacancy per 1 % compression), curvature and net effect N for each host and reaction."""
    out = {}
    for m in ('m26', 'm02c'):
        C = cells(m)
        if any(n not in E for s in C.values() for n in s.values()): print(m, 'missing', [n for s in C.values() for n in s.values() if n not in E]); continue
        for r, (f, k, use) in SUM.items():
            x = {s: 1e3 * f({q: E[n] for q, n in C[s].items()}) for s in C}; s = (x[-1] - x[1]) / 2; c = x[-1] + x[1] - 2 * x[0]
            bad = [C[t][u] for t in C for u in use if flags.get(C[t][u])]
            out[m, r] = dict(g=s / k, slope=s, curvature=c, unresolved=bool(abs(c) > 2 * abs(s) and abs(c) > 40), failed_gate=bad, N=barrier + s / k, X_meV={str(t): v for t, v in x.items()})
    return out


def verdict(o):
    hosts = [m for m in ('m26', 'm02c') if any(k[0] == m for k in o)]; ok = lambda m, r: (m, r) in o and not o[m, r]['unresolved'] and not o[m, r]['failed_gate']; g = lambda m, r: o[m, r]['g']; v = []
    comp = [r for r in SUM if all(ok(m, r) and g(m, r) <= -10 for m in hosts)]
    if comp: v.append('COMPETE by ' + ','.join(comp))
    drop = [r for r in ('F', 'A') if all(ok(m, r) and o[m, r]['N'] <= 0 for m in hosts)]
    if drop: v.append('STRAIN DROPPED by ' + ','.join(drop))
    full = all(ok(m, r) for m in hosts for r in SUM)
    if full and all(g(m, r) >= 10 for m in hosts for r in SUM): v.append('REINFORCE')
    if full and all(abs(g(m, r)) < 10 for m in hosts for r in SUM): v.append('NEUTRAL')
    opp = [r for r in SUM if len(hosts) == 2 and all((m, r) in o for m in hosts) and g(hosts[0], r) * g(hosts[1], r) < 0 and min(abs(g(m, r)) for m in hosts) > 10]
    t = '; '.join(v) or 'not settled'
    return t + (' | opposite signs in the two hosts: ' + ','.join(opp) if opp else '') + ('' if len(hosts) == 2 else ' | ONE HOST ONLY')


if __name__ == '__main__':
    flags = {r['cell']: r.get('flag', '').strip() for r in json.load(open(sys.argv[2]))}; E, P = {}, {}
    for root in sys.argv[4:]:
        E.update({k: v for k, v in A.read(root).items() if k not in E})
        for d, _, fs in os.walk(root, followlinks=True):
            for f in fs:
                q = re.match(r'(s\d\w*?_.*?)(\.p\d)?\.out(\.gz)?$', f)
                if q and not f.startswith('._'): P.setdefault(q.group(1), os.path.join(d, f))
    want = sorted({n for m in ('m26', 'm02c') for s in cells(m).values() for n in s.values() if n in E}); D = {n: S.one((n, P[n]))[1] for n in want}; res = {}
    for fn, e in (('PBE', {n: E[n] for n in want}), ('PBE+D3', {n: E[n] + D[n] for n in want})):
        o = read(e, flags, BARRIER[fn]); print('\n' + fn)
        for (m, r), a in o.items(): print('  %-5s %s  g %+6.1f  N %+6.1f  curvature %+6.1f  %s %s' % (m, r, a['g'], a['N'], a['curvature'], 'UNRESOLVED' if a['unresolved'] else '', 'gate failed: %s' % a['failed_gate'] if a['failed_gate'] else ''))
        v = verdict(o); print('  RULES:', v); res[fn] = dict(verdict=v, readings={'%s %s' % k: a for k, a in o.items()})
    json.dump(res, open(sys.argv[3], 'w'), indent=1)
