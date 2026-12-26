# Which site does Sr occupy? Final reading, 2026-12-26

Rules: PRESPEC_SR.md. 15 large cells converged; bulk SrI2 at the experimental lattice was stopped by its time limit one step before the formal threshold (last step 0.03 meV).

## Verdict

1. **Site: rule 1, "keep".** With Sr as the only dopant, practically all dissolved Sr (above 99.999 %) sits on the Pb site, in all four hosts, with PBE alone and with D3(0), D4 and D3(BJ).
2. **Margin.** Interstitial Sr would have to be a further 1.25 to 1.83 eV lower, or Sr on the A site 1.14 to 1.62 eV lower, before the Pb-site share dropped below 90 %.
3. **Solubility: "dissolves at the per-cent level"** by the rule (PBE). SrI2 + Pb -> Sr_Pb + PbI2 costs -0.09 eV (PBE), -0.02 to +0.04 eV with dispersion. With the +0.15 eV error the PBE limit stays above 7 % per Pb; with D3(BJ) it can fall to about 0.4 %. Ternary Sr phases such as CsSrI3 are not included, so all values are upper limits.
4. **Exception: films that also hold many -1 acceptors.** Interstitial Sr (+2) can then balance two of them. With acceptors fixed at 1e-5 per Pb nothing changes; at 1e-3 the Pb-site share is still at least 95 %; at 1 % acceptors and 1 % Sr it falls to 50 to 80 % once dispersion is included (98 to 100 % with PBE). This was added after the first reading and is not in the rules. It matters for Na + Sr co-doping.

## Reactions, eV (m02, m12, m16, m26)

| reaction | PBE | PBE + D3(BJ) |
|---|---|---|
| SrI2 + Pb -> Sr_Pb + PbI2 | -0.09, -0.09, -0.08, -0.09 | +0.03, +0.03, +0.04, +0.03 |
| Sr_Pb + 2 V_I + PbI2 -> Sr_i | -0.46, -0.11, -0.24, -0.24 | -1.10, -0.83, -0.97, -0.89 |
| Sr_Pb + V_I + PbI2 -> Sr_FA + FAI (chemical potentials) | +0.46, +0.62, +0.52, +0.25 | +0.49, +0.64, +0.52, +0.30 |

The second reaction is favourable, yet it needs two vacancies per Sr. In a film with Sr alone those are far too rare (below 1e-6 per Pb).

## Geometry of interstitial Sr

As for Na, the one-point force correction overshot: the DFT energy rose by 545 meV in m02 and fell by only 32 meV in m12, where gains of 1379 and 590 meV were predicted. The cubic through both DFT energies and slopes gives gains relative to the host of 0.36 eV (m02) and 0.20 eV (m12). The larger value is also used for m16 and m26, which have no second point. These cells are not relaxed in DFT (largest force about 1 to 2 eV/A), so interstitial Sr can be lower still, but hardly by the 1.25 eV needed. At the first geometry the sign of the second reaction differed between hosts in PBE (-0.10, +0.09, +0.12 in m02, m12, m16); with the gain it is negative in all.

## Limits

One vacancy site in m12, m16, m26. The PBE-lattice energy of SrI2 is an estimate from its stress (38 meV per SrI2 below the experimental lattice). Sr_Cs, the Sr_FA + V_FA pair and the native acceptors come from m02. No free carriers, surfaces, kinetics or vibrational entropy.

Files: results/sr_final.json, ../results/disp.json, ../scripts/s55_line.py, scripts/s58_sr_final.py.
