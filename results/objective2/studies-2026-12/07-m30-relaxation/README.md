# 07. DFT relaxation of Na and Bi on Pb in host m30

**Answer: not known yet for relaxed cells.** The four Bi relaxations are queued. The four Na relaxations are cancelled: with dispersion only about half of the Na sits on the Pb site and few vacancies form, so they would describe a minority case ([06](../06-site-check/)). Their inputs are kept.

**Already read: the same cells at fixed geometry (DFT).** A fifth host agrees with the four earlier ones.

| on Pb | m30, near minus far (meV) | mean of the four earlier hosts |
|---|---|---|
| Na | −123 | −132 |
| Bi | +222 | +209 |

m30 uses one near and one far site, the others two of each, so it is not averaged with them.

**Why.** The Na and Bi binding energies are DFT energies on geometries from a potential. Relaxing them in DFT shows whether they survive. For Sr this was done: +125 meV
before and +116 meV after relaxation in m30, but the relaxed far vacancy cell failed its validity check, so the second value is indicative only. The plan is eight runs and at most one spare; it replaces the nine-structure plan of 3 December.

**Cells.** Na or Bi on Pb136 (first shell of the vacancy, 3.19 Å in the unrelaxed host) or Pb76 (far, 11.9 Å), each without and
with the vacancy V_I(+) at I127: eight relaxations. Vacancy-free / vacancy cells carry charge −1 / 0 (Na) and +1 / +2 (Bi).

- `inputs/`: the eight relaxations. Each starts from the DFT-relaxed Sr cell of the same site (`refs/`), with Sr replaced.
  Settings are those of campaign C2 (`../../s2/c2/`): PBE, 50/400 Ry, one shifted k-point, same free atoms.
- `inputs_fixed_geometry/`: eight single points of the same cells on MACE-MP-0 geometries (`mace_cells/`). They measure what
  relaxation changes.
- `refs/`: host, vacancy and Sr cells of C2.
- `outputs_fixed_geometry/`: the eight single points, all converged; `fixed_readout.json`: the values above. Their vacancy and host references in m30 are in the private
  archive, so `../check_dft.py` can only recompute the difference between Bi and Na.
- `scripts/`: builders, node queue and read-out. `analyse.py ../../s2/c2/raw refs selftest` reproduces the archived Sr values.

**Quantity.** E_b(j) = E[X_j + V] − E[X_j] − E[V, region j] + E[host, region j]; the result is E_b(136) − E_b(76). For Sr in m30
this difference is +125.5 meV at fixed geometry and +116.0 meV after relaxation.

**Far vacancy reference.** The archived far vacancy cell (VB76) failed the formamidinium check against its host cell. It is used
only if each new far cell passes the same check against its own partner (vacancy cell against VB76, vacancy-free cell against
hostB76) with no formamidinium turn above 10° outside 6 Å of the substituted site. If a far cell fails, one matched vacancy cell
is relaxed again, starting from the geometry of the cell that failed. A cell gets at most one restart; an unconverged cell is
reported as such.
