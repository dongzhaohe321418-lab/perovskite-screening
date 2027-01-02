# 03. The vacancy barrier against strain

**Answer (DFT energies at saddles located with the ORB potential).** Squeezing the crystal by 1 % raises the barrier by 40 meV (95 % interval 37 to 42), stretching it by 1 % lowers it by
45 meV (38 to 52). All four hops agree, and so does the potential (+40 and −47 meV).

| hop | −1 % | unstrained | +1 % | change on squeezing | change on stretching |
|---|---|---|---|---|---|
| m00p0 | 263 | 225 | 182 | +38 | −43 |
| m01p0 | 218 | 177 | 137 | +40 | −41 |
| m02p0 | 288 | 250 | 203 | +38 | −47 |
| m02p1 | 334 | 293 | 242 | +41 | −51 |

DFT, in meV. The rule fixed beforehand ([`PRESPEC.md`](PRESPEC.md)) asked for at least 25 meV on average and an increase in all four hops: **confirmed**.

**What it means.** If only the barrier changed, 40 meV would make hops at 300 K about 5 times rarer.

**Limits.**
- The strain is equal in all three directions. A film squeezed only in its plane gains less: about 18 meV per 1 % with the elastic response of the potential, 15 with a Poisson ratio of 0.3. This is an estimate, not DFT, averaged over the three crystal axes ([`in-plane/`](in-plane/)).
- The intervals are over four hops, two of them in one host. They cover the spread between hops, not the error of PBE or of the saddle geometries.
- With dispersion (D3(BJ), fixed geometry, [`d3_barrier_meV.json`](d3_barrier_meV.json)) the means are +37 and −42 meV.
- 0 K. How strain changes the *number* of vacancies is a separate question: study [10](../10-defect-cost-vs-strain/).
- m02p0 at −1 % and m01p0 at +1 % have an FA turned by 19 and 12 degrees. Without them the means are +40 and −47 meV.

**Check it.** `python ../check_dft.py`.

**Files.** [`strain_dft.csv`](strain_dft.csv) (DFT and potential), [`strain_true_saddles.csv`](strain_true_saddles.csv) (potential, with FA turns), `dft-outputs/` (24 runs, all converged; the 12 unstrained ones are in
study [02](../02-true-saddles/)), `dft-inputs/`, `true-saddles.tar.gz`. `saddle_strain_neb.py` made the geometries; `strain_neb.py` is an earlier version whose tops were not true saddles, kept as a record.
