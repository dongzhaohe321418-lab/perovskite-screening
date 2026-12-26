> **Barriers superseded, 2026-12-26.** The band tops used here were not true saddle points. DFT at true saddles: [study 02](../../studies-2026-12/02-true-saddles/). Text below unchanged.

# Paired ORB NEB test of Sr beyond the first shell: tranche B (host m02, two hops)

Prepared 27 November 2026, 21:05 UTC. Companion to [NEB_ORB_TRANCHE_A.md](NEB_ORB_TRANCHE_A.md); the method is the same and is repeated in section 2. Every energy in this note is an ORB v3 number (a charge-blind machine-learned potential). They are potential-level numbers, not results about the material.

## 0. Declarations

**Deviations from the design** (1 to 7 as in tranche A)

1. *Precision during optimisation:* float32 for relaxations and bands; every reported energy, force and convergence statement recomputed in float64 on the delivered geometries.
2. *End-point optimiser:* FIRE for at most 120 steps, then BFGS, instead of FIRE alone.
3. *End points taken to 0.002 eV/A,* beyond the 0.005 eV/A of the design; energies at 0.01 and 0.005 recorded.
4. *Mobile set:* FA cations touched by a 4 A shell of an Sr site are mobile as whole molecules. This has no effect in m02p0 (69 atoms either way) and adds 14 atoms in m02p1.
5. *Band schedule:* host bands ran 52 (m02p0) and 38 (m02p1) steps without a climbing image before it was switched on; Sr bands climbed from the first step; their interior images are the host images shifted by the linear blend of the end-point displacements.
6. *FA-match restart:* only the mismatched FA cations are moved; the restarted cell is adopted only if it is lower in energy by more than 1 meV.
7. *Geometries stored to 1e-8 A;* evaluation and inputs use the stored coordinates.
8. *Host geometry.* The m02 host is the 233-atom geometry of the archived single-point input `c3b/raw/s2_m02_host.in.gz` (sha256 of the unpacked text `f1953cdd6075c40b0da3ede4a226a2fdb397bf8aa8fa9a010675160cfc6367a7`; positions to 1e-10 A, cell to 14 decimals). CELL_PARAMETERS in the inputs reproduce those cell values exactly.
9. *One path rerun.* The first relaxation of the m02p1 host initial state stopped at the step cap of the last stage without converging (largest force 0.038 eV/A). The host band built on it and the S2 end point started from it were discarded (kept in the bands archive under `m02p1_run1_unconverged_ini/`), the cap was raised from 150 to 800 steps, and the whole path was rerun from the continued relaxation (section 4).

**Bands not converged.** None at the design criterion: all eight bands reached 0.03 eV/A (0.027 to 0.030 eV/A in float64). As in tranche A that criterion does not fix the saddle energy: continued for 60 further FIRE steps the host bands lose a further 8.7 meV (m02p0) and 4.5 meV (m02p1) of KRA. The barrier read-outs are provisional.

**Held steps.** None.

**Not done.** See section 9.

## 1. Summary

- **Delivered:** 24 pw.x single-point inputs for two hops in host m02 (four placements, two end points and the climbing image each), with hashes and a run order (host and S2 first).
- **Hop selection** followed a geometric rule fixed before any energy was computed (section 3). Both hops join an iodide site with three N-H...I contacts to a site with none.
- **Both hops carry FA re-orientation.** The end points differ by 74 degrees (one FA; a second by 31 degrees) in m02p0 and by 48, 22 and 20 degrees (three FA) in m02p1. In each path the initial state with the final-state orientation is a second minimum, 25.0 and 25.9 meV higher, and was not adopted. The barriers are those of an iodide hop together with FA re-orientation.
- **A force of 0.005 eV/A is not a safe stopping point either.** The m02p1 host initial state passed 0.005 eV/A and then fell a further 52 meV before settling at 0.002 eV/A; the m02p0 host final state fell 10 meV between the two thresholds.
- **End-point read-out (converged to 0.002 eV/A).** Sr shifts the energy difference between the two vacancy sites by -13.3 and +7.8 meV at S2, by +4.7 and -0.1 meV at F, and by +32.4 and -12.7 meV at N (m02p0, m02p1; against the undoped host).
- **Barrier read-out (provisional).** S2 minus host in KRA: +1.1 meV (m02p0) and +0.3 meV (m02p1) as delivered, +5.0 and +2.6 meV when compared with the host band continued for the same number of steps. F minus host: +3.1 and +3.4 meV as delivered, +5.1 and +3.9 meV at equal step count. S2 minus F: -2.0 and -3.2 meV as delivered, 0.0 and -1.3 meV at equal step count. All outer-shell differences are within about 5 meV of zero.
- **Positive control.** Sr at N changes KRA by -30.8 meV (-22.7 at equal step count) in m02p0 and by +20.1 meV (+24.7) in m02p1. Over the four paths of both tranches the first-shell effect on KRA is 20 to 30 meV in size, twice positive and twice negative.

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
| m02p0 | m02 | 38 / 53 | 4.552 | 52 (3.34, 3.24) | 48 (7.68, 6.77) | 172 (10.21, 10.14) | 69 | 5 | 5 / 23 / 1 |
| m02p1 | m02 | 221 / 223 | 4.555 | 220 (3.31, 3.31) | 124 (7.38, 6.99) | 136 (9.86, 10.22) | 91 | 8 | 5 / 22 / 0 |

**Selection rule** (script `select_m02.py`, run on the host geometry before any ORB energy of m02 existed). (1) Candidates are all iodide pairs that share exactly one first-shell Pb (first shell = the two nearest Pb) at an I-I distance of 3.8 to 5.1 A, the pilot's definition of a hop: 239 pairs. (2) For each iodide, n_HB is the number of N-bonded H atoms within 3.0 A. (3) Candidates are ranked by |n_HB(i) - n_HB(j)|, largest first (90, 103, 31 and 15 pairs have a difference of 0, 1, 2 and 3), ties by the I-I distance closest to 4.55 A. (4) The first hop is the top candidate; the second is the best-ranked candidate that shares no iodide with the first and whose shared Pb is more than 7 A from that of the first. The two hops are ranks 1 and 2 of the list: both have n_HB = 3 at site *i* and 0 at site *j* (I-I distances 4.552 and 4.555 A). (5) N is the shared Pb; S2 and F follow the pilot's rule. In m02p0 the Cs cation is 4.2 A from site *j* (8.1 A from site *i*), so that hop also samples a Cs neighbourhood; in m02p1 the Cs is 8.0 and 10.6 A away.

The 6 A region alone (whole molecules) holds 58 atoms and 5 FA in m02p0, and 64 atoms and 6 FA in m02p1. Read atom by atom, the 4 A shells would give 69 and 77 mobile atoms, with no FA and 2 FA only partly mobile. With whole molecules the sets are the 69 and 91 atoms used. The Cs is mobile in m02p0 and fixed in m02p1.

## 4. Convergence

**End points.** All 16 end points reached 0.002 eV/A (float64 force on the delivered geometries at most 0.0020 eV/A on a mobile atom). Two host end points show how far the energy can still fall below a small force.

*m02p0 host, final state:* -6.4 meV between 0.01 and 0.005 eV/A and a further -10.0 meV between 0.005 and 0.002 eV/A (146 BFGS steps).

*m02p1 host, initial state:* the first relaxation reached 0.005 eV/A at step 258 (E = -1071.7063 eV) and in the following 150 steps, the cap of the last stage, fell to -1071.7505 eV with the largest force back up at 0.038 eV/A; it had left a shoulder of the energy surface. The driver passed that geometry on as an end point, which was an error of the protocol; I found it in the float64 check of the finished host band (end-point force 0.038 eV/A), discarded the band (its KRA was 354.9 meV) and continued the relaxation: 123 further BFGS steps to 0.0019 eV/A at E = -1071.7583 eV, 52.0 meV below the point at which 0.005 eV/A had first been met. The rows for m02p1 host below are that continuation (the final state was re-read from its converged geometry and needed no step). All other end points of both tranches were checked for the same failure; none stopped at a cap.

| path | placement | end | FIRE steps (reached 0.01?) | steps to 0.01 | steps to 0.005 | total steps | E(0.005) - E(0.01) (meV) | E(final) - E(0.005) (meV) | reached 0.005 / 0.002 | fmax final, float32 (eV/A) | fmax mobile, float64 (eV/A) |
|---|---|---|---|---:|---:|---:|---:|---:|---|---:|---:|
| m02p0 | host | ini | 120 (no) | 211 | 259 | 311 | -1.22 | -0.24 | yes / yes | 0.0019 | 0.0019 |
| m02p0 | host | fin | 120 (no) | 244 | 340 | 486 | -6.35 | -10.01 | yes / yes | 0.0020 | 0.0020 |
| m02p0 | N | ini | 71 (yes) | 71 | 113 | 215 | -6.84 | -1.22 | yes / yes | 0.0017 | 0.0017 |
| m02p0 | N | fin | 85 (yes) | 85 | 123 | 159 | -2.93 | -0.12 | yes / yes | 0.0020 | 0.0019 |
| m02p0 | S2 | ini | 42 (yes) | 42 | 78 | 97 | -1.22 | -0.12 | yes / yes | 0.0017 | 0.0017 |
| m02p0 | S2 | fin | 40 (yes) | 40 | 85 | 115 | -1.71 | +0.00 | yes / yes | 0.0017 | 0.0017 |
| m02p0 | F | ini | 42 (yes) | 42 | 85 | 112 | -1.34 | -0.12 | yes / yes | 0.0019 | 0.0019 |
| m02p0 | F | fin | 46 (yes) | 46 | 93 | 138 | -1.71 | +0.00 | yes / yes | 0.0015 | 0.0015 |
| m02p1 | host | ini | see text | 60 | 84 | 123 | -0.73 | -0.24 | yes / yes | 0.0019 | 0.0019 |
| m02p1 | host | fin | see text | 0 | 0 | 0 | +0.00 | +0.00 | yes / yes | 0.0017 | 0.0017 |
| m02p1 | N | ini | 82 (yes) | 82 | 190 | 248 | -11.96 | -0.24 | yes / yes | 0.0019 | 0.0019 |
| m02p1 | N | fin | 64 (yes) | 64 | 164 | 197 | -7.45 | -0.12 | yes / yes | 0.0018 | 0.0018 |
| m02p1 | S2 | ini | 51 (yes) | 51 | 81 | 115 | -1.22 | -0.24 | yes / yes | 0.0015 | 0.0015 |
| m02p1 | S2 | fin | 52 (yes) | 52 | 103 | 122 | -2.81 | -0.12 | yes / yes | 0.0019 | 0.0019 |
| m02p1 | F | ini | 28 (yes) | 28 | 89 | 133 | -2.93 | -0.24 | yes / yes | 0.0015 | 0.0015 |
| m02p1 | F | fin | 28 (yes) | 28 | 90 | 121 | -2.93 | +0.00 | yes / yes | 0.0015 | 0.0015 |

**Bands.** All eight bands met 0.03 eV/A (largest NEB force on any atom of any interior image, climbing image included). "NEB steps" counts optimiser steps, each of which evaluates the five interior images; for the host bands it includes the 52 and 38 steps without a climbing image. The climbing image is image 3 in every band.

| path | placement | E_fwd (meV) | E_rev (meV) | KRA (meV) | E_fin - E_ini (meV) | peak image | NEB steps | NEB max force, float64 (eV/A) | reached 0.03 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| m02p0 | host | 318.8 | 329.7 | 324.2 | -10.9 | 3 | 190 | 0.0285 | yes |
| m02p0 | N | 304.2 | 282.7 | 293.5 | +21.5 | 3 | 46 | 0.0280 | yes |
| m02p0 | S2 | 313.2 | 337.5 | 325.4 | -24.2 | 3 | 22 | 0.0288 | yes |
| m02p0 | F | 324.2 | 330.5 | 327.3 | -6.3 | 3 | 10 | 0.0284 | yes |
| m02p1 | host | 359.4 | 362.6 | 361.0 | -3.2 | 3 | 127 | 0.0299 | yes |
| m02p1 | N | 373.2 | 389.1 | 381.2 | -15.9 | 3 | 68 | 0.0300 | yes |
| m02p1 | S2 | 363.6 | 359.0 | 361.3 | +4.6 | 3 | 23 | 0.0274 | yes |
| m02p1 | F | 362.8 | 366.1 | 364.4 | -3.3 | 3 | 7 | 0.0298 | yes |

The table gives KRA at the first and last climbing step and its change over the last 20 steps (or the whole run where shorter), from the float32 energies logged at every step. The Sr bands needed 7 to 68 steps. Section 6 separates how much of their change is residual relaxation of the host band.

| path | placement | climbing steps | KRA first step (meV) | KRA last step (meV) | change over last (up to 20) steps (meV) |
|---|---|---:|---:|---:|---:|
| m02p0 | host | 138 | 423.7 | 324.2 | -6.8 (20) |
| m02p0 | N | 46 | 359.7 | 293.4 | -2.0 (20) |
| m02p0 | S2 | 22 | 329.6 | 325.4 | -2.3 (20) |
| m02p0 | F | 10 | 328.7 | 327.3 | -1.5 (10) |
| m02p1 | host | 89 | 392.6 | 361.1 | -2.1 (20) |
| m02p1 | N | 68 | 480.4 | 381.0 | -2.1 (20) |
| m02p1 | S2 | 23 | 369.3 | 361.3 | -2.4 (20) |
| m02p1 | F | 7 | 366.4 | 364.3 | -2.1 (7) |

## 5. FA-orientation match

FA cations are numbered as molecules in order of their lowest atom index (`mobile_sets.json` in the bands archive). Rotations are rigid-body angles between two cells; 10 degrees is the flag.

**m02p0, host end points.** FA 3 differs by 74.1 degrees and FA 2 by 30.8 degrees between the two end points. The initial state restarted with both cations in the final-state orientation kept FA 3 rotated (77.5 degrees from its own orientation, 5.6 degrees from the final state) and returned FA 2 (1.3 degrees from its own orientation); it converged to -1071.6716 eV, 25.0 meV above the initial state (-1071.6967 eV). It is a second minimum, higher in energy, and by the rule it was not adopted (kept as `host_ini_trial.extxyz`). The band stays flagged.

**m02p1, host end points.** FA 17, 13 and 3 differ by 48.3, 21.6 and 19.7 degrees. The initial state restarted with the three cations in the final-state orientation kept FA 17 rotated (46.8 degrees from its own orientation) and returned FA 13 and 3 (2.2 and 1.8 degrees); it converged to -1071.7324 eV, 25.9 meV above the initial state (-1071.7583 eV), and was not adopted. The band stays flagged.

In both paths a band between the higher initial minimum and the final state would be a hop with matched FA orientation. It was not computed; the design asks for the relaxed end points, and the rule fixed for tranche A adopts a restart only when it is lower.

**Sr placements against the host band.** S2 and F: no image differs from the corresponding host image by more than 4.2 degrees, and the end-point pattern follows the host. One flag: in m02p1 with Sr at N, FA 13 of the initial state is 18.3 degrees from the host initial state (above 10 degrees in images 0 to 2). The host initial state restarted from that geometry (Sr changed back to Pb) returned to the host minimum (all FA within 1.2 degrees, +0.1 meV), so the difference is a response to Sr on the adjacent site.

| path | placement | max ini-vs-fin | FA flagged ini-vs-fin (>10) | max vs host band, images 0..6 | flagged vs host | max change of ini-vs-fin pattern vs host |
|---|---|---:|---|---|---|---:|
| m02p0 | host | 74.1 | 2, 3 | - | - | - |
| m02p0 | N | 69.9 | 2, 3 | 5.7 5.6 5.2 4.4 4.0 3.2 2.7 | none | 4.2 |
| m02p0 | S2 | 74.0 | 2, 3 | 0.9 0.9 1.0 1.2 1.4 1.6 1.7 | none | 1.0 |
| m02p0 | F | 74.4 | 2, 3 | 2.0 1.9 1.9 1.9 1.9 1.8 1.8 | none | 0.4 |
| m02p1 | host | 48.3 | 3, 13, 17 | - | - | - |
| m02p1 | N | 51.3 | 3, 17 | 18.3 14.8 11.6 9.9 8.7 7.2 8.6 | {"0": [13], "1": [13], "2": [13]} | 14.8 |
| m02p1 | S2 | 45.5 | 3, 13, 17 | 1.9 2.0 2.0 2.1 2.1 2.2 2.7 | none | 2.8 |
| m02p1 | F | 48.2 | 3, 13, 17 | 4.2 4.0 3.9 3.8 3.6 3.5 3.4 | none | 0.7 |

## 6. ORB read-outs (potential-level numbers, not results about the material)

E_fwd = E_peak - E_ini, E_rev = E_peak - E_fin, KRA = E_peak - (E_ini + E_fin)/2 (table in section 4). The paired differences are listed below. The column d(E_fin - E_ini) is the shift of the energy difference between the two vacancy sites; it is the site-energy read-out that needs no Pb/Sr reference. For S2 - F, which have the same composition, the two direct end-point differences are also given. They contain the energy difference between the two Sr sites themselves (no vacancy-free Sr cells were computed here), so only their difference, which is the d(E_fin - E_ini) entry, isolates the vacancy.

| path | pair | d KRA | d E_fwd | d E_rev | d (E_fin - E_ini) | E_ini(S2) - E_ini(F) | E_fin(S2) - E_fin(F) |
|---|---|---:|---:|---:|---:|---:|---:|
| m02p0 | N-host | -30.8 | -14.5 | -47.0 | +32.4 |  |  |
| m02p0 | S2-host | +1.1 | -5.5 | +7.8 | -13.3 |  |  |
| m02p0 | F-host | +3.1 | +5.4 | +0.8 | +4.7 |  |  |
| m02p0 | S2-F | -2.0 | -11.0 | +7.0 | -18.0 | +18.9 | +0.9 |
| m02p1 | N-host | +20.1 | +13.8 | +26.5 | -12.7 |  |  |
| m02p1 | S2-host | +0.3 | +4.2 | -3.6 | +7.8 |  |  |
| m02p1 | F-host | +3.4 | +3.4 | +3.5 | -0.1 |  |  |
| m02p1 | S2-F | -3.2 | +0.8 | -7.1 | +7.9 | -30.6 | -22.7 |

**How far these numbers can be trusted.** As in tranche A: the end-point quantities (last three columns) rest on relaxations converged to 0.002 eV/A and are firm at ORB level, subject to section 5; the barrier quantities are provisional because 0.03 eV/A leaves the bands short of the saddle.

**Control: host band continued for the same number of steps.** Each host band was restarted from its delivered geometry with a fresh FIRE run, as the Sr bands were, and run for 60 steps (m02p1: 68 steps would have been needed for the N band; its drift is taken at step 60).

| path | placement | steps n | host-band KRA drift after n steps (meV) | d KRA vs host, as delivered (meV) | d KRA vs host at equal step count (meV) |
|---|---|---:|---:|---:|---:|
| m02p0 | N | 46 | -8.1 | -30.8 | -22.7 |
| m02p0 | S2 | 22 | -3.9 | +1.1 | +5.0 |
| m02p0 | F | 10 | -1.9 | +3.1 | +5.1 |
| m02p0 | S2 - F | 22 / 10 | -2.0 | -2.0 | -0.0 |
| m02p1 | N | 68 | -4.5 | +20.1 | +24.7 |
| m02p1 | S2 | 23 | -2.3 | +0.3 | +2.6 |
| m02p1 | F | 7 | -0.5 | +3.4 | +3.9 |
| m02p1 | S2 - F | 23 / 7 | -1.8 | -3.2 | -1.3 |

Reading of the control. The delivered difference assumes no drift of the Sr band along the soft directions during its run, the equal-step difference assumes as much drift as in the restarted host band; the two bracket the difference. In this tranche the brackets are narrow for the outer-shell placements: S2 - host, F - host and S2 - F all lie within about 5 meV of zero in both hops, with F - host positive throughout (+3 to +5 meV).

*What this means for the DFT single points.* The images of the S2 and F bands stay within 4.2 degrees in FA orientation of the corresponding host images, so DFT differences between placements compare nearly matched geometries. The climbing images are not converged saddle points.

**Per image.** An asterisk marks the climbing image. The per-image FA rotations of every mobile FA and the Cartesian position of the moving iodide are in the results table (columns `FA_rot_vs_pristine_deg`, `iodide_x/y/z`).

| path | placement | image | E - E_ini | max force on mobile atoms (eV/A) | NEB force max (eV/A) | s | off-line (A) | I-B(N site) (A) | max FA rot |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| m02p0 | host | 0 | 0.0 | 0.0019 | - | 0.011 | 0.130 | 3.323 | 20.3 |
| m02p0 | host | 1 | 55.6 | 0.0796 | 0.0132 | 0.077 | 0.136 | 3.247 | 19.7 |
| m02p0 | host | 2 | 225.3 | 0.1465 | 0.0228 | 0.252 | 0.251 | 3.093 | 22.9 |
| m02p0 | host | 3* | 318.8 | 0.0269 | 0.0271 | 0.471 | 0.326 | 3.028 | 27.4 |
| m02p0 | host | 4 | 158.3 | 0.1951 | 0.0285 | 0.736 | 0.338 | 3.055 | 31.4 |
| m02p0 | host | 5 | 24.0 | 0.0472 | 0.0197 | 0.910 | 0.240 | 3.149 | 48.6 |
| m02p0 | host | 6 | -10.9 | 0.0020 | - | 0.966 | 0.075 | 3.158 | 69.5 |
| m02p0 | N | 0 | 0.0 | 0.0017 | - | 0.059 | 0.106 | 3.271 | 17.2 |
| m02p0 | N | 1 | 45.4 | 0.0671 | 0.0118 | 0.114 | 0.219 | 3.243 | 15.8 |
| m02p0 | N | 2 | 201.4 | 0.1486 | 0.0220 | 0.279 | 0.385 | 3.149 | 22.6 |
| m02p0 | N | 3* | 304.2 | 0.0275 | 0.0280 | 0.493 | 0.481 | 3.104 | 27.3 |
| m02p0 | N | 4 | 177.1 | 0.1958 | 0.0278 | 0.743 | 0.460 | 3.160 | 30.5 |
| m02p0 | N | 5 | 53.9 | 0.0373 | 0.0171 | 0.903 | 0.302 | 3.224 | 48.0 |
| m02p0 | N | 6 | 21.5 | 0.0019 | - | 0.949 | 0.163 | 3.221 | 69.1 |
| m02p0 | S2 | 0 | 0.0 | 0.0017 | - | 0.012 | 0.148 | 3.308 | 21.0 |
| m02p0 | S2 | 1 | 55.4 | 0.0786 | 0.0123 | 0.077 | 0.142 | 3.235 | 20.5 |
| m02p0 | S2 | 2 | 223.5 | 0.1485 | 0.0226 | 0.252 | 0.254 | 3.086 | 23.9 |
| m02p0 | S2 | 3* | 313.2 | 0.0268 | 0.0275 | 0.471 | 0.328 | 3.023 | 27.6 |
| m02p0 | S2 | 4 | 145.6 | 0.1979 | 0.0288 | 0.738 | 0.338 | 3.051 | 31.4 |
| m02p0 | S2 | 5 | 10.7 | 0.0458 | 0.0207 | 0.911 | 0.234 | 3.141 | 48.8 |
| m02p0 | S2 | 6 | -24.2 | 0.0017 | - | 0.966 | 0.067 | 3.152 | 69.7 |
| m02p0 | F | 0 | 0.0 | 0.0019 | - | 0.009 | 0.129 | 3.331 | 20.3 |
| m02p0 | F | 1 | 55.8 | 0.0809 | 0.0149 | 0.075 | 0.142 | 3.256 | 19.8 |
| m02p0 | F | 2 | 228.8 | 0.1474 | 0.0235 | 0.249 | 0.257 | 3.099 | 23.1 |
| m02p0 | F | 3* | 324.2 | 0.0274 | 0.0272 | 0.468 | 0.334 | 3.032 | 27.4 |
| m02p0 | F | 4 | 163.8 | 0.1961 | 0.0284 | 0.734 | 0.349 | 3.059 | 31.4 |
| m02p0 | F | 5 | 28.7 | 0.0479 | 0.0217 | 0.908 | 0.250 | 3.152 | 48.8 |
| m02p0 | F | 6 | -6.3 | 0.0015 | - | 0.963 | 0.086 | 3.161 | 69.8 |
| m02p1 | host | 0 | 0.0 | 0.0019 | - | 0.070 | 0.242 | 3.224 | 38.5 |
| m02p1 | host | 1 | 61.1 | 0.1422 | 0.0299 | 0.144 | 0.279 | 3.130 | 38.5 |
| m02p1 | host | 2 | 247.8 | 0.1930 | 0.0188 | 0.320 | 0.358 | 3.025 | 38.5 |
| m02p1 | host | 3* | 359.4 | 0.0152 | 0.0137 | 0.532 | 0.379 | 2.999 | 38.1 |
| m02p1 | host | 4 | 275.6 | 0.1879 | 0.0128 | 0.718 | 0.309 | 3.032 | 37.2 |
| m02p1 | host | 5 | 55.4 | 0.1684 | 0.0252 | 0.902 | 0.226 | 3.199 | 36.7 |
| m02p1 | host | 6 | -3.2 | 0.0017 | - | 0.974 | 0.091 | 3.237 | 47.5 |
| m02p1 | N | 0 | 0.0 | 0.0019 | - | 0.097 | 0.328 | 3.235 | 39.8 |
| m02p1 | N | 1 | 57.9 | 0.1324 | 0.0300 | 0.140 | 0.339 | 3.196 | 39.4 |
| m02p1 | N | 2 | 264.4 | 0.1952 | 0.0225 | 0.319 | 0.465 | 3.106 | 39.1 |
| m02p1 | N | 3* | 373.2 | 0.0155 | 0.0157 | 0.534 | 0.512 | 3.074 | 38.6 |
| m02p1 | N | 4 | 266.8 | 0.2221 | 0.0144 | 0.729 | 0.450 | 3.118 | 37.7 |
| m02p1 | N | 5 | 28.9 | 0.1029 | 0.0161 | 0.911 | 0.302 | 3.238 | 36.9 |
| m02p1 | N | 6 | -15.9 | 0.0018 | - | 0.965 | 0.158 | 3.238 | 48.5 |
| m02p1 | S2 | 0 | 0.0 | 0.0015 | - | 0.068 | 0.237 | 3.231 | 37.9 |
| m02p1 | S2 | 1 | 61.4 | 0.1414 | 0.0269 | 0.141 | 0.273 | 3.135 | 38.0 |
| m02p1 | S2 | 2 | 250.6 | 0.1922 | 0.0225 | 0.317 | 0.355 | 3.028 | 38.0 |
| m02p1 | S2 | 3* | 363.6 | 0.0258 | 0.0252 | 0.531 | 0.378 | 3.002 | 37.6 |
| m02p1 | S2 | 4 | 280.3 | 0.1904 | 0.0274 | 0.718 | 0.309 | 3.036 | 36.7 |
| m02p1 | S2 | 5 | 59.5 | 0.1684 | 0.0259 | 0.903 | 0.230 | 3.207 | 36.2 |
| m02p1 | S2 | 6 | 4.6 | 0.0019 | - | 0.973 | 0.102 | 3.244 | 44.9 |
| m02p1 | F | 0 | 0.0 | 0.0015 | - | 0.072 | 0.232 | 3.222 | 38.4 |
| m02p1 | F | 1 | 62.5 | 0.1436 | 0.0298 | 0.144 | 0.268 | 3.128 | 38.4 |
| m02p1 | F | 2 | 252.4 | 0.1942 | 0.0192 | 0.320 | 0.353 | 3.024 | 38.4 |
| m02p1 | F | 3* | 362.8 | 0.0224 | 0.0230 | 0.533 | 0.375 | 2.998 | 38.1 |
| m02p1 | F | 4 | 275.6 | 0.1910 | 0.0217 | 0.719 | 0.305 | 3.032 | 37.2 |
| m02p1 | F | 5 | 53.9 | 0.1636 | 0.0249 | 0.904 | 0.222 | 3.199 | 36.7 |
| m02p1 | F | 6 | -3.3 | 0.0015 | - | 0.974 | 0.090 | 3.234 | 47.5 |

## 7. Comparison with the pilot

Not applicable: the pilot treated hosts m00 and m01 only (see the tranche A note).

## 8. DFT inputs

Files in the order of the `ORDER` file (host and S2 bands of both hops first, then F, then N). Image 0 is the initial state (vacancy at *j*), image 6 the final state (vacancy at *i*), the middle entry the climbing image. For an end point the force column is the residual of the relaxation; for a climbing image it is the true force. Forces on fixed atoms, which sit at the positions of the archived host, reach 0.28 to 0.40 eV/A.

| # | file | path | placement | image | ORB energy (eV) | max ORB force on a mobile atom (eV/A) | max ORB force on any atom (eV/A) | sha256 |
|---:|---|---|---|---|---:|---:|---:|---|
| 1 | `orbnebB_m02p0_host_ini0.in` | m02p0 | host | 0 (ini) | -1071.696768 | 0.0019 | 0.3468 | `0b23a0b2db6836db0395220238d63ed36a6eb8654eff775927d2ea0b6bc10962` |
| 2 | `orbnebB_m02p0_host_ci3.in` | m02p0 | host | 3 (ci) | -1071.378001 | 0.0269 | 0.3830 | `f95783aae9c6459fce5abe9ac5bcad00428eca79dde34a03bba88fbdba95e354` |
| 3 | `orbnebB_m02p0_host_fin6.in` | m02p0 | host | 6 (fin) | -1071.707716 | 0.0020 | 0.4016 | `6c99f30ccd0e5dde37dd24602b77848fd65e7f53bb1eea42358571f1cb0e98fd` |
| 4 | `orbnebB_m02p0_S2_ini0.in` | m02p0 | S2 | 0 (ini) | -1072.816195 | 0.0017 | 0.3353 | `42625ba43c446b206cde49f815bffe88b756d1a9700e93bf2435de20e7381f49` |
| 5 | `orbnebB_m02p0_S2_ci3.in` | m02p0 | S2 | 3 (ci) | -1072.502960 | 0.0268 | 0.3728 | `5cfa747358e704731bbc8c0c34d4dd8cdc758b04a185df85ccff1ff3ca93a656` |
| 6 | `orbnebB_m02p0_S2_fin6.in` | m02p0 | S2 | 6 (fin) | -1072.840430 | 0.0017 | 0.3900 | `775a7f7fcd8e6f05448f54da9c3ebf25266a80148a6d4cfe1eaef61b54f8e075` |
| 7 | `orbnebB_m02p1_host_ini0.in` | m02p1 | host | 0 (ini) | -1071.758461 | 0.0019 | 0.3287 | `da205ad77228a8e2a556148514af5207d8eba87118f740326ce281f53ed53441` |
| 8 | `orbnebB_m02p1_host_ci3.in` | m02p1 | host | 3 (ci) | -1071.399071 | 0.0152 | 0.3356 | `b24778eeaed1954c7a23ebc10a525218f99119768c55d189b50396c2d637e8a4` |
| 9 | `orbnebB_m02p1_host_fin6.in` | m02p1 | host | 6 (fin) | -1071.761706 | 0.0017 | 0.2793 | `9123ecc0c079c80023e29fe528e0fcc79556c4591031d26989a1edcc0bcf0376` |
| 10 | `orbnebB_m02p1_S2_ini0.in` | m02p1 | S2 | 0 (ini) | -1072.904422 | 0.0015 | 0.3465 | `595d598ee810781ecc9b1517db201015ff2a8cb5c1d7e5b2da9a41d058e6ec79` |
| 11 | `orbnebB_m02p1_S2_ci3.in` | m02p1 | S2 | 3 (ci) | -1072.540831 | 0.0258 | 0.3415 | `4f132d045dbed4b774eddecbd41a7e01c0eb95990ac2ef82161f55ed461d4326` |
| 12 | `orbnebB_m02p1_S2_fin6.in` | m02p1 | S2 | 6 (fin) | -1072.899824 | 0.0019 | 0.2767 | `cd7771dcc0bc9b09d8c2b794dfa45039ab9ff7ad8bea792df41c2aed8f885ece` |
| 13 | `orbnebB_m02p0_F_ini0.in` | m02p0 | F | 0 (ini) | -1072.835084 | 0.0019 | 0.3063 | `6b2c4ddb8832c7edfbdaa0c2c8651cf84b4d236508a8c1f1dd5266c017f221f0` |
| 14 | `orbnebB_m02p0_F_ci3.in` | m02p0 | F | 3 (ci) | -1072.510869 | 0.0274 | 0.3447 | `f251b4a0bfb4fda8a0c64271216e49b92062e6b88a9d0467d78da2d6a64f8e47` |
| 15 | `orbnebB_m02p0_F_fin6.in` | m02p0 | F | 6 (fin) | -1072.841351 | 0.0015 | 0.3644 | `e5a74a392dbb0644e115e7891c64adc5e2cf5a929edcf59f80854f49fcc70668` |
| 16 | `orbnebB_m02p1_F_ini0.in` | m02p1 | F | 0 (ini) | -1072.873781 | 0.0015 | 0.3146 | `21a0e76c4a6988c7ff8d1228a603944c9d9c7d043ef42b082dc6605b92f0dc9a` |
| 17 | `orbnebB_m02p1_F_ci3.in` | m02p1 | F | 3 (ci) | -1072.511009 | 0.0224 | 0.3346 | `6b6af63e62e94073d639659983b0caed4eb3717d3ab7de378c3a591a4ccd0a23` |
| 18 | `orbnebB_m02p1_F_fin6.in` | m02p1 | F | 6 (fin) | -1072.877122 | 0.0015 | 0.2781 | `834f600f8770d8dd5971917c2d7623098c7ee2a9549f128164b0f5b928cbe95e` |
| 19 | `orbnebB_m02p0_N_ini0.in` | m02p0 | N | 0 (ini) | -1072.686689 | 0.0017 | 0.3423 | `7450382e871b8aa6cb1a29a13296c51bc3cd55fb601fa0a1324334d1337b1b38` |
| 20 | `orbnebB_m02p0_N_ci3.in` | m02p0 | N | 3 (ci) | -1072.382460 | 0.0275 | 0.3781 | `edc94cf9b44ccd90c9ca03d3f7f740ce62f2db211826505bacf4e1377ce2c864` |
| 21 | `orbnebB_m02p0_N_fin6.in` | m02p0 | N | 6 (fin) | -1072.665209 | 0.0019 | 0.3971 | `d6c4aead2e6a569b14935444768573376ce458ddbbd4b31ac8d5c36be6dcdb81` |
| 22 | `orbnebB_m02p1_N_ini0.in` | m02p1 | N | 0 (ini) | -1072.723505 | 0.0019 | 0.3215 | `ba718f36ae35c86831cfae5980f0c2f5a0cf9d0f36990bd333c06f9c832ae64b` |
| 23 | `orbnebB_m02p1_N_ci3.in` | m02p1 | N | 3 (ci) | -1072.350313 | 0.0155 | 0.3055 | `984d3f0382ae47b2465120accbadb957b8ceeea6cccc4756e69e04a2510ed09e` |
| 24 | `orbnebB_m02p1_N_fin6.in` | m02p1 | N | 6 (fin) | -1072.739424 | 0.0018 | 0.3029 | `4e706fc3b808056ebcf0ebb2c79a22e4c1a081a5c5688241eb8fcee696eb2335` |

## 9. Not done, and limits

- **Tight band convergence.** Not done; bands and inputs are at 0.03 eV/A. Section 6 gives the size of the residual relaxation.
- **Bands with matched FA orientation** (from the higher initial minimum of each hop) were not computed.
- **No DFT** was run here; the ORB potential is charge-blind and the inputs carry charge +1.
- **Frozen region** at the positions of the archived host (ORB forces on fixed atoms up to 0.40 eV/A), common to the four placements of a hop.
- **No pristine-host ORB relaxation,** so the FA rotations against the pristine host (up to 70 degrees in m02p0 and 49 degrees in m02p1) mix the response to the vacancy with the difference between the potentials' preferred FA orientations.
- **No vacancy-free Sr cells;** no binding energies and no absolute Sr site energies.
- **Two hops, one band per placement, seven images;** F is 9.9 to 10.2 A from the iodide sites.
- **No comparison with the pilot** in this tranche: the pilot did not treat m02.

## 10. Files

- `neb_orb_trancheB_inputs.tar.gz` (private archive) (sha256 `1faed5bb9b12be2a61580833ffe8ca0d6fc8e1041dea3e7d341c42a5e2520b55`): the 24 inputs, `SHA256SUMS`, `ORDER`, `inputs_table.csv`.
- Bands, logs, records and mobile sets of both tranches: `neb_orb_bands.tar.gz` (private archive); per-image table: [neb_orb_results.csv](neb_orb_results.csv); scripts: `neb_orb_scripts.tar.gz` (private archive).
