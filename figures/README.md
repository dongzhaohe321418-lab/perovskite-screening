# Overview graphs

Eight graphs of the current results. `python figures/make_figures.py` redraws them from the data files named below; `python figures/check_headlines.py` recomputes the
numbers quoted here. Detailed versions of figures 1 to 3: [`figures-2026-12-25/`](../results/objective2/defect-transport-2026-12/figures-2026-12-25/).

**Evidence.** *DFT*: PBE energies on atoms placed by a potential. *Potential only*: ORB v3, not confirmed by DFT. *Lattice model*: a random walk with stated energies.
**Hosts** (m02, m12, …) are copies of the crystal FA₁₉Cs₁Pb₂₀I₆₀ with different Cs positions and FA directions. **Every binding value is for a dopant on the Pb site;** for Na the site is not settled (figure 8), for the others it is untested.
Intervals are 95 % t intervals over hosts. With four hosts they are wide and assume roughly normal scatter.

| figure | evidence | n | data |
|---|---|---|---|
| 1a | DFT | 4 hosts | [`fig1_data.csv`](../results/objective2/defect-transport-2026-12/figures-2026-12-25/fig1_data.csv) |
| 1b | DFT | 1 host | [`matrix_m02_table.csv`](../results/objective2/defect-transport-2026-12/dft-readings/matrix_m02_table.csv) |
| 2a | DFT | 4 hosts, one pair of sites each | [`pair_readings.json`](../results/objective2/studies-2026-12/01-two-na-pairs/pair_readings.json) |
| 2b | site model on DFT energies | – | [`na_threshold_model.py`](../results/objective2/defect-transport-2026-12/figures-2026-12-25/na_threshold_model.py) |
| 3 | DFT (filled), potential (open, orange) | 4 hops in 3 hosts | [`true_saddle_dft.csv`](../results/objective2/studies-2026-12/02-true-saddles/true_saddle_dft.csv), [`true_saddle_orb.csv`](../results/objective2/studies-2026-12/02-true-saddles/true_saddle_orb.csv) |
| 4 | DFT; dashed line: potential | the same 4 hops | [`strain_dft.csv`](../results/objective2/studies-2026-12/03-barrier-vs-strain/strain_dft.csv) |
| 5 | potential only | 4 hosts | [`sr300_by_host.csv`](../results/objective2/studies-2026-12/04-sr-at-300K/sr300_by_host.csv) |
| 6 | lattice model | 4 dopant arrangements per point | [`blocking_limit.csv`](../results/objective2/studies-2026-12/05-dopant-coverage/blocking_limit.csv) |
| 7 | potential and DFT | 9 to 12 hosts | [`WP2B_RESULT.md`](../results/objective2/dopant_shell/WP2B_RESULT.md) section 3, [`CORPUS108_RESULT.md`](../results/objective2/paired_pilot/CORPUS108_RESULT.md) |
| 8a | DFT without and with dispersion, defect model at 400 K | 4 hosts | [`na_site_readings.csv`](../results/objective2/studies-2026-12/06-site-check/results/na_site_readings.csv) |
| 8b | DFT | 4 hosts | [`na_read1.json`](../results/objective2/studies-2026-12/06-site-check/results/na_read1.json), [`fig1_data.csv`](../results/objective2/defect-transport-2026-12/figures-2026-12-25/fig1_data.csv) |

## Figure 1. Na attracts the iodide vacancy; Sr and Bi repel it

![Figure 1](fig1_dopant_binding.png)

Energy of the vacancy next to the dopant minus far from it; negative means attraction. (a) Open marks: hosts. Bars: mean and 95 % interval. Na −132 [−165, −98], Sr +138 [96, 180], Bi
+209 [159, 259] meV. The order of Sr and Bi is not resolved (paired difference +71 [−11, +153]). (b) Twelve elements in host m02, exploratory. Ag is hatched because its value was
withdrawn: it leaves the Pb site. **Not shown:** In (+1), which reads −64 meV, against the trend. Its DFT forces were 0.33 eV/Å (0.06 to 0.21 for the others) and its two near sites differ by 169 meV; this limit was set after its value was seen. Zn left the Pb site and was not computed in DFT.
A fifth host, not drawn, agrees (m30, one near and one far site): Na −123, Bi +222 meV.
*Limits:* fixed geometry; one near Sr site in one host was relaxed in DFT and kept its repulsion.

## Figure 2. A pair of Na traps more strongly, but Na helps only below a threshold

![Figure 2](fig2_two_na.png)

(a) Binding of a vacancy between two Na (filled) against twice a single Na (hatched). Numbers: the difference. It is −225, −213, −206 and −79 meV. For the three new hosts the mean is −166
[−353, +21]: the sign repeats, but m26 is so different that the interval includes zero. (b) Each Na on Pb carries charge −1. If vacancies compensate more than the plotted share of it, 1 % Na leaves more
mobile vacancies than the undoped crystal. Dotted lines: mobile-ion densities measured in devices ([arXiv:2508.19403](https://arxiv.org/abs/2508.19403), a preprint), read as if every ion were a vacancy.
**Whether real Na lies above or below the line is not settled.** Figure 8 gives a share of 7 to 99 % without dispersion, above the line for the two lower contents in all twelve cases, and below 1 % with dispersion, below the line in all twelve. This joins a 400 K and a 300 K model, so it is a consistency check only.
*Limits:* for Na on the Pb site (see figure 8); 1 % Na is assumed and may exceed what dissolves; Na placed at random at 300 K; the native vacancy content is an input, not a result.

## Figure 3. Beyond its first shell, Sr changes the barrier by less than the thermal energy

![Figure 3](fig3_sr_barriers.png)

(a) DFT barriers of four hops without a dopant. The old values (414, 234, 269, 325 meV) were read at tops that were not true saddle points. At true saddles they are 225, 177, 250 and 293 meV. (b) Change of these symmetric barriers (saddle minus the mean of both ends) by one Sr. Blue: DFT. Orange: the
potential alone. Bars: DFT mean and 95 % interval over the four hops, 0.0 [−12.4, +12.4] and +7.4 [−1.2, +16.1] meV. Largest DFT shift: +13.2 meV.
*Limits:* DFT energies at saddles located with the potential; two of the four hops share a host; one-way barriers move by up to 24 meV.

## Figure 4. Squeezing the crystal raises the barrier

![Figure 4](fig4_strain.png)

DFT barrier against strain, equal in three directions. Mean change: +40 meV [37, 42] at 1 % compression, −45 meV [−52, −38] at 1 % stretch. The potential (dashed) lies about 33 meV higher but gives the same slope. The intervals are over four hops, two of them in
one host, and cover only the spread between hops. *Limits:* no temperature; a film strained only in its plane will change less.

## Figure 5. Sr still repels the vacancy at 300 K

![Figure 5](fig5_sr_300K.png)

+109 meV [57, 162] at 300 K against +142 meV at 0 K in the same potential. The pass line, 52 meV, was fixed beforehand. With the two-way value for m16, which the rule asks for, the mean is +113 [64, 163]. *Limits:* runs of 3.5 ps; no DFT yet; three of four hosts ran slightly too cool for the rule, and in two of four the halves of the run differ by more than the 40 meV allowed; the data do not show that heat weakens
the repulsion.

## Figure 6. Blocking the neighbours of a dopant hardly slows vacancies at low doping

![Figure 6](fig6_blocking_limit.png)

Diffusion of vacancies when each dopant closes the iodide sites around it. At 1 % dopant: 2, 4 and 10 % slower for 6, 12 and 30 closed sites. *Limits:* random dopants in a simple cubic lattice; grain boundaries are not included.

## Figure 7. GA changes the hopping rate by less than a factor of ten; for Sr, DFT does not settle it

![Figure 7](fig7_ga_sr_equivalence.png)

Change of the barrier by GA or Sr in the crystal, with 95 % intervals. Grey: ±59.5 meV, a factor of ten in rate at 300 K. *Limits:* the potential here is MACE-MP-0, which differs from DFT by 31 meV (RMS) for these changes. The DFT values are single points on the paths of the potential. The tops of these paths have not been checked for the flaw shown in figure 3a.

## Figure 8. Where Na sits is not settled: two readings disagree

![Figure 8](fig8_na_site.png)

(a) Share of the dissolved Na on the Pb site at 400 K, by host. To the right, more PbI₂ is present. Solid lines: PBE, 52 to 99 %. Dashed line: the same cells with dispersion (D3) added, 50 % in all four hosts. Nearly all the rest is interstitial. (b) PBE: Na on the Pb site attracts
the vacancy, interstitial Na repels it (304, 360, 261, 97 meV; with dispersion 352, 379, 279, 121). Hatched: an FA ion turned in one of the cells, so these two values are less certain.
*Limits:* **not a final result.** 50 % is what charge balance alone gives when the two kinds of Na compensate each other, not a preference for the Pb site. D3 may overstate its effect in an ionic solid. Better geometries are predicted to lower the PBE shares too; 12 DFT calculations are
queued. The shares refer to 1 % Na or, if lower, to what dissolves: in PBE 1 % dissolves only at −0.1 eV or below in three hosts and never in m26; at 0 the limit is 0.01 to 0.19 %. Equilibrium only.
