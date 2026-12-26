# Result: cost of iodide defects against strain (2026-12-26)

28 of 28 calculations converged. Read with `scripts/analyse_strain.py` by the rules of PRESPEC.md. Data: `strain_result.json`.
Values are meV per vacancy for 1 % compression, equal in all directions. Positive: compression makes the vacancy dearer. N adds the DFT barrier gain (39.6 PBE, 37.0 with D3).

| Reaction | m26, PBE | m02c, PBE | m26, PBE+D3 | m02c, PBE+D3 |
|---|---|---|---|---|
| F: vacancy and interstitial together | +40.2 | +69.9 | +45.4 | +73.3 |
| P: PbI2 leaves | +36.1 (unresolved) | +41.0 | +60.6 | +64.1 |
| A: FAI leaves | -11.8 (unresolved) | -0.0 | +20.5 (unresolved) | +31.1 |
| Smallest N of the three | +27.8 | +39.6 | +57.5 | +68.1 |

**Formal verdict: not settled**, in both readings. "Unresolved" means that the curvature test failed (|c| > 2|s| and > 40 meV), so no rule that needs all three reactions can be met.

What the numbers do show:
- No rule for dropping strain is met. N is positive for every reaction, host and functional. The least favourable one-sided value (m26, FAI loss, 0 to -1 %, PBE) is g = -31.6, against a mean DFT barrier gain of about 40.
- F is above +10 meV in both hosts and readings, on both sides of zero strain (one-sided 26 to 75 meV).
- FAI loss changes sign with dispersion: "depends on dispersion".

Where the curvature comes from: mostly the zero-strain vacancy cell of m26 (curvature -90 meV on V_I alone; -20 in m02c). It is an archived cell, relaxed separately from the strained ones.

Limits: MACE geometries, with DFT forces on Pb and I up to 0.60 eV/A next to V_Pb and 0.44 next to the interstitial; two hosts, one site per defect; equal strain in all directions, not a film held in its plane; energies, not free energies. The vacancy number follows these energies only if that reaction reaches equilibrium.
