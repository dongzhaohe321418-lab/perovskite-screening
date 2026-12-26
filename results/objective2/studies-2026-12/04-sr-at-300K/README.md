# 04. Does Sr still repel the vacancy at 300 K?

**Answer (runs with the potential; energies checked by DFT in four of the eight hosts).** Yes: +127 meV (95 % interval 110 to 143, eight hosts). The line fixed beforehand was 52 meV.

| estimate | mean over 8 hosts, meV | 95 % interval |
|---|---|---|
| **primary: mean energy gaps, both ends** | **127** | 110 to 143 |
| Bennett, one near and one far site | 141 | 121 to 162 |
| second-order formula, vacancy run only | 113 | 91 to 135 |
| primary, 4 new hosts alone | 133 | 99 to 166 |
| primary, without m06 | 124 | 106 to 141 |

The method therefore adds about ±15 meV beside the statistical interval. All estimates pass the line.

**Heat.** 300 K minus 0 K is −4 meV [−54, +46], and −23 [−52, +7] without m06. It is not shown that heat weakens the repulsion. In m06 the 0 K value (23 meV) was spoiled by one FA ion frozen in the wrong direction; at 300 K the FA ions turn and m06 gives 149 meV.

**How it was done.** A first round in four hosts gave +109 [57, 162] and is superseded. The second round added four hosts and more Sr runs. Its rules ([`PRESPEC2.md`](PRESPEC2.md)) were fixed before the new runs but after the first result was known; they change the primary estimate, because the variance in the old
formula is noisy. A note on temperature was added to them after the energies had been read.

**Temperature.** The first round seemed too cool (280 to 294 K). A test on 16 runs shows a reading error of the light atoms at a 3 fs step: in the middle of the step H reads 300 K (`temp_test.py`, `run/tt*.npz`).

**Limits.** 3.5 ps per vacancy run and 2 ps per Sr run, fixed cell, one vacancy position per host.

**DFT check: passed.** In eight snapshots from four hosts (m02, m12, m16, m26), Sr near minus Sr far is 115.5 meV in DFT and 120.5 meV in the potential. The RMS error is 18.2 meV, the largest 31. Limits fixed beforehand: 25 meV for the mean, 40 for the RMS. This tests the energies, not whether the runs are long enough ([`dft-check/`](dft-check/)).

**Files.** [`RESULT.md`](RESULT.md) (full result, both rounds), [`PRESPEC.md`](PRESPEC.md) and [`PRESPEC2.md`](PRESPEC2.md) (rules), `run/` (energies and positions along each run, `round2_table.json` by host), `results_round2.txt`, `sr300_by_host.csv` (first round).
`python analyse2.py run` recomputes the result (needs numpy, scipy and ase); `python ../check_dft.py` recomputes the DFT check. `md_gap.py` makes the runs (`md_gap_v1.py`: first round).
