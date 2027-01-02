# Result: La and Y as vacancy-lowering additives (2026-12-26)

14 cells: 12 finished as planned, and the two LaI3 cells finished as single points at the last relaxation geometry. Rules: PRESPEC.md, with four amendments and one correction made after the results (LaI3 and YI3 hold two formula units). Data: `lay_result.json`.

**Verdict by the rules: depends on dispersion.** PBE: not settled, for La and Y in both hosts. PBE + D3: drop, for La and Y in both hosts, in every variant.

| 400 K, d = -0.1 eV | La m02 | La m26 | Y m02 | Y m26 |
|---|---|---|---|---|
| Solubility per Pb, PBE | 3.6e-3 | 6.1e-3 | 7.0e-5 | 2.1e-4 |
| Solubility per Pb, PBE+D3 | 3.1e-5 | 5.1e-5 | 3.5e-5 | 9.9e-5 |
| Vacancies fall by, start 4.9e-5 per Pb, PBE | 4.5 | 4.5 | 1.4 | 2.1 |
| same, PBE+D3 | 1.1 | 1.3 | 1.2 | 1.6 |
| Vacancies fall by, start 1.1e-3 per Pb, PBE | 1.3 | 1.3 | 1.0 | 1.0 |
| same, PBE+D3 | 1.0 | 1.0 | 1.0 | 1.0 |

The dose is 0.1 % of Pb, or the solubility if lower. 4.9e-5 and 1.1e-3 are the ends of the measured range of mobile ions. d = -0.1 eV is the middle of the window. At d = -0.2 eV (PbI2-poor) the solubility rises, with D3 to 5.7e-4 to 1.8e-3; at d = 0 it falls to 2e-6 to 6e-6. The square-root limit below holds at every d.

**Why the gain is small.** Lead vacancies take up nearly all the extra charge, one for every two dopants. Then [V_Pb][V_I]^2 stays constant, so V_I falls only as the square root of the dose over the native number: sqrt(1e-3 / 4.9e-5) = 4.5. This limit does not depend on the functional. A tenfold drop from 4.9e-5 would need about 0.5 % dissolved dopant (estimate from the same formula).

**The model's own undoped number is not used for the conclusion.** It is 1e-8 to 1e-7 per Pb in PBE and below 1e-9 with D3, far below measurement. At that number R is 17 to 3,500, which would look much better than it is.

**Interstitials.** With D3, dopants raise free iodide interstitials to 1e-7 to 4e-7 per Pb. That is what triggers "drop" (M > 1), but it is far below the measured ion number. The dopant does not bind the interstitial in the one arrangement tested (-0.01 to -0.02 eV).

Limits: equilibrium at 400 K, while films form out of equilibrium; dopant on the Pb site only; no clusters, surfaces or grain boundaries; MACE geometries; D3 at fixed geometry.
