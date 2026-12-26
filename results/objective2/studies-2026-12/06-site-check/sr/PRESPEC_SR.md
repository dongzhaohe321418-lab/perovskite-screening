# Which site does Sr occupy, and does it dissolve at all? Reading rules

Fixed on 2026-12-25, before any DFT run of this set (tranche 8), and before the energies of the Na set (tranche 7) were read, except the six bulk energies of that set (CsI, NaI, PbI2), which had been reported. Not a formal pre-registration.

**Already known.** DFT energies of Sr on four Pb sites, with and without a vacancy at I127, in m02, m12, m16 and m26 (first shell minus far about +138 meV on average). **Not known:** bulk SrI2, Sr in the cage, Sr on the A site.

**What is disputed in print** (read through automatic summaries). Marchenko 2021 (arXiv:2106.00447) argues from size and electronegativity, without energies, that alkaline earths have no suitable site in the bulk. Phung 2020 (JACS, "The Doping Mechanism of Halide Perovskite Unveiled by Alkaline Earth Metals") reports incorporation at low doping, with a more n-type film, and surface segregation at high doping. No calculated comparison of the sites was found. The dispute is thus mainly about whether Sr dissolves; the n-type signal is what a donor (Sr in the cage or on the A site) would give, while Sr on Pb is neutral. So two questions are tested.

## Questions

1. Of the Sr that dissolves, what share sits on Pb (Sr_Pb, 0), in the cage (Sr_i, +2), on the A site (Sr_FA, Sr_Cs, +1), or on the A site beside an A-site vacancy (neutral pair)?
2. How much Sr dissolves in equilibrium with SrI2?

## Cells

- m02: Sr_i at two sites, Sr_FA, Sr_Cs, the pair Sr_FA + V_FA. m12, m16, m26: Sr_i at the lowest site found, Sr_FA.
- Bulk SrI2 (Pbca), relaxed in PBE and at the experimental lattice.
- Reused: all Sr_Pb cells of the archive; PbI2, CsI, V_FA, V_Cs, V_Pb, V_I, I_i of the Na set.

Geometry, DFT settings, chemical potentials, window of d = mu(PbI2) - E(PbI2) (-0.2 to 0 eV), 400 K, neutrality without free carriers and image term are those of the Na check (PRESPEC.md). Sr content 0.2, 1 and 5 % per Pb. mu(SrI2) follows from the content and cannot exceed bulk SrI2.

## Rules

Let f_Pb be the share of dissolved Sr on the Pb site.

1. **Keep.** f_Pb >= 90 % over the main window at the central values, and >= 50 % when every Sr_i and Sr_A energy is lowered by 0.15 eV. The Pb-site premise for Sr is then stated as tested.
2. **Change.** Anything between rules 1 and 3: the Sr results are worded "for Sr on the Pb site", with the conditions.
3. **Withdraw.** f_Pb < 50 % over the whole window, also when Sr_Pb is lowered by 0.15 eV: Sr_Pb is a model of a neutral substituent only.
4. **Solubility**, separate from the site: S = exp(-dH/kT) per Pb with dH of SrI2 + Pb(host) -> Sr(host) + PbI2, in each of the four hosts, over the window, with an error of +-0.15 eV. S below 0.1 % everywhere, error included: the paper must say that Sr hardly dissolves. S above 1 % everywhere: "dissolves at the per-cent level". Otherwise "PBE does not decide".
5. **Host spread.** Sr_Pb + 2 V_I(+) + PbI2 -> Sr_i(2+) and Sr_Pb + V_I(+) + mu(PbI2), mu(FAI) -> Sr_FA(+) are given for each host. Opposite signs mean no single answer.
6. If Sr_i or Sr_FA holds more than 10 % of the dissolved Sr under any condition in the main window, its association with V_I is a follow-up, with its own cost. It is not part of this set.

## Limits

Charge-blind geometries (the +2 cell is the most exposed: in November the forces on interstitial Ca were 0.5 eV/A), so the force correction of the Na check is applied to the decisive cells. The image term is four times larger for +2. No ternary Sr phases (for example CsSrI3) are considered, so S is an upper limit. Surfaces are not treated.
