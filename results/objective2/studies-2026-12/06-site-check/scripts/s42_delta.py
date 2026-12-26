#!/usr/bin/env python3
"""Force-corrected relaxation: E'(x) = E_MACE(x) - dF.(x - x0), dF = F_DFT(x0) - F_MACE(x0) on the free atoms, minimised from x0
with a restraint k/2 |x - x0|^2 (the constant dF holds only near x0; k is set on the finished m30 relaxations). The gain excludes the restraint.
  s42_delta.py <DFT .out of the point at x0> <geometry x0 .extxyz> <free indices .json> <out .extxyz>
Prints the predicted DFT energy gain E'(x*) - E'(x0). A DFT point at x* then replaces the prediction. No DFT is run here."""
import sys, os, re, gzip, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, s3lib as L
from ase.calculators.calculator import Calculator, all_changes
RYB = 13.605693122994 / 0.529177210903


def dft_forces(p, nat):
    t = gzip.open(p, 'rt').read() if p.endswith('.gz') else open(p).read(); assert 'JOB DONE' in t
    f = re.findall(r'^\s+atom\s+(\d+)\s+type\s+\d+\s+force =\s+(\S+)\s+(\S+)\s+(\S+)', t, re.M)[:nat]; assert [int(x[0]) for x in f] == list(range(1, nat + 1))
    return np.array([[float(v) for v in x[1:]] for x in f]) * RYB


class Corrected(Calculator):
    implemented_properties = ['energy', 'forces']

    def __init__(self, base, x0, dF, k=0.):
        super().__init__(); self.base, self.x0, self.dF, self.k = base, x0.copy(), dF, k

    def calculate(self, atoms=None, properties=('energy',), system_changes=all_changes):
        super().calculate(atoms, properties, system_changes); a = atoms.copy(); a.set_constraint(); a.calc = self.base
        u = atoms.positions - self.x0
        self.results = {'energy': a.get_potential_energy() - float((self.dF * u).sum()) + 0.5 * self.k * float((u * u).sum()), 'forces': a.get_forces() + self.dF - self.k * u}


def run(out, at, free, fmax=0.015, steps=500, base=None, k=0.):
    from ase.optimize import LBFGS
    from ase.constraints import FixAtoms
    base = base or L.mace_calc()[0]; F = dft_forces(out, len(at)); a = at.copy(); a.set_constraint(); a.calc = base; Fm = a.get_forces(); E0 = a.get_potential_energy()
    fr = np.zeros(len(at), bool); fr[list(free)] = True; dF = np.where(fr[:, None], F - Fm, 0.); b = at.copy(); b.set_constraint(FixAtoms(np.flatnonzero(~fr))); b.calc = Corrected(base, at.positions, dF, k)
    o = LBFGS(b, logfile=os.environ.get('DLOG'), maxstep=0.05); ok = o.run(fmax=fmax, steps=steps); u = b.positions - at.positions; gain = float(b.get_potential_energy() - E0) - 0.5 * k * float((u * u).sum()); dr = np.linalg.norm(b.positions - at.positions, axis=1)
    rec = dict(steps=o.get_number_of_steps(), converged=bool(ok), predicted_gain_meV=1000 * gain, fmax_dft_free=float(np.linalg.norm(F[fr], axis=1).max()), fmax_mace_free=float(np.linalg.norm(Fm[fr], axis=1).max()), max_dr_A=float(dr.max()), atom_max=int(dr.argmax()))
    x = at.copy(); x.set_constraint(); x.positions[:] = b.positions; return x, rec


if __name__ == '__main__':
    at = L.load_s46().read_cell(sys.argv[2]); free = json.load(open(sys.argv[3])); free = free['free'] if isinstance(free, dict) else free
    x, r = run(sys.argv[1], at, free); L.load_s46().write_cell(sys.argv[4], x); json.dump(r, open(sys.argv[4] + '.json', 'w'), indent=1); print(r)
