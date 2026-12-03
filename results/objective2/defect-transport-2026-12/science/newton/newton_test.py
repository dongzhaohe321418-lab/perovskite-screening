"""One-step Newton estimate of the DFT relaxation energy of a region, from DFT forces at the start geometry and the
Hessian of a potential on the free atoms: dE = -1/2 F^T H^-1 F. Test against archived DFT relaxations (start = MACE geometry)."""
import sys, re, json, gzip, os, time
import numpy as np, torch
torch.set_num_threads(4)
torch.serialization.add_safe_globals([slice])
_tl = torch.load
torch.load = lambda *a, **k: _tl(*a, **{**k, 'weights_only': False})   # project foundation model, sha256 01bfe221...
from ase import Atoms
from mace.calculators import MACECalculator
RY = 13.605693122994; BOHR = 0.529177210903; FCONV = RY / BOHR
MODEL = os.environ.get('MACE_MODEL_PATH', '20231203mace128L1_epoch199model')

def parse_relax(path):
    s = (gzip.open(path, 'rt', errors='replace') if path.endswith('.gz') else open(path, errors='replace')).read()
    nat = int(re.search(r'number of atoms/cell\s+=\s+(\d+)', s).group(1))
    alat = float(re.search(r'lattice parameter \(alat\)\s+=\s+(\d+\.\d+)', s).group(1)) * BOHR
    cell = np.array([[float(x) for x in m] for m in re.findall(r'a\(\d\) = \(\s*(-?\d+\.\d+)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)\s*\)', s)[:3]]) * alat
    pos = re.findall(r'^\s+(\d+)\s+(\w+)\s+tau\(\s*\d+\) = \(\s*(-?\d+\.\d+)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)\s*\)', s, re.M)[:nat]
    sym = [re.sub(r'\d+$', '', p[1]) for p in pos]; xyz = np.array([[float(v) for v in p[2:]] for p in pos]) * alat
    e = [float(x) for x in re.findall(r'^!\s+total energy\s+=\s+(-?\d+\.\d+)', s, re.M)]
    fr = re.findall(r'atom\s+(\d+) type\s+(\d+)\s+force =\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)', s)[:nat]
    F0 = np.array([[float(v) for v in f[2:]] for f in fr]) * FCONV
    return dict(sym=sym, xyz=xyz, cell=cell, E=e, F0=F0, converged='bfgs converged' in s)

def free_from_input(path):
    s = open(path).read(); blk = s.split('ATOMIC_POSITIONS')[1].split('\n')[1:]
    free = []
    for i, l in enumerate(blk):
        t = l.split()
        if len(t) < 4 or not re.match(r'^[A-Z]', t[0]): break
        free.append(not (len(t) >= 7 and t[4:7] == ['0', '0', '0']))
    return np.array(free)

def hessian(atoms, calc, idx, h=0.01):
    n = len(idx); H = np.zeros((3 * n, 3 * n)); a = atoms.copy(); a.calc = calc; p0 = a.get_positions()
    for k, i in enumerate(idx):
        for c in range(3):
            fs = []
            for sgn in (+1, -1):
                p = p0.copy(); p[i, c] += sgn * h; a.set_positions(p); fs.append(a.get_forces()[idx].ravel())
            H[:, 3 * k + c] = -(fs[0] - fs[1]) / (2 * h)
    return 0.5 * (H + H.T)

if __name__ == '__main__':
    out = sys.argv[1]; items = sys.argv[2:]
    calc = MACECalculator(model_paths=MODEL, device='cpu', default_dtype='float64')
    res = json.load(open(out)) if os.path.exists(out) else {}
    for it in items:
        label, outp, inp = it.split('|')
        if label in res: continue
        t0 = time.time(); r = parse_relax(outp); free = free_from_input(inp); idx = np.where(free)[0]
        assert len(free) == len(r['sym'])
        at = Atoms(r['sym'], positions=r['xyz'], cell=r['cell'], pbc=True); at.calc = calc
        Fm = at.get_forces()
        H = hessian(at, calc, idx)
        w, V = np.linalg.eigh(H); f = r['F0'][idx].ravel(); g = V.T @ f
        d = dict(n_free=int(len(idx)), dE_true_meV=(r['E'][-1] - r['E'][0]) * RY * 1000, n_config=len(r['E']), converged=r['converged'],
                 fmax_dft_free=float(np.linalg.norm(r['F0'][idx], axis=1).max()), fmax_mace_free=float(np.linalg.norm(Fm[idx], axis=1).max()),
                 eig_min=float(w.min()), n_eig_below_0p1=int((w < 0.1).sum()), n_eig_below_0p5=int((w < 0.5).sum()))
        for cut in (0.0, 0.05, 0.1, 0.2, 0.5, 1.0):
            m = w > max(cut, 1e-6)
            d[f'dE_newton_cut{cut}_meV'] = float(-0.5 * np.sum(g[m] ** 2 / w[m]) * 1000)
            d[f'dE_newton_floor{cut}_meV'] = float(-0.5 * np.sum(g ** 2 / np.maximum(w, max(cut, 1e-3))) * 1000)
        d['wall_s'] = time.time() - t0
        np.savez_compressed(os.path.join(os.path.dirname(out), f'H_{label}.npz'), H=H, idx=idx, f=f)
        res[label] = d; json.dump(res, open(out, 'w'), indent=1)
        print(label, json.dumps({k: (round(v, 2) if isinstance(v, float) else v) for k, v in d.items()}), flush=True)
