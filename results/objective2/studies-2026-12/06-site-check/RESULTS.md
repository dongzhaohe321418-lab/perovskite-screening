# Na site check: first DFT read-out, 2026-12-26

28 of 28 cells converged, 2.33 node-hours. Rules: PRESPEC.md. PBE without D3, geometries from the potential; the force-corrected second set is still to come.

**First verdict (see the update at the end): rule 2, "change".** The Na claims must be worded "for Na on the Pb site". The four m30 Na relaxations meet their condition (f_Pb >= 50 % at 1 % Na over at least half of the main window), in every host.

d = mu(PbI2) - bulk; d = 0 means in equilibrium with solid PbI2. 400 K, 1 % Na or saturation. Values at d = -0.2 / -0.1 / 0 eV:

| host | share on Pb site, % | vacancies present per dissolved Na |
|---|---|---|
| m02 | 99 / 93 / 83 | 0.99 / 0.86 / 0.65 |
| m12 | 98 / 87 / 73 | 0.96 / 0.74 / 0.46 |
| m16 | 79 / 60 / 55 | 0.57 / 0.20 / 0.10 |
| m26 | 61 / 55 / 52 | 0.22 / 0.11 / 0.04 |

- The rest of the Na is interstitial. A-site share: at most 1 % (computed in m02 only).
- **How strong is the 50 % test?** Weak. If Na only balances itself, charge neutrality forces half on each site, so the share cannot fall much below 50 % unless native acceptors take over. The worst of all variants gives 49.7 %.
- **Rule 1 fails** in m02 already: 88 % and 83 % at d = -0.05 and 0, below 90 %.
- **Rule 4 (self-compensation above 20 % on each site).** Not met with m02 alone at the central values (17 %); met there with eps = 25 or with Na_i lowered by 0.15 eV; met at the central values in m12, m16 and m26. The one-vacancy-per-Na claim of Figure 3 should therefore be withdrawn as a general statement.
- **Rule 5, interstitial Na and the vacancy, near minus far:** m02 +304, m12 +360, m16 +261, m26 +97 meV: "repels". Without the two cells flagged for FA turns (m16, m26): +304, +360.
- **Rule 6, reaction Na_Pb + 2 V_I + PbI2 -> Na_i:** -0.52, -0.56, -0.69, -0.80 eV (m02, m12, m16, m26). Same sign in all hosts.
- **Solubility limit against NaI** at d = -0.2 / -0.1 / 0: m02 31 / 1.8 / 0.13 %; m12 41 / 2.5 / 0.19 %; m16 22 / 1.5 / 0.14 %; m26 0.55 / 0.06 / 0.01 %. Values above a few per cent are outside the dilute model.

Added after the first read-out, not in the rules: the per-host table. Each host has its own Na_Pb, V_I and Na_i energies; the pair binding and all other defects keep their m02 values. The rules named m02-based energies.

Limits: D3 not yet added, geometry error of the interstitial cells not yet known, no surfaces, grain boundaries, kinetics or vibrational entropy.

Files: results/na_read1.json (rules), results/na_hosts1.json (per host), scripts/analyse_nasite.py, scripts/hosts_na.py.

## Update, 2026-12-26: two checks both move the result towards interstitial Na

The table above is PBE at first-round geometries. It is the most favourable case for "Na on the Pb site with a vacancy".

1. **Dispersion (D3(BJ), added at fixed geometry, a sensitivity by the rules).** The reaction Na_Pb + 2 V_I + PbI2 -> Na_i goes from -0.52 to -1.15 eV in m02 and from -0.80 to -1.45 eV in m26. The Pb-site share becomes 50 % in all four hosts over the whole main window, and vacancies per Na fall below 0.01. Reason: a missing iodide loses its dispersion energy (+0.46 eV per V_I), an extra Na_i gains some (-0.34 eV). D3 may overstate this in ionic solids because it uses fixed-type C6 values, so read it as a direction, not a final number. Interstitial Na still repels the vacancy: near minus far +352, +379, +279, +121 meV.
2. **Better geometries (force correction, prediction only, DFT to come).** Interstitial Na gains 0.23 eV (m02) and 0.34 eV (m26) relative to the host; Na_Pb gains 0.04 and 0.02 eV; V_I gains 0.01 and 0.12 eV. Predicted Pb-site share at d = -0.2 / -0.1 / 0: m02 79 / 60 / 53 %, m26 53 / 51 / 50 %.

**What this means.** About half the Na on Pb and half interstitial, balancing each other, with few vacancies, is the likelier equilibrium picture. A share of 50 % is what charge balance gives, not a preference for the Pb site. The final verdict uses the DFT energies of the second set (12 cells).

Files: results/d3_energies_eV.json, scripts/s49_d3.py, scripts/s50_d3_model.py, second/.
