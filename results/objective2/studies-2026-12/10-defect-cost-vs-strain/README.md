# 10. Does squeezing the crystal change the cost of an iodide vacancy?

**Answer (DFT, two hosts): it depends on how the vacancy forms. By the rules fixed beforehand ([`PRESPEC.md`](PRESPEC.md)) the question is "not settled".**

Change of the energy per vacancy for 1 % compression, equal in all directions, in meV. Positive: squeezing makes vacancies dearer, so rarer.

| the vacancy forms … | m26, PBE | m02c, PBE | m26, with dispersion | m02c, with dispersion |
|---|---|---|---|---|
| together with an iodide interstitial | +40 | +70 | +45 | +73 |
| as PbI₂ leaves | +36 (unresolved) | +41 | +61 | +64 |
| as FAI leaves | −12 (unresolved) | 0 | +21 (unresolved) | +31 |

Each value is half the difference between −1 % and +1 %. "Unresolved": the three strains do not lie close enough to a line (test fixed beforehand).

**What can be said.**
- A vacancy made together with an interstitial costs more under compression in both hosts, with and without dispersion, and on both sides of zero strain (26 to 75 meV).
- For FAI loss the answer depends on dispersion.
- In no case does the change cancel the gain in the barrier (about 40 meV, study [03](../03-barrier-vs-strain/)): the smallest sum of the two is +28 meV. So no rule for giving up strain as a route is met.

**What cannot be said.** That compression lowers the number of vacancies in general. Which reaction sets that number in a film is not known, and the energies count only if that reaction reaches equilibrium.

**Limits.**
- Two hosts, one site for each defect. `m02c` is host m02 with its FA ions in a lower arrangement, because m02 itself changed arrangement when squeezed.
- Most of the curvature in m26 comes from its unstrained vacancy cell, an archived cell that was relaxed separately from the strained ones. From −1 % to 0 alone, the m26 values are +26, −7 and −32 meV in PBE ([`strain_defects.csv`](strain_defects.csv)).
- Atoms placed by MACE-MP-0, not relaxed in DFT; DFT forces up to 0.6 eV/Å next to the Pb vacancy and 0.44 next to the interstitial.
- Equal strain in all directions. A film held only in its plane has not been calculated. Energies, not free energies. Dispersion (D3(BJ)) is added at fixed geometry.

**Check it.** `python ../check_dft.py` recomputes the table from the raw outputs and compares it with [`strain_defects.csv`](strain_defects.csv) and [`strain_result.json`](strain_result.json). For two archived m26 cells (host and vacancy without strain) only the energies are public.
The dispersion energies ([`d3_energies_eV.json`](d3_energies_eV.json)) need the dftd3 package and are read, not recomputed.

**Files.** [`RESULT.md`](RESULT.md) (reading by the rules; F, P and A are the three rows above), `outputs/` (28 runs, all converged), `inputs/`, `geometries.tar.gz`, `scripts/` (a record: they call a potential checkpoint and private folders).
