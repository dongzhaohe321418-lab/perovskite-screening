#!/usr/bin/env python3
"""Read-out of the Na site check (tranche 7). Rules: PRESPEC.md.
  analyse_nasite.py <folder with all *.out / *.out.gz, searched recursively> [--json out.json]
Defect energies: X(D) = E[cell] - E[host] (raw, meV-exact), then formation energies with mu(PbI2) = bulk + d, mu(CsI) = bulk,
mu(FAI) from the host, mu(NaI) from the Na content (<= bulk), the Fermi level from charge neutrality. Every charged term uses only
mu(I) + E_F =: phi, so neither the iodine potential nor the valence-band edge is needed (free carriers are left out).
"""
import sys, os, re, gzip, json, math, itertools
import numpy as np
RY = 13.605693122994; KB = 8.617333262e-5; KE = 14.3996454784936
CELL = np.array([[-12.957396986651146, 6.351727325886291, 13.017959588757243], [13.11604327292129, 6.668741413988977, 13.017959588757243], [13.195366416056363, 13.17897578392661, -6.508979794378622]])


def madelung(cell):
    """xi = lim psi(r) - 1/r of the periodic point charge with background (negative)."""
    V = abs(np.linalg.det(cell)); rec = 2 * np.pi * np.linalg.inv(cell).T; eta = math.sqrt(math.pi) / V ** (1 / 3); s = -2 * eta / math.sqrt(math.pi) - math.pi / (eta ** 2 * V)
    for n in itertools.product(range(-4, 5), repeat=3):
        if n == (0, 0, 0): continue
        R = np.linalg.norm(np.array(n) @ cell); s += math.erfc(eta * R) / R
        G = np.array(n) @ rec; G2 = G @ G; s += 4 * math.pi / V * math.exp(-G2 / (4 * eta ** 2)) / G2
    return s


XI = madelung(CELL)


def read(root):
    out = {}
    for d, _, fs in os.walk(root, followlinks=True):
        for f in fs:
            m = re.match(r'(s\d\w*?_.*?)(\.p\d)?\.out(\.gz)?$', f)
            if not m or f.startswith('._'): continue
            p = os.path.join(d, f); t = gzip.open(p, 'rt', errors='replace').read() if f.endswith('.gz') else open(p, errors='replace').read()
            e = re.findall(r'^!\s+total energy\s+=\s+(-?\d+\.\d+)\s+Ry', t, re.M)
            if e and 'JOB DONE' in t and 'convergence NOT achieved' not in t: out.setdefault(m.group(1), float(e[-1]) * RY)
    return out


def ebar(E, m, labs): return [E[l] - E['s2_%s_host' % m] for l in labs if l in E]


def vsites(E, m):
    """V_I energies per SITE. All VX cells hold the vacancy at I127 (the label is the dopant whose free region is matched), so they are one site; I175 exists in m02 only."""
    v = [float(np.mean(ebar(E, m, ['s2_%s_VX%d' % (m, j) for j in (53, 90, 175, 126, 138)])))]
    return v + (ebar(E, m, ['s3_m02_V175']) if m == 'm02' else [])


def table(E, m='m02'):
    """X = E[cell] - E[host] (eV) of every defect, list over the computed sites."""
    T = {'Na_Pb': ebar(E, m, ['s3_%s_NaPb%d' % (m, j) for j in (124, 136, 76, 172)]),
         'V_I': vsites(E, m),
         'Na_i': ebar(E, m, (['s7_m02_NaiW10', 's7_m02_NaiW05', 's3_m02_Nai'] if m == 'm02' else ['s7_%s_Nainear' % m, 's7_%s_Naifar' % m]))}
    if m == 'm02':
        T.update({'I_i': ebar(E, m, ['s3_m02_Ii49', 's3_m02_Ii175', 's3_m02_Ii222']), 'V_Cs': ebar(E, m, ['s7_m02_VCs']), 'V_FA': ebar(E, m, ['s7_m02_VFA']),
                  'V_Pb': ebar(E, m, ['s7_m02_VPb124']), 'Na_Cs': ebar(E, m, ['s7_m02_NaCs']), 'Na_FA': ebar(E, m, ['s7_m02_NaFA']), 'pair_NaPb_Nai': ebar(E, m, ['s7_m02_NaPb124_Nai13'])})
    return T


#       charge, sites per Pb, n_Na, change in (Na, Pb, FA, Cs, I) atoms
D = {'Na_Pb': (-1, 1, dict(Na=1, Pb=-1)), 'Na_i': (1, 3, dict(Na=1)), 'Na_FA': (0, .95, dict(Na=1, FA=-1)), 'Na_Cs': (0, .05, dict(Na=1, Cs=-1)),
     'V_I': (1, 3, dict(I=-1)), 'I_i': (-1, 3, dict(I=1)), 'V_FA': (-1, .95, dict(FA=-1)), 'V_Cs': (-1, .05, dict(Cs=-1)), 'V_Pb': (-2, 1, dict(Pb=-1)),
     'NaPb-V_I': (0, 6, dict(Na=1, Pb=-1, I=-1)), 'NaPb-Na_i': (0, 12, dict(Na=2, Pb=-1))}


def solve(X, mu, cNa, T=400., eps=10., shift=None):
    """X: raw defect energies. mu: PbI2, CsI, FAI, NaI(bulk). phi = E_F + mu(I) gauge: mu(M) = mu(MI_n) - n mu(I), q E_F -> all terms in phi."""
    kT = KB * T; shift = shift or {}; ic = -KE * XI / (2 * eps)              # + q^2 ic: image correction (isolated minus periodic)
    g = {}
    for d, x in X.items():
        q, s, dn = D[d]; f = x + shift.get(d, 0) + q * q * ic
        f += -dn.get('Na', 0) * 0 - dn.get('Pb', 0) * mu['PbI2'] - dn.get('FA', 0) * mu['FAI'] - dn.get('Cs', 0) * mu['CsI']
        nI = dn.get('I', 0) - (dn.get('Na', 0) + 2 * dn.get('Pb', 0) + dn.get('FA', 0) + dn.get('Cs', 0))      # mu(I) left over; must equal -q
        assert nI == -q, (d, nI, q)
        g[d] = (f, q, s, dn.get('Na', 0))
    def conc(phi, mNa): return {d: s * math.exp(min(60., -(f + q * phi - n * mNa) / kT)) for d, (f, q, s, n) in g.items()}
    def phi_of(mNa):
        lo, hi = -20., 20.
        c0 = sum(g[d][0] for d in g) * 0
        lo, hi = PH - 8, PH + 8
        for _ in range(80):
            mid = (lo + hi) / 2; c = conc(mid, mNa); Q = sum(g[d][1] * c[d] for d in c)
            lo, hi = (mid, hi) if Q > 0 else (lo, mid)
        return (lo + hi) / 2
    PH = -(g['V_I'][0] - g['Na_Pb'][0]) / 2 - mu['NaI'] / 2
    def tot(mNa): p = phi_of(mNa); c = conc(p, mNa); return sum(g[d][3] * c[d] for d in c), p, c
    sat, p, c = tot(mu['NaI']); mNa = mu['NaI']
    if sat > cNa:
        lo, hi = mu['NaI'] - 4, mu['NaI']
        for _ in range(60):
            mid = (lo + hi) / 2; lo, hi = (mid, hi) if tot(mid)[0] < cNa else (lo, mid)
        mNa = (lo + hi) / 2; _, p, c = tot(mNa)
    n = sum(g[d][3] * c[d] for d in c)
    sh = dict(Pb=(c['Na_Pb'] + c.get('NaPb-V_I', 0) + c.get('NaPb-Na_i', 0)) / n, i=(c['Na_i'] + c.get('NaPb-Na_i', 0)) / n, A=(c['Na_FA'] + c['Na_Cs']) / n)
    return dict(share=sh, conc=c, soluble=sat, phi=p, dmuNaI=mNa - mu['NaI'], pairs=(c.get('NaPb-V_I', 0) + 2 * c.get('NaPb-Na_i', 0)) / n)


def potentials(E, d, which='vcr'):
    b = {k: E['s7_bulk_%s_%s' % (k, which)] for k in ('NaI', 'PbI2', 'CsI')}
    mu = dict(PbI2=b['PbI2'] + d, CsI=b['CsI'], NaI=b['NaI']); mu['FAI'] = (E['s2_m02_host'] - mu['CsI'] - 20 * mu['PbI2']) / 19; return mu


def Xset(E, T):
    X = {k: float(np.mean(T[k])) for k in ('Na_Pb', 'V_I', 'I_i', 'V_Cs', 'V_FA', 'V_Pb', 'Na_Cs', 'Na_FA')}; X['Na_i'] = min(T['Na_i'])
    # the binding is defined against the I127 vacancy
    bind = [E['s3_m02_NaPb%d_V127' % j] - E['s3_m02_NaPb%d' % j] - E['s2_m02_VB%d' % j] + E['s2_m02_host'] for j in (124, 136)]
    X['NaPb-V_I'] = X['Na_Pb'] + T['V_I'][0] + float(np.mean(bind)); X['NaPb-Na_i'] = T['pair_NaPb_Nai'][0]; return X


def assoc(E):
    out = {}
    for m, near, far in (('m02', ('s3_m02_Nai_V127', 's3_m02_Nai', 's2_m02_VX53'), ('s3_m02_Nai_V175', 's3_m02_Nai', 's3_m02_V175')),
                         ('m02W', ('s7_m02_NaiW10_V127', 's7_m02_NaiW10', 's2_m02_VX53'), None)) + tuple(
                         (m, tuple(x % m for x in ('s7_%s_Nainear_V127', 's7_%s_Nainear', 's2_%s_VX53')), tuple(x % m for x in ('s7_%s_Naifar_V127', 's7_%s_Naifar', 's2_%s_VX53'))) for m in ('m12', 'm16', 'm26')):
        h = E['s2_%s_host' % m[:3]]; f = lambda t: 1000 * (E[t[0]] - E[t[1]] - E[t[2]] + h) if t and all(x in E for x in t) else None
        a, b = f(near), f(far); out[m] = dict(near=a, far=b, near_minus_far=None if a is None or b is None else a - b)
    return out


def sitereaction(E, mu):
    """Na_Pb(-) + 2 V_I(+) + PbI2 -> Na_i(+), eV, per host, no image term."""
    out = {}
    for m in ('m02', 'm12', 'm16', 'm26'):
        T = table(E, m)
        if T['Na_i'] and T['Na_Pb']: out[m] = min(T['Na_i']) - np.mean(T['Na_Pb']) - 2 * np.mean(T['V_I']) - mu['PbI2']
    return out


def report(E):
    T = table(E); r = {'X_minus_host_eV': T, 'assoc_meV': assoc(E)}
    for k, v in T.items(): print('%-14s' % k, ' '.join('%.3f' % x for x in v))
    print('association (meV):', json.dumps(r['assoc_meV'])); r['reaction_eV'] = sitereaction(E, potentials(E, 0)); print('Na_Pb + 2 V_I + PbI2 -> Na_i (eV):', r['reaction_eV'])
    X = Xset(E, T); r['scan'] = []
    cases = [('central', {}, 10), ('Na_i,Na_A -0.15', {'Na_i': -.15, 'Na_FA': -.15, 'Na_Cs': -.15, 'NaPb-Na_i': -.15}, 10), ('Na_Pb -0.15', {'Na_Pb': -.15, 'NaPb-V_I': -.15, 'NaPb-Na_i': -.15}, 10), ('eps 5', {}, 5), ('eps 25', {}, 25)]
    for w in ('vcr', 'exp'):
        for name, sh, eps in cases:
            for c in (.0045, .01, .05):
                row = []
                for d in np.arange(-.4, .001, .05):
                    s = solve(X, potentials(E, d, w), c, eps=eps, shift=sh); row.append(s)
                    r['scan'].append(dict(bulk=w, case=name, cNa=c, d=round(float(d), 2), soluble=s['soluble'], dmuNaI=s['dmuNaI'], pairs=s['pairs'], conc=s['conc'], **s['share']))
                if w == 'vcr': print('%-17s Na %.2f%%  Pb/i/A %% at d=-0.4..0:' % (name, 100 * c), ' '.join('%d/%d/%d' % tuple(round(100 * s['share'][k]) for k in ('Pb', 'i', 'A')) for s in row))
    return r


if __name__ == '__main__':
    E = read(sys.argv[1]); print(len(E), 'energies; xi*V^(1/3) = %.4f' % (XI * abs(np.linalg.det(CELL)) ** (1 / 3)))
    r = report(E)
    if '--json' in sys.argv: json.dump(r, open(sys.argv[sys.argv.index('--json') + 1], 'w'), indent=1, default=float)
