"""Shared readers and the partner check (check 5 of S2_PLAN section 11) for the m30 Na/Bi relaxation set. numpy only."""
import gzip, itertools, json, os, re
import numpy as np
RY_MEV = 13605.693122994
IV = 127                                   # host index of the removed iodide

def text(p):
    return gzip.open(p, 'rt', errors='replace').read() if p.endswith('.gz') else open(p, errors='replace').read()

def read_xyz(p):
    l = open(p).read().splitlines(); n = int(l[0])
    cell = np.array([float(x) for x in re.search(r'Lattice="([^"]+)"', l[1]).group(1).split()]).reshape(3, 3)
    rows = [x.split() for x in l[2:2 + n]]
    assert len(rows) == n
    return [r[0] for r in rows], np.array([[float(v) for v in r[1:4]] for r in rows]), cell

_SH = np.array(list(itertools.product((-1, 0, 1), repeat=3)), float)
def mic(v, cell):
    v = np.atleast_2d(v); f = v @ np.linalg.inv(cell); f -= np.round(f)
    c = (f[:, None, :] + _SH[None]) @ cell
    k = np.argmin((c ** 2).sum(-1), axis=1)
    return c[np.arange(len(v)), k]
def mdist(a, b, cell): return np.linalg.norm(mic(np.asarray(a) - np.asarray(b), cell), axis=1)

def kabsch_deg(P, Q):
    P = P - P.mean(0); Q = Q - Q.mean(0)
    U, _, Vt = np.linalg.svd(P.T @ Q); D = np.diag([1, 1, np.sign(np.linalg.det(Vt.T @ U.T))])
    return float(np.degrees(np.arccos(np.clip((np.trace(Vt.T @ D @ U.T) - 1) / 2, -1, 1))))

def to_host(vac): return [i for i in range(233) if not (vac and i == IV)]

def partner(child, parent, child_vac, parent_vac, centre, free_host, host):
    """child, parent, host: (sym, pos, cell). Objects > 6.0 A from host atom `centre` are gated:
    inorganic and FA carbon |dr| < 0.25 A, FA C-N-N rotation < 20 deg. Returns gated and within-6-A maxima."""
    cs, cp, cell = child; ps, pp, _ = parent; hp = host[1]
    c2h = to_host(child_vac); h2p = {h: i for i, h in enumerate(to_host(parent_vac))}; h2c = {h: i for i, h in enumerate(c2h)}
    dh = mdist(hp, hp[centre], cell); free = set(free_host)
    out = {k: dict(n_inorganic=0, n_fa=0, dr_inorganic=0., dr_fa_carbon=0., rot_fa=0.) for k in ('gated', 'within_6A')}
    for i, h in enumerate(c2h):
        if h not in free or h not in h2p or cs[i] in 'CNH': continue
        o = out['gated' if dh[h] > 6.0 else 'within_6A']; o['n_inorganic'] += 1
        o['dr_inorganic'] = max(o['dr_inorganic'], float(mdist(cp[i], pp[h2p[h]], cell)[0]))
    N = np.array([i for i, s in enumerate(ps) if s == 'N']); p2h = to_host(parent_vac)
    for c in (i for i, s in enumerate(ps) if s == 'C' and p2h[i] in free):
        ns = N[mdist(pp[N], pp[c], cell) < 1.6]
        if len(ns) != 2: continue
        sk = [c, *ns]; cc = [h2c[p2h[x]] for x in sk]; o = out['gated' if dh[p2h[c]] > 6.0 else 'within_6A']
        o['n_fa'] += 1; o['dr_fa_carbon'] = max(o['dr_fa_carbon'], float(mdist(cp[cc[0]], pp[c], cell)[0]))
        o['rot_fa'] = max(o['rot_fa'], kabsch_deg(mic(pp[sk] - pp[c], cell), mic(cp[cc] - cp[cc[0]], cell)))
    g = out['gated']
    out['check5'] = g['dr_inorganic'] < .25 and g['dr_fa_carbon'] < .25 and g['rot_fa'] < 20
    out['fa_turn_below_10'] = g['rot_fa'] < 10
    return out

def bonds(s, p, cell):
    org = [i for i, x in enumerate(s) if x in 'CNH']; cut = {'CN': 1.6, 'CC': 1.7, 'HN': 1.25, 'CH': 1.25}; b = set()
    for a, i in enumerate(org):
        d = mdist(p[org[a + 1:]], p[i], cell) if org[a + 1:] else []
        b |= {(i, j) for j, x in zip(org[a + 1:], d) if x < cut.get(''.join(sorted(s[i] + s[j])), 0)}
    return b

def parse_relax(paths, nat, cell):
    """Parts of one relaxation, in order. QE prints ATOMIC_POSITIONS for the next configuration, and the final one at the end."""
    E = []; pos = None; conv = False; done = False
    for p in paths:
        t = text(p); E += [float(x) for x in re.findall(r'^!\s+total energy\s+=\s+(-?\d+\.\d+)', t, re.M)]
        for m in re.finditer(r'ATOMIC_POSITIONS \(angstrom\)\n((?:\S+(?:\s+-?\d+\.\d+){3}.*\n){%d})' % nat, t):
            pos = [l.split() for l in m.group(1).splitlines()]
        conv = 'bfgs converged' in t; done = 'JOB DONE' in t
    return dict(E=E, conv=conv, done=done, n=len(E), sym=[r[0] for r in pos] if pos else None,
                pos=np.array([[float(v) for v in r[1:4]] for r in pos]) if pos else None)
