# Corrected Figures 1 to 3 (25 December 2026)

These replace the three figures in [`../main-figures/`](../main-figures/), which stay there as the record of 3 December.
All binding energies are PBE single points on geometries relaxed with an interatomic potential. DFT relaxation could change them.

Reproduce, from this directory (Python with numpy, scipy and matplotlib):

```sh
python check_numbers.py          # recomputes the plotted numbers from the deposited QE outputs; stops if one differs
python make_figures_1_2.py
python na_threshold_model.py .   # Figure 3; the Coulomb rows are read from coulomb_thresholds.json
```

The raw single points of the hosts, vacancy cells and Sr cells of m12, m16 and m26 are in the private c3b archive. For those
hosts, `check_numbers.py` starts from the energies in `../dft-readings/batch8_readings.json`.

## Figure 1. Na attracts the vacancy; Sr and Bi repel it

![Binding in four hosts](fig1_binding.png)

First-shell binding minus far-site binding of V_I(+) for a substituent on Pb (mean of Pb124 and Pb136 minus mean of Pb76 and
Pb172). Negative means attraction. **All Na values here are for Na on the Pb site. That site is assumed; the project has not tested it.** Na between the lattice sites would
behave differently: in one fixed-geometry DFT test (m02) interstitial Na⁺ repels the vacancy by +304 meV, near minus far, on geometries
with residual forces up to 0.8 eV/Å ([batch 2](../dft-readings/batch2_readings.json)). Lines join values from one host. Bars: mean and 95 % t interval, n = 4 hosts.

| on Pb | m02 | m12 | m16 | m26 | mean (meV) | 95 % interval |
|---|---|---|---|---|---|---|
| Na (−1) | −138.1 | −150.3 | −137.2 | −101.5 | −131.8 | −165.3 to −98.2 |
| Sr (0) | +155.0 | +114.3 | +116.5 | +166.5 | +138.1 | +95.7 to +180.4 |
| Bi (+1) | +233.3 | +214.7 | +224.9 | +162.9 | +209.0 | +158.6 to +259.3 |

The sign is the same in all four hosts. **The order of Sr and Bi is not resolved:** paired by host, Bi minus Sr is +70.9 meV
with a 95 % interval of −10.7 to +152.5 meV, and in m26 Sr is slightly the larger.

## Figure 2. Outside its first shell, Sr shifts the barrier by less than 7 meV

![Sr binding and barrier shifts](fig2_sr_barriers.png)

(a) Sr binding from Figure 1. (b) Shift of the symmetric barrier, E(central image) − [E(initial) + E(final)]/2, against the same
hop without Sr. Filled points: DFT on ORB bands with free formamidinium (FA), four hops in three hosts. Open grey points: DFT on
MACE bands with FA held fixed; these enter no mean. Star: the converged DFT NEB of m00, which started from the m00 ORB band and is
therefore not a fifth hop. (c) The two converged DFT bands (seven images, 0.05 eV/Å).

**The sign of the second-shell effect is not established.** Second shell minus far is −5.4 meV over four hops (95 % interval −10.1
to −0.7), but +3.5 and +2.1 meV with FA fixed. With the two m02 hops averaged (three hosts) the interval is −14.5 to +3.4 meV. The
supported claim is a size: no tested shift outside the first shell exceeds 7 meV, against k_BT = 26 meV at 300 K. It should not be
written as "barriers are unchanged". The ORB bands are not converged DFT saddles, and the runs at 0.02 eV/Å did not converge.

**Open question (added later on 25 December): were these barrier tops true saddle points?** A check with a learned potential only
says no. The tops of the four Sr-free hops had about 7 to 15 downhill directions besides the hop itself, nearly all rotations of FA. After
converging to true saddles, the barriers of these hops in the potential fell by 35 to 196 meV (from 438, 277, 324 and 361 to 242,
221, 289 and 325 meV). DFT has not checked this, and the files of the check are not in this repository yet. If it holds, the
absolute barriers here, including 413.2 and 406.7 meV, are probably too high. The Sr shifts compare matched structures, so they may
survive, but they need to be recomputed at true saddles. The numbers above are unchanged.

## Figure 3. Vacancies that compensate Na can undo the trapping

![Na and vacancies](fig3_na_vacancies.png)

Site model at 300 K with 1 % Na on Pb. An iodide site has zero, one or two Na neighbours; "free" vacancies sit on sites with none.
Energies: −131.8 meV beside one Na (Figure 1) and −501.8 meV between two Na (host m02 only, relative to far sites). (a) Total over
free vacancies at fixed total content, random Na. (b) Free vacancies relative to the native content when a share of the Na charge
is compensated by vacancies. (c) The threshold share, above which
doping adds free vacancies, against the native vacancy content; band: one-Na energy over its 95 % interval. Dotted lines: mobile-ion
densities measured in fresh and aged devices ([arXiv:2508.19403](https://arxiv.org/abs/2508.19403), Table 1, a preprint), read as if
every mobile ion were an iodide vacancy. (d) The threshold with one assumption changed at a time.
Filled marks lie inside the range of the model; open marks lie outside it, because Na–vacancy clusters should grow.

| 1 % Na | threshold, native 10⁻⁵ per formula unit | native 5 × 10⁻⁵ |
|---|---|---|
| random Na, DFT energies | 3.3 % | 4.6 % |
| one-Na energy over its 95 % interval | 3.1 to 4.2 % | 3.4 to 9.0 % |
| long-range Coulomb field of all Na, ε = 50 / 25 | 4.1 / 4.6 % | 8.4 / 8.4 % |
| Na equilibrated with vacancies at 500 K | 1.3 to 2.4 % | 3.5 to 6.5 % |
| Na equilibrated with vacancies at 400 K | 3.1 to 11 % | 9.9 to 32 % (upper end outside the model) |

At 5 % random Na the thresholds are 15.3 and 16.7 %. All rows: [`fig3_thresholds.csv`](fig3_thresholds.csv).

| native vacancies per formula unit | cm⁻³ | threshold, 1 % random Na | one-Na energy over its 95 % interval |
|---|---|---|---|
| 10⁻⁵ (assumed) | 3.6 × 10¹⁶ | 3.3 % | 3.1 to 4.2 % |
| 5 × 10⁻⁵ (assumed; close to fresh devices) | 1.8 × 10¹⁷ | 4.6 % | 3.4 to 9.0 % |
| 3.9 × 10⁻⁴ (aged MAPbI₃ device) | 1.4 × 10¹⁸ | 16 % | 6.5 to 46 % |
| 1.2 × 10⁻³ (aged triple-cation device) | 4.4 × 10¹⁸ | 41 % | 14 % to not reached |

These rows and two more: [`fig3_threshold_vs_native.csv`](fig3_threshold_vs_native.csv).

**What it shows.** For random Na at 1 % and these two native contents, Na lowers the number of free vacancies only if more than about nine tenths of its charge is
compensated by something other than iodide vacancies. If Na can rearrange near 400 K, the limit can be much higher.

**What it assumes.** Na sits on the Pb site, which is not tested. The two native contents are assumed, not computed, and the threshold
depends on them (panel c). The pair energy comes from one host and one site pair. How
mobile Na is on the Pb site is unknown. Other compensating defects, larger clusters and the motion of trapped vacancies are left
out. The model gives a condition; it does not say which case a film realises.

## What changed against 3 December

| figure | 3 December | now |
|---|---|---|
| 1 | means only | 95 % intervals; Sr–Bi order stated as unresolved |
| 2 | m00 shown twice among the hops; no controls | m00 counted once; nearest-neighbour, far and fixed-FA cases added |
| 3 | two assumed pair rules (equal to one Na, or twice one Na); compensation not in the curves | DFT pair energy, vacancy compensation, native content, Na arrangement and long-range Coulomb field |

Withdrawn: the threshold of 0.4 to 2 % in section 3 of `../main-figures/Claude_Science_review.md` (it left out the vacancies held
between two Na), the dilution factor of about 4.2 × 10⁴ (the consistent energies give 2.6 × 10⁴ at a total of 10⁻⁵ per
formula unit), and the use of −523 meV as the pair energy of the model (it is not relative to far sites; −502 meV is).
