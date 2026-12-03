# CL_TWO_MINIMA_MACE: is the collapsed Cl position a second minimum? (MACE only, post hoc)

Date: 2026-11-27. Follow-up to "Unknown 4" of `M06_DIAGNOSIS.md`. Nothing here changes the evaluation E. **Every energy computed here is a zero-shot MACE-MP-0 energy. No DFT calculation was run and no DFT value is estimated.** The only DFT numbers quoted are E's own e_h(j) at the archived geometries.

## Done less than asked, and departures

- **Test A covers a sample, test B the full set.** My cost estimate before running (below) put the full set above three hours, so the first test (A) was run on the 5 collapsed cells and a seeded sample of 15 of the other 50 (seed 20261126), as instructed. It then took 25 minutes. Because test A turned out to be a weak test, I spent the remaining time on a stronger one (B) for **all 55 cells** instead of completing A for the other 35. Statements about test A alone rest on 15 of 50 bridging cells and are marked as such.
- **Threads: 4, not the campaign's 6** (laptop limit); the control of Task 1 reproduces the archive exactly at 4 threads.
- **One further step was held by the platform's safety check** (the launch of test B). It was not re-issued until the user approved it on request.
- **Only D+V cells were tested**, as asked. The D cells (Cl without vacancy) show an analogous off-centre position in some cases (s(D) < −0.4 Å in 5 of the 64 first-shell quartets, diagnosis C4) and were not examined; the far-site cells were not re-relaxed.
- The Y_h values of section 5 under "every D+V cell takes its lower minimum" use the archived D, V, host and far-site energies unchanged.
- Light bookkeeping was done while MACE runs were in progress; every MACE run was the only compute process of this task.

## Verdict

1. **In MACE the Cl position of a first-shell D+V cell is single-valued in 50 of the 55 cells.** From a start with the Pb–Cl–Pb triad arranged as in the other state, 47 of the 50 bridging cells return to their archived position and 3 of the 5 collapsed cells collapse again.
2. **Where a second position exists (5 cells), MACE finds the two nearly degenerate and unseparated.** The energy differences are −5.3, −3.7, −2.1, +1.1 and +19.5 meV (other minus archived), and the highest point of the interpolated path lies 0.0 to 4.6 meV above the higher end. The four small differences are of the size of the residual that a re-relaxation into the same position gains (0.1 to 6.0 meV).
3. **Taking the lower minimum everywhere changes the MACE Y_h(Cl) of a host by at most 0.66 meV** (mean over hosts −6.20 → −6.40 meV). In MACE, therefore, the Cl site scatter is not an artefact of unmatched minima. **This does not settle the question for DFT**: at the archived geometries DFT places the five collapsed cells 45 to 112 meV lower, relative to MACE, than MACE does, so DFT may separate the two positions where MACE does not. The single points that would decide are listed in section 6.

## 1. Cells, definitions, cost

- **Cells.** The Cl first-shell D+V cells of the seven hosts valid for Cl (m02, m16, m12, m32, m26, m22, m23): 55 (the quartets with an e_h(j) formed by E).
- **Coordinate.** s = d(Cl–Pb_b) − d(Cl–Pb_a), where Pb_a is the Pb bonded to the vacancy iodide I127 (Pb124 or Pb136) and Pb_b the other Pb neighbour of the site. "Collapsed": s > 0.7 Å (5 cells: m16 X102, m26 X53, m22 X102, m23 X125, m23 X126; Cl–Pb_a 2.66 to 2.81 Å, Cl–Pb_b 3.67 to 4.02 Å). "Bridging": the other 50 (Cl–Pb_a 2.78 to 3.34 Å, Cl–Pb_b 2.86 to 3.37 Å).
- **What the two states are** (`cl2/out/cl_geometry.csv`). Relative to the vacancy cell, in a bridging cell both Pb close in on Cl by about 0.30 Å each (Pb_a···Pb_b 6.50 → 5.91 Å on average). In a collapsed cell only Pb_a does (0.25 Å); Pb_b stays (0.05 Å) and Cl moves 0.26 Å towards Pb_a (Pb_a···Pb_b 6.56 → 6.36 Å).
- **Protocol.** Every relaxation uses the project's `relax_frozen` (scripts/46 at e5883d5), the cell's archived free region, FIRE to 0.01 eV/Å, zero-shot MACE-MP-0 loaded by the project's `load_mace`, float64, 4 threads; every end state is validated with the project's `validity('DV')` against the archived V cell (check 5 read invariantly). A second position is counted when |s(final) − s(archived)| ≥ 0.25 Å.
- **Cost, stated before running.** The archived D+V relaxations of the 55 cells took 11 554 FIRE steps in total (4902 for a 5 + 15 sample). At the measured 0.96 s per step that is 3.1 hours if a new relaxation is as long as the archived one, and I expected longer ones; hence the sample for test A. **Actual cost:** test A 1363 steps, 25 min; test B 6562 steps, 2.0 h (50 cells); test B reversed 733 steps, 14 min (5 cells); plus 11 single points per interpolated path.

## 2. Constructed starts

- **Test A, bridging cell → collapsed start (15 sampled cells).** Only the Cl atom is moved, parallel to the Pb_b→Pb_a axis, until d(Cl–Pb_a) = 2.729 Å, the mean of the five collapsed cells. These starts reach s = 0.24 to 0.83 Å only, because Pb_b is left close to Cl: a weak test.
- **Test A, collapsed cell → bridging start (5 cells).** Cl is put back at its builder position (its position in the archived start geometry); everything else stays as relaxed.
- **Test B, bridging cell → collapsed start (all 50).** The whole triad is transplanted: Pb_a, Pb_b and Cl are placed at their positions in the relaxed V cell (Cl at the iodide's) plus the mean displacements of the five collapsed cells along the cell's own Pb_b→Pb_a axis (Pb_a −0.247 Å, Pb_b −0.046 Å, Cl +0.263 Å); every other atom keeps its archived relaxed position. Start s = 0.75 to 1.04 Å, 11.5 to 143.1 meV above the archived cell.
- **Test B reversed, collapsed cell → bridging start (5 cells).** The same with the mean displacements of the 50 bridging cells (Pb_a −0.302 Å, Pb_b +0.297 Å, Cl −0.018 Å). Start s = 0.17 to 0.23 Å, 22.6 to 69.1 meV above the archived cell.
- **Paths.** Where an end state differs from the archived one, 11 MACE single points along an interpolated path between the two (inorganic atoms linear, molecules as rigid bodies); for the five collapsed cells also between the archived start and the archived relaxed geometry.

## 3. Results

**The five collapsed cells.**

| cell | archived state, s (Å) | test A (Cl back at its builder position): start s, start energy (meV) → final s, steps, E − E_arch (meV) | test B reversed (triad as in bridging cells): start s, start energy (meV) → final s, steps, E − E_arch (meV), valid | archived relaxation from the builder start: energy (meV), monotonic | bridging minimum found |
|---|---|---|---|---|---|
| m16 X102 | collapsed, 0.96 | 0.42, +80.7 → 0.87, 93, -0.96 | 0.19, +69.1 → 0.81, 185, -2.13, no (check 5) | -203, yes | no |
| m26 X53 | collapsed, 1.05 | 0.58, +66.8 → 1.01, 97, -1.60 | 0.23, +31.3 → 0.22, 111, -2.13, yes | -197, yes | yes |
| m22 X102 | collapsed, 0.97 | 0.61, +34.4 → 0.92, 80, -2.05 | 0.22, +44.0 → 0.88, 115, -2.85, yes | -180, yes | no |
| m23 X125 | collapsed, 1.31 | 0.51, +129.3 → 1.30, 165, -4.60 | 0.17, +63.7 → 1.29, 257, -6.02, yes | -196, yes | no |
| m23 X126 | collapsed, 0.95 | 0.55, +39.4 → 0.79, 56, -0.06 | 0.22, +22.6 → 0.41, 65, 1.15, yes | -176, yes | yes |

- The archived relaxations themselves ran downhill without a barrier from the builder start to the collapsed state (176 to 203 meV, monotonic along the interpolated path in all five).
- With only Cl put back (test A), all five collapse again. With the whole triad put in the bridging arrangement (test B reversed), three collapse again and two stay bridging: m26 X53 and m23 X126.
- One re-relaxed cell (m16 X102, collapsed again) fails check 5 on one gated inorganic atom (0.26 Å against the bound of 0.25 Å); the archived cell passes.

**The 50 bridging cells.**
- **Test A (15 sampled cells, provisional for the 50):** all 15 return; the final s lies within 0.05 Å of the archived s; no collapsed end state; E − E_arch = −2.60 to −0.94 meV.
- **Test B (all 50):** 47 return to the archived Cl position (|Δs| median 0.04 Å, at most 0.25 Å), ending 0.19 to 5.49 meV below the archived cell (mean 3.15, SD 1.18). 3 end elsewhere. All 50 end states are valid.
- Seven of the 47 drift by more than 0.1 Å in s while staying within 0.25 Å (m02 X49, m02 X53, m16 X126, m32 X137, m26 X90, m26 X125, m22 X137); m16 X126 moves from 0.60 to 0.85 Å, across the 0.7 Å line, with 2.9 meV. The coordinate is soft, not bistable, in these cells.

**The five cells with a second position.**

| cell | archived state, s (Å) | other position, s (Å) | E(other) − E(archived) (meV) | highest point of the interpolated path above the higher end (meV) | other state valid | V cell d(I–Pb_b) (Å) | archived MACE e_h (meV) | E's DFT e_h at the archived geometry (meV) |
|---|---|---|---|---|---|---|---|---|
| m02 X125 | bridging, 0.44 | 1.00 | -5.30 | 0.02 | yes | 3.390 | 52.1 | 50.4 |
| m26 X53 | collapsed, 1.05 | 0.22 | -2.13 | 4.60 | yes | 3.435 | 6.8 | -84.6 |
| m22 X90 | bridging, -0.15 | 0.73 | -3.74 | 1.83 | yes | 3.353 | -0.4 | 88.4 |
| m22 X125 | bridging, -0.41 | 0.68 | +19.51 | 0.12 | yes | 3.377 | 5.9 | 50.5 |
| m23 X126 | collapsed, 0.95 | 0.41 | +1.15 | 0.56 | yes | 3.440 | -2.4 | -56.1 |

- The second position is lower in three cells and higher in two. Four of the five differences are within ±5.3 meV; cells that return to their archived position gain 0.1 to 6.0 meV merely by being relaxed again, so these differences are not resolved.
- m22 X125 is the exception: its other position lies 19.5 meV higher and is separated from the archived one by 0.1 meV along the path, that is, by nothing; it is a stop on a slope, not a minimum worth the name.
- No pair of positions is separated by more than 4.6 meV along the interpolated path (an upper bound on the barrier). "Barrier-free" in the sense asked: yes for m02 X125, m22 X125 and m23 X126 (below 0.6 meV), nearly so for m22 X90 (1.8 meV) and m26 X53 (4.6 meV).

## 4. What decides the state in MACE: the vacancy cell

- The five collapsed cells are exactly the cells in which the iodide to be replaced already sits far from Pb_b in the relaxed vacancy cell: d(I–Pb_b) = 3.435 to 3.489 Å, against 3.249 to 3.403 Å in the 50 bridging cells. The two sets do not overlap (gap 0.033 Å; a post hoc threshold on n = 55, so its exact value is not established).
- The bridging cells nearest that line are the soft ones: m16 X126 (3.403 Å; drifts to s = 0.85), m02 X49 (3.402 Å; drifts to 0.47), m02 X125 (3.390 Å; second position at s = 1.00).
- Reading: in MACE the collapse is a deterministic response to the start geometry. Where the vacancy has already pulled the iodide towards its under-coordinated Pb, the smaller Cl put in its place cannot hold both Pb and stays with Pb_a. It is not one of two minima chosen by the accident of a relaxation, with the two exceptions of section 3.

## 5. MACE e_h(j) and Y_h(Cl) if every D+V cell took its lower minimum

e_h(j) = E_b(j) − mean of the two far-site E_b of the host; Y_h = mean of e_h(j) over the eight first-shell sites (this formula reproduces E's DFT Y_h of the seven hosts to 0.005 meV). Two variants: V1 counts only a change of position (section 3, where the other position is lower); V2 takes the lowest MACE energy found for the cell by any test, residual relaxation included.

**MACE Y_h(Cl) per host (meV).**

| host | archived | V1: a change of position only | V2: lowest energy found, residual included |
|---|---|---|---|
| m02 | 1.08 | 0.42 | -2.30 |
| m16 | -8.72 | -8.72 | -11.69 |
| m12 | -9.98 | -9.98 | -12.52 |
| m32 | -5.14 | -5.14 | -8.97 |
| m26 | -2.25 | -2.55 | -5.79 |
| m22 | -1.75 | -2.21 | -4.58 |
| m23 | -16.65 | -16.65 | -19.60 |
| mean over the seven hosts (SD) | -6.20 (6.05) | -6.40 (5.83) | -9.35 (5.86) |

**MACE e_h(j) of the cells that change under V1.**

| cell | archived MACE e_h (meV) | V1 (meV) |
|---|---|---|
| m02 X125 | 52.09 | 46.79 |
| m26 X53 | 6.76 | 4.63 |
| m22 X90 | -0.45 | -4.18 |

- **V1:** 3 of 55 e_h(j) change, by at most 5.30 meV; no host's Y_h changes by more than 0.66 meV; the SD of e_h(j) over the 55 is 20.51 → 20.21 meV.
- **V2 is not a correction but a bound.** It lowers all 55 values by 0.1 to 6.0 meV because every re-relaxed D+V cell ends slightly lower, while the D, V, host and far-site cells of the same quartets were not re-relaxed and would gain similar amounts. It shows that residual relaxation at the 0.01 eV/Å criterion can move a MACE Y_h by up to 3.8 meV.
- All values of the 55 cells are in [cl_two_minima_table.csv](cl_two_minima_table.csv) (`e_h_mace_archived_meV`, `e_h_mace_V1_meV`, `e_h_mace_V2_meV`).

## 6. What MACE cannot say, and the DFT single points that would

- **MACE and DFT disagree most exactly at the collapsed geometries.** At the archived geometries the MACE e_h of the five collapsed cells are −58.8, +6.8, −27.3, −48.1 and −2.4 meV, while E's DFT e_h are −112.6, −84.6, −72.4, −160.1 and −56.1 meV: MACE − DFT = +45 to +112 meV. For the 50 bridging cells MACE − DFT is −15.2 ± 18.6 meV. A potential that finds the two positions degenerate within a few meV, while DFT single points on its own geometries place the collapsed ones lower by tens of meV relative to it, cannot be used to rule out that DFT prefers the collapsed position more widely.
- **Hence the conclusion of this note is limited to MACE.** Whether the 50 bridging Cl cells are the under-relaxed ones at DFT level (which would move the Cl class of E) remains open.

**DFT single points needed** (unchanged settings, charge +1; each compared with the archived DFT energy of the same D+V cell, which exists):

| geometry (in the geometries archive) | cell | what it is | MACE energy against the archived D+V cell (meV) |
|---|---|---|---|
| `cl2/cells/s2y_m02_Cl125_collB/relaxed.extxyz` | m02 Cl X125 | relaxed other position (bridging → s 1.00 Å) | -5.30 |
| `cl2/cells/s2y_m26_Cl53_bridgeB/relaxed.extxyz` | m26 Cl X53 | relaxed other position (collapsed → s 0.22 Å) | -2.13 |
| `cl2/cells/s2y_m22_Cl90_collB/relaxed.extxyz` | m22 Cl X90 | relaxed other position (bridging → s 0.73 Å) | -3.74 |
| `cl2/cells/s2y_m22_Cl125_collB/relaxed.extxyz` | m22 Cl X125 | relaxed other position (bridging → s 0.68 Å) | +19.51 |
| `cl2/cells/s2y_m23_Cl126_bridgeB/relaxed.extxyz` | m23 Cl X126 | relaxed other position (collapsed → s 0.41 Å) | +1.15 |
| `cl2/cells/s2y_m02_Cl49_collB/start.extxyz` | m02 Cl X49 | constructed collapsed start, not relaxed (s 0.91 Å); returned to s 0.47 Å in MACE | +49.8 |
| `cl2/cells/s2y_m12_Cl125_collB/start.extxyz` | m12 Cl X125 | constructed collapsed start, not relaxed (s 0.83 Å); returned to s -0.20 Å in MACE | +58.2 |
| `cl2/cells/s2y_m16_Cl126_collB/start.extxyz` | m16 Cl X126 | constructed collapsed start, not relaxed (s 0.97 Å); returned to s 0.84 Å in MACE | +32.0 |
| `cl2/cells/s2y_m22_Cl137_collB/start.extxyz` | m22 Cl X137 | constructed collapsed start, not relaxed (s 0.96 Å); returned to s 0.27 Å in MACE | +65.0 |
| `cl2/cells/s2y_m23_Cl137_collB/start.extxyz` | m23 Cl X137 | constructed collapsed start, not relaxed (s 0.95 Å); returned to s 0.36 Å in MACE | +51.0 |
| `cl2/cells/s2y_m26_Cl125_collB/start.extxyz` | m26 Cl X125 | constructed collapsed start, not relaxed (s 0.95 Å); returned to s 0.62 Å in MACE | +19.9 |
| `cl2/cells/s2y_m32_Cl137_collB/start.extxyz` | m32 Cl X137 | constructed collapsed start, not relaxed (s 0.96 Å); returned to s 0.40 Å in MACE | +30.6 |

- **The first five (decisive, 5 single points)** compare, within one cell and with everything else archived, the two Cl positions that MACE finds degenerate. If DFT separates them by tens of meV in favour of the collapsed position, the fixed-geometry Cl values depend on a choice that MACE cannot make.
- **The other seven (probing, 7 single points)** are unrelaxed constructed starts, one per host (the bridging cell whose collapsed start costs least in MACE). Each is an upper bound: a DFT energy below that of the archived cell would prove a lower collapsed arrangement in DFT where MACE has none; a DFT energy above it proves nothing.
- Inputs for these twelve geometries were not written; the procedure of Task 1 (`r03_inputs.py`: archived input, positions replaced) applies unchanged.

## Not done

- Test A on the other 35 bridging cells (replaced by test B on all 50).
- No test of the D cells, of the far-site cells or of the m06 cells; no test with a tighter force criterion.
- No relaxation of the remaining atoms before the path single points; the paths are interpolations, so the heights quoted are upper bounds on barriers.
- No DFT calculation, and no pw.x inputs for the twelve geometries of section 6.
- Constructed starts use mean displacements of the other group along one axis; other routes into a second position (for example with the perpendicular offset of Cl changed) were not tried, so "no second minimum found" means "none found from these starts".

## Files

- [cl_two_minima_table.csv](cl_two_minima_table.csv): one row per cell (55): archived state and geometry, both tests (start, end, steps, energy, validity), second position and path, MACE e_h under the three variants.
- [cl_two_minima_geometries_and_results.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L448): `cl2/cells/<name>/start.extxyz`, `relaxed.extxyz`, `fire.log` for the 75 relaxations; `cl2/out/cl_minima.json` (A), `cl_minima_B.json`, `cl_minima_Brev.json`, `cl_geometry.csv`, `cl_post_report.txt`, `cl_post.json`; `out/cl_sample15.csv` (the seeded sample).
- [cl_two_minima_scripts.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L447): `r10_cl_minima.py` (A), `r11_cl_minima_B.py` (B), `r13_cl_reverse_B.py` (B reversed), `r12_cl_post.py` (table and statistics), `r00_lib.py`, `d00_lib.py`, as run.
