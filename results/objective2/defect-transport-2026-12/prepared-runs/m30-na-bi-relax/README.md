# DFT relaxation of Na and Bi on Pb in host m30

Nothing here has been run in DFT unless an `outputs/` folder is present. This is the current relaxation plan (eight runs, at most one
spare); it replaces the nine-structure plan of 3 December. Na on the Pb site is an assumption that has not been tested.

**Cells.** Na or Bi on Pb136 (first shell of the vacancy, 3.19 Å in the unrelaxed host) or Pb76 (far, 11.9 Å), each without and
with the vacancy V_I(+) at I127: eight relaxations. Vacancy-free / vacancy cells carry charge −1 / 0 (Na) and +1 / +2 (Bi).

- `inputs/`: the eight relaxations. Each starts from the DFT-relaxed Sr cell of the same site (`refs/`), with Sr replaced.
  Settings are those of campaign C2 (`../../../s2/c2/`): PBE, 50/400 Ry, one shifted k-point, same free atoms.
- `inputs_fixed_geometry/`: eight single points of the same cells on MACE-MP-0 geometries (`mace_cells/`). They measure what
  relaxation changes.
- `refs/`: host, vacancy and Sr cells of C2.
- `scripts/`: builders, node queue and read-out. `analyse.py ../../../s2/c2/raw refs selftest` reproduces the archived Sr values.

**Quantity.** E_b(j) = E[X_j + V] − E[X_j] − E[V, region j] + E[host, region j]; the result is E_b(136) − E_b(76). For Sr in m30
this difference is +125.5 meV at fixed geometry and +116.0 meV after relaxation.

**Far vacancy reference.** The archived far vacancy cell (VB76) failed the formamidinium check against its host cell. It is used
only if each new far cell passes the same check against its own partner (vacancy cell against VB76, vacancy-free cell against
hostB76) with no formamidinium turn above 10° outside 6 Å of the substituted site. If a far cell fails, one matched vacancy cell
is relaxed again, starting from the geometry of the cell that failed. A cell gets at most one restart; an unconverged cell is
reported as such.
