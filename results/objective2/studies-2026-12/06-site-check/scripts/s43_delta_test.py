"""Force-corrected relaxation tested on the finished m30 DFT relaxations: gain predicted from the first DFT point alone, against the DFT gain."""
import sys, os, gzip, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, s42_delta as DL, s3lib as L, tempfile
L.THREADS = 2; R = '/home/user/repo/results/objective2/s2/c2/raw/'; L.load_s46(); L.mace_calc()
from mace.calculators import mace_mp
base = mace_mp(model='medium', device='cpu', default_dtype='float32')
for c in sys.argv[1:]:
    t = gzip.open(R + 's2r_m30_%s.p1.in.gz' % c, 'rt').read(); rows = [x.split() for x in t[t.index('ATOMIC_POSITIONS'):].split('\n')[1:] if len(x.split()) >= 4]
    host = L.load_s46().read_cell('PROJECT_FILES/m30-na-bi-relax/refs/s2_m30_host.relaxed.extxyz'); at = DL.L.Atoms([r[0] for r in rows], positions=[[float(v) for v in r[1:4]] for r in rows], cell=host.cell.array, pbc=True)
    free = [i for i, r in enumerate(rows) if r[4:7] != ['0', '0', '0']]
    for k in (1.0, 0.3):
     x, r = DL.run(R + 's2r_m30_%s.p1.out.gz' % c, at, free, fmax=0.03, steps=120, base=base, k=k)
     f = L.load_s46().read_cell('PROJECT_FILES/m30-na-bi-relax/refs/s2r_m30_%s.final.extxyz' % c); d = lambda a, b: float(np.sqrt((L.mic(a.positions - b.positions, host.cell.array)[free] ** 2).sum(1).mean()))
     r.update(cell=c, k=k, rms_start_to_dft=d(at, f), rms_corrected_to_dft=d(x, f)); print(json.dumps(r), flush=True)
