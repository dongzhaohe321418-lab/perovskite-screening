# Which additives keep iodide in place? A computational study of FA₀.₉₅Cs₀.₀₅PbI₃

Perovskite solar cells age partly because iodide ions move, and they move through missing iodides (vacancies). This project calculates how
additives and strain change where a vacancy sits and how easily it hops. The aim is a more stable cell.

**This README is a navigation page only.** The short answers below repeat [`RESULTS_INDEX.md`](RESULTS_INDEX.md), which gives the scope, the sources and
the limits of each. Updated 26 December 2026.

## How sure is each result?

| level | meaning |
|---|---|
| **DFT** | energies from density-functional theory (PBE). The atoms were placed by an interatomic potential and not relaxed in DFT, unless stated |
| **Potential only** | from a machine-learned potential. Not confirmed by DFT; the number may change |
| **Lattice model** | a random-walk calculation with stated input energies |

**Two assumptions hold everywhere.** (1) The dopant sits on the Pb site. For Na this holds only in part, and how far is not settled (result 3). For Sr it is being tested, for the other dopants it has not been. (2) The crystal is
perfect apart from the defects studied: no grain boundaries, no surfaces.

**One limit of the method.** PBE leaves out dispersion forces. Where this was tested, for interstitial Na, adding them moved the attraction or repulsion of a vacancy by only 18 to 48 meV, but raised the cost of making a vacancy by 0.46 to 0.49 eV, depending on the host.
So results on *how many* vacancies form are much less certain than results on *where* they sit. For the other dopants and for the barriers this has not been tested.

## Main results

### 1. Charge decides whether a dopant on the Pb site attracts the vacancy (DFT)

For a dopant next to the vacancy, compared with one far away: Na (−1) attracts it by 132 meV [95 % interval 98 to 165]. Bi (+1) repels it by 209 meV [159 to 259]. Sr (0) also repels it, by 138 meV [96 to 180], but other neutral elements go either way. Four arrangements of the
crystal ("hosts"). The order of Sr and Bi is not resolved. One
charged element, In (+1), did not fit the trend and was set aside after its value was seen ([details](figures/README.md)).

![Binding of the vacancy to dopants](figures/fig1_dopant_binding.png)

### 2. Two Na trap a vacancy more strongly, but Na may add more vacancies than it traps (DFT and site model)

A Na pair adds 79 to 225 meV of binding, depending on the host. But Na on Pb is negatively charged, and vacancies may supply the balancing charge. If they supply more than about 1 to 5 % of it, 1 % Na leaves more mobile
vacancies than there were without it (native content 10⁻⁵ to 5 × 10⁻⁵ per formula unit; 16 to 41 % at the ion contents of aged devices). **Whether real Na passes this limit is not settled:**
without dispersion forces the vacancies supply 7 to 99 % of the charge, above the limit for a fresh crystal; with them, less than 1 %, below it (result 3).

![Two Na and the threshold](figures/fig2_two_na.png)

### 3. Where Na sits is not settled (DFT, two readings that disagree)

| reading | Na on the Pb site | vacancies per dissolved Na |
|---|---|---|
| PBE | 52 to 99 %, by host and PbI₂ content | 0.04 to 0.99 |
| PBE with dispersion (D3) | 50 %, all hosts | below 0.01 |

The rest of the Na sits between the lattice sites and repels the vacancy in both readings. A share of 50 % is only what charge balance gives; it is not a preference for the Pb site. Twelve DFT calculations with better geometries are queued.

![Site of Na](figures/fig8_na_site.png)

### 4. Beyond its nearest neighbours, Sr hardly changes the barrier (DFT)

Every shift of the symmetric barrier (saddle minus the mean of both ends) is below 14 meV, and one-way barriers move by up to 24 meV. Both are less than the thermal energy (26 meV at 300 K). The barriers themselves are 177 to 293 meV. Older values of 234 to 414 meV were read at points that were not true saddles and are superseded.

![Sr and the barrier](figures/fig3_sr_barriers.png)

### 5. Squeezing the crystal raises the barrier (DFT)

1 % compression in all directions: +40 meV [37, 42]. 1 % stretch: −45 meV [−52, −38]. The same trend in all four hops. A film squeezed only in its plane will change less.

![Strain](figures/fig4_strain.png)

### 6. Blocking neighbouring sites is not enough (lattice model)

A dopant that fully closes the six iodide sites around it slows vacancies by only 2 % at 1 % dopant. A useful strategy has to act on the whole lattice or on the number of vacancies.

![Blocking](figures/fig6_blocking_limit.png)

Two more graphs, on Sr at 300 K (potential only) and on the GA and Sr additives, are in [`figures/`](figures/), with captions, data sources and limits.

## What is not known yet

- How Na divides between the Pb site and the space between lattice sites (calculations queued).
- Which site Sr occupies, and how much Sr dissolves (queued).
- Whether DFT confirms that Sr still repels the vacancy at 300 K (queued).
- Whether the Na and Bi energies survive relaxation in DFT (Bi queued; Na on hold until its site is settled). For Sr, one near site in one host kept its repulsion.
- How strain changes the number of vacancies, and how much a film squeezed only in its plane gains.
- Whether any of this holds in a real film, with grain boundaries and surfaces.

Status of each calculation: [table of the nine current studies](results/objective2/studies-2026-12/).

## Where to look

| you want | go to |
|---|---|
| **Every current conclusion**, one entry per question | [`RESULTS_INDEX.md`](RESULTS_INDEX.md) |
| The graphs, their data and the script | [`figures/`](figures/) |
| The nine current studies (December 2026) | [`results/objective2/studies-2026-12/`](results/objective2/studies-2026-12/) |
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
python figures/make_figures.py         # redraws the eight graphs
python results/objective2/studies-2026-12/check_dft.py                   # barriers, strain, site of Na, from raw DFT outputs
python results/objective2/studies-2026-12/01-two-na-pairs/check_pairs.py # Na pairs, from raw DFT outputs
python results/objective2/defect-transport-2026-12/figures-2026-12-25/check_numbers.py   # detailed figures, from raw DFT outputs
python scripts/20_test_checks.py       # Regression suite (54 groups); run from this folder
python results/objective2/studies-2026-12/05-dopant-coverage/blocking_limit.py           # rebuilds the lattice-model table
python results/objective2/studies-2026-12/04-sr-at-300K/analyse.py results/objective2/studies-2026-12/04-sr-at-300K/run   # 300 K values from the runs (needs ase)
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
