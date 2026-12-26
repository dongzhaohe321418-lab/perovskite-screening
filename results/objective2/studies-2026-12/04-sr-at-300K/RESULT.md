# Sr and the iodide vacancy at 300 K: final result (round 2, 2026-12-26)

**Sr still repels the iodide vacancy at 300 K: +127 meV near minus far, 95 % 110 to 143, 8 hosts. The rule fixed beforehand (lower limit above 52 meV)
is met with a wide margin.** Rules: PRESPEC2.md. Numbers: results_round2.txt, run/round2_table.json.

| Host | 300 K, primary | Bennett (one near, one far site) | Second-order formula | Halves | 0 K, ORB |
|---|---|---|---|---|---|
| m02 | 118.2 | 136.5 | 109.2 | 111.8 / 124.7 | 160.9 |
| m06 (new) | 149.0 | 158.0 | 121.0 | 162.8 / 135.3 | 23.0 |
| m12 | 149.2 | 126.1 | 155.8 | 138.4 / 160.0 | 118.7 |
| m16 | 108.1 | 107.2 | 90.7 | 115.8 / 100.4 | 122.6 |
| m22 (new) | 117.4 | 145.3 | 125.9 | 115.9 / 118.9 | 159.7 |
| m23 (new) | 111.5 | 137.3 | 85.4 | 133.8 / 89.3 | 151.2 |
| m26 | 108.8 | 131.1 | 81.6 | 82.7 / 135.0 | 166.4 |
| m32 (new) | 152.2 | 189.6 | 137.0 | 147.8 / 156.7 | 144.6 |
| **mean (95 %)** | **126.8 (110.4 to 143.3)** | 141.4 (121.0 to 161.8) | 113.3 (91.2 to 135.4) | 126.1 / 127.5 | |

- **Independent repeat:** the 4 new hosts alone give 132.5 (99.0 to 166.0). Without m06: 123.6 (106.1 to 141.1).
- **Choice of estimate:** the three methods span 113 to 141 meV, so about +-15 meV of method uncertainty sits beside the statistical interval.
  All three pass the 52 meV line.
- **m06:** its 0 K value was spoiled by one FA cation frozen in the wrong direction. At 300 K the cations turn and m06 behaves like the others.
- **0 K against 300 K:** paired difference -4.1 (-54.5 to 46.3); without m06 -22.7 (-52.2 to 6.8). Neither excludes 0: do not say that heat weakens it.
- **Temperature, settled:** the low readings of round 1 were a reading error. In 16 continued runs the mid-step temperature is 300 K for H, 301 K for C and N
  and 294 +- 5 K for I, Pb and Sr, while the full-step reading of the same runs is 275 and 273 K for the light atoms (temp_test.py; theory in PRESPEC2.md).
  The 1.5 fs run planned for this was too short to decide it (H 263 K); its near-far gap, 147 meV, is close to the 154 meV of the 3 fs run.
- **Vacancy:** it stayed on its site in every run.
- **DFT:** 8 frames of m02, m12, m16 and m26 (next section). The 4 new hosts have no DFT at 300 K.
- **Limits:** 3.5 ps per vacancy run and 2 ps per Sr run, fixed cell, one vacancy position per host, neutral ORB model without explicit charge.

---

# Round 1 (4 hosts), kept as reported on 25 December. The estimate and the temperature remarks are superseded by round 2.

**Verdict by the rule fixed beforehand: the repulsion survives, but the margin over the 52 meV line is small.**

| Host | 0 K, ORB (archived) | 300 K, stage 1 | 300 K, exponential average | Halves of the run | Bennett, one near and one far site |
|---|---|---|---|---|---|
| m02 | 160.9 | 109.2 | 125.9 | 132.6 / 107.8 | 137 |
| m12 | 118.7 | 155.8 | 139.0 | 132.7 / 171.7 | not run |
| m16 | 122.6 | 90.7 | 111.4 | 65.5 / 118.6 | 107 |
| m26 | 166.4 | 81.6 | 130.1 | 119.8 / 47.7 | not run |
| mean | 142.2 | **109.3 (95 % 56.8 to 161.9)** | 126.6 | 112.7 / 111.5 | 122 |

Values in meV, Sr next to the vacancy minus Sr far from it, positive = repulsion. All eight near sites are above the far mean (+35 to +192).

**Checks**
- Stage 1 against stage 2, same pair of sites: m02 134 against 137, passes. m16 51 against 107, fails the 30 meV limit. By the rule the Bennett value
  is the one to quote for m16; the second-order estimate was too low there. Bennett covers 2 hosts and 2 sites each, so it has no useful interval of its own.
- Halves: the means agree (112.7, 111.5). Single hosts do not always: m16 differs by 53 and m26 by 72 meV, above 40.
- Temperature: run means 280 to 294 K. m02 (288), m12 (280) and m26 (284) miss the 300 +- 10 K rule. In stage 2, H reads 281 K and I 309 K, which is
  what a 3 fs step does to the kinetic reading of stiff N-H and C-H motion; I take this as a reading error, but it was not tested with a shorter step.
- Second model (ORB mpa, 8 frames per host, same frames): near minus far gap 134 against 148 meV; per-frame difference 13 to 18 meV RMS.
- The vacancy never moved; no bonds to a wrong site were seen in the empty-site census. FA cations did turn: 57 of 76 changed axis by more than 45 degrees in 2.7 ps.

**What it does not show.** Whether 300 K weakens the repulsion: 109 or 122 against 142 lies inside the interval. Runs are 3.5 ps in a fixed cell at one
vacancy position per host.

**DFT check of 300 K frames (26 Dec, 16 single points, 1.68 node-h): passed.** Same frame, Sr near minus Sr far, 8 frames in 4 hosts.
Mean DFT 115.5, ORB 120.5 meV; mean error 5.0 (limit 25), RMSE 18.2 (limit 40), largest single error 31 meV; force RMSE 54 meV/A (benchmark note: below about 60).
Frame values run from -20 to 278 meV in DFT and ORB follows them (dft-check/dft_result.txt).
The DFT check covers the energies of the frames, not the sampling: the length of the runs and the spread between hosts remain the main uncertainty.

Files: PRESPEC.md (rules and one amendment), md_gap.py, analyse.py, recheck_mpa.py, results.txt, run/.
