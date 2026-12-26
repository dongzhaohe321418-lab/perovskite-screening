# 02. Vacancy barriers at true saddle points

**Answer (DFT energies at saddles located with the ORB potential).**

1. The earlier barriers were too high. Their tops were not true saddle points: they had 7 to 15 extra downhill directions, nearly all rotations of FA.
2. Sr outside its first shell still hardly matters: every shift is below 14 meV, less than the thermal energy at 300 K (26 meV).

| hop | old barrier, superseded | **barrier at the true saddle** | shift by Sr, second shell (about 7 Å) | shift by Sr, far (about 10 Å) |
|---|---|---|---|---|
| m00p0 | 414 | **225** | −8.5 | +13.2 |
| m01p0 | 234 | **177** | +8.0 | +9.7 |
| m02p0 | 269 | **250** | −4.6 | +0.4 |
| m02p1 | 325 | **293** | +5.1 | +6.3 |
| mean, 95 % interval, 4 hops | | | 0.0 [−12.4, +12.4] | +7.4 [−1.2, +16.1] |
| the same, 3 hosts (m02 averaged) | | | −0.1 [−20.6, +20.4] | +8.8 [−3.6, +21.1] |

All in meV. "Barrier" is the symmetric barrier: the saddle minus the mean of the two ends. By the rule fixed beforehand both positions read "no shift that matters", because the
intervals lie inside ±26 meV. The earlier limit of 7 meV is replaced by 14 meV. **One-way barriers move more, by up to 24 meV,** because Sr also changes the energy
difference between the two ends.

**How good is the potential here?** Its Sr shifts agree with DFT within 8 meV; its absolute barriers are 17 to 44 meV too high ([`true_saddle_orb.csv`](true_saddle_orb.csv)).

**Potential only, not checked in DFT:** entering the first shell of a dopant costs on average 113 meV more next to Sr and 162 meV more next to Bi. The potential
does not know the charge of a dopant, so the Bi numbers in particular need DFT.

**Limits.** The saddles are those of the potential; DFT curvatures were not computed. The estimated effect of further relaxation on the shifts is at most 1.5 meV. Two of the four hops share a host.
0 K, PBE without spin–orbit coupling or dispersion. In m00p0 one FA turns by about 80 degrees during the hop.

**Next.** 27 DFT points for Bi outside its first shell are queued. The other Bi points and part C are prepared. Bi is a test of charge, not a proposed additive: it brings a deep trap.

**Check it.** `python ../check_dft.py` recomputes the table from the raw outputs and compares it with [`true_saddle_dft.csv`](true_saddle_dft.csv).

**Files.** [`RESULT_A.md`](RESULT_A.md) (reading by the rules), [`PRESPEC.md`](PRESPEC.md) (rules), `dft-outputs/partA/` (39 runs, all converged), `dft-inputs/`, `hosts/` (dopant-free hops),
`geometries.tar.gz` (all dopant cells), `scripts/` (`make_table.py` rebuilds the table of the potential; the others are a record).
