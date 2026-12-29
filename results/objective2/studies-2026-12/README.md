# Eleven follow-up studies, December 2026

One folder per question. Each folder has its rules, fixed before the result was read (`PRESPEC.md`), its inputs, its scripts and, where they
exist, its results. Status: 29 December 2026.

**How to read the evidence column.** *DFT*: energies from PBE (Quantum ESPRESSO). *Potential*: the learned potential ORB v3 only; DFT may
change the number. *Lattice model*: a random-walk calculation with assumed energies.

**Dispersion.** The DFT energies are PBE without dispersion unless stated. Adding it at fixed geometry moved near minus far of interstitial Na by at most 74 meV and the gain from 1 % compression from 40 to 37 meV, but raised the energy of an iodide vacancy by 0.40 to 0.52 eV. Conclusions on vacancy numbers therefore depend on it (study 06); for the Sr shifts and the other dopants it is untested here.

> **Caution, 27 December 2026 (updated 29 December).** Energies of Bi, La and Y (studies 01, 07, 09) are probably too large, because the atoms were held where a potential had placed them. The Na values of study 01 are superseded by study 11. Sr is not affected in this way. [Details](../../../RESULTS_INDEX.md#caution-of-27-december-2026).

| # | question | answer so far | evidence | status |
|---|---|---|---|---|
| [01](01-two-na-pairs/) | Do two Na hold a vacancy more strongly than two separate Na? | Yes in all four hosts. Sizes for Na superseded by study 11 | DFT, fixed geometry | **done** |
| [02](02-true-saddles/) | Do Sr and Bi shift the vacancy barrier at true saddle points? | Sr: by less than 14 meV beyond its first shell. Bi: undecided, single hops move by up to 49 meV. The earlier absolute barriers were too high | DFT at saddles from the potential | **done** beyond the first shell; at its edge potential only |
| [03](03-barrier-vs-strain/) | Does strain change the barrier? | 1 % compression raises it by 40 meV, 1 % stretch lowers it by 45 meV. Squeezed only in its plane: about 15 to 18 meV per 1 % (estimate) | DFT at saddles from the potential | **done**, equal strain in three directions |
| [04](04-sr-at-300K/) | Does Sr still repel the vacancy at 300 K? | Yes, +127 meV (95 % 110 to 143, eight hosts) | potential; energies checked by DFT in 4 of 8 hosts | **done** |
| [05](05-dopant-coverage/) | How much can a dopant slow vacancies by blocking its neighbours? | About 2 % at 1 % dopant, 8 % at 5 % | lattice model | **done** |
| [06](06-site-check/) | Do Na and Sr sit on the Pb site at all? | Na: with dispersion about half, the rest is interstitial and repels the vacancy; few vacancies form. Without dispersion 51 to 99 %. Sr: yes, more than 99.99 %, except beside about 1 % of fixed acceptors | DFT, four methods | **done** |
| [07](07-m30-relaxation/) | Do the Na and Bi results survive DFT relaxation? | Bi: yes in one host, but smaller: +222 meV fixed, +134 meV relaxed with 70 or 100 atoms free (indicative only: one reference cell failed a validity check). Na: not relaxed here (see study 11); −123 meV fixed | DFT | Bi **done**; 4 Na cancelled |
| [08](08-second-host-dopants/) | Do nine more dopants behave the same in a second host? | not known yet | – | prepared, on hold |
| [09](09-la-y-donors/) | Can a little La or Y lower the number of vacancies? | Only a little: 4.5 times at best at 0.1 % La, 1.3 times if the film starts with many. Verdict by the rules: depends on dispersion | DFT and defect model, two hosts | **done** |
| [10](10-defect-cost-vs-strain/) | Does strain change the cost of a vacancy? | Not settled. With 1 % compression, a vacancy formed with an interstitial costs 40 to 73 meV more; if FAI leaves, −12 to +31 meV, depending on dispersion | DFT, fixed geometry, two hosts | **done**, equal strain in three directions |
| [11](11-na-better-geometries/) | Do the Na results survive better geometries? | Na still attracts, but by −56 instead of −129 meV; a pair adds 30 to 182 meV. The Na threshold and strong trapping are withdrawn | DFT; Pb, I and Na moved with a corrected potential, four hosts | **done** |

Graphs of 01 to 06 and 09 to 11: [`../../../figures/`](../../../figures/).

**The assumption behind most of this:** the dopant sits on the Pb site. For Na, study 06 finds that it holds for about half of the Na. For Sr it
holds, except beside about 1 % of fixed acceptors. For the other dopants it has not been tested. Every binding result here means "for a dopant on the Pb site".

**Check the DFT results.** `python check_dft.py` recomputes studies 02, 03, 04 (DFT part), 06, 07, 09 and 10 from the raw outputs; `python 01-two-na-pairs/check_pairs.py` does the same for 01 and `python 11-na-better-geometries/check_na.py` for 11.

**Names.** `m02`, `m12`, `m16`, `m26`, `m30`: "hosts", copies of the same crystal (FA₁₉Cs₁Pb₂₀I₆₀, one iodide missing where stated) that differ in
where Cs sits and how the FA ions point. `m02p1`: a hop (path 1) in host m02. `V127`: the vacancy at iodide site 127. `PRESPEC.md` files are kept as
they were written, so they use the folder names of that time: `na-pair-hosts` = 01, `barriers-bi-na` = 02, `barrier-strain-dft` and
`design-plan/strain-orb` = 03, `sr-300k` = 04, `na-site-check` = 06, `m30-na-bi-relax` = 07, `dopants-second-host` = 08, `la-y-donor` = 09, `defect-strain` = 10, `frozen-atom-check` = 11.
Scripts marked as a record call private archives or a potential checkpoint and do not run from this repository alone.
