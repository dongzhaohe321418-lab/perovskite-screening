> **Barriers superseded, 2026-12-26.** The band tops used here were not true saddle points. DFT at true saddles: [study 02](../../studies-2026-12/02-true-saddles/). Text below unchanged.

# Paired ORB NEB test of Sr beyond the first shell: tranche A (hosts m00 and m01)

Prepared 27 November 2026, 19:00 UTC; file links and this sentence added at 21:10 UTC, numbers unchanged. Tranche B is in `NEB_ORB_TRANCHE_B.md` (private archive); it adds one finding that bears on section 4 here: a force of 0.005 eV/A is not a safe stopping point either (one end point fell a further 52 meV after passing it), whereas all 16 end points of this tranche changed by at most 1.3 meV between 0.005 and 0.002 eV/A. Every energy in this note is an ORB v3 number (a charge-blind machine-learned potential). They are potential-level numbers, not results about the material; the DFT single points prepared here are what can turn them into results.

## 0. Declarations

**Deviations from the design**

1. *Precision during optimisation.* Relaxations and band optimisation ran with the ORB model in float32 (2.7 times faster on this laptop: 0.5 s instead of 1.4 s per evaluation with 4 threads). On a test image the float32 and float64 forces differ by at most 4.2e-6 eV/A and the energies by up to 0.11 meV. Every energy and force reported here, and every convergence statement, was recomputed in float64 on the delivered geometries.
2. *End-point optimiser.* FIRE for at most 120 steps, then BFGS, instead of FIRE alone. FIRE alone stalled on the soft FA coordinate (section 4). For m00p0 host/initial the first run used 1008 FIRE steps before BFGS took over.
3. *End points taken beyond 0.005 eV/A,* to 0.002 eV/A. Energies at 0.01 and 0.005 are recorded.
4. *Mobile set.* FA cations touched by a 4 A shell of an Sr site were made mobile as whole molecules (the design names whole molecules only for the 6 A region). This adds 14 atoms in m00p0 and 21 in m01p0 over an atom-by-atom reading (section 3).
5. *Band schedule.* Host bands ran 38 (m00p0) and 43 (m01p0) steps without a climbing image (until the NEB force fell below 0.10 eV/A) before the climbing image was switched on. Sr bands climbed from the first step. Interior images of an Sr band are the host images shifted by the linear blend of the two end-point displacements.
6. *FA-match restart.* The restart moves only the mismatched FA cations (their coordinates are taken from the other cell), not the whole cell, and the restarted cell is adopted only if it is lower in energy by more than 1 meV.
7. *Geometries are stored to 1e-8 A.* The bands were written as extxyz with eight decimals; the float64 evaluation and the pw.x inputs use exactly those stored coordinates.
8. *Delivery in two parts.* The 12 host and S2 inputs were sent at 18:08 UTC as `neb_orb_trancheA_part1_host_S2_inputs.tar.gz`; the complete archive (18:43 UTC) contains the same 12 files with identical hashes plus F and N.

**Bands not converged.** None at the design criterion: all eight bands reached 0.03 eV/A (0.026 to 0.030 eV/A when recomputed in float64). **That criterion is too loose for this energy surface**, and the ORB barrier read-outs are provisional for that reason (section 6). Two checks show it. (a) The m00p0 host band, continued with BFGS towards 0.01 eV/A, was stopped after 66 steps without converging: KRA had fallen from 438.4 to 404.3 meV and the largest NEB force was still moving between 0.03 and 0.11 eV/A. (b) Both host bands, continued for 60 further FIRE steps from the delivered geometry, lost a further 9.9 meV (m00p0) and 14.9 meV (m01p0) of KRA.

**Change against my message of 18:43 UTC.** That message announced a tightening pass on all eight bands. Check (a) showed that it would not converge at an affordable cost on this laptop (one process, four threads; a BFGS step on a band took 6 s), so it was stopped after the m00p0 host band and replaced by control (b). No band was tightened; the delivered inputs are unchanged.

**Held steps.** None.

**Not done.** See section 9.

## 1. Summary

- **Delivered:** 24 pw.x single-point inputs (two paths, four placements, two end points and the climbing image each), with hashes and a run order. The host and S2 bands come first.
- **Free FA cations change the hop.** With the organic cations free the ORB host barriers (KRA) are 438 meV (m00p0) and 277 meV (m01p0) at the design convergence, and they fall further when the bands are continued (section 6). On the pilot's FA-frozen MACE geometries the same potential gives 512 and 308 meV.
- **The FA coordinate has several minima, and loose relaxations stop above them.** In m00p0 one FA has two orientations 79 degrees apart that are both minima of the initial state; the one reached from the pristine host is 11.2 meV higher. In m01p0 three FA (31, 46 and 13 degrees) differ between the two end points and both end points are stable against the swap, so that hop includes FA re-orientation. An energy 37 meV above the minimum was reached with the largest force already below 0.01 eV/A.
- **End-point read-out (converged to 0.002 eV/A).** Sr shifts the energy difference between the two vacancy sites of the hop by +12.4 and +8.0 meV at S2, by -2.0 and +26.4 meV at F, and by +18.1 and +10.4 meV at N (m00p0, m01p0; each against the undoped host). At ORB level the "far" site of m01p0, 9.7 A from both iodide sites, is therefore not a neutral reference.
- **Barrier read-out (provisional).** At 0.03 eV/A the S2 minus F difference in KRA is -8.8 meV (m00p0) and -8.5 meV (m01p0); it stays at -8.8 and -7.0 meV when each band is compared with the host band continued for the same number of steps, so at ORB level Sr at S2 gives a slightly lower barrier than Sr at F in both paths. The differences against the undoped host are not resolved: S2 minus host lies between -6.0 and -1.6 meV (m00p0) and between -3.3 and +10.4 meV (m01p0), F minus host between +2.8 and +7.2 and between +5.2 and +17.4 meV, depending on whether the residual relaxation of the host band is discounted. Nothing here points to an outer-shell barrier change of the order of 0.1 eV.
- **Positive control.** Sr at N changes KRA by +21.5 to +30.8 meV in m00p0 and by -23.5 to -9.8 meV in m01p0: a first-shell effect of a few tens of meV with opposite sign in the two paths.
- **Pilot comparison.** The pilot's ORB numbers (+3.6 and +3.6 meV, omat file) are reproduced exactly. The mpa file gives +2.7 and -6.2 meV on the same MACE geometries.

## 2. What was built

**Potential.** ORB v3 conservative-inf, MPtrj+Alexandria file (`orb-v3-conservative-inf-mpa-20250404.ckpt`, sha256 `bd1840d1488f3cd01d213970d9618a63f971590ad45e5e83bf5404d4b95d216a`), orb-models 0.5.5, CPU. The potential carries no charge information; every cell is a 232-atom vacancy cell that the DFT inputs treat as charge +1.

**Cells and hop.** For each path the relaxed 233-atom host (FA19 Cs1 Pb20 I60) loses iodide *j*; iodide *i* is the moving atom. Initial image: vacancy at *j* (iodide on site *i*). Final image: vacancy at *i* (iodide on site *j*). Atom order is the host order with atom *j* removed; an Sr placement changes the symbol of one Pb in place. The cell is the host cell, fixed.

**Placements.** host (no Sr); N (Sr on the B site shared by the two iodide sites); S2 (nearest B site outside the first shells of both end points); F (farthest B site, ranked by the smaller of its two distances to the iodide sites).

**Mobile set**, identical for the four placements of a path: every atom within 6 A of the straight segment joining the two iodide sites (this includes both sites), plus every atom within 4 A of the N, S2 and F sites; an FA cation with any atom inside either region is mobile as a whole molecule. All other atoms stay at their host positions (verified: largest displacement of a fixed atom is 0.0 A in every image).

**End points.** Host: FIRE (ASE 3.29 defaults) for at most 120 steps, then BFGS (maxstep 0.1 A) to 0.01, on to 0.005 and on to 0.002 eV/A; energies are recorded at each threshold. Sr placements: the relaxed host end points with Pb replaced by Sr, same optimiser sequence.

**FA-match rule.** The rigid-body rotation of each mobile FA between two cells is the angle of the best-fit (Kabsch) rotation of its eight atoms. After the host end points are relaxed, any FA that differs by more than 10 degrees between the two end points triggers a trial: the cell in which that FA is less rotated against the pristine host is restarted with the FA coordinates of the other cell and relaxed again; the trial replaces the cell only if its energy is lower by more than 1 meV. For an Sr placement, an FA that differs by more than 10 degrees from the host end point triggers a trial in which the host cell is restarted from the Sr-cell geometry (Sr changed back to Pb), to see whether the host end point was resting on a slope.

**Band.** Seven images (five interior). Host: IDPP interpolation between the relaxed end points (ASE `NEB.interpolate(method='idpp')`), improved-tangent NEB with spring constant 0.1 eV/A^2, FIRE; non-climbing until the largest NEB force is below 0.10 eV/A (at most 60 steps), then climbing image to 0.03 eV/A. Sr placements: the relaxed host band with Pb replaced by Sr, each interior image shifted by the linear blend of the two end-point displacements (Sr end point minus host end point), climbing image from the first step, FIRE to 0.03 eV/A.

**Evaluation.** Every energy and force quoted in the tables below was recomputed in float64 on the delivered geometries (`score.py`); the NEB force of an interior image is the improved-tangent climbing-image force rebuilt from those float64 energies and forces.

**DFT inputs.** For each band the two end points and the climbing image, written with the pilot's `qe_header.template` (sha256 `eefc6f16...dd0f3`) and the conventions of its `prepare_dft.py`: `tot_charge = 1.0`, 232 atoms, species lines in template order with the Sr line removed when no Sr is present, atoms in band order, positions with 12 decimals, `prefix` = file stem, `pseudo_dir = '/data/pseudo'`, `outdir = './tmp'`. Difference from the pilot: CELL_PARAMETERS are printed with the full precision of the host file (shortest exact representation of each double). Each file was read back with ASE and checked (232 atoms, species, positions to 1e-10 A, cell to 1e-12 A, charge, prefix).

## 3. Paths, Sr sites and mobile set

| path | host | moving iodide i / removed iodide j (host numbering, zero-based) | site-to-site distance (A) | N site (Pb index; distance to i, j in A) | S2 site | F site | mobile atoms (of 232) | mobile FA (of 19) | mobile Pb / I / Cs |
|---|---|---|---:|---|---|---|---:|---:|---|
| m00p0 | m00 | 1 / 126 | 4.562 | 0 (3.33, 3.26) | 196 (6.76, 7.46) | 172 (10.05, 12.12) | 85 | 7 | 5 / 23 / 1 |
| m01p0 | m01 | 2 / 13 | 4.537 | 0 (3.28, 3.25) | 124 (9.60, 6.87) | 112 (9.68, 9.70) | 109 | 10 | 5 / 23 / 1 |

The 6 A region alone (whole molecules) holds 58 atoms and 5 FA in m00p0, and 74 atoms and 7 FA in m01p0. Adding the 4 A shells of the three Sr sites atom by atom would give 71 and 88 mobile atoms, with 2 and 3 FA cations only partly mobile (2 and 3 of their atoms lie inside a shell). I completed those cations to whole molecules, which gives the 85 and 109 atoms used (departure 4). The single Cs is mobile in both paths.

## 4. Convergence

**End points.** All 16 end points reached 0.01, 0.005 and 0.002 eV/A; the float64 force on the delivered geometries is at most 0.0020 eV/A on any mobile atom. The energy fell by up to 36 meV between the 0.01 and the 0.005 threshold (m01p0 host, initial state: 200 BFGS steps between the two thresholds) and by at most 1.3 meV between 0.005 and 0.002 eV/A, so 0.01 eV/A is not a safe stopping point on this energy surface.

FIRE alone did not converge the soft FA coordinate. In the first run (m00p0 host, initial state) FIRE passed 0.01 eV/A at step 308 with E = -1071.3981 eV and then ran 700 further steps without reaching 0.005 (step 1008: E = -1071.4177 eV, largest force 0.0125 eV/A, the force oscillating between 0.006 and 0.24 eV/A). BFGS from that geometry reached 0.002 eV/A in 123 steps at E = -1071.4354 eV: the geometry at which FIRE first reported 0.01 eV/A lay 37 meV above the minimum of its own basin. I stopped that run and changed the protocol for every end point to FIRE for at most 120 steps followed by BFGS (departure 2). The row for m00p0 host/ini below is the relaxation after the FA-match restart (section 5), which replaced that first geometry.

| path | placement | end | FIRE steps (reached 0.01?) | steps to 0.01 | steps to 0.005 | total steps | E(0.005) - E(0.01) (meV) | E(final) - E(0.005) (meV) | reached 0.005 / 0.002 | fmax final, float32 (eV/A) | fmax mobile, float64 (eV/A) |
|---|---|---|---|---:|---:|---:|---:|---:|---|---:|---:|
| m00p0 | host | ini | 120 (no) | 168 | 202 | 236 | -0.61 | -0.24 | yes / yes | 0.0020 | 0.0020 |
| m00p0 | host | fin | 120 (no) | 403 | 428 | 460 | -0.85 | -0.12 | yes / yes | 0.0013 | 0.0012 |
| m00p0 | N | ini | 111 (yes) | 111 | 159 | 222 | -3.78 | -0.12 | yes / yes | 0.0019 | 0.0018 |
| m00p0 | N | fin | 111 (yes) | 111 | 150 | 195 | -3.91 | -0.24 | yes / yes | 0.0016 | 0.0016 |
| m00p0 | S2 | ini | 63 (yes) | 63 | 100 | 144 | -1.95 | -0.37 | yes / yes | 0.0017 | 0.0017 |
| m00p0 | S2 | fin | 45 (yes) | 45 | 93 | 123 | -2.69 | -0.24 | yes / yes | 0.0017 | 0.0017 |
| m00p0 | F | ini | 56 (yes) | 56 | 105 | 142 | -1.95 | -0.12 | yes / yes | 0.0018 | 0.0018 |
| m00p0 | F | fin | 61 (yes) | 61 | 101 | 135 | -1.59 | -0.24 | yes / yes | 0.0020 | 0.0020 |
| m01p0 | host | ini | 120 (no) | 272 | 472 | 522 | -36.25 | -0.37 | yes / yes | 0.0019 | 0.0019 |
| m01p0 | host | fin | 120 (no) | 350 | 395 | 432 | -1.95 | -0.24 | yes / yes | 0.0019 | 0.0019 |
| m01p0 | N | ini | 85 (yes) | 85 | 200 | 256 | -6.10 | -0.49 | yes / yes | 0.0019 | 0.0019 |
| m01p0 | N | fin | 81 (yes) | 81 | 180 | 257 | -8.30 | -0.49 | yes / yes | 0.0018 | 0.0019 |
| m01p0 | S2 | ini | 53 (yes) | 53 | 117 | 249 | -4.39 | -1.34 | yes / yes | 0.0016 | 0.0016 |
| m01p0 | S2 | fin | 47 (yes) | 47 | 109 | 127 | -4.15 | -0.12 | yes / yes | 0.0018 | 0.0018 |
| m01p0 | F | ini | 28 (yes) | 28 | 114 | 210 | -3.30 | -1.10 | yes / yes | 0.0019 | 0.0019 |
| m01p0 | F | fin | 56 (yes) | 56 | 98 | 130 | -1.59 | -0.37 | yes / yes | 0.0016 | 0.0016 |

**Bands.** All eight bands met 0.03 eV/A (largest NEB force on any atom of any interior image, climbing image included). "NEB steps" counts optimiser steps, each of which evaluates the five interior images; for the host bands it includes the 38 and 43 steps without a climbing image. The climbing image is image 3 in every band.

| path | placement | E_fwd (meV) | E_rev (meV) | KRA (meV) | E_fin - E_ini (meV) | peak image | NEB steps | NEB max force, float64 (eV/A) | reached 0.03 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| m00p0 | host | 429.9 | 446.8 | 438.3 | -16.9 | 3 | 178 | 0.0300 | yes |
| m00p0 | N | 460.4 | 459.3 | 459.9 | +1.2 | 3 | 49 | 0.0299 | yes |
| m00p0 | S2 | 430.1 | 434.7 | 432.4 | -4.6 | 3 | 16 | 0.0266 | yes |
| m00p0 | F | 431.7 | 450.6 | 441.1 | -18.9 | 3 | 16 | 0.0279 | yes |
| m01p0 | host | 254.6 | 298.6 | 276.6 | -44.0 | 3 | 138 | 0.0299 | yes |
| m01p0 | N | 236.3 | 269.9 | 253.1 | -33.6 | 3 | 40 | 0.0290 | yes |
| m01p0 | S2 | 255.3 | 291.3 | 273.3 | -36.0 | 3 | 41 | 0.0278 | yes |
| m01p0 | F | 273.0 | 290.6 | 281.8 | -17.6 | 3 | 35 | 0.0263 | yes |

The force criterion was met while the bands were still moving along soft directions. The table gives KRA at the first and last climbing step and its change over the last 20 steps (or over the whole run where it was shorter), from the float32 energies logged at every step. The Sr bands, which start from the relaxed host band, needed only 16 to 49 steps. Section 6 separates how much of their change is residual relaxation of the host band.

| path | placement | climbing steps | KRA first step (meV) | KRA last step (meV) | change over last (up to 20) steps (meV) |
|---|---|---:|---:|---:|---:|
| m00p0 | host | 140 | 513.8 | 438.4 | -1.3 (20) |
| m00p0 | N | 49 | 508.1 | 459.8 | -9.4 (20) |
| m00p0 | S2 | 16 | 435.9 | 432.4 | -3.5 (16) |
| m00p0 | F | 16 | 448.1 | 441.1 | -6.9 (16) |
| m01p0 | host | 95 | 330.3 | 276.6 | -1.7 (20) |
| m01p0 | N | 40 | 318.3 | 253.2 | -9.2 (20) |
| m01p0 | S2 | 41 | 319.3 | 273.4 | -9.8 (20) |
| m01p0 | F | 35 | 311.6 | 281.9 | -8.4 (20) |

## 5. FA-orientation match

FA cations are numbered as molecules in order of their lowest atom index (the list is in `mobile_sets.json` in the bands archive). Rotations are rigid-body angles between two cells; 10 degrees is the flag.

**m00p0, host end points.** After the first relaxation the two end points differed by 81.3 degrees in FA 9 and 17.0 degrees in FA 12, both less rotated in the initial state. The initial state, restarted with those two cations in their final-state orientation, relaxed to -1071.4467 eV, 11.2 meV below the first initial state (-1071.4354 eV, which was itself converged to 0.0014 eV/A); FA 9 ended 79.1 degrees from its first orientation. The restarted cell was adopted, after which the two end points agree to 7.0 degrees. The first geometry is kept as `host_ini_superseded.extxyz`. The orientation inherited from the pristine host is thus a metastable minimum of the initial state at ORB level.

**m01p0, host end points.** FA 1, 5 and 9 differ by 31.1, 45.6 and 13.2 degrees. The initial state restarted with FA 1 and 5 in the final-state orientation went back to its own geometry (0.4 and 0.2 degrees from it, energy +0.5 meV). The final state restarted with FA 9 in the initial-state orientation went back likewise (0.07 degrees, 0.0 meV). The mismatch is a property of the two minima at ORB level, the band stays flagged, and its barrier is that of an iodide hop together with FA re-orientation.

**Sr placements against the host band.** No end point of an S2 or F band differs from the host end point by more than 9.0 degrees, and the pattern of end-point differences follows the host. One flag: in m01p0 with Sr at N, FA 9 of the final state is 16.0 degrees from the host final state (and above 10 degrees from image 2 onwards). The host final state restarted from that geometry (Sr changed back to Pb) returned to the host minimum (all FA within 0.5 degrees, 0.0 meV), so the host was not resting on a slope and the difference is a response to Sr on the adjacent site.

| path | placement | max ini-vs-fin | FA flagged ini-vs-fin (>10) | max vs host band, images 0..6 | flagged vs host | max change of ini-vs-fin pattern vs host |
|---|---|---:|---|---|---|---:|
| m00p0 | host | 7.0 | none | - | - | - |
| m00p0 | N | 7.5 | none | 5.3 4.7 3.7 3.3 3.4 3.1 2.9 | none | 3.6 |
| m00p0 | S2 | 7.9 | none | 2.4 2.2 2.1 2.1 2.0 2.0 2.0 | none | 0.9 |
| m00p0 | F | 7.8 | none | 2.4 2.3 2.3 2.2 2.2 2.2 2.1 | none | 0.8 |
| m01p0 | host | 45.6 | 1, 5, 9 | - | - | - |
| m01p0 | N | 45.2 | 1, 5, 9 | 9.8 9.9 10.9 11.8 12.6 14.1 16.0 | {"2": [9], "3": [9], "4": [9], "5": [9], "6": [9]} | 2.4 |
| m01p0 | S2 | 45.8 | 1, 5, 9 | 8.1 6.4 4.6 3.7 3.4 3.1 3.2 | none | 6.7 |
| m01p0 | F | 45.0 | 1, 5, 9 | 9.0 7.7 6.5 5.7 5.2 4.1 2.9 | none | 6.4 |

## 6. ORB read-outs (potential-level numbers, not results about the material)

E_fwd = E_peak - E_ini, E_rev = E_peak - E_fin, KRA = E_peak - (E_ini + E_fin)/2 (table in section 4). The paired differences are listed below. The column d(E_fin - E_ini) is the shift of the energy difference between the two vacancy sites; it is the site-energy read-out that needs no Pb/Sr reference. For S2 - F, which have the same composition, the two direct end-point differences are also given. They contain the energy difference between the two Sr sites themselves (no vacancy-free Sr cells were computed here), so only their difference, which is the d(E_fin - E_ini) entry, isolates the vacancy.

| path | pair | d KRA | d E_fwd | d E_rev | d (E_fin - E_ini) | E_ini(S2) - E_ini(F) | E_fin(S2) - E_fin(F) |
|---|---|---:|---:|---:|---:|---:|---:|
| m00p0 | N-host | +21.5 | +30.6 | +12.5 | +18.1 |  |  |
| m00p0 | S2-host | -6.0 | +0.2 | -12.2 | +12.4 |  |  |
| m00p0 | F-host | +2.8 | +1.8 | +3.8 | -2.0 |  |  |
| m00p0 | S2-F | -8.8 | -1.6 | -15.9 | +14.4 | -30.1 | -15.8 |
| m01p0 | N-host | -23.5 | -18.2 | -28.7 | +10.4 |  |  |
| m01p0 | S2-host | -3.3 | +0.7 | -7.3 | +8.0 |  |  |
| m01p0 | F-host | +5.2 | +18.4 | -8.0 | +26.4 |  |  |
| m01p0 | S2-F | -8.5 | -17.7 | +0.7 | -18.4 | +14.0 | -4.4 |

**How far these numbers can be trusted.**

- *End-point quantities* (last three columns) rest on relaxations converged to 0.002 eV/A, where the energy changed by at most 1.3 meV between 0.005 and 0.002 eV/A. Subject to the FA-match checks of section 5 they are firm at ORB level.
- *Barrier quantities* (d KRA, d E_fwd, d E_rev) are provisional, because 0.03 eV/A does not fix the saddle energy to the few meV that matter here. The host band of m00p0, continued with BFGS, lost 34.1 meV of KRA in 66 steps (438.4 to 404.3 meV) and was still moving. Each Sr band starts from the host band and stops after its own number of steps (16 to 49), so part of every difference against the host is relaxation that the host band was not given.

**Control: host band continued for the same number of steps.** Each host band was restarted from its delivered geometry with a fresh FIRE run, exactly as the Sr bands were, and run for 60 steps with the energies logged at every step. The table lists the host KRA drift after as many steps as each Sr band took, the difference as delivered, and the difference at equal step count.

| path | placement | steps n | host-band KRA drift after n steps (meV) | d KRA vs host, as delivered (meV) | d KRA vs host at equal step count (meV) |
|---|---|---:|---:|---:|---:|
| m00p0 | N | 49 | -9.3 | +21.5 | +30.8 |
| m00p0 | S2 | 16 | -4.4 | -6.0 | -1.6 |
| m00p0 | F | 16 | -4.4 | +2.8 | +7.2 |
| m00p0 | S2 - F | 16 / 16 | +0.0 | -8.8 | -8.8 |
| m01p0 | N | 40 | -13.7 | -23.5 | -9.8 |
| m01p0 | S2 | 41 | -13.7 | -3.3 | +10.4 |
| m01p0 | F | 35 | -12.2 | +5.2 | +17.4 |
| m01p0 | S2 - F | 41 / 35 | -1.5 | -8.5 | -7.0 |

Reading of the control. The delivered difference assumes that the Sr band did not drift along the soft directions during its run; the equal-step difference assumes that it drifted as much as the restarted host band, which is an upper estimate because the Sr band starts with larger forces in the stiff directions. The two columns therefore bracket the difference. S2 - F is the only barrier difference that survives this test (-8.8 and -7.0 meV at equal step count against -8.8 and -8.5 meV as delivered), because the S2 and F bands were treated alike. For S2 - host and F - host the bracket is wider than the effect in m01p0 and comparable to it in m00p0. A converged answer needs all four bands of a path brought to a common, much tighter criterion (0.01 eV/A or below), which was not done.

*Positive control.* Sr at N changes KRA by +21.5 to +30.8 meV in m00p0 and by -23.5 to -9.8 meV in m01p0. The pilot's rigid-arc MACE profiles gave -113 and -121 meV for the same placement.

*What this means for the DFT single points.* The images of an S2 or F band stay close to the host band (largest FA rotation against the corresponding host image 2.4 degrees in m00p0 and 9.0 degrees in m01p0; 3.7 and 5.7 degrees at the m01p0 climbing images), so DFT differences between placements compare nearly matched geometries. The DFT climbing-image energies are not energies of converged saddle points, and the same residual-relaxation caveat applies to DFT differences against the host.

**Per image.** An asterisk marks the climbing image. The per-image FA rotations of every mobile FA and the Cartesian position of the moving iodide are in the results table (columns `FA_rot_vs_pristine_deg`, `iodide_x/y/z`).

| path | placement | image | E - E_ini | max force on mobile atoms (eV/A) | NEB force max (eV/A) | s | off-line (A) | I-B(N site) (A) | max FA rot |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| m00p0 | host | 0 | 0.0 | 0.0020 | - | -0.018 | 0.417 | 3.218 | 72.4 |
| m00p0 | host | 1 | 79.3 | 0.2006 | 0.0223 | 0.088 | 0.274 | 3.135 | 69.7 |
| m00p0 | host | 2 | 316.7 | 0.2303 | 0.0261 | 0.270 | 0.332 | 3.013 | 68.4 |
| m00p0 | host | 3* | 429.9 | 0.0287 | 0.0287 | 0.470 | 0.427 | 2.982 | 68.2 |
| m00p0 | host | 4 | 300.0 | 0.2562 | 0.0300 | 0.667 | 0.481 | 3.011 | 69.0 |
| m00p0 | host | 5 | 53.2 | 0.1764 | 0.0250 | 0.853 | 0.463 | 3.141 | 71.2 |
| m00p0 | host | 6 | -16.9 | 0.0012 | - | 0.972 | 0.306 | 3.206 | 74.8 |
| m00p0 | N | 0 | 0.0 | 0.0018 | - | -0.013 | 0.395 | 3.250 | 72.8 |
| m00p0 | N | 1 | 75.0 | 0.1931 | 0.0222 | 0.083 | 0.334 | 3.230 | 69.5 |
| m00p0 | N | 2 | 339.1 | 0.2256 | 0.0294 | 0.267 | 0.463 | 3.111 | 67.8 |
| m00p0 | N | 3* | 460.4 | 0.0256 | 0.0256 | 0.472 | 0.571 | 3.072 | 67.3 |
| m00p0 | N | 4 | 326.1 | 0.2832 | 0.0299 | 0.668 | 0.606 | 3.119 | 68.1 |
| m00p0 | N | 5 | 62.2 | 0.1441 | 0.0187 | 0.855 | 0.519 | 3.221 | 70.6 |
| m00p0 | N | 6 | 1.2 | 0.0016 | - | 0.967 | 0.317 | 3.243 | 74.7 |
| m00p0 | S2 | 0 | 0.0 | 0.0017 | - | -0.019 | 0.411 | 3.231 | 71.8 |
| m00p0 | S2 | 1 | 79.9 | 0.2002 | 0.0200 | 0.084 | 0.276 | 3.145 | 68.8 |
| m00p0 | S2 | 2 | 317.5 | 0.2268 | 0.0223 | 0.267 | 0.341 | 3.015 | 67.5 |
| m00p0 | S2 | 3* | 430.1 | 0.0240 | 0.0241 | 0.468 | 0.442 | 2.985 | 67.3 |
| m00p0 | S2 | 4 | 306.7 | 0.2487 | 0.0266 | 0.665 | 0.494 | 3.011 | 68.1 |
| m00p0 | S2 | 5 | 64.5 | 0.1711 | 0.0246 | 0.852 | 0.474 | 3.139 | 70.4 |
| m00p0 | S2 | 6 | -4.6 | 0.0017 | - | 0.968 | 0.323 | 3.207 | 74.2 |
| m00p0 | F | 0 | 0.0 | 0.0018 | - | -0.018 | 0.403 | 3.228 | 73.0 |
| m00p0 | F | 1 | 75.5 | 0.1966 | 0.0206 | 0.082 | 0.263 | 3.148 | 69.9 |
| m00p0 | F | 2 | 317.8 | 0.2299 | 0.0240 | 0.266 | 0.330 | 3.018 | 68.5 |
| m00p0 | F | 3* | 431.7 | 0.0264 | 0.0264 | 0.467 | 0.430 | 2.986 | 68.3 |
| m00p0 | F | 4 | 298.3 | 0.2591 | 0.0279 | 0.667 | 0.483 | 3.013 | 69.1 |
| m00p0 | F | 5 | 49.2 | 0.1687 | 0.0256 | 0.855 | 0.461 | 3.140 | 71.4 |
| m00p0 | F | 6 | -18.9 | 0.0020 | - | 0.968 | 0.306 | 3.200 | 75.5 |
| m01p0 | host | 0 | 0.0 | 0.0019 | - | -0.018 | 0.223 | 3.294 | 37.2 |
| m01p0 | host | 1 | 18.8 | 0.0277 | 0.0123 | 0.042 | 0.100 | 3.237 | 37.2 |
| m01p0 | host | 2 | 107.2 | 0.1450 | 0.0291 | 0.178 | 0.133 | 3.116 | 37.4 |
| m01p0 | host | 3* | 254.6 | 0.0319 | 0.0299 | 0.430 | 0.283 | 3.027 | 37.7 |
| m01p0 | host | 4 | 183.4 | 0.1737 | 0.0238 | 0.624 | 0.426 | 3.048 | 37.9 |
| m01p0 | host | 5 | -1.3 | 0.0896 | 0.0125 | 0.807 | 0.543 | 3.196 | 37.9 |
| m01p0 | host | 6 | -44.0 | 0.0019 | - | 0.867 | 0.516 | 3.245 | 47.1 |
| m01p0 | N | 0 | 0.0 | 0.0019 | - | 0.023 | 0.168 | 3.264 | 36.3 |
| m01p0 | N | 1 | 14.5 | 0.0248 | 0.0133 | 0.077 | 0.100 | 3.245 | 36.5 |
| m01p0 | N | 2 | 94.6 | 0.1548 | 0.0278 | 0.203 | 0.207 | 3.173 | 37.0 |
| m01p0 | N | 3* | 236.3 | 0.0301 | 0.0290 | 0.448 | 0.361 | 3.099 | 37.5 |
| m01p0 | N | 4 | 168.3 | 0.1734 | 0.0270 | 0.629 | 0.499 | 3.138 | 37.8 |
| m01p0 | N | 5 | 3.9 | 0.0698 | 0.0169 | 0.799 | 0.556 | 3.265 | 38.0 |
| m01p0 | N | 6 | -33.6 | 0.0019 | - | 0.851 | 0.515 | 3.288 | 47.5 |
| m01p0 | S2 | 0 | 0.0 | 0.0016 | - | -0.029 | 0.210 | 3.328 | 38.6 |
| m01p0 | S2 | 1 | 19.0 | 0.0210 | 0.0152 | 0.029 | 0.075 | 3.278 | 38.5 |
| m01p0 | S2 | 2 | 106.2 | 0.1384 | 0.0270 | 0.162 | 0.135 | 3.147 | 38.6 |
| m01p0 | S2 | 3* | 255.3 | 0.0269 | 0.0278 | 0.427 | 0.279 | 3.028 | 38.9 |
| m01p0 | S2 | 4 | 181.3 | 0.1736 | 0.0238 | 0.623 | 0.447 | 3.047 | 39.0 |
| m01p0 | S2 | 5 | 3.4 | 0.0712 | 0.0113 | 0.806 | 0.570 | 3.192 | 39.0 |
| m01p0 | S2 | 6 | -36.0 | 0.0018 | - | 0.860 | 0.540 | 3.236 | 46.8 |
| m01p0 | F | 0 | 0.0 | 0.0019 | - | -0.014 | 0.212 | 3.298 | 38.6 |
| m01p0 | F | 1 | 18.6 | 0.0210 | 0.0160 | 0.042 | 0.071 | 3.256 | 38.6 |
| m01p0 | F | 2 | 111.0 | 0.1556 | 0.0263 | 0.174 | 0.128 | 3.136 | 38.9 |
| m01p0 | F | 3* | 273.0 | 0.0258 | 0.0254 | 0.437 | 0.274 | 3.030 | 39.3 |
| m01p0 | F | 4 | 199.2 | 0.1741 | 0.0232 | 0.631 | 0.431 | 3.054 | 39.5 |
| m01p0 | F | 5 | 21.0 | 0.0719 | 0.0120 | 0.811 | 0.550 | 3.204 | 39.6 |
| m01p0 | F | 6 | -17.6 | 0.0016 | - | 0.864 | 0.519 | 3.245 | 46.9 |

## 7. Comparison with the pilot

Single points on the pilot's six MACE bands (five images each, FA and Cs at host positions), float64, with both ORB files. The omat file (sha256 `0a41ef11...b6c0f0`, the hash listed in the pilot's `input_hashes.json`) reproduces the pilot's ORB energies to better than 0.0001 meV and therefore its S2-F KRA differences of +3.6 and +3.6 meV. The mpa file, which is the one benchmarked against the project's DFT, gives +2.7 meV (m00) and -6.2 meV (m01) on the same geometries.

| host | potential (pilot MACE geometries, 5 images) | S2-host KRA | F-host KRA | S2-F KRA | S2-F fwd | S2-F rev | peak images host/S2/F |
|---|---|---:|---:|---:|---:|---:|---|
| m00 | MACE-MP-0 medium (pilot, neb.jsonl) | +10.88 | +1.86 | +9.02 | +10.36 | +7.68 | 2/2/2 |
| m00 | ORB omat (pilot json) | +5.41 | +1.82 | +3.59 | +3.80 | +3.37 | 2/2/2 |
| m00 | ORB omat (this task, float64) | +5.41 | +1.82 | +3.59 | +3.80 | +3.37 | 2/2/2 |
| m00 | ORB mpa (this task, float64) | +7.00 | +4.32 | +2.68 | +4.24 | +1.12 | 2/2/2 |
| m00 | max abs difference pilot json vs this task (omat energies, meV) | 0.0000 | | | | | |
| m00 | ORB mpa absolute KRA host/S2/F (meV); max force on any atom of the host band (eV/A) | 512.0/519.0/516.3 | 0.466 | | | | |
| m01 | MACE-MP-0 medium (pilot, neb.jsonl) | -1.05 | +7.17 | -8.22 | -8.46 | -7.98 | 2/2/2 |
| m01 | ORB omat (pilot json) | +2.94 | -0.71 | +3.65 | +2.39 | +4.91 | 2/2/2 |
| m01 | ORB omat (this task, float64) | +2.94 | -0.71 | +3.65 | +2.39 | +4.91 | 2/2/2 |
| m01 | ORB mpa (this task, float64) | -0.64 | +5.60 | -6.24 | -10.32 | -2.16 | 2/2/2 |
| m01 | max abs difference pilot json vs this task (omat energies, meV) | 0.0000 | | | | | |
| m01 | ORB mpa absolute KRA host/S2/F (meV); max force on any atom of the host band (eV/A) | 307.5/306.9/313.1 | 0.360 | | | | |

The largest ORB (mpa) force on any atom of the pilot's host-band images is 0.47 eV/A (m00) and 0.36 eV/A (m01); the bands of this note carry 0.34 to 0.43 eV/A on atoms held at their MACE host positions, so that number does not by itself separate the two sets of geometries. The S2 - F KRA difference reads: MACE on MACE bands +9.0 and -8.2 meV (pilot); ORB omat on those bands +3.6 and +3.6 meV; ORB mpa on those bands +2.7 and -6.2 meV; ORB mpa on its own bands with FA free -8.8 and -8.5 meV (this note, provisional). The spread between these rows, 12 to 18 meV, is the present model and protocol uncertainty of this quantity.

## 8. DFT inputs

Files in the order of the `ORDER` file (host and S2 bands of both paths first, then F, then N). Image 0 is the initial state (vacancy at *j*), image 6 the final state (vacancy at *i*), the middle entry the climbing image. For an end point the force column is the residual of the relaxation; for a climbing image it is the true force, whose magnitude over all atoms equals that of the NEB force (the component along the path is reversed), so the per-atom maxima differ slightly. The largest force on any atom is the same as on a mobile atom wherever the two columns agree; where it is larger it sits on a fixed atom, which the design holds at its host position.

| # | file | path | placement | image | ORB energy (eV) | max ORB force on a mobile atom (eV/A) | max ORB force on any atom (eV/A) | sha256 |
|---:|---|---|---|---|---:|---:|---:|---|
| 1 | `orbnebA_m00p0_host_ini0.in` | m00p0 | host | 0 (ini) | -1071.446702 | 0.0020 | 0.3582 | `3c03bbd46d1746d4a90c921cc424f6c88baf2b24939e90716f1cfbc71031d84d` |
| 2 | `orbnebA_m00p0_host_ci3.in` | m00p0 | host | 3 (ci) | -1071.016823 | 0.0287 | 0.4148 | `95d6dcf4da22e6aeafe09889c3b044f221bdbbd5ba387002496dee09e54fef11` |
| 3 | `orbnebA_m00p0_host_fin6.in` | m00p0 | host | 6 (fin) | -1071.463643 | 0.0012 | 0.4254 | `4050192635de7a4ab5f2b3e1fc3d3f17f5599cc30fdc4d170482ca44e749b086` |
| 4 | `orbnebA_m00p0_S2_ini0.in` | m00p0 | S2 | 0 (ini) | -1072.588299 | 0.0017 | 0.3536 | `914e74a95464989a9c6a5685b89206494f16320fb5fd5dba2e2b555c8effea72` |
| 5 | `orbnebA_m00p0_S2_ci3.in` | m00p0 | S2 | 3 (ci) | -1072.158200 | 0.0240 | 0.4107 | `cf7f418eee3e065b60be66e64d2d48bc6f98cac200fc7f5bdf1c3652c2087195` |
| 6 | `orbnebA_m00p0_S2_fin6.in` | m00p0 | S2 | 6 (fin) | -1072.592852 | 0.0017 | 0.4225 | `c9ada542a59a2083cb6e8edff6c90c5eb35c4bc385b0520a93e9d546f7388c78` |
| 7 | `orbnebA_m01p0_host_ini0.in` | m01p0 | host | 0 (ini) | -1071.436000 | 0.0019 | 0.3679 | `869fd37132a07de52b120fcf40e2b46fd904b57a2b1caf2943f5ef2ad71fd561` |
| 8 | `orbnebA_m01p0_host_ci3.in` | m01p0 | host | 3 (ci) | -1071.181433 | 0.0319 | 0.3641 | `8885d79772e65b55a57f06c186b3d46291afe25b4788c1c18848cfe40e83f84c` |
| 9 | `orbnebA_m01p0_host_fin6.in` | m01p0 | host | 6 (fin) | -1071.480017 | 0.0019 | 0.3352 | `e085d5916993680ca3f788de661212d93f8d95513cb6b6284ec0ecd8c051390d` |
| 10 | `orbnebA_m01p0_S2_ini0.in` | m01p0 | S2 | 0 (ini) | -1072.533517 | 0.0016 | 0.3390 | `97f79849d07f61e810dda98fcf94a1fa8628dacebd7ed15963708848d8c61e22` |
| 11 | `orbnebA_m01p0_S2_ci3.in` | m01p0 | S2 | 3 (ci) | -1072.278199 | 0.0269 | 0.3583 | `61eaa5f35c1cdc034cea13a7139fde347939ca68e98d48df5bda816819cafea9` |
| 12 | `orbnebA_m01p0_S2_fin6.in` | m01p0 | S2 | 6 (fin) | -1072.569529 | 0.0018 | 0.3378 | `7b21811685c01a91a11f44258d94437a3ef0e863c2515c0e352314d25a5743e3` |
| 13 | `orbnebA_m00p0_F_ini0.in` | m00p0 | F | 0 (ini) | -1072.558167 | 0.0018 | 0.3593 | `93dff772f12fd20b2e52f467eae58add9e053eb6121929d5b1959c834069eb28` |
| 14 | `orbnebA_m00p0_F_ci3.in` | m00p0 | F | 3 (ci) | -1072.126481 | 0.0264 | 0.3847 | `0f9c406e1e7a0b3501b96c6a4c8938b4754279823ef2b5cac2a021e39d7dc70b` |
| 15 | `orbnebA_m00p0_F_fin6.in` | m00p0 | F | 6 (fin) | -1072.577082 | 0.0020 | 0.4002 | `c6cdd5fa2422325dc45ae75e2d113a5db920ebb60e61a5a8354f60363f6ddcdf` |
| 16 | `orbnebA_m01p0_F_ini0.in` | m01p0 | F | 0 (ini) | -1072.547516 | 0.0019 | 0.3658 | `9ca5b05e2347c543329cab78e89a0e5d6ed2bd25a3750bf017f00f7fa0a5ab0e` |
| 17 | `orbnebA_m01p0_F_ci3.in` | m01p0 | F | 3 (ci) | -1072.274543 | 0.0258 | 0.3636 | `515da4d574e4bbc8ea1db97e60fca454a07a12c9c99e3853df458cd0742316f8` |
| 18 | `orbnebA_m01p0_F_fin6.in` | m01p0 | F | 6 (fin) | -1072.565164 | 0.0016 | 0.3599 | `a062f7e1eedce09010190aaa16aaeb05c56cda547e0cd6305fb383896b571a45` |
| 19 | `orbnebA_m00p0_N_ini0.in` | m00p0 | N | 0 (ini) | -1072.451217 | 0.0018 | 0.3531 | `5b25c7178b5530ad0055592c75a112048807eed8d1a88f5fb36ee732a19ecbb8` |
| 20 | `orbnebA_m00p0_N_ci3.in` | m00p0 | N | 3 (ci) | -1071.990769 | 0.0256 | 0.4052 | `2743a80bf7197ed80ee33eb3f5eceb13a8267789e5de66538370850e085ebc50` |
| 21 | `orbnebA_m00p0_N_fin6.in` | m00p0 | N | 6 (fin) | -1072.450053 | 0.0016 | 0.4218 | `eeb1de340fd6d60a86c704dff9aec919f5a486b3ead08ffd89b3b55fa06a0a45` |
| 22 | `orbnebA_m01p0_N_ini0.in` | m01p0 | N | 0 (ini) | -1072.453528 | 0.0019 | 0.3633 | `0fba3c7a1340461e79d8ee79d84c46116282ce42b81b0d38df03542aa9275da1` |
| 23 | `orbnebA_m01p0_N_ci3.in` | m01p0 | N | 3 (ci) | -1072.217203 | 0.0301 | 0.3728 | `a9dbf72a6448a61bbfe6f22623e9e2245abd69e425423579be02f5e3fe8eeba9` |
| 24 | `orbnebA_m01p0_N_fin6.in` | m01p0 | N | 6 (fin) | -1072.487108 | 0.0019 | 0.3564 | `ce7433b570703da4d15c41046f372402accd6df46151de911aeb981e8e90ef64` |

## 9. Not done, and limits

- **Tight band convergence.** Not done. The delivered bands and inputs are at the design criterion (0.03 eV/A), which leaves the saddle energies short of convergence by at least 10 to 34 meV (section 6). Only the m00p0 host band was continued (66 BFGS steps, not converged); its logs are in the bands archive under `host_tight_*`.
- **No DFT** was run here. The ORB potential is charge-blind; the inputs carry charge +1.
- **Frozen region.** Fixed atoms sit at the hosts' MACE-relaxed positions. ORB forces on them reach 0.34 to 0.43 eV/A (table in section 8), so the mobile region is relaxed against an environment that is not an ORB minimum. This is common to the four placements of a path.
- **No pristine-host ORB relaxation.** The FA rotations "against the pristine host" (up to 75 degrees in m00p0, 47 degrees in m01p0) therefore mix the response to the vacancy with the difference between the MACE and ORB preferences for the FA orientation.
- **No vacancy-free Sr cells,** so no binding energies and no absolute Sr site energies.
- **Two paths, one band per placement, seven images.** No test of image number, spring constant or a second FA configuration per path.
- **F is not far:** 9.7 to 12.1 A from the iodide sites in a cell of about 19 A, and Sr at one of 20 B sites is 5 %.
- Tranche B (two hops in host m02, chosen by a geometric rule fixed before any energy was computed) is reported separately.

## 10. Files

- `neb_orb_trancheA_inputs.tar.gz` (private archive) (sha256 `f71250be7087959d12df52e0e76643e93a4230f55bf15b2efe388ad580d2d65d`): the 24 inputs, `SHA256SUMS`, `ORDER`, `inputs_table.csv`.
- Bands, logs, records and mobile sets of both tranches: `neb_orb_bands.tar.gz` (private archive); per-image table: [neb_orb_results.csv](neb_orb_results.csv); scripts: `neb_orb_scripts.tar.gz` (private archive).
