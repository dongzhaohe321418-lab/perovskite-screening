# 09. Can a little La or Y lower the number of vacancies?

> **Caution, 27 December 2026.** How much La or Y dissolves was computed with atoms placed by a potential and may change once they can move; the size of the change is not known. The limit of 4.5 times follows from charge balance and does not depend on it. [Details](../../../../RESULTS_INDEX.md#caution-of-27-december-2026).

**Answer (DFT energies in a defect model, two hosts): only a little.** At 0.1 % La the number of iodide vacancies falls 4.5 times at best, and 1.3 times if the film starts with many. The goal was ten times. By the rules fixed beforehand ([`PRESPEC.md`](PRESPEC.md)) the verdict is **"depends on dispersion"**:
"not settled" in PBE, "drop" with dispersion, for La and Y in both hosts.

**Idea.** La³⁺ or Y³⁺ on a Pb²⁺ site adds one positive charge. To stay neutral, the crystal should then hold fewer positively charged iodide vacancies.

| 400 K, PbI₂ chemical potential −0.1 eV | La, m02 | La, m26 | Y, m02 | Y, m26 |
|---|---|---|---|---|
| dissolves, % of Pb: PBE | 0.36 | 0.61 | 0.007 | 0.021 |
| dissolves, % of Pb: with dispersion | 0.003 | 0.005 | 0.004 | 0.010 |
| vacancies fall by, from 4.9 × 10⁻⁵ per Pb: PBE | 4.5 | 4.5 | 1.4 | 2.1 |
| the same with dispersion | 1.1 | 1.3 | 1.2 | 1.6 |
| vacancies fall by, from 1.1 × 10⁻³ per Pb: PBE | 1.3 | 1.3 | 1.0 | 1.0 |
| the same with dispersion | 1.0 | 1.0 | 1.0 | 1.0 |

The dose is 0.1 % of Pb, or what dissolves if that is less. The two starting numbers are the ends of the measured range of mobile ions; the model's own number (10⁻⁸ to 10⁻⁷ in PBE, below 10⁻⁹ with dispersion) is far too low and is not used for the conclusion. (At that number the central PBE reading for La would have been "go on"; the variations required by the rules turn it into "not settled".) With less PbI₂ (−0.2 eV) more
dissolves, and with dispersion the fall from 4.9 × 10⁻⁵ is then 3.4 to 4.5 times; with more PbI₂ (0 eV) almost nothing does ([`la_y_table.csv`](la_y_table.csv)).

**Why so little.** Pb vacancies (charge −2) take up nearly all the extra charge, one for every two dopants. The number of iodide vacancies then falls only with the square root of the dose. In this model that limits the gain whatever the functional: ten times fewer, starting from 4.9 × 10⁻⁵, would need about 0.5 % dissolved dopant.

**What triggers "drop" with dispersion.** Free iodide interstitials rise above the model's own, very low number of mobile defects. At 10⁻⁷ to 4 × 10⁻⁷ per Pb they stay far below the measured ion content. The dopant does not hold the interstitial in the one arrangement tested (−0.01 to −0.02 eV).

**A correction, made after the first reading.** The first version of the reading script took the energy of a LaI₃ or YI₃ cell as that of one formula unit. These cells hold two (8 atoms). It gave an impossible solubility of 10⁻²⁶⁰ and was corrected; no rule, threshold or energy changed.
`check_dft.py` now counts the formula units from the raw outputs: PbI₂ 1, CsI 1, LaI₃ 2, YI₃ 2.

**Limits.**
- Equilibrium at 400 K; films form out of equilibrium. The dopant is assumed to sit on the Pb site. No clusters, surfaces or grain boundaries.
- Atoms placed by MACE-MP-0, not relaxed in DFT. Dispersion (D3(BJ)) at fixed geometry. How much dissolves changes by up to a factor of about 120 with it.
- The two LaI₃ relaxations ran out of time. Their energies are single points at the last geometry.

**Check it.** `python ../check_dft.py` recomputes the table from raw outputs and public energies. The dispersion energies ([`d3_energies_eV.json`](d3_energies_eV.json)) need the dftd3 package and are read, not recomputed.

**Files.** [`RESULT.md`](RESULT.md) (reading by the rules), `lay_result.json`, `outputs/` (14 converged runs and the two unfinished LaI₃ relaxations), `inputs/`, `followup/` (inputs of the last six runs), `scripts/` (`analyse_lay.py` is the reading; the others are a record). The m02 cells of La and Y on Pb
are in batches b9 and b10 of [`qe/`](../../defect-transport-2026-12/qe/).
