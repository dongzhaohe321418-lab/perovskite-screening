# Dopant association and iodide-vacancy migration in FA₀.₉₅Cs₀.₀₅PbI₃

> **Update, 25 December 2026.** The three figures were redrawn and corrected: [`figures-2026-12-25/`](figures-2026-12-25/). The main change
> is Figure 3, which now uses the DFT energy of a vacancy between two Na and includes the vacancies that compensate the Na charge. The
> fourth row of the table below describes the older model and is superseded. The studies that
> followed, with their results and inputs, are in [`studies-2026-12/`](../studies-2026-12/). **Every Na result here is for Na on the Pb site.** With dispersion
> about half of the Na sits there (51 to 99 % in PBE alone); the rest is interstitial and repels the vacancy ([study 06](../studies-2026-12/06-site-check/)). **The migration barriers below are superseded** by DFT at true saddle
> points ([study 02](../studies-2026-12/02-true-saddles/)). The text below is that of 3 December except where marked.

> **Caution, 27 December 2026 (updated 29 December).** Na is superseded: −56 meV instead of −132 at better positions, and Figure 3 is withdrawn ([study 11](../studies-2026-12/11-na-better-geometries/)). The energies of charged dopants here and in the subfolders (Na, Na pairs, Bi, La, Y and the other charged elements) are probably too large, because the atoms were held where a potential had placed them. Sr is not affected in this way. [Details](../../../RESULTS_INDEX.md#caution-of-27-december-2026).

Research snapshot, 3 December 2026. The calculations ask whether a Pb-site dopant changes where a positively charged iodide vacancy prefers to sit and how difficult it is for the vacancy to hop. Static association and migration use different energy references. The three figures show which comparison each calculation supports. [Figures of 3 December (three-page PDF)](main-figures/main_figures.pdf) · [Detailed captions and assumptions (中文)](main-figures/figure_notes.md)

| Question | Result and scope | Evidence |
|---|---|---|
| Which dopants favour a first-shell vacancy? | Across four host configurations, the mean first-shell association energy relative to the far sites was −131.8 meV for Na, +138.1 meV for Sr and +209.0 meV for Bi. Each element retained its sign in all four hosts. Sr exceeded Bi in m26. These are PBE single-point energies on potential-relaxed geometries, with a vacancy reference matched to each local region. | [Four-host data](main-figures/source_data/Na_Sr_Bi_four_hosts.csv) |
| Does Sr raise the barrier beyond its first shell? | On m00p0, a seven-image climbing-image NEB converged for both the host and second-shell Sr at 0.05 eV/Å. The symmetric barriers were 413.24 and 406.74 meV respectively, a change of −6.51 meV. The 0.02 eV/Å continuation stopped before either band converged. Single points on four ORB paths across three hosts gave second-shell minus far-site shifts of −9.39 to −2.27 meV. The m00p0 NEB began on one of those paths. The calculations provide no evidence for an increased barrier on the tested second-shell hops. *(25 December: the sign of the shift is not established either; with FA held fixed it is +3.5 and +2.1 meV. Only its size, below 7 meV, is supported. 26 December: the barrier tops were not true saddle points. In DFT at true saddles the four barriers fall from 414, 234, 269 and 325 to 225, 177, 250 and 293 meV, and the limit on the Sr shift becomes 14 meV; [study 02](../studies-2026-12/02-true-saddles/). [Details](figures-2026-12-25/README.md))* | [Barrier comparisons](main-figures/fig2_barrier_values.csv) · [Converged image profiles](sr-outer-shell/m00_stage2_paired_profiles.json) · [QE band files](qe/m00-converged-NEB.tar.gz) |
| Does a neighbouring Na pair stabilise a vacancy more than two single Na substitutions? | For one pair flanking I127 in m02, the double-Na association was −523.31 meV. The two site-matched single-Na associations summed to −297.85 meV, leaving −225.46 meV of additional stabilisation. A common vacancy reference gave −236.83 meV. *(26 December: repeated in three more hosts; the additional stabilisation is −213, −206 and only −79 meV, so its size depends on the host. [Study 01](../studies-2026-12/01-two-na-pairs/))* Inferring a material trap depth would require a distant vacancy in the same double-Na composition and direct structural relaxation. | [Ten-energy audit](main-figures/double_Na_audit.md) · [Energy cycle](main-figures/double_Na_cycle.csv) |
| How much extra vacancy concentration could offset Na trapping? | *(Superseded 25 December by [Figure 3](figures-2026-12-25/README.md): with the DFT pair energy, free vacancies exceed the native content once 3.3 to 4.6 % (three hosts) or 0.8 to 3.1 % (host m26) of the charge of 1 % random Na is compensated by vacancies, for assumed native contents of 10⁻⁵ to 5 × 10⁻⁵ per formula unit; more native vacancies raise this share. The ratios here assume one of two pair rules, neither of which matches the DFT value.)* At 300 K and 1% random Na on B sites, the fixed-saddle, dilute-vacancy model requires 4.24 times the reference vacancy concentration for saturating binding, or 6.89 times for additive binding. These are conditional equal-conductivity thresholds. The geometric capacity of double-Na sites scales as 3x² per formula unit. | [Thresholds](main-figures/fig3_thresholds.csv) · [Capacity](main-figures/fig3_capacity.csv) |

## Further experiments

| Study | Evidence |
|---|---|
| Thirteen batches of Quantum ESPRESSO inputs and outputs, including the iodide-interstitial pilot, the m02 substitution series, blind predictions and the 50/400 versus 80/640 Ry cutoff check | [Raw batches](qe/) · [Per-batch readings and prediction records](dft-readings/) · [Independent cutoff check](sr-outer-shell/batch13_independent_cutoff.json) |
| The m06 FA reorientation, repaired Sr association (+140.08 meV on that host) and the competing Cl geometries | [Diagnosis and geometry tests](science/m06-and-cl/) · [DFT results](science/m06_repair/) · [ORB comparison](science/orb-tier/) |
| Zero-shot comparison of 14 interatomic potentials on 544 fixed DFT geometries from eight hosts | [Benchmark report](science/mlip-benchmark/MLIP_ZEROSHOT_BENCHMARK.md) · [Tables and parity plot](science/mlip-benchmark/) |
| Substitution and interstitial configurations, charge assignments, geometry checks and Newton estimates of relaxation energies | [Design and successive tranches](science/substitution-design/) · [Geometry tables](science/defect-geometries/) · [Hessians and estimates](science/newton/) |
| Sr shell dependence and the effect of assumed dopant and vacancy distributions on transport | [Sr structures and checks](sr-outer-shell/) · [ORB bands with free FA, tranche A](sr-outer-shell/NEB_ORB_TRANCHE_A.md) and [B](sr-outer-shell/NEB_ORB_TRANCHE_B.md) · [Shell sensitivity](sr-shell-sensitivity/) · [Transport pilot](transport-pilot/) · [Transport review](transport-review/) · [Lattice model](science/transport/) · [Defect chemistry](science/defect_chem/) |

## Reproduce the figures and double-Na audit

From this directory, run the commands below. The energy audit uses the Python standard library and the deposited QE outputs. The figure script also requires NumPy, Matplotlib and SciencePlots. It writes the figures and tables beside the script.

```sh
python3 main-figures/audit_na.py
python3 main-figures/figures.py
```

The earlier Newton scripts accept `MACE_MODEL_PATH` for the original MACE weights and `C3B_ROOT` for the extracted c3b data used by the single-point script. Historical reports retain the scope of their own calculation. The [joint figure review](main-figures/Claude_Science_review.md) and final captions document subsequent corrections.

## Proposed direct relaxations

*(25 December: superseded by the current plan of eight runs plus at most one spare in [`07-m30-relaxation/`](../studies-2026-12/07-m30-relaxation/), which start from the relaxed Sr cells and use the archived far-site vacancy reference under a stated check.)*

The m30 Na/Bi plan comprises four near-site doped structures, one replacement far-site vacancy reference and four far-site doped structures. The former far-site vacancy reference failed the FA orientation check. Assuming the replacement passes on the first attempt, the estimate is 80.4 hours of calculation on 64 cores, about ¥1,448 at the historical rate of ¥18/hour. These calculations are proposed. [Configurations, checks, timings and costs](main-figures/relaxation_plan.md)

The complete [private Claude Science release](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/releases/tag/2026-12-03) preserves all 939 registered versions of 762 artifacts, including historical drafts, original calculation bundles and the stopped NEB checkpoints in `tight002_final.tgz`. The [catalogue](https://github.com/dongzhaohe321418-lab/perovskite-screening-science-archive/blob/main/artifact_versions.csv) maps each version to its archive member and SHA-256 digest. Access follows the private repository permissions.
