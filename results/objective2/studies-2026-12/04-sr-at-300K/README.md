# 04. Does Sr still repel the vacancy at 300 K?

**Answer (potential only, no DFT yet).** Yes: +109 meV (95 % interval 57 to 162, four hosts), against +142 meV at 0 K in the same potential. It passes the
line of 52 meV that was fixed beforehand, but narrowly.

**Checks that were missed.** Three of the four hosts ran slightly cooler than the rule allowed. In m16 and m26 the two halves of the run differ by 53 and 72 meV (limit 40). In m16 a second, two-way method gives 107 instead of 51 meV for the
same pair of sites (limit 30); the rule then asks to quote the two-way value. With it the mean is +113 meV [64, 163], and the verdict is the same. That mixes a value for one pair of sites with averages over sites.

**Limits.** Runs are 3.5 ps long. The data do not show that heat weakens the repulsion: the intervals overlap.

**Next.** 16 DFT points on frames from these runs are queued; no result has been read ([`dft-check/`](dft-check/)).

**Files.** [`RESULT.md`](RESULT.md) (full result and checks), [`PRESPEC.md`](PRESPEC.md) (rules), `sr300_by_host.csv`, `run/` (energies along each run),
`python analyse.py run` (needs numpy and ase).
