# Which additives keep iodide in place? A computational study of FA₀.₉₅Cs₀.₀₅PbI₃

Perovskite solar cells age partly because iodide ions move, and they move through missing iodides (vacancies). This project calculates how
additives and strain change where a vacancy sits and how easily it hops. The aim is a more stable cell.

**This README is a navigation page only.** The short answers below repeat [`RESULTS_INDEX.md`](RESULTS_INDEX.md), which gives the scope, the sources and
the limits of each. Updated 29 December 2026.

## How sure is each result?

| level | meaning |
|---|---|
| **DFT** | energies from density-functional theory (PBE). The atoms were placed by an interatomic potential and not relaxed in DFT, unless stated. For Na on the Pb site the potential was corrected with DFT forces |
| **Potential only** | from a machine-learned potential. Not confirmed by DFT unless stated; the number may change |
| **Lattice model** | a random-walk calculation with stated input energies |

**Two assumptions hold everywhere.** (1) The dopant sits on the Pb site. For Na this holds for about half of it (result 3). For Sr it holds, unless the film also has about 1 % of other dopants with charge −1 (below). For the other dopants it has not been tested. (2) The crystal is
perfect apart from the defects studied: no grain boundaries, no surfaces.

**One limit of the method.** PBE leaves out dispersion forces. Tested by adding them at fixed geometry: the attraction or repulsion between interstitial Na and a vacancy moved by
at most 74 meV, and the gain from 1 % compression from 40 to 37 meV. But the cost of making a vacancy rose by 0.40 to 0.52 eV. So results on *how many* vacancies form are much less certain than results on *where* they sit. For the other dopants this has not been tested.

> **Caution, 27 December 2026 (updated 29 December): the energies of Bi, La and Y are probably too large.** They were computed with the atoms held where a potential had placed them. For Na this is now corrected: at better positions, 48 DFT runs give less than half of the old attraction (−56 instead of −129 meV), and the values below are the new ones.
> For Bi, letting atoms move in DFT in one host reduced the repulsion from +222 to +134 meV; the second value has a reservation, because one reference cell failed a validity check. An estimate, which is not DFT, points the same way for La and Y. **The Sr result stands:** it rests on eight hosts, with all atoms moving at 300 K (result 7). [What is affected and how sure this is](RESULTS_INDEX.md#caution-of-27-december-2026).

## Main results

### 1. Charge decides whether a dopant on the Pb site attracts the vacancy (DFT)

For a dopant next to the vacancy, compared with one far away: Na (−1) attracts it by 56 meV [95 % interval 28 to 84]. Bi (+1) repels it by 209 meV [159 to 259]. Sr (0) also repels it, by 138 meV [96 to 180], but other neutral elements go either way. Four arrangements of the
crystal ("hosts"). *Caution: the size for Bi is probably too large (see above); that for Sr stands.* The order of Sr and Bi is not resolved. One
charged element, In (+1), did not fit the trend and was set aside after its value was seen ([details](figures/README.md)).

![Binding of the vacancy to dopants](figures/fig1_dopant_binding.png)

### 2. Two Na hold a vacancy more strongly than one, but whether Na slows iodide is not settled (DFT)

At the improved positions a Na pair adds 30 to 182 meV of binding, depending on the host. FA and Cs were held fixed, so the size for a single host is uncertain by some tens of meV.

**Withdrawn on 29 December 2026:** the limit of 1 to 5 % of the Na charge, above which Na would add mobile vacancies, and the statement that Na traps vacancies strongly. Both rested on the old, too large Na energies and depend on them exponentially. By the rules fixed before the new runs they are removed, not replaced ([study 11](results/objective2/studies-2026-12/11-na-better-geometries/)).

![Na and Na pairs, before and after](figures/fig2_two_na.png)

### 3. With dispersion, half of the Na sits on the Pb site and balances the other half (DFT)

| method | Na on the Pb site | vacancies per dissolved Na |
|---|---|---|
| PBE without dispersion | 51 to 99 %, by host and PbI₂ content | 0.03 to 0.99 |
| PBE with dispersion, three methods | 50 %; up to 56 % in m02 with D4 | below 0.01; up to 0.12 in m02 with D4 |

The other half sits between the lattice sites, has the opposite charge, and repels the vacancy (the size of this repulsion is from the old positions and may change). So Na in equilibrium creates few vacancies (with dispersion they balance below 0.8 % of the charge of Na on Pb in 33 of 36 cases, and 1 to 21 % in m02 with one method), but only half of it can attract one. A share of 50 % is what charge balance gives; it is not a preference for the Pb site.
This rests on dispersion being included, and holds for equilibrium at 400 K. A real film may differ. How much Na dissolves cannot be given: it changes by orders of magnitude with the method.

![Site of Na](figures/fig8_na_site.png)

**Sr is different (DFT, four methods, four hosts).** As the only dopant, more than 99.99 % of the dissolved Sr sits on the Pb site, so the Sr results stand. One exception: with 1 % Sr and 1 % of fixed acceptors (dopants with charge −1 that do not balance themselves), 20 to 50 % of the Sr moves between the
lattice sites once dispersion is included. About one per cent of Sr could dissolve, but this is an upper limit: competing phases such as CsSrI₃ are left out.

![Site of Sr](figures/fig9_sr_site.png)

### 4. Beyond its nearest neighbours, Sr hardly changes the barrier; for Bi this is undecided (DFT)

Sr: every shift of the symmetric barrier (saddle minus the mean of both ends) is below 14 meV, and one-way barriers move by up to 24 meV. Both are less than the thermal energy (26 meV at 300 K). The barriers themselves are 177 to 293 meV. Older values of 234 to 414 meV were read at points that were not true saddles and are superseded.

Bi: the mean shift is +7 meV [−15, +29] at about 7 Å and +5 meV [−58, +68] at about 10 Å, so none is shown and none is excluded. Single hops move by up to 49 meV in either direction, so a dopant effect read from one hop can mislead.

![Sr and the barrier](figures/fig3_sr_barriers.png)

### 5. Squeezing the crystal raises the barrier (DFT)

1 % compression in all directions: +40 meV [37, 42]. 1 % stretch: −45 meV [−52, −38]. The same trend in all four hops. With dispersion: +37 and −42 meV. A film squeezed only in its plane gains less, about 15 to 18 meV per 1 %; this part uses the elastic response of the potential, not DFT.

Compression also changes how much a vacancy costs, but this is **not settled** by the rules fixed beforehand. Per vacancy and 1 % compression, a vacancy formed together with an interstitial costs 40 to 73 meV more. If FAI leaves the crystal, the change is −12 to +31 meV, depending on dispersion.
In no case does it cancel the gain in the barrier (two hosts, DFT).

![Strain](figures/fig4_strain.png)

### 6. Blocking neighbouring sites is not enough (lattice model)

A dopant that fully closes the six iodide sites around it slows vacancies by only 2 % at 1 % dopant. A useful strategy has to act on the whole lattice or on the number of vacancies.

![Blocking](figures/fig6_blocking_limit.png)

### 7. Sr still repels the vacancy at 300 K (potential, energies partly checked by DFT)

+127 meV [110, 143] over eight hosts. Three ways of computing it give 113, 127 and 141 meV, so the method adds about ±15 meV. The runs use the potential. DFT on eight snapshots from four of the hosts agrees (115.5 meV in DFT against 120.5 meV), but does not test whether the runs are long enough.
Whether heat weakens the repulsion is not resolved.

![Sr at 300 K](figures/fig5_sr_300K.png)

### 8. A little La or Y lowers the number of vacancies only slightly (DFT energies in a defect model)

La³⁺ or Y³⁺ on the Pb site should push out positively charged iodide vacancies. But Pb vacancies take up nearly all the extra charge. At 0.1 % La the number of iodide vacancies falls 4.5 times at best, and 1.3 times if the film starts with many. With dispersion much less dissolves and the gain is smaller:
1.1 to 1.6 times in the middle of the PbI₂ range. The goal fixed beforehand was ten times; by those rules the verdict is "depends on dispersion".
*Caution: how much La or Y dissolves was computed with atoms placed by a potential and may change (see the caution above). The limit of 4.5 times follows from charge balance and does not depend on these energies.*

![La and Y](figures/fig10_la_y.png)

One more graph, on the GA and Sr additives, is in [`figures/`](figures/), with captions, data sources and limits.

## What is not known yet

- How much Sr really dissolves: only an upper limit is known, and published work disagrees.
- Whether Bi shifts distant barriers on average, and, in DFT, what hops into or out of a dopant's first shell cost.
- How Na behaves in a real film, away from equilibrium, and how much of it dissolves.
- Whether heat weakens the Sr repulsion: the change from 0 K to 300 K is smaller than its uncertainty.
- Whether Na slows iodide in the end: the attraction is weak, and how strongly it traps is uncertain by about five times.
- How large the Bi, La and Y energies are once all atoms can move. In DFT, Bi in one host keeps its repulsion with 70 or 100 atoms free, but it falls from +222 to +134 meV (one reference cell failed a validity check). No La or Y cell with a vacancy has been relaxed in DFT, and for Na the FA and Cs ions were held fixed. For Sr, one near site in one host kept its repulsion.
- How strain changes the number of vacancies in a film: it depends on how they form, and a film held only in its plane has not been calculated.
- Whether any of this holds in a real film, with grain boundaries and surfaces.

Status of each calculation: [table of the eleven current studies](results/objective2/studies-2026-12/).

## Where to look

| you want | go to |
|---|---|
| **Every current conclusion**, one entry per question | [`RESULTS_INDEX.md`](RESULTS_INDEX.md) |
| The graphs, their data and the script | [`figures/`](figures/) |
| The eleven current studies (December 2026) | [`results/objective2/studies-2026-12/`](results/objective2/studies-2026-12/) |
| Dopant–vacancy data and raw DFT outputs | [`results/objective2/defect-transport-2026-12/`](results/objective2/defect-transport-2026-12/) |
| Detailed figures of the dopant–vacancy work | [`figures-2026-12-25/`](results/objective2/defect-transport-2026-12/figures-2026-12-25/) |
| The eight-host test, rules fixed beforehand (November 2026) | [`S2B_RESULT.md`](results/objective2/s2/S2B_RESULT.md) |
| Status of the additive work (Objective 2) | [`CURRENT_STATUS.md`](results/objective2/CURRENT_STATUS.md) |
| Vacancy charge states in CsPbI₃ (Objective 1) | [`CHARGE_STATE_ANCHOR.md`](results/objective1/dft/charge_relaxed/CHARGE_STATE_ANCHOR.md) |
| Every correction and retraction | [`EXPERIMENT_AUDIT.md`](EXPERIMENT_AUDIT.md) |
| Working rules of the project | [`NEXT_STEP_GUIDE.md`](NEXT_STEP_GUIDE.md) |
| Superseded documents, each marked | [`archive/`](archive/) |

**Folders.** `results/objective1/`: charge states of the vacancy in CsPbI₃ (DFT). `results/objective2/`: additives in the FA-rich crystal. `figures/`: overview graphs. `scripts/`:
code and tests. `structures/`: starting structures. `xrd/`: an INDEPENDENT experimental project that shares no evidence with the rest. `literature_survey/`,
`results/dopant_screen/`, `results/fa_host/`: early, historical material.

## Check the numbers yourself

Needs Python with numpy, scipy and matplotlib; no DFT code.

```sh
python figures/check_headlines.py      # recomputes the headline numbers and checks that this page quotes them
python figures/make_figures.py         # redraws the ten graphs
python results/objective2/studies-2026-12/check_dft.py                   # barriers, strain, 300 K check, sites of Na and Sr, La and Y, from raw DFT outputs
python results/objective2/studies-2026-12/01-two-na-pairs/check_pairs.py # Na pairs at the old positions, from raw DFT outputs
python results/objective2/studies-2026-12/11-na-better-geometries/check_na.py  # Na and Na pairs at the new positions, from raw DFT outputs
python results/objective2/defect-transport-2026-12/figures-2026-12-25/check_numbers.py   # detailed figures, from raw DFT outputs
python scripts/20_test_checks.py       # Regression suite (54 groups); run from this folder
python results/objective2/studies-2026-12/05-dopant-coverage/blocking_limit.py           # rebuilds the lattice-model table
python results/objective2/studies-2026-12/04-sr-at-300K/analyse2.py results/objective2/studies-2026-12/04-sr-at-300K/run   # 300 K values from the runs (needs ase)
```

Not recomputed by any script here: the energies of the potential itself, which need its model file.

**What is not public.** Raw DFT outputs of the bare host, vacancy and Sr cells in m12, m16 and m26, and of the eight-host campaign, are in a private archive; their energies
are public ([`mlip_benchmark_cells.csv`](results/objective2/defect-transport-2026-12/science/mlip-benchmark/mlip_benchmark_cells.csv)). The four-host averages therefore
start from tabulated energies, not from raw outputs, for these cells. For host m30 the reference energies of the fixed-geometry Na and Bi values are private too.

## Ground rules

- Rules for reading a result are written down before the calculation is read (`PRESPEC.md` in each study). They are project files, not a formal pre-registration.
- Barriers computed with different settings are never compared.
- Numbers from a potential are never presented as DFT or experiment.
- A calculation is called running only after its output exists.
- Corrections are dated, and the superseded record stays in place, marked.
