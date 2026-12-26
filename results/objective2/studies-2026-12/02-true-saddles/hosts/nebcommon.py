"""Geometry helpers for the paired ORB NEB test (no potential needed)."""
import json
import numpy as np
from pathlib import Path
from ase.io import read
from ase.geometry import find_mic
from scipy.sparse.csgraph import connected_components

def mic(cell, v):
    return find_mic(np.atleast_2d(v), cell, pbc=True)[0]

def molecules(a):
    """Connected organic molecules (lists of atom indices) in atoms a."""
    org = np.where(np.isin(a.numbers, [1, 6, 7]))[0]
    d = a.get_all_distances(mic=True)[np.ix_(org, org)]
    z = a.numbers[org]
    heavy = (z[:, None] > 1) & (z[None, :] > 1)
    bond = np.where(heavy, d < 1.75, d < 1.30) & ~((z[:, None] == 1) & (z[None, :] == 1))
    n, lab = connected_components(bond, directed=False)
    mols = [org[lab == k] for k in range(n)]
    for m in mols:
        s = ''.join(sorted(a[m].get_chemical_symbols()))
        assert s == 'CHHHHHNN', s
    return mols

def seg_dist(cell, p, a0, d):
    """Distance of points p from the segment a0 + t d (t in [0,1]), minimum image w.r.t. the midpoint."""
    mid = a0 + 0.5 * d
    r = mic(cell, p - mid) + 0.5 * d          # vector from a0 to the point (nearest image to the midpoint)
    t = np.clip(r @ d / (d @ d), 0, 1)
    return np.linalg.norm(r - t[:, None] * d, axis=1)

def setup_path(host, i, j, sites, r_path=6.0, r_site=4.0):
    """host: 233-atom relaxed host. i moving iodide, j removed iodide (vacancy at j in the initial state).
    sites: dict N, S2, F -> B-site index in host numbering. Returns dict with 232-atom numbering."""
    cell = host.cell
    pos = host.positions
    d = mic(cell, pos[j] - pos[i])[0]
    dseg = seg_dist(cell, pos, pos[i], d)
    near = dseg < r_path
    dall = host.get_all_distances(mic=True)
    for s in sites.values():
        near |= dall[s] < r_site
    mols = molecules(host)
    mob = near.copy()
    org = np.isin(host.numbers, [1, 6, 7])
    mob[org] = False
    mobile_mols = []
    for k, m in enumerate(mols):
        if near[m].any():
            mob[m] = True
            mobile_mols.append(k)
    keep = np.arange(len(host)) != j
    h = lambda k: int(k - (j < k))
    ini = host[keep]
    fin = ini.copy()
    fin.positions[h(i)] = pos[i] + d
    return dict(ini=ini, fin=fin, mobile=mob[keep], h_i=h(i), d=d,
                sites={k: h(v) for k, v in sites.items()},
                mols=[[h(x) for x in m] for m in mols], mobile_mols=mobile_mols,
                near_only=int((near & keep).sum()), dseg=dseg[keep])

def kabsch_angle(P, Q):
    """Rotation angle (deg) of the best-fit proper rotation taking centred P to centred Q; also rmsd after fit."""
    P = P - P.mean(0); Q = Q - Q.mean(0)
    H = P.T @ Q
    U, S, Vt = np.linalg.svd(H)
    dd = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1, 1, dd]) @ U.T
    ang = np.degrees(np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1)))
    rmsd = np.sqrt(((P @ R.T - Q) ** 2).sum(1).mean())
    return float(ang), float(rmsd)

def fa_rot(a, ref, mols, which):
    """Rotation angle of each molecule in `which` in atoms a against atoms ref (same ordering); molecules unwrapped."""
    out = {}
    for k in which:
        m = mols[k]
        P = ref.positions[m]; P = P[0] + mic(ref.cell, P - P[0])
        Q = a.positions[m]; Q = Q[0] + mic(a.cell, Q - Q[0])
        out[k] = kabsch_angle(P, Q)[0]
    return out

def fa_shift(a, ref, mols, which):
    out = {}
    for k in which:
        m = mols[k]
        dv = mic(a.cell, a.positions[m] - ref.positions[m])
        out[k] = float(np.linalg.norm(dv.mean(0)))
    return out

PATHS = json.loads((Path(__file__).resolve().parent / 'paths.json').read_text()) if (Path(__file__).resolve().parent / 'paths.json').exists() else {}
