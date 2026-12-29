# Corrected Figures 1 to 3 (25 December 2026; Figure 3 updated 26 December)

> **26 December 2026: Figure 2 is new.** The barrier tops of the first version were not true saddle points. More: [study 02](../../studies-2026-12/02-true-saddles/) and
> [overview figure 3](../../../../figures/README.md). Figures 1 and 3 hold for Na on the Pb site only, and with dispersion only about half of the Na sits there (51 to 99 % in PBE alone; [study 06](../../studies-2026-12/06-site-check/)).

> **Update, 29 December 2026: Figure 3 is withdrawn, and the Na values of Figure 1 are superseded.** At better positions Na attracts the vacancy by 56 meV on average instead of 132, and by the rules fixed before those runs the thresholds and trapping factors are removed, not replaced ([study 11](../../studies-2026-12/11-na-better-geometries/)). Bi (Figure 1) is probably too large as well: letting 70 or 100 atoms move in DFT reduced it in host m30 from +222 to +134 meV (indicative only: one reference cell failed a validity check). Sr is not affected in this way. [Details](../../../../RESULTS_INDEX.md#caution-of-27-december-2026).

These replace the three figures in [`../main-figures/`](../main-figures/), which stay there as the record of 3 December.
All binding energies are PBE single points on geometries relaxed with an interatomic potential. DFT relaxation could change them.

Reproduce, from this directory (Python with numpy, scipy and matplotlib):

```sh
python check_numbers.py          # recomputes the plotted numbers from the deposited QE outputs; stops if one differs
python make_figures_1_2.py       # Figure 1, and the superseded Figure 2
python fig2_true_saddles.py      # Figure 2, from raw DFT outputs
python na_threshold_model.py .   # Figure 3; the Coulomb rows are read from coulomb_thresholds.json
```

The raw single points of the hosts, vacancy cells and Sr cells of m12, m16 and m26 are in the private c3b archive. For those
hosts, `check_numbers.py` starts from the energies in `../dft-readings/batch8_readings.json`.

## Figure 1. Na attracts the vacancy; Sr and Bi repel it

![Binding in four hosts](fig1_binding.png)

*Superseded for Na, 29 December: −56 meV [−84, −28] at better positions. The size for Bi is probably too large (see top).*

First-shell binding minus far-site binding of V_I(+) for a substituent on Pb (mean of Pb124 and Pb136 minus mean of Pb76 and
Pb172). Negative means attraction. **All Na values here are for Na on the Pb site.** Na between the lattice sites
behaves differently: it repels the vacancy by 97 to 360 meV in the four hosts ([study 06](../../studies-2026-12/06-site-check/); the m02 value, +304 meV, is on geometries
with residual forces up to 0.8 eV/Å, [batch 2](../dft-readings/batch2_readings.json)). A fifth host, m30, gives Na −123 and Bi +222 meV with one near and one far site ([study 07](../../studies-2026-12/07-m30-relaxation/)). Lines join values from one host. Bars: mean and 95 % t interval, n = 4 hosts.

| on Pb | m02 | m12 | m16 | m26 | mean (meV) | 95 % interval |
|---|---|---|---|---|---|---|
| Na (−1) | −138.1 | −150.3 | −137.2 | −101.5 | −131.8 | −165.3 to −98.2 |
| Sr (0) | +155.0 | +114.3 | +116.5 | +166.5 | +138.1 | +95.7 to +180.4 |
| Bi (+1) | +233.3 | +214.7 | +224.9 | +162.9 | +209.0 | +158.6 to +259.3 |

The sign is the same in all four hosts. **The order of Sr and Bi is not resolved:** paired by host, Bi minus Sr is +70.9 meV
with a 95 % interval of −10.7 to +152.5 meV, and in m26 Sr is slightly the larger.

## Figure 2. Outside its first shell, Sr shifts the barrier by less than 14 meV

*(Version 2, 26 December 2026, at true saddle points. The earlier version is kept below.)*

![Sr binding, barrier shifts and barriers](fig2_sr_barriers.png)

(a) Sr binding from Figure 1. (b) Shift of the symmetric barrier, E(saddle) − [E(initial) + E(final)]/2, against the same hop without Sr. The hops are not in the cells of (a): one each in m00 and m01, two in m02. Filled: DFT single
points at true saddles of the ORB potential; bars: means and 95 % t intervals over 4 hops in 3 hosts (second shell 0.0, −12.4 to +12.4; far +7.4, −1.2 to +16.1 meV). Open: the same hops at the earlier band tops. Nearest-neighbour Sr exists only there.
Grey band: k_BT at 300 K. (c) Barrier without Sr at the band tops (414, 234, 269, 325 meV) and at the true saddles (225, 177, 250, 293 meV).

*Limits:* DFT energies on ORB geometries; DFT curvatures were not computed. The 14 meV refer to the symmetric barrier; one-way barriers move by up to 24 meV. Data: [`fig2_true_saddles.csv`](fig2_true_saddles.csv).

### Earlier version (superseded 26 December). Outside its first shell, Sr shifts the barrier by less than 7 meV

![Sr binding and barrier shifts](fig2_sr_barriers_old_tops.png)

(a) Sr binding from Figure 1. (b) Shift of the symmetric barrier, E(central image) − [E(initial) + E(final)]/2, against the same
hop without Sr. Filled points: DFT on ORB bands with free formamidinium (FA), four hops in three hosts. Open grey points: DFT on
MACE bands with FA held fixed; these enter no mean. Star: the converged DFT NEB of m00, which started from the m00 ORB band and is
therefore not a fifth hop. (c) The two converged DFT bands (seven images, 0.05 eV/Å).

**The sign of the second-shell effect is not established.** Second shell minus far is −5.4 meV over four hops (95 % interval −10.1
to −0.7), but +3.5 and +2.1 meV with FA fixed. With the two m02 hops averaged (three hosts) the interval is −14.5 to +3.4 meV. The
supported claim is a size: no tested shift outside the first shell exceeds 7 meV, against k_BT = 26 meV at 300 K. It should not be
written as "barriers are unchanged". The ORB bands are not converged DFT saddles, and the runs at 0.02 eV/Å did not converge.

**Answered on 26 December: these barrier tops were not true saddle points.** They had about 7 to 15 downhill directions besides the hop itself, nearly all rotations of FA. DFT at the true saddles
gives 225, 177, 250 and 293 meV instead of 414, 234, 269 and 325 meV for m00p0, m01p0, m02p0 and m02p1. The absolute barriers in this figure, including the converged bands (413.2 and 406.7 meV), are
therefore too high and **superseded**. The Sr conclusion holds with a wider limit: no tested shift above **14 meV** instead of 7 meV. The numbers above are kept as they were read.

## Figure 3. Vacancies that compensate Na can undo the trapping

**WITHDRAWN, 29 December 2026.** Do not use the thresholds or trapping factors below. They rest on Na energies that better positions reduce by about half ([study 11](../../studies-2026-12/11-na-better-geometries/)). The text and the graph are kept as a record.

*(Version 4, 26 December 2026: the pair energy is now known in four hosts, not one. The older one-host table is kept as
[`fig3_thresholds_one_host.csv`](fig3_thresholds_one_host.csv).)*

![Na and vacancies](fig3_na_vacancies.png)

Site model at 300 K with 1 % Na on Pb. An iodide site has zero, one or two Na neighbours; "free" vacancies sit on sites with none.
Energies: −131.8 meV beside one Na (Figure 1) and, between two Na, −502, −514, −480 and −282 meV (m02, m12, m16, m26; relative to far
sites, [study 01](../../studies-2026-12/01-two-na-pairs/)). (a) Total over free vacancies at fixed total content, random Na. (b) Free
vacancies relative to the native content when a share of the Na charge is compensated by vacancies. (c) The threshold share, above
which doping adds free vacancies, against the native vacancy content; band: m02 pair energy with the one-Na energy over its 95 %
interval. Dotted vertical lines: mobile-ion densities measured in fresh and aged devices ([arXiv:2508.19403](https://arxiv.org/abs/2508.19403),
Table 1, a preprint), read as if every mobile ion were an iodide vacancy. Bottom panel: the threshold with one assumption changed at a
time; rows with * use the m02 pair energy. Open marks lie outside the range of the model, because Na–vacancy clusters should grow.

| 1 % Na | threshold, native 10⁻⁵ per formula unit | native 5 × 10⁻⁵ |
|---|---|---|
| random Na, pair energy of m02, m12 or m16 | 3.3 % | 4.6 % |
| random Na, pair energy of m26 | 0.8 % | 3.1 % |
| random Na, one-Na and pair energy both from one host | 0.6 to 3.7 % | 2.0 to 6.4 % |
| one-Na energy over its 95 % interval (m02 pair) | 3.1 to 4.2 % | 3.4 to 9.0 % |
| long-range Coulomb field of all Na, ε = 50 / 25 (m02 pair) | 4.1 / 4.6 % | 8.4 / 8.4 % |
| Na equilibrated with vacancies at 500 K, by host | 2.6 to 3.4 % | 8.0 to 10.8 % (m26 just outside the model) |
| Na equilibrated at 400 K or below | outside the model | outside the model |

All rows: [`fig3_thresholds_by_host.csv`](fig3_thresholds_by_host.csv); energies: [`fig3_pair_energies.csv`](fig3_pair_energies.csv).

| native vacancies per formula unit | cm⁻³ | threshold, 1 % random Na, m02 pair | one-Na energy over its 95 % interval |
|---|---|---|---|
| 10⁻⁵ (assumed) | 3.6 × 10¹⁶ | 3.3 % | 3.1 to 4.2 % |
| 5 × 10⁻⁵ (assumed; close to fresh devices) | 1.8 × 10¹⁷ | 4.6 % | 3.4 to 9.0 % |
| 3.9 × 10⁻⁴ (aged MAPbI₃ device) | 1.4 × 10¹⁸ | 16 % | 6.5 to 46 % |
| 1.2 × 10⁻³ (aged triple-cation device) | 4.4 × 10¹⁸ | 41 % | 14 % to not reached |

These rows and two more: [`fig3_threshold_vs_native.csv`](fig3_threshold_vs_native.csv). At the two aged contents all four hosts give nearly the same threshold.

**What it shows.** For random Na at 1 % and the two lower native contents, Na lowers the number of free vacancies only if more than about nine tenths
of its charge is compensated by something other than iodide vacancies. How strongly Na traps at fixed vacancy content depends on the host:
a factor of 10⁴ or more in three hosts, about 10 in m26.

**Where real Na lies.** In study 06, with dispersion, the vacancies meet below 0.8 % of the charge of Na on Pb in 33 of 36 combinations of method, host and PbI₂ content. In m02 with D4 it is 21, 5.7 and 1.4 %, above the threshold in the first two. Without dispersion it is 6 to 99 %, above the
threshold in all twelve (native contents 10⁻⁵ and 5 × 10⁻⁵). The threshold is taken at the Na content that is actually on Pb: for the 0.5 to 0.6 % in m02 it is 2 % (native 10⁻⁵) and 4 % (5 × 10⁻⁵), not the 3.3 and 4.6 % that hold for 1 % on Pb. The comparison joins a 400 K and a 300 K model and leaves interstitial Na out of the second one. This figure is therefore a condition, not a result about real films.

**What it assumes.** Na sits on the Pb site. [Study 06](../../studies-2026-12/06-site-check/) finds part of the Na between the lattice sites, with the opposite charge, so
"one vacancy per Na" is not a general rule and the plotted share is a condition, not a prediction. The two lower native contents are assumed, not computed, and the threshold
depends on them (panel c). The pair energies are for one pair of sites per host. How
mobile Na is on the Pb site is unknown. Other compensating defects, larger clusters and the motion of trapped vacancies are left
out. The model gives a condition; it does not say which case a film realises.

## What changed against 3 December

| figure | 3 December | now |
|---|---|---|
| 1 | means only | 95 % intervals; Sr–Bi order stated as unresolved |
| 2 | m00 shown twice among the hops; no controls; barrier tops not true saddles | DFT at true saddle points; m00 counted once; nearest-neighbour and far cases added |
| 3 | two assumed pair rules (equal to one Na, or twice one Na); compensation not in the curves | DFT pair energy, vacancy compensation, native content, Na arrangement and long-range Coulomb field |

Withdrawn: the threshold of 0.4 to 2 % in section 3 of `../main-figures/Claude_Science_review.md` (it left out the vacancies held
between two Na), the dilution factor of about 4.2 × 10⁴ (the consistent energies give 2.6 × 10⁴ at a total of 10⁻⁵ per
formula unit; both figures are for the m02 pair energy only), and the use of −523 meV as the pair energy of the model (it is not relative to far sites; −502 meV is).
