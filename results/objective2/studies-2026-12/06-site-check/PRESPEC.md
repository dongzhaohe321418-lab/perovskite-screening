# Which site does Na occupy, and does it still attract the iodide vacancy there? Reading rules

Fixed on 2026-12-25, before any DFT run of this set (tranche 7). This is not a formal pre-registration.

**Already known when this was written.** In host m02: DFT energies of the host, of the vacancy at I127 and I175, of Na on four Pb sites with and without the vacancy, of three iodide interstitials, and of interstitial Na beside a vacancy at I127 and at I175 (near minus far +304 meV). In m12, m16, m26: host, vacancies, Na on four Pb sites with and without the vacancy. **Not known:** any bulk reference energy (NaI, PbI2, CsI) in these settings, interstitial Na alone, Na on the A site, A-site and Pb vacancies. No formation energy or site preference could therefore be computed.

## Questions

1. At equilibrium, what share of dissolved Na sits on the Pb site (Na_Pb, -1), in the cage as an interstitial (Na_i, +1), and on the A site (Na_FA, Na_Cs, neutral)?
2. On the site it prefers, does Na attract or repel V_I(+)?

## Cells

- **m02:** Na_i at three sites (the bridge site of November and two window sites), one window site also with V at I127; Na on the Cs site and on one FA site; V_Cs(-1), V_FA(-1), V_Pb(-2); the pair Na_Pb + Na_i (neutral).
- **m12, m16, m26:** the lowest interstitial site found beside I127 and the lowest beside I175 (about 11 A away), each alone and with V at I127.
- **Bulk:** NaI (rock salt), PbI2 (2H), CsI (CsCl type), each relaxed in PBE and also at the experimental lattice.

Geometry: MACE-MP-0 medium, the project's 6 A region rule, 0.01 eV/A. Energy: one PBE point, 50/400 Ry, settings of the archived host input. Site searches are made with the potential, which does not know the charge.

## Chemical potentials

- The host is in equilibrium with its parts: 19 mu(FAI) + mu(CsI) + 20 mu(PbI2) = E(host). mu(CsI) = E(CsI, bulk).
- Free variable: d = mu(PbI2) - E(PbI2, bulk). d = 0 is PbI2-rich. Main window: -0.2 to 0 eV; also shown to -0.4 eV.
- mu(NaI) follows from the total Na content (0.45, 1 and 5 % per Pb) and cannot exceed E(NaI, bulk); above that Na precipitates.
- The Fermi level is not an input. It follows from charge neutrality among Na_Pb, Na_i, V_I, I_i, V_A, V_Pb. Free carriers are left out; this is a limit of the model at very iodine-rich conditions.
- T = 400 K (annealing), dilute-limit site counting, per Pb: Pb 1, I 3, A 1, Na_i 3 windows, I_i 3. Each defect gets its mean energy over the computed sites (Na_i: lowest site per host).

Energy differences between defects of the same charge (Na_i against V_I; Na_Pb against V_A and I_i) carry no cell-size correction to first order. For the rest, the point-charge image term q^2 alpha/(2 eps L) is applied with eps = 10 and varied from 5 to 25.

## Rules

Let f_Pb be the share of dissolved Na on the Pb site, bound pairs included.

1. **Keep.** f_Pb >= 90 % over the whole main window at the central values, and >= 50 % when every Na_i and Na_A energy is lowered by 0.15 eV. The Na claims stand and the four Na relaxations go ahead.
2. **Change.** Anything between rules 1 and 3. The Na claims must be worded "for Na on the Pb site", with the range of conditions stated. The four relaxations go ahead only if f_Pb >= 50 % over at least half of the main window at 1 % Na.
3. **Withdraw.** f_Pb < 50 % over the whole main window, also when the Na_Pb energy is lowered by 0.15 eV. The claims about Na as a real additive are withdrawn, Na_Pb is kept only as a model of a -1 charge, and the four relaxations are cancelled.
4. **Self-compensation.** If Na_i and Na_Pb are each above 20 % at the same conditions, the compensation claim of Figure 3 (one vacancy per Na) is withdrawn whatever rule applies above.
5. **Association on the interstitial site.** Near minus far of E_b, per host. "Repels" if the mean over the four hosts is above +50 meV and all four are positive; "attracts" if below -50 meV and all four negative; otherwise "host-dependent".
6. **Host spread.** The reaction Na_Pb(-) + 2 V_I(+) + PbI2 -> Na_i(+) is evaluated in all four hosts. If its sign differs between hosts, no single answer is given.

## Second step, inside the same cap

The November interstitial cells had DFT forces of 0.2 eV/A on Na, so their geometries are poor. After the first step, the potential is corrected by the DFT-minus-MACE forces of each decisive cell, the cell is relaxed again with that correction, and one more DFT point is run (host region, V_I, Na_Pb and Na_i in m02 first). The rules are applied to the energies after this step where they exist. If the correction changes a site difference by more than 0.15 eV, that is reported as the error of the method.

## Validity

A cell counts only if the SCF converged, JOB DONE is printed and the electron count is as expected. Na must stay within 1 A of its start in the D+V cells and the vacant site must stay empty. One rerun with mixing_beta halved. All cells are reported.

## What this cannot show

Kinetics of incorporation, Na at surfaces and grain boundaries, vibrational entropy, spin-orbit coupling and dispersion in the electronic structure. Dispersion (D3) is added afterwards as a sensitivity.

## Amendment 1, 2026-12-25 15:15Z, before any DFT run

- The interstitial search used 5 starts beside I127 (four windows, one random point) and 4 beside I175 per new host, coarse to 0.05 eV/A (80 steps), to save time. Cells were brought near their minimum with LBFGS (same potential, float32) and finished with the project's FIRE run to 0.01 eV/A; every cell converged.
- FA rule added: a D+V cell whose largest unmatched FA turn exceeds 20 degrees is flagged. This holds for the near cells of m16 (28 degrees) and m26 (44 degrees). Their association values are reported, but rule 5 is also stated without them.
- The binding of the pair Na_Pb + V_I in the site model is the mean of Pb124 and Pb136 in m02; the pair Na_Pb + Na_i uses one geometry.

## Amendment 2, 2026-12-25 15:35Z, before any DFT run of this set

The correction of the second step was tested on the eight finished m30 relaxations (host, V, Sr, Sr + V; two regions), using only their first DFT point. With a restraint of 0.3 eV/A^2 it predicts gains of 130 to 225 meV where full DFT relaxation gave 179 to 391 meV, and it gets the sign of all six differences between a defect cell and its matched host right (predicted -11 to -26 meV, DFT -13 to -48 meV). So: the restraint 0.3 eV/A^2 is used, host and defect are corrected in the same free region, only differences are used, and the correction is taken as a partial one. Without a restraint it overshoots (hostB136: 258 predicted against 179 meV) and is not used.
