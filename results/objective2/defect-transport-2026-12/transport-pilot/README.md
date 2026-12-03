# Independent transport pilot — 26 November 2026

These are illustrative lattice calculations, not predictions of Sr-doped perovskite diffusivity. No DFT calculation or paid resource was launched by Codex.

## Completed work

- `pilot.py`: independently constructs the cubic ABX3 halide network and solves its periodic reversible cell problem. 336 sample rows, L=6 and 8, four layouts per concentration and size, 300 K, nominal B-site concentrations 1% and 5%. Energies are in eV. Identical layouts are reused across energy/barrier scenarios.
- Checks passed: eight neighbours per site, jump length squared 1/2, reverse-edge displacement symmetry, undoped D/D0=1, detailed balance, linear-system residual.
- Cross-check against Claude Science's existing `lattice_model.py`: same L=6 B-site layout, U=0.124 eV, max saddle rule yielded 0.9557092673946773 versus 0.955709267394679 (difference 1.7e-15). This checks implementation, not physical validity.
- `trap_convergence.py`: 320 sample/rule rows (160 random layouts), L=8,16,32,64,128, 32 seeds per size. Tests finite-size behaviour for the fixed-saddle trap model without a sparse solve.

## Main finding

Under independent random B-site occupation at fraction x, a halide site has n=0,1,2 dopant neighbours. If E=nU, its infinite-volume partition-weight average is

Z = (1-x + x exp(-U/kT))^2.

If the energy saturates after one neighbour, E=U 1[n>0], it instead is

Z = 1-f + f exp(-U/kT), with f=1-(1-x)^2.

For the fixed-saddle model only, D/D0=1/Z exactly. At x=0.01, U=-0.2 eV, T=300 K:

| Assumption | Infinite-volume D/D0 | Suppression factor |
|---|---:|---:|
| Additive pair energies | 0.00175201 | 570.8 |
| Saturated site energy | 0.02148096 | 46.55 |

This is a roughly twelvefold difference caused solely by how overlapping dopant shells are modelled. Neither assumption has been established by the supplied DFT results. A double-neighbour energy must not silently become 2U in a materials claim.

At L=128, mean D/D0 across 32 layouts was 0.00174021 (sample SD 0.00007244) for additive energies and 0.02140205 (SD 0.00011373) for saturated energies. The original saturated result lies 3.92 sample standard errors below its analytic bulk limit. Replay found a mean of 21,051.66 dopants per layout against an expectation of 20,971.52. A fresh batch of 128 independent layouts gave 0.02148189 (standard error 0.00001323). See the transport-review experiment for the counts and fixed-composition control.

The initial L=8 four-seed pilot at 1% included one entirely undoped realisation and one rare double-neighbour realisation. Its additive-trap mean, 0.261, is not a usable bulk estimate. Full raw rows are retained.

## Averaging and interpretation

The pilot reports the arithmetic mean of each periodic sample's D=G/Z. This is the mean diffusivity of that finite-cell ensemble. Mean(G)/mean(Z) is a different estimator and must not silently replace it. Neither generally determines the diffusivity of a macroscopic mosaic of small periodic samples. For the trap model G=1, the analytic infinite-volume Z is available; report both finite-cell statistics and their known bulk limit. Fixed dopant counts remove concentration fluctuations but do not remove rare adjacent-pair fluctuations. Canonical fixed-count probabilities differ slightly from independent Bernoulli probabilities in finite cells.

Positive-U max-saddle pilot results show modest slowing at these small sizes; they remain un-converged scenarios. First-shell barrier changes may be bypassed in three dimensions. No claim of a universal bound, a material activation energy, or device lifetime follows.

## Next joint checks

1. Compare additive, saturated and explicitly paired-defect energy models; report actual dopant counts and double-neighbour counts.
2. Use matched layouts for independent barrier shifts, distinguish affected-edge geometries, and verify size/sample convergence. Trap and uniform controls can be analytic.
3. Claude Science retains responsibility for m06/Cl repairs, existing MLIP and literature work, and proposing minimal charge-state and NEB validation. Codex independently checks transport and interpretation.

## Operational note

During UI troubleshooting, Codex briefly stopped and resumed the Science session. Science confirmed that its old transport scan was interrupted. The model-benchmark queue was authorised to restart using already downloaded weights. The complete status of the other resumed tasks still requires checking. No deletion or alteration of the original transport script was performed.
