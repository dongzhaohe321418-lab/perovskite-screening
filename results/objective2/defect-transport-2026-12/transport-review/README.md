# Transport follow-up, 26 November 2026

Claude Science identified a 3.92-sample-standard-error discrepancy in the saturated trap results at L=128. Both groups subsequently recovered the original dopant counts. The corresponding statement in the original pilot report has been corrected.

## Replication of the trap calculation

The experiment used 300 K, 1% nominal B-site substitution, single-neighbour energy −0.2 eV and a fixed saddle. Each L=128 cell contains 2,097,152 B sites. Counts include each B–B link once. For K dopants and P adjacent dopant pairs, 6K−2P links have exactly one dopant neighbour. This identity gives a second implementation of the site partition sum. It reproduced all 64 archived diffusion ratios from the original 32 layouts within 2×10⁻¹⁵.

| Layout ensemble | Layouts | Mean dopant count | Mean double-neighbour count | Mean saturated D/D₀ | Sample standard error |
|---|---:|---:|---:|---:|---:|
| Original Bernoulli | 32 | 21051.66 | 634.69 | 0.02140205 | 0.00002011 |
| Fresh Bernoulli | 128 | 20971.19 | 626.49 | 0.02148189 | 0.00001323 |
| Fixed count | 128 | 20972 | 633.72 | 0.02148125 | 0.00000037 |

The Bernoulli bulk value is 0.02148096. Excess dopants in the original layouts account for the direction and approximate magnitude of the shift. Claude Science obtained 0.021457 and 0.021458 using two further independent sets of 32 Bernoulli layouts. The original fixed-saddle bulk model gives a slowdown of 46.55 with saturation and 570.8 with additive pair energies. Determining the energy of a vacancy between two dopants remains a materials question.

## Paired first-shell barrier calculation

Every row below uses the cubic X sublattice, one vacancy, a first-shell shift of +0.124 eV per B-site dopant and T=300 K. The base saddle follows the higher endpoint energy. We added 0.10 eV on edges that turn around a doped B site (shared B), or on any edge with either endpoint in the dopant's first shell (either endpoint). Each group uses eight distinct fixed-count layouts, with all three barrier models evaluated on each layout. The table gives arithmetic means of the individual cell diffusivities normalised to the pristine value.

| L | Actual B-site count | Base | Shared B | Either endpoint | Layout SD, either endpoint |
|---:|---:|---:|---:|---:|---:|
| 10 | 10/1000 | 0.98349 | 0.98326 | 0.98313 | 0.00020 |
| 10 | 50/1000 | 0.91799 | 0.91681 | 0.91616 | 0.00149 |
| 12 | 17/1728 | 0.98377 | 0.98354 | 0.98341 | 0.00022 |
| 12 | 86/1728 | 0.91825 | 0.91709 | 0.91643 | 0.00070 |

At approximately 5% substitution and L=12, first-shell repulsion under the base rule gives 8.17% slowing relative to the pristine lattice. Extending the 0.10 eV increment to every edge touching a first-shell site adds 0.18 percentage points. This small increment is consistent with vacancies already avoiding these sites under the base rule. All 32 layouts passed the paired monotonicity check. Both cell sizes gave similar means, with slightly different realised compositions. The tests cover first-shell random substitutions and the stated saddle family. Real migration barriers, longer-range perturbations, defect concentrations and changes in device lifetime require separate evidence.

## Reproduction

Run `python3 experiment.py` in this folder with NumPy and SciPy available and retain the neighbouring transport-pilot folder containing the archived reference rows. The output files record per-layout counts, individual G, Z and D, solver residuals and seed indices. The network implementation uses the function definitions from the previous independent Codex pilot. The reference implementation was previously cross-checked against Claude Science's solver.
