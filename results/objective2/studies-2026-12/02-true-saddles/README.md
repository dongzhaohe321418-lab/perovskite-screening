# 02. Vacancy barriers at true saddle points

**Answer (DFT energies at saddles located with the ORB potential).**

1. The earlier barriers were too high. Their tops were not true saddle points: they had 7 to 15 extra downhill directions, nearly all rotations of FA.
2. Sr outside its first shell still hardly matters: every shift is below 14 meV, less than the thermal energy at 300 K (26 meV).
3. For Bi outside its first shell the average shift is **undecided**: none is shown and none is excluded. Single hops move by up to 49 meV in either direction.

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

**Bi, a test of charge (DFT, 27 more runs).** Shift of the symmetric barrier in meV, read against a dopant-free cell with the same FA orientations:

| position of Bi | m00p0 | m01p0 | m02p0 | m02p1 | mean, 95 % interval, 4 hops | 3 hosts (m02 averaged) | rule |
|---|---|---|---|---|---|---|---|
| second shell (about 7 Å) | +17.0 | −6.7 | −3.5 | +20.8 | +6.9 [−15.4, +29.2] | +6.3 [−23.5, +36.2] | undecided |
| far (about 10 Å) | −46.8 | +49.4 | +3.0 | +15.0 | +5.1 [−58.2, +68.5] | +3.8 [−116, +124] | undecided |

- This does not show that Bi leaves barriers unchanged. It shows that four hops are too few for a scatter this large; about 12 would be needed for the far position.
- **A dopant effect read from one hop can mislead,** even with the dopant 10 Å away. One-way barriers move by up to 99 meV.
- The long-range charge of Bi does not explain the shifts: the point-charge estimate written before the runs fails, and the potential, which knows no charges, comes within 13 meV of DFT in all eight cases. The cause is not established.

**How good is the potential here?** Its Sr shifts agree with DFT within 8 meV; its absolute barriers are 17 to 44 meV too high ([`true_saddle_orb.csv`](true_saddle_orb.csv)).

**Potential only, not checked in DFT:** entering the first shell of a dopant costs on average 113 meV more next to Sr and 162 meV more next to Bi. The
DFT inputs for these hops exist but have not been run and are not scheduled, so do not quote these numbers as DFT.

**Limits.** The saddles are those of the potential; DFT curvatures were not computed. The estimated effect of further relaxation on the shifts is at most 1.5 meV for Sr and 2.6 meV for Bi. Two of the four hops share a host.
0 K, PBE without spin–orbit coupling or dispersion. In m00p0 one FA turns by about 80 degrees during the hop.

Bi is a test of charge, not a proposed additive: it brings a deep trap.

**Check it.** `python ../check_dft.py` recomputes the table from the raw outputs and compares it with [`true_saddle_dft.csv`](true_saddle_dft.csv).

**Files.** [`RESULT_A.md`](RESULT_A.md) (Sr) and [`RESULT_B1.md`](RESULT_B1.md) (Bi): readings by the rules, [`PRESPEC.md`](PRESPEC.md) (rules), `dft-outputs/` (`partA` 39 runs, `partB` 27 runs, all converged), `dft-inputs/`, `hosts/` (dopant-free hops),
`geometries.tar.gz` (all dopant cells), `scripts/` (`make_table.py` rebuilds the table of the potential; the others are a record).
