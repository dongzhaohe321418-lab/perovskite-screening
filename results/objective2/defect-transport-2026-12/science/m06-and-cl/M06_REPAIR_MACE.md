# M06_REPAIR_MACE: the m06 repair at MACE level, and the DFT inputs (post hoc)

Date: 2026-11-26. Follow-up to `M06_DIAGNOSIS.md`. Nothing here changes the evaluation E. **MACE only: no DFT calculation was run and no DFT number is produced or estimated here.** Energies below are zero-shot MACE-MP-0 energies; E_b in meV.

## Done less than asked, and departures

- **Threads: 4, not the campaign's 6.** The laptop limit is 4 threads. The control shows that the result does not depend on it at the printed precision (below).
- **Two steps were held by the platform's safety check** (an import test of `scripts/46` and the first submission of the control). Neither was re-issued or routed around; the user approved "the control and the dependent relaxations" on request, and the control was then run once.
- **Input files: only the atomic positions differ from the archived inputs, as instructed, so the `prefix` line of each new input is still the archived label** (for example `prefix = 's2_m06_VB124'` in `s2x_m06_B124_Vp.in`). Run each in its own directory.
- **Region A92 has two D+V children with the turn (Cs and GA).** One V′ serves both; its start was taken from the GA child, by a rule stated below.
- **Not asked and not run:** D+V′ for the seven regions of part (c); new D+V cells for the two children that did *not* turn (GA at A164, Cs at A200), which no longer match V′ (table 5).
- Light bookkeeping (reading result files, writing this note, packing archives) was done while a MACE run for Task 2 was in progress; every MACE run was the only compute process of this task.

## 1. What was run

- **Code.** The project's own `scripts/46_s2_cells.py`, exported from commit e5883d5 with `git archive` (no checkout, no commit). Its sha256 and those of its helpers `42`, `22`, `29`, `38` equal the `code.script_sha256` of the c3b records (46: 2e6866d9…b52d). Functions called, unchanged: `load_mace`, `read_cell`, `write_cell`, `free_in_cell`, `cell_maps`, `assert_fixed_at_host`, `relax_frozen`, `validity` (check 5 read invariantly, as in c3b), `check_partner`, `host_context`, `pair_record`. No function was re-implemented for the relaxations, the validity checks or the pair building.
- **Protocol.** ASE FIRE with default parameters, one run to 0.01 eV/Å over the free atoms, cap 10 000 steps, every other atom fixed at its relaxed-host position (`relax_frozen`); the free region of each site from the archived region record; float64, CPU.
- **Model.** The foundation file with sha256 01bfe221…5845, checked by `load_mace` itself; mace 0.3.16, e3nn 0.4.4, ase 3.29.0, numpy 2.5.4, torch 2.14.1 (the records: torch 2.14.1+cpu), Python 3.12.16 (records: 3.12.15). `load_mace` insists on the mace cache location, so `XDG_CACHE_HOME` points to a workspace directory holding a copy of the file.
- **Scripts.** `r00_lib.py`, `r01_control.py`, `r02_repair.py`, `r03_inputs.py` ([m06_repair_scripts.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L369)).

## 2. Control (run first)

`s2_m06_VB124` re-relaxed from its archived start (`r01_control.py`; `repair/out/control.json`).

| quantity | archive (6 threads, node) | this run (4 threads, laptop) | difference |
|---|---|---|---|
| FIRE steps | 183 | 183 | 0 |
| E_MACE (eV) | -1064.0640226900402 | -1064.0640226900402 | 0.0 |
| final force on free atoms (eV/Å) | 0.009838829993812807 | 0.00983882999381 | -2.8e-15 |
| largest displacement of a free atom (Å) | 0.287829859553421 | 0.28782985955363277 | 2.1e-13 |
| relaxed geometry as stored (1e-8 Å) | sha256 of the record | equal | largest atomic distance 0.0 Å |
| validity, check-5 quantities | valid | valid; equal | – |

The archived relaxation is reproduced: same step count, same energy to the last printed digit, the stored relaxed geometry identical (same `geometry_sha256`). The final force differs in the 13th digit, so the trajectories are not bitwise identical, but nothing differs at the precision of the stored geometry. Wall time 175 s, 0.96 s per step.

**Builder control.** `pair_record(host, archived V_B124, ctx, 'Sr', 124, 'p0', partners='relaxed')` reproduces the archived D start and the archived D+V start of the Sr124 pair (both `start_geometry_sha256` equal, same index map). The pair builder is therefore used here exactly as in the campaign.

## 3. The turned start V* and the relaxed V′ (parts b and c)

**Construction of V\*.** The archived relaxed V cell of the region, with every free atom copied to its position in the archived relaxed D+V child (no arithmetic on coordinates), except the dopant's own atoms: Pb for Sr, I for Cl, the site FA for Cs and GA keep their V-relaxed positions. Fixed atoms are untouched and `assert_fixed_at_host` passes. For A92, where both children turned, the child whose V* has the lower MACE energy was used (GA92, −1.2 meV against +17.5 meV for Cs92; `out/mace_basin.json` of the diagnosis). V* is the geometry called V* in section E of the diagnosis.

**Table 1. V′ per region** (`repair/out/repair.json`).

| region | start taken from | V (archived): steps, FA28 against host (°) | E(V*) − E(V) (meV) | V′: steps | final force (eV/Å) | E_MACE(V′) (eV) | E(V′) − E(V) (meV) | FA28 against host: rotation (°), carbon (Å) | largest other FA rotation (°) | valid (checks 1, 2, 4, 5) |
|---|---|---|---|---|---|---|---|---|---|---|
| B124 | `s2_m06_Sr124p0_vac` | 183, 3.52 | -14.6 | 74 | 0.00946 | -1064.122714 | -58.69 | 36.59, 0.552 | 12.9 (FA212) | yes |
| B136 | `s2_m06_Sr136p0_vac` | 210, 3.84 | -12.7 | 88 | 0.00882 | -1064.122279 | -55.12 | 35.80, 0.529 | 6.9 (FA104) | yes |
| X102 | `s2_m06_Cl102p0_vac` | 199, 3.98 | 251.7 | 191 | 0.00985 | -1064.121694 | -54.95 | 34.04, 0.469 | 8.1 (FA104) | yes |
| X137 | `s2_m06_Cl137p0_vac` | 182, 3.39 | 148.6 | 112 | 0.00984 | -1064.112864 | -48.15 | 34.79, 0.508 | 4.6 (FA92) | yes |
| X138 | `s2_m06_Cl138p0_vac` | 194, 3.75 | 208.3 | 146 | 0.00987 | -1064.124027 | -58.78 | 35.44, 0.504 | 21.8 (FA92) | yes |
| X175 | `s2_m06_Cl175p0_vac` | 173, 3.09 | 179.1 | 220 | 0.00996 | -1064.106484 | -48.20 | 37.53, 0.535 | 9.9 (FA176) | yes |
| A92 | `s2_m06_GA92p0_vac` | 136, 2.52 | -1.2 | 83 | 0.00862 | -1064.113453 | -57.68 | 41.52, 0.594 | 3.4 (FA128) | yes |
| A164 | `s2_m06_Cs164p0_vac` | 119, 2.35 | 42.8 | 118 | 0.00880 | -1064.115510 | -59.42 | 39.65, 0.553 | 7.6 (FA92) | yes |
| A200 | `s2_m06_GA200p0_vac` | 156, 2.69 | -0.4 | 83 | 0.00912 | -1064.109613 | -48.94 | 34.25, 0.487 | 6.3 (FA92) | yes |

**Table 2. Check 5 of V′ against the relaxed host** (centre: the vacancy; project's `validity('V')`, invariant reading).

| region | gated (> 6 Å from v): n inorganic, n FA | max inorganic (Å) | max FA carbon (Å) | max FA rotation (°) | within 6 Å (reported): n inorganic, n FA | max inorganic (Å) | max FA carbon (Å) | max FA rotation (°) | check 2: nearest X to v (Å) |
|---|---|---|---|---|---|---|---|---|---|
| B124 | 1, 4 | 0.107 | 0.123 | 12.90 | 12, 3 | 0.407 | 0.552 | 36.59 | 3.99 |
| B136 | 1, 4 | 0.162 | 0.080 | 6.92 | 12, 3 | 0.536 | 0.529 | 35.80 | 3.90 |
| X102 | 7, 2 | 0.133 | 0.051 | 8.13 | 12, 3 | 0.460 | 0.469 | 34.04 | 3.95 |
| X137 | 7, 2 | 0.114 | 0.032 | 3.98 | 12, 3 | 0.431 | 0.508 | 34.79 | 3.98 |
| X138 | 6, 2 | 0.137 | 0.076 | 2.75 | 12, 3 | 0.470 | 0.504 | 35.44 | 3.94 |
| X175 | 12, 4 | 0.135 | 0.190 | 9.87 | 12, 3 | 0.446 | 0.535 | 37.53 | 3.95 |
| A92 | 13, 0 | 0.094 | – | – | 12, 3 | 0.379 | 0.594 | 41.52 | 4.01 |
| A164 | 19, 2 | 0.120 | 0.063 | 3.23 | 12, 3 | 0.397 | 0.553 | 39.65 | 4.00 |
| A200 | 20, 1 | 0.096 | 0.022 | 0.64 | 12, 3 | 0.423 | 0.487 | 34.25 | 3.98 |

- **FA28 stays turned in all nine V′ cells** (34.0° to 41.5° against the host, carbon 0.47 to 0.59 Å), after 74 to 220 FIRE steps.
- **E(V′) lies 48.2 to 59.4 meV below the archived, unturned V cell** of the same region.
- **All nine V′ cells are valid.** Check 5 gates only atoms more than 6 Å from the vacancy; FA28 is 4.28 Å from it and is reported, not gated, exactly as in the four vacancy cells of m06 that turned in the campaign.
- One further molecule turns by more than 20° in one cell: FA92 in V′ of X138 (21.8° against the host; within 6 Å of the vacancy, reported only). FA92 had turned by 17.9° in the D+V child of that region.
- **Caution.** V′ stops under the same 0.01 eV/Å criterion that stopped the unturned cells. That V′ is the bottom of its basin is not shown.

## 4. D+V′ for the two Sr sites (part b)

The D+V start was built from V′ by `pair_record(host, V′, ctx, 'Sr', j, 'p0', partners='relaxed')`, as `job_build_pair` does (pose `swap`, builder checks V1 to V10 passed, same index map as the archived pair; the D leg of the same call equals the archived D start), then relaxed and validated against V′.

**Table 3. D+V′** (check 5 against V′, centre: the site).

| cell | steps | final force (eV/Å) | E_MACE (eV) | E − E(D+V archived) (meV) | largest, RMS distance from archived D+V (Å) | FA28 against V′: rotation (°), carbon (Å) | FA28 against host (°) | check 5 against V′, gated: n inorganic, n FA, max inorganic (Å) | within 6 Å: n inorganic, n FA, max inorganic (Å), max FA carbon (Å), max FA rotation (°) | check 2 (Å) | check 3: Sr displacement (Å) | valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `s2x_m06_Sr124_DVp` | 92 | 0.00978 | -1065.274584 | -1.95 | 0.0805, 0.0129 | 0.93, 0.017 | 37.51 | 6, 0, 0.012 | 7, 7, 0.178, 0.017, 1.07 | 3.99 | 0.053 | yes |
| `s2x_m06_Sr136_DVp` | 64 | 0.00846 | -1065.271256 | -1.31 | 0.0753, 0.0122 | 1.11, 0.017 | 36.88 | 6, 0, 0.031 | 7, 7, 0.152, 0.017, 1.11 | 3.82 | 0.064 | yes |

- D+V′ ends within 0.08 Å of the archived D+V cell and 1.3 to 2.0 meV below it; FA28 moves by about 1° against V′. Both cells are valid.
- The archived D+V cells themselves pass check 5 against V′ (table 5).

## 5. MACE-level E_b of the repaired quartets

**Table 4. Sr first-shell quartets of m06, zero-shot MACE E_b (meV).**

| site | E_b archived (host, D, V, D+V) | form 1: (host, D archived, V′, D+V archived) | form 2: (host, D archived, V′, D+V′) | form 2 − form 1 |
|---|---|---|---|---|
| Sr B124 | 92.05 | 150.75 | 148.79 | -1.95 |
| Sr B136 | 86.97 | 142.09 | 140.78 | -1.31 |

- With the far-site mean of m06 unchanged (MACE: +3.73 meV from B76 and B172), the MACE Y_h(Sr) of m06 moves from 85.79 to 142.69 (form 1) or 141.06 (form 2).
- For comparison, the archived MACE values of the other seven hosts: raw first-shell E_b 174.67 ± 21.19 (n = 14; 139.31 to 204.27); Y_h 169.90 ± 16.44 (150.99 to 197.83). The repaired m06 values are at the lower end: the two E_b lie inside the range of the other hosts, Y_h lies 8 to 10 meV below the lowest of them.
- The diagnosis estimated MACE E_b of 155.3 and 150.3 (far-site quartets) or 153.8 and 148.7 (vacancy cells) for these two sites; the relaxed values are 150.8 and 142.1 (form 1).
- **These are MACE numbers. They say nothing quantitative about DFT**, where the turn energy was about twice as large in the single points of the diagnosis.

**Table 5. Every archived D+V child of the nine regions against V′** (project's `check_partner`, invariant reading; `repair/out/children.json`). Form 1 uses the archived host, D and D+V energies and E(V′).

| archived D+V cell | region | check 5 as recorded (against archived V) | check 5 against V′ | gated against V′: max inorganic (Å), max FA carbon (Å), max FA rotation (°) | MACE E_b archived (meV) | MACE E_b with V′, form 1 (meV) |
|---|---|---|---|---|---|---|
| `s2_m06_Sr124p0_vac` | B124 | pass | pass | 0.010, –, – | 92.05 | 150.75 |
| `s2_m06_Sr136p0_vac` | B136 | pass | pass | 0.061, –, – | 86.97 | 142.09 |
| `s2_m06_Cl102p0_vac` | X102 | pass | pass | 0.116, 0.009, 0.55 | -65.58 | -10.63 |
| `s2_m06_Cl137p0_vac` | X137 | fail | pass | 0.173, 0.029, 1.89 | -53.08 | -4.92 |
| `s2_m06_Cl138p0_vac` | X138 | fail | pass | 0.159, 0.060, 4.52 | -81.81 | -23.03 |
| `s2_m06_Cl175p0_vac` | X175 | fail | pass | 0.033, 0.057, 3.37 | -72.88 | -24.68 |
| `s2_m06_Cs92p0_vac` | A92 | fail | pass | 0.057, 0.136, 7.66 | -57.63 | 0.05 |
| `s2_m06_GA92p0_vac` | A92 | fail | pass | 0.020, 0.026, 1.09 | -184.67 | -126.98 |
| `s2_m06_Cs164p0_vac` | A164 | fail | pass | 0.057, 0.026, 1.18 | -56.16 | 3.26 |
| `s2_m06_GA164p0_vac` | A164 | pass | **fail** | 0.114, 0.502, 34.53 | -9.52 | 49.89 |
| `s2_m06_Cs200p0_vac` | A200 | pass | **fail** | 0.129, 0.451, 32.17 | -1.32 | 47.63 |
| `s2_m06_GA200p0_vac` | A200 | fail | pass | 0.009, 0.031, 1.16 | -62.63 | -13.68 |

- **Part (c): each of the seven archived D+V cells that failed check 5 passes it against V′**, as do Sr124, Sr136 and Cl102. Their MACE E_b with V′ rise by 48 to 59 meV.
- **Two siblings now fail.** GA at A164 and Cs at A200 did not turn in the campaign; against the turned V′ they show the mismatch in the opposite direction (FA28 34.5° and 32.2°, gated). A consistent quartet for them needs either the archived unturned V or a new D+V′; neither was asked for.
- The far-site value of Cl at X175 with V′ is −24.7 meV in MACE, against +0.4 meV at X222 and a range of −27.1 to +16.1 meV over the 60 unturned far-site quartets of all hosts; no D+V′ was relaxed for this region, so whether a matched D+V′ would bring it closer to zero is not known.

## 6. The pw.x inputs (part d)

Eleven files in [m06_repair_inputs.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L367): nine `s2x_m06_<site>_Vp.in` and two `s2x_m06_Sr<site>_DVp.in` (`r03_inputs.py`; `repair/out/inputs.json`). Each is the archived input of the corresponding cell with only the rows of `ATOMIC_POSITIONS` replaced by the new relaxed positions (the stored geometry, 1e-8 Å) in the archived row format. Same species order (asserted), same cell, same settings, `tot_charge = 1.0` in all eleven, 232 atoms.

**Table 6.**

| file | archived input it derives from | sha256 | changed lines | of which outside ATOMIC_POSITIONS | free atoms of the cell |
|---|---|---|---|---|---|
| `s2x_m06_B124_Vp.in` | `s2_m06_VB124.in.gz` | `ac5668b288df8ecdfc1f35c6555c3f057699ea21e5205c64e9be3438eb668a8d` | 69 | 0 | 69 |
| `s2x_m06_B136_Vp.in` | `s2_m06_VB136.in.gz` | `3497ed5bcd3505c5c801723f231d43e13d4ef4743d7a2a20167d11af7256f224` | 69 | 0 | 69 |
| `s2x_m06_X102_Vp.in` | `s2_m06_VX102.in.gz` | `8854c7bea8cb935c512be3cde38dbc8f490a7b22c7f68781f5022a3599197acf` | 59 | 0 | 59 |
| `s2x_m06_X137_Vp.in` | `s2_m06_VX137.in.gz` | `12eb69ac99676d9a1d82961106e8841ebc1fe3376866acb9b8a1654137a29947` | 59 | 0 | 59 |
| `s2x_m06_X138_Vp.in` | `s2_m06_VX138.in.gz` | `dd29c24382b12402a9978a654f655d8c62ae62b27496ebb87571ac9ccac0df76` | 58 | 0 | 58 |
| `s2x_m06_X175_Vp.in` | `s2_m06_VX175.in.gz` | `e306849cf1c6390439a35487e7e660e44241b2f8d287bcb9b895e4eaefe17d76` | 80 | 0 | 80 |
| `s2x_m06_A92_Vp.in` | `s2_m06_VA92.in.gz` | `46f3d61111be44da032115f007b661a348994263cd640058c8de21f9ff20b8f3` | 49 | 0 | 49 |
| `s2x_m06_A164_Vp.in` | `s2_m06_VA164.in.gz` | `7fe31d30e153eb7ba362d8d86d80d28e976dd3aad5db9cce241f8dad94b7b300` | 71 | 0 | 71 |
| `s2x_m06_A200_Vp.in` | `s2_m06_VA200.in.gz` | `4872aa2bc4fb4b91395df42037440492e2da98d9e25436979b1b315797ac0578` | 64 | 0 | 64 |
| `s2x_m06_Sr124_DVp.in` | `s2_m06_Sr124o0_vac.in.gz` | `63ec79828dd8add496d8f69af5c47cde11503f50cbc514970bdff50ddac42a81` | 69 | 0 | 69 |
| `s2x_m06_Sr136_DVp.in` | `s2_m06_Sr136o0_vac.in.gz` | `0b1370bb107d073c5076313f8979e24598bfc9179b66b6cb4cd9e9581f122423` | 69 | 0 | 69 |

- **No line outside `ATOMIC_POSITIONS` differs** from the archived input in any file (asserted in the script). The number of changed lines is at most the number of free atoms; fixed atoms keep their lines.
- **Formatter control.** The same procedure applied to the archived relaxed geometry of each of the eleven cells reproduces the archived input byte for byte (11 of 11).
- Unchanged and therefore to be minded when running: `prefix` (the archived label), `outdir = './tmp'`, `pseudo_dir = '/data/pseudo'` (the node launcher rewrites it).
- **What the single points would give.** V′ at B124 and B136 with the archived host, D and D+V energies: the repaired E_b of form 1 for the two Sr sites (2 single points, the calculation proposed in the diagnosis). The two D+V′ inputs add form 2 (2 more). The other seven V′ inputs give form-1 values for the seven cells that failed check 5 and for Cl102 (7 more).

## Not done

- No DFT calculation; no DFT energy, E_b or Y_h is given or estimated beyond what `M06_DIAGNOSIS.md` already states.
- No D+V′ for the seven regions of part (c); no new cells for the siblings GA164 and Cs200.
- No V′ for the regions whose D+V children did not turn (B76, B172, X125, X126, X222, A128): their quartets are consistent in the unturned state and were left as archived.
- No test with a tighter force criterion, so it is not shown that V′ is fully relaxed along the soft coordinate.
- The control covers one cell (`s2_m06_VB124`), as asked; the dependence on the thread count was not tested on a long relaxation.
- No record files in the campaign's schema were written for the new cells (the results are in `repair/out/repair.json`), and nothing was added to the archive, committed or pushed.

## Files

- [m06_repair_inputs.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L367): the 11 pw.x inputs.
- [m06_repair_geometries_and_results.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L368): `repair/cells/<name>/start.extxyz`, `relaxed.extxyz`, `fire.log` for the nine V′, the two D+V′ and the control; `repair/out/control.json`, `repair.json`, `inputs.json`, `children.json`.
- [m06_repair_scripts.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L369): `r00_lib.py` to `r03_inputs.py` and `d00_lib.py`, as run (the path of the foundation file in `r00_lib.py` is local).
