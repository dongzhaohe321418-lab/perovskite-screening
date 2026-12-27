# 06. Which site do Na and Sr occupy?

## Na

> **Caution, 27 December 2026.** The repulsion between interstitial Na and the vacancy, and the attraction by Na on the Pb site, were computed at fixed geometry. The second is probably too large; the first was not estimated. The limit at which Na does harm, used below, may be several times lower. The site shares were not tested for this. [Details](../../../../RESULTS_INDEX.md#caution-of-27-december-2026).

**Answer.** With dispersion forces included, about half of the Na sits on the Pb site (charge −1) and half between the lattice sites (charge +1), in all four hosts. The two balance each other, so few vacancies form. All 40 calculations are read.

| share on the Pb site, % (PbI₂-poor / middle / PbI₂-rich) | m02 | m12 | m16 | m26 |
|---|---|---|---|---|
| PBE without dispersion | 99 / 95 / 80 | 98 / 85 / 64 | 77 / 59 / 52 | 61 / 53 / 51 |
| PBE + D3(0) | 50 / 50 / 50 | 50 / 50 / 50 | 50 / 50 / 50 | 50 / 50 / 50 |
| PBE + D3(BJ) | 50 / 50 / 50 | 50 / 50 / 50 | 50 / 50 / 50 | 50 / 50 / 50 |
| PBE + D4 | 56 / 51 / 50 | 50 / 50 / 50 | 50 / 50 / 50 | 50 / 50 / 50 |

| vacancies per dissolved Na | m02 | m12 | m16 | m26 |
|---|---|---|---|---|
| PBE without dispersion | 0.99 / 0.90 / 0.60 | 0.95 / 0.70 / 0.28 | 0.54 / 0.18 / 0.05 | 0.21 / 0.06 / 0.03 |
| with dispersion | at most 0.12 (D4); below 0.01 (D3) | below 0.01 | below 0.01 | below 0.01 |
| interstitial Na and the vacancy, meV (PBE) | +304 | +360 | +261 (FA turned) | +97 (FA turned) |

400 K, 1 % Na or saturation, equilibrium. The three values are for PbI₂ chemical potentials of −0.2, −0.1 and 0 eV; at 0 the crystal is in equilibrium with solid PbI₂. Interstitial Na repels the vacancy with every method.

**What it changes, by the rules fixed beforehand ([`PRESPEC.md`](PRESPEC.md)): rule 2, "change".**
- Every Na claim must read "for Na on the Pb site".
- "One vacancy per Na" is withdrawn.
- The four Na relaxations of study [07](../07-m30-relaxation/) are cancelled.

**How far to trust it.**
- The result rests on dispersion. Without it, PBE puts most of the Na on Pb in m02 and m12. Three ways of adding it agree; one of them (D4) lets the coefficients follow the charge of the ion.
- A share of 50 % is what charge balance gives, not a preference for the Pb site.
- **m02 is the least certain host for the number of vacancies.** With D4 up to 0.12 per Na form there, about 21 % of the charge of Na on Pb, above the limit at which Na does harm (about 2 to 4 % for the 0.56 % Na then on Pb; [figure 2b](../../../../figures/README.md) shows it for 1 %). In the literal reading described below D3 gives up to 0.06, and up to 0.28 if Na on Pb is favoured by a further 0.15 eV.
- **A prediction failed.** Better geometries were expected to favour interstitial Na by a further 0.23 to 0.34 eV. In DFT its energy rose, by 65 meV (m02) and 27 meV (m26), because the step was too long. The tables use an interpolation between the two DFT points instead.
  This departs from the rules. Read literally, they give PBE shares of 100 / 100 / 99 % (m02) and 93 / 85 / 71 % (m26), and with D3 53 / 51 / 50 % in m02 and 50 % elsewhere, so the split with dispersion is nearly the same.
- m12 and m16 have no second DFT set; they use the mean of m02 and m26.
- **How much Na dissolves is not given.** The value changes by orders of magnitude with the method. Values in the earlier part of `RESULTS.md` should not be quoted.
- The tables by host, D3(0) and D4 were added after the first reading. Only the energies of Na on Pb, interstitial Na and the vacancy are specific to each host; the other defects have their m02 energies, and the vacancy energy rests on one site in m12, m16 and m26.
- Not included: relaxation with dispersion, surfaces, grain boundaries, kinetics, vibrational entropy.

## Sr

**Answer: the Pb site.** With Sr as the only dopant, more than 99.99 % of the dissolved Sr sits there, in all four hosts and with all four methods. By the rules fixed beforehand ([`sr/PRESPEC_SR.md`](sr/PRESPEC_SR.md)) this is rule 1, "keep": the Sr results need no change.

| on the Pb site, % (1 % Sr; range over 4 hosts and PbI₂ content) | no other dopant | 0.001 % fixed acceptors | 0.1 % | 1 % |
|---|---|---|---|---|
| PBE without dispersion | > 99.99 | > 99.99 | 99.9 to 100 | 98 to 100 |
| with dispersion, three methods | > 99.99 | 99.9 to 100 | 95 to 99 | **50 to 80** |

- **Margin.** Interstitial Sr would have to be a further 1.25 to 1.83 eV lower, or Sr on the A site 1.14 to 1.62 eV lower, before the share dropped below 90 %.
- **Exception.** Interstitial Sr has charge +2 and can balance two acceptors (−1) that are fixed in the film. This matters for co-doping. It was added after the first reading and is not in the rules.
- **How much dissolves: an upper limit only.** SrI₂ + Pb → Sr on Pb + PbI₂ costs −0.09 to −0.08 eV in PBE and −0.02 to +0.04 eV with dispersion. By the rule (PBE) Sr "dissolves at the per-cent level". Ternary phases such as CsSrI₃ are not included, and with D3(BJ) and an error of 0.15 eV the limit falls to 0.4 %.
- **Weak points.** The correction of the interstitial geometry overshot: the energy rose by 545 meV in m02 and fell by only 32 meV in m12. The model uses an interpolation between the two DFT points, and the m02 value in m16 and m26. These cells still have forces of 1 to 2 eV/Å. The missing relaxation would have to be worth
  more than 1.25 eV to change the answer. Bulk SrI₂ was stopped one step before its threshold (last step 0.03 meV), and its energy at the PBE lattice is estimated from its stress.
- Published work disagrees on whether Sr enters the crystal. This study covers equilibrium in the bulk, not surfaces.

Full reading: [`sr/RESULTS_SR.md`](sr/RESULTS_SR.md). Figure: [figure 9](../../../../figures/README.md).

## Files and checks

**Check it.** `python ../check_dft.py` recomputes the tables for Na and Sr from raw outputs, public energies and `results/disp.json` ([`na_site_readings.csv`](results/na_site_readings.csv); `first` and `best` are the geometries before and after the interpolation). The dispersion energies come from
`scripts/s56_disp_methods.py` (needs dftd3 and dftd4). The falls in energy of the hosts, the vacancy and Na on Pb need private outputs and are read from `scripts/s55_line.py`, not recomputed.
For interstitial Sr the same step uses private host outputs; the check reproduces it within 3 meV. `sr/scripts/s58_sr_final.py` holds the model for Sr.

**Files.** [`RESULTS.md`](RESULTS.md) (full reading), `results/`, `outputs/` (28 runs) and `second/outputs/` (12 runs) for Na, `sr/outputs/` and `sr/second/outputs/` (16 runs) for Sr, all converged except bulk SrI₂ (above), `inputs/`, `geometries.tar.gz`, `geometries_m02/`, `correction_test_m30.jsonl` (test of the planned force correction),
`scripts/` (`analyse_nasite.py`, `hosts_na.py` and `s54` to `s57` read the outputs; the builders are a record). `PROJECT_FILES/` in a script stands for a private folder.
