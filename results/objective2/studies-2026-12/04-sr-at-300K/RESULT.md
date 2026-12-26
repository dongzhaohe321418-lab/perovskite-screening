# Sr and the iodide vacancy at 300 K: result (2026-12-25; DFT check added 2026-12-26)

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
