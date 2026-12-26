# Na site check: final reading, 2026-12-26

40 of 40 calculations converged (28 + 12), 3.57 of 4 node-hours. Rules: PRESPEC.md. Everything from the heading "First DFT read-out" on is the earlier state and is superseded where it differs.

## Verdict

1. **Site.** At equilibrium, once dispersion is included, dissolved Na sits half on the Pb site (charge -1) and half between lattice sites (charge +1). The two balance each other. This holds in all four hosts.
2. **Vacancies.** Such Na creates almost no iodide vacancies: at most 0.12 per Na at the best geometry (m02, D4; 0.16 at the first geometry), 0.02 or less elsewhere; 0.28 at most if Na on Pb is favoured by a further 0.15 eV (D3). "One vacancy per Na" is withdrawn.
3. **Association.** Na on the Pb site attracts the vacancy; interstitial Na repels it in all four hosts (near minus far +304, +360, +261, +97 meV in m02, m12, m16, m26; positive with every dispersion method).
4. **Rules.** Rule 2 ("change") applies: Na claims are worded "for Na on the Pb site". Rule 4 (self-compensation) is met.
5. **The four m30 Na relaxations: recommended not to run.** They pass the 50 % rule only in the trivial sense that charge balance forces half and half. The Na + vacancy pair they study would hold a small minority of the Na.

## Share of Na on the Pb site (%), 1 % Na or saturation, 400 K

d = mu(PbI2) - bulk = -0.2 / -0.1 / 0 eV. Best geometry estimate (see below).

| method | m02 | m12 | m16 | m26 |
|---|---|---|---|---|
| PBE | 99 / 95 / 80 | 98 / 85 / 64 | 77 / 59 / 52 | 61 / 53 / 51 |
| PBE + D3(0) | 50 / 50 / 50 | 50 / 50 / 50 | 50 / 50 / 50 | 50 / 50 / 50 |
| PBE + D4 | 56 / 51 / 50 | 50 / 50 / 50 | 50 / 50 / 50 | 50 / 50 / 50 |
| PBE + D3(BJ) | 50 / 50 / 50 | 50 / 50 / 50 | 50 / 50 / 50 | 50 / 50 / 50 |

Vacancies per dissolved Na, PBE: m02 0.99 / 0.90 / 0.60, m12 0.95 / 0.70 / 0.28, m16 0.54 / 0.18 / 0.05, m26 0.21 / 0.06 / 0.03. With any dispersion correction: at most 0.12 (m02, D4), otherwise 0.00.

**Why dispersion matters.** Na_Pb + 2 V_I + PbI2 -> Na_i fills two vacancies and dissolves one PbI2. Dispersion favours it by 0.5 to 0.8 eV. D4 lets C6 depend on the charge of the ion and gives the same answer as D3, so the worry that D3 overstates the effect in an ionic solid is not borne out.

**No solubility is given.** The solubility limit against NaI changes by orders of magnitude with the dispersion method and the geometry (results/disp_sites.json), so the values listed in the first read-out below (0.01 to 62 %) should not be quoted.

## The second set: the force correction failed for interstitial Na

The correction was meant to lower the energy. For Na on Pb, the vacancy and the hosts it did (-38 to -125 meV). For interstitial Na the DFT energy went UP, by 65 meV (m02) and 27 meV (m26), where a gain of 297 and 381 meV was predicted: the step was about twice too long. Taking those energies literally, as the rules say, gives PBE shares of 100 / 100 / 99 % in m02 and 93 / 85 / 71 % in m26. That would reward a worse geometry, so it is not used for the verdict. Departure from the rules, stated here: instead, a cubic through both DFT energies and both DFT slopes along the step gives the lowest point on that line (-111 meV in m02, -158 meV in m26). Relative to the hosts, Na_i then falls by 0.07 and 0.12 eV, not by the 0.23 and 0.34 eV announced earlier. m12 and m16 take the mean. This is an interpolation, not a relaxed DFT energy; full relaxation can only lower Na_i further. With dispersion, the verdict is the same in all three treatments: the literal reading gives 53 / 51 / 50 % in m02 and 50 % elsewhere.

## Limits

One vacancy site in m12, m16, m26; binding and native acceptors from m02; dispersion added at PBE geometries, not relaxed with it; no free carriers, kinetics, surfaces, grain boundaries or vibrational entropy. Real films need not be at equilibrium.

Files: results/na_final.json (literal reading), results/disp_sites.json (table above), results/disp.json (dispersion energies), scripts/s54 to s57.

---

# First DFT read-out, 2026-12-26

28 of 28 cells converged, 2.33 node-hours. Rules: PRESPEC.md. PBE without D3, geometries from the potential; the force-corrected second set is still to come.

**First verdict (see the update at the end): rule 2, "change".** The Na claims must be worded "for Na on the Pb site". The four m30 Na relaxations meet their condition (f_Pb >= 50 % at 1 % Na over at least half of the main window), in every host.

d = mu(PbI2) - bulk; d = 0 means in equilibrium with solid PbI2. 400 K, 1 % Na or saturation. Values at d = -0.2 / -0.1 / 0 eV:

| host | share on Pb site, % | vacancies present per dissolved Na |
|---|---|---|
| m02 | 100 / 97 / 89 | 0.99 / 0.94 / 0.79 |
| m12 | 98 / 86 / 72 | 0.96 / 0.72 / 0.45 |
| m16 | 79 / 60 / 55 | 0.57 / 0.20 / 0.10 |
| m26 | 61 / 55 / 52 | 0.22 / 0.11 / 0.04 |

- The rest of the Na is interstitial. A-site share: at most 1 % (computed in m02 only).
- **How strong is the 50 % test?** Weak. If Na only balances itself, charge neutrality forces half on each site, so the share cannot fall much below 50 % unless native acceptors take over. The worst of all variants gives 49.7 %.
- **Rule 1 fails** in m02 already: 89 % at d = 0, just below 90 %; m12, m16 and m26 fail it clearly.
- **Rule 4 (self-compensation above 20 % on each site).** Not met with m02 alone at the central values (11 %); met there with eps = 25 or with Na_i lowered by 0.15 eV; met at the central values in m12, m16 and m26. The one-vacancy-per-Na claim of Figure 3 should therefore be withdrawn as a general statement.
- **Rule 5, interstitial Na and the vacancy, near minus far:** m02 +304, m12 +360, m16 +261, m26 +97 meV: "repels". Without the two cells flagged for FA turns (m16, m26): +304, +360.
- **Rule 6, reaction Na_Pb + 2 V_I + PbI2 -> Na_i:** -0.62, -0.56, -0.69, -0.80 eV (m02, m12, m16, m26). Same sign in all hosts.
- **Solubility limit against NaI** at d = -0.2 / -0.1 / 0: m02 62 / 3.5 / 0.22 %; m12 40 / 2.4 / 0.19 %; m16 22 / 1.5 / 0.14 %; m26 0.54 / 0.063 / 0.011 %. Values above a few per cent are outside the dilute model.

Added after the first read-out, not in the rules: the per-host table. Each host has its own Na_Pb, V_I and Na_i energies; the pair binding and all other defects keep their m02 values. The rules named m02-based energies.

Limits: D3 not yet added, geometry error of the interstitial cells not yet known, no surfaces, grain boundaries, kinetics or vibrational entropy.

Files: results/na_read1.json (rules), results/na_hosts1.json (per host), scripts/analyse_nasite.py, scripts/hosts_na.py.

## Update, 2026-12-26: two checks both move the result towards interstitial Na

The table above is PBE at first-round geometries. It is the most favourable case for "Na on the Pb site with a vacancy".

1. **Dispersion (D3(BJ), added at fixed geometry, a sensitivity by the rules).** The reaction Na_Pb + 2 V_I + PbI2 -> Na_i goes from -0.62 to -1.27 eV in m02 and from -0.80 to -1.45 eV in m26. The Pb-site share becomes 50 % in all four hosts over the whole main window, and vacancies per Na fall to 0.01 or less. Reason: a missing iodide loses its dispersion energy (+0.46 eV per V_I), an extra Na_i gains some (-0.34 eV). D3 may overstate this in ionic solids because it uses fixed-type C6 values, so read it as a direction, not a final number. Interstitial Na still repels the vacancy: near minus far +352, +379, +279, +121 meV.
2. **Better geometries (force correction, prediction only, DFT to come).** Interstitial Na gains 0.23 eV (m02) and 0.34 eV (m26) relative to the host; Na_Pb gains 0.04 and 0.02 eV; V_I gains 0.01 and 0.12 eV. Predicted Pb-site share at d = -0.2 / -0.1 / 0: m02 89 / 68 / 55 %, m26 53 / 51 / 50 %.

**What this means.** About half the Na on Pb and half interstitial, balancing each other, with few vacancies, is the likelier equilibrium picture. A share of 50 % is what charge balance gives, not a preference for the Pb site. The final verdict uses the DFT energies of the second set (12 cells).

Files: results/d3_energies_eV.json, scripts/s49_d3.py, scripts/s50_d3_model.py, second/.

## Correction, 2026-12-26 03:05Z

All archived VX, VB and VA vacancy cells have the vacancy at the same iodide, I127; the number in the name is the dopant whose free region is matched (found in the strain study, confirmed here from the DFT geometries). The first version averaged them as if they were different sites. Now I127 counts as one site; I175 is a second site in m02 only, 0.157 eV higher. The Na_Pb + V_I pair is referred to I127. Effect in m02: Pb-site share 99/93/83 became 100/97/89 %, vacancies per Na 0.99/0.86/0.65 became 0.99/0.94/0.79. Other hosts change by at most 2 points. No verdict changes. In m12, m16 and m26 the vacancy energy rests on one site; raising it by 0.16 eV there moves the share by at most 1 point as long as the bound pair keeps its energy. Check: scripts/s51_vsite_check.py.
