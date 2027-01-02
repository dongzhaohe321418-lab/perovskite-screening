# Can a little La or Y on the Pb site lower the number of iodide vacancies? Reading rules

Fixed on 2026-12-25, before any DFT run of this set. This is not a formal pre-registration.

**Already known.** In m02: DFT energies of La and Y on four Pb sites, each with and without V_I at I127 (November), and of the host, V_I and three iodide interstitials. La and Y repel the vacancy there (near minus far +444 and +270 meV). **Not known:** the energy of LaI3 and YI3 in these settings, PbI2, V_FA, V_Pb (Na-site set, not run yet), and La and Y in any second host. No solubility or defect number could be computed.

## Idea

La(3+) or Y(3+) on a Pb(2+) site carries charge +1. The crystal stays neutral, so positive V_I must become rarer or negative defects more common. If the extra charge is taken up by Pb or FA vacancies, the number of moving iodide defects falls. If it is taken up by iodide interstitials, one moving ion replaces another and nothing is gained.

## Cells (14 calculations)

- **Bulk (4):** LaI3 (PuBr3 type) and YI3 (BiI3 type), each relaxed in PBE and at the experimental lattice. Same cut-offs, k-point density and smearing as the bulk cells of the Na-site set.
- **Second host m26 (8):** La and Y on Pb124, Pb136, Pb76, Pb172, no vacancy (+1). Geometries and gates come from the set "nine more dopants in a second host" (labels s7_m26_...). Whichever set runs first supplies the energies to the other.
- **Pair (2):** La and Y on Pb124 with the interstitial at bridge I49 in m02 (charge 0), the arrangement already run for Na, Sr and Bi.

From other sets, not run again: PbI2, CsI, V_FA, V_Cs, V_Pb in m02 (Na-site set); V_I, I_i, V_FA, V_Pb in m26 at zero strain (defect-strain set).

## Model

The scheme of na-site-check/PRESPEC.md, unchanged: 19 mu(FAI) + mu(CsI) + 20 mu(PbI2) = E(host); mu(CsI) = E(CsI bulk); d = mu(PbI2) - E(PbI2 bulk), main window -0.2 to 0 eV; Fermi level from charge neutrality without free carriers; 400 K; dilute site counting; image term with eps = 10, varied 5 to 25. Added: La_Pb and Y_Pb (+1, one site per Pb) and the pair with I_i (charge 0, 6 interstitial bridges next to each Pb). mu(LaI3) cannot exceed E(LaI3 bulk), same for YI3; this limit gives the solubility.

Quantities, at a total dopant content of 0.1 % per Pb, or at the solubility if that is lower:

- R = [V_I without dopant] / [V_I with dopant]
- M = ([V_I] + [free I_i]) with dopant / ([V_I] + [free I_i]) without dopant
- c_max = solubility per Pb

## Rules, for La and Y separately

1. **Go on** (next step: barriers and electronic levels): c_max >= 0.1 %, R >= 10 and M <= 0.5, over at least half of the main window at the central values.
2. **Drop:** M > 1 over the whole main window (interstitials take up the charge), or c_max < 0.01 % over the whole main window.
3. **Not settled:** anything else, or if shifting E(I_i) by -0.15 eV, or E(dopant) by +0.15 eV, turns rule 1 into rule 2.
4. **Second host.** Rules 1 and 2 are evaluated in m02 and in m26. They must agree; otherwise the result is "depends on the host".
5. **Pair.** Reported as E[pair] - E[dopant] - E[I_i] + E[host]. Below -0.15 eV the dopant is said to hold interstitials. This is one site and a constrained geometry, so it changes no rule by itself.

An undoped vacancy number is an output of the model. It is compared with the measured 4.9e-5 to 1.1e-3 mobile ions per formula unit; if it is more than 100 times away, R and M are also given with the undoped number set to the measured range.

## Validity

SCF converged, JOB DONE, expected even electron count; dopant within 1 A of the site; no I...I contact of the interstitial below 3.6 A. One rerun with mixing_beta halved. All cells are reported.

## What this cannot show

Growth is not equilibrium, so films may hold more or less dopant. La or Y as an interstitial or on the A site, clustering of dopants, neutral defects, grain boundaries, spin-orbit coupling and dispersion are not included; dispersion matters for the layered iodides and is added afterwards as a sensitivity. Bi-like deep levels are not tested here: the electronic step decides that before any claim about performance.

## Amendment, 2026-12-25 14:55 UTC, still before any DFT run

- Rule 3 now uses 0.2 eV instead of 0.15 eV for both shifts. Reason: another study of this project found that full DFT relaxation lowers cells of this kind by 180 to 390 meV; that cancels only in part between matched cells. If its force-corrected relaxation is ready in time, the energies after that correction are used and both versions are given.
- V_Pb(-2) is the least certain compensating defect, because the image term grows as the square of the charge. The rules are therefore also evaluated with E(V_Pb) shifted by -0.2 and +0.2 eV. A change of verdict counts as "not settled".
- Bulk settings, agreed with the Na-site study: Gaussian smearing 0.005 Ry, conv_thr 1e-10, k spacing no coarser than 0.0253 per A. LaI3 11x11x5 and YI3 7x7x7 on the primitive cells.

## Amendment 2, 2026-12-25 19:38 UTC, still before any DFT run

- **Which dopant energy is used.** The four Pb sites of a host are combined at 400 K: E(dopant) = -kT ln[mean of exp(-E_i/kT)]. The same formula is used in m02 and m26. The spread over the sites is reported.
- **Pb124 in m26.** The relaxed cells of the second-host study are used unchanged, so that both studies share one run. For Pb124 that study found a second FA orientation that is lower by 28 meV (La) and 25 meV (Y) in the learned potential. It is not run. The rules are therefore also evaluated without Pb124, and with Pb124 lowered by those amounts. A change of verdict counts as "not settled".
- **Two parts.** Part 1 (12 calculations): four bulk cells and the eight m26 cells. Part 2: the two pair cells in m02, whose geometries are still relaxing. Both share the cap of 2 node-hours. The verdict needs part 1 only; the pairs change no rule.

## Amendment 3, 2026-12-26 03:06 UTC, still before any DFT run

- **Reading script** scripts/analyse_lay.py written and tested with invented LaI3 energies: total charge zero, dopant total equal to the requested content, and the undoped contents equal those of the Na-site script to four digits.
- **Vacancy energy in m02** is the mean of its two sites, I127 (six cells with different free regions, averaged first) and I175. In m26 only I127 exists. m26 has no V_Cs cell, so that defect is left out there (it is rare in m02).
- **Dispersion.** All rules are evaluated for PBE and for PBE + D3(BJ) at the same geometry. If the verdicts differ, both are stated and the result is "depends on dispersion".
- **Undoped number.** Known now from the finished Na-site set: this model gives about 1e-7 vacancies per Pb in PBE without dopant, more than 100 times below the measured range. As fixed above, R and M are therefore also given with that number set to 4.9e-5 and 1.1e-3, by shifting E(V_I) alone. If the verdict of rule 1 would change at those values, this is stated next to the verdict.

## Amendment 4, 2026-12-26 11:25 UTC, after the eight m26 cells and before any verdict

- **What happened.** Both LaI3 relaxations hit their 30 min limit, and the queue then stopped. YI3 and the two pair cells did not run. The total energies of the last LaI3 steps were looked at to judge convergence. No defect energy, solubility or verdict was computed.
- **LaI3.** Its energy comes from one self-consistent calculation at the last geometry of each relaxation (`s9_bulk_LaI3_vcrsp`, `s9_bulk_LaI3_expsp`, read in place of `_vcr` and `_exp`). The last relaxation steps still changed the energy by 0.6 meV (relaxed cell) and 0.09 meV (experimental cell) per 8 atoms, so the error is expected to be a few meV, against the 0.2 eV variations already in the rules. An unfinished relaxation gives an energy that is slightly too high, which makes La look slightly more soluble than it is.
- **YI3.** Same settings and lattices. The start positions are pre-relaxed with MACE-MP-0, to save steps. In LaI3 the same step brought the atoms from 0.156 to 0.030 A of the DFT positions. If a YI3 relaxation runs out of time, it is treated like LaI3.
- **Rules and thresholds:** unchanged. Files: followup/. Own cap 1.5 node-hours.

## Correction 5, 2026-12-26 15:10 UTC, after all results were in

The first reading gave a solubility of 1e-260, the lower clamp of the program. Cause: the LaI3 and YI3 cells hold two formula units (64 electrons), and the script used the energy of the whole cell as that of one. It now uses half. PbI2 and CsI hold one formula unit and were right. No rule, threshold or energy was changed. The invented energies used to test the script were per formula unit, so the test did not catch it. Amendment 4 expected an error of a few meV for LaI3; the closing calculation at the relaxed cell is 38 meV per 8 atoms (19 meV per LaI3) lower than the last relaxation step, because the plane-wave basis is reset for the new cell. The closing value is the one used, as for PbI2.
