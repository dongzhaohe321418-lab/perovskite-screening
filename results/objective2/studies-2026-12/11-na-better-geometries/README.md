# 11. Na and Na pairs at better geometries

**Answer (DFT, 48 runs, 29 December 2026).** Na on the Pb site still attracts the iodide vacancy in all four hosts, but less than half as strongly as before: **−56 meV on average instead of −129**. A pair of Na still holds a vacancy more strongly than two single Na, by 30 to 182 meV. By the rules fixed before the runs ([`PRESPEC.md`](PRESPEC.md)), **the Na threshold and the trapping claims are withdrawn.**

**Why it was needed.** The old energies were DFT at positions from the potential MACE-MP-0, which does not know the charge of Na. Here Pb, I and Na were first moved with the potential ORB v3, corrected so that its starting forces equal the DFT forces. FA and Cs stayed fixed. Then DFT gave the energies at the new positions.

| meV | one Na, first shell minus far (E₁) | | pair, relative to two far Na (E₂) | | extra binding of a pair | |
|---|---|---|---|---|---|---|
| host | old | **new** | old | **new** | old | **new** |
| m02 | −143 | **−44** | −522 | **−271** | −237 | **−182** |
| m12 | −144 | **−61** | −488 | **−267** | −201 | **−144** |
| m16 | −133 | **−79** | −465 | **−313** | −200 | **−155** |
| m26 | −98 | **−41** | −280 | **−112** | −83 | **−30** |
| mean | −129 | **−56** | −439 | **−241** | −180 | **−128** |

Negative = binds. 95 % interval over the four hosts: E₁ −84 to −28, extra binding −235 to −21. The old values differ a little from figure 1 and study 01 (−132 for E₁), because the rules use one vacancy cell per host as reference.

## Reading by the rules
1. **Valid.** All 48 cells converged and lie 111 to 320 meV below the old ones.
2. Table above.
3. **Threshold: withdrawn.** E₁ moved by 73 meV (limit 33) and E₂ by 33 to 48 % in m02, m12 and m16 (limit 25 %). The trapping factor of the site model is below 10 in three of four hosts, so the rules remove the threshold instead of giving a new one.
4. **"Na attracts the vacancy" stays:** below −25.7 meV on average, negative in four of four hosts.
5. **No second round.** The estimated rest from the new forces shifts E₁ by at most 10 meV (limit 30).

## How far to trust it
- **A cross-check added after the runs gives a larger rest in m02.** Moving the atoms once more with the corrected potential would shift E₁ of m02 by −37 meV and E₂ of m02 and m12 by −45 and −52 meV. The mean E₁ would become −65 meV. This is an estimate, not DFT. It changes neither reading 3 nor reading 4, but the value of a single host is uncertain by some tens of meV.
- **Trapping factors must not be quoted.** They depend exponentially on these energies and are uncertain by about five times.
- FA and Cs did not move. Forces of up to 0.46 eV/Å remain on them, and their effect is not known.
- One geometry per cell, 0 K, PBE without dispersion. The result holds for Na on the Pb site; with dispersion about half of the Na sits there ([study 06](../06-site-check/)).
- It says nothing new about Bi, La or Y.

**Check it.** `python check_na.py` recomputes the table and readings 1 to 4 from the raw outputs. Old host and vacancy cells enter as public energies, because their raw outputs are in a private archive. Reading 5 and the cross-check need the potentials and are not recomputed.

**Files.** `outputs/` (48 Quantum ESPRESSO runs), `inputs/` (with the new positions), [`na_better_geometry.csv`](na_better_geometry.csv).
