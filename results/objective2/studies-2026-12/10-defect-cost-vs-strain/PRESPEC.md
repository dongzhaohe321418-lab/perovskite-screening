# Does squeezing the lattice change the number of iodide defects? Reading rules

Fixed on 2026-12-25, before any DFT run of this set and before any potential energy or geometry of a strained defect cell was looked at. This is not a formal pre-registration.

**Already known.** In m02: DFT energies of the host, V_I at I127 and I175, and the iodide interstitial at three bridges. In m26: host and V_I. The barrier-against-strain calculation with the ORB potential was running; its result was not known. **Not known:** any DFT energy at a strained lattice, and V_FA, V_Pb in either host.

## Question

The number of moving ions times their speed sets the ion current. Compression may slow the vacancy (higher barrier). Does it also make vacancies cheaper, which would cancel the gain, or dearer, which would add to it?

## Cells (25 single points)

Hosts m02 and m26. m26 is the second host because it differs most from m02 in earlier tests, and because the La/Y set uses it too. Isotropic strain of -1 % and +1 % of each lattice vector, as in the barrier calculation.

| | -1 % | 0 | +1 % |
|---|---|---|---|
| m02 host, V_I(+) at I175, I_i(-) at bridge I175, V_FA(-), V_Pb(-2) | 5 new | host, V_I, I_i archived; V_FA, V_Pb from the Na-site set | 5 new |
| m02 V_I(+) at I127 (site spread) | 1 new | archived | 1 new |
| m26 host, V_I(+) at I175, I_i(-) at bridge I175, V_FA(-), V_Pb(-2) | 5 new | host, V_I archived; 3 new | 5 new |

Site of V_FA and V_Pb: those of the Na-site set in m02; the same site numbers in m26 (if that number is not an FA in m26, the nearest FA to it).

## Geometry

MACE-MP-0 medium. Strained host: archived relaxed host, scaled (each FA moved as a rigid body), then all atoms relaxed to 0.005 eV/A. Strained defect: strained host plus the displacements of the relaxed zero-strain defect, then the project's 6 A region relaxed to 0.01 eV/A with all other atoms at the strained host. The interstitial uses the archived I...I wall. The displacement start keeps the defect in the same local arrangement at all strains. Energy: one PBE point, 50/400 Ry, settings of the archived host input of the same host.

## Quantities

All are neutral sums, so potential alignment cancels and the image term changes by about 1 % of itself (about 1 to 4 meV), which is ignored.

- F = E(V_I) + E(I_i) - 2 E(host): a vacancy and an interstitial made together. No reservoir enters.
- S_A = E(V_I) + E(V_FA) - 2 E(host): FAI leaves.
- S_P = 2 E(V_I) + E(V_Pb) - 3 E(host): PbI2 leaves.

S_A and S_P leave out the energy of the FAI or PbI2 that leaves. It is a constant if that solid is unstrained, so it drops out of every strain difference.

- Slope per 1 % compression: s = [X(-1 %) - X(+1 %)] / 2.
- Change per vacancy: g_F = s_F / 2, g_A = s_A / 2, g_P = s_P / 3. The vacancy number changes by exp(-g / kT) if that reaction sets it.
- Net effect on the ion current per 1 % compression: N = (barrier change) + g, with the barrier change from the ORB result, or from DFT if that check is run.

## Rules

Applied to g_F, g_A and g_P separately. Which reaction sets the number is not known, so no single one is picked afterwards.

1. **Compete.** g at or below -10 meV in both hosts for at least one reaction: compression makes vacancies cheaper by that route. The plan must then quote N, not the barrier change alone.
2. **Strain is dropped** as a design route if N is at or below zero for F or S_A in both hosts.
3. **Reinforce.** All three g at or above +10 meV in both hosts: compression helps twice, and strain moves up in the plan.
4. **Neutral.** All |g| below 10 meV in both hosts: the barrier change alone decides.
5. Anything else, or opposite signs in the two hosts beyond 10 meV: "not settled", with all values given.

## Checks and validity

- SCF converged, JOB DONE, expected even electron count. One rerun with mixing_beta halved. All cells are reported.
- Vacant site not refilled; no I...I contact of the interstitial below 3.6 A.
- FA turns: every FA within 6 A of the defect must match between the defect cells at -1, 0 and +1 % after removing the turn of the host, within 10 degrees. A cell that fails is started again once from a neighbouring strain; if it still fails, its slope is reported with a warning and does not enter the rules.
- Curvature c = X(-1 %) + X(+1 %) - 2 X(0). If |c| is larger than 2 |s| and above 40 meV, the slope is called unresolved.
- Site spread: g with V_I at I127 instead of I175 in m02. A sign change beyond 10 meV gives "not settled" for m02.
- DFT forces on the atoms next to the defect are reported at each strain, because the interstitial geometries of November had forces up to 0.22 eV/A.

## What this cannot show

Biaxial strain from a substrate, temperature (free energy), surfaces and grain boundaries, neutral or other charge states, and DFT-relaxed geometries. Two hosts and one or two sites per defect.

## Amendment, 2026-12-25 21:49 UTC, before any DFT run

The compressed host m02, relaxed to 0.005 eV/A, needed 3,383 steps and slid into another arrangement of its FA molecules: eight FA turned by 15 to 46 degrees, one of them the FA that V_FA removes. m26 did not (at most 1.6 degrees). In m02 a strain difference would then mix strain with a changed host. That geometry is kept in drift-not-used/ and is not run.

New rule for strained hosts not yet relaxed: relax to 0.01 eV/A, the criterion of all defect cells, then try at most 400 more steps to 0.005. The second result is used only if it converged and no FA turned by 10 degrees or more. The stage used is recorded in relax.json. Consequence: the m02 result describes the FA arrangement of the unstrained host, not the lowest one under compression. Everything else is unchanged.

## Amendment 2, 2026-12-26 02:42 UTC, before any DFT run

1. **Vacancy site.** The archived cells called VX175 and VB124 both have the vacancy at I127; they differ only in the free region. My first script took I175 as the empty site for VX175. No result came from it: the starting structures had overlapping atoms and were thrown away. m26 therefore uses V_I at I127 (archived VB124) at all strains. The vacancy and the interstitial are separate cells, so F, S_A and S_P do not need them at the same bridge.
2. **Second host.** Under 1 % compression m02, m12 and m16 all slide into another FA arrangement (turns above 10 degrees); only m26 keeps its own. A strain difference across such a change is not a strain effect. The second host is now **m02b**: m02 in the arrangement it took when compressed, relaxed again at 0, -1 and +1 %. If it does not keep that arrangement within 10 degrees at all three strains, m26 stays the only host and the verdict is at most "one host". All m02b cells are new, including those at zero strain (15 cells: host, V127, I_i at bridge 175, V_FA, V_Pb).
3. **Cells:** 13 in m26 and 15 in m02b, 28 instead of 25, about 2.9 node-hours, inside the approved cap of 3.2. The site-spread test with V_I at a second site is dropped.
4. **Optimiser:** BFGS with steps of at most 0.05 A instead of FIRE, same force limits. The three m26 cells at zero strain and its compressed host were made with FIRE.
5. **Dispersion.** D3(BJ) energies are added at fixed geometry, and the rules are evaluated with and without them. If the verdicts differ, both are stated and the result is "depends on dispersion".

## Amendment 3, 2026-12-26 03:26 UTC, before any DFT run

The compressed interstitial of m26 failed the FA gate (17.7 degrees), and again after its one restart (15.3). Released to zero strain it did not return: it stays in a second FA minimum that is 10.4 meV lower in the learned potential than the zero-strain cell used so far (18.2 degrees apart). So the zero-strain cell was not the lowest one. The lower minimum is now used at all three strains: the released cell replaces s8_m26_z_Ii175, and s8_m26_e1_Ii175 is made again from it. The gate stays as it was; if the new stretched cell fails it, the vacancy-interstitial sum F of m26 is reported with a warning and does not enter the rules. The earlier cells are kept in cells/T8_m26/first/. The choice rests on geometry and the potential only.

## Amendment 4, 2026-12-26 03:46 UTC, before any DFT run

The stretched m02b host turned one FA by 14.3 degrees, over the 10 degree limit. Released to zero strain it did not return: it kept a third arrangement, 11.3 degrees from m02b and 4.5 meV lower in the learned potential. So m02b is replaced by **m02c**, this lower arrangement, at all three strains (15 new cells, same defects). The compressed host is relaxed again from it. If that host leaves the arrangement (more than 10 degrees), the fallback is m02b with 0 and -1 % only: its slope is then X(-1 %) - X(0), it is reported as "compression only", its curvature cannot be tested, and the verdict says so.
