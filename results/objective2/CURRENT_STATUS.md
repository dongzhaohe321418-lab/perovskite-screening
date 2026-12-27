# Objective 2 — CURRENT STATUS (canonical index)

**Updated 2026-12-27. The current state of Objective 2, in seven lines.** Details, scope and sources: `../../RESULTS_INDEX.md`, Q1
and Q5 to Q13. Graphs: [`../../figures/`](../../figures/). Studies and their status: [`studies-2026-12/`](studies-2026-12/).

> **Caution, 27 December 2026.** The energies of charged dopants in items 1, 2, 3 and 6 (Na, Na pairs, Bi, La, Y) are probably too large; the Na limit in item 3 is provisional. Sr stands (item 5: eight hosts at 300 K). [Details](../../RESULTS_INDEX.md#caution-of-27-december-2026).

1. **Binding (DFT).** Na on Pb attracts the iodide vacancy; Sr and Bi repel it, in all four hosts tested. Sr also repels in the
   eight-host evaluation. A fifth host agrees for Na and Bi. Fixed geometry; relaxed in DFT in one host only: Sr (+125 to +116 meV) and Bi (+222 to +134 meV); both relaxed values are indicative only, because one reference cell failed a validity check.
2. **The sites of Na and Sr (DFT).** With dispersion, about half of the Na sits on the Pb site and half between the sites, in all four hosts. The two balance each other and few vacancies form. Without dispersion: 51 to 99 % on Pb. Interstitial Na repels the
   vacancy, so Na claims hold for Na on the Pb site only. Sr as the only dopant sits on the Pb site (more than 99.99 %, four hosts, four methods); with 1 % of fixed acceptors 20 to 50 % leaves it once dispersion is included.
3. **Two Na (DFT).** A Na pair holds a vacancy 79 to 225 meV more strongly than two single Na, depending on the host. Trapping is undone when more than about
   3 to 5 % (three hosts) or 1 to 3 % (m26) of the Na charge is compensated by iodide vacancies (1 % random Na, native contents of 1 to 5 × 10⁻⁵ per formula
   unit; the limit rises with the native content). With dispersion, Na stays below this limit in 34 of 36 cases (item 2).
4. **Barriers (DFT at true saddles).** 225, 177, 250 and 293 meV for four hops; the older 414, 234, 269 and 325 meV are superseded. Sr outside its first shell shifts the symmetric barrier by less than 14 meV
   and one-way barriers by up to 24 meV (k_BT is 26 meV). For Bi the mean shift is undecided: +7 meV [−15, +29] at about 7 Å, +5 [−58, +68] at about 10 Å; single hops move by up to 49 meV. Hops into or out of the first shell: potential only.
5. **Strain (DFT).** 1 % compression raises the barrier by 40 meV, 1 % stretch lowers it by 45 meV. Whether compression also makes vacancies rarer is not settled: +40 to +73 meV per vacancy formed with an interstitial, −12 to +31 if FAI leaves. **Temperature (runs with the potential, energies checked by DFT in 4 of 8 hosts):** Sr still repels at 300 K, +127 meV [110, 143].
6. **Blocking (lattice model).** A Pb-site dopant that closes its first shell slows vacancies by only 2 % at 1 %.
   **La and Y (DFT, defect model).** 0.1 % La lowers the number of iodide vacancies 4.5 times at best, less with dispersion; verdict by the rules: depends on dispersion.
7. **The 108-path headline below is MACE level only.** At DFT level GA stays inside the ±59.5 meV band and Sr misses it by 0.3 meV
   (`dopant_shell/WP2B_RESULT.md` §3).

Data: [3 December snapshot](defect-transport-2026-12/) · [corrected figures](defect-transport-2026-12/figures-2026-12-25/) · [follow-up studies](studies-2026-12/).

*The rest of this file is the record of July to November 2026.*

**Updated 2026-07-28. This file names the authoritative result for each question;
anything it does not name is historical.**

**Note 2026-11-03.** The sentence above no longer holds: this index predates the dopant–vacancy
study (stage S1, `dopant_shell/PLAN.md`, 2026-10-25 onwards) and does not name its results, which
are not historical. The corpus headline below is MACE level only; PLAN criterion 3 failed, and the
corpus claim is re-stated at fixed-geometry DFT level, provisionally, in `dopant_shell/WP2B_RESULT.md`
§3. The current state of Objective 2 is in `SCREENING_ROADMAP.md` (updates 2026-10-27 to
2026-11-03 (d)). The S2 route chosen on 2026-11-03 is recorded in `s2/S2_DECISION.md`; its rules
are in `s2/S2_PLAN.md`. Nothing below is changed by this note.

*(Index extended 2026-10-05: the table below gained rows for the Objective-2 analysis and the
pinned next-stage design, which `RESULTS_INDEX.md` Q1 cites as current, and for the A1a
endpoint-pilot result (commit `5338924`, 2026-08-05); without them this file's own rule would
have made them historical. The "Updated 2026-07-28" date above is the original header and is
kept as written.)*

## Headline — 108-path merged corpus

**Both additives are equivalent to no effect at the 10x rate scale by the confidence-interval
test.** *(MACE level only. Not established for Sr at DFT level; see line 4 above. Note of 2026-12-25.)*

| | GA | Sr |
|---|---|---|
| paired n | 11 | 12 |
| mean ΔE_a | +6.8 meV | −4.3 meV |
| 95% CI | [−25.0, +38.6] | [−42.2, +33.6] |
| CI inside ±59.5 meV | yes, 35% margin | yes, **29% margin** |
| TOST p | 0.0021 | 0.0042 |
| χ² sample requirement | 8 → met at 11 | 12 → met at 12 |

**Sr's sample-size threshold cleared MOSTLY MECHANICALLY** (2 of the 4-point drop came from
sample size alone, 2 from the variance genuinely falling 65.2 → 59.6 meV), so the CI is what
carries its claim — as agreed. GA's margin is the larger of the two.

Sr's spread is driven partly by two configurations (`m14`, `m20`) that entered via the
**return-test rescue**, not the strict gate (`Sr_m14` and `undoped_m20` both have
`gate_endpoints.passed = False`). They are kept — removing them would be selection on outcome —
and a sensitivity analysis shows the strict-only subsets are tighter (GA sd 39.8, Sr **sd 21.3**
against 47.4 and 59.6 for all pairs), so the reported all-pairs figures are the conservative
ones. Full admission-route accounting in `paired_pilot/CORPUS108_RESULT.md` §6.

**No ranking. Both are indistinguishable from zero and from each other. MACE level only.**

| question | authoritative document |
|---|---|
| paired result (GA/Sr) | **`paired_pilot/CORPUS108_RESULT.md`** + `corpus108/` raw records |
| extension provenance | `results/objective2/paired_pilot/corpus108/paired_raw_24.json`, `results/objective2/paired_pilot/corpus108/integrity_audit_24.json`, `results/objective2/paired_pilot/corpus108/input_manifest_24.json`, `results/objective2/paired_pilot/corpus108/HASHES.json` |
| host pool | `../fa_host/pool_v3_harmonised/HOST_MANIFEST.md` (v2 — 36 members, all fmax measured ≤ 0.02000, gate −31.5 meV / p 0.6422 / 0.20σ) |
| why paths are rejected | `paired_pilot/BASIN_IDENTIFICATION.md` (v2) |
| endpoint metastability | `paired_pilot/RETURN_TEST_RESULT.md` (method) + `results/objective2/paired_pilot/corpus84/return_test_84.json` (27 candidates) + **`results/objective2/paired_pilot/corpus108/return_test_24.json`** (14 candidates, 14/14 metastable) |
| barrier definition + tiers | `BARRIER_DEFINITION.md` |
| GPU validity | `gpu_regression/GATE1_GPU_REGRESSION.md` |
| mechanism / host-vs-dopant decomposition | `analysis/ANALYSIS_objective2.md` (2026-08-04); summary in `analysis/FINAL_RESULT_AND_NEXT_STEPS.md` (its §1–§3 result stands; its §4 P1–P5 plans are superseded, see that file) *(row added 2026-10-05)* |
| next-stage design | `analysis/NEXT_EXPERIMENT_DESIGN.md` (v2, pinned 2026-08-05, commit `a5555f4`) *(row added 2026-10-05)* |
| A1a endpoint-protocol pilot | `endpoint_pilot/A1A_RESULT.md` (job `1a86777c`; A1 gate INSUFFICIENT, 0/6 recovered) *(row added 2026-10-05)* |
| automated gates | `../../scripts/checks.py` + `scripts/20_test_checks.py` (54 check groups, all passing) *(Qualified 2026-10-05: "all passing" = exit 0 on 2026-10-05 under the run's Python 3.9.6 venv, after the `scripts/25_preflight.py` usage-parser fix. The row's earlier wording, "53 check groups, all passing", did not hold: [51] was failing below the verdict line, where it could not set the exit code (see the [54] comment in `scripts/20_test_checks.py`), and [25]d failed on Python < 3.10.)* |

**Superseded / historical (do not cite):** `paired_pilot/PAIRED_PILOT.md` (retracted first
run), `paired_pilot/RERUN_RESULT.md` and `results/objective2/paired_pilot/RETURN_TEST_RESULT.md` statistics (18-host pool —
their *method* stands, their n = 7 numbers are superseded by the 28-host corpus),
`paired_pilot/CORPUS84_RESULT.md` (superseded by the 108-path merge; its method and retractions stand), `AUDIT_RESPONSE.md`, `noise_floor/NOISE_FLOOR_REPORT.md` (old 8-member pool).

## Execution status — corrected 2026-07-28

**A status-reporting failure is recorded here because it matters more than the science it
concerned.** I reported "24 new paths running" while the job had failed five times in a row
and nothing was computing. The claim was false when made. Corrections:

| track | true state |
|---|---|
| HPC — P1 / P2 | **audited and closed.** P1 wording corrected to CBM-like (see `../objective1/dft/charge_relaxed/P1_REFERENCE_AUDIT.md`); P2 passes all four criteria. |
| HPC — `q0_final` | **CONVERGED FORMALLY** (2026-07-28, job `f9993838`): QE convergence block at 10 BFGS steps, energy error 9.8×10⁻⁵ Ry / gradient error 1.6×10⁻³ Ry/bohr, both within criteria. E = −9247.62842357 Ry. The earlier "crossed its force target" claim at a transient sub-threshold reading stays retracted; the run later converged genuinely. Both q=0 endpoints now exist at identical theory level (asymmetry −27.1 meV). |
| GPU — 8 new hosts | **built and through the homogeneity gate.** m28–m35, see `../fa_host/pool_v3_harmonised/HOST_MANIFEST.md`. |
| GPU — 24-path extension | **was NOT running when I claimed it was.** Five submissions failed on four distinct causes (invented flags; missing required `--members`; unstaged `scripts/checks.py` crashing `--help` so the guard misreported a flag problem; two unstaged input paths). The sixth submission (all inputs staged and inventoried) **completed: 24/24 bands, exit 0**, integrity-audited, return test complete (14/14 metastable), and **merged into the published 108-path result**. |

**Rule adopted:** a track is described as running only after its own preflight has reported
success and output exists. Job submission is not evidence of execution.

**q=0 NEB gate: ALL FIVE conditions PASS (2026-07-28)** — condition 5 closed via the live HARNESS_TRIAL plus the PI's four closure items (state-ID recomputable from committed weights; production pair at conv_thr=1e-8 with fingerprint identity; docs synced; clean-clone green). Production inputs for both legs are ready; **launch requires the PI's explicit go**. See `../objective1/dft/charge_relaxed/Q0_NEB_GATE.md`.
*(Superseded 2026-10-05: the PI gave the go on 2026-07-28; both legs converged (q=0 36
iterations, q=+1 37, `../objective1/dft/charge_relaxed/PRODUCTION_NEB_STATUS.md`) and the
barriers were extracted 2026-08-05: V_I⁰ 185.6 / V_I⁺¹ 181.7 meV, difference −3.9 meV, bare
PBE+D3, FNV residual pending, Tyagi ordering NOT reproduced. See
`../objective1/dft/charge_relaxed/CHARGE_STATE_ANCHOR.md`.)*

**Sr methodology note.** The χ² sample-size threshold falls as n rises even at constant
variance (n_req 16 at n=10 → 13 at n=13 → 10 at n=20, holding sd at 65.2 meV). The final Sr
judgement must therefore rest on whether its **95% CI lies entirely inside ±59.5 meV**, not on
`n_req` clearing itself. Retained in the methods description, not used as evidence.

**Standing prohibitions:** no ranking from EXPLORE-tier data; no mixing mechanism labels or
result tiers in one distribution; no cross-theory-fingerprint comparisons; pools of
different relaxation depth never merged.
