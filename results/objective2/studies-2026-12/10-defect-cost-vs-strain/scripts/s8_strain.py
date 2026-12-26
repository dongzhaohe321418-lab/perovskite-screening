#!/usr/bin/env python3
"""Tranche 8 (2026-12-25): iodide-defect cells of hosts m02 and m26 at isotropic strain -1, 0, +1 %. No DFT is run.

Goes into the scripts/ folder of s3_scripts.tar.gz (imports s3lib, s07_inputs). Rules: PRESPEC.md.
  s8_strain.py run <member> <threads> <SITES.json> [<strain tag> ...]    tags: z (zero-strain cells that are new), c1 (-1 %), e1 (+1 %)
Order: z before c1/e1 of the same member (the strained start uses the zero-strain displacements). Resumable: relaxed cells are skipped.
SITES.json: {"m02": {"VA": <C of the FA>, "VPb": <Pb>, "VA_zero": <folder with relaxed.extxyz + meta.json>, "VPb_zero": ...}, "m26": {"VA":..,"VPb":..}}
"""
import json, os, sys, time
import numpy as np
from ase import Atoms
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s3lib as L, opt
N = 233; KI = 175; DELTA = 1.9
STRAIN = {'z': 0.0, 'c1': -0.01, 'e1': 0.01}
Q = {'host': 0, 'V175': 1, 'V127': 1, 'Ii175': -1, 'VA': -1, 'VPb': -2}
ROOT8 = lambda m: os.path.join(L.CELLS, 'T8_' + m)
name = lambda m, t, d: 's8_%s_%s_%s' % (m, t, d)
DEFECTS = {'m02': ('V175', 'V127', 'Ii175', 'VA', 'VPb')}        # every other host: V127, Ii175, VA, VPb
D_ALL = ('V127', 'Ii175', 'VA', 'VPb')


def rigid_strain(at, mols, e):
    """Cell and inorganic atoms scaled by 1+e; every FA translated as a rigid body with its centroid."""
    p = at.positions; q = p * (1 + e)
    for c, (idx, _) in mols.items():
        idx = list(idx); u = p[c] + L.mic(p[idx] - p[c], at.cell.array); g = u.mean(0); q[idx] = u - g + g * (1 + e)
    b = at.copy(); b.set_cell(at.cell.array * (1 + e), scale_atoms=False); b.positions = q
    return b


def bridge(host, k):
    d = L.dist_to(host, host.positions[k]); pb = np.flatnonzero(L.syms(host) == 'Pb'); o = pb[np.argsort(d[pb])]
    assert d[o[1]] < 3.6 and d[o[2]] > 5.0, (k, d[o[:3]])
    a, b = int(o[0]), int(o[1]); v = L.mic(host.positions[b] - host.positions[a], host.cell.array)[0]
    return host.positions[a] + v / 2, v / np.linalg.norm(v), (a, b)


def ii_starts(host, k):
    """The three split-interstitial starts of s04_build.ii_starts, for any host."""
    SYM = L.syms(host); CELL = host.cell.array; m, ax, pbs = bridge(host, k)
    acat = list(L.molecules(host)) + [int(i) for i in np.flatnonzero(SYM == 'Cs')]
    vv = L.mic(host.positions[acat] - m, CELL); i0 = int(np.argmin(np.linalg.norm(vv, axis=1)))
    e1 = vv[i0] - (vv[i0] @ ax) * ax; e1 /= np.linalg.norm(e1); e2 = np.cross(ax, e1)
    others = np.array([i for i in range(N) if i != k]); so = SYM[others]
    def geom(phi):
        u = np.cos(np.radians(phi)) * e1 + np.sin(np.radians(phi)) * e2
        s = 1.0 if L.mic(host.positions[k] - m, CELL)[0] @ u >= 0 else -1.0
        return m + s * DELTA * u, m - s * DELTA * u
    def score(phi):
        c = []
        for p in geom(phi):
            d = L.dist_to(host, p)[others]; c.append(min(d[so == 'H'].min(), d[so != 'H'].min() - 0.8))
        return min(c)
    chosen = []
    for sv, phi in sorted(((score(phi), phi) for phi in np.arange(0.0, 180.0, 10.0)), reverse=True):
        if all(min(abs(phi - q), 180 - abs(phi - q)) >= 30 for _, q in chosen):
            chosen.append((sv, phi))
        if len(chosen) == 3:
            break
    out = []
    for sv, phi in chosen:
        pk, pe = geom(phi); pos = host.positions.copy(); pos[k] = pk
        out.append((float(phi), Atoms(numbers=list(host.numbers) + [53], positions=np.vstack([pos, pe]), cell=CELL, pbc=True)))
    return m, pbs, out


def defect_start0(m, d, host0, S):
    """Removed host atoms, free host atoms (6 A rule) of a zero-strain defect cell built from the host."""
    if d in ('V175', 'V127'):
        k = int(d[1:]); return [k], L.region(host0, [host0.positions[k]])
    if d == 'VA':
        c = S[m]['VA']; mol = L.molecules(host0)[c][0]; return sorted(int(i) for i in mol), L.region(host0, [host0.positions[c]])
    j = S[m]['VPb']; assert host0.symbols[j] == 'Pb'; return [j], L.region(host0, [host0.positions[j]])


def archived_zero(m, d, S):
    """(atoms, hmap, free cell indices) of a zero-strain defect that is already relaxed elsewhere, or None."""
    if d == 'V127' and m not in ('m02b', 'm02c'):        # both archived vacancy cells of a host (VX175, VB124) have the vacancy at I127; they differ in the free region
        w = 's2_%s_VB124' % m; r = L.record(w); return L.arch_cell(w), [i for i in range(N) if i != 127], r['free'], w
    if m == 'm02' and d == 'V175':
        p = os.path.join(L.CELLS, 'P6'); n = 's3_m02_V175'; me = L.read_meta(n, p); return L.read_geom(n, L.adopted(n, p), p), me['hmap'], me['free'], n
    if m == 'm02' and d == 'Ii175':
        p = os.path.join(L.CELLS, 'P6'); n = 's3_m02_Ii175'; me = L.read_meta(n, p)
        return L.read_geom(n, L.adopted(n, p), p), me['hmap'], me['free'], n
    if S[m].get(d + '_zero'):
        p = S[m][d + '_zero']; me = json.load(open(os.path.join(p, 'meta.json')))
        return L.load_s46().read_cell(os.path.join(p, 'relaxed.extxyz')), me['hmap'], me['free'], os.path.basename(p)
    return None


def check_start(at, me, ref):
    d = at.get_all_distances(mic=True) + 9 * np.eye(len(at)); assert d.min() > 0.9, ('atoms overlap', d.min())
    if ref is not None:
        assert all(h < 0 or at.symbols[i] == ref.symbols[h] for i, h in enumerate(me['hmap'])), 'species differ from the host'


def do_relax(root, n, calc, ref, wall=None, fmax=0.01, tag='relaxed'):
    d = L.cdir(n, root)
    if os.path.exists(os.path.join(d, tag + '.extxyz')):
        return
    lock = os.path.join(d, 'lock')          # two workers may share the list: the second waits for the first, or takes over if that one has died
    while True:
        try: fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, str(os.getpid()).encode()); os.close(fd); break
        except FileExistsError:
            p = open(lock).read().strip()
            if p and not os.path.exists('/proc/' + p): os.remove(lock); continue
            time.sleep(5)
            if os.path.exists(os.path.join(d, tag + '.extxyz')): return
    me = L.read_meta(n, root); at = L.read_geom(n, 'start', root)
    if ref is not None:
        L.assert_fixed_at_host(at, me['hmap'], me['free'], ref)
    check_start(at, me, ref); opt.CKPT['path'] = os.path.join(d, 'ckpt.npy')
    log = os.path.join(d, 'fire.log')
    snap, rec = L.relax_wall(at, calc, me['free'], fmax, wall, logfile=log, steps=4000) if wall else L.relax(at, calc, me['free'], fmax, logfile=log, steps=4000)
    rec['optimizer'] = rec['optimizer'].replace('ASE FIRE, default parameters', 'ASE BFGS, maxstep 0.05 A')
    json.dump(rec, open(os.path.join(d, 'relax.json'), 'w'), indent=1); L.write_geom(n, tag, snap, root)
    print(time.strftime('%H:%M'), n, rec['steps'], rec['converged'], '%.5f' % rec['E_mace_eV'], '%.4f' % rec['fmax_final_free_eVA'], '%.0fs' % rec['wall_s'], flush=True)


def zero_cell(m, d, host0, S, calc):
    """Relaxed zero-strain geometry of a defect: archived, or built here."""
    a = archived_zero(m, d, S); root = ROOT8(m)
    if a:
        return a
    n = name(m, 'z', d)
    if d == 'Ii175':
        mid, pbs, st = ii_starts(host0, KI); free = L.region(host0, [mid]) + [N]; hm = list(range(N)) + [-1]; res = []
        if os.path.exists(os.path.join(root, n, 'meta.json')): st = []        # already started (seeded or resumed): no search
        for i, (phi, at) in enumerate(st):
            nm = '%s_s%d' % (n, i); sr = os.path.join(root, 'search')
            if not os.path.exists(os.path.join(sr, nm, 'meta.json')):
                L.new_cell(nm, at, hm, free, {'member': m, 'defect': d, 'tot_charge': -1, 'start_phi_deg': phi, 'bridge_Pb': list(pbs)}, root=sr)
            do_relax(sr, nm, calc, host0, wall=(KI, N), fmax=0.03)
            res.append((json.load(open(os.path.join(sr, nm, 'relax.json')))['E_model_eV'], nm))
        res.sort(); print(m, 'Ii175 search', [(b, round(1000 * (e - res[0][0]), 1)) for e, b in res], flush=True)
        if not os.path.exists(os.path.join(root, n, 'meta.json')):
            L.new_cell(n, L.read_geom(res[0][1], 'relaxed', sr), hm, free, {'member': m, 'strain': 0.0, 'defect': d, 'tot_charge': -1, 'built_from': res[0][1]}, root=root)
        do_relax(root, n, calc, host0, wall=(KI, N))
    else:
        rem, fr = defect_start0(m, d, host0, S); keep = [i for i in range(N) if i not in set(rem)]
        if not os.path.exists(os.path.join(root, n, 'meta.json')):
            L.new_cell(n, host0[keep], keep, [keep.index(h) for h in fr if h not in set(rem)],
                       {'member': m, 'strain': 0.0, 'defect': d, 'tot_charge': Q[d], 'removed': rem, 'built_from': 's2_%s_host' % m}, root=root)
        do_relax(root, n, calc, host0)
    me = L.read_meta(n, root)
    return L.read_geom(n, 'relaxed', root), me['hmap'], me['free'], n


def strained_host(m, t, host0, calc):
    n = name(m, t, 'host'); root = ROOT8(m); e = STRAIN[t]
    if not os.path.exists(os.path.join(root, n, 'meta.json')):
        L.new_cell(n, rigid_strain(host0, L.molecules(host0), e), list(range(N)), list(range(N)),
                   {'member': m, 'strain': e, 'defect': 'host', 'tot_charge': 0, 'built_from': 's2_%s_host, scaled, FA rigid' % m}, root=root)
    do_relax(root, n, calc, None, fmax=0.005)
    h = L.read_geom(n, 'relaxed', root); t = max(v[0] for v in L.fa_rotations(h, list(range(N)), host0).values())
    print(time.strftime('%H:%M'), n, 'largest FA turn against the unstrained host %.1f deg' % t, flush=True)
    if t >= 10 and n not in os.environ.get('SAME_MINIMUM', ''): raise SystemExit('host %s changed its FA arrangement at this strain' % n)
    return L.read_geom(n, 'relaxed', root)


def host_of(m, calc=None):
    """Zero-strain host: archived; or for m02b the host m02 in the FA arrangement it took when compressed (drift cell), brought back to the archived lattice and relaxed."""
    if m == 'm02c':        # the minimum that the stretched m02b keeps when released; 4.5 meV lower
        return L.read_geom('s8_m02c_z_host', 'relaxed', ROOT8(m))
    if m != 'm02b':
        return L.arch_cell('s2_%s_host' % m)
    root = ROOT8(m); n = 's8_m02b_z_host'
    if not os.path.exists(os.path.join(root, n, 'relaxed.extxyz')):
        c = L.load_s46().read_cell('/tmp/ds/drift/s8_m02_c1_host/relaxed.extxyz'); a = L.arch_cell('s2_m02_host'); b = rigid_strain(c, L.molecules(c), 1 / 0.99 - 1)
        assert np.allclose(b.cell.array, a.cell.array, atol=1e-8); b.set_cell(a.cell.array, scale_atoms=False)
        if not os.path.exists(os.path.join(root, n, 'meta.json')):
            L.new_cell(n, b, list(range(N)), list(range(N)), {'member': m, 'strain': 0.0, 'defect': 'host', 'tot_charge': 0, 'built_from': 'drift/s8_m02_c1_host, scaled back, FA rigid'}, root=root)
        do_relax(root, n, calc, None, fmax=0.005)
    h = L.read_geom(n, 'relaxed', root); c = L.load_s46().read_cell('/tmp/ds/drift/s8_m02_c1_host/relaxed.extxyz')
    t = max(v[0] for v in L.fa_rotations(h, list(range(N)), c).values()); assert t < 10, ('FA arrangement not kept at zero strain', t); print('m02b zero-strain host against the compressed one: largest FA turn %.1f deg' % t, flush=True)
    return h


def run(m, S, tags):
    calc, info = L.mace_calc(); host0 = host_of(m, calc); assert host0.symbols[S[m]['VA']] == 'C' and host0.symbols[S[m]['VPb']] == 'Pb'; root = ROOT8(m); os.makedirs(root, exist_ok=True)
    json.dump({k: info[k] for k in ('sha256', 'file', 'dtype', 'threads', 'versions')}, open(os.path.join(root, 'calculator.json'), 'w'), indent=1)
    ready = lambda d: d in ('V175', 'V127', 'Ii175') or (S[m].get(d) and (m != 'm02' or S[m].get(d + '_zero')))
    if 'z' in tags:
        for d in DEFECTS.get(m, D_ALL):
            if ready(d) and not archived_zero(m, d, S): zero_cell(m, d, host0, S, calc)
    if 'hosts' in tags:
        for t in ('c1', 'e1'): strained_host(m, t, host0, calc)
        return
    for t in tags:
        if t == 'z': continue
        h = strained_host(m, t, host0, calc)
        for d in DEFECTS.get(m, D_ALL):
            if not ready(d):
                print('waiting for the zero-strain cell', m, d); continue
            a0, hm, free, src = zero_cell(m, d, host0, S, calc); n = name(m, t, d)
            if not os.path.exists(os.path.join(root, n, 'meta.json')):
                pos = np.empty((len(a0), 3)); fs = set(free)
                for i, hh in enumerate(hm):
                    if hh >= 0:
                        pos[i] = h.positions[hh] + (L.mic(a0.positions[i] - host0.positions[hh], host0.cell.array)[0] if i in fs else 0.0)
                    else:
                        b0, b1 = bridge(host0, KI)[0], bridge(h, KI)[0]; pos[i] = b1 + L.mic(a0.positions[i] - b0, host0.cell.array)[0]
                at = Atoms(numbers=a0.numbers.copy(), positions=pos, cell=h.cell.array.copy(), pbc=True)
                L.new_cell(n, at, hm, free, {'member': m, 'strain': STRAIN[t], 'defect': d, 'tot_charge': Q[d], 'built_from': '%s + displacements of %s' % (name(m, t, 'host'), src)}, root=root)
            do_relax(root, n, calc, h, wall=(KI, N) if d == 'Ii175' else None)


if __name__ == '__main__':
    if os.environ.get('DEFECT_ORDER'): D_ALL = os.environ['DEFECT_ORDER'].split(',')
    L.THREADS = int(sys.argv[3]); run(sys.argv[2], json.load(open(sys.argv[4])), sys.argv[5:] or ['z', 'c1', 'e1'])
