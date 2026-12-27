# Overview graphs

Ten graphs of the current results. `python figures/make_figures.py` redraws them from the data files named below; `python figures/check_headlines.py` recomputes the
numbers quoted here. Detailed versions of figures 1 to 3: [`figures-2026-12-25/`](../results/objective2/defect-transport-2026-12/figures-2026-12-25/).

**Evidence.** *DFT*: PBE energies on atoms placed by a potential. *Potential only*: ORB v3, not confirmed by DFT. *Lattice model*: a random walk with stated energies.
**Hosts** (m02, m12, …) are copies of the crystal FA₁₉Cs₁Pb₂₀I₆₀ with different Cs positions and FA directions. **Every binding value is for a dopant on the Pb site;** about half of the Na (figure 8) and nearly all of the Sr (figure 9) sit there; for the others it is untested.
Intervals are 95 % t intervals over hosts. With four hosts they are wide and assume roughly normal scatter.

> **Caution, 27 December 2026.** Energies of charged dopants (Na, Na pairs, Bi, La, Y; figures 1, 2, 8b and 10) are probably too large, because the atoms were held where a potential had placed them. Sr is not affected in this way. The numbers are unchanged until better DFT values exist. [Details](../RESULTS_INDEX.md#caution-of-27-december-2026).

| figure | evidence | n | data |
|---|---|---|---|
| 1a | DFT | 4 hosts | [`fig1_data.csv`](../results/objective2/defect-transport-2026-12/figures-2026-12-25/fig1_data.csv) |
| 1b | DFT | 1 host | [`matrix_m02_table.csv`](../results/objective2/defect-transport-2026-12/dft-readings/matrix_m02_table.csv) |
| 2a | DFT | 4 hosts, one pair of sites each | [`pair_readings.json`](../results/objective2/studies-2026-12/01-two-na-pairs/pair_readings.json) |
| 2b | site model on DFT energies | – | [`na_threshold_model.py`](../results/objective2/defect-transport-2026-12/figures-2026-12-25/na_threshold_model.py) |
| 3 | DFT (filled), potential (open, orange) | 4 hops in 3 hosts | [`true_saddle_dft.csv`](../results/objective2/studies-2026-12/02-true-saddles/true_saddle_dft.csv), [`true_saddle_orb.csv`](../results/objective2/studies-2026-12/02-true-saddles/true_saddle_orb.csv) |
| 4a | DFT; dashed line: potential | the same 4 hops | [`strain_dft.csv`](../results/objective2/studies-2026-12/03-barrier-vs-strain/strain_dft.csv) |
| 4b | DFT without and with dispersion | 2 hosts | [`strain_defects.csv`](../results/objective2/studies-2026-12/10-defect-cost-vs-strain/strain_defects.csv) |
| 5a | potential only | 8 hosts | [`round2_table.json`](../results/objective2/studies-2026-12/04-sr-at-300K/run/round2_table.json) |
| 5b | DFT and potential | 8 snapshots, 2 in each of 4 hosts | [`dft_result.txt`](../results/objective2/studies-2026-12/04-sr-at-300K/dft-check/dft_result.txt) |
| 6 | lattice model | 4 dopant arrangements per point | [`blocking_limit.csv`](../results/objective2/studies-2026-12/05-dopant-coverage/blocking_limit.csv) |
| 7 | potential and DFT | 9 to 12 hosts | [`WP2B_RESULT.md`](../results/objective2/dopant_shell/WP2B_RESULT.md) section 3, [`CORPUS108_RESULT.md`](../results/objective2/paired_pilot/CORPUS108_RESULT.md) |
| 8a | DFT without and with dispersion (three methods), defect model at 400 K | 4 hosts | [`na_site_readings.csv`](../results/objective2/studies-2026-12/06-site-check/results/na_site_readings.csv) |
| 8b | DFT | 4 hosts | [`na_read1.json`](../results/objective2/studies-2026-12/06-site-check/results/na_read1.json), [`fig1_data.csv`](../results/objective2/defect-transport-2026-12/figures-2026-12-25/fig1_data.csv) |
| 9 | DFT without and with dispersion (three methods), defect model at 400 K | 4 hosts | [`sr_final.json`](../results/objective2/studies-2026-12/06-site-check/sr/results/sr_final.json) |
| 10 | DFT without and with dispersion, defect model at 400 K | 2 hosts | [`la_y_table.csv`](../results/objective2/studies-2026-12/09-la-y-donors/la_y_table.csv) |

## Figure 1. Na attracts the iodide vacancy; Sr and Bi repel it

![Figure 1](fig1_dopant_binding.png)

Energy of the vacancy next to the dopant minus far from it; negative means attraction. (a) Open marks: hosts. Bars: mean and 95 % interval. Na −132 [−165, −98], Sr +138 [96, 180], Bi
+209 [159, 259] meV. The order of Sr and Bi is not resolved (paired difference +71 [−11, +153]). (b) Twelve elements in host m02, exploratory. Ag is hatched because its value was
withdrawn: it leaves the Pb site. **Not shown:** In (+1), which reads −64 meV, against the trend. Its DFT forces were 0.33 eV/Å (0.06 to 0.21 for the others) and its two near sites differ by 169 meV; this limit was set after its value was seen. Zn left the Pb site and was not computed in DFT.
A fifth host, not drawn, agrees (m30, one near and one far site): Na −123, Bi +222 meV. After DFT relaxation Bi falls to +134 meV there (indicative only: one reference cell failed a validity check).
*Caution (27 December):* the sizes for charged elements are probably too large; in m26 the attraction by Na may vanish. *Limits:* fixed geometry; one near Sr site in one host was relaxed in DFT and kept its repulsion.

## Figure 2. A pair of Na traps more strongly, but Na helps only below a threshold

![Figure 2](fig2_two_na.png)

(a) Binding of a vacancy between two Na (filled) against twice a single Na (hatched). Numbers: the difference. It is −225, −213, −206 and −79 meV. For the three new hosts the mean is −166
[−353, +21]: the sign repeats, but m26 is so different that the interval includes zero. (b) Each Na on Pb carries charge −1. If vacancies compensate more than the plotted share of it, 1 % Na leaves more
mobile vacancies than the undoped crystal. Dotted lines: mobile-ion densities measured in devices ([arXiv:2508.19403](https://arxiv.org/abs/2508.19403), a preprint), read as if every ion were a vacancy.
**Where real Na lies.** From the data of figure 8: with dispersion the share is below 0.8 % in 33 of 36 cases, below the limit. In m02 with D4 it is 21, 5.7 and 1.4 %, above the limit in the first two. (Each case is compared with the limit for the Na that is actually on Pb. For the 0.5 to 0.6 % in m02 this is 2 % at a native content of 10⁻⁵ and 4 % at 5 × 10⁻⁵, lower than the plotted lines for 1 %.) Without dispersion it is 6 to 99 %, above the limit for the two lower contents in all twelve cases. This joins a 400 K and a 300 K model, so it is a consistency check only.
**Caution (27 December): this figure is provisional.** Both panels use Na energies that are probably too large. The lines in (b) depend on them exponentially and may be several times lower, so real Na might not lie below them.
*Limits:* for Na on the Pb site (see figure 8); 1 % Na is assumed and may exceed what dissolves; Na placed at random at 300 K; the native vacancy content is an input, not a result.

## Figure 3. Beyond its first shell, Sr changes the barrier by less than the thermal energy; for Bi the mean shift is undecided

![Figure 3](fig3_sr_barriers.png)

(a) DFT barriers of four hops without a dopant. The old values (414, 234, 269, 325 meV) were read at tops that were not true saddle points. At true saddles they are 225, 177, 250 and 293 meV. (b) Change of these symmetric barriers (saddle minus the mean of both ends) by one Sr. Blue: DFT. Orange: the
potential alone. Bars: DFT mean and 95 % interval over the four hops, 0.0 [−12.4, +12.4] and +7.4 [−1.2, +16.1] meV. Largest DFT shift: +13.2 meV.
(c) The same for one Bi: +6.9 [−15.4, +29.2] and +5.1 [−58.2, +68.5] meV. By the rule fixed beforehand both are undecided: no mean shift is shown and none is excluded. Largest DFT shift: +49.4 meV.
*Limits:* DFT energies at saddles located with the potential; two of the four hops share a host; one-way barriers move by up to 24 meV (Sr) and 99 meV (Bi).

## Figure 4. Squeezing the crystal raises the barrier

![Figure 4](fig4_strain.png)

(a) DFT barrier against strain, equal in three directions. Mean change: +40 meV [37, 42] at 1 % compression, −45 meV [−52, −38] at 1 % stretch. The potential (dashed) lies about 33 meV higher but gives the same slope. The intervals are over four hops, two of them in
one host, and cover only the spread between hops. *Limits:* no temperature; a film strained only in its plane will change less, by about 15 to 18 meV per 1 % (elastic response from the potential). With dispersion the changes are +37 and −42 meV.
(b) Change of the energy per vacancy for 1 % compression, for three ways to form it. With an interstitial: +40 to +73 meV. FAI leaves: −12 to +31 meV, depending on dispersion. Open marks fail the curvature test fixed beforehand. The rules give "not settled". *Limits:* two hosts, one site per defect, fixed geometry; which way is
the real one in a film is not known.

## Figure 5. Sr still repels the vacancy at 300 K

![Figure 5](fig5_sr_300K.png)

(a) +127 meV [110, 143] at 300 K over eight hosts. The pass line, 52 meV, was fixed beforehand. The four hosts not used before give +133 [99, 166] alone. Two other ways of computing it give 113 and 141 meV, so the method adds about ±15 meV. In m06 at 0 K one FA ion was frozen the wrong way; at 300 K the FA ions turn. The change
from 0 K to 300 K is −4 meV [−54, +46], so it is not shown that heat weakens the repulsion. This replaces the first round in four hosts, +109 [57, 162]. *Limits:* runs of 2 to 3.5 ps with the potential, fixed cell, one vacancy position per host. (b) Energy with Sr near minus Sr far from the vacancy, in the same snapshot, in DFT and in the potential: mean 115.5 and 120.5 meV, typical error (RMS) 18 meV; both limits fixed beforehand (25 and 40 meV) are met. This checks the energies, not the length of the runs. Markers as in (a); the four new hosts have no DFT at 300 K.

## Figure 6. Blocking the neighbours of a dopant hardly slows vacancies at low doping

![Figure 6](fig6_blocking_limit.png)

Diffusion of vacancies when each dopant closes the iodide sites around it. At 1 % dopant: 2, 4 and 10 % slower for 6, 12 and 30 closed sites. *Limits:* random dopants in a simple cubic lattice; grain boundaries are not included.

## Figure 7. GA changes the hopping rate by less than a factor of ten; for Sr, DFT does not settle it

![Figure 7](fig7_ga_sr_equivalence.png)

Change of the barrier by GA or Sr in the crystal, with 95 % intervals. Grey: ±59.5 meV, a factor of ten in rate at 300 K. *Limits:* the potential here is MACE-MP-0, which differs from DFT by 31 meV (RMS) for these changes. The DFT values are single points on the paths of the potential. The tops of these paths have not been checked for the flaw shown in figure 3a.

## Figure 8. With dispersion, half of the Na sits on the Pb site

![Figure 8](fig8_na_site.png)

(a) Share of the dissolved Na on the Pb site at 400 K, by host. To the right, more PbI₂ is present. Open symbols: PBE without dispersion, 51 to 99 %. Thick lines: with dispersion by D3(0), D3(BJ) or D4. All give 50 % in all four hosts, except D4 in m02 (56 to 50 %, filled circles). Nearly all the rest is interstitial.
(b) Na on the Pb site attracts the vacancy, interstitial Na repels it (PBE: 304, 360, 261, 97 meV; it repels with every dispersion method, 115 to 379 meV). Hatched: an FA ion turned in one of the cells, so these two values are less certain.
*Caution (27 December):* the sizes in (b) are at fixed geometry. Those for Na on the Pb site are probably too large; those for interstitial Na were not estimated.
*Limits:* 50 % is what charge balance gives when the two kinds of Na compensate each other, not a preference for the Pb site. Dispersion is added at PBE geometries. The geometries are improved by an interpolation between two DFT points in m02 and m26, and by their mean in m12 and m16; this departs from the rules
fixed beforehand, but with dispersion the result is the same without it. Equilibrium only: no surfaces, grain boundaries or kinetics. The amount of Na that dissolves is not given, because it changes by orders of magnitude with the method.

## Figure 9. Sr sits on the Pb site, unless the film also holds about 1 % of fixed acceptors

![Figure 9](fig9_sr_site.png)

Share of the dissolved Sr on the Pb site at 400 K and 1 % Sr, against the amount of other dopants with a fixed charge of −1. Marks: the lowest value over four hosts and two PbI₂ contents. Bars: the full range. Without acceptors more than 99.99 % is on the Pb site with every method. At 1 % acceptors it is 50 to 80 % with
dispersion and 98 to 100 % without: the rest is interstitial Sr (+2), which balances two acceptors.
*Limits:* the acceptor scan was added after the first reading and is not in the rules fixed beforehand. Interstitial Sr is not relaxed in DFT; its energy is interpolated between two DFT points in m02 and m12, and m16 and m26 use the m02 value. Equilibrium only: no surfaces, grain boundaries or kinetics.

## Figure 10. 0.1 % La lowers the number of iodide vacancies 4.5 times at best

![Figure 10](fig10_la_y.png)

Factor by which the iodide vacancies become fewer, against the dissolved La or Y, at 400 K and a PbI₂ chemical potential of −0.1 eV. The dose is 0.1 % of Pb, or what dissolves if that is less. The two colours are the ends of the measured range of mobile ions. Marks: the full defect model in two hosts. Lines: neutrality
if Pb vacancies alone take up the charge; the marks fall on them. The goal of ten times is not reached.
*Caution (27 December):* how much La or Y dissolves may change once the atoms can move; the lines do not depend on it.
*Limits:* equilibrium only; the dopant is assumed to sit on the Pb site; atoms placed by a potential; dispersion added at fixed geometry changes how much dissolves by up to about 120 times.
