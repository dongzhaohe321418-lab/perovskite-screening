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
