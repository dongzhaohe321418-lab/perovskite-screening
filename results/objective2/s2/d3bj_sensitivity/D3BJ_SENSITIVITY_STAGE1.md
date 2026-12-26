# Fixed-geometry D3 sensitivity study, stage 1: the A1 tier of the eight production hosts

> **Public copy, added 2026-12-25.** The study was finished on 2026-11-26 and is placed here, in the folder that `D3BJ_AMENDMENT.md`
> names. Items 9 of section 2 and 12 of section 10, which say that nothing is committed, describe that day. `make_report.py` is not
> included, and one local path in `stage1_classes_log.txt` is replaced by `<home>`. The c3b geometries that the scripts read are in the private archive. Stage 2 has not been run.

**Label of every number in this note: "fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint".**

- **Written.** 2026-11-26T21:54:06Z (computation); the note is generated from `d3bj_stage1.json`.
- **Basis.** `results/objective2/s2/D3BJ_AMENDMENT.md`, section "Pre-registered sensitivity study (after the one evaluation)", with its dated notice of 2026-11-12 (S2b). Released by `S2B_RESULT.md` (section 12).
- **Status.** A sensitivity study. It changes no class, gate, control or decision of S2 or S2b. It does not give the class at a D3-relaxed level, and it is never compared with the Objective-1 D3 fingerprint.
- **Units.** meV unless stated. Positive E_b is repulsion. k_BT = 25.7 meV.

## 1. Scope of stage 1, and what is left for stage 2

Stage 1 is a stated deviation of schedule from the pre-registration, decided by the lead: the study is run in two stages instead of once.

- **Stage 1 (this note).** The A1 tier of the eight production hosts, block 4 of E: the 544 cells and 192 quartets of the private c3b archive, all three variants, no subsampling.
- **Stage 2 (not done here).** The pilot cells and the A2 relaxations, blocks 1 to 3 of E: the A1 single points of C1 (noise pilot, q = 0 cells, pose pilots), F(0) and F(final) of every A2 relaxation of C2 and FR with the check of k_last against the final geometries, δ_far, the pilot MACE ledger and the WP2c comparison. Nothing under `c1/`, `c2/` or `fr/` was opened, hashed or printed for stage 1, and E was not run.
- **A consequence for this stage.** The far-bias allowance |δ_far(FA188)| of section 4.5 of E is a pilot quantity (block 2). It is held here at E's value; its own D3 shift belongs to stage 2.

## 2. Deviations and choices of this stage

1. Two stages instead of one run (section 1).
2. The pre-registration's check of the `inputs_digest` of `s2_eval.json` is replaced, as the notice of 2026-11-12 rules, by E's printed tables: before any energy was replaced, block 4 was printed again with E's own `e_block4.rows` from the unshifted energies and compared with E's output line by line. 493 rows of sections 4.0 to 4.5 and 4.7 were compared; 0 differ. Sections 4.6 (forces) and 4.8 (cross-checks) were not rebuilt and not compared; they do not depend on E_b.
3. The gates of rule V (gate N, G1, the pose mode and a_pose) are held at the values E printed in block 4 (gate N true for the four dopants; C3 true; a_pose,d printed 0.00 meV and held at 0), because `c1/gates` is not opened in stage 1. They agree with `c3b/state_end.json`.
4. The far-bias allowance is printed by E to two decimals (δ_far(FA188) = -2.16 meV). The values that reproduce every printed bound of section 4.5 form the interval [2.15533, 2.15702] meV; its midpoint 2.15618 meV is held. The far-bias classes below are the same at both ends of the interval, in every variant.
5. C1 and C5, which the amendment names, are not formed by E (no calibrated tier: C4b was not run). There is nothing to recompute. C2 and the A1-tier control (Sr repels at A1) are recomputed.
6. An added check, not in the pre-registration: every archived `relaxed.extxyz` was compared with the ATOMIC_POSITIONS and CELL_PARAMETERS of the pw.x input of its single point (largest difference 0.0e+00 Å in a position, 3.6e-15 Å in a cell component, 544 cells), and its sha256 with the one in the cell record (544 of 544 equal).
7. The shift of the raw E_b is given for all 192 quartets. Nine quartets hold a cell that is not valid in E; E forms no E_b for them, and their shifts enter no statistic of this note except where a row says "all quartets".
8. The unshifted energies are my own parse of the `!` line of each pw.x output (times 13.605693122994 eV), not E's guarded reader; the reproduction above shows that they give E's printed values.
9. The note and its JSON are saved as artifacts. They are not placed under `results/objective2/s2/d3bj_sensitivity/` and nothing is committed (task rule).
10. (Public copy: this item described working-process steps of the session, not the calculation, and is left out. It changes no number.)
11. Order of reading. The self-test passed before any geometry or energy of a project cell was read. Before it, only file names and sha256 values of the archive were listed.

## 3. Method, as pre-registered

- **Geometries.** `cells/<work id>/relaxed.extxyz` of `c3b/structures.tar.gz` (sha256 `a90e1db57852e8c5fb23d29d839a1d3d69aa7ef8c66661f38c565d364f2b50a1`), the MACE-MP-0 geometry at which each PBE single point was computed. Positions, elements and the three cell vectors as archived; periodic in three directions; no atom moved, no cell changed. The cell charge is not an input.
- **Package.** simple-dftd3 1.2.1 with its Python API (the pre-registered v1.2.1; the fallback rule was not needed), in its own conda environment `d3bj`.
- **Parameters (PBE), passed explicitly, s9 stated in every call.**

| variant | damping | s6 | s8 | a1 | a2 (bohr) | rs6 | rs8 | alp | s9 |
|---|---|---|---|---|---|---|---|---|---|
| primary: D3(BJ), two-body | rational | 1.0 | 0.7875 | 0.4289 | 4.4407 | - | - | 14.0 | 0.0 |
| variant 1: D3(BJ) + three-body | rational | 1.0 | 0.7875 | 0.4289 | 4.4407 | - | - | 14.0 | 1.0 |
| variant 2: zero damping, two-body | zero | 1.0 | 0.722 | - | - | 1.217 | 1.0 | 14.0 | 0.0 |

- **Shift.** For each quartet and variant, E_D3[D+V] - E_D3[D] - E_D3[V] + E_D3[host], with E_D3 converted from hartree to eV with 27.211386245988 (CODATA 2018; twice the Rydberg energy of `scripts/32`) and added to each PBE F before E_b is formed. Largest difference between the shift of a quartet and the difference of the recomputed E_b: 2.5e-08 meV.
- **Classes.** E's own functions: `e_block4.evaluate_tier` (`_compose`, `_ranking`) at the commit of E (`98bb606`; the files of the checkout are the files of that commit) with the `scripts/48` and `scripts/49` functions of `8bff03e` (blob ids checked against E's pins). `scripts/48` `assemble` is never called. Environment of this step: `e4dev`, Python 3.12.16, numpy 2.5.4, scipy 1.18.1 (the versions E printed).
- **Held at E's values.** Validity (the nine invalid cells of section 4.1 of E), sites, n_d (Sr 8, Cl 7, Cs 7, GA 6), gate N, G1 (C3), C4, the pose mode and a_pose, the dopant-specific rule, the far-bias allowance, the constants and every MACE energy.

## 4. Environment record

- Package: simple-dftd3 1.2.1 (conda-forge build `gfortran_h0230218_2`), dftd3-python 1.2.1 (`py312h4409184_1`), mctc-lib 0.5.2, toml-f 0.5.2.
- Python 3.12.16, ASE 3.29.0, numpy 2.5.5; macOS-27.0.1-arm64-arm-64bit; one process, 4 threads.
- sha256 of every installed file of simple-dftd3, dftd3-python, mctc-lib, toml-f and jonquil (189 files): in `d3bj_stage1.json`, `environment.d3_environment.installed_file_sha256`. Installed parameter table `$PREFIX/share/s-dftd3/parameters.toml`: sha256 `472d13ce83801f3ab9741a477637c9e05085307c9a3e2169812f38e837129fd5`.
- Constants: CODATA 2018; 0.529177210903 Å per bohr; 27.211386245988 eV per hartree. ASE's own default units are CODATA 2014.
- Cutoffs, left at the defaults of the installed version: two-body 60.0 bohr, three-body 40.0 bohr, coordination number 40.0 bohr (confirmed by self-test T9).
- Commit of E: `98bb606b030d4f1da28a23b44152a0e0c0bf0e19`. Checkout: `7336e39d0d0a56b09b0811896e2cb8046b11ad93`. E's output: public copy sha256 `30804fefabc8fff35866cbcec5d8dccf8ee0f9f67b2b5d80e95bc66f8dadafb5` (checked); the file E wrote has sha256 `3273f0a2241ecd4cc636f073f7bbfac6666db6719102de7440df03419ed34e12` by `S2B_RESULT.md` (not checked here: the two differ in one path line). sha256 of the text of block 4 (lines 2019 to 6863 of the public copy): `72f7380e6a15657327c8b0242bcda54e80b66ae5a5ce7dc8b1217da96789434c`. `s2_eval.json`: not used (notice of 2026-11-12).
- `c3b/MANIFEST.sha256`: `5279cdd3d5d67e714bb3733eca8a454c47baa9b24d54c4f82b634c0ce97aa68c` (equal to the line of `C3B_NOTE.md`); every record and raw output read was checked against it.

## 5. Self-test (synthetic periodic cells; before any project cell)

Passed 12 of 12 checks at 2026-11-26T16:49:40Z; the computation refuses to start without this record for the same `d3_lib.py`.

- T1 (pass): parameters against $PREFIX/share/s-dftd3/parameters.toml (sha256 472d13ce83801f3ab9741a477637c9e05085307c9a3e2169812f38e837129fd5).
- T2 (pass): explicit parameters against the library's compiled PBE entries (three-body term set explicitly), largest relative difference.
- T3 (pass): Python API (hartree x 27.211386245988) against the package's ASE calculator (eV), every synthetic cell and variant; criterion 1e-06.
- T4 (pass): planted unit errors (lengths in angstrom taken as bohr; hartree taken as eV) exceed the criterion.
- T5 (pass): energy of a doubled cell against twice the energy of the cell.
- T6 (pass): rigid translation, one atom moved by a lattice vector, permutation of the atoms.
- T7 (pass): variant 1 minus primary equals the pure three-body energy, and is not zero.
- T8 (pass): periodic energy is lower than the energy of the same atoms without a lattice.
- T9 (pass): defaults of the installed version: two-body 60 bohr, three-body 40 bohr, coordination number 40 bohr (explicit values give the default energy; other values do not).
- T10 (pass): C6 of Ar-Ar from the two-body energy at 25 and 50 bohr against the reference 64.3 a.u. (within 5 per cent).
- T11 (pass): extended-XYZ round trip: elements, positions, cell, pbc and the energy.
- T12 (pass): hartree factor is twice the Rydberg energy of scripts/32; s9 is 0, 1, 0 for the three variants; four identical cells give a zero shift.

The Python API and the package's ASE calculator agree to a relative 1.01e-08 (criterion 1e-6) on two synthetic cells and the three variants. T1 is the pre-registered comparison with the installed parameter table (s6, a1, s8, a2, alp; s6, rs6, s8, rs8, alp): no difference.

## 6. Result: classes and controls, with and without the shift

**Does any class change under the fixed-geometry shift?** primary: yes; variant 1: yes; variant 2: yes.

- primary: D3(BJ), two-body: **Cl** changes from "no first-shell interaction beyond k_BT" to "not resolved" (I^A1 = [-28.57, 11.84]; the lower bound lies 2.87 meV below -k_BT). *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*
- variant 1: D3(BJ) + three-body: **Cl** changes from "no first-shell interaction beyond k_BT" to "not resolved" (I^A1 = [-28.54, 12.10]; the lower bound lies 2.84 meV below -k_BT). *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*
- variant 2: zero damping, two-body: **Cl** changes from "no first-shell interaction beyond k_BT" to "not resolved" (I^A1 = [-25.92, 18.52]; the lower bound lies 0.22 meV below -k_BT). *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*
- Sr (repels), Cs (not resolved) and GA (no class, C4 failed; rule V: not resolved) keep their classes in the three variants.
- This is a statement about a fixed-geometry shift of E_b. It does not give the class at a D3-relaxed level.

Table 6.1. The A1 tier per dopant. *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*

| dopant | case | n_d | mean Y | s_Y | I^A1 | U_d | rule V | displayed class |
|---|---|---|---|---|---|---|---|---|
| Sr | PBE, no shift (E) | 8 | 123.65 | 53.60 | [60.44, 186.86] | 186.86 | repels | repels |
| Sr | primary: D3(BJ), two-body | 8 | 121.46 | 56.45 | [54.90, 188.03] | 188.03 | repels | repels |
| Sr | variant 1: D3(BJ) + three-body | 8 | 121.61 | 56.60 | [54.87, 188.36] | 188.36 | repels | repels |
| Sr | variant 2: zero damping, two-body | 8 | 120.44 | 54.43 | [56.25, 184.62] | 184.62 | repels | repels |
| Cl | PBE, no shift (E) | 7 | 0.95 | 15.78 | [-20.05, 21.94] | 21.94 | no first-shell interaction beyond k_BT | no first-shell interaction beyond k_BT |
| Cl | primary: D3(BJ), two-body | 7 | -8.37 | 15.18 | [-28.57, 11.84] | 28.57 | not resolved | not resolved |
| Cl | variant 1: D3(BJ) + three-body | 7 | -8.22 | 15.27 | [-28.54, 12.10] | 28.54 | not resolved | not resolved |
| Cl | variant 2: zero damping, two-body | 7 | -3.70 | 16.70 | [-25.92, 18.52] | 25.92 | not resolved | not resolved |
| Cs | PBE, no shift (E) | 7 | -21.35 | 29.01 | [-59.96, 17.25] | 59.96 | not resolved | not resolved |
| Cs | primary: D3(BJ), two-body | 7 | -22.94 | 32.64 | [-66.38, 20.50] | 66.38 | not resolved | not resolved |
| Cs | variant 1: D3(BJ) + three-body | 7 | -21.12 | 32.75 | [-64.70, 22.46] | 64.70 | not resolved | not resolved |
| Cs | variant 2: zero damping, two-body | 7 | -2.43 | 30.33 | [-42.80, 37.94] | 42.80 | not resolved | not resolved |
| GA | PBE, no shift (E) | 6 | -13.20 | 9.50 | [-27.98, 1.58] | 27.98 | not resolved | no class (A1-tier control failed: C4) |
| GA | primary: D3(BJ), two-body | 6 | -11.37 | 9.37 | [-25.95, 3.21] | 25.95 | not resolved | no class (A1-tier control failed: C4) |
| GA | variant 1: D3(BJ) + three-body | 6 | -11.74 | 9.28 | [-26.17, 2.69] | 26.17 | not resolved | no class (A1-tier control failed: C4) |
| GA | variant 2: zero damping, two-body | 6 | -11.68 | 9.44 | [-26.36, 3.01] | 26.36 | not resolved | no class (A1-tier control failed: C4) |

Table 6.2. Controls and what rule V uses besides the interval. "held" marks a value that rests on held inputs. *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*

| dopant | case | Sr repels at A1 | C2 | SD(Δ_h)/√2 | mean Δ_h | G_d | mean_j Ē(j) | no heterogeneity flag | C3 (held) | C4 (held) | required hosts k_BT (k_BT/2) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sr | PBE, no shift (E) | True | True | 3.14 | 0.46 | 123.65 | 123.65 | True | True | True | 31 (113) |
| Sr | primary: D3(BJ), two-body | True | True | 3.11 | 0.29 | 121.46 | 121.46 | True | True | True | 34 (125) |
| Sr | variant 1: D3(BJ) + three-body | True | True | 3.11 | 0.29 | 121.61 | 121.61 | True | True | True | 34 (125) |
| Sr | variant 2: zero damping, two-body | True | True | 3.14 | 0.48 | 120.40 | 120.44 | True | True | True | 32 (116) |
| Cl | PBE, no shift (E) | True | True | 10.09 | 7.65 | -1.62 | 1.37 | True | True | True | 6 (13) |
| Cl | primary: D3(BJ), two-body | True | True | 9.96 | 8.72 | -10.84 | -7.91 | True | True | True | 6 (13) |
| Cl | variant 1: D3(BJ) + three-body | True | True | 9.98 | 8.57 | -10.72 | -7.77 | True | True | True | 6 (13) |
| Cl | variant 2: zero damping, two-body | True | True | 8.69 | 9.37 | -6.52 | -3.28 | True | True | True | 7 (15) |
| Cs | PBE, no shift (E) | True | True | 16.34 | 11.54 | -23.04 | -21.35 | True | True | True | 12 (36) |
| Cs | primary: D3(BJ), two-body | True | True | 17.29 | 12.11 | -25.40 | -22.94 | True | True | True | 14 (44) |
| Cs | variant 1: D3(BJ) + three-body | True | True | 17.28 | 12.13 | -23.56 | -21.12 | True | True | True | 14 (45) |
| Cs | variant 2: zero damping, two-body | True | True | 18.67 | 10.98 | -4.42 | -2.43 | True | True | True | 13 (39) |
| GA | PBE, no shift (E) | True | True | 8.98 | 1.80 | -13.29 | -13.20 | True | True | False | 4 (7) |
| GA | primary: D3(BJ), two-body | True | True | 9.17 | 1.83 | -11.48 | -11.37 | True | True | False | 4 (7) |
| GA | variant 1: D3(BJ) + three-body | True | True | 9.20 | 1.84 | -11.85 | -11.74 | True | True | False | 4 (7) |
| GA | variant 2: zero damping, two-body | True | True | 8.71 | 2.05 | -11.77 | -11.68 | True | True | False | 4 (7) |

C1 and C5: not formed by E; not computed. Gate N (true for the four dopants) and the dopant-specific rule (applies to none) are held.

Table 6.3. Far-bias sensitivity (section 4.5 of E): |δ_far(FA188)| added to every half-width, held at E's value. *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*

| dopant | case | interval | class |
|---|---|---|---|
| Sr | PBE, no shift (E) | [58.29, 189.02] | repels |
| Sr | primary: D3(BJ), two-body | [52.74, 190.19] | repels |
| Sr | variant 1: D3(BJ) + three-body | [52.71, 190.52] | repels |
| Sr | variant 2: zero damping, two-body | [54.09, 186.78] | repels |
| Cl | PBE, no shift (E) | [-22.21, 24.10] | no first-shell interaction beyond k_BT |
| Cl | primary: D3(BJ), two-body | [-30.73, 13.99] | not resolved |
| Cl | variant 1: D3(BJ) + three-body | [-30.70, 14.25] | not resolved |
| Cl | variant 2: zero damping, two-body | [-28.08, 20.68] | not resolved |
| Cs | PBE, no shift (E) | [-62.11, 19.40] | not resolved |
| Cs | primary: D3(BJ), two-body | [-68.53, 22.66] | not resolved |
| Cs | variant 1: D3(BJ) + three-body | [-66.86, 24.62] | not resolved |
| Cs | variant 2: zero damping, two-body | [-44.96, 40.09] | not resolved |
| GA | PBE, no shift (E) | [-30.14, 3.74] | no class (A1-tier control failed: C4) |
| GA | primary: D3(BJ), two-body | [-28.11, 5.37] | no class (A1-tier control failed: C4) |
| GA | variant 1: D3(BJ) + three-body | [-28.33, 4.84] | no class (A1-tier control failed: C4) |
| GA | variant 2: zero damping, two-body | [-28.52, 5.17] | no class (A1-tier control failed: C4) |

Table 6.4. Ranking (reported only; host-paired differences, interval quantile 0.9975). *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*

| pair | n′ | PBE, no shift (E): mean, interval | primary: D3(BJ), two-body: mean, interval | variant 1: D3(BJ) + three-body: mean, interval | variant 2: zero damping, two-body: mean, interval |
|---|---|---|---|---|---|
| Sr − Cl | 7 | 140.43, [96.48, 184.38] | 148.52, [105.08, 191.97] | 148.58, [105.05, 192.11] | 142.30, [99.28, 185.31] |
| Sr − Cs | 7 | 162.73, [102.64, 222.82] | 163.09, [99.54, 226.65] | 161.48, [97.86, 225.09] | 141.03, [83.58, 198.48] |
| Sr − GA | 6 | 151.76, [121.52, 182.00] | 148.49, [116.48, 180.51] | 149.07, [116.76, 181.38] | 147.62, [116.23, 179.02] |
| Cl − Cs | 7 | 22.30, [-10.53, 55.13] | 14.57, [-26.30, 55.44] | 12.90, [-28.13, 53.92] | -1.27, [-35.66, 33.12] |
| Cl − GA | 6 | 10.57, [-23.40, 44.55] | -0.45, [-33.39, 32.50] | 0.04, [-32.95, 33.03] | 4.37, [-29.71, 38.45] |
| Cs − GA | 6 | -10.74, [-70.23, 48.75] | -12.96, [-81.48, 55.56] | -10.76, [-79.61, 58.10] | 7.83, [-53.14, 68.80] |

## 7. Size of the shifts

Table 7.1. Shift of the raw E_b by dopant: valid first-shell quartets, valid far quartets, and all quartets of the dopant (valid or not). Mean, SD (n − 1), range. *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*

| dopant | variant | first shell: n, mean, SD, [min, max] | far: n, mean, SD, [min, max] | all: n, mean, SD, [min, max] |
|---|---|---|---|---|
| Sr | primary: D3(BJ), two-body | 16, -2.68, 4.13, [-10.78, 5.56] | 16, -0.49, 0.33, [-1.13, 0.08] | 32, -1.59, 3.09, [-10.78, 5.56] |
| Sr | variant 1: D3(BJ) + three-body | 16, -2.54, 4.28, [-10.93, 5.99] | 16, -0.50, 0.33, [-1.15, 0.06] | 32, -1.52, 3.16, [-10.93, 5.99] |
| Sr | variant 2: zero damping, two-body | 16, -2.68, 4.23, [-8.68, 5.05] | 16, 0.54, 0.54, [-0.30, 1.55] | 32, -1.07, 3.39, [-8.68, 5.05] |
| Cl | primary: D3(BJ), two-body | 61, -11.23, 5.07, [-24.33, -0.12] | 15, -1.62, 1.35, [-4.79, -0.15] | 80, -9.43, 5.96, [-24.33, -0.12] |
| Cl | variant 1: D3(BJ) + three-body | 61, -11.00, 5.05, [-24.30, -0.27] | 15, -1.52, 1.34, [-4.68, 0.02] | 80, -9.23, 5.91, [-24.30, 0.02] |
| Cl | variant 2: zero damping, two-body | 61, -5.91, 4.62, [-19.77, 4.83] | 15, -1.01, 2.30, [-5.10, 1.72] | 80, -5.06, 4.76, [-19.77, 4.83] |
| Cs | primary: D3(BJ), two-body | 23, -3.94, 8.67, [-17.85, 10.09] | 15, -1.97, 1.30, [-5.06, 0.48] | 40, -3.67, 7.21, [-21.03, 10.09] |
| Cs | variant 1: D3(BJ) + three-body | 23, -2.04, 8.80, [-15.86, 11.97] | 15, -1.90, 1.31, [-4.91, 0.58] | 40, -2.52, 7.25, [-19.84, 11.97] |
| Cs | variant 2: zero damping, two-body | 23, 16.56, 9.36, [1.82, 35.41] | 15, -2.68, 3.05, [-9.90, 1.65] | 40, 8.79, 11.88, [-9.90, 35.41] |
| GA | primary: D3(BJ), two-body | 23, 2.43, 3.55, [-3.00, 11.39] | 14, -0.19, 1.95, [-3.91, 2.88] | 40, 1.38, 3.18, [-3.91, 11.39] |
| GA | variant 1: D3(BJ) + three-body | 23, 1.89, 3.57, [-3.80, 10.78] | 14, -0.37, 1.97, [-4.16, 2.64] | 40, 0.96, 3.15, [-4.16, 10.78] |
| GA | variant 2: zero damping, two-body | 23, 3.58, 4.33, [-5.71, 12.15] | 14, 1.15, 2.03, [-2.33, 4.76] | 40, 2.41, 4.23, [-8.17, 12.15] |

Table 7.2. Shift of the far-referenced values: e_h(j) over the valid first-shell quartets of the valid hosts, and Y_h over the valid hosts; shift of the mean Y and of s_Y. *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*

| dopant | variant | e_h(j): n, mean, SD, [min, max] | Y_h: n, mean, SD, [min, max] | shift of mean Y | shift of s_Y |
|---|---|---|---|---|---|
| Sr | primary: D3(BJ), two-body | 16, -2.19, 4.23, [-10.67, 6.05] | 8, -2.19, 3.70, [-8.97, 3.07] | -2.19 | 2.85 |
| Sr | variant 1: D3(BJ) + three-body | 16, -2.04, 4.38, [-10.81, 6.50] | 8, -2.04, 3.86, [-9.18, 3.45] | -2.04 | 3.00 |
| Sr | variant 2: zero damping, two-body | 16, -3.21, 4.11, [-10.09, 4.43] | 8, -3.21, 2.88, [-6.27, 1.14] | -3.21 | 0.83 |
| Cl | primary: D3(BJ), two-body | 55, -9.34, 5.08, [-22.47, 0.58] | 7, -9.31, 1.30, [-11.57, -7.92] | -9.31 | -0.59 |
| Cl | variant 1: D3(BJ) + three-body | 55, -9.19, 5.05, [-22.59, 0.33] | 7, -9.17, 1.24, [-11.41, -7.87] | -9.17 | -0.51 |
| Cl | variant 2: zero damping, two-body | 55, -4.64, 4.54, [-16.80, 6.41] | 7, -4.65, 1.28, [-6.81, -2.48] | -4.65 | 0.92 |
| Cs | primary: D3(BJ), two-body | 21, -1.58, 8.79, [-14.97, 12.36] | 7, -1.58, 5.93, [-10.60, 5.87] | -1.58 | 3.63 |
| Cs | variant 1: D3(BJ) + three-body | 21, 0.24, 8.92, [-12.99, 14.13] | 7, 0.24, 6.06, [-8.98, 7.92] | 0.24 | 3.74 |
| Cs | variant 2: zero damping, two-body | 21, 18.92, 8.66, [4.00, 33.74] | 7, 18.92, 7.26, [8.98, 30.84] | 18.92 | 1.33 |
| GA | primary: D3(BJ), two-body | 18, 1.83, 2.58, [-2.60, 6.93] | 6, 1.83, 1.58, [-0.16, 4.53] | 1.83 | -0.13 |
| GA | variant 1: D3(BJ) + three-body | 18, 1.46, 2.63, [-3.19, 6.57] | 6, 1.46, 1.64, [-0.75, 4.19] | 1.46 | -0.23 |
| GA | variant 2: zero damping, two-body | 18, 1.52, 3.07, [-4.14, 6.46] | 6, 1.52, 2.29, [-2.14, 4.69] | 1.52 | -0.06 |

Table 7.3. Shift of Y_h per host ("-": not a valid host for that dopant in E). *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*

| dopant | variant | m06 | m02 | m16 | m12 | m32 | m26 | m22 | m23 |
|---|---|---|---|---|---|---|---|---|---|
| Sr | primary: D3(BJ), two-body | -8.97 | 3.07 | -1.90 | -0.68 | -2.60 | -0.77 | 0.08 | -5.73 |
| Sr | variant 1: D3(BJ) + three-body | -9.18 | 3.45 | -1.76 | -0.53 | -2.36 | -0.53 | 0.27 | -5.66 |
| Sr | variant 2: zero damping, two-body | -6.27 | 1.14 | 0.28 | -1.25 | -4.71 | -5.63 | -3.78 | -5.50 |
| Cl | primary: D3(BJ), two-body | - | -11.57 | -7.92 | -9.00 | -9.95 | -8.07 | -10.05 | -8.65 |
| Cl | variant 1: D3(BJ) + three-body | - | -11.41 | -7.87 | -8.83 | -9.77 | -7.99 | -9.72 | -8.60 |
| Cl | variant 2: zero damping, two-body | - | -4.56 | -4.93 | -4.24 | -2.48 | -5.03 | -4.47 | -6.81 |
| Cs | primary: D3(BJ), two-body | - | 5.87 | -0.01 | 2.25 | -0.50 | 0.65 | -8.73 | -10.60 |
| Cs | variant 1: D3(BJ) + three-body | - | 7.92 | 1.69 | 4.15 | 1.34 | 2.52 | -7.00 | -8.98 |
| Cs | variant 2: zero damping, two-body | - | 21.38 | 18.08 | 23.16 | 18.13 | 30.84 | 11.88 | 8.98 |
| GA | primary: D3(BJ), two-body | - | -0.16 | 0.83 | 2.27 | 4.53 | 1.76 | - | 1.75 |
| GA | variant 1: D3(BJ) + three-body | - | -0.75 | 0.59 | 1.95 | 4.19 | 1.22 | - | 1.55 |
| GA | variant 2: zero damping, two-body | - | 1.22 | 3.06 | 1.31 | 4.69 | -2.14 | - | 1.00 |

Table 7.4. Y_h per host, with and without the shift. *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*

| dopant | case | m06 | m02 | m16 | m12 | m32 | m26 | m22 | m23 |
|---|---|---|---|---|---|---|---|---|---|
| Sr | PBE, no shift (E) | -0.40 | 155.03 | 116.53 | 114.25 | 133.92 | 166.47 | 158.25 | 145.17 |
| Sr | primary: D3(BJ), two-body | -9.37 | 158.10 | 114.62 | 113.58 | 131.31 | 165.70 | 158.33 | 139.44 |
| Sr | variant 1: D3(BJ) + three-body | -9.59 | 158.48 | 114.76 | 113.72 | 131.55 | 165.94 | 158.53 | 139.51 |
| Sr | variant 2: zero damping, two-body | -6.67 | 156.16 | 116.80 | 113.01 | 129.20 | 160.84 | 154.48 | 139.67 |
| Cl | PBE, no shift (E) | - | 4.50 | -3.47 | 12.05 | 6.41 | -8.68 | 22.38 | -26.55 |
| Cl | primary: D3(BJ), two-body | - | -7.07 | -11.38 | 3.04 | -3.54 | -16.75 | 12.33 | -35.20 |
| Cl | variant 1: D3(BJ) + three-body | - | -6.92 | -11.33 | 3.22 | -3.36 | -16.67 | 12.66 | -35.15 |
| Cl | variant 2: zero damping, two-body | - | -0.07 | -8.40 | 7.80 | 3.92 | -13.71 | 17.90 | -33.37 |
| Cs | PBE, no shift (E) | - | 22.94 | -20.49 | -15.98 | -14.08 | -51.84 | -5.85 | -64.18 |
| Cs | primary: D3(BJ), two-body | - | 28.81 | -20.51 | -13.73 | -14.59 | -51.18 | -14.59 | -74.77 |
| Cs | variant 1: D3(BJ) + three-body | - | 30.86 | -18.81 | -11.83 | -12.74 | -49.31 | -12.85 | -73.15 |
| Cs | variant 2: zero damping, two-body | - | 44.32 | -2.42 | 7.18 | 4.04 | -20.99 | 6.03 | -55.20 |
| GA | PBE, no shift (E) | - | -4.86 | -13.26 | -29.05 | -9.03 | -4.16 | - | -18.83 |
| GA | primary: D3(BJ), two-body | - | -5.03 | -12.43 | -26.78 | -4.49 | -2.40 | - | -17.08 |
| GA | variant 1: D3(BJ) + three-body | - | -5.62 | -12.67 | -27.10 | -4.84 | -2.94 | - | -17.28 |
| GA | variant 2: zero damping, two-body | - | -3.64 | -10.20 | -27.74 | -4.33 | -6.30 | - | -17.83 |

Table 7.5. Site means Ē_d(j) over the hosts, with and without the shift. *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*

| dopant | site | PBE, no shift (E) | primary: D3(BJ), two-body | variant 1: D3(BJ) + three-body | variant 2: zero damping, two-body |
|---|---|---|---|---|---|
| Sr | 124 | 123.63 | 121.56 | 121.70 | 119.15 |
| Sr | 136 | 123.68 | 121.37 | 121.53 | 121.73 |
| Cl | 49 | 24.05 | 12.70 | 12.87 | 20.85 |
| Cl | 53 | -11.84 | -23.68 | -23.63 | -18.58 |
| Cl | 90 | 1.45 | -7.55 | -7.23 | -4.90 |
| Cl | 102 | -17.74 | -24.11 | -24.04 | -22.27 |
| Cl | 125 | 0.95 | -7.12 | -6.99 | -3.64 |
| Cl | 126 | -5.77 | -16.37 | -16.22 | -9.99 |
| Cl | 137 | 15.18 | 8.68 | 8.87 | 9.86 |
| Cl | 138 | 4.70 | -5.86 | -5.75 | 2.43 |
| Cs | 28 | -32.83 | -36.05 | -34.17 | -13.97 |
| Cs | 92 | -9.88 | -7.87 | -6.11 | 11.23 |
| Cs | 128 | -21.35 | -24.89 | -23.07 | -4.57 |
| GA | 28 | -16.00 | -14.23 | -14.63 | -14.52 |
| GA | 92 | -10.75 | -8.52 | -8.91 | -9.30 |
| GA | 128 | -12.85 | -11.36 | -11.69 | -11.21 |

Notes on the sizes (description only):

- primary: D3(BJ), two-body: over the 192 quartets the shift of the raw E_b has mean -4.67, SD 6.92, range [-24.33, 11.39]; the largest in magnitude is -24.33 at m02 Cl X53 (first shell). *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*
- variant 1: D3(BJ) + three-body: over the 192 quartets the shift of the raw E_b has mean -4.42, SD 6.84, range [-24.30, 11.97]; the largest in magnitude is -24.30 at m02 Cl X53 (first shell). *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*
- variant 2: zero damping, two-body: over the 192 quartets the shift of the raw E_b has mean 0.05, SD 8.49, range [-19.77, 35.41]; the largest in magnitude is 35.41 at m06 Cs A28 (first shell). *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*
- Cl is shifted downwards at every valid host and in every variant: the shift of Y_h lies in [-11.57, -7.92] (primary); [-11.41, -7.87] (variant 1); [-6.81, -2.48] (variant 2). The host-to-host SD of that shift (1.30, 1.24, 1.28) is small against s_Y,Cl (15.78), so the interval moves with little change of width. *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*
- Cs depends on the damping: the shift of the mean Y is -1.58 (primary), 0.24 (variant 1), 18.92 (variant 2). The class of Cs is "not resolved" in each case. *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*
- The three-body term changes the mean Y by 0.15 (Sr), 0.15 (Cl), 1.82 (Cs), -0.37 (GA) against the primary. *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*

## 8. Host m06 (Sr)

Table 8.1. Sr at host m06 against the other seven hosts. *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*

| case | Y_h(m06) | mean of the other seven | SD of the other seven | lowest of the other seven | Y_h(m06) − mean of the others | the same in units of that SD |
|---|---|---|---|---|---|---|
| PBE, no shift (E) | -0.40 | 141.37 | 20.51 | 114.25 | -141.78 | -6.91 |
| primary: D3(BJ), two-body | -9.37 | 140.15 | 21.38 | 113.58 | -149.53 | -6.99 |
| variant 1: D3(BJ) + three-body | -9.59 | 140.36 | 21.43 | 113.72 | -149.94 | -7.00 |
| variant 2: zero damping, two-body | -6.67 | 138.60 | 19.47 | 113.01 | -145.27 | -7.46 |

Table 8.2. The four Sr quartets of m06: E_b^A1 of E and the shift of the raw E_b. *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*

| site | role | E_b^A1 (PBE) | shift, primary | shift, variant 1 | shift, variant 2 |
|---|---|---|---|---|---|
| B124 | first shell | -24.77 | -7.37 | -7.67 | -8.68 |
| B136 | first shell | 21.25 | -10.78 | -10.93 | -3.22 |
| B76 | far f1 | 2.98 | -0.29 | -0.29 | 0.05 |
| B172 | far f2 | -5.69 | 0.08 | 0.06 | 0.59 |

**D3 moves m06 away from the other hosts, in every variant.** Y_h(m06) falls from -0.40 to -9.37 (primary), -9.59 (variant 1), -6.67 (variant 2); its distance from the mean of the other seven grows from 141.78 to 149.53, 149.94, 145.27. The shift of Y_h at m06 (-8.97, -9.18, -6.27) is the largest in magnitude of the eight hosts in each variant (Table 7.3), and both first-shell quartets of m06 are shifted downwards. The shift is small against the gap, and it does not reduce it: m06 stays the outlier under the fixed-geometry D3 term. s_Y,Sr changes from 53.60 to 56.45, 56.60, 54.43. *[fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint]*

## 9. Reading, within the pre-registration

- The class of Cl is not stable under a fixed-geometry D3 shift: it changes in the primary and in both variants. The independent check of E had already found that this class sits close to a boundary of rule V (`S2B_RESULT.md` section 7). In variant 2 the margin is 0.22 meV.
- "Sr repels" holds in the three variants, with the A1-tier control true and C2 true.
- No class of E is changed by this note. The classes of E stay the PBE classes with E's labels.

## 10. Not done

1. Stage 2: the pilot cells and the A2 relaxations (blocks 1 to 3 of E), with δ_far, the pooled δ, the check of k_last and the sha256 of the `structures.tar.gz` of C1, C2 and FR. The hinge is untouched.
2. No D3-relaxed geometry, energy or class. No comparison with the Objective-1 D3 fingerprint.
3. C1, C5, the calibrated tier and the validated class: not formed by E, so not recomputed.
4. The D3 shift of the far-bias allowance |δ_far(FA188)| (a pilot quantity; stage 2).
5. Sections 4.6 (forces) and 4.8 (cross-checks) of E were not rebuilt. MACE energies are not shifted.
6. The sha256 of the file E wrote was not checked (only the public copy is in the repository).
7. No convergence test of the real-space cutoffs: they stay at the defaults, as pre-registered.
8. No second D3 implementation. The checks of the package are the comparison with its own ASE calculator, the compiled table, the invariances and the C6 of the argon dimer (self-test).
9. Thread-count independence was not tested. A second run of 13 cells (the Sr quartets of m06) with the same settings gave identical energies.
10. The papers' own parameter tables were not read (as in the pre-registration: the installed table was compared).
11. No diagnosis of why m06 differs. No figure. The per-site intervals are not adjusted for their number.
12. Nothing was committed or pushed; the note is not yet under `results/objective2/s2/d3bj_sensitivity/`.

## 11. Files

- `d3bj_stage1.json` (sha256 `596449d3d2b3eb67df301cba8b150966a3aca38f480c870314e75c9ac5635dcc`): per variant the shift of each E_b by dopant, host and site; per dopant the classes and controls with and without the shift; the held quantities; the environment record.
- `d3bj_stage1_quartet_shifts.csv` (sha256 `52070f3946d00799c292a1cec4856ae604359861fb38c2e7c3dda7ac40684f29`): the 192 quartet shifts, three variants.
- `d3_energies.json` (sha256 `638e883cec3f3d2870ae6d9a484149d3f9645d677d0bb41a7796043de31f01ca`): E_D3 of the 544 cells, three variants, in hartree and eV, with the sha256 of each geometry read.
- Scripts: `d3_lib.py`, `d3_selftest.py`, `d3_env_record.py`, `d3_compute.py`, `d3_repeat_check.py`, `stage1_classes.py`, `make_report.py`. Logs: `d3_selftest_log.txt`, `d3_selftest_record.json`, `d3_env_record.json`, `d3_compute_log.txt`, `d3_repeat_check_log.txt`, `stage1_classes_log.txt`.
