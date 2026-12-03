"""Newton estimate of the region-relaxation energy for single-point cells (start = MACE minimum of the region)."""
import sys, json, os, time, glob
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import newton_test as nt
from ase import Atoms
A = os.environ.get('C3B_ROOT', os.path.join(os.path.dirname(__file__), '../../private/s2/c3b_private_root_2026-11-23/c3b'))
if __name__ == '__main__':
    out = sys.argv[1]; items = sys.argv[2:]
    calc = nt.MACECalculator(model_paths=nt.MODEL, device='cpu', default_dtype='float64')
    res = json.load(open(out)) if os.path.exists(out) else {}
    host = nt.parse_relax(f'{A}/raw/s2_m02_host.out.gz')
    for it in items:
        label, path, region, vac = it.split('|'); key = f'{label}@{region}'
        if key in res: continue
        t0 = time.time(); r = nt.parse_relax(path)
        free_h = json.load(open(f'{A}/regions/{region}.json'))['free']; vi = 127
        if vac == '1':
            idx = np.array(sorted(i if i < vi else i - 1 for i in free_h if i != vi)); hmap = np.array([i for i in range(233) if i != vi])
        else:
            idx = np.array(sorted(free_h)); hmap = np.arange(233)
        assert len(r['sym']) == len(hmap)
        fixed = np.setdiff1d(np.arange(len(hmap)), idx)
        d = r['xyz'][fixed] - host['xyz'][hmap[fixed]]; fr = np.linalg.solve(r['cell'].T, d.T).T; fr -= np.round(fr)
        dfix = float(np.linalg.norm(fr @ r['cell'], axis=1).max())
        at = Atoms(r['sym'], positions=r['xyz'], cell=r['cell'], pbc=True); at.calc = calc
        Fm = at.get_forces()
        H = nt.hessian(at, calc, idx); w, V = np.linalg.eigh(H); f = r['F0'][idx].ravel(); g = V.T @ f
        o = dict(n_free=int(len(idx)), fixed_atoms_max_dev_from_host_A=dfix, fmax_dft_free=float(np.linalg.norm(r['F0'][idx], axis=1).max()),
                 fmax_dft_fixed=float(np.linalg.norm(r['F0'][fixed], axis=1).max()), fmax_mace_free=float(np.linalg.norm(Fm[idx], axis=1).max()),
                 eig_min=float(w.min()), n_eig_below_0p1=int((w < 0.1).sum()))
        for cut in (0.05, 0.1, 0.2, 0.5):
            o[f'dE_newton_floor{cut}_meV'] = float(-0.5 * np.sum(g ** 2 / np.maximum(w, cut)) * 1000)
        o['wall_s'] = time.time() - t0
        res[key] = o; json.dump(res, open(out, 'w'), indent=1)
        print(key, json.dumps({k: (round(v, 2) if isinstance(v, float) else v) for k, v in o.items()}), flush=True)
