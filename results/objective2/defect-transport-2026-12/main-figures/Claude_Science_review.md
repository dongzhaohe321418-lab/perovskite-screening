# Independent local review, 2026-12-01 (lead)

> **Note, 2026-12-25.** The figures were redrawn after this review: [`../figures-2026-12-25/`](../figures-2026-12-25/). Two statements below are withdrawn: the title "Same order in four hosts" (Sr and Bi are not ordered in m26) and the compensation threshold of 0.4 to 2 % with its dilution factors.

> **Caution, 2026-12-27.** The energies of charged dopants below are at fixed geometry and probably too large; Sr is not affected in this way. [Details](../../../../RESULTS_INDEX.md#caution-of-27-december-2026). **2026-12-29:** the Na values are superseded by [study 11](../../studies-2026-12/11-na-better-geometries/), and the compensation threshold is withdrawn.

Scope: local files only. The node was not started or contacted; nothing was queued. Sources: `batch4_readings.json`, `batch6_readings.json`, `batch8_readings.json`, `neb_dft_readings.json`, the archived c3b and C2 outputs, and Codex's `figures-20261201/` (three PNGs, `double_Na_cycle.csv`). The numbers below were recomputed from raw pw.x energies.

## 1. Two Na neighbours of one vacancy (host m02, V_I(+) at I127 bridging Pb124 and Pb136)

Definitions (all DFT single points, PBE 50/400 Ry, on MACE-MP-0 geometries with a 6 A free region):

- Single neighbour: E_b(j) = E[NaPb j + V127] - E[NaPb j] - E[VB j] + E[host], with the site-matched vacancy cell VB j (region of Pb j).
- Two neighbours: E_b(2) = E[Na2 Pb124,136 + V127] - E[Na2 Pb124,136] - E[V127u] + E[host], where V127u is the vacancy relaxed in the union of the two regions (no archived region contains both Pb).

| quantity | meV |
|---|---|
| E_b single, Pb124 / Pb136 | -138.1 / -159.8 |
| E_b single, far Pb76 / Pb172 | -7.8 / -13.8 (mean -10.8) |
| E_b two neighbours | -523.3 |
| sum of the two single values | -297.8 |
| excess over the sum (site-matched references) | -225.5 |
| excess with VB124 or VB136 used for the double cell | -232.9, -229.4 |
| excess with V127u used for the singles as well (Codex's csv; reproduced) | -236.8 |
| E(V127u) - E(VB124), - E(VB136) | -7.4, -3.9 |

For comparison: Sr +312.6 against a sum of +305.8 (excess +6.8); Bi +435.7 against +583.6 (excess -147.9).

Reading. The excess for Na is -225 to -237 meV, depending on which vacancy reference is used. The choice of reference moves it by at most 11 meV. The monopole image term of charged cells cancels in "two neighbours minus sum of singles": in units of the periodic point-charge energy, the singles give +2 each (charges D+V 0, D -1, V +1) and the double gives +4 (D+V -1, D -2, V +1). The far-site constant cancels in the same way (two neighbours minus twice the far value: -501.8; twice each single minus far: -276.3).

Limitations, in order of weight:

1. One host and one site pair. There is no replication.
2. Fixed MACE geometry. MACE has no charge. The Newton estimate (DFT forces with the MACE Hessian; indicative only: it failed on one of three validation quartets) gives +32 meV of relaxation for one Na neighbour. The two-neighbour cell has a larger net charge and probably relaxes more. The excess is therefore an upper bound in magnitude until a DFT relaxation exists.
3. Dipole and higher image terms are not removed. They differ between the one- and two-neighbour cells, and their size has not been estimated.
4. The mechanism is not tested. The proposed one is polarisation of the bridging iodide by one charged neighbour, absent between two equal charges. It is consistent with the bridging iodide being pushed 0.04 to 0.05 A off-centre (DFT force 0.11 to 0.13 eV/A) next to one Na and centred (0.00 eV/A) between two, but that is all the evidence so far.
5. Bi shows an excess of the same sign (-148 meV), so the effect is not a property of the acceptor alone.

## 2. Direct DFT relaxation in m30: Na_Pb and Bi_Pb near (Pb136) and far (Pb76), V_I at I127

### Structures and charges

- m30 vacancy site: I127 (the removed iodide in VB136 and VB76; checked against the hostB inputs). It bridges Pb124 (3.21 A) and Pb136 (3.19 A). Pb136 is first shell (Sr-vacancy distance 3.38 A in the relaxed Sr136 + V cell); Pb76 is far (11.92 A).
- Starting geometries: the DFT-relaxed Sr cells of C2 (`s2r_m30_Sr136o0_{novac,vac}.final.extxyz`, `s2r_m30_Sr76o0_{novac,vac}.final.extxyz`) with Sr replaced by Na or Bi. Index of the substituent: 136 in the 233-atom D cell, 135 in the 232-atom D+V cell (I127 removed); 76 in both far cells. The same free sets apply: 70 / 69 atoms (B136), 100 / 99 atoms (B76). All fixed atoms then coincide with those of the four C2 references.
- tot_charge: Na D -1, Na D+V 0; Bi D +1, Bi D+V +2 (host 0, V +1, as in c3b). Electron counts, from the m02 cells of identical composition: Na 1066 / 1058, Bi 1070 / 1062.
- Settings: as C2 (BFGS relaxation; forc_conv_thr 7.8e-4 Ry/bohr; etot_conv_thr 1e-5 Ry; 50/400 Ry, now shown to be converged for these binding energies to below 1 meV by batch 13; one shifted k-point; gaussian 0.005 Ry).
- E_b(j) = E[X j + V] - E[X j] - E[VB j] + E[hostB j]; association at the relaxed tier = E_b(136) - E_b(76). Reference values of C2 for Sr, recomputed: E_b(136) = +132.27, E_b(76) = +16.27, near minus far = +116.00 meV.

### The four C2 references

| cell | role | charge | free atoms | configurations | wall (h, 64 ranks) | min per configuration | final validity |
|---|---|---|---|---|---|---|---|
| hostB136 | host, region B136 | 0 | 70 | 83 | 5.83 | 4.21 | valid |
| VB136 | V, region B136 | +1 | 69 | 79 | 5.52 | 4.19 | valid |
| hostB76 | host, region B76 | 0 | 100 | 165 | 12.05 | 4.38 | valid |
| VB76 | V, region B76 | +1 | 99 | 193 | 14.36 | 4.46 | **check 5 failed** |

Wall times of the Sr cells (the same regions): Sr136 D 6.10 h (81 configurations), Sr136 D+V 5.50 h (75); Sr76 D 10.65 h in the last of three parts (142 configurations in all; the first two parts stopped early), Sr76 D+V 10.54 h (136). Rate 4.19 to 4.65 min per configuration.

### VB76

QE converged, but VB76 failed the partner check against hostB76 (check 5). Outside the 6 A region, 7 inorganic atoms moved by up to 0.38 A (atom 208, 10.6 A from the centre) and 7 FA molecules shifted, one of them (carbon 211, 7.9 A out) turning by 24.7 deg. Inside the region FA carbon 127 turned by 28.8 deg. The vacancy cell therefore carries a different FA state from hostB76. In C2 this was handled by amendment (fail_replan, far quartet only). The cells Sr76 D+V (against VB76) and Sr76 D (against hostB76) each passed their own partner check. In E_b(76) = (E[D+V] - E[VB76]) - (E[D] - E[hostB76]), a state carried by VB76 cancels if, and only if, the new D+V cell stays in VB76's state and the new D cell in hostB76's.

Proposed handling, to be fixed before any run:

- Base case: use VB76 as it is. Start the far D+V cells from the Sr76 D+V geometry, which is already in VB76's state, and the far D cells from the Sr76 D geometry. Each new cell must pass check 5 against its partner (D+V against VB76, D against hostB76) and have no FA turn above 10 deg against it. If both pass, VB76 enters E_b(76) as in C2. The report states that VB76 fails check 5 against hostB76 and why that does not enter E_b.
- If either far cell fails its partner check: re-relax a matched vacancy reference VB76' from the Sr76 D+V final geometry with Sr put back to Pb (the m06 repair rule). That is one more far relaxation, about 14 h. Report E_b(76) with both references.
- Not acceptable: using VB76 for a D+V cell that relaxed out of VB76's FA state, or mixing a relaxed near value with a fixed-geometry far value.

### Budget (node about CNY 18 per hour; 64 ranks, one relaxation at a time)

| item | cells | node-h, from the C2 range | CNY |
|---|---|---|---|
| near, Pb136: Na D, Na D+V, Bi D, Bi D+V | 4 | 22.0 to 24.4 (5.5 to 6.1 each) | 400 to 440 |
| far, Pb76: the same four | 4 | 42.2 to 57.4 (10.5 to 14.4 each) | 760 to 1030 |
| boot, checks, pulls | - | about 1 | about 20 |
| **base total** | 8 | **65 to 83** | **1180 to 1490** |
| contingency: VB76' if a far partner check fails | 1 | about 14.4 | about 260 |
| contingency: one restart of a stopped part (Sr76 D needed three parts) | - | up to 1 | up to 20 |
| **ceiling** | 9 | **about 98** | **about 1770** |

- Uncertainty of the estimate: the C2 numbers are for Sr starts from MACE geometries. Starting from DFT-relaxed Sr geometries should need fewer configurations, but that is untested. Charged cells (especially Bi D+V, charge +2) may need more SCF cycles per configuration. I would not plan on less than the C2 range.
- A near-only run (4 cells, 22 to 24 h, about CNY 420) is not interpretable alone. The far constant of a charged cell is element-specific (Bi +61, Na -13 meV at the MACE tier) and is not known at the relaxed tier.
- A cheaper split, if needed: Na and Bi near plus Bi far (6 cells, about 44 to 54 h). This leaves the Na far value at the MACE tier, which I do not recommend (mixed tiers).
- Stop rules to set in advance: a part ends at its nstep; at most one restart per cell; a cell not converged after its second part is reported as unconverged, not rerun; total cap 98 node-h. Above that, Eric decides.

## 3. The three figures (Codex, `figures-20261201/`)

All plotted values that I checked agree with the readings files.

### Figure 1, four-host association (`fig1_association.png`)

Correct values: Na -138.1, -150.3, -137.2, -101.5; Sr +155.0, +114.3, +116.5, +166.5; Bi +233.3, +214.7, +224.9, +162.9; means -132, +138, +209 meV. Hosts are distinguishable; the zero line is shown.

Changes needed:

1. The axis label "association energy" claims more than the quantity is. It is the first-shell E_b minus the far-site E_b of the same element: a first-shell binding relative to a far site 11 to 12 A away, with the finite-size constant of the charged cell removed. Suggested label: "Binding to V_I+ relative to a far site (meV)". The caption should say so and give the geometry tier (DFT single points on MACE-MP-0 geometries).
2. Show the spread, not only the mean bar: 95 % intervals for n = 4 hosts (t distribution) are Na [-165, -98], Sr [+96, +180], Bi [+159, +259] meV.
3. The host pattern is informative and could be shown with thin lines joining each host across Na, Sr, Bi. m26 is weakest for both charged dopants (Na -101.5, Bi +162.9) but strongest for Sr (+166.5).
4. Caption: the vacancy reference is the site-matched cell. For m16 Na the value without it is -132.7, and with it -137.2.
5. Title: a claim title, e.g. "Same order in four hosts: the acceptor traps, the isovalent and the donor ion repel". The "Mean" column on the right can go if the mean is marked on the data.

### Figure 2, Sr static association and barriers (`fig2_sr_barriers.png`)

Panel a puts the static first-shell values (114 to 167 meV) and the barrier shifts (-6.5 to +3.4 meV) on one axis. That conveys the contrast but compresses the barrier data into the zero line. Problems:

1. **The two "m00 · p0" rows are not independent.** The DFT NEB started from the same ORB band whose three DFT images gave the -6.5 single-point value; its stage-1 path reproduced -6.5, and after five steps both KRA values fell by about 1.1 meV. Show one row for m00 · p0 with two markers (DFT on ORB band; converged DFT NEB). Do not count it twice among the four paths.
2. **Controls are missing.** Without the far placement (F: +2.9, +5.7, +2.2, +4.8 meV) and the nearest-neighbour positive control (N: +43.2, -14.3, -11.0, +35.9 meV), the reader cannot judge whether the method could see a shift. The paired comparison is second shell minus far: mean -5.4, s.e. 1.5 meV (n = 4).
3. "Single-point barrier" should read "KRA shift, DFT on the three central images of an FA-free ORB band". The quantity should be defined: KRA = E(saddle) - [E(initial) + E(final)]/2, i.e. the symmetric part of the barrier.
4. The FA-frozen tests (MACE bands with DFT single points, m00 and m01: second shell +6.3, +4.6; far +2.8, +2.6 meV) are omitted. Either add them as a separate marker or state why not. Those bands are not converged saddles (DFT climbing-image force 0.78 to 1.01 eV/A).
5. The static squares come from hosts m02, m12, m16, m26. The barrier rows come from paths in m00, m01 and m02. Say so; the reader will otherwise assume they come from the same cells.
6. Suggested layout: a broken x axis or two subpanels (static, 0 to 200 meV; KRA shifts, -20 to +50 meV with the N control).
7. Panel b: the two curves lie on top of each other. That is the message, but the numbers should be printed: KRA 413.2 and 406.7 meV, both converged at 0.05 eV/A in five steps. Caption: the 0.02 eV/A runs (tight002) did not converge and are not shown; at step 25 their difference was -8.1 meV.
8. Panel titles should be claims, e.g. "Sr repels the vacancy but does not change outer-shell barriers".

### Figure 3, vacancy dilution by Na traps at 300 K (`fig3_compensation.png`)

The curves reproduce a Boltzmann site model with one-neighbour energy -132 meV. My Fermi-Dirac site model gives 4.3x and 18.7x (saturating) and 7.0x and 92x (additive) at 1 % and 5 % Na; Codex's 4.2x, 16.9x, 6.9x and 83.3x. The small differences presumably come from k_BT, E1 or site counting; worth reconciling. Two substantive problems:

1. **Neither rule is the DFT result.** The DFT energy of a vacancy between two Na is -523 meV (m02). That is more than twice the single value; the additive rule assumes -264 meV. With that value, at fixed total vacancy content below the density of doubly coordinated iodide sites (3c^2 per formula unit: 3e-4 at 1 % Na, about 1.1e18 cm^-3; 7.5e-3 at 5 %), nearly all vacancies sit on double sites. The dilution factor is then about 4.2e+04 at 1 % Na (total vacancies 1e-6 to 1e-4 per f.u.), not 4 to 7. Above the double-site density the double sites saturate, and the factor returns to about 4 to 6. The figure must either use the DFT double value with the vacancy content stated, or state that it shows the dilute single-trap limit only. As drawn it is neither.
2. **The title says "compensation", but the figure omits it.** An acceptor that is compensated by V_I adds about one vacancy per Na. With full ionic compensation (total vacancies of about c), the free vacancy content at 1 % Na is about 2.5e-3 per f.u. (9e18 cm^-3), whatever the double-site energy, because the double sites saturate. That is 50 to 250 times a native content of 5e-5 to 1e-5 per f.u. (1.8e17 to 3.6e16 cm^-3). So Na_Pb lowers V_I conduction only if almost none of its charge is compensated by V_I. Roughly, the V_I-compensated fraction must be below R x v0 / c, about 0.4 to 2 % at 1 % Na with R = 4. That is the real "compensation threshold", and it is a statement about the compensation mechanism, not about concentration. It is also consistent with Senocrate and Maier's observation that Na raises the ionic conductivity of MAPbI3.
3. Further: the y axis label ("vacancy concentration ratio at equal conductivity") needs a definition in the caption (total over free vacancy content, at fixed total). The native vacancy content enters every compensation statement and is not computed here. Mobility differences between free and trapped vacancies (trap escape and diffusion within trap pairs) are not included. Interstitial Na (a donor, as in Zhao et al. 2022) is a different defect and must not be compared on this axis.

Numbers behind this section: `redesign/defect_chem/trap_dilution_check_20261201.json` (also in this folder).

## 4. Bottom line

1. The two-Na excess is reproducible from the archive: -225 meV with site-matched references, -237 meV with a common vacancy reference. It is robust to the reference choice, but it rests on one host, one site pair and fixed MACE geometry, so it is an upper bound in magnitude.
2. The m30 relaxation set is well defined: 8 relaxations started from the relaxed Sr cells, with the four C2 references. Base cost 65 to 83 node-h (CNY 1180 to 1490); ceiling with the VB76 contingency about 98 h (about CNY 1770). VB76 may be used only with pre-set partner checks, as above.
3. Figure 1 is sound after relabelling and adding intervals. Figure 2 double-counts m00 · p0 and lacks the controls. Figure 3 should be redrawn: with the DFT double-site energy and with compensation included, its message reverses. Under ionic compensation Na_Pb increases mobile vacancies; trapping dominates only if V_I compensation is almost absent.
