# S3_PREP: cells and pw.x inputs for the test of charged dopant–defect association in host m02

Date: 2026-11-27. Host: m02 of campaign c3b (FA19Cs1Pb20I60, 233 atoms). **No DFT calculation was run in this task.** Everything below was built with interatomic potentials that do not know the charge of a cell. **Every potential-level energy and E_b in this note is a property of the potential at these geometries, not a result about the material.** The DFT numbers quoted in section 9 were reported by the lead during the task; they were not computed or checked here.

The task was stopped by the lead before all passes had run (section 0). What exists is complete for the project's protocol P6 with MACE-MP-0; the all-free protocol and the ORB protocol were not run.

## 0. Deviations, cells not built, held steps

**Stopped before completion (instruction of the lead, 2026-11-27, after the DFT result of the first tranche):**

1. **Protocol PF (all atoms free) was not run for any cell.** No wall time can be reported for it.
2. **ORB v3 conservative-inf (omat) relaxations were not run for any cell.** Geometry and E_b differences between ORB and MACE-MP-0 are therefore not reported. What exists: the ORB force on the archived MACE-relaxed host (largest atomic force 0.40 eV/Å, one evaluation, float64) and timings (0.35 s per step in float32-high, 1.15 s in float64, 4 threads). Scripts for the ORB protocol are in the scripts archive, untested beyond that.
3. **The continuation to 0.003 eV/Å is incomplete.** Sixteen cells were continued (15285 steps, 4.04 h). One of them, `s3_m02_Ii90`, stopped at the cap of 3000 steps with 0.0074 eV/Å. Nine cells of quartets that are flagged at the end were not continued: `s3_m02_Lai_Ii90`, `s3_m02_Ndi_Ii90`, `s3_m02_Nai_Ii90`, `s3_m02_NaPb124_Ii90`, `s3_m02_SrPb124_Ii90` (stopped before their turn, or flagged only after `s3_m02_Ii90` had been continued), and `s3_m02_V53`, `s3_m02_Nai_V53`, `s3_m02_Lai_V53`, `s3_m02_Ndi_V53` (left out on purpose: that position is invalid, point 8). No second pass was made, so quartets that became flagged only after the first pass were not continued either. Section 5 lists every unmatched FA orientation as it stands.
4. **Nine end points of the site search were not refined** (Na_r02, Ca_n02, La_n02, La_r26, La_r25, La_n07, La_n00, Ca_n06, Na_r09). The ranking beyond the three sites refined for each cation is at the coarse level (0.05 eV/Å, cap 200 steps) and is provisional.

**Departures from the task text:**

5. **"Keep the dopant fixed and move the defect" against "use the archived vacancy cells".** Every archived vacancy cell of m02 has the vacancy at the same iodide, I127; they differ only in the free region. Both instructions cannot hold for an interstitial dopant. Resolution: the interstitial site was chosen with I127 in its first shell, so the near position I127 uses an archived vacancy cell (`s2_m02_VX53`, the region of I127 and I53, the iodide nearest to the site after I127); the other vacancy positions (I53, I90, I175, I222) are new vacancy cells. For the substitutional dopants at the vacancy the dopant moves over the four sites of the archived Sr quartets and the vacancy stays at I127, as instructed.
6. **Free sets of P6.** In c3b the three cells of a quartet share one region. Here each cell frees the atoms within 6 Å of the defects it contains (project's rule: inorganic atoms by distance, molecules whole by their carbon), and a dopant + defect cell frees the union of the free sets of its two parents. Exceptions that free more: cells that use an archived region (the Na_Pb, Bi_Pb vacancy quartets; `s2_m02_VX53`; the dopant-alone cells on Pb124 that also serve the iodide-interstitial quartets).
7. **One interstitial site for all four cations although it is not the lowest for Na and Ca** at potential level (section 2).
8. **A third near vacancy position (I90) was added.** With the vacancy at I53 the cation leaves its site (Na by 2.20 Å, La 1.14 Å, Nd 1.10 Å; Ca 0.49 Å). By the project's validity rule (dopant displacement below 1.0 Å) three of the four I53 pairs are not pairs of a fixed dopant. The I53 cells are kept and labelled; association energies below use the valid near positions only.
9. **Iodide interstitial: the cells were not relaxed with the bare potential.** MACE-MP-0 closes an added iodine onto a lattice iodide (I–I 3.00 to 3.19 Å), the geometry of a neutral or oxidised interstitial, not of I_i(−). The delivered cells were relaxed with the potential plus a one-sided harmonic wall that keeps every I…I contact of the two iodides at about 3.8 Å (section 4). This is a geometric model, declared as such; these cells are provisional.
10. **Search for the iodide interstitial:** three starts per iodide, relaxed to 0.03 eV/Å; the lowest was then relaxed to 0.01 eV/Å.
11. **Nd_i** was built from the La_i geometries (La → Nd, relaxed separately), as allowed. The Nd pseudopotential with 4f in the core could be confirmed only as a generation input, not as a distributed file (section 7).
12. **Which geometry of a cell is delivered.** A cell continued to 0.003 eV/Å is delivered in that geometry, except three dopant-alone cells delivered at 0.01 eV/Å: `s3_m02_Nai` (its continuation left the state its dopant + defect cells were relaxed from: Na moved by 0.73 Å, −27.6 meV), `s3_m02_NaPb124` and `s3_m02_BiPb124` (their vacancy quartets follow the 0.01 eV/Å protocol of the archived Sr quartets). The other geometry of each of the sixteen cells is supplied under `alt/`. Because parents are shared, a quartet can mix a 0.003 eV/Å parent with a 0.01 eV/Å child; the table of section 3 gives E_b both ways.
13. **Step cap** of the 0.003 eV/Å continuation: 3000 (the project's 10000 elsewhere). **Threads:** 4 (campaign: 6).
14. **Pseudopotentials were confirmed from the pslibrary generation inputs and from a table found by web search, not from the files.** The Quantum ESPRESSO pseudopotential site is outside the sandbox allowlist; access was not requested because the inputs do not depend on it.
15. **Prefixes** `s3_m02_...` are not in the project's label grammar, and no record or `meta.json` in the campaign's schema was written for the new cells.
16. **Environment.** `mace316` contained no packages in this workspace; the versions of the c3b records were installed into the workspace overlay (mace-torch 0.3.16, torch 2.14.1, e3nn 0.4.4, ase 3.29.0, numpy 2.5.4). Control: the archived relaxed host gives −1066.66869809 eV here against −1066.66869809 eV in its record (difference 4·10⁻¹¹ eV). `mlipbench2` failed on a duplicate OpenMP runtime; a clean environment `s3orb` (orb-models 0.5.5, torch 2.15.0) was created and used only for the two ORB evaluations of point 2.

**Cells not built:** none of the requested dopant–defect combinations is missing at P6. Not built because not asked: iodide-interstitial quartets for the substitutional dopants on sites other than Pb124.

**Held steps:** one. At about 11:25 the platform held a read-only command that printed the progress lines of the relaxation log ("safety check could not run"). It was not re-issued; the user was asked and approved read-only log checks at about 13:40. The background relaxations ran through. No other step was held.

**Delivered during the task, unchanged in the final archives (byte-identical, checked):** [s3_tranche1_inputs.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L493) (8 inputs), [s3_tranche1b_inputs.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L566) (2), [s3_tranche2_inputs.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L568) (16).

## 1. What was built

- **80 new cells at P6 with MACE-MP-0 medium**, all converged at 0.01 eV/Å (23342 FIRE steps, 5.87 h): 12 dopant-alone cells (Na_i, Ca_i, La_i, Nd_i; Na_Pb and Bi_Pb on Pb124, Pb136, Pb76, Pb172), 12 defect-alone cells (vacancies at I53, I90, I175, I222; iodide interstitials at I49, I90, I175, I222 with the wall, and the same four without it, kept as evidence), 56 dopant + defect cells.
- **14 archived cells** used as partners without change: the host, `s2_m02_VX53`, the four `s2_m02_VB<j>`, the eight Sr cells.
- **80 pw.x inputs** (one per new cell) and 16 alternative-geometry inputs.
- An Ewald script and its tables; a run list.
- Code: the project's `scripts/46_s2_cells.py` at commit e5883d5 (sha256 2e6866d9…b52d, the hash of the c3b records) is imported unchanged; `load_mace`, `read_cell`, `write_cell`, `relax_frozen`, `host_molecules` are called. Regions, cell building and merging are new code (`s3lib.py`, `s04_build.py`), because the project's builders are tied to I127 and to lattice sites.

Convention of the cells: host atom order; a vacancy deletes its iodide; a substitution replaces the element in place; added atoms (interstitial cation, then the extra iodide) are appended. A dopant + defect start is merged from its two relaxed parents without arithmetic on coordinates: an atom free in one parent takes that parent's position; an atom free in both takes the position of the parent whose centre is nearer (molecules whole).

Binding energy: E_b = E[D+X] − E[D] − E[X] + E[host]. Association energy: mean E_b(near) − mean E_b(far).

## 2. Interstitial sites of Na, Ca, La (potential level)

**Search.** Uniform random points in a sphere of 5.5 Å about the relaxed-host position of I127, filtered by minimum distance (H 1.6, C and N 2.2, I 2.5, Pb 2.8, Cs 3.0 Å; 318 of 6000 accepted), then 28 starts by farthest-point selection (seed 20261127). Na: 16 starts. Ca and La: each of the 16 Na end points with the cation exchanged, plus 6 further starts each. Atoms within 6 Å of the start free; FIRE to 0.05 eV/Å, cap 200 steps (at the cap: Na Na_r11, Na_r12; Ca none; La La_n09, La_r22, La_r25, La_r26, La_r27). Three sites were then refined for each cation (region re-centred on the end point, FIRE to 0.01 eV/Å). In total 10500 steps, 2.82 h.

**Site types found** (from the iodides within 3.75 Å for Na and Ca, 3.85 Å for La, and the Pb atoms that hold them):

- **W, window:** the cation sits in the face shared by two A cages, with four iodides of that face at 3.0 to 3.4 Å and a nitrogen of each neighbouring FA at 2.5 to 2.8 Å.
- **B, bridge-capping:** the cation caps a Pb–I–Pb bridge inside one A cage, coordinated by the bridging iodide and iodides of its two octahedra (four for Na, five for Ca, La), with the FA of that cage pushed aside and turned by 29° to 60°.
- **T, triangle** (three iodides of one octahedron face) and **O, other** (irregular): higher in energy.

All 16 Na end points are distinct positions (none within 0.8 Å of another): in this host with disordered FA every instance of a site type is its own minimum. Coarse level, number of end points and lowest energy above the cation's minimum: Na W 7 (0.000 eV), B 3 (0.029), O 6 (0.126); Ca W 13 (0.000), B 8 (0.075), T 1 (0.477); La B 7 (0.000), W 11 (0.168), O 4 (0.139).

**Refined ranking** (the only ranking that is not provisional):

| site | type | to the I127 site (Å) | Na (eV) | Ca (eV) | La (eV) |
|---|---|---|---|---|---|
| 05 | W | 5.4 to 5.6 | 0.000 | 0.000 | 0.277 |
| 10 | W | 2.95 to 3.01 | 0.018 | 0.012 | 0.287 |
| **13** | **B** | **2.92 to 3.17** | **0.029** | **0.082** | **0.000** |

- **No site is the lowest for all three.** Na and Ca prefer a four-coordinate window; La prefers the five-coordinate bridge-capping site by 0.28 eV.
- **Site 13 was chosen for all cations.** It is the lowest site found for La and lies 0.029 eV (Na) and 0.082 eV (Ca) above their lowest; the window sites are not competitive for La. It has I127 in its first shell, so the archived vacancy cells serve. Its iodides: I127, I53, I90, I102, I49. Whether 0.03 to 0.08 eV counts as competitive is a judgement; the spread over all end points is 0.5 eV (Na), 1.0 eV (Ca) and 1.5 eV (La), and the potential is charge-blind.
- **The site carries an FA turn.** FA C28, whose cage the cation enters, is turned against the host by 29° (Na), 35° (Ca), 60° (La), 61° (Nd) in the dopant-alone cells; FA C92 by 2°, 20°, 27°, 28° at 0.01 eV/Å and by 32° to 34° for all four after continuation to 0.003 eV/Å. The 0.01 eV/Å stop is too loose for this site (section 5).
- Refinement lowered the energies by 30 to 95 meV against the coarse values, which is as large as the differences between the best sites; coarse rankings should not be read more finely than that.

Full tables (also as `out/site_search.csv` in the geometries archive):


**Refined (P6 region about the end point, FIRE to 0.01 eV/Å)**

| cation | run | type | dE (eV) | steps | CN(I) | iodides: index:distance (Å) | nearest Pb, N, H (Å) | Cs (Å) | to I127 site (Å) | FA turned > 10° |
|---|---|---|---|---|---|---|---|---|---|---|
| Na | Na_r05 | W | 0.000 | 199 | 4 | 198:3.09 126:3.16 1:3.25 125:3.44 | 4.45, 2.69, 2.77 | 7.69 | 5.60 | C128 19 |
| Na | Na_r10 | W | 0.018 | 367 | 4 | 127:3.08 199:3.09 125:3.30 137:3.45 | 4.47, 2.76, 2.92 | 7.05 | 2.95 | C92 18; C128 14 |
| Na | Na_r13 | B | 0.029 | 168 | 4 | 127:3.11 53:3.23 49:3.40 90:3.47 | 4.14, 2.66, 3.00 | 5.27 | 2.98 | C28 29 |
| Ca | Ca_n05 | W | 0.000 | 327 | 4 | 198:3.08 126:3.09 1:3.15 125:3.20 | 4.57, 2.63, 2.91 | 7.53 | 5.42 | C128 26 |
| Ca | Ca_n10 | W | 0.012 | 290 | 4 | 127:3.07 199:3.08 125:3.16 137:3.20 | 4.66, 2.65, 3.04 | 7.10 | 3.01 | C92 25; C128 14 |
| Ca | Ca_n13 | B | 0.082 | 924 | 5 | 127:3.11 53:3.16 90:3.20 102:3.24 49:3.27 | 4.10, 2.62, 2.99 | 5.61 | 2.92 | C28 34; C92 20 |
| La | La_n13 | B | 0.000 | 871 | 5 | 53:3.20 102:3.22 90:3.22 49:3.25 127:3.27 | 4.32, 2.68, 3.26 | 5.79 | 3.17 | C28 60; C92 27 |
| La | La_n05 | W | 0.277 | 311 | 4 | 198:3.14 126:3.14 1:3.18 125:3.19 | 4.60, 2.65, 3.00 | 7.58 | 5.45 | C128 23 |
| La | La_n10 | W | 0.287 | 272 | 4 | 127:3.12 199:3.13 125:3.16 137:3.21 | 4.73, 2.68, 3.13 | 7.11 | 3.01 | C92 23 |

**Coarse (FIRE to 0.05 eV/Å, cap 200 steps)**

| cation | run | type | dE (eV) | steps | CN(I) | iodides: index:distance (Å) | nearest Pb, N, H (Å) | Cs (Å) | to I127 site (Å) | FA turned > 10° |
|---|---|---|---|---|---|---|---|---|---|---|
| Na | Na_r05 | W | 0.000 | 114 | 4 | 198:3.07 126:3.21 1:3.35 125:3.37 | 4.29, 2.63, 2.64 | 7.84 | 5.65 | – |
| Na | Na_r02 | W | 0.003 | 76 | 4 | 102:3.07 38:3.18 53:3.20 37:3.32 | 4.49, 2.63, 2.87 | 7.14 | 5.90 | – |
| Na | Na_r13 | B | 0.029 | 94 | 4 | 127:3.10 53:3.20 49:3.30 90:3.54 | 4.11, 2.81, 3.02 | 5.11 | 2.97 | C28 19 |
| Na | Na_r10 | W | 0.044 | 67 | 4 | 127:3.02 199:3.10 125:3.24 137:3.70 | 4.25, 2.71, 2.82 | 6.93 | 2.80 | – |
| Na | Na_r09 | W | 0.046 | 116 | 4 | 102:3.05 90:3.09 127:3.19 91:3.56 | 4.35, 2.74, 2.65 | 6.91 | 3.46 | C92 12; C28 11 |
| Na | Na_r07 | W | 0.057 | 64 | 4 | 54:3.11 185:3.18 138:3.20 53:3.21 | 4.44, 2.50, 2.82 | 4.03 | 5.87 | – |
| Na | Na_r06 | W | 0.076 | 69 | 4 | 101:3.09 137:3.12 14:3.21 102:3.71 | 4.26, 2.75, 2.67 | 9.47 | 6.14 | – |
| Na | Na_r15 | W | 0.109 | 65 | 4 | 137:3.11 161:3.16 138:3.18 210:3.55 | 4.37, 2.58, 2.55 | 6.74 | 4.93 | C140 16 |
| Na | Na_r04 | O | 0.126 | 45 | 3 | 125:3.03 90:3.05 89:3.12 | 4.12, 2.69, 2.59 | 9.34 | 5.54 | – |
| Na | Na_r08 | O | 0.141 | 130 | 3 | 53:3.05 49:3.08 51:3.18 | 4.16, 2.58, 2.83 | 4.50 | 4.39 | C28 13 |
| Na | Na_r00 | O | 0.155 | 113 | 3 | 138:3.05 127:3.11 3:3.22 | 3.99, 2.63, 2.98 | 4.96 | 3.14 | C128 26 |
| Na | Na_r03 | O | 0.170 | 164 | 3 | 13:3.03 126:3.03 49:3.08 | 4.23, 2.50, 2.63 | 4.59 | 5.39 | C224 17 |
| Na | Na_r01 | O | 0.184 | 62 | 3 | 90:3.07 49:3.08 26:3.17 | 4.11, 2.54, 2.52 | 6.94 | 5.73 | – |
| Na | Na_r11 | O | 0.219 | 200 (cap) | 3 | 139:2.99 137:3.05 149:3.49 | 4.12, 2.54, 2.91 | 8.32 | 6.55 | C140 36 |
| Na | Na_r12 | B | 0.314 | 200 (cap) | 4 | 1:3.00 126:3.13 3:3.54 198:3.67 | 3.81, 2.47, 2.84 | 6.65 | 5.15 | C128 49 |
| Na | Na_r14 | B | 0.477 | 42 | 4 | 126:2.94 127:3.06 3:3.15 49:3.50 | 3.81, 4.01, 3.54 | 3.55 | 2.92 | – |
| Ca | Ca_n05 | W | 0.000 | 38 | 4 | 198:3.07 126:3.13 1:3.15 125:3.20 | 4.47, 2.61, 2.76 | 7.72 | 5.58 | C128 11 |
| Ca | Ca_n10 | W | 0.028 | 46 | 4 | 127:3.04 199:3.08 125:3.18 137:3.25 | 4.54, 2.66, 2.96 | 6.98 | 2.87 | – |
| Ca | Ca_n06 | W | 0.061 | 85 | 4 | 101:3.07 137:3.10 14:3.17 102:3.20 | 4.65, 2.66, 2.75 | 9.65 | 5.89 | C92 13 |
| Ca | Ca_r20 | W | 0.071 | 179 | 4 | 127:3.05 199:3.07 137:3.19 125:3.22 | 4.60, 2.69, 3.06 | 6.97 | 2.96 | C92 14 |
| Ca | Ca_r21 | B | 0.075 | 118 | 5 | 53:3.16 127:3.20 102:3.27 49:3.29 90:3.31 | 4.21, 2.67, 3.21 | 5.54 | 3.16 | C28 41 |
| Ca | Ca_n13 | B | 0.093 | 53 | 5 | 127:3.09 53:3.14 90:3.23 49:3.26 102:3.34 | 4.14, 2.62, 3.01 | 5.51 | 2.90 | C28 30 |
| Ca | Ca_n02 | W | 0.123 | 84 | 4 | 102:3.04 53:3.09 38:3.13 37:3.17 | 4.66, 2.66, 3.05 | 7.17 | 5.92 | – |
| Ca | Ca_n04 | W | 0.174 | 132 | 4 | 125:3.02 89:3.07 90:3.18 66:3.36 | 4.63, 2.68, 2.81 | 9.79 | 5.89 | C80 22; C92 13 |
| Ca | Ca_n11 | W | 0.194 | 125 | 4 | 137:3.10 149:3.11 211:3.17 139:3.21 | 4.78, 2.61, 3.14 | 9.29 | 7.30 | C140 55 |
| Ca | Ca_n09 | W | 0.211 | 49 | 4 | 102:3.04 90:3.07 127:3.12 91:3.20 | 4.59, 2.59, 2.71 | 7.07 | 3.66 | C92 18; C28 13 |
| Ca | Ca_n00 | B | 0.249 | 93 | 5 | 138:3.07 127:3.17 3:3.24 137:3.27 161:3.30 | 4.11, 2.56, 2.99 | 5.57 | 3.53 | C128 33 |
| Ca | Ca_n07 | W | 0.256 | 32 | 4 | 54:3.06 53:3.09 185:3.10 138:3.12 | 4.56, 2.51, 2.98 | 4.26 | 5.89 | – |
| Ca | Ca_n15 | W | 0.272 | 47 | 4 | 137:3.08 161:3.08 138:3.13 210:3.19 | 4.62, 2.56, 2.67 | 6.94 | 5.09 | C140 22; C128 10 |
| Ca | Ca_n01 | W | 0.331 | 178 | 4 | 90:3.06 26:3.07 49:3.18 25:3.21 | 4.72, 2.55, 2.55 | 7.55 | 6.14 | C28 17; C212 14 |
| Ca | Ca_n08 | W | 0.422 | 79 | 4 | 53:3.06 49:3.09 51:3.18 127:3.25 | 4.51, 2.58, 2.99 | 4.68 | 4.01 | C28 23 |
| Ca | Ca_n03 | W | 0.440 | 138 | 4 | 13:3.02 49:3.04 126:3.13 50:3.29 | 4.58, 2.50, 2.73 | 4.62 | 5.58 | C224 24 |
| Ca | Ca_r17 | B | 0.458 | 155 | 4 | 90:3.00 89:3.07 125:3.16 91:3.27 | 3.98, 2.55, 2.93 | 8.86 | 4.88 | C92 36 |
| Ca | Ca_n12 | B | 0.461 | 78 | 4 | 1:3.05 126:3.10 198:3.13 3:3.29 | 4.06, 2.53, 3.05 | 6.92 | 5.21 | C128 57 |
| Ca | Ca_r16 | B | 0.466 | 175 | 4 | 126:2.99 49:3.08 13:3.17 115:3.22 | 4.05, 2.52, 2.83 | 5.36 | 5.60 | C224 25 |
| Ca | Ca_r18 | T | 0.477 | 82 | 3 | 127:3.01 125:3.05 90:3.06 | 3.66, 2.56, 3.00 | 7.14 | 2.90 | C92 30 |
| Ca | Ca_r19 | B | 0.553 | 86 | 4 | 49:3.03 51:3.04 53:3.13 26:3.35 | 3.86, 2.50, 2.86 | 5.11 | 4.95 | C28 20 |
| Ca | Ca_n14 | B | 0.981 | 73 | 5 | 126:2.93 127:3.08 3:3.10 49:3.13 13:3.36 | 3.95, 4.31, 3.88 | 3.64 | 3.17 | – |
| La | La_n13 | B | 0.000 | 95 | 5 | 53:3.19 49:3.22 90:3.25 102:3.26 127:3.29 | 4.35, 2.66, 3.22 | 5.73 | 3.20 | C28 46 |
| La | La_r26 | B | 0.123 | 200 (cap) | 5 | 53:3.18 127:3.21 90:3.22 49:3.22 102:3.22 | 4.26, 2.63, 3.09 | 5.83 | 3.04 | C28 34 |
| La | La_n07 | O | 0.139 | 178 | 5 | 54:3.20 185:3.21 138:3.28 53:3.29 187:3.39 | 4.37, 2.62, 3.20 | 4.93 | 6.71 | C56 22 |
| La | La_r25 | B | 0.159 | 200 (cap) | 5 | 127:3.22 3:3.22 137:3.24 161:3.27 138:3.27 | 4.33, 2.63, 3.21 | 5.80 | 3.46 | C128 50 |
| La | La_n00 | B | 0.161 | 146 | 5 | 127:3.21 3:3.23 137:3.23 138:3.26 161:3.30 | 4.30, 2.64, 3.24 | 5.78 | 3.43 | C128 54 |
| La | La_n02 | W | 0.168 | 173 | 4 | 53:3.13 38:3.16 102:3.17 37:3.20 | 4.70, 2.69, 3.03 | 7.04 | 5.87 | – |
| La | La_n06 | W | 0.200 | 88 | 4 | 137:3.14 101:3.14 14:3.19 102:3.29 | 4.62, 2.64, 2.91 | 9.50 | 6.16 | C104 22; C92 11 |
| La | La_n05 | W | 0.228 | 43 | 4 | 198:3.12 126:3.18 1:3.19 125:3.20 | 4.49, 2.64, 2.86 | 7.76 | 5.60 | C128 12 |
| La | La_n10 | W | 0.239 | 52 | 4 | 127:3.10 199:3.14 125:3.17 137:3.23 | 4.61, 2.68, 3.09 | 7.00 | 2.88 | – |
| La | La_n12 | B | 0.287 | 108 | 5 | 198:3.18 1:3.23 126:3.27 3:3.28 39:3.37 | 4.44, 2.64, 3.22 | 7.23 | 5.35 | C128 73 |
| La | La_n04 | W | 0.303 | 89 | 4 | 125:3.08 89:3.15 90:3.19 66:3.33 | 4.73, 2.65, 2.86 | 9.86 | 5.99 | C80 24 |
| La | La_n09 | W | 0.305 | 200 (cap) | 4 | 102:3.11 90:3.16 127:3.17 91:3.19 | 4.66, 2.68, 2.88 | 7.32 | 3.74 | C92 47; C28 16 |
| La | La_r27 | B | 0.358 | 200 (cap) | 5 | 138:3.17 137:3.20 127:3.22 161:3.23 3:3.30 | 4.26, 2.62, 3.14 | 5.98 | 3.73 | C128 23 |
| La | La_n11 | W | 0.407 | 93 | 4 | 137:3.14 149:3.18 139:3.20 211:3.23 | 4.89, 2.62, 3.11 | 9.06 | 7.14 | C140 55 |
| La | La_n08 | W | 0.423 | 184 | 4 | 53:3.16 49:3.18 127:3.23 51:3.26 | 4.79, 2.64, 3.19 | 5.23 | 3.78 | C28 49 |
| La | La_n01 | O | 0.504 | 160 | 5 | 90:3.13 26:3.21 49:3.24 115:3.27 25:3.37 | 4.37, 2.61, 2.87 | 7.44 | 5.99 | C28 12 |
| La | La_r24 | W | 0.514 | 142 | 4 | 127:3.12 3:3.15 126:3.19 138:3.23 | 4.76, 2.59, 3.17 | 5.11 | 2.86 | C128 60 |
| La | La_r23 | O | 0.548 | 197 | 5 | 53:3.15 49:3.26 51:3.28 127:3.38 38:3.51 | 4.49, 2.63, 3.22 | 5.36 | 4.30 | C28 37 |
| La | La_n15 | W | 0.616 | 54 | 4 | 137:3.13 161:3.15 138:3.18 210:3.18 | 4.62, 2.56, 2.70 | 6.93 | 5.07 | C140 25 |
| La | La_n03 | O | 0.699 | 141 | 5 | 49:3.12 126:3.19 13:3.20 115:3.35 50:3.42 | 4.34, 2.57, 2.81 | 5.08 | 5.60 | C224 30 |
| La | La_r22 | W | 0.911 | 200 (cap) | 4 | 13:3.10 49:3.12 126:3.16 50:3.19 | 4.73, 2.48, 2.83 | 4.75 | 5.65 | C224 26 |
| La | La_n14 | B | 1.454 | 82 | 5 | 126:2.95 127:3.12 3:3.16 49:3.18 13:3.28 | 4.04, 4.18, 3.84 | 3.72 | 3.16 | C128 10 |

## 3. Cells, distances, charges, potential-level E_b

**One line per dopant + defect cell.** "P6, all 0.01": every cell at 0.01 eV/Å. "P6, as delivered": with the delivered geometry of each cell (point 12 of section 0). PF and ORB were not run. Valid: dopant displaced by less than 1.0 Å against its dopant-alone cell and vacant site not refilled.

| D+X cell | dopant (q) | defect (q) | role | distance (Å) | cell charge | E_b P6, all 0.01 (meV) | E_b P6, as delivered (meV) | E_b PF (meV) | E_b ORB P6 (meV) | dopant shift against D (Å) | largest unmatched FA turn, P6 (°) | valid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `s3_m02_Nai_Ii49` | Na_i (+1) | Ii49 (-1) | near | 3.88 | +0 | -101.9 | -101.9 | – | – | 0.50 | 2.0 (C92) | yes |
| `s3_m02_Nai_Ii90` | Na_i (+1) | Ii90 (-1) | near | 3.71 | +0 | -87.9 | -59.4 | – | – | 0.44 | 33.6 (C80) | yes |
| `s3_m02_Nai_Ii175` | Na_i (+1) | Ii175 (-1) | far | 11.37 | +0 | -15.2 | -6.8 | – | – | 0.04 | 6.3 (C152) | yes |
| `s3_m02_Nai_Ii222` | Na_i (+1) | Ii222 (-1) | far | 10.90 | +0 | -44.6 | -39.7 | – | – | 0.13 | 2.2 (C224) | yes |
| `s3_m02_Cai_Ii49` | Ca_i (+2) | Ii49 (-1) | near | 3.89 | +1 | -187.8 | -179.4 | – | – | 0.32 | 9.6 (C92) | yes |
| `s3_m02_Cai_Ii90` | Ca_i (+2) | Ii90 (-1) | near | 4.18 | +1 | -159.4 | -131.5 | – | – | 0.37 | 27.0 (C80) | yes |
| `s3_m02_Cai_Ii175` | Ca_i (+2) | Ii175 (-1) | far | 11.73 | +1 | -45.0 | -28.2 | – | – | 0.01 | 8.1 (C92) | yes |
| `s3_m02_Cai_Ii222` | Ca_i (+2) | Ii222 (-1) | far | 10.92 | +1 | -58.0 | -44.8 | – | – | 0.02 | 9.1 (C92) | yes |
| `s3_m02_Lai_Ii49` | La_i (+3) | Ii49 (-1) | near | 3.89 | +2 | -255.8 | -251.5 | – | – | 0.33 | 3.5 (C28) | yes |
| `s3_m02_Lai_Ii90` | La_i (+3) | Ii90 (-1) | near | 3.89 | +2 | -237.0 | -204.2 | – | – | 0.38 | 35.1 (C80) | yes |
| `s3_m02_Lai_Ii175` | La_i (+3) | Ii175 (-1) | far | 11.42 | +2 | -49.6 | -36.8 | – | – | 0.01 | 6.1 (C152) | yes |
| `s3_m02_Lai_Ii222` | La_i (+3) | Ii222 (-1) | far | 10.77 | +2 | -47.5 | -38.2 | – | – | 0.02 | 5.6 (C92) | yes |
| `s3_m02_Ndi_Ii49` | Nd_i (+3) | Ii49 (-1) | near | 3.94 | +2 | -285.4 | -280.7 | – | – | 0.37 | 3.8 (C28) | yes |
| `s3_m02_Ndi_Ii90` | Nd_i (+3) | Ii90 (-1) | near | 3.88 | +2 | -285.0 | -251.9 | – | – | 0.38 | 35.2 (C80) | yes |
| `s3_m02_Ndi_Ii175` | Nd_i (+3) | Ii175 (-1) | far | 11.44 | +2 | -58.9 | -45.7 | – | – | 0.03 | 5.5 (C152) | yes |
| `s3_m02_Ndi_Ii222` | Nd_i (+3) | Ii222 (-1) | far | 10.74 | +2 | -52.3 | -42.7 | – | – | 0.04 | 5.0 (C92) | yes |
| `s3_m02_Nai_V127` | Na_i (+1) | V127 (+1) | near | 3.10 | +2 | 194.9 | 194.9 | – | – | 0.16 | 2.6 (C28) | yes |
| `s3_m02_Nai_V53` | Na_i (+1) | V53 (+1) | near | 4.99 | +2 | -51.1 | -51.1 | – | – | 2.20 | 39.7 (C92) | **no** |
| `s3_m02_Nai_V90` | Na_i (+1) | V90 (+1) | near | 3.92 | +2 | 100.1 | 104.5 | – | – | 0.32 | 9.2 (C28) | yes |
| `s3_m02_Nai_V175` | Na_i (+1) | V175 (+1) | far | 10.98 | +2 | 10.9 | 10.9 | – | – | 0.01 | 0.4 (C28) | yes |
| `s3_m02_Nai_V222` | Na_i (+1) | V222 (+1) | far | 11.17 | +2 | 3.4 | 3.4 | – | – | 0.04 | 2.1 (C92) | yes |
| `s3_m02_Cai_V127` | Ca_i (+2) | V127 (+1) | near | 3.40 | +3 | 310.5 | 285.9 | – | – | 0.52 | 33.3 (C28) | yes |
| `s3_m02_Cai_V53` | Ca_i (+2) | V53 (+1) | near | 4.02 | +3 | 360.4 | 368.8 | – | – | 0.48 | 4.7 (C28) | yes |
| `s3_m02_Cai_V90` | Ca_i (+2) | V90 (+1) | near | 3.92 | +3 | 255.6 | 250.9 | – | – | 0.51 | 32.5 (C28) | yes |
| `s3_m02_Cai_V175` | Ca_i (+2) | V175 (+1) | far | 11.28 | +3 | 7.0 | 15.4 | – | – | 0.01 | 7.8 (C92) | yes |
| `s3_m02_Cai_V222` | Ca_i (+2) | V222 (+1) | far | 11.18 | +3 | -8.2 | 0.2 | – | – | 0.01 | 4.8 (C92) | yes |
| `s3_m02_Lai_V127` | La_i (+3) | V127 (+1) | near | 3.53 | +4 | 557.6 | 561.9 | – | – | 0.38 | 7.6 (C92) | yes |
| `s3_m02_Lai_V53` | La_i (+3) | V53 (+1) | near | 4.49 | +4 | 284.0 | 288.3 | – | – | 1.14 | 36.7 (C28) | **no** |
| `s3_m02_Lai_V90` | La_i (+3) | V90 (+1) | near | 3.92 | +4 | 568.2 | 567.2 | – | – | 0.41 | 21.7 (C28) | yes |
| `s3_m02_Lai_V175` | La_i (+3) | V175 (+1) | far | 11.06 | +4 | 25.6 | 29.9 | – | – | 0.00 | 5.2 (C92) | yes |
| `s3_m02_Lai_V222` | La_i (+3) | V222 (+1) | far | 11.02 | +4 | -2.0 | 2.3 | – | – | 0.01 | 3.6 (C92) | yes |
| `s3_m02_Ndi_V127` | Nd_i (+3) | V127 (+1) | near | 3.56 | +4 | 506.0 | 510.7 | – | – | 0.41 | 6.5 (C92) | yes |
| `s3_m02_Ndi_V53` | Nd_i (+3) | V53 (+1) | near | 4.47 | +4 | 294.9 | 299.6 | – | – | 1.10 | 37.6 (C28) | **no** |
| `s3_m02_Ndi_V90` | Nd_i (+3) | V90 (+1) | near | 3.97 | +4 | 524.5 | 522.5 | – | – | 0.44 | 25.9 (C28) | yes |
| `s3_m02_Ndi_V175` | Nd_i (+3) | V175 (+1) | far | 11.04 | +4 | 24.6 | 29.3 | – | – | 0.04 | 4.0 (C92) | yes |
| `s3_m02_Ndi_V222` | Nd_i (+3) | V222 (+1) | far | 11.00 | +4 | -10.3 | -5.6 | – | – | 0.02 | 4.8 (C224) | yes |
| `s3_m02_NaPb124_Ii49` | Na_Pb124 (-1) | Ii49 (-1) | near | 3.53 | -2 | -22.4 | -22.4 | – | – | 0.10 | 0.8 (C212) | yes |
| `s3_m02_NaPb124_Ii90` | Na_Pb124 (-1) | Ii90 (-1) | near | 2.86 | -2 | -255.8 | -227.3 | – | – | 0.72 | 49.1 (C92) | yes |
| `s3_m02_NaPb124_Ii175` | Na_Pb124 (-1) | Ii175 (-1) | far | 11.66 | -2 | -9.9 | -1.4 | – | – | 0.03 | 3.8 (C68) | yes |
| `s3_m02_NaPb124_Ii222` | Na_Pb124 (-1) | Ii222 (-1) | far | 9.91 | -2 | -17.6 | -12.7 | – | – | 0.05 | 2.7 (C128) | yes |
| `s3_m02_BiPb124_Ii49` | Bi_Pb124 (+1) | Ii49 (-1) | near | 3.67 | +0 | -36.0 | -36.0 | – | – | 0.12 | 3.9 (C80) | yes |
| `s3_m02_BiPb124_Ii90` | Bi_Pb124 (+1) | Ii90 (-1) | near | 2.32 | +0 | -255.2 | -232.2 | – | – | 0.83 | 44.2 (C80) | yes |
| `s3_m02_BiPb124_Ii175` | Bi_Pb124 (+1) | Ii175 (-1) | far | 11.75 | +0 | -49.8 | -41.4 | – | – | 0.01 | 4.2 (C152) | yes |
| `s3_m02_BiPb124_Ii222` | Bi_Pb124 (+1) | Ii222 (-1) | far | 9.93 | +0 | -19.9 | -15.0 | – | – | 0.02 | 3.1 (C224) | yes |
| `s3_m02_SrPb124_Ii49` | Sr_Pb124 (+0) | Ii49 (-1) | near | 3.59 | -1 | -18.2 | -18.2 | – | – | 0.05 | 2.5 (C80) | yes |
| `s3_m02_SrPb124_Ii90` | Sr_Pb124 (+0) | Ii90 (-1) | near | 2.79 | -1 | -323.8 | -295.3 | – | – | 0.38 | 36.4 (C80) | yes |
| `s3_m02_SrPb124_Ii175` | Sr_Pb124 (+0) | Ii175 (-1) | far | 11.75 | -1 | -24.3 | -15.8 | – | – | 0.01 | 5.0 (C152) | yes |
| `s3_m02_SrPb124_Ii222` | Sr_Pb124 (+0) | Ii222 (-1) | far | 9.90 | -1 | -14.0 | -9.1 | – | – | 0.02 | 2.4 (C40) | yes |
| `s3_m02_NaPb124_V127` | Na_Pb124 (-1) | V127 (+1) | near | 3.55 | +0 | -98.8 | -98.8 | – | – | 0.28 | 0.7 (C224) | yes |
| `s3_m02_NaPb136_V127` | Na_Pb136 (-1) | V127 (+1) | near | 3.48 | +0 | -122.0 | -122.0 | – | – | 0.28 | 0.7 (C128) | yes |
| `s3_m02_NaPb172_V127` | Na_Pb172 (-1) | V127 (+1) | far | 11.51 | +0 | -20.6 | -20.6 | – | – | 0.00 | 0.5 (C140) | yes |
| `s3_m02_NaPb76_V127` | Na_Pb76 (-1) | V127 (+1) | far | 12.00 | +0 | -17.1 | -17.1 | – | – | 0.01 | 0.3 (C128) | yes |
| `s3_m02_BiPb124_V127` | Bi_Pb124 (+1) | V127 (+1) | near | 3.45 | +2 | 72.9 | 72.9 | – | – | 0.22 | 0.5 (C224) | yes |
| `s3_m02_BiPb136_V127` | Bi_Pb136 (+1) | V127 (+1) | near | 3.42 | +2 | 99.4 | 99.4 | – | – | 0.23 | 1.1 (C140) | yes |
| `s3_m02_BiPb172_V127` | Bi_Pb172 (+1) | V127 (+1) | far | 11.47 | +2 | 21.6 | 21.6 | – | – | 0.01 | 0.5 (C140) | yes |
| `s3_m02_BiPb76_V127` | Bi_Pb76 (+1) | V127 (+1) | far | 12.02 | +2 | 19.4 | 19.4 | – | – | 0.01 | 0.3 (C128) | yes |
| `s2_m02_Sr124p0_vac` | Sr_Pb124 (+0) | V127 (+1) | near | 3.45 | +1 | 204.3 | 204.3 | – | – | 0.20 | 0.6 (C128) | yes |
| `s2_m02_Sr136p0_vac` | Sr_Pb136 (+0) | V127 (+1) | near | 3.38 | +1 | 200.8 | 200.8 | – | – | 0.19 | 0.8 (C128) | yes |
| `s2_m02_Sr172p0_vac` | Sr_Pb172 (+0) | V127 (+1) | far | 11.48 | +1 | 4.6 | 4.6 | – | – | 0.00 | 0.1 (C140) | yes |
| `s2_m02_Sr76p0_vac` | Sr_Pb76 (+0) | V127 (+1) | far | 12.01 | +1 | 4.9 | 4.9 | – | – | 0.01 | 0.1 (C128) | yes |

**Association energies at potential level and the continuum reference** (meV; mean over the valid near pairs minus mean over the far pairs; continuum: section 6):

| dopant | defect | q_D q_X | pairs near, far | P6, all 0.01 | P6, as delivered | PF | ORB P6 | continuum, ε = 5 | ε = 10 | ε = 25 | ε = 50 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Na_i | V_I | +1 | 2, 2 | 140.3 | 142.5 | – | – | 464.9 | 232.4 | 92.9 | 46.6 |
| Na_i | I_i | -1 | 2, 2 | -65.0 | -57.4 | – | – | -395.6 | -197.8 | -79.2 | -39.5 |
| Ca_i | V_I | +2 | 3, 2 | 309.4 | 294.1 | – | – | 803.4 | 401.7 | 160.6 | 80.4 |
| Ca_i | I_i | -2 | 2, 2 | -122.1 | -119.0 | – | – | -706.4 | -353.2 | -141.2 | -70.6 |
| La_i | V_I | +3 | 2, 2 | 551.1 | 548.4 | – | – | 1228.3 | 614.1 | 245.6 | 122.8 |
| La_i | I_i | -3 | 2, 2 | -197.9 | -190.3 | – | – | -1128.9 | -564.5 | -225.8 | -113.0 |
| Nd_i | V_I | +3 | 2, 2 | 508.1 | 504.8 | – | – | 1202.2 | 601.1 | 240.5 | 120.2 |
| Nd_i | I_i | -3 | 2, 2 | -229.6 | -222.1 | – | – | -1119.2 | -559.6 | -223.8 | -112.0 |
| Na_Pb | V_I | -1 | 2, 2 | -91.5 | -91.5 | – | – | -462.9 | -231.4 | -92.6 | -46.3 |
| Bi_Pb | V_I | +1 | 2, 2 | 65.7 | 65.7 | – | – | 482.6 | 241.4 | 96.5 | 48.3 |
| Sr_Pb | V_I | +0 | 2, 2 | 197.8 | 197.8 | – | – | 0.0 | 0.0 | 0.0 | 0.0 |
| Na_Pb124 | I_i | +1 | 2, 2 | -125.3 | -117.8 | – | – | 537.6 | 268.8 | 107.5 | 53.8 |
| Bi_Pb124 | I_i | -1 | 2, 2 | -110.8 | -105.9 | – | – | -638.0 | -319.0 | -127.6 | -63.8 |
| Sr_Pb124 | I_i | +0 | 2, 2 | -151.9 | -144.3 | – | – | 0.0 | 0.0 | 0.0 | 0.0 |

- The potential gives Na < Ca < La ≈ Nd for the vacancy and the same order of magnitude, reversed in sign, for the iodide interstitial. It does so without knowing any charge: removing an iodide from the cation's shell, or adding one to it, costs or gains more for the higher-valent cation. An ordering Na < Ca < La therefore cannot by itself show that charge decides.
- For the substitutional dopants the potential gives Na_Pb −92, Bi_Pb +66, Sr_Pb +198 meV against the vacancy. The archived DFT value for Sr at the same four sites is +155.0 meV.
- Far pairs with the iodide interstitial are not zero at potential level: −10 to −59 meV at 9.9 to 11.8 Å with every cell at 0.01 eV/Å, −1 to −46 meV as delivered (14 pairs). Far pairs with the vacancy scatter about zero (−21 to +30 meV, 14 pairs, 11.0 to 12.0 Å). The wall energy is not the cause (2 to 4 meV per cell, about equal in X and D+X). Part of it is incomplete relaxation of the interstitial-alone cells (they gained 5 to 28 meV in the continuation); the rest was not explained.
- The choice of the archived vacancy cell for I127 matters little: over the 13 first-shell regions of m02 the vacancy-alone energy spans 11.5 meV in MACE and 10.2 meV in the archived DFT; `s2_m02_VX53` is the lowest of them in both.

**All cells with their energies:**

| cell | kind | cell charge | atoms | free atoms (P6) | steps | E_MACE P6 (eV) | steps PF | E_MACE PF (eV) | steps ORB | E_ORB (eV) |
|---|---|---|---|---|---|---|---|---|---|---|
| `s2_m02_Sr124p0_novac` (archived) | D | +0 | 233 | 63 | 62 | -1068.00798 | – | – | – | – |
| `s2_m02_Sr124p0_vac` (archived) | DX | +1 | 232 | 62 | 65 | -1065.52831 | – | – | – | – |
| `s2_m02_Sr136p0_novac` (archived) | D | +0 | 233 | 71 | 64 | -1067.97868 | – | – | – | – |
| `s2_m02_Sr136p0_vac` (archived) | DX | +1 | 232 | 70 | 77 | -1065.50424 | – | – | – | – |
| `s2_m02_Sr172p0_novac` (archived) | D | +0 | 233 | 109 | 33 | -1067.98302 | – | – | – | – |
| `s2_m02_Sr172p0_vac` (archived) | DX | +1 | 232 | 108 | 31 | -1065.69634 | – | – | – | – |
| `s2_m02_Sr76p0_novac` (archived) | D | +0 | 233 | 109 | 31 | -1067.96932 | – | – | – | – |
| `s2_m02_Sr76p0_vac` (archived) | DX | +1 | 232 | 108 | 31 | -1065.68164 | – | – | – | – |
| `s2_m02_VB124` (archived) | X | +1 | 232 | 62 | 100 | -1064.39329 | – | – | – | – |
| `s2_m02_VB136` (archived) | X | +1 | 232 | 70 | 110 | -1064.39507 | – | – | – | – |
| `s2_m02_VB172` (archived) | X | +1 | 232 | 108 | 107 | -1064.38657 | – | – | – | – |
| `s2_m02_VB76` (archived) | X | +1 | 232 | 108 | 97 | -1064.38589 | – | – | – | – |
| `s2_m02_VX53` (archived) | X | +1 | 232 | 59 | 119 | -1064.39567 | – | – | – | – |
| `s2_m02_host` (archived) | host | +0 | 233 | 233 | 2446 | -1066.66870 | – | – | – | – |
| `s3_m02_BiPb124` | D | +1 | 233 | 63 | 53 + 174 | -1066.34085 | – | – | – | – |
| `s3_m02_BiPb124_Ii175` | DX | +0 | 234 | 108 | 151 | -1067.58543 | – | – | – | – |
| `s3_m02_BiPb124_Ii222` | DX | +0 | 234 | 99 | 60 | -1067.59655 | – | – | – | – |
| `s3_m02_BiPb124_Ii49` | DX | +0 | 234 | 69 | 205 | -1067.56942 | – | – | – | – |
| `s3_m02_BiPb124_Ii90` | DX | +0 | 234 | 69 | 1204 + 542 | -1067.66686 | – | – | – | – |
| `s3_m02_BiPb124_V127` | DX | +2 | 232 | 62 | 64 | -1063.99252 | – | – | – | – |
| `s3_m02_BiPb136` | D | +1 | 233 | 71 | 50 | -1066.37355 | – | – | – | – |
| `s3_m02_BiPb136_V127` | DX | +2 | 232 | 70 | 80 | -1064.00054 | – | – | – | – |
| `s3_m02_BiPb172` | D | +1 | 233 | 109 | 46 | -1066.35212 | – | – | – | – |
| `s3_m02_BiPb172_V127` | DX | +2 | 232 | 108 | 74 | -1064.04841 | – | – | – | – |
| `s3_m02_BiPb76` | D | +1 | 233 | 109 | 47 | -1066.35754 | – | – | – | – |
| `s3_m02_BiPb76_V127` | DX | +2 | 232 | 108 | 61 | -1064.05533 | – | – | – | – |
| `s3_m02_Cai` | D | +2 | 234 | 31 | 924 + 761 | -1072.61164 | – | – | – | – |
| `s3_m02_Cai_Ii175` | DX | +1 | 235 | 75 | 188 | -1073.84302 | – | – | – | – |
| `s3_m02_Cai_Ii222` | DX | +1 | 235 | 75 | 379 | -1073.89713 | – | – | – | – |
| `s3_m02_Cai_Ii49` | DX | +1 | 235 | 52 | 123 | -1073.98362 | – | – | – | – |
| `s3_m02_Cai_Ii90` | DX | +1 | 235 | 54 | 847 + 598 | -1073.83696 | – | – | – | – |
| `s3_m02_Cai_V127` | DX | +3 | 233 | 63 | 351 + 1655 | -1070.05266 | – | – | – | – |
| `s3_m02_Cai_V175` | DX | +3 | 233 | 73 | 215 | -1070.31762 | – | – | – | – |
| `s3_m02_Cai_V222` | DX | +3 | 233 | 74 | 299 | -1070.31832 | – | – | – | – |
| `s3_m02_Cai_V53` | DX | +3 | 233 | 50 | 361 | -1069.91869 | – | – | – | – |
| `s3_m02_Cai_V90` | DX | +3 | 233 | 52 | 1017 + 1637 | -1070.04825 | – | – | – | – |
| `s3_m02_Ii175` | X | -1 | 234 | 45 | 443 + 728 | -1067.87190 | – | – | – | – |
| `s3_m02_Ii222` | X | -1 | 234 | 44 | 659 + 378 | -1067.90941 | – | – | – | – |
| `s3_m02_Ii49` | X | -1 | 234 | 38 | 72 | -1067.86125 | – | – | – | – |
| `s3_m02_Ii90` | X | -1 | 234 | 44 | 90 + 3000 | -1067.76248 | – | – | – | – |
| `s3_m02_Iu175` | X | -1 | 234 | 45 | 215 | -1067.86062 | – | – | – | – |
| `s3_m02_Iu222` | X | -1 | 234 | 44 | 879 | -1067.95803 | – | – | – | – |
| `s3_m02_Iu49` | X | -1 | 234 | 38 | 144 | -1067.90886 | – | – | – | – |
| `s3_m02_Iu90` | X | -1 | 234 | 44 | 124 | -1067.81688 | – | – | – | – |
| `s3_m02_Lai` | D | +3 | 234 | 33 | 871 + 484 | -1076.31254 | – | – | – | – |
| `s3_m02_Lai_Ii175` | DX | +2 | 235 | 77 | 65 | -1077.55258 | – | – | – | – |
| `s3_m02_Lai_Ii222` | DX | +2 | 235 | 77 | 135 | -1077.59149 | – | – | – | – |
| `s3_m02_Lai_Ii49` | DX | +2 | 235 | 54 | 154 | -1077.75659 | – | – | – | – |
| `s3_m02_Lai_Ii90` | DX | +2 | 235 | 56 | 375 | -1077.61052 | – | – | – | – |
| `s3_m02_Lai_V127` | DX | +4 | 233 | 65 | 1054 | -1073.47759 | – | – | – | – |
| `s3_m02_Lai_V175` | DX | +4 | 233 | 75 | 80 | -1074.00400 | – | – | – | – |
| `s3_m02_Lai_V222` | DX | +4 | 233 | 76 | 149 | -1074.01711 | – | – | – | – |
| `s3_m02_Lai_V53` | DX | +4 | 233 | 52 | 658 | -1073.70009 | – | – | – | – |
| `s3_m02_Lai_V90` | DX | +4 | 233 | 54 | 880 + 475 | -1073.43295 | – | – | – | – |
| `s3_m02_NaPb124` | D | -1 | 233 | 63 | 65 + 404 | -1065.12390 | – | – | – | – |
| `s3_m02_NaPb124_Ii175` | DX | -2 | 234 | 108 | 144 | -1066.32851 | – | – | – | – |
| `s3_m02_NaPb124_Ii222` | DX | -2 | 234 | 99 | 134 | -1066.37735 | – | – | – | – |
| `s3_m02_NaPb124_Ii49` | DX | -2 | 234 | 69 | 84 | -1066.33881 | – | – | – | – |
| `s3_m02_NaPb124_Ii90` | DX | -2 | 234 | 69 | 1750 | -1066.44499 | – | – | – | – |
| `s3_m02_NaPb124_V127` | DX | +0 | 232 | 62 | 75 | -1062.94726 | – | – | – | – |
| `s3_m02_NaPb136` | D | -1 | 233 | 71 | 69 | -1065.13232 | – | – | – | – |
| `s3_m02_NaPb136_V127` | DX | +0 | 232 | 70 | 63 | -1062.98067 | – | – | – | – |
| `s3_m02_NaPb172` | D | -1 | 233 | 109 | 57 | -1065.11751 | – | – | – | – |
| `s3_m02_NaPb172_V127` | DX | +0 | 232 | 108 | 62 | -1062.85597 | – | – | – | – |
| `s3_m02_NaPb76` | D | -1 | 233 | 109 | 69 | -1065.13061 | – | – | – | – |
| `s3_m02_NaPb76_V127` | DX | +0 | 232 | 108 | 67 | -1062.86492 | – | – | – | – |
| `s3_m02_Nai` | D | +1 | 234 | 31 | 168 + 2478 | -1070.06432 | – | – | – | – |
| `s3_m02_Nai_Ii175` | DX | +0 | 235 | 75 | 102 | -1071.27432 | – | – | – | – |
| `s3_m02_Nai_Ii222` | DX | +0 | 235 | 75 | 218 | -1071.34477 | – | – | – | – |
| `s3_m02_Nai_Ii49` | DX | +0 | 235 | 52 | 185 | -1071.35882 | – | – | – | – |
| `s3_m02_Nai_Ii90` | DX | +0 | 235 | 54 | 299 | -1071.21754 | – | – | – | – |
| `s3_m02_Nai_V127` | DX | +2 | 233 | 63 | 153 | -1067.59640 | – | – | – | – |
| `s3_m02_Nai_V175` | DX | +2 | 233 | 73 | 29 | -1067.77482 | – | – | – | – |
| `s3_m02_Nai_V222` | DX | +2 | 233 | 74 | 111 | -1067.76778 | – | – | – | – |
| `s3_m02_Nai_V53` | DX | +2 | 233 | 50 | 1288 | -1067.79123 | – | – | – | – |
| `s3_m02_Nai_V90` | DX | +2 | 233 | 52 | 155 | -1067.64738 | – | – | – | – |
| `s3_m02_Ndi` | D | +3 | 234 | 33 | 50 + 470 | -1075.84982 | – | – | – | – |
| `s3_m02_Ndi_Ii175` | DX | +2 | 235 | 77 | 77 | -1077.09872 | – | – | – | – |
| `s3_m02_Ndi_Ii222` | DX | +2 | 235 | 77 | 65 | -1077.13320 | – | – | – | – |
| `s3_m02_Ndi_Ii49` | DX | +2 | 235 | 54 | 117 | -1077.32303 | – | – | – | – |
| `s3_m02_Ndi_Ii90` | DX | +2 | 235 | 56 | 71 | -1077.19547 | – | – | – | – |
| `s3_m02_Ndi_V127` | DX | +4 | 233 | 65 | 57 | -1073.06605 | – | – | – | – |
| `s3_m02_Ndi_V175` | DX | +4 | 233 | 75 | 51 | -1073.54189 | – | – | – | – |
| `s3_m02_Ndi_V222` | DX | +4 | 233 | 76 | 163 | -1073.56232 | – | – | – | – |
| `s3_m02_Ndi_V53` | DX | +4 | 233 | 52 | 167 | -1073.22602 | – | – | – | – |
| `s3_m02_Ndi_V90` | DX | +4 | 233 | 54 | 96 + 806 | -1073.01492 | – | – | – | – |
| `s3_m02_SrPb124_Ii175` | DX | -1 | 234 | 108 | 106 | -1069.22699 | – | – | – | – |
| `s3_m02_SrPb124_Ii222` | DX | -1 | 234 | 99 | 105 | -1069.25781 | – | – | – | – |
| `s3_m02_SrPb124_Ii49` | DX | -1 | 234 | 69 | 147 | -1069.21873 | – | – | – | – |
| `s3_m02_SrPb124_Ii90` | DX | -1 | 234 | 69 | 1270 | -1069.39710 | – | – | – | – |
| `s3_m02_V175` | X | +1 | 232 | 43 | 636 | -1064.39010 | – | – | – | – |
| `s3_m02_V222` | X | +1 | 232 | 43 | 615 | -1064.37558 | – | – | – | – |
| `s3_m02_V53` | X | +1 | 232 | 36 | 91 | -1064.34454 | – | – | – | – |
| `s3_m02_V90` | X | +1 | 232 | 44 | 265 + 695 | -1064.35626 | – | – | – | – |

## 4. The iodide interstitial: what the potential does, and what was delivered instead

- **Asked:** the split configuration in which an extra iodide shares a lattice iodide site between two Pb. Starts: the lattice iodide and the added one at ±1.9 Å from the midpoint of the Pb–Pb bridge, perpendicular to the Pb–Pb axis, at the three angles about that axis with the largest clearance from the neighbours (scan in steps of 10°, at least 30° apart).
- **Bare MACE-MP-0 closes the pair.** All twelve starts (four iodides, three starts) ended with I–I between 2.89 and 3.16 Å at 0.03 eV/Å; the lowest start of each iodide, relaxed to 0.01 eV/Å, has 3.13, 3.00, 3.11, 3.19 Å (I49, I90, I175, I222). Web-search result snippets (the articles themselves were not opened, so these values are unverified here) give no I–I bond for the iodide I_i(−): 3.928 Å in MAPbI3, against 3.291 Å for the neutral interstitial, in the snippet of a result whose address is pubs.rsc.org/sc/article/10/43/10079 ("Unravelling the effects of oxidation state of interstitial iodine …"), and 3.83 Å in CsPbI3 in the snippet of a preprint titled "Accumulation of deep traps at grain boundaries in halide perovskites". The potential, fitted to neutral cells, treats the added atom as iodine, not as iodide. These four cells are kept as `s3_m02_Iu<k>` (evidence; inputs in tranche T8, not part of any quartet).
- **Holding only the pair apart is not enough.** With the pair fixed at 3.90 Å (ASE FixBondLength; three runs at I175, `cells/P6search_fixbond`) the added iodine moved to 3.33 Å from a third iodide in the lowest run.
- **Delivered: potential + wall.** A one-sided harmonic wall between each of the two iodides and every other iodine atom, E = ½ k (d0 − d)² for d < d0, d0 = 3.85 Å, k = 5 eV/Å² (`s3lib.WallCalc`; its forces were checked against finite differences). It is applied in every cell that contains the interstitial, alone or with a dopant. Result: in all 32 cells with the interstitial the shortest I…I contact of the two iodides is 3.81 to 3.83 Å; the wall energy is 0.7 to 7.1 meV per cell and is not included in the potential-level energies.

| iodide | unconstrained MACE (cell `Iu`): I–I (Å) | E (eV) | with wall (cell `Ii`): I…I contacts of the two iodides below 4.2 Å (Å) | E_MACE (eV) | E_wall (meV) | E_MACE(wall) − E(unconstrained) (meV) | ORB with wall: E_wall (meV) |
|---|---|---|---|---|---|---|---|
| I49 | 3.13 | -1067.90886 | 3.82 3.83 3.84; 3.82 3.85 4.01 | -1067.86125 | 3.1 | 47.6 | – |
| I90 | 3.00 | -1067.81688 | 3.81 3.83 3.84 4.16; 3.81 3.84 4.04 | -1067.76248 | 4.3 | 54.4 | – |
| I175 | 3.11 | -1067.86062 | 3.82 4.02 4.20; 3.82 3.83 3.85 | -1067.87190 | 2.2 | -11.3 | – |
| I222 | 3.19 | -1067.95803 | 3.81 3.92 3.99; 3.81 3.85 3.97 | -1067.90941 | 3.7 | 48.6 | – |

- The wall cells lie 48 to 54 meV above the closed-pair cells at I49, I90, I222 and 11 meV below at I175 (after continuation of the wall cells at I90, I175, I222).
- **These geometries are a model, not a relaxation.** Each of the two iodides rests against the wall, with one to three other iodides at 3.81 to 3.85 Å: the potential would bond them if allowed. A DFT single point at tot_charge −1 on such a cell tests the model geometry as much as the physics. The iodide-interstitial inputs (tranche T6) should be read as starting points for a DFT relaxation.
- The dopant + interstitial cells with Na_i (tot_charge 0) and Bi_Pb (0) are neutral cells, the only ones in which a charge-blind potential could in principle be in the right charge state; the wall was applied there as well, for uniformity.

## 5. FA orientation: continuation to 0.003 eV/Å and every unmatched turn

**Measure.** Rotation of the C–N–N skeleton of each FA against the relaxed host (Kabsch, invariant under exchange of the two nitrogens, as in the m06 work), for every FA whose carbon is within 6 Å of the dopant centre or of the defect centre, in D, X and D+X. The unmatched part is the rotation of D+X that is not the product of the rotations of its two parents; a quartet is flagged above 10°. Per cell, the largest rotation against the host within 6 Å and beyond is in [s3_cells.csv](s3_cells.csv); per FA and quartet in `out/fa_P6.csv` and `out/fa_P6_uniform.csv` of the geometries archive.

**Continuation of flagged cells** (same free set, FIRE from the 0.01 eV/Å result to 0.003 eV/Å, cap 3000 steps):

| cell | steps to 0.01 | E at 0.01 (eV) | further steps to 0.003 | converged | E at 0.003 (eV) | gain (meV) | largest displacement in the continuation (Å) |
|---|---|---|---|---|---|---|---|
| `s3_m02_BiPb124` | 53 | -1066.34085 | 174 | yes | -1066.34281 | -2.0 | 0.06 |
| `s3_m02_BiPb124_Ii90` | 1204 | -1067.66138 | 542 | yes | -1067.66686 | -5.5 | 0.26 |
| `s3_m02_Cai` | 924 | -1072.60327 | 761 | yes | -1072.61164 | -8.4 | 0.38 |
| `s3_m02_Cai_Ii90` | 847 | -1073.82796 | 598 | yes | -1073.83696 | -9.0 | 0.25 |
| `s3_m02_Cai_V127` | 351 | -1070.01973 | 1655 | yes | -1070.05266 | -32.9 | 1.07 |
| `s3_m02_Cai_V90` | 1017 | -1070.03083 | 1637 | yes | -1070.04825 | -17.4 | 0.58 |
| `s3_m02_Ii175` | 443 | -1067.86345 | 728 | yes | -1067.87190 | -8.5 | 0.26 |
| `s3_m02_Ii222` | 659 | -1067.90453 | 378 | yes | -1067.90941 | -4.9 | 0.16 |
| `s3_m02_Ii90` | 90 | -1067.73402 | 3000 | no (cap) | -1067.76248 | -28.5 | 1.04 |
| `s3_m02_Lai` | 871 | -1076.30821 | 484 | yes | -1076.31254 | -4.3 | 0.20 |
| `s3_m02_Lai_V90` | 880 | -1073.42311 | 475 | yes | -1073.43295 | -9.8 | 0.22 |
| `s3_m02_NaPb124` | 65 | -1065.12390 | 404 | yes | -1065.12807 | -4.2 | 0.12 |
| `s3_m02_Nai` | 168 | -1070.06432 | 2478 | yes | -1070.09188 | -27.6 | 1.05 |
| `s3_m02_Ndi` | 50 | -1075.84511 | 470 | yes | -1075.84982 | -4.7 | 0.18 |
| `s3_m02_Ndi_V90` | 96 | -1073.00376 | 806 | yes | -1073.01492 | -11.2 | 0.30 |
| `s3_m02_V90` | 265 | -1064.35182 | 695 | yes | -1064.35626 | -4.4 | 0.26 |

- The 0.01 eV/Å stop leaves 2 to 33 meV in these cells, and in two of them a different state: `s3_m02_Nai` (Na moved by 0.73 Å, FA C92 turned from 2° to 32°) and `s3_m02_Ii90` (FA C92 turned; not converged at the cap). Sixteen continuations took 15285 steps, against 23342 for all eighty cells at 0.01 eV/Å.
- **Tightening did not remove the unmatched turns of the vacancy quartets; it enlarged them:** `Cai_V127` 29.9° → 33.3°, `Cai_V90` 21.5° → 32.5°, `Lai_V90` 13.6° → 21.7°, `Ndi_V90` 14.8° → 25.9° (FA C28, the molecule that shares the cage with the cation, 2.4 to 2.7 Å from it). These are therefore not stops on a slope before a turn. The FA next to the cation takes a different orientation when an iodide of the cation's shell is removed; at potential level it cannot be told whether that is the pair's own relaxation or a second basin of the dopant-alone cell.
- All seven Ii90 quartets are unmatched as delivered (27° to 49°, FA C92). The interstitial-alone cell changed the orientation of FA C92 in its continuation (not converged at the cap); two of its seven dopant + interstitial cells were continued and five were not. None of these quartets should be read as matched.

**Every unmatched turn above 10°, as delivered:**

| quartet (D+X cell) | FA (carbon) | to dopant (Å) | to defect (Å) | rotation against host: D (°) | X (°) | D+X (°) | unmatched (°) |
|---|---|---|---|---|---|---|---|
| `s3_m02_BiPb124_Ii90` | C80 | 5.8 | 4.55 | 0.28 | 32.31 | 13.03 | 44.19 |
| `s3_m02_BiPb124_Ii90` | C92 | 5.56 | 4.45 | 0.4 | 7.25 | 44.62 | 37.67 |
| `s3_m02_Cai_Ii90` | C80 | 8.44 | 4.55 | 0.0 | 32.31 | 20.92 | 27.01 |
| `s3_m02_Cai_Ii90` | C92 | 5.17 | 4.45 | 31.8 | 7.25 | 21.18 | 17.89 |
| `s3_m02_Cai_Ii90` | C212 | 7.03 | 4.91 | 0.0 | 11.91 | 20.12 | 10.81 |
| `s3_m02_Cai_V127` | C28 | 2.66 | 5.54 | 34.68 | 0.36 | 61.72 | 33.32 |
| `s3_m02_Cai_V90` | C28 | 2.66 | 3.99 | 34.68 | 10.04 | 59.72 | 32.46 |
| `s3_m02_Lai_Ii90` | C80 | 8.61 | 4.55 | 0.0 | 32.31 | 10.89 | 35.06 |
| `s3_m02_Lai_Ii90` | C92 | 5.35 | 4.45 | 33.75 | 7.25 | 21.38 | 20.14 |
| `s3_m02_Lai_V53` | C28 | 2.39 | 4.76 | 61.47 | 0.53 | 78.05 | 36.69 |
| `s3_m02_Lai_V90` | C28 | 2.39 | 3.99 | 61.47 | 10.04 | 64.75 | 21.74 |
| `s3_m02_NaPb124_Ii90` | C92 | 5.56 | 4.45 | 0.11 | 7.25 | 55.7 | 49.07 |
| `s3_m02_NaPb124_Ii90` | C80 | 5.8 | 4.55 | 0.46 | 32.31 | 3.77 | 34.23 |
| `s3_m02_NaPb124_Ii90` | C212 | 5.77 | 4.91 | 0.35 | 11.91 | 3.53 | 12.17 |
| `s3_m02_NaPb124_Ii90` | C28 | 5.75 | 4.58 | 0.07 | 10.68 | 5.29 | 10.85 |
| `s3_m02_Nai_Ii90` | C80 | 8.59 | 4.55 | 0.0 | 32.31 | 6.22 | 33.59 |
| `s3_m02_Nai_Ii90` | C28 | 2.64 | 4.58 | 29.22 | 10.68 | 31.08 | 11.14 |
| `s3_m02_Nai_V53` | C92 | 5.54 | 7.69 | 2.22 | 0.0 | 41.87 | 39.7 |
| `s3_m02_Nai_V53` | C28 | 2.64 | 4.76 | 29.22 | 0.53 | 24.74 | 29.1 |
| `s3_m02_Ndi_Ii90` | C80 | 8.61 | 4.55 | 0.0 | 32.31 | 11.38 | 35.24 |
| `s3_m02_Ndi_Ii90` | C92 | 5.35 | 4.45 | 33.85 | 7.25 | 22.66 | 18.91 |
| `s3_m02_Ndi_V53` | C28 | 2.39 | 4.76 | 62.95 | 0.53 | 81.28 | 37.59 |
| `s3_m02_Ndi_V53` | C92 | 5.35 | 7.69 | 33.85 | 0.0 | 42.97 | 10.37 |
| `s3_m02_Ndi_V90` | C28 | 2.39 | 3.99 | 62.95 | 10.04 | 70.95 | 25.87 |
| `s3_m02_SrPb124_Ii90` | C80 | 5.8 | 4.55 | 0.36 | 32.31 | 4.57 | 36.36 |
| `s3_m02_SrPb124_Ii90` | C92 | 5.56 | 4.45 | 0.45 | 7.25 | 36.14 | 28.96 |

**The same with every cell at 0.01 eV/Å:**

| quartet (D+X cell) | FA (carbon) | to dopant (Å) | to defect (Å) | rotation against host: D (°) | X (°) | D+X (°) | unmatched (°) |
|---|---|---|---|---|---|---|---|
| `s3_m02_BiPb124_Ii90` | C92 | 5.56 | 4.45 | 0.4 | 7.24 | 36.97 | 30.35 |
| `s3_m02_BiPb124_Ii90` | C80 | 5.8 | 4.55 | 0.28 | 3.87 | 11.49 | 10.9 |
| `s3_m02_Cai_Ii90` | C80 | 8.44 | 4.55 | 0.0 | 3.87 | 16.72 | 13.15 |
| `s3_m02_Cai_V127` | C28 | 2.66 | 5.54 | 34.38 | 0.36 | 57.85 | 29.89 |
| `s3_m02_Cai_V127` | C92 | 5.17 | 4.84 | 19.61 | 0.28 | 5.36 | 15.12 |
| `s3_m02_Cai_V90` | C28 | 2.66 | 3.99 | 34.38 | 6.28 | 52.47 | 21.52 |
| `s3_m02_Lai_Ii90` | C92 | 5.35 | 4.45 | 26.83 | 7.24 | 21.38 | 12.24 |
| `s3_m02_Lai_V53` | C28 | 2.39 | 4.76 | 60.45 | 0.53 | 78.05 | 36.98 |
| `s3_m02_Lai_V53` | C92 | 5.35 | 7.69 | 26.83 | 0.0 | 41.92 | 15.9 |
| `s3_m02_Lai_V90` | C28 | 2.39 | 3.99 | 60.45 | 6.28 | 62.33 | 13.61 |
| `s3_m02_NaPb124_Ii90` | C92 | 5.56 | 4.45 | 0.11 | 7.24 | 55.7 | 49.09 |
| `s3_m02_NaPb124_Ii90` | C212 | 5.77 | 4.91 | 0.35 | 12.86 | 3.53 | 14.56 |
| `s3_m02_Nai_V53` | C92 | 5.54 | 7.69 | 2.22 | 0.0 | 41.87 | 39.7 |
| `s3_m02_Nai_V53` | C28 | 2.64 | 4.76 | 29.22 | 0.53 | 24.74 | 29.1 |
| `s3_m02_Ndi_Ii90` | C92 | 5.35 | 4.45 | 28.06 | 7.24 | 22.66 | 12.11 |
| `s3_m02_Ndi_V53` | C28 | 2.39 | 4.76 | 60.83 | 0.53 | 81.28 | 38.85 |
| `s3_m02_Ndi_V53` | C92 | 5.35 | 7.69 | 28.06 | 0.0 | 42.97 | 15.72 |
| `s3_m02_Ndi_V90` | C28 | 2.39 | 3.99 | 60.83 | 6.28 | 63.86 | 14.75 |
| `s3_m02_SrPb124_Ii90` | C92 | 5.56 | 4.45 | 0.45 | 7.24 | 36.14 | 29.54 |
| `s3_m02_SrPb124_Ii90` | C212 | 5.77 | 4.91 | 0.47 | 12.86 | 2.7 | 11.24 |

New vacancy positions carry the known turn: in `s3_m02_V175` FA C200, next to the removed iodide, turned by 26° (636 steps), and `s3_m02_V222` needed 615 steps; the far dopant + vacancy cells inherit those states (largest unmatched turn 7.8°; far cells with the interstitial: 9.1°).

## 6. Electrostatic reference (Ewald)

**Script** `s05_ewald.py`. Point charges q_D and q_X in the periodic cell, each cell neutralised by a uniform background, in a medium of isotropic dielectric constant ε. With the same construction as E_b,

E_int = E[q_D, q_X] − E[q_D] − E[q_X] = q_D q_X ψ(r_X − r_D) / ε,

where ψ is the periodic potential of a unit point charge with its background (Ewald sum, average zero); the self terms cancel. Positions: the dopant in the relaxed D+X cell; the vacancy at the relaxed-host position of the removed iodide; the iodide interstitial at the midpoint of its pair. Checks in the script: Madelung constant of a point charge in a cubic cell −2.837297 (reference −2.837297); ψ in the triclinic cell independent of the Ewald parameter to 10⁻⁸ Å⁻¹; Madelung constant of rock salt in its primitive cell 1.747565 (reference 1.747565).

**Per pair** (non-zero charges only):

| D+X cell | q_D, q_X | role | valid | r (Å, minimum image) | ψ(r) (1/Å) | 1/r (1/Å) | periodic E_int (meV): ε = 5 | 10 | 25 | 50 | isolated pair q_D q_X/(ε r) (meV): ε = 5 | 10 | 25 | 50 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `s3_m02_BiPb124_Ii175` | +1, -1 | far | yes | 11.753 | -0.035171 | 0.085085 | 101.3 | 50.6 | 20.3 | 10.1 | -245.0 | -122.5 | -49.0 | -24.5 |
| `s3_m02_BiPb124_Ii222` | +1, -1 | far | yes | 9.929 | -0.02453 | 0.100719 | 70.6 | 35.3 | 14.1 | 7.1 | -290.1 | -145.0 | -58.0 | -29.0 |
| `s3_m02_BiPb124_Ii49` | +1, -1 | near | yes | 3.668 | 0.114355 | 0.272643 | -329.3 | -164.7 | -65.9 | -32.9 | -785.2 | -392.6 | -157.0 | -78.5 |
| `s3_m02_BiPb124_Ii90` | +1, -1 | near | yes | 2.323 | 0.269053 | 0.430396 | -774.9 | -387.4 | -155.0 | -77.5 | -1239.5 | -619.8 | -247.9 | -124.0 |
| `s3_m02_BiPb124_V127` | +1, +1 | near | yes | 3.447 | 0.131164 | 0.290084 | 377.7 | 188.9 | 75.5 | 37.8 | 835.4 | 417.7 | 167.1 | 83.5 |
| `s3_m02_BiPb136_V127` | +1, +1 | near | yes | 3.415 | 0.133806 | 0.292789 | 385.4 | 192.7 | 77.1 | 38.5 | 843.2 | 421.6 | 168.6 | 84.3 |
| `s3_m02_BiPb172_V127` | +1, +1 | far | yes | 11.472 | -0.034925 | 0.087165 | -100.6 | -50.3 | -20.1 | -10.1 | 251.0 | 125.5 | 50.2 | 25.1 |
| `s3_m02_BiPb76_V127` | +1, +1 | far | yes | 12.023 | -0.035285 | 0.083176 | -101.6 | -50.8 | -20.3 | -10.2 | 239.5 | 119.8 | 47.9 | 24.0 |
| `s3_m02_Cai_Ii175` | +2, -1 | far | yes | 11.733 | -0.036154 | 0.085232 | 208.2 | 104.1 | 41.6 | 20.8 | -490.9 | -245.5 | -98.2 | -49.1 |
| `s3_m02_Cai_Ii222` | +2, -1 | far | yes | 10.918 | -0.027358 | 0.091592 | 157.6 | 78.8 | 31.5 | 15.8 | -527.6 | -263.8 | -105.5 | -52.8 |
| `s3_m02_Cai_Ii49` | +2, -1 | near | yes | 3.891 | 0.099431 | 0.256972 | -572.7 | -286.4 | -114.5 | -57.3 | -1480.1 | -740.1 | -296.0 | -148.0 |
| `s3_m02_Cai_Ii90` | +2, -1 | near | yes | 4.185 | 0.082331 | 0.238974 | -474.2 | -237.1 | -94.8 | -47.4 | -1376.5 | -688.2 | -275.3 | -137.6 |
| `s3_m02_Cai_V127` | +2, +1 | near | yes | 3.403 | 0.134846 | 0.293891 | 776.7 | 388.3 | 155.3 | 77.7 | 1692.8 | 846.4 | 338.6 | 169.3 |
| `s3_m02_Cai_V175` | +2, +1 | far | yes | 11.275 | -0.035186 | 0.088689 | -202.7 | -101.3 | -40.5 | -20.3 | 510.8 | 255.4 | 102.2 | 51.1 |
| `s3_m02_Cai_V222` | +2, +1 | far | yes | 11.183 | -0.027527 | 0.089425 | -158.6 | -79.3 | -31.7 | -15.9 | 515.1 | 257.5 | 103.0 | 51.5 |
| `s3_m02_Cai_V53` | +2, +1 | near | yes | 4.02 | 0.091621 | 0.248764 | 527.7 | 263.9 | 105.5 | 52.8 | 1432.8 | 716.4 | 286.6 | 143.3 |
| `s3_m02_Cai_V90` | +2, +1 | near | yes | 3.916 | 0.097899 | 0.255389 | 563.9 | 281.9 | 112.8 | 56.4 | 1471.0 | 735.5 | 294.2 | 147.1 |
| `s3_m02_Lai_Ii175` | +3, -1 | far | yes | 11.419 | -0.035396 | 0.087574 | 305.8 | 152.9 | 61.2 | 30.6 | -756.6 | -378.3 | -151.3 | -75.7 |
| `s3_m02_Lai_Ii222` | +3, -1 | far | yes | 10.773 | -0.027146 | 0.092824 | 234.5 | 117.3 | 46.9 | 23.5 | -802.0 | -401.0 | -160.4 | -80.2 |
| `s3_m02_Lai_Ii49` | +3, -1 | near | yes | 3.894 | 0.099264 | 0.256822 | -857.6 | -428.8 | -171.5 | -85.8 | -2218.9 | -1109.4 | -443.8 | -221.9 |
| `s3_m02_Lai_Ii90` | +3, -1 | near | yes | 3.89 | 0.099533 | 0.257066 | -859.9 | -430.0 | -172.0 | -86.0 | -2221.0 | -1110.5 | -444.2 | -222.1 |
| `s3_m02_Lai_V127` | +3, +1 | near | yes | 3.528 | 0.124728 | 0.283446 | 1077.6 | 538.8 | 215.5 | 107.8 | 2448.9 | 1224.5 | 489.8 | 244.9 |
| `s3_m02_Lai_V175` | +3, +1 | far | yes | 11.058 | -0.034492 | 0.090434 | -298.0 | -149.0 | -59.6 | -29.8 | 781.3 | 390.7 | 156.3 | 78.1 |
| `s3_m02_Lai_V222` | +3, +1 | far | yes | 11.021 | -0.027349 | 0.090734 | -236.3 | -118.1 | -47.3 | -23.6 | 783.9 | 392.0 | 156.8 | 78.4 |
| `s3_m02_Lai_V53` | +3, +1 | near | no | 4.489 | 0.067151 | 0.222781 | 580.2 | 290.1 | 116.0 | 58.0 | 1924.8 | 962.4 | 385.0 | 192.5 |
| `s3_m02_Lai_V90` | +3, +1 | near | yes | 3.918 | 0.097768 | 0.25526 | 844.7 | 422.3 | 168.9 | 84.5 | 2205.4 | 1102.7 | 441.1 | 220.5 |
| `s3_m02_NaPb124_Ii175` | -1, -1 | far | yes | 11.66 | -0.035028 | 0.085766 | -100.9 | -50.4 | -20.2 | -10.1 | 247.0 | 123.5 | 49.4 | 24.7 |
| `s3_m02_NaPb124_Ii222` | -1, -1 | far | yes | 9.908 | -0.024354 | 0.10093 | -70.1 | -35.1 | -14.0 | -7.0 | 290.7 | 145.3 | 58.1 | 29.1 |
| `s3_m02_NaPb124_Ii49` | -1, -1 | near | yes | 3.534 | 0.124294 | 0.282956 | 358.0 | 179.0 | 71.6 | 35.8 | 814.9 | 407.4 | 163.0 | 81.5 |
| `s3_m02_NaPb124_Ii90` | -1, -1 | near | yes | 2.858 | 0.189627 | 0.349932 | 546.1 | 273.1 | 109.2 | 54.6 | 1007.8 | 503.9 | 201.6 | 100.8 |
| `s3_m02_NaPb124_V127` | -1, +1 | near | yes | 3.552 | 0.122863 | 0.281511 | -353.8 | -176.9 | -70.8 | -35.4 | -810.7 | -405.4 | -162.1 | -81.1 |
| `s3_m02_NaPb136_V127` | -1, +1 | near | yes | 3.482 | 0.128411 | 0.287223 | -369.8 | -184.9 | -74.0 | -37.0 | -827.2 | -413.6 | -165.4 | -82.7 |
| `s3_m02_NaPb172_V127` | -1, +1 | far | yes | 11.511 | -0.035024 | 0.086877 | 100.9 | 50.4 | 20.2 | 10.1 | -250.2 | -125.1 | -50.0 | -25.0 |
| `s3_m02_NaPb76_V127` | -1, +1 | far | yes | 12.001 | -0.035185 | 0.083329 | 101.3 | 50.7 | 20.3 | 10.1 | -240.0 | -120.0 | -48.0 | -24.0 |
| `s3_m02_Nai_Ii175` | +1, -1 | far | yes | 11.371 | -0.035555 | 0.087941 | 102.4 | 51.2 | 20.5 | 10.2 | -253.3 | -126.6 | -50.7 | -25.3 |
| `s3_m02_Nai_Ii222` | +1, -1 | far | yes | 10.896 | -0.027388 | 0.09178 | 78.9 | 39.4 | 15.8 | 7.9 | -264.3 | -132.2 | -52.9 | -26.4 |
| `s3_m02_Nai_Ii49` | +1, -1 | near | yes | 3.88 | 0.100166 | 0.257733 | -288.5 | -144.2 | -57.7 | -28.8 | -742.3 | -371.1 | -148.5 | -74.2 |
| `s3_m02_Nai_Ii90` | +1, -1 | near | yes | 3.708 | 0.111616 | 0.269651 | -321.4 | -160.7 | -64.3 | -32.1 | -776.6 | -388.3 | -155.3 | -77.7 |
| `s3_m02_Nai_V127` | +1, +1 | near | yes | 3.096 | 0.163189 | 0.322983 | 470.0 | 235.0 | 94.0 | 47.0 | 930.2 | 465.1 | 186.0 | 93.0 |
| `s3_m02_Nai_V175` | +1, +1 | far | yes | 10.978 | -0.03456 | 0.091093 | -99.5 | -49.8 | -19.9 | -10.0 | 262.3 | 131.2 | 52.5 | 26.2 |
| `s3_m02_Nai_V222` | +1, +1 | far | yes | 11.166 | -0.027662 | 0.089557 | -79.7 | -39.8 | -15.9 | -8.0 | 257.9 | 129.0 | 51.6 | 25.8 |
| `s3_m02_Nai_V53` | +1, +1 | near | no | 4.991 | 0.046688 | 0.200354 | 134.5 | 67.2 | 26.9 | 13.4 | 577.0 | 288.5 | 115.4 | 57.7 |
| `s3_m02_Nai_V90` | +1, +1 | near | yes | 3.923 | 0.097434 | 0.25488 | 280.6 | 140.3 | 56.1 | 28.1 | 734.0 | 367.0 | 146.8 | 73.4 |
| `s3_m02_Ndi_Ii175` | +3, -1 | far | yes | 11.438 | -0.035416 | 0.087429 | 306.0 | 153.0 | 61.2 | 30.6 | -755.4 | -377.7 | -151.1 | -75.5 |
| `s3_m02_Ndi_Ii222` | +3, -1 | far | yes | 10.744 | -0.027094 | 0.093076 | 234.1 | 117.0 | 46.8 | 23.4 | -804.2 | -402.1 | -160.8 | -80.4 |
| `s3_m02_Ndi_Ii49` | +3, -1 | near | yes | 3.938 | 0.096487 | 0.253919 | -833.6 | -416.8 | -166.7 | -83.4 | -2193.8 | -1096.9 | -438.8 | -219.4 |
| `s3_m02_Ndi_Ii90` | +3, -1 | near | yes | 3.881 | 0.100091 | 0.257651 | -864.8 | -432.4 | -173.0 | -86.5 | -2226.1 | -1113.0 | -445.2 | -222.6 |
| `s3_m02_Ndi_V127` | +3, +1 | near | yes | 3.563 | 0.122023 | 0.280647 | 1054.3 | 527.1 | 210.9 | 105.4 | 2424.7 | 1212.4 | 484.9 | 242.5 |
| `s3_m02_Ndi_V175` | +3, +1 | far | yes | 11.045 | -0.034422 | 0.090537 | -297.4 | -148.7 | -59.5 | -29.7 | 782.2 | 391.1 | 156.4 | 78.2 |
| `s3_m02_Ndi_V222` | +3, +1 | far | yes | 11.001 | -0.027315 | 0.090898 | -236.0 | -118.0 | -47.2 | -23.6 | 785.3 | 392.7 | 157.1 | 78.5 |
| `s3_m02_Ndi_V53` | +3, +1 | near | no | 4.469 | 0.068072 | 0.223775 | 588.1 | 294.1 | 117.6 | 58.8 | 1933.4 | 966.7 | 386.7 | 193.3 |
| `s3_m02_Ndi_V90` | +3, +1 | near | yes | 3.97 | 0.094536 | 0.251872 | 816.8 | 408.4 | 163.4 | 81.7 | 2176.1 | 1088.1 | 435.2 | 217.6 |

**Near minus far, and its finite-size part** (isolated near pair q_D q_X/(ε r) minus the periodic near-minus-far; valid pairs):

| dopant | defect | q_D q_X | r near (Å) | r far (Å) | periodic near − far (meV): ε = 5 | 10 | 25 | 50 | isolated near pair (meV): ε = 5 | 10 | 25 | 50 | finite-size part (meV): ε = 5 | 10 | 25 | 50 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bi_Pb | V_I | +1 | 3.45 3.42 | 11.47 12.02 | 482.6 | 241.4 | 96.5 | 48.3 | 839.3 | 419.6 | 167.8 | 83.9 | 356.6 | 178.3 | 71.4 | 35.6 |
| Bi_Pb124 | I_i | -1 | 3.67 2.32 | 11.75 9.93 | -638.0 | -319.0 | -127.6 | -63.8 | -1012.4 | -506.2 | -202.4 | -101.2 | -374.3 | -187.2 | -74.8 | -37.4 |
| Ca_i | I_i | -2 | 3.89 4.18 | 11.73 10.92 | -706.4 | -353.2 | -141.2 | -70.6 | -1428.3 | -714.2 | -285.6 | -142.8 | -721.9 | -361.0 | -144.4 | -72.2 |
| Ca_i | V_I | +2 | 3.40 4.02 3.92 | 11.28 11.18 | 803.4 | 401.7 | 160.6 | 80.4 | 1532.2 | 766.1 | 306.5 | 153.2 | 728.8 | 364.4 | 145.8 | 72.8 |
| La_i | I_i | -3 | 3.89 3.89 | 11.42 10.77 | -1128.9 | -564.5 | -225.8 | -113.0 | -2220.0 | -1110.0 | -444.0 | -222.0 | -1091.0 | -545.4 | -218.2 | -109.0 |
| La_i | V_I | +3 | 3.53 3.92 | 11.06 11.02 | 1228.3 | 614.1 | 245.6 | 122.8 | 2327.2 | 1163.6 | 465.4 | 232.7 | 1098.9 | 549.5 | 219.8 | 109.8 |
| Na_Pb | V_I | -1 | 3.55 3.48 | 11.51 12.00 | -462.9 | -231.4 | -92.6 | -46.3 | -819.0 | -409.5 | -163.8 | -81.9 | -356.1 | -178.0 | -71.1 | -35.6 |
| Na_Pb124 | I_i | +1 | 3.53 2.86 | 11.66 9.91 | 537.6 | 268.8 | 107.5 | 53.8 | 911.4 | 455.6 | 182.3 | 91.2 | 373.8 | 186.8 | 74.8 | 37.4 |
| Na_i | I_i | -1 | 3.88 3.71 | 11.37 10.90 | -395.6 | -197.8 | -79.2 | -39.5 | -759.4 | -379.7 | -151.9 | -76.0 | -363.8 | -182.0 | -72.8 | -36.4 |
| Na_i | V_I | +1 | 3.10 3.92 | 10.98 11.17 | 464.9 | 232.4 | 92.9 | 46.6 | 832.1 | 416.0 | 166.4 | 83.2 | 367.2 | 183.6 | 73.5 | 36.7 |
| Nd_i | I_i | -3 | 3.94 3.88 | 11.44 10.74 | -1119.2 | -559.6 | -223.8 | -112.0 | -2210.0 | -1105.0 | -442.0 | -221.0 | -1090.7 | -545.4 | -218.2 | -109.0 |
| Nd_i | V_I | +3 | 3.56 3.97 | 11.04 11.00 | 1202.2 | 601.1 | 240.5 | 120.2 | 2300.4 | 1150.2 | 460.0 | 230.0 | 1098.1 | 549.2 | 219.5 | 109.8 |

- In this cell the periodic near-minus-far is 50 to 63 % of the isolated-pair value: the far pair at 10 to 12 Å still interacts, and the images add. The finite-size part scales as 1/ε like the interaction itself.
- **Which ε applies to the single points.** The geometries come from potentials that do not respond to charge, so the lattice has not polarised around the charges. The single points are screened mainly electronically, and ε = 5 is the relevant column; ε = 25 to 50 would apply to pairs relaxed in DFT.

## 7. pw.x inputs and pseudopotentials

- **Template:** the archived input of the m02 host (`raw/s2_m02_host.in.gz`). Everything before ATOMIC_SPECIES, K_POINTS and CELL_PARAMETERS are copied byte for byte; changed are `prefix` (the cell name), `tot_charge`, `ntyp`, `nat`, the species rows (order of first appearance, as archived) and the position rows (archived format, 10 decimals).
- **Control:** the writer applied to five archived cells (`s2_m02_host`, `VB124`, `Sr124o0_novac`, `Sr124o0_vac`, `Sr76o0_vac`) reproduces their archived inputs byte for byte.
- **tot_charge** is the sum of the formal charges (for example La_i + V_I: +4; Na_Pb + I_i: −2). **Every cell has an even number of valence electrons** and is expected to be closed-shell at its tot_charge (the donor electrons of Na_i, Ca_i, La_i, Nd_i and Bi_Pb removed, the acceptor level of Na_Pb and the interstitial iodide filled); `nspin = 1` and the gaussian smearing of the archive are kept.
- `pseudo_dir = '/data/pseudo'` and `outdir = './tmp'` are the archived values. Each input has its own prefix.

**Pseudopotentials** (scalar-relativistic PBE, rrkjus, pslibrary 1.0.0; valence from the generation inputs of the pslibrary repository, github.com/dalcorso/pslibrary at commit 835dd64):

| element | file | generation input | valence, electrons | 4f | confirmed as a distributed file? |
|---|---|---|---|---|---|
| Na | `Na.pbe-spn-rrkjus_psl.1.0.0.UPF` | `us_ps_high.job` | 2s2 2p6 3s1, 9 | – | listed (PBE, scalar-relativistic) in a table of the pslibrary 1.0.0 ultrasoft set (SCM, scm.com/scm-uploads/doc/QuantumEspresso/_static/table_qe_pp.html, web search); file not downloaded |
| Ca | `Ca.pbe-spn-rrkjus_psl.1.0.0.UPF` | `us_ps_high.job` | 3s2 3p6 4s2, 10 | – | **yes**: in the archive's `upf_check.json` (z_valence 10, sha256 60745cd1…) |
| La | `La.pbe-spfn-rrkjus_psl.1.0.0.UPF` | `us_ps_high.job` | 5s2 5p6 5d1 6s1.5 6p0.5, 11 | **in the valence, empty** (two unoccupied 4f projector channels; La has no 4f electron) | named as a file from the Quantum ESPRESSO database in several papers and tutorials (web search); file not downloaded |
| Nd | `Nd.pbe-spdn-rrkjus_psl.1.0.0.UPF` | `us_ps_low.job` | 5s2 5p6 5d1 6s1.5 6p0.5, 11 | **in the core** (4f3 in the configuration, no 4f channel) | **not confirmed**: only the generation input was found. The file of the same family for Ce is in use on the Quantum ESPRESSO mailing list; the web table lists only `Nd.pbe-spdfn-…` (4f in the valence, 4d too) |
| Bi | `Bi.pbe-dn-rrkjus_psl.1.0.0.UPF` | `us_ps_high.job` | 5d10 6s2 6p3, 15 | – | listed in the same table as Na; file not downloaded |

- The other La file of the library, `La.pbe-spdfn-…`, also has 4d in the valence (21 electrons); it was not used.
- **Nd:** because an f-in-core generation input exists, Nd inputs were prepared (tranche T4). If the node cannot obtain that file, do not substitute the f-in-valence file: it changes the electron count and makes the cell open-shell (4f3).
- **z_valence of Na, La, Nd, Bi was taken from the generation inputs, not from UPF headers.** Compare pw.x's "number of electrons" with the table of inputs below before trusting a run. In the first tranche the counts were as predicted (reported by the lead).
- **Cut-offs.** The inputs keep 50/400 Ry, as instructed. The web table cited above lists suggested values of 66/323 Ry for this Na file and 45/455 Ry for this Bi file.

**All inputs** (sha256 also in `SHA256SUMS` of the inputs archive; `alt/` = the other geometry of a cell that has both):

| input | tranche | nat | ntyp | tot_charge | valence electrons | closed shell expected | geometry | sha256 |
|---|---|---|---|---|---|---|---|---|
| `s3_m02_Cai_V127.in` | T1 | 233 | 7 | +3 | 1070 | yes | P6 0.003 eV/A | `3ed81c65d33795e20cb324b55d1d52d49e232abd4749cfac473c95b456f88cf1` |
| `s3_m02_Cai_V175.in` | T1 | 233 | 7 | +3 | 1070 | yes | P6 0.01 eV/A | `33aa464b19e819bac9e9b89bb756cbcaeaed93ce2019b177ad006661c31a9e90` |
| `s3_m02_Lai_V127.in` | T1 | 233 | 7 | +4 | 1070 | yes | P6 0.01 eV/A | `ebd26855af163915069985a21bc30caff4fd3affd64351326161b6024f03299a` |
| `s3_m02_Lai_V175.in` | T1 | 233 | 7 | +4 | 1070 | yes | P6 0.01 eV/A | `8951d84790c4893b4de6155686e032864ed870a8d397700dee567f65f5a88bb6` |
| `s3_m02_Nai_V127.in` | T1 | 233 | 7 | +2 | 1070 | yes | P6 0.01 eV/A | `2c18e992af33c8cc985c2f10dcb8201280b65793ede3a094c42850edf5921ccc` |
| `s3_m02_Nai_V175.in` | T1 | 233 | 7 | +2 | 1070 | yes | P6 0.01 eV/A | `7ff93804b601ab939d5e84877d32072cecfac123443c6e9af5ddabada72a2c93` |
| `s3_m02_V175.in` | T1 | 232 | 6 | +1 | 1062 | yes | P6 0.01 eV/A | `1ea4a11a3bd741826cae6318c5fa8258bac19b988418c764ccc83f36cc9b90c3` |
| `s3_m02_Cai.in` | T1b | 234 | 7 | +2 | 1078 | yes | P6 0.003 eV/A | `8beee3f1116ed5b647cd8f9af5e4538e754dac862dcbc22d1f648f7565ee5777` |
| `s3_m02_Lai.in` | T1b | 234 | 7 | +3 | 1078 | yes | P6 0.003 eV/A | `17f3aca8dfe463b1aa908c47f214c0c5ec7645fab4dbe3c82816599e4d8e5238` |
| `s3_m02_Nai.in` | T1b | 234 | 7 | +1 | 1078 | yes | P6 0.01 eV/A | `e19b05f01b0cc385066a7b5b111fe9721376f4c4ccf0998792f97d5795f0ac94` |
| `s3_m02_BiPb124.in` | T2 | 233 | 7 | +1 | 1070 | yes | P6 0.01 eV/A | `801449f64142e85b103b81b1f787a9638f27f6da7aecd15a83f1097a555b6500` |
| `s3_m02_BiPb124_V127.in` | T2 | 232 | 7 | +2 | 1062 | yes | P6 0.01 eV/A | `98b1945259e860fe31a2f8a1b8d6427940a4dc1066a743a096650386448d7955` |
| `s3_m02_BiPb76.in` | T2 | 233 | 7 | +1 | 1070 | yes | P6 0.01 eV/A | `c2bc00ace086d1d1da36cc32de8bd4d443fed6755f030f47fb7f5487a83b2c33` |
| `s3_m02_BiPb76_V127.in` | T2 | 232 | 7 | +2 | 1062 | yes | P6 0.01 eV/A | `337333c2ec7976978a18c574acfc67892fe5cd717f93b74b3ced4c2bb8764e1c` |
| `s3_m02_NaPb124.in` | T2 | 233 | 7 | -1 | 1066 | yes | P6 0.01 eV/A | `77c7bdda40ce2b1914907a56979a504f344a3dcb9e519d10d4ec41f0976879c6` |
| `s3_m02_NaPb124_V127.in` | T2 | 232 | 7 | +0 | 1058 | yes | P6 0.01 eV/A | `ae02bd793deae2051062aa57a95f980688eb83590261eb7eacbad9067f0def0d` |
| `s3_m02_NaPb76.in` | T2 | 233 | 7 | -1 | 1066 | yes | P6 0.01 eV/A | `9357f4d6a173e5b7d17cbdc98cbaad415ceabc9be5302083290ac2d3265c7fe6` |
| `s3_m02_NaPb76_V127.in` | T2 | 232 | 7 | +0 | 1058 | yes | P6 0.01 eV/A | `05f0582ffcd109f0c85f060809a27a40181b89ccfd163ee8985ed67d54c8b6cf` |
| `s3_m02_Cai_V222.in` | T3 | 233 | 7 | +3 | 1070 | yes | P6 0.01 eV/A | `5ca5f524d9c35d167ad13abf699141e693a8fb59bc56c842cede1082920db4ed` |
| `s3_m02_Cai_V90.in` | T3 | 233 | 7 | +3 | 1070 | yes | P6 0.003 eV/A | `a0b3d07c069d5a1d4efc14165ae93167fe7758dde2c9d632db5c3fd4035cd64b` |
| `s3_m02_Lai_V222.in` | T3 | 233 | 7 | +4 | 1070 | yes | P6 0.01 eV/A | `d8bbeed0f246f931a9bb0096313da05d664412df3bc14463c99098778bc84763` |
| `s3_m02_Lai_V90.in` | T3 | 233 | 7 | +4 | 1070 | yes | P6 0.003 eV/A | `41fe541503646e39b6f88e95ebc909ef9c0ce627d6dc8f249c3e86f25d83991e` |
| `s3_m02_Nai_V222.in` | T3 | 233 | 7 | +2 | 1070 | yes | P6 0.01 eV/A | `a79ccd3d676fe3febb71a7966fa7c7337011e8126313bd8cbdb0318159c776a8` |
| `s3_m02_Nai_V90.in` | T3 | 233 | 7 | +2 | 1070 | yes | P6 0.01 eV/A | `5a5d43c965c40f279532077694b23a16dc6994d9aa976c172d3ed36644f7022d` |
| `s3_m02_V222.in` | T3 | 232 | 6 | +1 | 1062 | yes | P6 0.01 eV/A | `ddd9999258ab07254117104689364c3fc94abd44dbe802abd6b5a0d7cf17c1ad` |
| `s3_m02_V90.in` | T3 | 232 | 6 | +1 | 1062 | yes | P6 0.003 eV/A | `7e82e36b75159174c6d2e71d899efb34435636a51c89625c8f6efe3e96613e0e` |
| `s3_m02_Ndi.in` | T4 | 234 | 7 | +3 | 1078 | yes | P6 0.003 eV/A | `064ddfe06e214422b850abd81e68babd2c0c7f009a722cc4b0439706310b607a` |
| `s3_m02_Ndi_V127.in` | T4 | 233 | 7 | +4 | 1070 | yes | P6 0.01 eV/A | `cb102a5b17e906acd404dd7ecf1d447baaa5aacedc97b535dfbe21917c4e2e60` |
| `s3_m02_Ndi_V175.in` | T4 | 233 | 7 | +4 | 1070 | yes | P6 0.01 eV/A | `5e3c713789e2d8e548aca28db5235ff0e4531dfbae7b516aac76b7ca86b4c379` |
| `s3_m02_Ndi_V222.in` | T4 | 233 | 7 | +4 | 1070 | yes | P6 0.01 eV/A | `5bb8ff01871160b557cf7872b4ede9d32ccce43c9e333d727e305a40f688ea8d` |
| `s3_m02_Ndi_V90.in` | T4 | 233 | 7 | +4 | 1070 | yes | P6 0.003 eV/A | `c0548ae4a9d70d785d7f4713fb56139189b05540015a553793e9a5bd4ddb3095` |
| `s3_m02_BiPb136.in` | T5 | 233 | 7 | +1 | 1070 | yes | P6 0.01 eV/A | `f5c9c67369a1bfe6ab5dcaae6d0d117a230d86bf3c33b4a48a88660e1fccf440` |
| `s3_m02_BiPb136_V127.in` | T5 | 232 | 7 | +2 | 1062 | yes | P6 0.01 eV/A | `eda83c4f86a1b1b40097bdf60ec33103f33bd0ed733aca0dc34cb6c49b6ef21a` |
| `s3_m02_BiPb172.in` | T5 | 233 | 7 | +1 | 1070 | yes | P6 0.01 eV/A | `2e535c10370d272ade166c13d574dece92c0cdaa093822f3b76b062d43ca9ea6` |
| `s3_m02_BiPb172_V127.in` | T5 | 232 | 7 | +2 | 1062 | yes | P6 0.01 eV/A | `04582a7a3e3e0d829c72668d405f9352b65358a76d6104ea6797a4503e10cbe2` |
| `s3_m02_NaPb136.in` | T5 | 233 | 7 | -1 | 1066 | yes | P6 0.01 eV/A | `80178b8563b861ac51e15880eee327b439ed03e0252b300a7731339613cf5625` |
| `s3_m02_NaPb136_V127.in` | T5 | 232 | 7 | +0 | 1058 | yes | P6 0.01 eV/A | `25332139bfedd9c15f3e918cc46991eaab698b5a76e782e001c0f4c5ef4e9519` |
| `s3_m02_NaPb172.in` | T5 | 233 | 7 | -1 | 1066 | yes | P6 0.01 eV/A | `890e9575a9933eab7fde50c60df61b4bcd9bba2902f06e197b3e5eaad9093724` |
| `s3_m02_NaPb172_V127.in` | T5 | 232 | 7 | +0 | 1058 | yes | P6 0.01 eV/A | `71484e761ec6f31b898fb6915c563a455cf095ec9db58da408134118e0d3f596` |
| `s3_m02_BiPb124_Ii175.in` | T6 | 234 | 7 | +0 | 1078 | yes | P6 0.01 eV/A | `2eb8beb97e550c3cb263cb63a71e99f40e7981e2621f97862fb0655598930392` |
| `s3_m02_BiPb124_Ii222.in` | T6 | 234 | 7 | +0 | 1078 | yes | P6 0.01 eV/A | `cec7364a15b648eb8260bf10434ef96619e498bdb12750240eef921b9b46ff21` |
| `s3_m02_BiPb124_Ii49.in` | T6 | 234 | 7 | +0 | 1078 | yes | P6 0.01 eV/A | `b02ef420382ad727f212cbbc10f188ed9e7cf78a0a6b978f54487e5972d50cfe` |
| `s3_m02_BiPb124_Ii90.in` | T6 | 234 | 7 | +0 | 1078 | yes | P6 0.003 eV/A | `6efd52b9b5a7773ef7380e61608cfef6299bf2f59cbb3d694259624c8fbd4604` |
| `s3_m02_Cai_Ii175.in` | T6 | 235 | 7 | +1 | 1086 | yes | P6 0.01 eV/A | `1f7227204fea54833b95cf546f3f9f7f4cc4e62058d50addfa1186560d88f80a` |
| `s3_m02_Cai_Ii222.in` | T6 | 235 | 7 | +1 | 1086 | yes | P6 0.01 eV/A | `29c0e9c2e435fc3548589b2d33c6a3117c63928f532748298c71ba967bf3c86d` |
| `s3_m02_Cai_Ii49.in` | T6 | 235 | 7 | +1 | 1086 | yes | P6 0.01 eV/A | `9a409e886ba647600c7f3a8834abf3d2bc039b4f4db4cc364263b0d64f06dbf8` |
| `s3_m02_Cai_Ii90.in` | T6 | 235 | 7 | +1 | 1086 | yes | P6 0.003 eV/A | `1bf5591ae0ebaaeee8979d98350a442c2192e57b0ec3430f0f86d8bbd6dad602` |
| `s3_m02_Ii175.in` | T6 | 234 | 6 | -1 | 1078 | yes | P6 0.003 eV/A | `87a9b766852d52994fe0fb4bac2bfb7e308a6473968b7cc9bd29f5006269d6d3` |
| `s3_m02_Ii222.in` | T6 | 234 | 6 | -1 | 1078 | yes | P6 0.003 eV/A | `11db1d6c3f44a91a15d0dbf5a061551dad336d10d1775302bff6767df65ac7f7` |
| `s3_m02_Ii49.in` | T6 | 234 | 6 | -1 | 1078 | yes | P6 0.01 eV/A | `be76fafbfd21b16e774765ed53f584d028bd2bd18218fc3d26e083b5b6712f17` |
| `s3_m02_Ii90.in` | T6 | 234 | 6 | -1 | 1078 | yes | P6 0.003 eV/A | `2293dcfb287faa38dfa10fbb0a2c7ad29dc1d62389fcce026e69978db28597e0` |
| `s3_m02_Lai_Ii175.in` | T6 | 235 | 7 | +2 | 1086 | yes | P6 0.01 eV/A | `9566999820b6121988bd456cf447eddfa03f24a00ca2d1b35b56131c971f9c2b` |
| `s3_m02_Lai_Ii222.in` | T6 | 235 | 7 | +2 | 1086 | yes | P6 0.01 eV/A | `44519eb6db10455f03a7808e09330f590b037e2fc1af223deb3c2f74fd005769` |
| `s3_m02_Lai_Ii49.in` | T6 | 235 | 7 | +2 | 1086 | yes | P6 0.01 eV/A | `faa80006195934410aab94ded96545b114438bbc47a91670aa5c1ac115d66ee2` |
| `s3_m02_Lai_Ii90.in` | T6 | 235 | 7 | +2 | 1086 | yes | P6 0.01 eV/A | `f81fadcb4fb5da6ca17f2712c24825dfa42609560d345e044f8e185142b63e14` |
| `s3_m02_NaPb124_Ii175.in` | T6 | 234 | 7 | -2 | 1074 | yes | P6 0.01 eV/A | `4aae71c605f5952f7cc6d46798586228ccdaa53e2485414f8bf727c193fbe54c` |
| `s3_m02_NaPb124_Ii222.in` | T6 | 234 | 7 | -2 | 1074 | yes | P6 0.01 eV/A | `797747816c89c9be9fd670b9e1fa8a825faf007c7acbcd8efeb90c0cd3d71d25` |
| `s3_m02_NaPb124_Ii49.in` | T6 | 234 | 7 | -2 | 1074 | yes | P6 0.01 eV/A | `f3b2858a1a783f1d9b7dd379bf46b3fa7bbb5ecda6f1e483ee88f945ef430c0c` |
| `s3_m02_NaPb124_Ii90.in` | T6 | 234 | 7 | -2 | 1074 | yes | P6 0.01 eV/A | `b948f7d6b585bf368b30a6a578c605fc5376947b4fb45202416f2c65c1b3956e` |
| `s3_m02_Nai_Ii175.in` | T6 | 235 | 7 | +0 | 1086 | yes | P6 0.01 eV/A | `61b04b21d03a65be909e2c877548f4318c061a916308d68cccf58e8a3711a5cf` |
| `s3_m02_Nai_Ii222.in` | T6 | 235 | 7 | +0 | 1086 | yes | P6 0.01 eV/A | `2f96c965c5a7b46dd069e8492d6dfaaa6304c2235da33ecf96b78dedd57350da` |
| `s3_m02_Nai_Ii49.in` | T6 | 235 | 7 | +0 | 1086 | yes | P6 0.01 eV/A | `0153cd082b4f77a6ba866a7dda9f89408c5815f3595957df81fa88b08c90bac4` |
| `s3_m02_Nai_Ii90.in` | T6 | 235 | 7 | +0 | 1086 | yes | P6 0.01 eV/A | `a1290d18d22e955b77335cb67e92481500041c85e5693d600dd994614805ab7a` |
| `s3_m02_Ndi_Ii175.in` | T6 | 235 | 7 | +2 | 1086 | yes | P6 0.01 eV/A | `7155e31284e5288ea033127f9f994948c2a46bc9ff43d06fd6c5f565e96cc822` |
| `s3_m02_Ndi_Ii222.in` | T6 | 235 | 7 | +2 | 1086 | yes | P6 0.01 eV/A | `930e61d82ebc5aef752bd001c1b8c5440f3aeddb9bb193af7a8bb679cbbd1bfa` |
| `s3_m02_Ndi_Ii49.in` | T6 | 235 | 7 | +2 | 1086 | yes | P6 0.01 eV/A | `704ea761c2b59b3f55222bd32f6c7de5adaeb05f370a90a5b1da7ebc85844b6a` |
| `s3_m02_Ndi_Ii90.in` | T6 | 235 | 7 | +2 | 1086 | yes | P6 0.01 eV/A | `05e8d51a7956bb7df59278fe770a5933e7dae86771559f661c8b115e5a05b769` |
| `s3_m02_SrPb124_Ii175.in` | T6 | 234 | 7 | -1 | 1074 | yes | P6 0.01 eV/A | `91745f6a32df351f67266f23d255b4275eb194f37bf86e2d3fa83dc0f29f4173` |
| `s3_m02_SrPb124_Ii222.in` | T6 | 234 | 7 | -1 | 1074 | yes | P6 0.01 eV/A | `1058267429584ddfebc8f8628c1205362cd60ce8c255233f53372339d5236f27` |
| `s3_m02_SrPb124_Ii49.in` | T6 | 234 | 7 | -1 | 1074 | yes | P6 0.01 eV/A | `389d2f3e6e178154b5b7280ec6c61dd3caa86de5f89edb3e4eaf857d49470cc6` |
| `s3_m02_SrPb124_Ii90.in` | T6 | 234 | 7 | -1 | 1074 | yes | P6 0.01 eV/A | `4616539bae18e45e3daea09986929539a5ab8c63aa44f1f2220003af019d5685` |
| `s3_m02_Cai_V53.in` | T7 | 233 | 7 | +3 | 1070 | yes | P6 0.01 eV/A | `5b8cd63d7775932639e80e03f5d69b51bd7a0c7a7c2f7ed2e063ddbee5bc4ee8` |
| `s3_m02_Lai_V53.in` | T7 | 233 | 7 | +4 | 1070 | yes | P6 0.01 eV/A | `9d9bad80094051034bb78cdf57bca8d03d50f620aea01a838c2e89b018587068` |
| `s3_m02_Nai_V53.in` | T7 | 233 | 7 | +2 | 1070 | yes | P6 0.01 eV/A | `57411b96e26cec79b07c4ec875c6d31a6a226617849af4fc5bcb380024bbbcfb` |
| `s3_m02_Ndi_V53.in` | T7 | 233 | 7 | +4 | 1070 | yes | P6 0.01 eV/A | `5a2e8aa9d0845c24182c35a6bd3ce9b49d484783dc8135fd6b61f4e747a674f9` |
| `s3_m02_V53.in` | T7 | 232 | 6 | +1 | 1062 | yes | P6 0.01 eV/A | `1f2b141775c042d3cea86c9af679f2834de2a569085095a38c7f330b6b845113` |
| `s3_m02_Iu175.in` | T8 | 234 | 6 | -1 | 1078 | yes | P6 0.01 eV/A | `ca79b1fec375c9516082c13807b7b48bdf8fb092d29c169e133b2adeec503ee0` |
| `s3_m02_Iu222.in` | T8 | 234 | 6 | -1 | 1078 | yes | P6 0.01 eV/A | `e494afb3c021276e71b36159fb6d3c39c75593bd7905fb0d5f414d6e2a915142` |
| `s3_m02_Iu49.in` | T8 | 234 | 6 | -1 | 1078 | yes | P6 0.01 eV/A | `187e7af9086962ff28475d7769e0cd81247946dbbcb5c2fc595dd7a2f004d88f` |
| `s3_m02_Iu90.in` | T8 | 234 | 6 | -1 | 1078 | yes | P6 0.01 eV/A | `558ae8d3d0f3b41800b9b22011c91627a6fecd7f264fa3aa076fd73d1d173549` |
| `alt/s3_m02_BiPb124_Ii90_p01.in` | T9 | 234 | 7 | +0 | 1078 | yes | P6 0.01 eV/A (not the delivered one) | `ee7c714d75bd8d9ab72c4c8708f6646fcf133efe5a0c0fa4040a1a63b1d86c31` |
| `alt/s3_m02_BiPb124_t003.in` | T9 | 233 | 7 | +1 | 1070 | yes | P6 0.003 eV/A (not the delivered one) | `62f428057fc0a276e8dd06ec9f81a1027982b8610c29f736e694bbf4cb80db6d` |
| `alt/s3_m02_Cai_Ii90_p01.in` | T9 | 235 | 7 | +1 | 1086 | yes | P6 0.01 eV/A (not the delivered one) | `38626c9ea15bdc5d62e7dd40d2c9026faa2d67fdd2804694131a074bc3f25336` |
| `alt/s3_m02_Cai_V127_p01.in` | T9 | 233 | 7 | +3 | 1070 | yes | P6 0.01 eV/A (not the delivered one) | `d7845725a2c10af5f7fe8da7f7b0c09f1ee6cf5a826f80ee6f730775ecef1691` |
| `alt/s3_m02_Cai_V90_p01.in` | T9 | 233 | 7 | +3 | 1070 | yes | P6 0.01 eV/A (not the delivered one) | `4c727d1a4a45b900ce610ce732e7e9a180404b74aa52eda714dea1a0d3d510ed` |
| `alt/s3_m02_Cai_p01.in` | T9 | 234 | 7 | +2 | 1078 | yes | P6 0.01 eV/A (not the delivered one) | `b96c33022630b44c028c776ed91ba290f9c56a111394d563f10782aab4c5c5fd` |
| `alt/s3_m02_Ii175_p01.in` | T9 | 234 | 6 | -1 | 1078 | yes | P6 0.01 eV/A (not the delivered one) | `7659b11efe6dd4303a16fefaa66f972100dae68b6f847ee2553a6ef0d9744449` |
| `alt/s3_m02_Ii222_p01.in` | T9 | 234 | 6 | -1 | 1078 | yes | P6 0.01 eV/A (not the delivered one) | `fd6bc79f5c6af071c069cfc01dfd2f78d355b8851097445c0680828ca9d17a1b` |
| `alt/s3_m02_Ii90_p01.in` | T9 | 234 | 6 | -1 | 1078 | yes | P6 0.01 eV/A (not the delivered one) | `8af2d97b008369d70849f2bc195b9608f3df446cf2fedffea0656be2f39a30fd` |
| `alt/s3_m02_Lai_V90_p01.in` | T9 | 233 | 7 | +4 | 1070 | yes | P6 0.01 eV/A (not the delivered one) | `79e3659d14370699b6f182aa0325bbc95408a225bd4838d5924908ca4fd119f9` |
| `alt/s3_m02_Lai_p01.in` | T9 | 234 | 7 | +3 | 1078 | yes | P6 0.01 eV/A (not the delivered one) | `f1a6408af7f85c9db208c1458d59c34c2075ac28086691b3eb9f68a4069cced1` |
| `alt/s3_m02_NaPb124_t003.in` | T9 | 233 | 7 | -1 | 1066 | yes | P6 0.003 eV/A (not the delivered one) | `d8662fa2fed20d613ba9af13215daa56ce08f803b253210d68af4a6507243d55` |
| `alt/s3_m02_Nai_t003.in` | T9 | 234 | 7 | +1 | 1078 | yes | P6 0.003 eV/A (not the delivered one) | `cfea6112e7225bb3d79da38f8c8ef137983617a918e2d1988c54af2493859cb5` |
| `alt/s3_m02_Ndi_V90_p01.in` | T9 | 233 | 7 | +4 | 1070 | yes | P6 0.01 eV/A (not the delivered one) | `cf398034af0d5543f4b7a2016da45eddd1bae037167cc5f0b3c5128a6632a330` |
| `alt/s3_m02_Ndi_p01.in` | T9 | 234 | 7 | +3 | 1078 | yes | P6 0.01 eV/A (not the delivered one) | `2a87bee0749d93b35feb6233b65c2bbc1cc513136b9d9791beb689050e7fa3bd` |
| `alt/s3_m02_V90_p01.in` | T9 | 232 | 6 | +1 | 1062 | yes | P6 0.01 eV/A (not the delivered one) | `f914586cfd29e317b57817295191c5a9280d6476dea9f9c0675bd31fb9fc70ff` |

## 8. Run list

Node time at 6.2 min per single point (the archived m02 single points: 13 SCF iterations, 6.2 to 6.5 min). Charged cells and cells with heavier dopants may need more SCF iterations; the last column allows 50 % more.

| tranche | cells | what it gives | n | node time at 6.2 min (h) | at 1.5 x (h) |
|---|---|---|---|---|---|
| T1 | `s3_m02_Cai_V127`, `s3_m02_Cai_V175`, `s3_m02_Lai_V127`, `s3_m02_Lai_V175`, `s3_m02_Nai_V127`, `s3_m02_Nai_V175`, `s3_m02_V175` | first tranche, minimum: interstitial Na, Ca, La next to the vacancy (I127; its vacancy-alone cell is the archived s2_m02_VX53) and far from it (I175) | 7 | 0.7 | 1.1 |
| T1b | `s3_m02_Cai`, `s3_m02_Lai`, `s3_m02_Nai` | dopant-alone cells of Na_i, Ca_i, La_i (give the individual E_b; they cancel in near minus far) | 3 | 0.3 | 0.5 |
| T2 | `s3_m02_BiPb124`, `s3_m02_BiPb124_V127`, `s3_m02_BiPb76`, `s3_m02_BiPb76_V127`, `s3_m02_NaPb124`, `s3_m02_NaPb124_V127`, `s3_m02_NaPb76`, `s3_m02_NaPb76_V127` | sign test with substitutional dopants at the vacancy: Na_Pb(-) and Bi_Pb(+) on one first-shell site (Pb124) and one far site (Pb76) of the archived Sr quartets | 8 | 0.8 | 1.2 |
| T3 | `s3_m02_Cai_V222`, `s3_m02_Cai_V90`, `s3_m02_Lai_V222`, `s3_m02_Lai_V90`, `s3_m02_Nai_V222`, `s3_m02_Nai_V90`, `s3_m02_V222`, `s3_m02_V90` | second positions for the interstitial cations at the vacancy: near I90, far I222 | 8 | 0.8 | 1.2 |
| T4 | `s3_m02_Ndi`, `s3_m02_Ndi_V127`, `s3_m02_Ndi_V175`, `s3_m02_Ndi_V222`, `s3_m02_Ndi_V90` | Nd_i at the vacancy (needs the Nd pseudopotential with 4f in the core on the node) | 5 | 0.5 | 0.8 |
| T5 | `s3_m02_BiPb136`, `s3_m02_BiPb136_V127`, `s3_m02_BiPb172`, `s3_m02_BiPb172_V127`, `s3_m02_NaPb136`, `s3_m02_NaPb136_V127`, `s3_m02_NaPb172`, `s3_m02_NaPb172_V127` | remaining sites of Na_Pb and Bi_Pb at the vacancy (Pb136, Pb172) | 8 | 0.8 | 1.2 |
| T6 | `s3_m02_BiPb124_Ii175`, `s3_m02_BiPb124_Ii222`, `s3_m02_BiPb124_Ii49`, `s3_m02_BiPb124_Ii90`, `s3_m02_Cai_Ii175`, `s3_m02_Cai_Ii222`, `s3_m02_Cai_Ii49`, `s3_m02_Cai_Ii90`, `s3_m02_Ii175`, `s3_m02_Ii222`, `s3_m02_Ii49`, `s3_m02_Ii90`, `s3_m02_Lai_Ii175`, `s3_m02_Lai_Ii222`, `s3_m02_Lai_Ii49`, `s3_m02_Lai_Ii90`, `s3_m02_NaPb124_Ii175`, `s3_m02_NaPb124_Ii222`, `s3_m02_NaPb124_Ii49`, `s3_m02_NaPb124_Ii90`, `s3_m02_Nai_Ii175`, `s3_m02_Nai_Ii222`, `s3_m02_Nai_Ii49`, `s3_m02_Nai_Ii90`, `s3_m02_Ndi_Ii175`, `s3_m02_Ndi_Ii222`, `s3_m02_Ndi_Ii49`, `s3_m02_Ndi_Ii90`, `s3_m02_SrPb124_Ii175`, `s3_m02_SrPb124_Ii222`, `s3_m02_SrPb124_Ii49`, `s3_m02_SrPb124_Ii90` | iodide-interstitial sets (geometries from the potential with the I...I wall: provisional; see the report before running) | 32 | 3.3 | 5.0 |
| T8 | `s3_m02_Iu175`, `s3_m02_Iu222`, `s3_m02_Iu49`, `s3_m02_Iu90` | unconstrained iodine-interstitial cells (I-I dimer of the potential; diagnostic of the geometry problem only, not part of any quartet) | 4 | 0.4 | 0.6 |
| T7 | `s3_m02_Cai_V53`, `s3_m02_Lai_V53`, `s3_m02_Nai_V53`, `s3_m02_Ndi_V53`, `s3_m02_V53` | vacancy position I53 (the cation leaves its site by more than 1 A for Na, La, Nd: not a fixed-dopant pair; diagnostic only) | 5 | 0.5 | 0.8 |
| T9 | `alt/s3_m02_BiPb124_Ii90_p01`, `alt/s3_m02_BiPb124_t003`, `alt/s3_m02_Cai_Ii90_p01`, `alt/s3_m02_Cai_V127_p01`, `alt/s3_m02_Cai_V90_p01`, `alt/s3_m02_Cai_p01`, `alt/s3_m02_Ii175_p01`, `alt/s3_m02_Ii222_p01`, `alt/s3_m02_Ii90_p01`, `alt/s3_m02_Lai_V90_p01`, `alt/s3_m02_Lai_p01`, `alt/s3_m02_NaPb124_t003`, `alt/s3_m02_Nai_t003`, `alt/s3_m02_Ndi_V90_p01`, `alt/s3_m02_Ndi_p01`, `alt/s3_m02_V90_p01` | the other geometry (0.01 or 0.003 eV/A) of the cells that have both; sensitivity checks only | 16 | 1.7 | 2.5 |
| all | | | 96 | 9.9 | 14.9 |

**Status of each tranche at the end of this task**

| tranche | inputs final? | run? | recommendation |
|---|---|---|---|
| T1, T1b | yes (delivered, unchanged) | T1 and `Cai` run by the lead | see section 9 |
| T2, T5 | yes (delivered, unchanged) | not by this task | run; read the forces on the dopant first |
| T3 | yes as built; `Cai_V90`, `Lai_V90` at 0.003 eV/Å, the rest at 0.01 | no | do not run as single points (section 9) |
| T4 (Nd) | yes as built; needs the Nd file | no | as T3 |
| T6 (iodide interstitial) | built, provisional (wall model; five cells of flagged quartets not continued) | no | starting points for DFT relaxation only |
| T7 (I53) | built; three of four pairs invalid | no | diagnostic only |
| T8 (closed I–I pairs) | built | no | diagnostic only |
| T9 (`alt/`) | built | no | sensitivity checks only |

## 9. The DFT result of the first tranche (reported by the lead) and what follows from it

Reported by the lead on 2026-11-27, not computed or checked here: the eight single points converged with the predicted electron counts; near-minus-far against V_I(+) is +304 meV (Na_i), +1147 meV (Ca_i), +876 meV (La_i); E(`s3_m02_V175`) lies 162 meV above the archived `s2_m02_VX53`; the DFT force on the interstitial cation at the MACE geometry is about 0.2 eV/Å (Na), 0.5 eV/Å (Ca), 1.2 eV/Å (La).

For comparison, from this note: potential level 184, 271, 532 meV for the same three pairs of cells (not a result); continuum at ε = 5: 570, 979, 1376 meV; at ε = 25: 114, 196, 275 meV.

What can and cannot be said:

- **The association is repulsive and of the size of the electronically screened continuum value** (ε = 5): 0.53 of it for Na, 0.64 for La, 1.17 for Ca.
- **The numbers are not ordered Na < Ca < La.** Whether that is physics or geometry cannot be decided from these single points. Each value rests on one near and one far position. The cells are not DFT minima: a harmonic estimate F²/2k with k of a few eV/Å² gives about 0.2 eV for the La cation alone and a few hundredths of an eV for Na and Ca, and the other atoms add to it. How much of this cancels between the near and the far cell is not known. The Ca value also involves the one near cell whose FA C28 is unmatched by 33°.
- **The thesis is neither supported nor refuted by tranche 1.** A charge-ordered result would not have been decisive either, since the charge-blind potential gives the same order (section 3).

Recommendations:

1. **Do not run further single points for the interstitial cations at MACE-MP-0 geometries** (T3, T4, T7, and the interstitial-cation part of T6). The force result applies to all of them.
2. **Run the substitutional sign test (T2, then T5).** It is the test that separates charge from chemistry by sign, and the protocol is the one of the archived Sr quartets. Read the DFT force on Na and Bi and on their six iodides in the dopant-alone outputs first; if they are as large as for the interstitials, the same caution applies.
3. **For the interstitials, relax in DFT, starting from these cells.** The smallest useful set is one cation: D, D+V127, D+V175 with the cation and its iodide shell free, and the archived or delivered vacancy-alone cells as they are. Each ionic step costs about one single point. This also tells how much of the tranche-1 numbers is relaxation.
4. **Whether ORB geometries have smaller DFT residuals is not known.** The ORB passes were not run. The scripts are in place (`s08_orb.py`, `s02_relax.py ORB`); the cheapest test would be one DFT single point on an ORB-relaxed La_i cell and the force on La in it.
5. **Iodide interstitial:** only as DFT relaxation starts (section 4).

## 10. Not done

- No DFT calculation.
- Protocol PF: not run. ORB relaxations: not run. No comparison of ORB with MACE-MP-0 geometries or E_b.
- Continuation to 0.003 eV/Å: sixteen cells only, one of them not converged; no second pass; nine cells of flagged quartets not continued (section 0, point 3).
- Site search: nine end points not refined; no search outside the sphere of 5.5 Å about I127; no separate search for Nd.
- Iodide interstitial: no relaxation without the wall for the dopant + interstitial cells; no test of other wall parameters; the cause of the non-zero far values not established.
- No second host; no check of any geometry against DFT forces (the lead's force numbers are the only such information).
- The Nd f-in-core pseudopotential file and the UPF headers of Na, La, Nd, Bi were not inspected.
- No records in the campaign's schema; nothing committed or pushed.

## Files

- [s3_inputs.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L616): `inputs/*.in` (80), `inputs/alt/*.in` (16), `inputs/SHA256SUMS`, `inputs/RUNLIST.txt`.
- [s3_geometries.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L617): `cells/P6/<cell>/` (start, relaxed, relaxed_t where continued, meta.json with the index map to the host and the free set, relax records, FIRE logs), the three search directories of the iodide interstitial, `search/` (site search: starts, coarse and refined end points, records), `out/` (design, quartet tables, FA tables, Ewald tables, site-search tables, diagnostics).
- [s3_cells.csv](s3_cells.csv): one row per cell.
- [s3_scripts.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L619): `scripts/` as run, `text/` (the prose of this note and of the interim notes), `out/design.json`. Paths to the model file and the archive are local.
- Interim deliveries: [s3_tranche1_inputs.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L493), [s3_tranche1b_inputs.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L566), [s3_tranche2_inputs.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L568).
