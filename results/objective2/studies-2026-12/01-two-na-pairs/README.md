# 01. Two Na beside one vacancy, in four hosts

> **Superseded for Na, 29 December 2026.** At better positions a pair of Na adds 182, 144, 155 and 30 meV instead of 225, 213, 206 and 79, and the Na threshold is withdrawn ([study 11](../11-na-better-geometries/)). The sign stays. The Bi values are at the old positions and probably too large; Sr stands. This page is kept as the record. [Details](../../../../RESULTS_INDEX.md#caution-of-27-december-2026).

**Answer (DFT, fixed geometry).** Two Na on neighbouring Pb sites hold the iodide vacancy between them more strongly than two separate Na would,
in all four hosts. The extra binding is about 210 meV in three hosts and only 79 meV in m26.

| host | two Na together (meV) | two single Na, added (meV) | extra (meV) | same for Sr | same for Bi |
|---|---|---|---|---|---|
| m02 (earlier) | −523 | −298 | **−225** | +7 | −148 |
| m12 | −540 | −327 | **−213** | +4 | −158 |
| m16 | −520 | −314 | **−206** | +17 | −143 |
| m26 | −298 | −218 | **−79** | +12 | −108 |

Negative = binds. Sr is the neutral control and shows almost nothing, as it should.

**What the rules fixed beforehand say** ([`PRESPEC.md`](PRESPEC.md)):
- The sign found in m02 repeats in all three new hosts. The 95 % interval over those three (−353 to +21 meV) still includes zero, because
  m26 is so different.
- The energy that enters the transport model, relative to far sites, is −502, −514, −480 and −282 meV. m26 misses the limit of −380 meV, so
  the Na threshold is now given as a range over hosts: [Figure 3](../../defect-transport-2026-12/figures-2026-12-25/README.md#figure-3-vacancies-that-compensate-na-can-undo-the-trapping).

- The rule for ordered Na is met (binding of a second Na beside a Na–vacancy pair: −290, −300, −250 meV, limit −200), so thresholds for ordered Na are given in Figure 3. They can be used at 500 K only; at 400 K and below the model does not hold.

**Limits.** The result is for Na on the Pb site; with dispersion about half of the Na sits there (study [06](../06-site-check/)). One pair of sites per host. Geometries come from the MACE potential.
Why m26 is weaker is not known.

**Check it.** `python check_pairs.py` recomputes 84 values from the raw outputs in seconds (standard library only).

**Files.** `inputs/`, `outputs/` (21 Quantum ESPRESSO runs, all converged), `pair_readings.json` (all energies), `geometries.tar.gz`,
`scripts/` (a record). `PRESPEC.md` names `paper-figures/na_threshold_model.py`; here it is
[`na_threshold_model.py`](../../defect-transport-2026-12/figures-2026-12-25/na_threshold_model.py).
