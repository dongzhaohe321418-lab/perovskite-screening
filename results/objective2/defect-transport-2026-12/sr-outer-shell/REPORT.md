> **Barriers superseded, 2026-12-26.** The band tops used here were not true saddle points. DFT at true saddles: [study 02](../../studies-2026-12/02-true-saddles/). Text below unchanged.

# Sr substitution and an iodide hop outside the first coordination shell

Moving Sr from the distant reference to the nearest B site outside both endpoint first shells shifted the symmetric barrier by +9.0 and -8.2 meV on the two locally relaxed paths. At the same geometries ORB gave +3.6 and +3.6 meV. These two paths give no evidence for a uniform outer-shell penalty of order 0.1 eV. The sign and prevalence of a smaller effect in the charged vacancy remain unresolved.

## Large-lattice replication

Claude Science's saved L=16 simulation used 16 fixed-count layouts per condition, T=300 K, additive U=+124 meV and the higher-endpoint saddle rule. At nominal 1% Sr the mean D/D₀ fell from 0.983477 to 0.983112 when the saddle on edges touching a first-shell site was raised by 100 meV. At 5% it fell from 0.917157 to 0.915298. At 5%, the incremental slowing was 0.186 percentage points, compared with 0.182 at L=12. The calculation imposed a perturbation confined to the first shell.

## Atomistic results

The paired measure KRA is the peak energy above the average of the two endpoint energies. S2 and F denote Sr at the closest B site outside both first shells and at the most distant available B site, respectively, ranked by the distance to the closer endpoint. Each comparison uses the same host and hop. Differences below are in meV. Positive S2−F means the hop has a higher barrier with Sr at S2.

| Host | Potential and geometry | S2−undoped KRA | F−undoped KRA | S2−F KRA | S2−F forward | S2−F reverse |
|---|---|---:|---:|---:|---:|---:|
| m00 | MACE, relaxed band | +10.9 | +1.9 | +9.0 | +10.4 | +7.7 |
| m00 | ORB, same five geometries | +5.4 | +1.8 | +3.6 | +3.8 | +3.4 |
| m01 | MACE, relaxed band | -1.1 | +7.2 | -8.2 | -8.5 | -8.0 |
| m01 | ORB, same five geometries | +2.9 | -0.7 | +3.6 | +2.4 | +4.9 |

The 24 initial rigid profiles comprised three hops per host and four Sr placements (undoped, shared B, S2, F). Their six S2−F KRA differences in path order were +9.8, +0.0, +7.5, -3.9, +4.2, +7.1 meV. These profiles prescribe the iodide trajectory around the shared B. The more detailed calculation used path index zero from each host, selected before inspecting the energies.

## Geometry and convergence

Both supplied FA₁₉CsPb₂₀I₆₀ hosts contain 233 atoms. Removing one I gives 232 atoms, and replacing one Pb by Sr gives 5% B-site substitution. Two nearest Pb neighbours define the first shell of each endpoint. The far site is the farthest available within this periodic cell. The original target of 2.5 lattice constants for an isolated far control exceeds the distances available here.

Each climbing-image NEB used five images, a fixed cell, and the same mobile subset for all placements of a given host. Mobile inorganic atoms lay within 4.2 Å of either iodide site or within 3.9 Å of either candidate Sr position. FA and Cs coordinates were held fixed. Endpoints used 0.045 eV/Å and NEB used 0.055 eV/Å. Endpoint shift is for the migrating iodide relative to the ideal host site. Min Sr–I is the smallest minimum-image distance to this iodide on the sampled band.

| Host | Placement | All optimisers converged | NEB max force (eV/Å) | Max endpoint shift (Å) | Min Sr–I (Å) |
|---|---|---|---:|---:|---:|
| m00 | host | True | 0.051 | 0.096 | — |
| m00 | S2 | True | 0.052 | 0.093 | 6.399 |
| m00 | F | True | 0.051 | 0.095 | 10.01 |
| m01 | host | True | 0.041 | 0.102 | — |
| m01 | S2 | True | 0.044 | 0.122 | 6.947 |
| m01 | F | True | 0.039 | 0.120 | 9.709 |

The independent ORB-v3 conservative OMAT calculation rescored the MACE band. Its profile provides a potential-sensitivity check at matched geometries. Both potentials are charge-agnostic. Fixed organic positions and limited inorganic relaxation restrict the propagation of strain and octahedral motion. The two relaxed paths do not determine a population distribution over FA orderings or directions.

## Existing electronic-structure evidence

The archived WP2b dataset contains paired PBE and MACE band energies at neutral charge. We identified the moving I from its minimum-image displacement and inspected both endpoints of all nine Sr paths. At least one endpoint on every path was within 3.35 Å of Sr. Recalculation from the interior images and endpoint average gives a 38.5 meV RMS difference between MACE and PBE for their paired KRA shifts. This concerns a different set of paths and supplies context for model sensitivity. Our independent charge audit of all 544 production inputs agrees with Claude Science. It counted 344 cells at +1 and 200 at zero. The vacancy-bearing binding-energy cells used +1. The older WP2b band validation used neutral cells.

The qe-qplus1 folder contains charged PBE single-point inputs for the endpoints and MACE climbing images on all accepted relaxed bands. The template expects the production pseudopotentials in /data/pseudo. The files preserve the production 50/400 Ry cut-offs, shifted one-point mesh, pseudopotential names and smearing. Geometries were round-trip checked. These are prepared inputs. Their energies, DFT forces and charge localisation still need calculation. An appreciable DFT residual force would require further path refinement.

## Reproduction and data

Use the provided host structures and run run.py with the local MACE-MP-0 medium checkpoint and either arc or neb. The checkpoint SHA256 is 01bfe22100139f424713cf921144e5509cbe353d67aa9fa1be9c6e1e0ed35845. rescore.py uses the local ORB checkpoint on each saved band. analyse.py generates paired.csv and prepare_dft.py regenerates the QE inputs. The original L=16 results are in L16.csv. Per-image energies and site indices are in arc.jsonl and neb.jsonl. Host selection used the first two harmonised pool members. Hops were chosen around Pb sites of ranks 0, 7 and 14, selecting a shared-B edge closest to 4.55 Å. All indices are zero based.
