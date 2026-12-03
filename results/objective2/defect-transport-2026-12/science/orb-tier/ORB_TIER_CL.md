# ORB_TIER_CL: an ORB-geometry tier for the Cl question (potential level only)

Date: %s. Post hoc; nothing here changes the evaluation E. **Every energy computed here is an energy of the ORB v3 conservative-inf-mpa potential. No DFT calculation was run and no DFT value is estimated.** The DFT numbers quoted are the archived c3b single points on MACE-MP-0 geometries. The potential has been validated for this system only at the level of the zero-shot benchmark on those 544 single points (far-referenced e_h within 9 meV RMSE, forces within 26 meV/A, at MACE geometries) and of the 12 Cl-position single points (RMSE 10 meV); it has not been tested at its own minima. Every number below is therefore a potential-level prediction that the single points of section 9 are meant to test.

## Declarations

**Coverage.** All four hosts named in the task (m02, m22, m26, m23) were covered: the host re-relaxation; every Cl cell of the campaign for the host (10 V, 10 D and 10 D+V cells at the eight first-shell and two far X sites, each D+V cell from the built and from the collapsed start); and, for m02, the Sr cells (4 V, 4 D, 4 D+V). That is 44 quartets, all formed. Steps 1 to 5 are complete. **Step 6 (the other four hosts m06, m16, m12, m32) was not done**: steps 1 to 5 took 19.0 h of wall-clock time on the laptop.

**Deviations from the task as written.**

1. **Precision during relaxation.** The FIRE runs to 0.01 and to 0.003 eV/A used the float32 model (0.52 s per call instead of 1.57 s); every cell was then finished by a FIRE run with the float64 model to 0.003 eV/A (12 of 268 cells needed any float64 step), and every energy, force and convergence flag reported is float64. Control: three m02 cells repeated with float64 throughout end within 0.013 meV and 0.0006 A of the hybrid result (section 3). The task named float64.
2. **"Continue to 0.003 eV/A"** is a second FIRE run started from the 0.01 eV/A geometry (velocities reset, as the project's `relax_staged` does between host stages), not the same run continued.
3. **One process, four Python threads** (torch at one thread each) from 17:41 GMT on; serial before. This stays within "one compute process, at most 4 threads" and raised the throughput from about 2 to about 3.4 calls per second.
4. **Starts added beyond the task.** ORB places Cl off-centre in the dopant-only cells too, so each Cl D cell got a second start on the side its built start had not approached (40 cells), and a D+V cell got a third start towards Pb_b when neither of the two starts asked for had reached that side (20 cells). The collapsed start asked for exists for all 40 Cl D+V cells.
5. **Merged starts are not continued.** A second or third start that at the 0.01 eV/A stage lay within 0.10 A (every atom) and 0.5 meV of a sibling start (or within 0.10 A of the sibling's final state and between 0.5 meV below and 5 meV above it) was stopped there: 84 of 272 cells. They are recorded with `merged_with`, have no geometry of their own and no input.
6. **Environment of the shifted starts changed during the run.** For 24 shifted starts (sites m02 X102, m02 X125, m02 X126, m02 X137, m02 X138, m02 X175, m02 X186, m02 X49, m02 X53, m02 X90) every atom outside the Pb-Cl-Pb triad was at its built-start position; for the other 76 it was at its position in the relaxed sibling cell (the construction of test B of the two-position report), adopted at 21:10 GMT because a slow relaxation of the environment was being repeated for every start. The record field `start_type` says which.
7. **Seeded vacancy cells.** In m26 and m23 a vacancy relaxation from the built start takes about 3000 steps. From 03:00 GMT the V start of a region took the atoms it shares with an already relaxed V cell of the same host at their relaxed positions: 6 of 10 V cells in m26 and 9 of 10 in m23. Control: two m26 regions done both ways agree within 0.28 meV and 0.048 A (section 3).
8. **Matched-state re-relaxations go beyond the m06 repair.** Besides the V cell seeded from the D+V cell (V_t, the m06 repair), a flagged quartet also got a D cell seeded from the D+V cell (D_e), a D+V cell seeded from the D cell (D+V_e) and a host seeded from the lowest D cell and relaxed in the region only (H_e), as applicable (section 8). The rule was widened twice during the run; a final pass applied the final rule to all 44 sites. The flag is evaluated once per pass, so the procedure is not iterated to self-consistency.
9. **Which cell enters a quartet: the rule was developed during the run, with interim results in view.** The task says to keep the lower of the two D+V starts. The rule finally used is wider: D and D+V are the lowest converged cell among all their starts (up to four D and five D+V starts, matched-state seeds included); V and the host are the built cell and the relaxed host unless a matched-state cell is a distinct state (some atom farther than 0.25 A) of lower energy. It reached this form in steps, each taken after the analysis script had already printed E_b and Y_h for the hosts finished so far: second D starts and third D+V starts were added; the seeds V_t, D_e, D+V_e and H_e were added and their trigger widened twice; the bounds for "same state" were moved from 0.10 A / 0.5 meV to 0.25 A / 1.5 meV; a tie-break for states within 2 meV was added (it selects nothing in the final data); and H_e was restricted to a geometric criterion after one H_e cell 2.1 meV below its host would otherwise have entered a single quartet. The reasons were physical (equal search effort for D and D+V; E[host] must cancel in e_h), and no step was chosen for the direction in which it moved Y_h, but the rule is not pre-specified. Four selections are therefore reported side by side (section 6); mean Y_h(Cl) over the four hosts: final rule +3.36 meV, built starts only +0.69, matched V +3.00, 0.01 eV/A stage -3.27. **"Built starts only" (the campaign's single start per cell, on the ORB host) is the only one whose definition was fixed before any result.** The choice matters by more than 1 meV in four quartets (m02 X90 -26.4 to -20.8 meV; m22 X102 -3.6 to -7.0 meV; m26 X137 -55.5 to -13.7 meV; m23 X90 -48.3 to -6.4 meV).
10. **Far sites.** A far site has no Pb bonded to the vacancy iodide; its "vacancy-side" Pb (Pb_a) is the Pb neighbour of the site nearer to the vacancy.
11. **Collapsed-start displacements** are the three values printed in the two-position report (Pb_a -0.247, Pb_b -0.046, Cl +0.263 A), i.e. rounded to 0.001 A.
12. **Regions are rebuilt on the ORB host** with the project's `build_region`; 8 of the 44 regions differ in membership from the archived region of the MACE host (section 4).
13. **Invalid cells are kept and flagged, not dropped.** The project's validity checks were applied to every cell; quartets with an invalid cell are marked in the tables and Y_h is also given without them (section 6).
14. **Control on eight cells** instead of five.
15. **The interim message** sent during the run gave Y_h(Cl, m02) = +2.42 meV. The final value is +3.24 meV; the difference is the extension of the selection rule to the matched-state D cells (previous item), not new data for the cells then reported. With the built starts only it is +2.43 meV.

**Cells not built, not converged, invalid.** No cell failed to build. Not converged at 0.003 eV/A: none. Starts not continued because they had reached the minimum of a sibling start (merged, section 2): 84 of 272 cells. Invalid under the project's checks (scripts/46 `validity`, check 5 read invariantly): `s2o_m02_VX138_tcl` (check 5); `s2o_m22_VX126` (check 5); `s2o_m22_VX138` (check 5); `s2o_m22_VX49` (check 5); `s2o_m22_VX90_tcl` (check 5); `s2o_m23_Cl90_De` (check 5); `s2o_m26_Cl137_DVb` (check 5). In all of them it is check 5 (an atom or an FA beyond 6 A of the centre moved by more than the project's bound against the parent cell). 5 of the 44 quartets contain an invalid cell: m22 Cl X49; m22 Cl X126; m22 Cl X138; m26 Cl X137; m23 Cl X90.

**Held steps.** None. No step of this task was held by the platform and none was re-issued.

**Time.** Start 2026-11-27 15:05 GMT; last relaxation finished 2026-11-28 10:07 GMT: 19.0 h of wall-clock time. 277 relaxations (272 cells, 3 float64 validation cells, 2 seed-check cells) with 203555 FIRE steps in total (11630 in the serial driver, 191925 in the threaded one). Details in section 10.

## 1. Verdict

1. **At ORB level, re-relaxing everything with ORB does not turn the Cl null into an attraction.** Y_h(Cl) on ORB geometries: m02 +3.2, m22 +11.7, m26 -8.7, m23 +7.2 meV; mean over the four hosts +3.4 meV (SD between hosts 8.7; standard error over the 32 first-shell sites 4.7). The DFT tier on MACE geometries gives -4.5 (SD 22.2) for the same four hosts, ORB on MACE geometries -7.9 (SD 20.0). These are the values under the cell-selection rule that was shaped during the run (declaration 9). Under the one selection fixed in advance, built starts only, the per-host values are m02 +2.4, m22 +12.3, m26 -13.9, m23 +2.0 meV and the mean is +0.7 (SD 10.8). No selection reported here gives an attraction: the four-host mean lies between -3.3 and +3.4 meV across them, well inside the spread between hosts.
2. **The large attractions of the archived collapsed cells mostly disappear.** For the four first-shell sites of these hosts whose archived MACE D+V cell is collapsed (m22 X102, m26 X53, m23 X125, m23 X126) the mean e_h is -93.3 meV in the DFT tier, -87.0 meV for ORB on the same MACE geometries and -29.3 meV for ORB on ORB geometries; for the other 28 sites it is +8.2, +3.4 and +8.0 meV. The spread of e_h over the 32 sites falls from 50.7 (DFT tier) and 45.9 (ORB, MACE geometries) to 26.6 meV.
3. **Reason, at ORB level: the off-centre Cl is not a vacancy effect.** In ORB the Cl sits off-centre in every one of the 40 Cl D cells and 40 Cl D+V cells (|s| at least 0.27 A; median 0.84 A in D, 0.77 A in D+V; short Cl-Pb 2.68 to 2.85 A, long 3.03 to 4.41 A), on the same side in D and D+V in 39 of 40 sites (r = 0.92), and that side follows the host's own Pb-I bond asymmetry at the site (r = 0.96 for D, 0.94 for D+V). In the MACE tier the D cells are nearly centred (median |s| 0.10 A) while some D+V cells collapse, so the energy of off-centring is counted in D+V only and appears as binding.
4. **Collapsed cells.** Of the 32 first-shell D+V cells, 14 are collapsed onto the vacancy-side Pb (s > 0.7 A; 4 in the archived MACE cells), 4 onto the other Pb (s < -0.7 A) and 14 are off-centre by 0.36 to 0.69 A ("bridging" by the 0.7 A line). Mean e_h: -4.9 meV (SD 29.0) for the cells collapsed onto Pb_a, +25.7 (SD 20.2) for those collapsed onto Pb_b, +5.2 (SD 23.0) for the rest. The difference between the first and the last group, -10.1 meV, is no larger than its standard error (9.9 meV).
5. **Not every attraction goes.** Three sites keep e_h below -20 meV: m26 X53 -74.8 meV; m26 X90 -56.7 meV; m23 X125 -48.9 meV. The DFT tier has 8 such sites among the same 32.
6. **Sr anchor (m02).** Y_h(Sr) = 129.4 meV on ORB geometries (sites 110.5 and 148.2), against 155.0 in the DFT tier and 146.6 for ORB on MACE geometries. The repulsion is kept; the B124 value is 34 meV lower than on the MACE geometry.
7. **How firm the numbers are, within the potential.** A site value depends on which minimum each cell is in. With the built starts only, four quartets differ by more than 1 meV from the final values, by up to 42 meV (m02 X90 -26.4 to -20.8; m22 X102 -3.6 to -7.0; m26 X137 -55.5 to -13.7; m23 X90 -48.3 to -6.4). Stopping at 0.01 eV/A changes E_b by 22 meV RMS (up to 67) and Y_h of a host by up to 28 meV. The two far sites of a host differ by up to 18 meV (m26), which enters every e_h of that host. I would not read a Y_h(Cl) of one host to better than about 10 meV.
8. **What would test this.** 25 DFT single points (155 min of node time) in four blocks: three pairs of first-shell quartets for which the two tiers predict e_h differences that are 80, 42 and 57 meV apart, and the m02 host and far cells (section 9). Inputs for all 188 new geometries are written; none was run.

## 2. Methods

- **Potential.** ORB v3 conservative-inf-mpa, checkpoint `orb-v3-conservative-inf-mpa-20250404.ckpt` (sha256 `bd1840d1488f3cd01d213970d9618a63f971590ad45e5e83bf5404d4b95d216a`), orb-models v0.5.5, torch 2.15.0, CPU, loaded as in the benchmark. Zero-shot; no fine-tuning.
- **Project code.** `scripts/46_s2_cells.py` (sha256 `2e6866d9...`, the hash in every c3b record) and through it scripts 42 (builders s2b-2), 22, 29 and 38 are imported unchanged from an export of commit e5883d5 and called: `relax_host`, `build_region`, `make_vacancy`, `pair_record`, `free_in_cell`, `cell_maps`, `assert_fixed_at_host`, `relax_frozen`, `validity`, `check_topology`. Only the calculator differs. Cell names here start with `s2o_`.
- **Host.** Start: the archived MACE-relaxed host. `relax_host`, all atoms free, fixed cell, FIRE stages 0.02, 0.01, 0.005 eV/A (float32), then the same call with the float64 model (0 steps in all four hosts).
- **Regions and cells.** On the ORB host: `build_region` (6 A rule) for each site; V = `make_vacancy`; D and D+V = `pair_record(host, relaxed V, ..., 'p0', partners='relaxed')`, as the campaign. Fixed atoms sit at their ORB-host positions bit for bit (asserted before every relaxation).
- **Relaxation of a cell.** `relax_frozen` (ASE FIRE, default parameters, region free) to 0.01 eV/A; the geometry is kept with a float64 energy; `relax_frozen` to 0.003 eV/A; `relax_frozen` with the float64 model to 0.003 eV/A.
- **Cl starts.** D+V `b`: the built start (Cl at the iodide position of the relaxed V cell). D+V `c` (the collapsed start asked for): the triad moved along its own Pb_b to Pb_a axis by the mean displacements of the five collapsed archived cells. D+V `d`: the same towards Pb_b. D `a`/`b`: the same in the D cell. Pb_a is the Pb neighbour of the site nearer to the vacancy (for a first-shell site the Pb bonded to I127), Pb_b the other one.
- **Coordinate and states.** s = d(Cl-Pb_b) - d(Cl-Pb_a), as in the two-position report. s > 0.7 A: collapsed onto Pb_a (the report's "collapsed"); s < -0.7 A: collapsed onto Pb_b; otherwise "bridging". Two cells are the same state if no atom differs by 0.25 A and the energies by less than 1.5 meV.
- **Energies.** E_b = E[D+V] - E[D] - E[V] + E[host]; e_h(j) = E_b(j) minus the mean E_b of the two far sites of the host; Y_h = mean e_h over the first-shell sites. E[host] is the same number in every quartet of a host and cancels in e_h.
- **FA matching.** For each FA, the Kabsch rotation of its C-N-N skeleton (read invariantly under exchange of the nitrogens) between cells; phi = the angle of R(D+V vs V) R(D vs host)^T. This reproduces phi_max of the m06 diagnosis table for 60 archived quartets to 0.0005 deg. Flag: phi > 10 deg.
- **Validity.** The project's `validity` (checks 1 to 5, check 5 read invariantly) for every V, D, D+V cell against the ORB host or the relaxed V parent; checks 1 and 4 for hosts.

## 3. Controls

**Energies at archived geometries against the benchmark (ORB mpa, float64).** Eight cells instead of the five asked; all agree to the last digit.

| cell | atoms | ORB energy here (eV) | benchmark value (eV) | difference (meV) |
|---|---|---|---|---|
| s2_m02_host | 233 | -1073.7546493043 | -1073.7546493043 | 0.000000 |
| s2_m02_VX125 | 232 | -1071.6294752675 | -1071.6294752675 | 0.000000 |
| s2_m02_Cl125p0_novac | 233 | -1074.6741694741 | -1074.6741694741 | 0.000000 |
| s2_m02_Cl125p0_vac | 232 | -1072.4870573185 | -1072.4870573185 | 0.000000 |
| s2_m26_Cl53p0_vac | 232 | -1072.3401418447 | -1072.3401418447 | 0.000000 |
| s2_m23_Cl126p0_vac | 232 | -1072.4148609157 | -1072.4148609157 | 0.000000 |
| s2_m22_Cl90p0_vac | 232 | -1072.5363352533 | -1072.5363352533 | 0.000000 |
| s2_m02_Sr124p0_vac | 232 | -1072.6286796146 | -1072.6286796146 | 0.000000 |

- Time per energy-and-force call for a 232- or 233-atom cell, float64, measured serially: **1.57 s** (mean of 24 calls after the first). The float32 model takes 0.52 s. Neither scales with torch threads on this machine (1, 2, 4, 6 threads: 1.55 to 1.60 s), because the cost is dense matrix products that the BLAS already runs on the matrix co-processor. Four Python threads in one process, each with its own float32 model, reach about 3.4 calls per second in total (measured 2.5 to 3.5 during the runs).
- The orb-models loader sets torch's global default dtype; with two precisions in one process the float64 energy changed by 0.006 meV until the dtype was set before every call. After that fix the float64 energies equal the benchmark values bit for bit, before and after float32 calls (asserted at every start of the driver).

**Builders (no model).** On the archived MACE host and V cells, the calls used here reproduce the archived regions and start geometries (sha256 of the geometry), and the collapsed start reproduces the triad of test B of the two-position report to the rounding of its displacements.

| quartet | region | V start | D start | D+V start | collapsed-start triad against test B (A) |
|---|---|---|---|---|---|
| m02 Cl125 | identical | identical | identical | identical | 0.00048 |
| m02 Cl175 | identical | identical | identical | identical | no test B start |
| m02 Sr124 | identical | identical | identical | identical | no test B start |
| m22 Cl90 | identical | identical | identical | identical | 0.00048 |
| m26 Cl53 | identical | identical | identical | identical | no test B start |
| m23 Cl126 | identical | identical | identical | identical | no test B start |

**float32 relaxation with float64 finish against float64 throughout** (three m02 cells, same starts).

| cell | steps, float32 then float64 polish (a, b, c) | steps, float64 throughout (a, b, c) | E(float64 throughout) - E(hybrid) (meV) | largest atom distance between the two end states (A) |
|---|---|---|---|---|
| s2o_m02_Cl125_DVb | [177, 380, 0] | [167, 374, 0] | -0.0074 | 0.00062 |
| s2o_m02_Cl125_DVc | [168, 345, 0] | [168, 352, 0] | -0.0007 | 0.00006 |
| s2o_m02_VX125 | [144, 290, 0] | [144, 307, 0] | -0.0125 | 0.00058 |

**Seeded against unseeded vacancy cells** (two m26 regions).

| cell | steps unseeded (a, b, c) | steps seeded (a, b, c) | seeded from | E(seeded) - E(unseeded) (meV) | largest atom distance between the end states (A) |
|---|---|---|---|---|---|
| s2o_m26_VX125 | [840, 2796, 0] | [44, 159, 0] | s2o_m26_VX53 | 0.278 | 0.0476 |
| s2o_m26_VX53 | [763, 1937, 0] | [71, 135, 0] | s2o_m26_VX126 | 0.195 | 0.0416 |

## 4. How far the ORB host moves from the MACE host

| host | E(ORB host) - E(ORB at MACE host) (meV) | max force at MACE host (eV/A) | FIRE steps, float32 stages 0.02+0.01+0.005 | float64 steps | final max force (eV/A) | RMS displacement, all atoms (A) | largest (A) | RMS by species (A) | FA rotation mean / median / max (deg) | FA rotated by > 10 / > 20 deg (of 19) | valid (checks 1, 4) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| m02 | -611.7 | 0.312 | 314+943+1409 | 0+0+0 | 0.0050 | 0.301 | 1.015 (H23) | Pb 0.131, I 0.156, Cs 0.156, C 0.185, N 0.287, H 0.404 | 11.6 / 10.5 / 27.8 (C16) | 10 / 4 | yes |
| m22 | -524.1 | 0.288 | 71+962+221 | 0+0+0 | 0.0050 | 0.225 | 1.306 (H146) | Pb 0.127, I 0.131, Cs 0.394, C 0.111, N 0.196, H 0.300 | 7.8 / 5.8 / 43.5 (C140) | 2 / 1 | yes |
| m26 | -602.1 | 0.290 | 228+187+2326 | 0+0+0 | 0.0050 | 0.310 | 0.946 (H171) | Pb 0.101, I 0.178, Cs 0.436, C 0.167, N 0.285, H 0.417 | 11.7 / 10.7 / 26.4 (C164) | 11 / 3 | yes |
| m23 | -538.4 | 0.322 | 97+272+1423 | 0+0+0 | 0.0050 | 0.286 | 0.928 (H111) | Pb 0.137, I 0.178, Cs 0.339, C 0.127, N 0.269, H 0.380 | 10.0 / 8.4 / 24.9 (C104) | 7 / 1 | yes |

Mean bond lengths (A), MACE host / ORB host:

| host | Pb-I MACE / ORB (A) | C-N | N-H | C-H |
|---|---|---|---|---|
| m02 | 3.2818 / 3.2859 | 1.3160 / 1.3131 | 1.0201 / 1.0229 | 1.0942 / 1.0935 |
| m22 | 3.2798 / 3.2840 | 1.3160 / 1.3131 | 1.0203 / 1.0229 | 1.0942 / 1.0934 |
| m26 | 3.2765 / 3.2802 | 1.3160 / 1.3131 | 1.0203 / 1.0231 | 1.0941 / 1.0931 |
| m23 | 3.2788 / 3.2845 | 1.3159 / 1.3132 | 1.0202 / 1.0229 | 1.0943 / 1.0935 |

- ORB lowers the energy of each host by 524 to 612 meV from the MACE geometry, which carries ORB forces of up to 0.32 eV/A. The atoms move by 0.22 to 0.31 A RMS; the framework by 0.10 to 0.18 A (Pb, I), the hydrogens by 0.30 to 0.42 A.
- The FA cations turn by 8 to 12 deg on average; 10, 2, 11, 7 of the 19 turn by more than 10 deg in m02, m22, m26, m23, and 9 in total by more than 20 deg. The ORB host is therefore not the MACE host with small corrections: about half of the cations have a different orientation.
- There is no net translation (mean displacement below 1e-7 A). Mean bond lengths change by less than 0.006 A.
- Free regions: 8 of the 44 regions built on the ORB host differ in membership from the archived region: m02 B136 (loses atoms [56, 57, 58, 59, 60, 61, 62, 63]); m02 B76 (loses atoms [176, 177, 178, 179, 180, 181, 182, 183]); m02 X137 (loses atoms [101]); m22 X102 (loses atoms [114]); m22 X175 (gains atoms [51], loses atoms [103]); m26 X49 (gains atoms [13]); m26 X90 (loses atoms [78]); m23 X175 (gains atoms [199]).

## 5. Results per host and quartet (ORB energies on ORB geometries)

All energies in meV. E_b = E[D+V] - E[D] - E[V] + E[host]; e_h = E_b minus the mean E_b of the two far sites of the host. s = d(Cl-Pb_b) - d(Cl-Pb_a). "DFT, MACE geom." is the archived tier (E_b from the raw single points of all cells; e_h likewise); "ORB, MACE geom." is the benchmark. phi_max is the largest FA mismatch of the quartet (section 7).

**m02, Cl.**

| site | role | E_b ORB, ORB geom. | same, built starts only | e_h ORB, ORB geom. | E_b DFT, MACE geom. | e_h DFT, MACE geom. | E_b ORB, MACE geom. | e_h ORB, MACE geom. | s(D) (A) | s(D+V) (A) | Cl-Pb_a / Cl-Pb_b in D+V (A) | D+V state | s(D+V), archived MACE cell | second D+V state: E above lowest (meV), s | phi_max (deg), FA | quartet valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| X49 | first | 9.9 | 9.9 | 16.3 | 45.3 | 4.5 | 7.0 | -0.9 | 0.95 | 1.22 | 2.71 / 3.94 | collapsed a | 0.34 | none found | 1.7, C224 | yes |
| X53 | first | -5.2 | -5.2 | 1.3 | 53.3 | 12.5 | 15.5 | 7.6 | 0.61 | 0.81 | 2.70 / 3.51 | collapsed a | 0.18 | none found | 2.0, C56 | yes |
| X90 | first | -20.8 | -26.4 | -14.4 | 36.1 | -4.6 | 2.3 | -5.6 | 1.01 | 1.08 | 2.69 / 3.77 | collapsed a | 0.22 | none found | 1.8, C92 | yes |
| X102 | first | -12.0 | -12.9 | -5.5 | 26.9 | -13.9 | -6.5 | -14.4 | 0.94 | 1.03 | 2.73 / 3.77 | collapsed a | 0.24 | none found | 2.2, C104 | yes |
| X125 | first | -2.6 | -2.6 | 3.9 | 91.2 | 50.4 | 61.9 | 54.0 | -0.84 | -0.55 | 3.28 / 2.73 | bridging | 0.44 | none found | 2.1, C80 | yes |
| X126 | first | 17.8 | 17.9 | 24.3 | 54.4 | 13.6 | 10.9 | 3.0 | -0.98 | -0.75 | 3.53 / 2.78 | collapsed b | -0.32 | none found | 1.0, C116 | yes |
| X137 | first | 9.0 | 9.0 | 15.4 | 44.1 | 3.3 | 3.8 | -4.2 | -0.88 | -0.65 | 3.41 / 2.75 | bridging | 0.14 | 57.8, 0.96 | 2.0, C92 | yes |
| X138 | first | -21.8 | -21.8 | -15.3 | 11.0 | -29.8 | -23.0 | -30.9 | -0.63 | -0.52 | 3.35 / 2.83 | bridging | -0.08 | none found | 28.1, C140 | yes |
| X175 | far | -1.9 | -1.9 |  | 34.7 |  | 4.6 |  | 0.52 | 0.56 | 2.74 / 3.30 | bridging | -0.01 | none found | 0.9, C128 | yes |
| X186 | far | -11.0 | -11.0 |  | 46.9 |  | 11.3 |  | -1.13 | -1.13 | 3.87 / 2.75 | collapsed b | -0.07 | none found | 1.6, C16 | yes |

**m02, Sr.**

| site | role | E_b ORB, ORB geom. | e_h ORB, ORB geom. | E_b DFT, MACE geom. | e_h DFT, MACE geom. | E_b ORB, MACE geom. | e_h ORB, MACE geom. | phi_max (deg), FA | quartet valid |
|---|---|---|---|---|---|---|---|---|---|
| B124 | first | 117.6 | 110.5 | 151.1 | 153.2 | 147.3 | 144.5 | 4.3, C80 | yes |
| B136 | first | 155.4 | 148.2 | 154.7 | 156.8 | 151.4 | 148.6 | 2.1, C140 | yes |
| B76 | far | 5.8 |  | -2.3 |  | 4.0 |  | 0.7, C16 | yes |
| B172 | far | 8.4 |  | -1.9 |  | 1.6 |  | 0.8, C140 | yes |

**m22, Cl.**

| site | role | E_b ORB, ORB geom. | same, built starts only | e_h ORB, ORB geom. | E_b DFT, MACE geom. | e_h DFT, MACE geom. | E_b ORB, MACE geom. | e_h ORB, MACE geom. | s(D) (A) | s(D+V) (A) | Cl-Pb_a / Cl-Pb_b in D+V (A) | D+V state | s(D+V), archived MACE cell | second D+V state: E above lowest (meV), s | phi_max (deg), FA | quartet valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| X49 | first | 18.6 | 18.6 | 23.0 | 34.8 | 12.8 | 2.2 | 10.0 | 0.55 | 0.69 | 2.68 / 3.37 | bridging | 0.15 | none found | 5.8, C128 | NO |
| X53 | first | 7.9 | 8.2 | 12.3 | 43.4 | 21.3 | 5.1 | 13.0 | 0.86 | 1.16 | 2.71 / 3.86 | collapsed a | -0.12 | none found | 3.8, C128 | yes |
| X90 | first | -22.7 | -21.8 | -18.3 | 110.5 | 88.4 | 70.6 | 78.5 | -1.04 | 0.99 | 2.80 / 3.78 | collapsed a | -0.15 | 58.6, -0.53 | 45.3, C212 | yes |
| X102 | first | -7.0 | -3.6 | -2.6 | -50.3 | -72.3 | -75.1 | -67.3 | 1.08 | 1.22 | 2.73 / 3.95 | collapsed a | 0.97 | 3.4, 1.35 | 3.5, C104 | yes |
| X125 | first | 36.2 | 36.2 | 40.6 | 72.5 | 50.5 | 32.8 | 40.6 | -1.06 | -0.94 | 3.74 / 2.80 | collapsed b | -0.41 | none found | 3.8, C128 | yes |
| X126 | first | -14.7 | -14.7 | -10.3 | 34.0 | 11.9 | -2.3 | 5.6 | -0.39 | -0.43 | 3.27 / 2.84 | bridging | 0.29 | 18.3, 0.71 | 9.5, C128 | NO |
| X137 | first | 32.6 | 32.6 | 36.9 | 52.8 | 30.8 | 11.0 | 18.8 | -0.71 | -0.50 | 3.30 / 2.80 | bridging | 0.15 | none found | 2.7, C92 | yes |
| X138 | first | 7.8 | 7.8 | 12.1 | 57.7 | 35.7 | 18.6 | 26.5 | -0.70 | -0.49 | 3.28 / 2.79 | bridging | -0.05 | none found | 5.4, C128 | NO |
| X175 | far | -4.2 | -4.2 |  | 20.5 |  | -9.6 |  | 0.33 | 0.38 | 2.76 / 3.14 | bridging | -0.03 | none found | 3.0, C128 | yes |
| X186 | far | -4.6 | -4.6 |  | 23.6 |  | -6.1 |  | -0.94 | -0.94 | 3.73 / 2.79 | collapsed b | -0.15 | none found | 2.4, C128 | yes |

**m26, Cl.**

| site | role | E_b ORB, ORB geom. | same, built starts only | e_h ORB, ORB geom. | E_b DFT, MACE geom. | e_h DFT, MACE geom. | E_b ORB, MACE geom. | e_h ORB, MACE geom. | s(D) (A) | s(D+V) (A) | Cl-Pb_a / Cl-Pb_b in D+V (A) | D+V state | s(D+V), archived MACE cell | second D+V state: E above lowest (meV), s | phi_max (deg), FA | quartet valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| X49 | first | -5.1 | -5.1 | 2.1 | 43.7 | 23.6 | 13.3 | 20.4 | -0.73 | -0.64 | 3.36 / 2.72 | bridging | -0.08 | none found | 1.2, C128 | yes |
| X53 | first | -82.1 | -82.1 | -74.8 | -64.4 | -84.6 | -89.5 | -82.3 | 1.16 | 1.70 | 2.71 / 4.41 | collapsed a | 1.05 | none found | 7.9, C28 | yes |
| X90 | first | -63.9 | -63.9 | -56.7 | -17.5 | -37.7 | -48.5 | -41.4 | -0.74 | -0.59 | 3.40 / 2.81 | bridging | -0.07 | none found | 9.7, C28 | yes |
| X102 | first | 7.5 | 7.5 | 14.8 | 56.8 | 36.6 | 28.0 | 35.2 | -0.82 | -0.64 | 3.49 / 2.85 | bridging | 0.04 | none found | 5.3, C28 | yes |
| X125 | first | 19.1 | 19.1 | 26.3 | 44.7 | 24.5 | 2.6 | 9.7 | 1.06 | 1.31 | 2.74 / 4.04 | collapsed a | 0.46 | none found | 5.7, C128 | yes |
| X126 | first | 29.5 | 29.5 | 36.7 | 5.0 | -15.2 | -21.2 | -14.0 | 0.65 | 0.88 | 2.69 / 3.57 | collapsed a | 0.12 | none found | 2.8, C28 | yes |
| X137 | first | -13.7 | -55.5 | -6.5 | -65.9 | -86.1 | -83.8 | -76.7 | -1.08 | -0.40 | 3.24 / 2.84 | bridging | -0.13 | none found | 77.0, C128 | NO |
| X138 | first | -18.6 | -18.5 | -11.4 | 12.1 | -8.1 | -18.1 | -11.0 | 0.50 | 0.87 | 2.75 / 3.62 | collapsed a | 0.11 | none found | 22.6, C140 | yes |
| X175 | far | 1.8 | 1.8 |  | 32.6 |  | 2.8 |  | -0.53 | -0.66 | 3.42 / 2.76 | bridging | 0.00 | none found | 1.1, C176 | yes |
| X222 | far | -16.2 | -16.2 |  | 7.7 |  | -17.0 |  | 0.73 | 0.72 | 2.77 / 3.49 | collapsed a | -0.13 | none found | 2.6, C40 | yes |

**m23, Cl.**

| site | role | E_b ORB, ORB geom. | same, built starts only | e_h ORB, ORB geom. | E_b DFT, MACE geom. | e_h DFT, MACE geom. | E_b ORB, MACE geom. | e_h ORB, MACE geom. | s(D) (A) | s(D+V) (A) | Cl-Pb_a / Cl-Pb_b in D+V (A) | D+V state | s(D+V), archived MACE cell | second D+V state: E above lowest (meV), s | phi_max (deg), FA | quartet valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| X49 | first | 7.4 | 7.4 | 11.5 | 32.8 | 7.7 | -3.8 | 0.8 | -0.57 | -0.36 | 3.10 / 2.74 | bridging | -0.03 | none found | 3.1, C128 | yes |
| X53 | first | 1.6 | 1.1 | 5.7 | 31.5 | 6.5 | -3.1 | 1.5 | 0.88 | 1.07 | 2.70 / 3.77 | collapsed a | -0.05 | none found | 6.7, C56 | yes |
| X90 | first | -6.4 | -48.3 | -2.3 | -62.7 | -87.7 | -88.2 | -83.6 | -1.10 | -0.83 | 3.64 / 2.81 | collapsed b | 0.01 | none found | 24.7, C28 | NO |
| X102 | first | 36.3 | 36.3 | 40.3 | 67.2 | 42.1 | 27.6 | 32.2 | -0.93 | -0.78 | 3.55 / 2.77 | collapsed b | -0.19 | none found | 7.9, C92 | yes |
| X125 | first | -53.0 | -52.7 | -48.9 | -135.1 | -160.1 | -154.4 | -149.8 | 1.30 | 1.67 | 2.74 / 4.40 | collapsed a | 1.31 | none found | 27.5, C128 | yes |
| X126 | first | 4.9 | 5.3 | 9.0 | -31.0 | -56.1 | -53.0 | -48.4 | 0.45 | 0.90 | 2.69 / 3.58 | collapsed a | 0.95 | none found | 16.0, C28 | yes |
| X137 | first | 10.0 | 10.0 | 14.1 | 48.5 | 23.4 | 11.1 | 15.7 | -0.83 | -0.66 | 3.44 / 2.78 | bridging | 0.27 | none found | 6.5, C140 | yes |
| X138 | first | 24.1 | 24.1 | 28.2 | 36.8 | 11.7 | 0.7 | 5.3 | 0.43 | 0.55 | 2.69 / 3.24 | bridging | 0.09 | none found | 3.4, C28 | yes |
| X175 | far | -2.5 | -2.5 |  | 27.8 |  | -2.7 |  | -0.28 | -0.27 | 3.03 / 2.76 | bridging | -0.04 | none found | 1.6, C128 | yes |
| X186 | far | -5.6 | -5.6 |  | 22.3 |  | -6.5 |  | 0.90 | 0.89 | 2.71 / 3.61 | collapsed a | 0.08 | none found | 1.7, C128 | yes |

## 6. Y_h

| host | dopant | first-shell sites | Y_h ORB, ORB geom. | SD of e_h | far mean | Y_h, built starts only | Y_h, matched V where one exists | Y_h at the 0.01 eV/A stage | Y_h DFT, MACE geom. | far mean DFT | Y_h ORB, MACE geom. | far mean ORB, MACE geom. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| m02 | Cl | 8 | 3.24 | 14.6 | -6.44 | 2.43 | 3.02 | 11.53 | 4.50 | 40.80 | 1.07 | 7.92 |
| m02 | Sr | 2 | 129.38 | 26.7 | 7.11 | 129.38 | 129.38 | 130.65 | 155.03 | -2.11 | 146.57 | 2.77 |
| m22 | Cl | 8 | 11.71 | 21.3 | -4.38 | 12.28 | 10.48 | 5.98 | 22.38 | 22.05 | 15.70 | -7.83 |
| m26 | Cl | 8 | -8.69 | 39.0 | -7.22 | -13.90 | -8.69 | -36.64 | -18.36 | 20.17 | -20.01 | -7.13 |
| m23 | Cl | 8 | 7.19 | 26.3 | -4.07 | 1.96 | 7.19 | 6.05 | -26.55 | 25.04 | -28.27 | -4.60 |

Mean over the 4 hosts (SD between hosts), Cl: ORB on ORB geometries **3.36 (8.75) meV**; built starts only 0.69 (10.83); with the matched V where one exists 3.00 (8.37); at the 0.01 eV/A stage -3.27 (22.40); DFT tier on MACE geometries -4.51 (22.22); ORB on MACE geometries -7.88 (19.99).

- Without the quartets that contain an invalid cell: m02 +3.2, m22 +13.8, m26 -9.0, m23 +8.5 meV (first-shell sites kept: m02 8, m22 5, m26 7, m23 7).
- Without invalid and without flagged quartets (phi_max > 10 deg): m02 +5.9, m22 +21.8, m26 -8.6, m23 +19.9 meV (sites kept: m02 7, m22 4, m26 6, m23 5). The seven flagged quartets have e_h between -48.9 and +9.0 meV (mean -13.4), so leaving them out raises three of the four values; whether to leave them out is a judgement, and the flags are reported in section 8.
- Far-site E_b of Cl: -5.5 meV on average at ORB level on ORB geometries (SD 5.6 over the eight far quartets; range -16.2 to 1.8), -2.9 for ORB on MACE geometries and +27.0 in the DFT tier. ORB does not give the positive far-site offset of DFT, on either geometry, as the benchmark found; only e_h is comparable between ORB and DFT.
- The two far sites of a host differ by m02 9.1, m22 0.4, m26 18.0, m23 3.1 meV. Half of that difference is the uncertainty that the far reference brings to every e_h of the host.
- Site by site, e_h on ORB geometries and the DFT-tier e_h on MACE geometries correlate with r = 0.58 (n = 32; RMS difference 41.6 meV). They are values at different geometries; this is not an error of either.
- "Matched V where one exists": where a V_t cell is a distinct state of higher energy but reduces phi_max, E_b is also formed with it (m02 X138, m22 X90); the column shows that this choice moves Y_h by at most 1.2 meV.

## 7. Where the Cl sits

| host | D+V collapsed onto Pb_a (s > 0.7) | D+V collapsed onto Pb_b (s < -0.7) | D+V bridging | mean e_h, collapsed a | mean e_h, collapsed b | mean e_h, bridging | D cells: a / b / bridging | archived MACE D+V cells: a / b / bridging | sites with a second D+V state | sites with a second D state |
|---|---|---|---|---|---|---|---|---|---|---|
| m02 | 4 | 1 | 3 | -0.6 | 24.3 | 1.3 | 3 / 3 / 2 | 0 / 0 / 8 | 1 | 3 |
| m22 | 3 | 1 | 4 | -2.9 | 40.6 | 15.4 | 2 / 4 / 2 | 1 / 0 / 7 | 3 | 2 |
| m26 | 4 | 0 | 4 | -5.8 |  | -11.6 | 2 / 4 / 2 | 1 / 0 / 7 | 0 | 1 |
| m23 | 3 | 2 | 3 | -11.4 | 19.0 | 17.9 | 2 / 3 / 3 | 2 / 0 / 6 | 0 | 2 |

- In the D+V cell the Cl lies 0.22 A further towards Pb_a than in the D cell on average (s(D+V) - s(D)); the vacancy pulls it slightly, it does not decide the side. One site has opposite sides in D and D+V (m22 X90, where the D cell has two states 0.2 meV apart).
- e_h and s(D+V) correlate weakly (r = -0.32 over the 32 first-shell sites).
- 4 of the 40 Cl D+V cells and 8 of the 40 Cl D cells have a second distinct state among their starts (table below; the matched-state seeds count as starts); the others have one. Where the collapsed-onto-Pb_a state exists beside a lower state it lies 18 to 58 meV higher (m02 X137, m22 X126).
- The far-site D+V cells behave like the first-shell ones: 2 collapsed onto Pb_a, 2 onto Pb_b, 4 bridging.

**Sites with more than one state** (distinct = some atom farther than 0.25 A or energies more than 1.5 meV apart).

| host | site | role | cell kind | lowest: cell, s (A) | other state: cell, s (A) | E(other) - E(lowest) (meV) |
|---|---|---|---|---|---|---|
| m02 | X90 | first | D | s2o_m02_Cl90_De, 1.01 | s2o_m02_Cl90_D, 0.93 | 5.7 |
| m02 | X102 | first | D | s2o_m02_Cl102_De, 0.94 | s2o_m02_Cl102_D, 0.93 | 0.9 |
| m02 | X137 | first | D+V | s2o_m02_Cl137_DVb, -0.65 | s2o_m02_Cl137_DVc, 0.96 | 57.8 |
| m02 | X138 | first | D | s2o_m02_Cl138_D, -0.63 | s2o_m02_Cl138_De, -0.68 | 5.4 |
| m22 | X90 | first | D+V | s2o_m22_Cl90_DVd, 0.99 | s2o_m22_Cl90_DVe, -0.53 | 58.6 |
| m22 | X90 | first | D | s2o_m22_Cl90_D, -1.04 | s2o_m22_Cl90_Da, 0.90 | 0.2 |
| m22 | X102 | first | D+V | s2o_m22_Cl102_DVe, 1.22 | s2o_m22_Cl102_DVb, 1.35 | 3.4 |
| m22 | X126 | first | D+V | s2o_m22_Cl126_DVb, -0.43 | s2o_m22_Cl126_DVc, 0.71 | 18.3 |
| m22 | X126 | first | D | s2o_m22_Cl126_D, -0.39 | s2o_m22_Cl126_Da, 0.19 | 6.0 |
| m26 | X137 | first | D | s2o_m26_Cl137_De, -1.08 | s2o_m26_Cl137_D, -0.95 | 13.2 |
| m23 | X90 | first | D | s2o_m23_Cl90_De, -1.10 | s2o_m23_Cl90_D, -0.89 | 41.9 |
| m23 | X126 | first | D | s2o_m23_Cl126_D, 0.45 | s2o_m23_Cl126_De, 0.50 | 19.0 |

## 8. Matched configurations (FA orientations)

- phi_max of the 44 quartets, with the cells finally used: 27 at or below 5 deg, 10 between 5 and 10 deg, 7 above 10 deg (largest 77 deg). The seven flagged quartets are m02 X138, m22 X90, m26 X137, m26 X138, m23 X90, m23 X125, m23 X126.
- Outside 6 A of the site (FA that are free only because they are near the vacancy) phi exceeds 10 deg in 2 quartets (m23 X90, m23 X126); all other flags are on an FA within 6 A of the site. FA outside the free region are fixed and cannot differ.
- **V seeded from the D+V cell (V_t, 7 cells):** 3 returned to the built V state (m02 X90, m02 X102, m23 X126); 3 ended in a distinct state of higher energy (m02 X138, m22 X90, m23 X90; +1.8 to +9.8 meV), which shows that there the turn is not a minimum the vacancy prefers on its own; 1 ended in a distinct state of lower energy (m26 X137, -28.6 meV) and replaces the built V in that quartet.
- **D seeded from the D+V cell (D_e, 7 cells):** 4 are lower than every other D start and are used (m02 X102 -0.9 meV, m02 X90 -5.7 meV, m23 X90 -41.9 meV, m26 X137 -13.2 meV); the others are higher by 4.9 to 19.0 meV.
- **D+V seeded from the D cell (D+V_e, 6 cells):** 4 are used (lower than the other starts by 0.1 to 3.4 meV, i.e. the same state after a longer relaxation in all but m22 X102); the others are m02 X90 +0.0 meV, m22 X90 +58.6 meV.
- **Host seeded from the lowest D cell, region relaxed (H_e, 16 cells):** 12 returned to the host (within 0.25 A; energies -2.11 to +0.69 meV from the host, the residual of the host's 0.005 eV/A criterion); 4 ended in a distinct state, all higher (m22 X90 +19.7 meV, m26 X137 +22.9 meV, m23 X90 +36.0 meV, m23 X125 +1.1 meV). No host has a lower state with the turned FA, so no H_e replaces the host and E[host] still cancels in e_h.
- Reading of the seven remaining flags: each of those quartets received the seeds that the rule prescribes for it, and its cells are in the lowest state found among them. Within what was tried, the mismatch that remains is therefore a difference between minima, not a relaxation that stopped on a slope. Two cases carry most of the weight: in m26 X137 the D cell and the V cell each hold the turned FA128 at lower energy (71 and 74 deg against the host), so the turn seen in D+V is not binding; in m23 X90 the D cell gains 42 meV in the configuration of the D+V cell. In both, E_b rises by 42 meV against the built-start value.
- **Limit of this check, m26.** The V_t cell of m26 X137 is 28.6 meV below the built V cell of that region (FA128 turned by 74 deg). The vacancy is the same in all ten regions of m26, so the other nine built V cells are probably also not in their lowest state. Their quartets are matched (V and D+V both unturned; phi_max at most 9.7 deg outside X138), but they are matched in a higher state of the vacancy; the turned state was not propagated to them.

**Quartets with a flag or a matched-state cell.**

| host | dopant | site | phi_max (deg), FA, its distance to the site / to the vacancy (A) | that FA: D+V vs V / D vs host / V vs host (deg) | phi_max within / beyond 6 A of the site | matched-state cell | E - E(built V) (meV) | distinct state | phi_max with it (deg) | E_b as used (meV) | E_b with the matched V (meV) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| m02 | Cl | X90 | 1.8, C92, 4.3 / 4.8 | 4.3 / 5.6 / 1.4 | 1.8 / 0.7 | s2o_m02_VX90_tcl | -0.56 | no (returned) | 4.0 | -20.8 |  |
| m02 | Cl | X102 | 2.2, C104, 5.1 / 8.2 | 13.1 / 14.6 / 1.9 | 2.2 / 0.7 | s2o_m02_VX102_tcl | -0.56 | no (returned) | 5.9 | -12.0 |  |
| m02 | Cl | X138 | 28.1, C140, 4.5 / 7.4 | 27.9 / 1.3 / 2.9 | 28.1 / 0.9 | s2o_m02_VX138_tcl | 1.77 | yes | 10.8 | -21.8 | -23.5 |
| m22 | Cl | X90 | 45.3, C212, 4.5 / 8.4 | 22.2 / 23.9 / 3.9 | 45.3 / 6.8 | s2o_m22_VX90_tcl | 9.82 | yes | 27.3 | -22.7 | -32.5 |
| m22 | Cl | X102 | 3.5, C104, 4.4 / 8.1 | 26.4 / 25.7 / 2.3 | 3.5 / 1.0 | s2o_m22_Cl102_DVe |  |  |  | -7.0 |  |
| m26 | Cl | X137 | 77.0, C128, 4.7 / 4.7 | 21.0 / 70.9 / 73.6 | 77.0 / 6.4 | s2o_m26_VX137_tcl | -28.64 | yes | 77.0 | -13.7 | -13.7 |
| m26 | Cl | X138 | 22.6, C140, 4.4 / 8.3 | 1.2 / 23.0 / 1.8 | 22.6 / 3.8 | s2o_m26_Cl138_DVe |  |  |  | -18.6 |  |
| m23 | Cl | X90 | 24.7, C28, 4.5 / 5.0 | 32.6 / 55.6 / 20.9 | 24.7 / 18.7 | s2o_m23_VX90_tcl | 3.80 | yes | 47.6 | -6.4 | -6.4 |
| m23 | Cl | X125 | 27.5, C128, 4.8 / 5.1 | 3.8 / 25.1 / 25.7 | 27.5 / 1.2 | s2o_m23_Cl125_DVe |  |  |  | -53.0 |  |
| m23 | Cl | X126 | 16.0, C28, 8.7 / 5.0 | 2.5 / 18.3 / 21.3 | 8.1 / 16.0 | s2o_m23_Cl126_DVe | -0.50 | no (returned) | 16.6 | 4.9 |  |

**Matched-state re-relaxations.**

| cell | kind | free atoms taken from | steps (a, b, c) | E - E(lowest other start of that cell) (meV) | ended as | valid | used for the quartet |
|---|---|---|---|---|---|---|---|
| s2o_m02_Cl102_De | D | s2o_m02_Cl102_DVb | [150, 365, 0] | -0.92 | own state | yes | yes |
| s2o_m02_Cl138_De | D | s2o_m02_Cl138_DVb | [141, 249, 0] | 5.43 | own state | yes | no |
| s2o_m02_Cl90_DVe | D+V | s2o_m02_Cl90_D | [146, 2414, 0] | 0.01 | own state | yes | no |
| s2o_m02_Cl90_De | D | s2o_m02_Cl90_DVb | [131, 173, 0] | -5.66 | own state | yes | yes |
| s2o_m02_HX102_ecl | host, region relaxed | s2o_m02_Cl102_De | [190, 1443, 0] | 0.24 | own state | yes | no |
| s2o_m02_HX138_ecl | host, region relaxed | s2o_m02_Cl138_D | [98, 1286, 0] | -0.26 | own state | yes | no |
| s2o_m02_HX90_ecl | host, region relaxed | s2o_m02_Cl90_De | [205, 1496, 0] | -0.25 | own state | yes | no |
| s2o_m02_VX102_tcl | V | s2o_m02_Cl102_DVb | [228, 1350, 0] | -0.56 | own state | yes | no |
| s2o_m02_VX138_tcl | V | s2o_m02_Cl138_DVb | [187, 1656, 0] | 1.77 | own state | no, check [5] | no |
| s2o_m02_VX90_tcl | V | s2o_m02_Cl90_DVb | [240, 1506, 0] | -0.56 | own state | yes | no |
| s2o_m22_Cl102_DVe | D+V | s2o_m22_Cl102_D | [455, 661, 0] | -3.37 | own state | yes | yes |
| s2o_m22_Cl90_DVe | D+V | s2o_m22_Cl90_D | [321, 1732, 0] | 58.65 | own state | yes | no |
| s2o_m22_Cl90_De | D | s2o_m22_Cl90_DVd | [933, 370, 0] | 4.94 | own state | yes | no |
| s2o_m22_HX102_ecl | host, region relaxed | s2o_m22_Cl102_D | [899, 374, 0] | -0.50 | own state | yes | no |
| s2o_m22_HX125_ecl | host, region relaxed | s2o_m22_Cl125_D | [592, 643, 0] | 0.35 | own state | yes | no |
| s2o_m22_HX90_ecl | host, region relaxed | s2o_m22_Cl90_D | [132, 354, 0] | 19.68 | own state | yes | no |
| s2o_m22_VX90_tcl | V | s2o_m22_Cl90_DVd | [125, 499, 16] | 9.82 | own state | no, check [5] | no |
| s2o_m23_Cl125_DVe | D+V | s2o_m23_Cl125_D | [190, 1111, 0] | -0.25 | own state | yes | yes |
| s2o_m23_Cl126_DVe | D+V | s2o_m23_Cl126_D | [533, 237, 0] | -0.40 | own state | yes | yes |
| s2o_m23_Cl126_De | D | s2o_m23_Cl126_DVb | [212, 345, 0] | 19.02 | own state | yes | no |
| s2o_m23_Cl90_De | D | s2o_m23_Cl90_DVb | [295, 392, 0] | -41.93 | own state | no, check [5] | yes |
| s2o_m23_HX102_ecl | host, region relaxed | s2o_m23_Cl102_D | [505, 373, 0] | -2.11 | own state | yes | no |
| s2o_m23_HX125_ecl | host, region relaxed | s2o_m23_Cl125_D | [228, 346, 0] | 1.06 | own state | yes | no |
| s2o_m23_HX126_ecl | host, region relaxed | s2o_m23_Cl126_D | [131, 1870, 0] | -0.94 | own state | yes | no |
| s2o_m23_HX53_ecl | host, region relaxed | s2o_m23_Cl53_Db | [301, 366, 0] | -0.11 | own state | yes | no |
| s2o_m23_HX90_ecl | host, region relaxed | s2o_m23_Cl90_De | [650, 654, 0] | 36.05 | own state | yes | no |
| s2o_m23_VX126_tcl | V | s2o_m23_Cl126_DVb | [313, 804, 0] | -0.50 | own state | yes | no |
| s2o_m23_VX90_tcl | V | s2o_m23_Cl90_DVb | [548, 572, 0] | 3.80 | own state | yes | no |
| s2o_m26_Cl137_De | D | s2o_m26_Cl137_DVb | [1082, 328, 0] | -13.15 | own state | yes | yes |
| s2o_m26_Cl138_DVe | D+V | s2o_m26_Cl138_D | [1517, 1412, 5] | -0.11 | own state | yes | yes |
| s2o_m26_HX102_ecl | host, region relaxed | s2o_m26_Cl102_D | [157, 450, 4] | 0.69 | own state | yes | no |
| s2o_m26_HX125_ecl | host, region relaxed | s2o_m26_Cl125_D | [352, 470, 0] | 0.28 | own state | yes | no |
| s2o_m26_HX137_ecl | host, region relaxed | s2o_m26_Cl137_De | [298, 2135, 0] | 22.93 | own state | yes | no |
| s2o_m26_HX138_ecl | host, region relaxed | s2o_m26_Cl138_D | [783, 345, 0] | 0.25 | own state | yes | no |
| s2o_m26_HX222_ecl | host, region relaxed | s2o_m26_Cl222_D | [243, 985, 0] | -1.10 | own state | yes | no |
| s2o_m26_VX137_tcl | V | s2o_m26_Cl137_DVb | [407, 1680, 0] | -28.64 | own state | yes | yes |

## 9. DFT inputs and run list (nothing was run)

- **Inputs.** 188 pw.x inputs, one for every cell that has a geometry of its own (merged starts have none): m02 62, m22 43, m26 40, m23 43. Each is the archived c3b input of the corresponding cell (host; V of the site; D or D+V of the site) with only the `prefix` value (= file stem) and the rows of ATOMIC_POSITIONS replaced. `tot_charge` is 0 in the 78 host, H_e and D inputs and +1 in the 110 V and D+V inputs, as archived. Controls: the same procedure applied to the archived geometry reproduces the archived input byte for byte for all 188; an independent re-read finds every header line equal to the archived one except `prefix` and the positions equal to the relaxed geometry.
- sha256 of every input: `SHA256SUMS` inside the archive and [orb_tier_inputs_SHA256SUMS.txt](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L852).
- **Tranche 1, minimal: 25 single points, 155 min at 6.2 min each** (`RUN_TRANCHE1.txt`). The quartets are those where the ORB tier departs most from the DFT tier on MACE geometries and the quartet is clean (all cells valid, phi_max below 10 deg). The list can be cut after any block.
- **1A, m22 X102 and X125** (6 single points: V, D, D+V of each). e_h(X102) - e_h(X125): ORB on ORB geometries -43.2 meV; DFT tier on MACE geometries -122.8 meV; ORB on MACE geometries -107.9 meV. Needs neither host nor far cells. D+V states: collapsed a (s 1.22 A) and collapsed b (s -0.94 A); archived MACE cells s 0.97 and -0.41 A. m22 X102 is an archived collapsed cell: the ORB tier says its attraction of 72 meV is an artefact of the centred D cell.
- Dependence of tranche 1 on the selection rule: 5 of its 6 first-shell quartets use the same cells under the final rule and under built starts only; the exception is m22 X102, whose D+V cell is the matched-state seed (3.4 meV below the built start). With the built D+V start the predicted difference of block 1A is -39.8 instead of -43.2 meV; the built cell `s2o_m22_Cl102_DVb` is in `RUN_EXTRA.txt` (1 more single point) for whoever prefers the pre-specified selection.
- **1B, m26 X53 and X126** (6 single points: V, D, D+V of each). e_h(X53) - e_h(X126): ORB on ORB geometries -111.6 meV; DFT tier on MACE geometries -69.4 meV; ORB on MACE geometries -68.3 meV. Needs neither host nor far cells. D+V states: collapsed a (s 1.70 A) and collapsed a (s 0.88 A); archived MACE cells s 1.05 and 0.12 A. m26 X53 is an archived collapsed cell whose attraction ORB keeps (-74.8 meV); X126 is a site whose sign changes.
- **1C, m02 X125 and X126** (6 single points: V, D, D+V of each). e_h(X125) - e_h(X126): ORB on ORB geometries -20.4 meV; DFT tier on MACE geometries +36.8 meV; ORB on MACE geometries +51.1 meV. Needs neither host nor far cells. D+V states: bridging (s -0.55 A) and collapsed b (s -0.75 A); archived MACE cells s 0.44 and -0.32 A. m02 X125 is the decisive cell of the earlier two-position test; the ORB tier removes its +50 meV.
- **1D, m02 host and the two far quartets** (7 single points). Turns the two m02 E_b of block 1C into e_h: predicted +3.9 and +24.3 meV, against +50.4 and +13.6 in the DFT tier.
- What tranche 1 decides. If the three DFT differences on ORB geometries follow the ORB column, the off-centre D cell is real in DFT and the site-to-site Cl values of the archived tier are largely an artefact of unmatched Cl positions. If they follow the DFT-tier column, ORB's own minima are not DFT's and this tier should not be used. The same single points give DFT forces at ORB geometries (the archived cells have 78 meV/A RMS at MACE geometries), an independent measure of whether ORB's minima are nearer to DFT's.
- **Tranche 2, the rest of the cells used by the 44 quartets: 111 single points, 11.5 h** (`RUN_TRANCHE2.txt`; m02 Cl and host 18, m02 Sr 12, m22 Cl and host 25, m26 Cl and host 25, m23 Cl and host 31). With tranche 1 it gives every E_b, e_h and Y_h of this report at DFT level.
- **Extra, not needed for any e_h: 52 single points, 5.4 h** (`RUN_EXTRA.txt`): second states and matched-state cells that are not used. The pairs in the table of section 7 are two-position tests inside one composition, as in batch 1.
- No queue script is included; the lists are file names in run order.

## 10. Cost

| host | hosts | region-relaxed hosts (H_e) | V | D | D+V | of which merged starts | FIRE steps | sum of cell wall times (h) | not converged | invalid (failed checks) |
|---|---|---|---|---|---|---|---|---|---|---|
| m02 | 1 | 3 | 17 | 27 | 30 | 16 | 62126 | 18.8 | none | s2o_m02_VX138_tcl [5] |
| m22 | 1 | 3 | 11 | 21 | 27 | 20 | 48276 | 16.6 | none | s2o_m22_VX126 [5], s2o_m22_VX138 [5], s2o_m22_VX49 [5], s2o_m22_VX90_tcl [5] |
| m26 | 1 | 5 | 11 | 21 | 26 | 24 | 51287 | 17.6 | none | s2o_m26_Cl137_DVb [5] |
| m23 | 1 | 5 | 12 | 22 | 27 | 24 | 39945 | 11.8 | none | s2o_m23_Cl90_De [5] |

- Wall-clock: 15:05 to 15:24 GMT set-up and control; 15:24 to 17:35 serial driver (m02 host, 2666 steps, 25 min; first m02 cells; the three float64 validation cells); 17:41 to 10:07 threaded driver in four runs (207, 339, 342 and 95 min; 192 337 float32 and 495 float64 model calls). The sum of the cell wall times (64.8 h) exceeds the elapsed time because four cells ran at a time.
- Going from 0.01 to 0.003 eV/A lowers a cell by 11.1 meV on average for V (down to -65), 6.2 for D (down to -34) and 9.1 for D+V (down to -42): cells stop at 0.01 eV/A before cation turns are complete.
- A cell took between about 200 and 3400 FIRE steps. The long ones are slow cation turns at forces of 0.005 to 0.008 eV/A.

## Not done

- Step 6: the hosts m06, m16, m12, m32.
- No DFT calculation; no input was run; nothing was sent to the node.
- The lower vacancy state found in m26 (region X137) was not propagated to the other nine m26 regions and their D+V cells.
- The matched-state procedure was not iterated: after the seeds, the flags were not re-evaluated to trigger further seeds. No seeds were tried for unflagged quartets, so a lower state that no cell of a quartet reached by itself would not be found.
- No second start for the Sr cells and none for the V cells other than the matched-state seeds.
- Starts with a different perpendicular offset of Cl, or Cl off the Pb-Pb line, were not tried.
- No own-geometry test of the ORB omat checkpoint, no other potential, no thermal sampling.
- The hosts were relaxed to 0.005 eV/A as the project does, not to 0.003; region-relaxed copies of the host end within about 1 meV of it, up to 2.1 meV lower (m23 X102).
- No figure.

## Files

- [orb_tier_quartets.csv](orb_tier_quartets.csv): one row per quartet (44): the cells used, E_b and e_h in the variants of section 6, the DFT-tier and benchmark values, s of D and D+V, states, every start with its energy, FA diagnostics, matched-state cells.
- [orb_tier_cells.csv](orb_tier_cells.csv): one row per cell (272, merged starts included): start type, steps of the three stages, energies at 0.01 and 0.003 eV/A, final force, validity, s, charge for DFT, geometry sha256.
- [orb_tier_inputs.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L851): the 188 inputs, `SHA256SUMS`, the three run lists, `inputs.json`, `runlist.json`.
- [orb_tier_inputs_SHA256SUMS.txt](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L852): the sha256 list.
- [orb_tier_geometries.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L853): `cells/<name>/` with `start.extxyz`, `stage_0.01.extxyz`, `relaxed.extxyz`, `rec.json` and the FIRE traces for all 277 relaxations (validation and seed-check cells included); the regions, pair records and FA flags.
- [orb_tier_scripts.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L855): the scripts as run (`o00_lib.py` to `o09_report.py`; `o02_run_v1.py` is the serial driver), the logs of every run and the JSON files behind this report.
