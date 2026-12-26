#!/usr/bin/env python3
"""Tranche 8 (2026-12-25/26): Sr site check, same functions and protocol as s40_nasite.py. No DFT is run.
  s44_srsite.py <member>    Sr_i(2+): coarse runs from the Na_i end points of the host (Na -> Sr), lowest one (two in m02) to 0.01 eV/A;
                            Sr on the A site (1+): FA (all hosts), Cs (m02); m02 also Sr_FA(+) with V_FA(-) on the nearest FA (0)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, s3lib as L, s40_nasite as N
from ase import Atoms
N.R7 = os.path.join(L.CELLS, 'T8')


def acage(host, gone, centre, fr, el='Sr', nst=5):
    """Lowest of nst coarse runs with el in the cage left by the atoms 'gone'."""
    kk = [i for i in range(233) if i not in gone]; base = host[kk]; best = None; P = [centre]; rng = np.random.default_rng(7)
    v = rng.normal(size=(3000, 3)); v /= np.linalg.norm(v, axis=1)[:, None]; Q = centre + v * (2.8 * rng.random(3000) ** (1 / 3))[:, None]; Q = Q[[N.clearance(base, q) >= 1 for q in Q]]
    while len(P) < nst: P.append(Q[int(np.argmax(np.min([np.linalg.norm(Q - p, axis=1) for p in P], axis=0)))])
    for j, p in enumerate(P):
        snap, r = N.pre(N.add(base, el, p), [i for i, h in enumerate(kk) if h in fr] + [len(kk)], 0.05, 80); print('  A start', j, r['steps'], '%.3f' % r['E_mace_eV'], flush=True)
        if best is None or r['E_mace_eV'] < best[0]: best = (r['E_mace_eV'], snap)
    return best[1], kk + [-1]


def main(m):
    host = L.arch_cell('s2_%s_host' % m); s46 = L.load_s46(); s = L.syms(host); mols = L.molecules(host); L.mace_calc(); names = []
    def cell(n, at, hm, cen, q, **k):
        fr = set(L.region(host, cen)); L.new_cell(n, at, hm, [i for i, h in enumerate(hm) if h in fr or h < 0], dict(member=m, tot_charge=q, el='Sr', **k), root=N.R7); names.append(n)
    # interstitial
    if os.path.exists(L.cdir('s8_%s_Sria' % m, N.R7) + '/meta.json'): src = []; names += [n for n in sorted(os.listdir(N.R7)) if n.startswith('s8_%s_Sri' % m)]      # resumed
    elif m == 'm02':
        G = '/home/user/w/s3/s3_geometries/search/'; src = [(t, G + t + '/refined.extxyz') for t in ('Ca_n05', 'Ca_n10', 'Ca_n13')]
    else:
        S = os.path.join(N.SE, m); E = {t: json.load(open(os.path.join(S, t, 'rec.json')))['E_mace_eV'] for t in os.listdir(S)}
        nr = sorted((t for t in E if 'near' in t), key=E.get)[:2]; fa = sorted((t for t in E if 'far' in t), key=E.get)[:1]; src = [(t, os.path.join(S, t, 'coarse.extxyz')) for t in nr + fa]
    end = []
    for t, p in src:
        g = s46.read_cell(p); a = g.copy(); a.set_constraint(); a.symbols[-1] = 'Sr'; fr = L.region(host, [g.positions[-1]]); a = N.add(host, 'Sr', a.positions[-1]) if False else a
        q = host.positions.copy(); q[fr] = g.positions[fr]; a.positions[:233] = q; x, r = N.pre(a, fr + [233], 0.05, 80); end.append((r['E_mace_eV'], t, x)); print(m, 'Sr_i', t, r['steps'], '%.3f' % r['E_mace_eV'], flush=True)
    end.sort(key=lambda e: e[0])
    for k, (e, t, x) in enumerate(end[:2 if m == 'm02' else 1]):
        c = x.positions[-1].copy(); fr = L.region(host, [c]); q = host.positions.copy(); q[fr] = x.positions[fr]; a = x.copy(); a.positions[:233] = q
        L.new_cell('s8_%s_Sri%s' % (m, 'ab'[k]), a, list(range(233)) + [-1], fr + [233], dict(member=m, tot_charge=2, el='Sr', kind='D', site=t), root=N.R7); names.append('s8_%s_Sri%s' % (m, 'ab'[k]))
    # A site
    cs = int(np.flatnonzero(s == 'Cs')[0]); dC = L.dist_to(host, host.positions[cs]); fa = min(mols, key=lambda c: abs(dC[c] - 11)); mol = lambda c: set(int(i) for i in mols[c][0])
    def doA(n, gone, cen, el_centre, q):
        if os.path.exists(L.cdir(n, N.R7) + '/meta.json'): names.append(n); return
        x, hm = acage(host, gone, el_centre, set(L.region(host, cen))); cell(n, x, hm, cen, q, kind='D')
    doA('s8_%s_SrFA' % m, mol(fa), [host.positions[fa]], host.positions[fa], 1)
    if m == 'm02':
        doA('s8_m02_SrCs', {cs}, [host.positions[cs]], host.positions[cs], 1); d = L.dist_to(host, host.positions[fa]); f2 = sorted(mols, key=lambda c: d[c])[1]; print('neighbour FA', f2, d[f2])
        doA('s8_m02_SrFA_VFA', mol(fa) | mol(f2), [host.positions[fa], host.positions[f2]], host.positions[fa], 0)
    print(m, 'Cs', cs, 'FA', fa, flush=True); N.relax(names, host)


if __name__ == '__main__':
    os.makedirs(N.R7, exist_ok=True); [main(m) for m in sys.argv[1:]]
