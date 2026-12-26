"""Final Sr read-out: shares per host with four treatments of dispersion, margins, and a fixed background of -1 acceptors.  s58_sr_final.py <folder with all outputs> <disp.json> <out.json>
../../../check_dft.py runs it on the public outputs.
Geometry: Sr_i gets the gain on the line between two DFT points where it exists (m02 -0.36, m12 -0.20 eV relative to the host), m16 and m26 the larger one."""
import sys, os, json, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, analyse_nasite as A, analyse_srsite as R
G = {'m02': -.359, 'm12': -.199, 'm16': -.359, 'm26': -.359}


def model(e, m):
    T0 = A.table(e); X = {k: float(np.mean(T0[k])) for k in ('I_i', 'V_Cs', 'V_FA', 'V_Pb')}; h0 = e['s2_m02_host']; h = e['s2_%s_host' % m]; X['V_I'] = float(np.mean(A.table(e, m)['V_I']))
    X['Sr_Pb'] = float(np.mean(R.srpb(e, m))); X['Sr_Cs'] = e['s8_m02_SrCs'] - h0; X['Sr_FA'] = e['s8_%s_SrFA' % m] - h; X['SrFA-V_FA'] = e['s8_m02_SrFA_VFA'] - h0 + X['Sr_FA'] - (e['s8_m02_SrFA'] - h0)
    X['Sr_i'] = min(e['s8_%s_%s' % (m, k)] - h for k in ('Sria', 'Srib') if 's8_%s_%s' % (m, k) in e) + G[m]; return X


def acc(X, mu, NA, c0=.01, eps=10.):     # shares when NA acceptors (-1) per Pb are fixed in the film (extra charge -NA)
    ic = -A.KE * A.XI / (2 * eps); g = {}
    for d, x in X.items(): q, s, dn = R.D[d]; g[d] = (x + q * q * ic - sum(n * mu[R.SALT[k]] for k, n in dn.items() if k not in ('I', 'Sr')), q, s, dn.get('Sr', 0))
    def conc(p, m): return {d: s * math.exp(min(60., -(f + q * p - n * m) / R.kT)) for d, (f, q, s, n) in g.items()}
    P0 = -(g['V_I'][0] - g['V_FA'][0]) / 2
    def eq(m):
        lo, hi = P0 - 8, P0 + 8
        for _ in range(80):
            p = (lo + hi) / 2; c = conc(p, m); lo, hi = (p, hi) if sum(g[d][1] * c[d] for d in c) - NA > 0 else (lo, p)
        return c
    lo, hi = mu['SrI2'] - 5, mu['SrI2']; c = eq(hi); tot = lambda c: sum(g[d][3] * c[d] for d in c)
    if tot(c) > c0:
        for _ in range(60):
            mid = (lo + hi) / 2; c = eq(mid); lo, hi = (mid, hi) if tot(c) < c0 else (lo, mid)
    return c['Sr_Pb'] / tot(c), c['Sr_i'] / tot(c), c['V_I']


def read_out(E, disp, show=print):
    """E: DFT energies in eV by cell; disp: dispersion energies in eV by method and cell."""
    out = []; disp = {k: {**v, 's8_bulk_SrI2_vcr': v['s8_bulk_SrI2_exp']} for k, v in disp.items()}
    for nm in ('PBE', 'd3zero', 'd4', 'd3bj'):
        D = disp.get(nm); e = {n: E[n] + (D[n] if D else 0) for n in E if n in disp['d4']}; mu = R.pots(e, 0, 'vcr')
        for m in ('m02', 'm12', 'm16', 'm26'):
            X = model(e, m); f = min(R.solve(X, R.pots(e, d, 'vcr'), .01)['Pb'] for d in (-.2, -.1, 0)); t = []
            for keys in (['Sr_i'], ['Sr_FA', 'Sr_Cs', 'SrFA-V_FA']):
                lo, hi = -3., 0.
                for _ in range(30):
                    mid = (lo + hi) / 2; ok = min(R.solve(X, R.pots(e, d, 'vcr'), .01, shift={k: mid for k in keys})['Pb'] for d in (-.2, -.1, 0)) >= .9; lo, hi = (lo, mid) if ok else (mid, hi)
                t.append(round(hi, 2))
            a = {NA: [acc(X, R.pots(e, d, 'vcr'), NA) for d in (-.2, 0)] for NA in (0, 1e-5, 1e-3, 1e-2)}; dh = float(np.mean(R.srpb(e, m)) + mu['PbI2'] - mu['SrI2'])
            rx = X['Sr_i'] - X['Sr_Pb'] - 2 * X['V_I'] - mu['PbI2']; ra = X['Sr_FA'] + mu['FAI'] - X['Sr_Pb'] - X['V_I'] - mu['PbI2']
            out.append(dict(disp=nm, host=m, f_Pb_min=f, margin_i=t[0], margin_A=t[1], dH=dh, to_i=rx, to_FA=ra, acceptor={str(k): v for k, v in a.items()}))
            show(nm, m, 'fPb min %.6f' % f, 'margins i/A', t, 'dH %.3f to_i %.2f to_FA %.2f' % (dh, rx, ra), '| acceptors 1e-5,1e-3,1e-2: f_Pb', ' '.join('%.3f/%.3f' % (a[k][0][0], a[k][1][0]) for k in (1e-5, 1e-3, 1e-2)))
    return out


if __name__ == '__main__':
    json.dump(read_out(R.read_sr(sys.argv[1]), json.load(open(sys.argv[2]))), open(sys.argv[3], 'w'), indent=1, default=float)
