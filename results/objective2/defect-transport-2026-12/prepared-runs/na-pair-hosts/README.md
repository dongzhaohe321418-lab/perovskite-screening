# Pair test in hosts m12, m16 and m26

Reading rules: [`PRESPEC.md`](PRESPEC.md), fixed before any DFT run of these cells. Nothing here has been run in DFT unless an
`outputs/` folder is present. `PRESPEC.md` refers to `paper-figures/na_threshold_model.py`; in this repository that file is
[`../../figures-2026-12-25/na_threshold_model.py`](../../figures-2026-12-25/na_threshold_model.py).

**Run.** Copy `inputs/` and `scripts/queue_pairs.sh` to the work directory (`W`, default `/data/work/s6_pairs/`) and start
`CAP_H=3 nohup bash queue_pairs.sh &`. One `pw.x` at a time, 64 ranks. The queue checks `inputs/SHA256SUMS` first.
Expected: about 6 min per cell, about 2.1 node-hours for the 21 cells.

**Read.** `scripts/analyse_pairs.py <folder with the unpacked batches b4, b6, b8 and the new outputs> <folder with the archived
c3b single points>`. The batches are in [`../../qe/`](../../qe/). The c3b single points of the host, vacancy and Sr cells are in
the private c3b archive; only those of m02 (host, VB124, VB136) are public, in `../../qe/references/`. On the m02 data the
script returns the archived values −523.3 (pair), −297.8 (sum of singles) and −225.5 meV (excess).

**Build.** `scripts/s31_pairs_hosts.py` and `scripts/s32_pack_pairs.py` are kept as the record of how the cells were made. They
import modules of the private script archive and do not run from this repository alone. Relaxed geometries: `geometries.tar.gz`.
