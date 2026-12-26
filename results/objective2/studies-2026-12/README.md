# Nine follow-up studies, December 2026

One folder per question. Each folder has its rules, fixed before the result was read (`PRESPEC.md`), its inputs, its scripts and, where they
exist, its results. Status: 26 December 2026, 02:30 UTC.

**How to read the evidence column.** *DFT*: energies from PBE (Quantum ESPRESSO). *Potential*: the learned potential ORB v3 only; DFT may
change the number. *Lattice model*: a random-walk calculation with assumed energies.

**Dispersion.** All DFT is PBE without dispersion. For interstitial Na (study 06), adding D3 at fixed geometry shifted near minus far by 18 to 48 meV but raised the energy of an iodide vacancy by 0.46 to 0.49 eV, depending on the host. Conclusions on vacancy numbers can therefore depend on it; for barriers, strain and the other dopants it is untested.

| # | question | answer so far | evidence | status |
|---|---|---|---|---|
| [01](01-two-na-pairs/) | Do two Na hold a vacancy more strongly than two separate Na? | Yes in all four hosts, by 79 to 225 meV; how much depends on the host | DFT, fixed geometry | **done** |
| [02](02-true-saddles/) | Does Sr shift the vacancy barrier at true saddle points? | By less than 14 meV beyond its first shell. The earlier absolute barriers were too high | DFT at saddles from the potential | Sr **done**; Bi queued |
| [03](03-barrier-vs-strain/) | Does strain change the barrier? | 1 % compression raises it by 40 meV, 1 % stretch lowers it by 45 meV | DFT at saddles from the potential | **done**, equal strain in three directions |
| [04](04-sr-at-300K/) | Does Sr still repel the vacancy at 300 K? | Yes, +109 meV (95 % 57 to 162) | potential | DFT check queued |
| [05](05-dopant-coverage/) | How much can a dopant slow vacancies by blocking its neighbours? | About 2 % at 1 % dopant, 8 % at 5 % | lattice model | **done** |
| [06](06-site-check/) | Do Na and Sr sit on the Pb site at all? | Na: **not settled**, 52 to 99 % without dispersion, 50 % with it; the rest is interstitial and repels the vacancy. Sr: not known yet | DFT, two readings | Na: 12 more cells queued; Sr queued |
| [07](07-m30-relaxation/) | Do the Na and Bi results survive DFT relaxation? | not known yet. At fixed geometry a fifth host agrees: Na −123, Bi +222 meV | DFT, fixed geometry | 4 Bi relaxations queued; 4 Na on hold |
| [08](08-second-host-dopants/) | Do nine more dopants behave the same in a second host? | not known yet | – | prepared, on hold |
| [09](09-la-y-donors/) | Can a little La or Y lower the number of vacancies? | not known yet | – | first part queued |

Graphs of 01 to 06: [`../../../figures/`](../../../figures/).

**The assumption behind most of this:** the dopant sits on the Pb site. For Na, study 06 finds that it holds only in part, and how far is not settled. For Sr it is
being tested, for the other dopants it has not been. Every binding result here means "for a dopant on the Pb site".

**Check the DFT results.** `python check_dft.py` recomputes studies 02, 03, 06 and 07 from the raw outputs; `python 01-two-na-pairs/check_pairs.py` does the same for 01.

**Names.** `m02`, `m12`, `m16`, `m26`, `m30`: "hosts", copies of the same crystal (FA₁₉Cs₁Pb₂₀I₆₀, one iodide missing where stated) that differ in
where Cs sits and how the FA ions point. `m02p1`: a hop (path 1) in host m02. `V127`: the vacancy at iodide site 127. `PRESPEC.md` files are kept as
they were written, so they use the folder names of that time: `na-pair-hosts` = 01, `barriers-bi-na` = 02, `barrier-strain-dft` and
`design-plan/strain-orb` = 03, `sr-300k` = 04, `na-site-check` = 06, `m30-na-bi-relax` = 07, `dopants-second-host` = 08, `la-y-donor` = 09.
Scripts marked as a record call private archives or a potential checkpoint and do not run from this repository alone.
