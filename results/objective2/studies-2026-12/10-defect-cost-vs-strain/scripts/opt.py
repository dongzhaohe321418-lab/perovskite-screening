"""BFGS (ASE, small steps, checkpoints) in place of FIRE inside relax_frozen: same free atoms, same stop criterion. Import before the first relaxation."""
import os, numpy as np, ase.optimize
from ase.optimize import BFGS
CKPT = {'path': None}
class SmallBFGS(BFGS):
    def __init__(self, at, logfile=None):
        super().__init__(at, logfile=logfile, maxstep=0.05); p = CKPT['path']; self.n_ = 0
        if p and os.path.exists(p):
            q = np.load(p); fixed = at.constraints[0].index if at.constraints else []
            assert q.shape == at.positions.shape and np.array_equal(q[fixed], at.positions[fixed]); at.positions = q
        def save():
            self.n_ += 1
            if p and self.n_ % 10 == 0: np.save(p + '.tmp.npy', at.positions); os.replace(p + '.tmp.npy', p); print(os.path.basename(os.path.dirname(p)), self.n_, '%.4f %.5f' % (np.linalg.norm(at.get_forces(), axis=1).max(), at.get_potential_energy()), flush=True)
        self.attach(save, interval=1)
ase.optimize.FIRE = SmallBFGS
