# 06. Which site do Na and Sr occupy?

**Answer for Na: not settled.** Two DFT readings of the same cells disagree.

| reading | Na on the Pb site | vacancies per dissolved Na |
|---|---|---|
| PBE | 52 to 99 %, by host and PbI₂ content | 0.04 to 0.99 |
| PBE + D3(BJ) dispersion, fixed geometry | 50 % in all four hosts | below 0.01 |

Nearly all the rest is interstitial, between the lattice sites. A share of 50 % is what charge balance gives when Na on Pb (−1) and interstitial Na (+1) compensate each other; it is not a preference for the Pb site. The likelier picture is half and half with few
vacancies. D3 may overstate its effect in an ionic solid, so it shows a direction, not a final number.

**Firm in both readings:** interstitial Na *repels* the vacancy. With D3: +352, +379, +279, +121 meV.

**The PBE reading by host**

| host | share on the Pb site, % (PbI₂-poor / middle / PbI₂-rich) | vacancies per dissolved Na | interstitial Na and the vacancy, meV |
|---|---|---|---|
| m02 | 99 / 93 / 83 | 0.99 / 0.86 / 0.65 | +304 |
| m12 | 98 / 87 / 73 | 0.96 / 0.74 / 0.46 | +360 |
| m16 | 79 / 60 / 55 | 0.57 / 0.20 / 0.10 | +261 (FA turned) |
| m26 | 61 / 55 / 52 | 0.22 / 0.11 / 0.04 | +97 (FA turned) |

400 K, 1 % Na or saturation, equilibrium. The three columns are PbI₂ chemical potentials of −0.2, −0.1 and 0 eV; at 0 the crystal is in equilibrium with solid PbI₂.

**How much Na dissolves (PBE).** In this model 1 % Na dissolves only when PbI₂ is scarce: the limits at −0.2 / −0.1 / 0 eV are 31 / 1.8 / 0.13 % (m02), 41 / 2.5 / 0.19 % (m12), 22 / 1.5 / 0.14 % (m16) and 0.55 / 0.06 / 0.01 % (m26). Values above a few per cent
are outside the model. The shares in the table refer to 1 % or to the limit, whichever is lower.

**What the PBE reading changes, by the rules fixed beforehand ([`PRESPEC.md`](PRESPEC.md)): rule 2, "change".**
- Every Na claim must read "for Na on the Pb site".
- "One vacancy per Na" fails as a general statement: the two kinds of Na have opposite charges and partly cancel.
- The PBE reading alone would let the four Na relaxations of study [07](../07-m30-relaxation/) go ahead. They are on hold because of the second reading.

**How far to trust it.**
- Better geometries are predicted, not yet computed in DFT, to lower the PBE shares: m02 79 / 60 / 53 %, m26 53 / 51 / 50 %. Twelve calculations (`second/`) are queued; the final verdict uses them.
- The table is the most favourable case for "Na on the Pb site with a vacancy".
- The 50 % mark in the rules is a weak test, because charge balance alone keeps the share near or above 50 %. The worst of all variants gives 49.7 %.
- The table by host was added after the first reading and is not part of the rules. Only the energies of Na on Pb, interstitial Na and the vacancy are specific to each host; the other defects have their m02 energies.
- Not included: surfaces, grain boundaries, kinetics, vibrational entropy.

**Sr: not known yet.** 13 calculations are queued. Rules: [`sr/PRESPEC_SR.md`](sr/PRESPEC_SR.md). They also ask how much Sr dissolves. Published work disagrees on the site of Sr.

**Check it.** `python ../check_dft.py` recomputes both readings from raw outputs, public energies and `results/d3_energies_eV.json` ([`na_site_readings.csv`](results/na_site_readings.csv)). The D3 energies themselves come from `scripts/s49_d3.py` (needs dftd3).

**Files.** [`RESULTS.md`](RESULTS.md) (full reading), `results/`, `outputs/` (28 runs, all converged), `inputs/`, `geometries.tar.gz`, `geometries_m02/`, `correction_test_m30.jsonl` (test of the planned force correction),
`scripts/` (`analyse_nasite.py` and `hosts_na.py` read the outputs; the builders are a record). `PROJECT_FILES/` in a script stands for a private folder.
