#!/usr/bin/env python3
"""Tranche 7 (2026-12-25): Na site check. Geometries only (MACE-MP-0 medium, project's relax_frozen); no DFT is run.
  s40_nasite.py search <member>   coarse search for Na_i: 4 cage windows + 1 random point beside I127 ('near'), 4 windows beside I175 ('far')
  s40_nasite.py refine <member>   lowest near and lowest far site to 0.01 eV/A, alone and with the vacancy at I127
  s40_nasite.py m02               the further cells of host m02 (Na on the A site, A and Pb vacancies, window sites, Na_Pb + Na_i pair)
Regions follow the project's rule (6 A about every defect in the cell; molecules whole). Free atoms of D+V = union of the parents' sets.
"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import s3lib as L
from ase import Atoms
L.THREADS = 2
VI, FAR = 127, 175
KEEP = [i for i in range(233) if i != VI]; tv = lambda h: h if h < VI else h - 1
R7 = os.path.join(L.CELLS, 'T7'); SE = os.path.join(L.ROOT, 'search7')
THR = dict(H=1.6, C=2.2, N=2.2, I=2.5, Pb=2.8, Cs=3.0)


def clearance(host, p):
    s = L.syms(host); d = L.dist_to(host, p)
    return min(float((d[s == e] / t).min()) for e, t in THR.items() if (s == e).any())


def best_near(host, c, r=1.3, n=1500, seed=1):
    rng = np.random.default_rng(seed); v = rng.normal(size=(n, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
    P = c + v * (r * rng.random(n) ** (1 / 3))[:, None]
    q = [clearance(host, p) for p in P]; return P[int(np.argmax(q))], max(q)


def windows(host, iod):
    """Centres of the four cage windows that contain iodide iod."""
    s = L.syms(host); cell = host.cell.array; p0 = host.positions[iod]
    d = L.dist_to(host, p0); pb = [int(i) for i in np.flatnonzero((s == 'Pb') & (d < 4.0))]; assert len(pb) == 2, pb
    ax = L.mic(host.positions[pb[1]] - host.positions[pb[0]], cell)[0]; ax /= np.linalg.norm(ax)
    def eq(b):
        dv = L.mic(host.positions - host.positions[b], cell); r = np.linalg.norm(dv, axis=1)
        k = [i for i in np.flatnonzero((s == 'I') & (r < 4.3)) if abs(dv[i] @ ax) / r[i] < 0.6]
        return [dv[i] for i in k]
    A, B = eq(pb[0]), eq(pb[1]); assert len(A) == len(B) == 4, (len(A), len(B))
    out = []
    for a in A:
        b = max(B, key=lambda x: x @ a / np.linalg.norm(x) / np.linalg.norm(a)); out.append(p0 + (a + b) / 2)
    return out


def add(at, el, pos):
    x = Atoms(numbers=list(at.numbers) + [11], positions=np.vstack([at.positions, pos]), cell=at.cell.array, pbc=True); x.symbols[-1] = el; return x


def search(m):
    host = L.arch_cell('s2_%s_host' % m); calc, _ = L.mace_calc(); s46 = L.load_s46(); st = []
    for i, tag in ((VI, 'nearW'), (FAR, 'farW')):
        for k, c in enumerate(windows(host, i)):
            st.append((tag + str(k), best_near(host, c)[0]))
    rng = np.random.default_rng(20261225); v = rng.normal(size=(4000, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
    P = host.positions[VI] + v * (4.5 * rng.random(4000) ** (1 / 3))[:, None]; P = P[[clearance(host, p) >= 1 for p in P]]
    sel = [p for t, p in st if t.startswith('near')]
    for k in range(1):
        d = np.min([np.linalg.norm(L.mic(P - q, host.cell.array), axis=1) for q in sel], axis=0); p = P[int(np.argmax(d))]
        sel.append(p); st.append(('nearR%d' % k, p))
    for tag, p in st:
        d = os.path.join(SE, m, tag); f = os.path.join(d, 'rec.json')
        if os.path.exists(f): continue
        os.makedirs(d, exist_ok=True); at = add(host, 'Na', p); fr = L.region(host, [p]) + [233]
        t0 = time.time(); snap, r = pre(at, fr, 0.05, 80); r['wall_s'] = time.time() - t0; s46.write_cell(os.path.join(d, 'coarse.extxyz'), snap)
        q = snap.positions[-1]
        r.update(tag=tag, start=p.tolist(), final=q.tolist(), d127=float(L.dist_to(host, host.positions[VI])[0] * 0 + np.linalg.norm(L.mic(q - host.positions[VI], host.cell.array))), free=fr)
        json.dump(r, open(f, 'w')); print(m, tag, r['steps'], '%.3f' % r['E_mace_eV'], 'd127 %.2f' % r['d127'], '%.0fs' % r['wall_s'], flush=True)


_pre = None


def pre(at, free, fmax, steps):
    """Fast approach to the minimum: LBFGS with the same potential in float32. The project's float64 FIRE run follows and decides convergence."""
    global _pre
    from ase.optimize import LBFGS
    from ase.constraints import FixAtoms
    if _pre is None:
        from mace.calculators import mace_mp
        _pre = mace_mp(model='medium', device='cpu', default_dtype='float32')
    a = Atoms(numbers=at.numbers, positions=at.positions.copy(), cell=at.cell.array, pbc=True); fr = set(int(i) for i in free)
    a.set_constraint(FixAtoms([i for i in range(len(a)) if i not in fr])); a.calc = _pre
    o = LBFGS(a, logfile=None, maxstep=0.1); ok = o.run(fmax=fmax, steps=steps)
    x = at.copy(); x.set_constraint(); q = at.positions.copy(); k = sorted(fr); q[k] = a.positions[k]; x.positions[:] = q
    return x, dict(steps=o.get_number_of_steps(), converged=bool(ok), E_mace_eV=float(a.get_potential_energy()))


def relax(names, host):
    calc, info = L.mace_calc()
    for n in names:
        d = L.cdir(n, R7)
        if os.path.exists(os.path.join(d, 'relax.json')): continue
        me = L.read_meta(n, R7); at = L.read_geom(n, 'start', R7); L.assert_fixed_at_host(at, me['hmap'], me['free'], host)
        t0 = time.time(); at1, r1 = pre(at, me['free'], 0.012, 1200); L.assert_fixed_at_host(at1, me['hmap'], me['free'], host)
        snap, r = L.relax(at1, calc, me['free'], 0.01, logfile=os.path.join(d, 'fire.log'), steps=2500); L.write_geom(n, 'relaxed', snap, R7)
        r['pre_LBFGS_float32'] = r1; r['wall_total_s'] = time.time() - t0
        json.dump(r, open(os.path.join(d, 'relax.json'), 'w'), indent=1)
        print(n, r1['steps'], r['steps'], r['converged'], '%.4f' % r['E_mace_eV'], '%.0fs' % r['wall_total_s'], flush=True)


def interst(m, host, tag, name, geom, centre, vac=True):
    """Na_i cell from a coarse end point, then + V127 merged from the archived vacancy cell VX53-type parent (vacancy region) and the Na_i cell."""
    free = L.region(host, [centre]); pos = host.positions.copy(); pos[free] = geom.positions[free]
    at = host.copy(); at.positions[:] = pos; at = add(at, 'Na', centre)
    L.new_cell(name, at, list(range(233)) + [-1], free + [233], dict(member=m, kind='D', el='Na', tot_charge=1, site=tag, built_from='search ' + tag), root=R7)
    relax([name], host)
    if not vac: return
    r = L.read_geom(name, 'relaxed', R7); pv = L.arch_cell('s2_%s_VX53' % m); rv = json.load(open(os.path.join(L.C3B, 'records', 's2_%s_VX53.json' % m)))
    fv = [KEEP[i] for i in rv['free']]; mols = L.molecules(host); own = {}
    for c, (al, _) in mols.items():
        for a in al: own[int(a)] = int(c)
    dN = L.dist_to(host, r.positions[-1]); dV = L.dist_to(host, host.positions[VI]); P = host.positions.copy()
    for h in set(free) | set(fv):
        if h == VI: continue
        a = own.get(h, h); inN, inV = h in free, h in fv
        P[h] = r.positions[h] if (inN and (not inV or dN[a] <= dV[a])) else pv.positions[tv(h)]
    x = host.copy(); x.positions[:] = P; x = add(x[KEEP], 'Na', r.positions[-1]); u = sorted(set(free) | set(fv) - {VI}); u = [h for h in u if h != VI]
    n2 = name + '_V127'
    L.new_cell(n2, x, KEEP + [-1], [tv(h) for h in u] + [232], dict(member=m, kind='DX', el='Na', tot_charge=2, site=tag, built_from=name + ' + s2_%s_VX53' % m,
               partners=dict(D=name, X='s2_%s_VX53' % m, host='s2_%s_host' % m)), root=R7)
    relax([n2], host)


def refine(m):
    host = L.arch_cell('s2_%s_host' % m); s46 = L.load_s46()
    recs = [json.load(open(os.path.join(SE, m, t, 'rec.json'))) for t in sorted(os.listdir(os.path.join(SE, m)))]
    near = min((r for r in recs if r['tag'].startswith('near') and r['d127'] < 4.0), key=lambda r: r['E_mace_eV'])
    far = min((r for r in recs if r['tag'].startswith('far') and r['d127'] > 9.0), key=lambda r: r['E_mace_eV'])
    for r, nm in ((near, 'near'), (far, 'far')):
        g = s46.read_cell(os.path.join(SE, m, r['tag'], 'coarse.extxyz')); interst(m, host, r['tag'], 's7_%s_Nai%s' % (m, nm), g, np.array(r['final']))


def m02():
    m = 'm02'; host = L.arch_cell('s2_m02_host'); s46 = L.load_s46(); s = L.syms(host); calc, _ = L.mace_calc()
    G = '/home/user/w/s3/s3_geometries/'
    for t, vac in (('Na_r10', True), ('Na_r05', False)):            # window sites of the November search, refined there
        g = s46.read_cell(G + 'search/%s/refined.extxyz' % t); c = json.load(open(G + 'search/%s/refined.json' % t))['centre']
        interst(m, host, t, 's7_m02_NaiW' + t[-2:], g, np.array(g.positions[-1]) if False else np.array(c), vac)
    cs = int(np.flatnonzero(s == 'Cs')[0]); mols = L.molecules(host)
    fa = min(mols, key=lambda c: abs(L.dist_to(host, host.positions[cs])[c] - 11))    # a formamidinium away from Cs
    print('Cs', cs, 'FA', fa, 'd', L.dist_to(host, host.positions[cs])[fa], flush=True)
    names = []
    def cell(n, at, hm, cen, q, **k):
        fr = set(L.region(host, cen)); L.new_cell(n, at, hm, [i for i, h in enumerate(hm) if h in fr or h < 0], dict(member=m, tot_charge=q, **k), root=R7); names.append(n)
    k = [i for i in range(233) if i != cs]; cell('s7_m02_VCs', host[k], k, [host.positions[cs]], -1, kind='X')
    k2 = [i for i in range(233) if i not in set(int(a) for a in mols[fa][0])]; assert len(k2) == 225; cell('s7_m02_VFA', host[k2], k2, [host.positions[fa]], -1, kind='X')
    k3 = [i for i in range(233) if i != 124]; cell('s7_m02_VPb124', host[k3], k3, [host.positions[124]], -2, kind='X')
    g = s46.read_cell(G + 'cells/P6/s3_m02_Nai/relaxed.extxyz'); x = g.copy(); x.symbols[124] = 'Na'; hm = list(range(233)) + [-1]
    cell('s7_m02_NaPb124_Nai13', x, hm, [host.positions[124], g.positions[-1]], 0, kind='DD')
    for n, kk, c in (('s7_m02_NaCs', k, cs), ('s7_m02_NaFA', k2, fa)):   # Na in an A cage: 5 starts, coarse, lowest kept
        base = host[kk]; best = None; P = [host.positions[c]]; rng = np.random.default_rng(7)
        v = rng.normal(size=(3000, 3)); v /= np.linalg.norm(v, axis=1)[:, None]; Q = host.positions[c] + v * (2.8 * rng.random(3000) ** (1 / 3))[:, None]
        Q = Q[[clearance(base, q) >= 1 for q in Q]] if n.endswith('FA') else Q[[float((L.dist_to(base, q)[L.syms(base) == 'I']).min()) > 2.6 for q in Q]]
        while len(P) < 5: P.append(Q[int(np.argmax(np.min([np.linalg.norm(Q - p, axis=1) for p in P], axis=0)))])
        fr = set(L.region(host, [host.positions[c]]))
        for j, p in enumerate(P):
            a = add(base, 'Na', p); snap, r = pre(a, [i for i, h in enumerate(kk) if h in fr] + [len(kk)], 0.05, 80)
            print(n, 'start', j, r['steps'], '%.3f' % r['E_mace_eV'], flush=True)
            if best is None or r['E_mace_eV'] < best[0]: best = (r['E_mace_eV'], snap)
        cell(n, best[1], kk + [-1], [host.positions[c]], 0, kind='D', el='Na')
    relax(names, host)


if __name__ == '__main__':
    os.makedirs(R7, exist_ok=True)
    m02() if sys.argv[1] == 'm02' else {'search': search, 'refine': refine}[sys.argv[1]](sys.argv[2])
