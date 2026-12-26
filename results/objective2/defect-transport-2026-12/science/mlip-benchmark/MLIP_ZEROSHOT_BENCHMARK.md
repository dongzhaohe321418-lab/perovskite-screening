# Zero-shot benchmark of foundation interatomic potentials against the c3b DFT single points

Date: 2026-11-27. Status: post hoc and exploratory; nothing was pre-registered, nothing was trained or fine-tuned, and no DFT calculation or structural relaxation was run. Every number below is produced by the scripts in [mlip_benchmark_scripts.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L420) from the private c3b archive (`c3b_private_root_2026-11-23.tar`).

## Summary

1. **Benchmark set.** All 544 cells of the c3b campaign (8 hosts × 68 cells; 225–235 atoms), each with the relaxed geometry that its PBE single point used (species order, cell and positions identical to the pw.x input; file and geometry hashes agree), the DFT total energy and the DFT forces (present in all 544 outputs). The 192 quartets reproduce the DFT binding energies of the m06 quartet table to 5 × 10⁻⁴ meV, and the per-host statistic Y_h reproduces the evaluation E: every per-host Y_h agrees with the printed value within its two-decimal rounding, and Y = 123.7, 0.9, −21.4, −13.2 meV for Sr, Cl, Cs, GA (E prints 123.65, 0.95, −21.35, −13.20).
2. **Models.** 14 zero-shot models were evaluated on all 544 fixed geometries (no subsampling): five MACE models, MatterSim v1 (1M, 5M), ORB v3 conservative-inf (mpa, omat) and five SevenNet variants.
3. **Raw binding energy E_b.** On the 180 valid, unflagged quartets the RMSE against DFT is 23.5–46.8 meV; a predictor that returns zero for every quartet has 59.4 meV. No model is within 20 meV; three SevenNet variants are within 30 meV. Part of the raw error does not depend on the model: the DFT far-site E_b is not zero (Cl +28.9, Cs −16.5, GA −27.8 meV on average), whereas every model returns a far-site mean within 13.5 meV of zero.
4. **Far-referenced binding (the project's own statistic).** For the first-shell value referred to the far sites of the same host and dopant, e_h(j), the two ORB v3 conservative models reach an RMSE of 8.9 and 9.5 meV (Pearson 0.99; n = 108) and reproduce all four Y to within 8 meV. SevenNet-MF-ompa reaches 13.5–15.2 meV and SevenNet-0 17.5 meV. The geometry generator MACE-MP-0 medium has 36.0 meV.
5. **Ranking.** 14 of 14 models place Sr first with a margin above 50 meV over Cl, Cs and GA. The size of the Sr repulsion (DFT 123.7 meV over 8 hosts, 141.4 meV without m06) ranges from 93.3 to 199.8 meV over 8 hosts.
6. **FA28 turn of m06.** DFT gives −145.9 meV (vacancy cells) and −123.6 meV (far quartets). Only ORB v3 conservative-inf (omat) (−128.6 and −108.1 meV) and MACE-MPA-0 (−138.4 and −97.7 meV) are within 30 meV on both measures; ORB v3 (mpa) misses one of them by 4 meV.
7. **Forces.** DFT forces on these geometries have an RMS of 78 meV/Å. ORB v3 conservative-inf (mpa) has the lowest force RMSE, 26 meV/Å (Pearson 0.94). MACE-OMAT-0 (through the C and N atoms of the cations) and both MatterSim models (largest errors on N) are worse than predicting zero force.
8. **Assessment.** Against the working criterion of 20–30 meV: ORB v3 conservative-inf (omat) is within 20 meV on the far-referenced binding energy and within 30 meV on both FA-turn measures; ORB v3 conservative-inf (mpa) is within 20 meV on the binding energy and misses one turn measure by 4 meV; MACE-MPA-0 is within 30 meV on all three but not within 20 meV on the binding energy (27.2 meV). No model meets the criterion on the raw E_b together with the FA turn. This qualifies the two ORB models as candidates, not as validated tools: the benchmark contains only stationary points of MACE-MP-0, four dopants, and no thermal configuration. Section 6 lists the tests that would confirm or refute the candidates.

![Parity of zero-shot model against DFT, per model](mlip_benchmark_parity.png)

**Figure.** Zero-shot model against DFT (PBE) on the same fixed geometries, one panel per model. **a**, raw binding energy E_b = E[D+V] − E[D] − E[V] + E[host] of all 192 quartets. **b**, far-referenced first-shell value e_h(j) = E_b(j) − mean far-site E_b of the same host and dopant (110 quartets). Filled symbols: valid quartets without an unmatched FA turn (a: n = 180; b: n = 108); the RMSE printed in each panel uses these only. Open symbols: flagged quartets (a cell failed the validity checks, or the D+V cell alone carries the FA28 turn of host m06). † the model that generated the geometries.

## 1 Benchmark set

**Source.** `c3b/records/*.json` (544 cell records), `c3b/raw/*.in.gz|*.out.gz|*.meta.json` (Quantum ESPRESSO pw.x inputs and outputs; version 7.5 in all 544 output headers) and `c3b/structures.tar.gz` of the private archive. The three first-try outputs (`*.out.try1.gz`) were not used.

**Geometry check.** For each cell the `relaxed.extxyz` file was compared with the pw.x input of its single point: same species order, cell parameters equal to 4 × 10⁻¹⁵ Å, positions identical (the input prints the extxyz values with two further zeros). The sha256 of the file equals `sha256.relaxed` of the record and `cell.atoms_sha256` of the job metadata; `geometry_sha256` of record and job metadata agree. All 544 cells pass.

**DFT reference.** PBE, ultrasoft pseudopotentials (pslibrary 1.0.0), 50/400 Ry, one shifted k-point, Gaussian smearing 0.005 Ry, no dispersion correction. Energy: the single `!` total energy of each output (the free energy F), converted with 1 Ry = 13.605693122994 eV. Forces: `tprnfor` was on; the force block of every output holds one row per atom (converted with 1 bohr = 0.529177210903 Å). The parser is the independent one of the earlier adversarial check (`adv01_parse_pw.py`), the record reader is `adv02_records.py`.

**Charge states.** The 344 vacancy-containing cells (V and D+V) were computed with `tot_charge = +1`; the 200 host and D cells are neutral. The charges cancel formally in E_b. None of the potentials has a charge input: each sees an iodine-deficient neutral structure.

**Quartets.** 192 quartets (per host: Sr 2 first-shell + 2 far, Cl 8 + 2, Cs 3 + 2, GA 3 + 2), raw E_b in meV, positive = repulsion. The largest difference from column `Eb_dft_raw_meV` of the m06 quartet table is 5 × 10⁻⁴ meV (the table is printed to three decimals).

**Flags.** 183 quartets are valid under the rule of the evaluation E; 9 contain a cell that failed validity check 5 (7 in host m06, 1 in m26, 1 in m22). 10 quartets, all in m06, carry an FA28 turn of at least 20° in the D+V cell only; 7 of them are the invalid m06 quartets. "Clean" below means valid and without that mismatch (n = 180); "flagged" is the complement (n = 12).

## 2 Models

All models were run with the ASE calculator of their package, on CPU, in one process with 4 threads, without a dispersion correction. Two environments were created for this task: `mlipbench` (Python 3.11.18, torch 2.15.0, mace-torch 0.3.16, e3nn 0.4.4, ase 3.29.0, numpy 2.4.6) and `mlipbench2` (same Python, torch, ase and numpy; sevenn 0.13.0, e3nn 0.6.0, orb-models 0.5.5, mattersim 1.2.3). The environments `c3bdev`, `mace316` and `python` were not changed.

| Model | File | sha256 | Package | Precision | Training data and functional (from the model documentation; not verified here) | Median s per cell, 4 threads |
|---|---:|---:|---:|---:|---:|---:|
| MACE-MP-0 medium † | `20231203mace128L1_epoch199model` | `01bfe22100139f424713cf921144e5509cbe353d67aa9fa1be9c6e1e0ed35845` | mace-torch 0.3.16 | float64 | MPtrj; PBE and PBE+U | 1.12 |
| MACE-MP-0b3 medium | `mace-mp-0b3-medium.model` | `2f2be696351ac9e94fbe01cdfb6f017679acdbd2db7645209ef55fec9826b012` | mace-torch 0.3.16 | float64 | MPtrj; PBE and PBE+U | 1.06 |
| MACE-MPA-0 medium | `mace-mpa-0-medium.model` | `75428afe3a1d7d8062e19bcaabd5c433623cabf308242ec9fb493e38604fb638` | mace-torch 0.3.16 | float64 | MPtrj + sAlex; PBE and PBE+U | 1.07 |
| MACE-OMAT-0 medium | `mace-omat-0-medium.model` | `d4b14be9afa294eebdbe31a0280b26a0fa29715771e978cbfd3ca24e0d90307a` | mace-torch 0.3.16 | float64 | OMat24; PBE and PBE+U | 1.11 |
| MACE-MATPES-PBE-0 | `MACE-matpes-pbe-omat-ft.model` | `e618ad582b84239905b9c3b77ce6e9ce111b0ecd1533223a1a6aac7a696b8aa0` | mace-torch 0.3.16 | float64 | MatPES-PBE (PBE, no U), fine-tuned from the OMAT-0 model | 1.08 |
| MatterSim v1.0.0 1M | `mattersim-v1.0.0-1M.pth` | `28b0b0b0f13efefee06b47ea4c9105a26bd3e2c8396da193430da96b3b49a8be` | mattersim 1.2.3 | float32 | MatterSim data set; PBE and PBE+U | 0.09 |
| MatterSim v1.0.0 5M | `mattersim-v1.0.0-5M.pth` | `e3df9fa708725e3d453140646c7d1838324b347a3d1214cf1440522146f872b5` | mattersim 1.2.3 | float32 | MatterSim data set; PBE and PBE+U | 0.21 |
| ORB v3 conservative-inf (mpa) | `orb-v3-conservative-inf-mpa-20250404.ckpt` | `bd1840d1488f3cd01d213970d9618a63f971590ad45e5e83bf5404d4b95d216a` | orb-models 0.5.5 | float64 | MPtrj + Alexandria (PBE) | 1.12 |
| ORB v3 conservative-inf (omat) | `orb-v3-conservative-inf-omat-20250404.ckpt` | `0a41ef1132ad9c41ee0c7b9d855fccabfefb97abe04625c97ec0d07930b6c0f0` | orb-models 0.5.5 | float64 | OMat24, AIMD subset | 1.12 |
| SevenNet-0 (11Jul2024) | `sevennet_0_11Jul2024.pth` | `7052cb42b7b3be42b40b97fa0d21077a48c54b5548948fc4dcf346629f813c36` | sevenn 0.13.0 | float32 | MPtrj; PBE and PBE+U | 0.31 |
| SevenNet-l3i5 | `sevennet_l3i5.pth` | `a7ff190d41efe5b8317a03d20a468e4036a1a3e64e0b14fdbab64ac3f4bfc09d` | sevenn 0.13.0 | float32 | MPtrj; PBE and PBE+U | 1.40 |
| SevenNet-MF-0, modal PBE | `sevennet_mf_0.pth` | `81791329b37d445f46b531578c182c41792d98c7814222c9e5dde276402225fd` | sevenn 0.13.0 | float32 | MPtrj (PBE, PBE+U) + MP r2SCAN; PBE channel used | 0.31 |
| SevenNet-MF-ompa, modal mpa | `checkpoint_sevennet_mf_ompa.pth` | `7b7c97509f063cc49bcd4ce9205524a8ac937cbbbc453026eac14b8f4f1f91c8` | sevenn 0.13.0 | float32 | OMat24 + MPtrj + sAlex; MPtrj/sAlex channel used | 3.62 |
| SevenNet-MF-ompa, modal omat24 | `checkpoint_sevennet_mf_ompa.pth` | `7b7c97509f063cc49bcd4ce9205524a8ac937cbbbc453026eac14b8f4f1f91c8` | sevenn 0.13.0 | float32 | OMat24 + MPtrj + sAlex; OMat24 channel used | 3.55 |

† MACE-MP-0 medium generated every geometry of the set. Its energies here equal the energies stored in the 544 records to 3 × 10⁻¹⁰ eV. MACE and ORB were run in double precision; SevenNet and MatterSim in single precision as shipped, which resolves a total energy near −1070 eV to 0.12 meV. The SevenNet-0, SevenNet-l3i5 and SevenNet-MF-0 checkpoints are the files bundled with sevenn 0.13.0 (copied under the names shown). Sources of the downloaded files: MACE from the `ACEsuit/mace-mp` and `ACEsuit/mace-foundations` GitHub releases (URLs of mace-torch 0.3.16); MatterSim from `microsoft/mattersim` on GitHub; SevenNet-MF-ompa from the `MDIL-SNU/SevenNet` release v0.11.0.cp; ORB from the public bucket named in orb-models 0.5.5 (network access granted once on request). The ORB v3 training sets are described in arXiv:2504.06231.

## 3 Caveats to read before the tables

**3.1 All geometries are stationary points of MACE-MP-0 medium.** Each cell was relaxed with that model (free region of 6 Å, fmax 0.01 eV/Å). Model and DFT are always compared on the same points, so no model is favoured in the arithmetic of an energy error. The asymmetries are these.

1. *Forces, metric (d).* MACE-MP-0 medium predicts essentially zero force on every atom of the set (RMS 2 meV/Å on free atoms), so its force RMSE equals the RMS of the DFT forces by construction. Its row in the force table says how far its stationary points are from DFT stationary points; it is not a measure of its force accuracy and cannot be ranked against the other rows. It also cannot be worse than the zero-force predictor, which other models can be and three are.
2. *Meaning of E_b and Y, metrics (a) and (b).* For MACE-MP-0 medium the fixed-geometry E_b is its own relaxed, self-consistent prediction, and the comparison with DFT is the end-to-end error of the route the project used. For every other model the cells carry residual forces of 67–138 meV/Å RMS on the free atoms, so its number is the accuracy of its energy surface at a foreign geometry, not the E_b that the model would deliver after its own relaxation. That end-to-end error can be larger or smaller than the one shown.
3. *Selection, metrics (a)–(c).* The set contains only structures that MACE-MP-0 regards as minima, and the validity flags are properties of MACE-MP-0 relaxations. States that are not minima in DFT are included (the unfinished FA28 turn of m06 is one); minima of DFT that MACE-MP-0 does not have are absent. The conformational test (c) compares only pairs of states that MACE-MP-0 produced. For MACE-MP-0 itself the optimiser has moved every cell towards regions where that model's energy is low, which selects for its own negative errors; in expectation this works against it, not for it, in (a) and (c). The size of this effect was not measured.
4. *Range.* The DFT forces are small (RMS 78 meV/Å): the set probes the neighbourhood of minima at 0 K and says nothing direct about thermal configurations, barriers or transition states.

**3.2 Far-site offset.** In DFT the far-site E_b is not zero for three of the four dopants (table in 4.2). No model reproduces this, and the model-minus-DFT difference of the far-site mean is similar for all 14 models (Cl −32 to −24 meV, Cs +10 to +26 meV, GA +23 to +38 meV). The offset is therefore either physics that none of these short-ranged, charge-unaware potentials contains (the vacancy cells are charged in DFT), or a property of the charged-cell DFT energies; this benchmark cannot tell which. It sets a floor of roughly 15–30 meV under the raw E_b error for Cl, Cs and GA, and it is removed by the far-referencing that the project already uses for Y_h.

**3.3 Scope.** Four dopants, one host composition, PBE without dispersion. Errors for other dopants, in particular aliovalent ones whose interaction with the charged vacancy is electrostatic, are not covered.

## 4 Results

All energies in meV. "Bias" is model minus DFT.

### 4.1 (a) Raw E_b per quartet

| Model | MAE clean (n = 180) | RMSE clean | 95 % interval of RMSE (hosts resampled) | Bias clean | Pearson clean | Spearman clean | RMSE valid (n = 183) | RMSE all (n = 192) | RMSE flagged (n = 12) | Bias flagged |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *E_b = 0 for every quartet (no model)* | 44.9 | 59.4 | – | −9.7 | – | – | 59.2 | 66.7 | 135.0 | 104.0 |
| MACE-MP-0 medium † | 37.4 | 44.5 | 41–47 | 6.5 | 0.69 | 0.41 | 45.2 | 47.5 | 80.5 | 63.8 |
| MACE-MP-0b3 medium | 37.1 | 46.8 | 43–50 | 19.0 | 0.77 | 0.66 | 47.8 | 48.7 | 72.0 | 59.7 |
| MACE-MPA-0 medium | 32.0 | 38.5 | 36–41 | 0.8 | 0.76 | 0.52 | 38.2 | 38.8 | 43.0 | 17.3 |
| MACE-OMAT-0 medium | 29.7 | 36.5 | 34–39 | 7.0 | 0.79 | 0.67 | 37.1 | 40.9 | 81.8 | 62.4 |
| MACE-MATPES-PBE-0 | 33.9 | 43.4 | 42–45 | 12.6 | 0.76 | 0.63 | 43.7 | 44.1 | 52.8 | 39.0 |
| MatterSim v1.0.0 1M | 31.5 | 40.0 | 36–44 | 12.0 | 0.77 | 0.64 | 40.0 | 40.9 | 52.1 | 35.0 |
| MatterSim v1.0.0 5M | 26.6 | 34.1 | 30–38 | 13.2 | 0.86 | 0.77 | 34.0 | 35.1 | 47.5 | 33.6 |
| ORB v3 conservative-inf (mpa) | 28.1 | 30.9 | 30–32 | −0.9 | 0.85 | 0.70 | 30.8 | 31.6 | 40.1 | 24.9 |
| ORB v3 conservative-inf (omat) | 28.0 | 31.0 | 30–32 | −1.2 | 0.85 | 0.69 | 30.8 | 30.9 | 30.2 | 14.4 |
| SevenNet-0 (11Jul2024) | 25.3 | 29.3 | 27–31 | 0.5 | 0.87 | 0.80 | 30.3 | 32.5 | 64.0 | 49.8 |
| SevenNet-l3i5 | 28.9 | 33.5 | 31–36 | 2.5 | 0.82 | 0.68 | 33.9 | 36.2 | 63.9 | 47.6 |
| SevenNet-MF-0, modal PBE | 27.0 | 32.3 | 31–34 | 3.3 | 0.84 | 0.72 | 33.4 | 36.5 | 75.8 | 65.8 |
| SevenNet-MF-ompa, modal mpa | 21.3 | 24.1 | 23–25 | −8.2 | 0.93 | 0.86 | 24.0 | 25.1 | 36.5 | 23.2 |
| SevenNet-MF-ompa, modal omat24 | 20.6 | 23.5 | 23–25 | −7.5 | 0.93 | 0.88 | 23.3 | 24.9 | 40.6 | 28.7 |

The 95 % interval resamples the 8 hosts with replacement (2000 draws); it describes host-to-host variation only.

By dopant and shell, clean subset, RMSE / bias:

| Model | Sr first (n = 14) | Sr far (n = 16) | Cl first (n = 60) | Cl far (n = 15) | Cs first (n = 23) | Cs far (n = 15) | GA first (n = 23) | GA far (n = 14) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| *SD of the DFT values* | 24.0 | 2.8 | 45.6 | 11.3 | 46.2 | 15.7 | 17.5 | 7.7 |
| *E_b = 0 (no model): RMSE / bias* | 141.5 / −139.5 | 3.4 / 1.8 | 55.7 / −31.9 | 31.0 / −28.9 | 58.8 / 36.4 | 22.8 / 16.5 | 49.0 / 45.8 | 28.9 / 27.8 |
| MACE-MP-0 medium † | 38.7 / 35.2 | 6.9 / 6.5 | 48.3 / −35.0 | 28.1 / −27.0 | 75.6 / 69.8 | 23.7 / 22.7 | 37.6 / 33.6 | 26.6 / 26.0 |
| MACE-MP-0b3 medium | 92.9 / 89.2 | 15.7 / 15.3 | 29.0 / −16.5 | 28.5 / −26.5 | 79.3 / 73.4 | 25.0 / 24.5 | 41.3 / 37.2 | 30.7 / 29.0 |
| MACE-MPA-0 medium | 28.4 / 10.3 | 7.9 / −5.9 | 41.0 / −34.2 | 32.3 / −31.8 | 45.3 / 33.4 | 12.8 / 9.9 | 55.7 / 53.8 | 34.1 / 33.5 |
| MACE-OMAT-0 medium | 15.6 / 11.1 | 4.4 / −3.7 | 29.7 / −25.5 | 28.5 / −27.3 | 65.9 / 61.7 | 13.5 / 12.8 | 49.8 / 47.2 | 29.0 / 28.8 |
| MACE-MATPES-PBE-0 | 55.3 / 53.2 | 5.4 / 4.9 | 35.9 / −19.4 | 27.2 / −26.6 | 85.7 / 81.6 | 14.8 / 14.1 | 34.5 / 25.7 | 24.2 / 22.9 |
| MatterSim v1.0.0 1M | 29.6 / −18.1 | 4.5 / 3.5 | 31.3 / −9.4 | 30.0 / −29.0 | 73.5 / 65.0 | 26.7 / 25.6 | 47.3 / 43.3 | 34.5 / 33.8 |
| MatterSim v1.0.0 5M | 29.0 / −27.0 | 8.7 / 8.1 | 23.6 / 2.2 | 25.1 / −24.1 | 39.9 / 30.6 | 25.2 / 24.4 | 61.3 / 54.5 | 38.6 / 38.2 |
| ORB v3 conservative-inf (mpa) | 5.6 / −2.6 | 4.9 / 3.7 | 35.5 / −34.8 | 31.0 / −30.9 | 31.8 / 29.1 | 26.5 / 26.1 | 36.7 / 36.0 | 34.1 / 34.0 |
| ORB v3 conservative-inf (omat) | 6.2 / −0.2 | 6.3 / −5.4 | 34.6 / −33.9 | 32.3 / −32.0 | 32.4 / 29.3 | 26.1 / 25.7 | 37.4 / 36.3 | 35.2 / 35.0 |
| SevenNet-0 (11Jul2024) | 20.7 / 17.6 | 3.3 / −1.9 | 32.3 / −28.9 | 26.7 / −26.3 | 31.0 / 20.1 | 18.5 / 17.6 | 39.7 / 38.1 | 28.3 / 28.0 |
| SevenNet-l3i5 | 20.7 / 16.0 | 3.1 / −0.1 | 34.6 / −30.1 | 30.3 / −30.1 | 46.3 / 35.8 | 25.8 / 25.3 | 41.9 / 39.5 | 27.8 / 27.0 |
| SevenNet-MF-0, modal PBE | 16.4 / 10.1 | 5.5 / −4.5 | 30.9 / −25.2 | 28.2 / −27.3 | 47.6 / 36.8 | 22.0 / 20.4 | 43.3 / 39.6 | 28.1 / 27.7 |
| SevenNet-MF-ompa, modal mpa | 24.1 / −22.2 | 3.3 / 0.0 | 29.7 / −28.7 | 30.2 / −29.7 | 16.2 / 2.0 | 16.8 / 16.4 | 17.6 / 13.2 | 29.8 / 29.6 |
| SevenNet-MF-ompa, modal omat24 | 18.9 / −16.5 | 3.9 / 2.2 | 29.3 / −28.3 | 30.3 / −29.8 | 16.5 / 3.9 | 13.4 / 13.0 | 18.0 / 12.7 | 29.6 / 29.3 |

Correlation within each dopant (first-shell and far quartets together) and first-shell MAE, clean subset:

| Model | Sr Pearson / Spearman (n = 30) | Cl Pearson / Spearman (n = 75) | Cs Pearson / Spearman (n = 38) | GA Pearson / Spearman (n = 37) | Sr first shell: MAE | Cl first shell: MAE | Cs first shell: MAE | GA first shell: MAE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MACE-MP-0 medium † | 0.99 / 0.89 | 0.73 / 0.67 | 0.55 / 0.48 | 0.56 / 0.62 | 35.2 | 44.3 | 69.8 | 33.6 |
| MACE-MP-0b3 medium | 0.97 / 0.87 | 0.85 / 0.80 | 0.61 / 0.67 | 0.58 / 0.61 | 89.2 | 24.5 | 73.4 | 37.4 |
| MACE-MPA-0 medium | 0.98 / 0.85 | 0.88 / 0.79 | 0.72 / 0.73 | 0.55 / 0.53 | 23.7 | 35.9 | 36.7 | 53.8 |
| MACE-OMAT-0 medium | 0.99 / 0.91 | 0.94 / 0.89 | 0.66 / 0.66 | 0.48 / 0.51 | 13.9 | 26.5 | 61.7 | 47.2 |
| MACE-MATPES-PBE-0 | 0.99 / 0.91 | 0.75 / 0.69 | 0.54 / 0.43 | 0.43 / 0.44 | 53.2 | 29.6 | 81.6 | 30.2 |
| MatterSim v1.0.0 1M | 0.97 / 0.83 | 0.74 / 0.71 | 0.59 / 0.56 | 0.55 / 0.57 | 21.9 | 24.9 | 65.2 | 44.3 |
| MatterSim v1.0.0 5M | 0.99 / 0.92 | 0.82 / 0.83 | 0.89 / 0.88 | 0.30 / 0.42 | 27.0 | 16.4 | 33.3 | 55.6 |
| ORB v3 conservative-inf (mpa) | 1.00 / 0.87 | 0.99 / 0.98 | 0.98 / 0.97 | 0.94 / 0.94 | 4.3 | 34.8 | 29.1 | 36.0 |
| ORB v3 conservative-inf (omat) | 1.00 / 0.87 | 0.99 / 0.98 | 0.97 / 0.96 | 0.91 / 0.86 | 4.4 | 33.9 | 29.3 | 36.3 |
| SevenNet-0 (11Jul2024) | 0.99 / 0.86 | 0.95 / 0.92 | 0.88 / 0.84 | 0.81 / 0.81 | 18.1 | 29.3 | 25.0 | 38.1 |
| SevenNet-l3i5 | 0.99 / 0.82 | 0.94 / 0.91 | 0.79 / 0.72 | 0.68 / 0.68 | 18.4 | 31.6 | 38.9 | 39.5 |
| SevenNet-MF-0, modal PBE | 0.99 / 0.83 | 0.92 / 0.87 | 0.75 / 0.72 | 0.55 / 0.57 | 12.8 | 27.7 | 40.7 | 39.6 |
| SevenNet-MF-ompa, modal mpa | 0.99 / 0.88 | 0.98 / 0.95 | 0.93 / 0.84 | 0.87 / 0.90 | 22.2 | 28.7 | 12.8 | 15.6 |
| SevenNet-MF-ompa, modal omat24 | 0.99 / 0.88 | 0.98 / 0.95 | 0.94 / 0.88 | 0.87 / 0.89 | 16.5 | 28.3 | 13.2 | 16.0 |

### 4.2 Far-site E_b and the far-referenced first-shell value e_h(j)

Mean E_b of the valid far-site quartets:

| Model | Sr far sites: mean E_b (n = 16) | Cl far sites: mean E_b (n = 15) | Cs far sites: mean E_b (n = 15) | GA far sites: mean E_b (n = 14) |
|---|---:|---:|---:|---:|
| **DFT (PBE)** | −1.8 (SD 2.9) | 28.9 (SD 11.7) | −16.5 (SD 16.3) | −27.8 (SD 8.0) |
| MACE-MP-0 medium † | 4.6 | 1.9 | 6.1 | −1.9 |
| MACE-MP-0b3 medium | 13.5 | 2.4 | 8.0 | 1.2 |
| MACE-MPA-0 medium | −7.8 | −2.9 | −6.7 | 5.7 |
| MACE-OMAT-0 medium | −5.5 | 1.6 | −3.7 | 1.0 |
| MACE-MATPES-PBE-0 | 3.1 | 2.3 | −2.4 | −5.0 |
| MatterSim v1.0.0 1M | 1.7 | −0.1 | 9.1 | 5.9 |
| MatterSim v1.0.0 5M | 6.3 | 4.8 | 7.9 | 10.4 |
| ORB v3 conservative-inf (mpa) | 1.9 | −2.0 | 9.5 | 6.2 |
| ORB v3 conservative-inf (omat) | −7.2 | −3.1 | 9.1 | 7.1 |
| SevenNet-0 (11Jul2024) | −3.7 | 2.5 | 1.1 | 0.2 |
| SevenNet-l3i5 | −1.9 | −1.2 | 8.7 | −0.9 |
| SevenNet-MF-0, modal PBE | −6.3 | 1.5 | 3.8 | −0.1 |
| SevenNet-MF-ompa, modal mpa | −1.8 | −0.8 | −0.1 | 1.7 |
| SevenNet-MF-ompa, modal omat24 | 0.3 | −0.9 | −3.6 | 1.5 |

e_h(j) = E_b(j) − mean of the two far-site E_b of the same host and dopant, formed as in the evaluation E (valid quartets; hosts with both far quartets and enough first-shell quartets valid). The DFT values reproduce column `e_h_E_meV` of the m06 quartet table. Clean subset unless stated:

| Model | MAE (n = 108) | RMSE | 95 % interval of RMSE (hosts resampled) | Bias | Pearson | Spearman | Sr: RMSE / Pearson (n = 14) | Cl: RMSE / Pearson (n = 55) | Cs: RMSE / Pearson (n = 21) | GA: RMSE / Pearson (n = 18) | RMSE with the 2 flagged m06 Sr quartets (n = 110) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *e_h = 0 (no model): RMSE; SD of DFT in the dopant columns* | – | 63.8 | – | – | – | – | 143.2 / SD 22.9 | 42.6 / SD 42.5 | 46.3 / SD 41.1 | 21.6 / SD 17.1 | 63.3 |
| MACE-MP-0 medium † | 27.5 | 36.0 | 29–42 | 10.5 | 0.85 | 0.60 | 32.3 / 0.76 | 32.2 / 0.72 | 54.4 / 0.82 | 18.0 / 0.41 | 37.6 |
| MACE-MP-0b3 medium | 31.1 | 42.7 | 38–47 | 24.5 | 0.89 | 0.78 | 77.5 / 0.24 | 25.9 / 0.83 | 58.0 / 0.68 | 16.6 / 0.59 | 44.3 |
| MACE-MPA-0 medium | 20.9 | 27.2 | 21–33 | 9.3 | 0.92 | 0.78 | 31.4 / 0.80 | 20.7 / 0.88 | 38.3 / 0.66 | 25.4 / 0.63 | 26.9 |
| MACE-OMAT-0 medium | 20.5 | 28.6 | 24–33 | 15.4 | 0.93 | 0.84 | 18.2 / 0.89 | 14.5 / 0.94 | 55.1 / 0.84 | 21.7 / 0.61 | 30.2 |
| MACE-MATPES-PBE-0 | 33.5 | 43.5 | 40–47 | 23.7 | 0.86 | 0.68 | 50.1 / 0.80 | 29.0 / 0.76 | 73.2 / 0.79 | 24.7 / −0.11 | 44.1 |
| MatterSim v1.0.0 1M | 26.4 | 35.3 | 29–40 | 17.0 | 0.89 | 0.81 | 31.4 / 0.55 | 33.7 / 0.81 | 49.6 / 0.60 | 19.1 / 0.60 | 35.5 |
| MatterSim v1.0.0 5M | 26.8 | 33.1 | 29–37 | 13.6 | 0.88 | 0.88 | 36.8 / 0.89 | 35.6 / 0.87 | 25.8 / 0.86 | 29.3 / 0.41 | 33.1 |
| ORB v3 conservative-inf (mpa) | 6.9 | 8.9 | 8–10 | −2.1 | 0.99 | 0.99 | 8.6 / 0.97 | 7.1 / 0.99 | 14.0 / 0.97 | 6.2 / 0.94 | 9.8 |
| ORB v3 conservative-inf (omat) | 7.2 | 9.5 | 8–11 | 0.5 | 0.99 | 0.98 | 7.4 / 0.97 | 7.2 / 0.99 | 15.8 / 0.96 | 7.3 / 0.91 | 10.0 |
| SevenNet-0 (11Jul2024) | 13.7 | 17.5 | 15–19 | 3.3 | 0.96 | 0.92 | 21.9 / 0.90 | 13.8 / 0.95 | 24.4 / 0.81 | 13.6 / 0.83 | 20.8 |
| SevenNet-l3i5 | 17.0 | 21.8 | 17–27 | 6.8 | 0.94 | 0.87 | 20.6 / 0.86 | 17.1 / 0.92 | 31.2 / 0.72 | 22.4 / 0.56 | 23.3 |
| SevenNet-MF-0, modal PBE | 16.5 | 22.1 | 18–26 | 9.0 | 0.95 | 0.87 | 18.9 / 0.86 | 16.9 / 0.92 | 34.2 / 0.70 | 20.6 / 0.56 | 25.2 |
| SevenNet-MF-ompa, modal mpa | 11.9 | 15.2 | 13–17 | −7.4 | 0.98 | 0.94 | 24.0 / 0.92 | 8.4 / 0.98 | 19.0 / 0.95 | 17.2 / 0.87 | 15.1 |
| SevenNet-MF-ompa, modal omat24 | 10.6 | 13.5 | 11–15 | −5.5 | 0.98 | 0.95 | 20.8 / 0.92 | 8.2 / 0.98 | 14.9 / 0.95 | 17.0 / 0.88 | 13.4 |

### 4.3 (b) Per-host statistic Y_h and the dopant ranking

Y_h = mean first-shell E_b − mean far-site E_b, per dopant and host, with the rule of the evaluation E; Y is the mean over the hosts that count (Sr 8, Cl 7, Cs 7, GA 6). The same quartets and hosts enter for DFT and for every model.

| Model | Y(Sr), 8 hosts | Y(Sr), 7 hosts without m06 | Y(Cl), 7 hosts | Y(Cs), 7 hosts | Y(GA), 6 hosts | Y(Sr) − largest other Y | MAE of Y_h: Sr (7 hosts) | MAE of Y_h: Cl | MAE of Y_h: Cs | MAE of Y_h: GA | Sr ranked first with a margin above 50 meV |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **DFT (PBE)** | 123.7 | 141.4 | 0.9 | −21.4 | −13.2 | 122.7 | – | – | – | – | yes |
| MACE-MP-0 medium † | 159.4 | 169.9 | −6.2 | 27.1 | −6.0 | 132.3 | 28.5 | 11.8 | 48.4 | 7.9 | yes |
| MACE-MP-0b3 medium | 199.8 | 214.7 | 10.3 | 26.8 | −7.6 | 173.0 | 73.3 | 12.3 | 48.1 | 9.5 | yes |
| MACE-MPA-0 medium | 137.0 | 157.6 | −0.3 | 1.2 | 8.0 | 129.0 | 19.6 | 4.9 | 22.5 | 21.2 | yes |
| MACE-OMAT-0 medium | 146.1 | 156.1 | 3.1 | 28.9 | 2.9 | 117.2 | 14.8 | 4.6 | 50.2 | 16.1 | yes |
| MACE-MATPES-PBE-0 | 174.0 | 189.3 | 8.3 | 46.8 | −9.0 | 127.2 | 48.0 | 10.5 | 68.2 | 14.4 | yes |
| MatterSim v1.0.0 1M | 109.1 | 119.4 | 22.0 | 14.5 | 0.1 | 87.1 | 22.8 | 21.1 | 35.9 | 13.3 | yes |
| MatterSim v1.0.0 5M | 93.3 | 106.1 | 28.7 | −17.0 | 5.8 | 64.6 | 35.2 | 27.8 | 10.0 | 19.0 | yes |
| ORB v3 conservative-inf (mpa) | 121.7 | 134.7 | −3.0 | −18.6 | −11.7 | 124.7 | 6.6 | 3.9 | 7.3 | 2.3 | yes |
| ORB v3 conservative-inf (omat) | 130.9 | 146.3 | −0.7 | −18.6 | −12.2 | 131.6 | 4.9 | 2.3 | 8.6 | 3.2 | yes |
| SevenNet-0 (11Jul2024) | 150.8 | 160.7 | −1.7 | −18.2 | −3.6 | 152.6 | 19.4 | 4.1 | 11.0 | 9.6 | yes |
| SevenNet-l3i5 | 145.6 | 157.4 | 1.5 | −10.6 | 1.6 | 144.0 | 16.5 | 5.0 | 17.6 | 15.3 | yes |
| SevenNet-MF-0, modal PBE | 147.4 | 156.0 | 3.8 | −3.5 | 0.4 | 143.6 | 14.6 | 6.3 | 18.7 | 13.6 | yes |
| SevenNet-MF-ompa, modal mpa | 103.9 | 119.3 | 1.8 | −34.5 | −27.9 | 102.1 | 22.1 | 3.6 | 13.3 | 14.7 | yes |
| SevenNet-MF-ompa, modal omat24 | 108.0 | 122.9 | 2.3 | −29.0 | −27.6 | 105.7 | 18.5 | 3.4 | 9.9 | 14.4 | yes |

Y_h(Sr) per host:

| Model | m06 | m02 | m16 | m12 | m32 | m26 | m22 | m23 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **DFT (PBE)** | −0.4 | 155.0 | 116.5 | 114.3 | 133.9 | 166.5 | 158.3 | 145.2 |
| MACE-MP-0 medium † | 85.8 | 197.8 | 151.0 | 159.9 | 156.7 | 180.3 | 178.6 | 165.0 |
| MACE-MP-0b3 medium | 96.1 | 233.9 | 206.4 | 198.9 | 216.8 | 201.7 | 221.6 | 223.4 |
| MACE-MPA-0 medium | −7.8 | 193.2 | 122.4 | 136.8 | 138.3 | 209.4 | 169.8 | 133.6 |
| MACE-OMAT-0 medium | 75.7 | 175.7 | 141.6 | 118.4 | 152.6 | 175.3 | 163.0 | 166.4 |
| MACE-MATPES-PBE-0 | 66.9 | 219.6 | 174.1 | 157.7 | 189.6 | 199.6 | 204.3 | 180.5 |
| MatterSim v1.0.0 1M | 36.9 | 136.3 | 106.9 | 108.6 | 137.0 | 145.2 | 101.7 | 100.1 |
| MatterSim v1.0.0 5M | 3.7 | 122.3 | 86.9 | 85.3 | 107.5 | 136.2 | 105.8 | 99.0 |
| ORB v3 conservative-inf (mpa) | 30.7 | 146.6 | 111.8 | 103.9 | 131.0 | 163.1 | 145.2 | 141.8 |
| ORB v3 conservative-inf (omat) | 23.0 | 160.9 | 122.6 | 118.7 | 144.6 | 166.4 | 159.7 | 151.2 |
| SevenNet-0 (11Jul2024) | 81.5 | 177.9 | 146.4 | 134.2 | 157.0 | 181.6 | 171.1 | 157.0 |
| SevenNet-l3i5 | 63.2 | 173.5 | 145.1 | 135.9 | 149.6 | 195.1 | 159.2 | 143.4 |
| SevenNet-MF-0, modal PBE | 87.6 | 178.5 | 143.2 | 131.3 | 150.1 | 174.3 | 166.8 | 147.6 |
| SevenNet-MF-ompa, modal mpa | −3.4 | 135.9 | 102.1 | 92.7 | 108.3 | 143.8 | 131.5 | 120.7 |
| SevenNet-MF-ompa, modal omat24 | 4.3 | 140.0 | 104.2 | 96.7 | 110.7 | 149.5 | 133.8 | 125.1 |

In m06 the DFT value lies 142 meV below the mean of the other seven hosts, because the FA28 turn is present in the D+V cells and absent in the V cells. Every model shows a depression of the same sign; its size ranges from 68 to 165 meV.

### 4.4 (c) Energy differences between cells of the same composition

Cells of one host, one kind (V, D or D+V) and one dopant have the same composition and charge. Their energies were centred on the group mean for model and for DFT. The 19 vacancy cells of a host differ only in the region that was relaxed. Hosts other than m06 unless stated.

| Model | V cells: RMSE | V: Pearson | D cells: RMSE | D: Pearson | D+V cells: RMSE | D+V: Pearson | V cells, all 8 hosts: RMSE | FA28 turn, V cells of m06 | FA28 turn, far quartets of m06 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *DFT: SD of the centred energies (n) / turn energy* | 9.6 (133) | – | 32.7 (168) | – | 46.1 (168) | – | 23.0 (152) | −145.9 | −123.6 |
| MACE-MP-0 medium † | 8.7 | 0.44 | 21.4 | 0.77 | 25.7 | 0.85 | 14.8 | −61.7 | −60.4 |
| MACE-MP-0b3 medium | 5.2 | 0.85 | 44.0 | 0.58 | 45.3 | 0.74 | 8.3 | −100.7 | −66.4 |
| MACE-MPA-0 medium | 7.7 | 0.66 | 33.2 | 0.71 | 33.0 | 0.80 | 8.2 | −138.4 | −97.7 |
| MACE-OMAT-0 medium | 4.3 | 0.90 | 17.9 | 0.86 | 23.5 | 0.87 | 10.4 | −80.0 | −80.2 |
| MACE-MATPES-PBE-0 | 5.4 | 0.84 | 38.7 | 0.71 | 43.9 | 0.76 | 9.3 | −94.5 | −88.6 |
| MatterSim v1.0.0 1M | 8.1 | 0.56 | 25.5 | 0.73 | 29.0 | 0.81 | 10.1 | −102.9 | −87.4 |
| MatterSim v1.0.0 5M | 6.6 | 0.74 | 27.3 | 0.77 | 28.0 | 0.83 | 10.0 | −99.0 | −90.9 |
| ORB v3 conservative-inf (mpa) | 1.8 | 0.98 | 9.3 | 0.96 | 11.1 | 0.97 | 5.3 | −111.6 | −95.7 |
| ORB v3 conservative-inf (omat) | 2.6 | 0.96 | 14.5 | 0.91 | 16.4 | 0.94 | 3.7 | −128.6 | −108.1 |
| SevenNet-0 (11Jul2024) | 4.1 | 0.91 | 19.9 | 0.83 | 23.4 | 0.89 | 11.7 | −71.3 | −67.0 |
| SevenNet-l3i5 | 3.9 | 0.93 | 22.2 | 0.76 | 25.6 | 0.85 | 10.8 | −76.2 | −61.7 |
| SevenNet-MF-0, modal PBE | 5.2 | 0.84 | 23.7 | 0.79 | 25.2 | 0.86 | 13.8 | −58.8 | −62.4 |
| SevenNet-MF-ompa, modal mpa | 2.7 | 0.96 | 17.0 | 0.86 | 18.1 | 0.92 | 7.1 | −100.5 | −89.8 |
| SevenNet-MF-ompa, modal omat24 | 2.7 | 0.96 | 16.1 | 0.88 | 17.2 | 0.93 | 7.8 | −95.3 | −87.8 |

FA28 turn of m06. "V cells": mean energy of the 4 vacancy cells in which FA28 has turned (A28, X49, X53, X90) minus the mean of the 15 in which it has not. "Far quartets": E_b of the far quartet whose D+V cell carries the turn minus E_b of the other far quartet of the same dopant, averaged over Cl, Cs and GA. The DFT values are −145.9 and −123.6 meV; the first reproduces the −146 meV of the m06 diagnosis, the second is defined here and differs slightly from the −127 meV quoted there.

### 4.5 (d) Forces

RMSE per Cartesian component in meV/Å against the DFT forces, over all 126008 atoms of the 544 cells.

| Model | RMSE all atoms | RMSE free atoms | RMSE fixed atoms | H | C | N | I | Pb | Pearson | RMS of the model's own forces, free atoms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| *null (zero forces) = RMS of DFT forces* | 78 | 81 | 77 | 74 | 94 | 119 | 39 | 75 | – | 0 |
| MACE-MP-0 medium † | 78 | 81 | 77 | 74 | 97 | 121 | 36 | 63 | 0.11 | 2 |
| MACE-MP-0b3 medium | 51 | 54 | 50 | 47 | 61 | 64 | 42 | 56 | 0.76 | 67 |
| MACE-MPA-0 medium | 62 | 67 | 60 | 37 | 103 | 105 | 41 | 50 | 0.66 | 72 |
| MACE-OMAT-0 medium | 158 | 160 | 158 | 63 | 368 | 272 | 27 | 31 | −0.03 | 132 |
| MACE-MATPES-PBE-0 | 50 | 51 | 49 | 54 | 61 | 34 | 47 | 48 | 0.81 | 83 |
| MatterSim v1.0.0 1M | 94 | 96 | 94 | 71 | 48 | 185 | 43 | 80 | 0.28 | 80 |
| MatterSim v1.0.0 5M | 101 | 104 | 100 | 109 | 62 | 165 | 38 | 53 | 0.67 | 138 |
| ORB v3 conservative-inf (mpa) | 26 | 27 | 26 | 26 | 38 | 37 | 14 | 19 | 0.94 | 72 |
| ORB v3 conservative-inf (omat) | 45 | 45 | 44 | 24 | 71 | 86 | 18 | 24 | 0.86 | 90 |
| SevenNet-0 (11Jul2024) | 45 | 48 | 44 | 39 | 51 | 73 | 29 | 36 | 0.82 | 70 |
| SevenNet-l3i5 | 56 | 58 | 56 | 42 | 139 | 53 | 33 | 38 | 0.78 | 91 |
| SevenNet-MF-0, modal PBE | 60 | 62 | 59 | 58 | 87 | 83 | 35 | 39 | 0.69 | 75 |
| SevenNet-MF-ompa, modal mpa | 39 | 40 | 38 | 41 | 44 | 48 | 30 | 22 | 0.87 | 70 |
| SevenNet-MF-ompa, modal omat24 | 43 | 44 | 42 | 44 | 46 | 63 | 28 | 21 | 0.84 | 69 |

The first row is the predictor that returns zero force. See caveat 3.1(1) for the MACE-MP-0 medium row. MACE-OMAT-0 has small errors on I and Pb and very large ones on C and N; ORB v3 (omat) shows the same pattern more weakly, and both MatterSim models have their largest error on N. A plausible reading is a shifted equilibrium geometry of the formamidinium C–N framework in these models, which would matter for any relaxation or dynamics with them; this was not tested.

## 5 Assessment

Working criterion: about 20–30 meV on E_b and on the FA-turn energy.

| Model | Raw E_b: RMSE | Far-referenced e_h: RMSE | Y(Sr) − DFT, 7 hosts | Largest abs(Y − DFT) of Cl, Cs, GA | FA28 turn − DFT, V cells | FA28 turn − DFT, far quartets | Force RMSE (meV/Å) | e_h ≤ 20 | e_h ≤ 30 | both turn errors ≤ 30 | raw E_b ≤ 30 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MACE-MP-0 medium † | 44.5 | 36.0 | +28.5 | 48.4 | +84.2 | +63.2 | 78 | no | no | no | no |
| MACE-MP-0b3 medium | 46.8 | 42.7 | +73.3 | 48.2 | +45.3 | +57.2 | 51 | no | no | no | no |
| MACE-MPA-0 medium | 38.5 | 27.2 | +16.3 | 22.5 | +7.5 | +25.8 | 62 | no | yes | yes | no |
| MACE-OMAT-0 medium | 36.5 | 28.6 | +14.8 | 50.2 | +65.9 | +43.4 | 158 | no | yes | no | no |
| MACE-MATPES-PBE-0 | 43.4 | 43.5 | +48.0 | 68.2 | +51.4 | +35.0 | 50 | no | no | no | no |
| MatterSim v1.0.0 1M | 40.0 | 35.3 | −22.0 | 35.9 | +43.0 | +36.1 | 94 | no | no | no | no |
| MatterSim v1.0.0 5M | 34.1 | 33.1 | −35.2 | 27.8 | +46.9 | +32.6 | 101 | no | no | no | no |
| ORB v3 conservative-inf (mpa) | 30.9 | 8.9 | −6.6 | 3.9 | +34.3 | +27.9 | 26 | yes | yes | no | no |
| ORB v3 conservative-inf (omat) | 31.0 | 9.5 | +4.9 | 2.7 | +17.3 | +15.4 | 45 | yes | yes | yes | no |
| SevenNet-0 (11Jul2024) | 29.3 | 17.5 | +19.4 | 9.6 | +74.6 | +56.6 | 45 | yes | yes | no | yes |
| SevenNet-l3i5 | 33.5 | 21.8 | +16.0 | 14.8 | +69.7 | +61.9 | 56 | no | yes | no | no |
| SevenNet-MF-0, modal PBE | 32.3 | 22.1 | +14.6 | 17.8 | +87.2 | +61.2 | 60 | no | yes | no | no |
| SevenNet-MF-ompa, modal mpa | 24.1 | 15.2 | −22.1 | 14.7 | +45.4 | +33.7 | 39 | yes | yes | no | yes |
| SevenNet-MF-ompa, modal omat24 | 23.5 | 13.5 | −18.5 | 14.4 | +50.7 | +35.7 | 43 | yes | yes | no | yes |

1. **Raw E_b.** No model is within 20 meV. SevenNet-MF-ompa (both channels) and SevenNet-0 are within 30 meV. For ORB v3 the raw error (31 meV) is mostly the far-site offset of 3.2: its site-to-site correlation with DFT within each dopant is 0.91–1.00.
2. **Far-referenced E_b.** ORB v3 conservative-inf (mpa and omat) meet the criterion with a margin (RMSE 8.9 and 9.5 meV; largest error on any Y 3.9 and 2.7 meV for Cl, Cs, GA and −6.6 and +4.9 meV for Sr). SevenNet-MF-ompa and SevenNet-0 are within 20 meV in RMSE but miss the Sr repulsion by about 20 meV (−22.1, −18.5 and +19.4 meV). All MACE and MatterSim models are outside 20 meV; MACE-MPA-0, MACE-OMAT-0, SevenNet-l3i5 and SevenNet-MF-0 are between 20 and 30 meV.
3. **FA-turn energy.** ORB v3 (omat) and MACE-MPA-0 are within 30 meV on both measures; MACE-MPA-0 is the closest on the vacancy cells (+7.5 meV) but has Y errors of up to 22.5 meV for Cs and GA and a force RMSE of 62 meV/Å. ORB v3 (mpa) is within 30 meV on one and at +34.3 meV on the other. All SevenNet variants underestimate the turn by 34–87 meV. This is one conformational event in one host; it is a weak basis for a general statement about FA energetics.
4. **Screening further dopants.** For a far-referenced first-shell screen of isovalent substituents on the Pb, I and FA sites, ORB v3 conservative-inf is accurate enough on this evidence to rank candidates and to estimate Y to roughly 10 meV *at MACE-MP-0 geometries*. Two things are untested: whether its own relaxed geometries give the same answer (caveat 3.1(2)), and its accuracy for elements and charge states outside the four dopants. A raw (not far-referenced) association energy from any of these models inherits the unexplained offset of 3.2.
5. **Finite-temperature sampling.** Not established for any model. The supporting evidence for ORB v3 is indirect: the lowest force RMSE (26 meV/Å for mpa against a DFT force RMS of 78 meV/Å) and the best same-composition energy differences (RMSE 2–16 meV). The set has no thermal configuration, no barrier and no FA rotation path, and for the omat variant the C and N force errors (71 and 86 meV/Å) are larger than for the mpa variant.
6. **MACE-MP-0 medium as geometry generator.** Among the 14 models it is in the lower half on far-referenced E_b and has the largest or second-largest error on the FA turn. DFT forces on its stationary points are 78 meV/Å RMS. On this evidence a better geometry generator is likely to be available; test 2 of section 6 would show whether it is.

## 6 Tests that would confirm or refute the candidates

Costs use the campaign ledger of c3b (203.78 node-hours for 544 single points, about 0.37 node-hours each); they are estimates, and node time needs the user's approval.

1. **Existing DFT-relaxed quartet (no new DFT).** Evaluate the candidates on the constrained-DFT-relaxed geometries of the hinge quartet (host m30, Sr on Pb136; DFT E_b 132.27 meV relaxed against 120.48 meV at the MACE geometry, values of the S3a hinge note, not recomputed here). Pass: model E_b within 20 meV of 132.27 meV on the DFT-relaxed geometries, and the model reproduces the DFT energy change of each cell between the two geometries to within 20 meV. This needs the c2 relaxation files, which are not part of the c3b archive.
2. **Self-consistent test at the candidate's own minima (new single points).** Relax a subset with the candidate under the unchanged protocol and run DFT single points on the result. Suggested subset: hosts m06, m02 and m26, dopants Sr and Cs (28 cells per host, 84 single points, about 31 node-hours). Pass, all four: (i) the DFT energy of each cell is lower at the candidate's geometry than at the MACE-MP-0 geometry; (ii) the RMS DFT force on free atoms falls from 81 meV/Å to below 40 meV/Å; (iii) the candidate's e_h agrees with the DFT e_h on its own geometries within 20 meV RMSE and Y_h(Sr) within 20 meV per host; (iv) in m06 the candidate completes the FA28 turn in all 19 vacancy cells, so that Y_h(Sr, m06) joins the other hosts.
3. **DFT-relaxed geometries (decisive, expensive).** Constrained DFT relaxation (the A2 tier of the project) of two or three quartets started from the candidate's geometries: one Sr first-shell quartet in a host other than m30, one Cl site of the "collapsed" kind, one far quartet. The hinge quartet cost about 40 node-hours from a MACE-MP-0 start. Pass: |E_b(candidate, own geometry) − E_b(DFT, DFT-relaxed geometry)| ≤ 20 meV for each quartet, displacement between the two minima below 0.1 Å for inorganic atoms and FA rotation below 10°.
4. **Thermal configurations (needed before any sampling).** Run 300 K molecular dynamics of one vacancy cell and one Sr D+V cell with the candidate, take about 100 decorrelated frames, and run DFT single points (about 37 node-hours). Pass: force RMSE below about 60 meV/Å and RMSE of relative energies below about 1 meV per atom, with no drift or unphysical event in the trajectory. Add a rigid scan or nudged-elastic-band path of the FA28 turn with DFT energies at 5–7 images to test a barrier rather than two end points.
5. **Each new dopant class.** Before a screen relies on the model for a new class (other B-site cations, other halides or pseudohalides, aliovalent ions), one first-shell and one far DFT quartet per class in two hosts.

## 7 What was not run, and deviations

1. No reduction of the data: every model in the table was evaluated on all 544 cells; no cell, quartet or host was dropped or subsampled.
2. MACE-MH-1 was not run. It is outside the requested list; I intended to add it, and the download step was declined by the user. It was not retried.
3. Within the requested families only these variants were run: MACE medium models; MatterSim v1.0.0 (1M and 5M); ORB v3 conservative-inf (not the direct or 20-neighbour variants, not ORB v2); SevenNet-0, -l3i5, -MF-0 (PBE channel) and -MF-ompa (both channels; not SevenNet-omni).
4. Additions to the requested metrics: the far-referenced value e_h(j) (4.2), the far-site means, and the host bootstrap intervals.
5. Process limit: the production runs were one process with 4 threads at a time. Short tests (1–3 cells, 1–2 threads) of the SevenNet, MatterSim and ORB calculators, and an independent recomputation of one ORB quartet (7 cells, 1 thread), ran while a production run was active.
6. Platform events: the background job for SevenNet, MatterSim and ORB ended as "aborted" once, immediately after the declined step; it was restarted after the user approved this. One editing command was refused by the command screen as too complex and was applied with the file editor instead.
7. The training-data column of the model table is taken from the model documentation and file names and was not verified.
8. Check of the central result: the ORB (mpa) E_b of the four m02 Sr quartets was recomputed in a fresh process from the original `relaxed.extxyz` files of the archive, which contain no DFT quantity, and agrees with the stored values to the printed 10⁻⁴ meV.

## 8 Files

- [mlip_benchmark_quartets.csv](mlip_benchmark_quartets.csv) — one row per quartet and model: flags, DFT and model E_b, error, DFT and model e_h(j), the four work identifiers.
- [mlip_benchmark_cells.csv](mlip_benchmark_cells.csv) — one row per cell: identifiers, hashes, DFT energy, MACE record energy, DFT force statistics, and for each model the energy (eV) and the force RMSE against DFT.
- [mlip_benchmark_parity.png](mlip_benchmark_parity.png) — the figure above.
- [mlip_benchmark_scripts.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L420) — scripts 01–06, the report template, the two reused project scripts, the sha256 list of the model files and `RUN.md` with the commands.
- [mlip_benchmark_metrics.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L421) — metric tables behind sections 4 and 5 (`metrics_*.csv`, `tables/*.md`, `values.json`, `model_meta.json`).
- [mlip_benchmark_predictions.tar.gz](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv#L422) — raw model outputs (`pred_<model>.npz` with energies and forces, `pred_<model>.json` with model file, sha256, versions and timing); about 2.5 CPU-hours to regenerate.
