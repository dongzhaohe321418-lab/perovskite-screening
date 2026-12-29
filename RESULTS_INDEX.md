# RESULTS_INDEX — every scientific question, its current answer, and where the evidence is

**Updated 29 December 2026.** Graphs: [`figures/`](figures/). Data of the latest work:
[eleven follow-up studies](results/objective2/studies-2026-12/) · [snapshot of 3 December](results/objective2/defect-transport-2026-12/) ·
[corrected figures](results/objective2/defect-transport-2026-12/figures-2026-12-25/).

**One row per question: current conclusion · scope · authoritative file · raw data · next step.**
Anything not listed here is historical. Restructured 2026-07-28; Q5 to Q9 added 2026-12-25; Q10 to Q16 added 2026-12-26.

| question | short answer | evidence |
|---|---|---|
| Q1 | GA and Sr change the barrier by less than a factor of ten in rate; for Sr this is not established in DFT | potential, partly DFT |
| Q2 | Barriers of V_I⁰ and V_I⁺ cannot be told apart | DFT |
| Q3 | V_I⁰ shows no thermally significant polaron; it looks like a conduction-band state | DFT, one distortion mode |
| Q4 | The host pool meets its force targets; differences between hosts are large, so comparisons are paired by host | method |
| Q5 | On the Pb site, Na attracts the vacancy; Sr and Bi repel it. [Size for Bi probably too large](#caution-of-27-december-2026) | DFT |
| Q6 | Sr beyond its first shell shifts the symmetric barrier by less than 14 meV and one-way barriers by up to 24 meV, both below the thermal energy. For Bi the mean shift is undecided | DFT |
| Q7 | Not settled. Two Na hold a vacancy more strongly than one, by 30 to 182 meV, but the limit and the strong trapping stated before are withdrawn (29 December) | DFT |
| Q8 | Fine-tuned MACE cannot replace DFT here | method |
| Q9 | ORB v3 comes closest to DFT among 14 untrained potentials | method |
| Q10 | 1 % compression raises the barrier by 40 meV | DFT |
| Q11 | Sr still repels the vacancy at 300 K | potential; energies checked by DFT in 4 of 8 hosts |
| Q12 | A dopant that only blocks its neighbours hardly slows vacancies at 1 % | lattice model |
| Q13 | With dispersion, about half of the Na sits on the Pb site and half between the sites; it balances itself and creates few vacancies. Without dispersion: 51 to 99 % on Pb | DFT, four methods |
| Q14 | As the only dopant, more than 99.99 % of the dissolved Sr sits on the Pb site; with 1 % of fixed acceptors 20 to 50 % leaves it once dispersion is included | DFT, four methods |
| Q15 | Not settled: 1 % compression makes a vacancy formed with an interstitial 40 to 73 meV dearer; for FAI loss the change is −12 to +31 meV | DFT, two hosts |
| Q16 | 0.1 % La lowers the number of iodide vacancies 4.5 times at best; with dispersion less; verdict by the rules: depends on dispersion. [How much dissolves may change](#caution-of-27-december-2026) | DFT and defect model, two hosts |

## Caution of 27 December 2026

**Updated 29 December 2026: corrected for Na on the Pb site, still open for Bi, La and Y. The Sr results stand.**

- **Na (DFT, 48 runs).** At better positions Na on Pb still attracts the vacancy in all four hosts, but by −56 meV instead of −129. A Na pair still adds binding. The Na limit and the trapping claims are withdrawn by the rules fixed before the runs ([study 11](results/objective2/studies-2026-12/11-na-better-geometries/)). The Na values below are updated.
- **Bi, La, Y.** Their energies on this page are probably too large. The numbers are unchanged, because no better DFT values exist yet.

- **Why.** They are DFT energies with atoms held where the potential MACE-MP-0 had placed them. That potential does not know the charge of a dopant, so the crystal has not adjusted fully to it.
- **DFT evidence (one case).** Bi in host m30, near minus far from the vacancy: +222 meV with all atoms fixed, +134 meV after DFT relaxation with 70 (near) or 100 (far) atoms free. Bi still repels there, but by 40 % less ([study 07](results/objective2/studies-2026-12/07-m30-relaxation/)).
  **Reservation:** the relaxed far vacancy cell that serves as reference (VB76) failed its validity check: one FA ion turned by 25°. The difference between Bi and Sr does not need this cell, and it shrinks too, from +97 to +18 meV. So the direction is safe; the value +134 is indicative only.
- **Estimate, not DFT.** Pb, I and the dopant were allowed to move in a potential corrected to the DFT forces at the start; FA and Cs stayed fixed. The energies shrink by about 60 % for Bi and 30 to 40 % for La and Y. The new values are not listed, because they are not DFT results.
- **How far to trust the estimate.** For Na it can now be compared with DFT: the mean over four hosts is right within 2 meV, single hosts miss by up to 31 meV and pairs by up to 75 meV. For eight Sr and Bi cells relaxed in DFT in one host it misses near minus far by at most 32 meV.

| result | what may change |
|---|---|
| Na on Pb attracts (Q5, Q7) | **corrected.** FA and Cs were held, so single hosts are uncertain by some tens of meV; a cross-check would move m02 by another −37 meV |
| Bi repels (Q5) | the size; the order of Bi and Sr, already unresolved, may turn round |
| La and Y repel (Q5); how much dissolves (Q16) | the size; for how much dissolves no estimate exists. The limit of 4.5 times follows from charge balance and stays |
| Interstitial Na repels (Q13); Tl, K, Sb (Q5) | the same weakness, not estimated. The value of m26 (+97 meV) is the most exposed |
| Site shares of Na and Sr (Q13, Q14) | not tested for this |
| Barriers beside Bi (Q6) | not tested for this |
| **Sr repels (Q5, Q11)** | **stands.** It rests on +127 meV [110, 143] with all atoms moving at 300 K in eight hosts (potential; energies checked by DFT in four), and on the near site in m30, whose binding stays after DFT relaxation with a valid reference (+120 to +132 meV). The relaxed near minus far in m30 (+116 meV) uses the failed cell VB76 and is not needed for this |

**What would settle it for Bi, La and Y:** the same DFT set as for Na. Not planned at present.

---

## Q1. Do GA⁺ / Sr²⁺ additives change the V_I migration barrier? (Objective 2)

- **Current conclusion:** both GA and Sr are **practically equivalent to no effect** at the
  10×-rate threshold (±59.5 meV). GA: n=11, +6.8 meV, CI [−25.0, +38.6], TOST p=0.0021.
  Sr: n=12, −4.3 meV, CI [−42.2, +33.6], TOST p=0.0042. No GA-vs-Sr ranking.
- **At DFT level (added 2026-12-25; result of 2026-10-26): the MACE numbers above are downgraded.** On 9 of these hosts the
  MACE and fixed-geometry DFT values of ΔE_a differ by 31.2 meV RMS, so the pre-registered transfer test failed (limit 20 meV).
  Restated with DFT single points on the MACE paths: GA +11.9 meV, CI [−27.8, +51.6], inside ±59.5 meV; Sr +7.9 meV,
  CI [−44.1, +59.8], **outside by 0.3 meV, so equivalence of Sr is not established at DFT level**. Provisional: no relaxed DFT
  barrier exists. `results/objective2/dopant_shell/WP2B_RESULT.md`.
- **Scope:** MACE-MP-0 level ONLY; 36-host disordered FA₁₉Cs₁ ensemble; pure asymmetric hops;
  equilibrium forward barriers. Not transferable to DFT, other compositions, or other mechanisms.
- **Authoritative:** `results/objective2/CURRENT_STATUS.md` →
  `results/objective2/paired_pilot/CORPUS108_RESULT.md`
- **Raw data:** `results/objective2/paired_pilot/corpus108/` (raw rows, return tests, admission
  lists, band archives, input manifest, HASHES.json)
- **Mechanism (2026-08-04):** on the balanced 9-host subset admissible in all three systems,
  the **host configuration term exceeds the dopant term by 12.3×** (SD 57.3 vs 4.6 meV;
  residual 29.7 meV). Per-system means differ by 9.3 meV while hosts span 151.7 meV; the
  dopant factor is indistinguishable from zero (ANOVA p=0.955, Friedman p=0.895). So the null
  is *structural*: at these concentrations the additive perturbs the barrier far less than the
  host's own configurational disorder. Power at the 10× target is 0.96 (GA) / 0.88 (Sr), so
  the null is informative, not merely underpowered — but detecting a 20 meV effect would need
  n≈47 (GA) / 72 (Sr), roughly 4–6× more members. See
  `results/objective2/analysis/ANALYSIS_objective2.md`, with the final result and ranked
  next experiments in `results/objective2/analysis/FINAL_RESULT_AND_NEXT_STEPS.md`
  (P1: expand to n≈50/72 for 20 meV resolution, ~2 GPU-hours at the measured 70 s/path).
  *(Superseded 2026-10-05: the n≈47/72 and P1 n≈50/72 figures are difference-power plug-ins.
  On 2026-08-05 `results/objective2/analysis/NEXT_EXPERIMENT_DESIGN.md` v2 E1 replaced P1 with a
  pre-registered ±20 meV TOST equivalence corpus sized by equivalence-power simulation after A3
  (a plug-in check suggests GA n≈52, Sr n≈58, but the simulation is authoritative); ±20 meV is
  ≈2.17× the single-hop rate, a precision scale, not a device-lifetime threshold.)*
- **Next:** nothing blocking; corpus can grow if a tighter CI is wanted. A 20 meV-resolution
  question would need the 4–6× larger corpus quantified above *(superseded 2026-10-05: sizing
  is now by E1's equivalence-power simulation, see the note under Mechanism)*. **Pinned next-stage design:
  `results/objective2/analysis/NEXT_EXPERIMENT_DESIGN.md` (v2 — A1a/A1b/A2a/A2b/A3/E1 with the
  equivalence and pooling gates).**
  *(Updated 2026-10-05: A1a has run — `results/objective2/endpoint_pilot/A1A_RESULT.md`
  (job `1a86777c`): A1 gate INSUFFICIENT (0/6 recovered); the constrained-cage protocol is
  dropped as the E1 endpoint fix, the free-relaxation protocol is retained, and A1b becomes a
  reproducibility check. The DFT arms A2a/A2b run on E-HPC, whose login node was recorded
  unreachable on 2026-08-05, so they wait on the rebuild in `ehpc/EHPC_REBUILD_GUIDE.md`.)*

## Q2. Are V_I⁰ and V_I⁺ migration barriers separable at DFT level? (Objective 1)
- **Current conclusion: EXTRACTED (2026-08-05) — barriers are INDISTINGUISHABLE at this level.**
  V_I⁰ forward barrier **185.6 meV** (36 iters), V_I⁺¹ forward barrier **181.7 meV** (37 iters);
  difference **−3.9 meV**, far below the degauss-0.005 convergence noise (15.8 meV) and the
  residual-force uncertainty. **The Tyagi charge-state ordering is NOT reproduced** — the data do
  not support a charge-state barrier separation at this level (the prior ban is now empirically
  grounded). Bare PBE+D3 barriers; **FNV residual Δ(ΔE_corr) NOT yet applied** (~~pp.x needs remote
  densities, E-HPC unreachable~~ pp.x not yet run, E-HPC unreachable; the input densities were
  preserved off scratch on 2026-08-04, `results/objective1/dft/charge_relaxed/FNV_DENSITY_PRESERVATION.md`
  *(wording corrected 2026-10-05)*) — the qualitative conclusion is robust to a small FNV residual,
  a precise difference is not final until FNV closes.
- **Scope:** PBE+D3(BJ), degauss 0.005, Γ, 159-atom γ-like cell — one vacancy, one path, one
  composition, one theory level. No SOC, no hybrid.
- **Authoritative:** `results/objective1/dft/charge_relaxed/CHARGE_STATE_ANCHOR.md` (EXTRACTED) +
  `results/objective1/dft/charge_relaxed/barrier_extraction_record.json` (hash-locked record) +
  `results/objective1/dft/charge_relaxed/PRODUCTION_NEB_STATUS.md`. NEB convergence gate:
  `results/objective1/dft/charge_relaxed/Q0_NEB_GATE.md` (gate: ALL FIVE conditions PASS).
- **Raw data:** `results/objective1/dft/charge_relaxed/q{0,1}_production/` (committed neb.out.gz,
  neb.path, archives, SHA256 custody records)
- **Open sub-item:** FNV charged-defect residual for the q=+1 leg — see
  `results/objective1/dft/charge_relaxed/charge_correction_check.md`
  (~~needs pp.x on the remote densities~~ pp.x not yet run; input densities preserved off scratch
  2026-08-04, `results/objective1/dft/charge_relaxed/FNV_DENSITY_PRESERVATION.md`; unblocks when
  E-HPC is rebuilt).
  *(Corrected 2026-10-05: the extraction record and the FNV check file above were previously
  written as bare filenames, which resolve neither from the repo root nor from this file's
  directory; both now carry their full paths.)*
- **Next:** compute the FNV residual once E-HPC is back to finalize the difference; otherwise the
  qualitative charge-state conclusion is complete.

## Q3. Is V_I⁰ a polaron or a shallow donor?

- **STATUS: CITABLE — demotion CLOSED (see
  `results/objective1/dft/charge_relaxed/Q3_CLOSURE_RECORD.md`).** The demotion's own lifting
  condition — an audit cycle closing the Q3 findings — was met by the controller's
  verified-closed records: F-006 in CYCLE-000005, F-012/F-013 in CYCLE-000006, with three later
  cycles (000010/000011/000016) independently re-running `results/objective1/dft/charge_relaxed/q3_raw/derive_q3.py` and reproducing
  every quoted value. Q3 is restored as admissible Q0-gate evidence (condition 3), consistent
  with the gate's PASS.
  *(Historical: this row carried an UNVERIFIED / NOT CITABLE demotion from 2026-07-31 — audit
  CYCLE-000001 F-006 — which was correct until the controller's closures landed; the demotion
  text outlived its own closure condition, which audit CYCLE-000016 F-019 caught as a
  contradiction with the Q0 gate.)*
  *(Superseded wording, CYCLE-000005 F-013: this row previously said the raw inputs "are not
  committed" and "cannot be independently reproduced from committed records". That was true at
  CYCLE-000001 and is no longer true — it contradicted the Raw data row below and the authority
  banners, and is retracted here.)*
- **Conclusion:** "no thermally significant polaron" at
  PBE+D3(BJ); state described as CBM-like (per-atom cosine 0.9757 vs pristine CBM, against
  pristine-internal controls 0.788/0.741; alignment +75.8 meV VBM-referenced and +52.1 meV
  semicore-aligned under one declared convention — the earlier 7 meV raw-eigenvalue claim is
  retracted as invalid); a weakly bound few-meV state not excluded; seeded distortion 112.6 meV
  elastic vs ≤2.8 meV spin gain. Every figure here **is** recomputable from committed records
  via `results/objective1/dft/charge_relaxed/q3_raw/derive_q3.py`, and the closure condition IS
  met (see the STATUS row and `results/objective1/dft/charge_relaxed/Q3_CLOSURE_RECORD.md`).
  *(Historical: this sentence previously ended "…which is why the row stays NOT CITABLE" —
  written before the controller's closures; caught by audit CYCLE-000017 F-019 as a
  contradiction with the CITABLE status above.)*
- **Scope:** one distortion mode probed, 159-atom cell, PBE-level gap caveats apply.
- **Authoritative documents (each carries the Q3 provenance banner; raw data committed):**
  `results/objective1/dft/charge_relaxed/Q0_POLARON_EXCLUDED.md` + `results/objective1/dft/charge_relaxed/Q0_RESOLVED.md` +
  `results/objective1/dft/charge_relaxed/P1_REFERENCE_AUDIT.md`
- **Raw data:** COMMITTED 2026-07-31 at `results/objective1/dft/charge_relaxed/q3_raw/` —
  P1/P2 outputs, projwfc outputs, ELAS/POL discriminator outputs and inputs, cluster-side
  SHA-256 chain of custody (`REMOTE_SHA256_UNCOMPRESSED.txt`), `results/objective1/dft/charge_relaxed/q3_raw/INPUT_MANIFEST.json`, and an
  executable `results/objective1/dft/charge_relaxed/q3_raw/derive_q3.py` that recomputes and asserts every quoted value (exit 0 at this
  commit).
- **Next:** none open for Q3 — closure is complete. *(Historical: this row previously said
  "Status stays NOT CITABLE until an audit cycle closes those"; the closures landed —
  F-006 in CYCLE-000005, F-012/F-013 in CYCLE-000006, recorded in
  `results/objective1/dft/charge_relaxed/Q3_CLOSURE_RECORD.md` — and the stale sentence was
  caught by audit CYCLE-000017 F-019.)*

## Q4. Is the host-pool / noise floor sound for screening? (methodology)

- **Current conclusion:** 36-member pool, ALL force targets measured ≤ 0.02 eV/Å, homogeneity
  gate −31.5 meV (p=0.64, 0.20σ). ~~Noise floor: host-ensemble σ ≈ 84 meV → paired design and
  ±59.5 meV band.~~ *(Superseded 2026-10-05: 84 meV was the undoped sd of the 18-host pool
  (83.9 meV, n=6, `results/objective2/paired_pilot/RERUN_RESULT.md`, whose statistics are listed
  as superseded in `results/objective2/CURRENT_STATUS.md` and EXPERIMENT_AUDIT §7.2). On the
  current 36-host corpus the undoped admissible set is n=17, 166.7 ± 70.8 meV, and the
  host-configuration SD is 57.3 meV on the balanced 9×3 design
  (`results/objective2/analysis/ANALYSIS_objective2.md`). Host spread is why the design is
  paired; the ±59.5 meV band is an independently defined 10× hop-rate threshold, not derived
  from the noise floor (EXPERIMENT_AUDIT §5.7).)* Two earlier gate versions were retracted
  (contaminated energy ledger).
- **Authoritative:** `results/fa_host/pool_v3_harmonised/HOST_MANIFEST.md` +
  `results/fa_host/POOL_HOMOGENEITY.md` + ~~`results/objective2/noise_floor/NOISE_FLOOR_REPORT.md`~~
  *(Superseded 2026-10-05: old 8-member pool, listed do-not-cite in
  `results/objective2/CURRENT_STATUS.md` and EXPERIMENT_AUDIT §7.2; the current 36-host spread is
  in `results/objective2/analysis/ANALYSIS_objective2.md`.)*
- **Raw data:** `results/fa_host/pool_v3_harmonised/*.extxyz` + HOST_MANIFEST.json
- **Next:** none; the manifest is the single ledger.

## Q5. Which substituents on Pb attract or repel the iodide vacancy? (Objective 2, dopant–vacancy study)

- **Current conclusion:** Na attracts V_I⁺ (−56 meV, 95 % CI [−84, −28], at improved positions; 2026-12-29); Sr (+138 meV, [+96, +180]) and Bi (+209 meV,
  [+159, +259]) repel it. The signs hold in all four hosts. The order of Sr and Bi is not resolved.
  **[Caution of 27 December](#caution-of-27-december-2026): the size for Bi is probably too large; Sr stands.** Superseded for Na: −132 meV [−165, −98], at positions from MACE-MP-0.
  **This holds for Na on the Pb site only** (Q13). Interstitial Na⁺ repels the vacancy by 97 to 360 meV in the same four hosts.
- **Eight production hosts, pre-registered evaluation (2026-11-24):** Sr repels, +123.7 meV [60.4, 186.9]; one host (m06) was an
  unfinished formamidinium turn, and with that host repaired (post hoc) the mean is +141.2 meV [118.8, 163.6]. Cl, Cs and GA show
  no resolved effect: Cl +1.0 [−20.1, +21.9], Cs −21.4 [−60.0, +17.3], GA −13.2 [−28.0, +1.6] meV (GA failed a control).
- **Dispersion (D3) test:** "Sr repels" holds in all three variants. **The class of Cl does not:** "no interaction beyond k_BT"
  becomes "not resolved" in all three.
- **After DFT relaxation:** one first-shell Sr site (m30) keeps its repulsion: raw binding +120.5 meV at fixed geometry, +132.3 meV relaxed. Near minus far goes from +125.5 to +116.0 meV, but the relaxed far vacancy cell failed its
  validity check (test K3 in `results/objective2/s2/S2B_RESULT.md`), so that second value is indicative only.
  Bi in m30 (2026-12-27, DFT): near minus far +134 meV after relaxation with 70 or 100 atoms free, against +222 meV fixed. All four Bi cells converged and passed the validity checks, but this value uses the same failed far vacancy cell as Sr, so it is indicative only. Na in four hosts at improved positions (2026-12-29): see the first line and `11-na-better-geometries/`.
- **Twelve substituents, one host (m02), exploratory** ([caution](#caution-of-27-december-2026): sizes of charged ones probably too large; Na in m02 fell from −138 to −44 meV)**:** acceptors attract (Tl, Na, K), donors repel (Sb, Bi, Y, La), neutral
  ones go either way (Sn −57, Ca +52, Sr +155, Ba +195 meV). Two simple models failed a blind test (RMS error 212 and 169 meV), so
  this is a description, not a predictive rule. **Not in the trend:** In (+1) reads −64 meV, attraction. It is left out because its DFT forces were 0.33 eV/Å (others 0.06 to 0.21) and its two near sites differ by 169 meV;
  that limit was set after the value was seen. Zn left the Pb site and was not computed in DFT. **Ag (−292.9 meV) was withdrawn on 2026-12-26:** it moves about 1.7 Å off the Pb site.
- **A fifth host, m30 (2026-12-26, DFT, fixed geometry, one near and one far site):** Na −123, Bi +222 meV (Bi relaxed: +134, indicative only, see above).
- **Site (2026-12-26):** all twelve were placed on Pb. Only the sites of Na (Q13) and Sr (Q14) have been tested. Published work speaks against Pb for K, Tl, Ag and Ba and
  disagrees for Sr, Ca and La (sources: `results/objective2/studies-2026-12/08-second-host-dopants/PRESPEC.md`, `06-site-check/sr/PRESPEC_SR.md`).
- **Scope:** PBE single points on MACE-MP-0 geometries, 233-atom FA₁₉Cs₁Pb₂₀I₆₀ cells, first shell relative to far sites; the
  relaxation error is not bounded.
- **Authoritative:** `results/objective2/defect-transport-2026-12/figures-2026-12-25/README.md` (Figure 1) ·
  `results/objective2/s2/S2B_RESULT.md` · `results/objective2/s2/S3A_HINGE_RESULT.md` ·
  `results/objective2/s2/d3bj_sensitivity/D3BJ_SENSITIVITY_STAGE1.md` ·
  `results/objective2/defect-transport-2026-12/science/m06_repair/m06_repair_reading.json` ·
  `results/objective2/defect-transport-2026-12/dft-readings/matrix_m02_table.csv`
- **Raw data:** `results/objective2/defect-transport-2026-12/qe/` (thirteen batches). Host, vacancy and Sr outputs of m12, m16 and
  m26 behind the four-host values are not public; only their energies are (`dft-readings/batch8_readings.json`). The 544 single points of the eight-host
  campaign are in a private archive; their manifest hash is in `results/objective2/s2/C3B_NOTE.md`.
- **Next:** nine more dopants in a second host (`08-second-host-dopants/`, on hold).

## Q6. Do Sr and Bi change the migration barrier outside their first shell?

- **Current conclusion for Sr (DFT, 2026-12-26):** the symmetric barrier (saddle minus the mean of both ends) by less than 14 meV, below k_BT at 300 K (26 meV). Second shell: 0.0 meV on average, 95 % CI [−12.4, +12.4]; far (about 10 Å): +7.4 [−1.2, +16.1].
  With the two m02 hops averaged (3 hosts): [−20.6, +20.4] and [−3.6, +21.1]. One-way barriers move by up to 24 meV.
- **Current conclusion for Bi (DFT, 2026-12-26): undecided** by the rule fixed beforehand. Second shell: +6.9 meV on average, 95 % CI [−15.4, +29.2]; far: +5.1 [−58.2, +68.5]. No mean shift is shown and none is excluded. Two single hops with Bi 10 Å away move by −47 and +49 meV,
  so a dopant effect read from one hop is unreliable. The long-range charge does not explain this; the cause is not established.
- **Potential only:** hops into and out of a dopant's first shell. Not DFT.
- **Absolute barriers:** 225, 177, 250 and 293 meV for the hops m00p0, m01p0, m02p0 and m02p1 without a dopant.
- **Superseded (kept as a record):** 414, 234, 269 and 325 meV for the same hops, the converged bands of m00p0 (413.2 and 406.7 meV) and the limit of 7 meV on the Sr shift. Their barrier tops were not true
  saddle points; FA could still rotate.
- **Scope:** four hops in three hosts; DFT energies at saddles located with a potential (ORB v3), DFT curvatures not computed; 0 K; PBE without dispersion. Not tested: whether the MACE paths behind Q1 have the same flaw.
- **Authoritative:** `results/objective2/studies-2026-12/02-true-saddles/README.md` · `results/objective2/studies-2026-12/02-true-saddles/RESULT_A.md` · `results/objective2/studies-2026-12/02-true-saddles/RESULT_B1.md`
- **Raw data:** `results/objective2/studies-2026-12/02-true-saddles/dft-outputs/`; older bands: `results/objective2/defect-transport-2026-12/qe/` (b3, b5, b7, m00-converged-NEB)

## Q7. Can Na on Pb lower the number of mobile iodide vacancies?

- **Current conclusion (2026-12-29, DFT): not settled.** Na on Pb attracts a vacancy weakly (−56 meV), and a pair of Na binds it more strongly than two single Na by 182, 144, 155 and 30 meV (m02, m12, m16, m26; mean 128, 95 % CI [21, 235]). How strongly this traps vacancies depends exponentially on
  these energies and is uncertain by about five times, so no trapping factor and no limit is given.
- **Withdrawn (2026-12-29):** the limit on the share of the Na charge that vacancies may compensate, the comparison "below the limit in 34 of 36 cases", and strong trapping. By the rules fixed before the new runs they are removed, not replaced: the one-Na energy moved by 73 meV (limit 33), the pair energy by 33 to 48 % in m02, m12 and m16 (limit 25 %), and the trapping factor of the model fell below 10 in three of four hosts.
- **What stays:** with dispersion, vacancies supply below 0.8 % of the charge of Na on Pb in 33 of 36 combinations of method, host and PbI₂ content (Q13). "One vacancy per Na" is not a general rule.
- **Scope:** Na on the Pb site; PBE without dispersion; Pb, I and Na moved with a potential corrected to DFT forces, FA and Cs fixed; one pair of sites per host.
- **Authoritative:** `results/objective2/studies-2026-12/11-na-better-geometries/README.md`
- **Raw data:** `results/objective2/studies-2026-12/11-na-better-geometries/outputs/`
- **Next:** none scheduled.

<details><summary>Withdrawn entry of 26 December 2026, kept as a record. Do not cite.</summary>

- **Current conclusion:** only if few of its charges are compensated by iodide vacancies. For 1 % random Na the free vacancy
  content exceeds the native one once this share of the Na charge is compensated by vacancies:

  | native content per formula unit | pair energy of m02, m12, m16 | pair energy of m26 |
  |---|---|---|
  | 10⁻⁵ | 3.3 % | 0.8 % |
  | 5 × 10⁻⁵ | 4.6 % | 3.1 % |
  | 3.9 × 10⁻⁴ (aged device) | about 16 % | about 16 % |
  | 1.2 × 10⁻³ (aged device) | about 41 % | about 41 % |

  With every energy taken from one host the ranges are 0.6 to 3.7 % and 2.0 to 6.4 % for the first two rows.
- **Where real Na lies (2026-12-26):** from Q13, with dispersion vacancies supply below 0.8 % of the charge of Na on Pb in 33 of 36 combinations of method, host and PbI₂ content. In m02 with D4 it is 21, 5.7 and 1.4 %; the first two are above the threshold (native contents
  10⁻⁵ and 5 × 10⁻⁵). Without dispersion it is 6 to 99 %, above the threshold in all twelve. The threshold is taken at the Na content that is actually on Pb: for the 0.5 to 0.6 % in m02 it is 2 % (native 10⁻⁵) and 4 % (5 × 10⁻⁵), not the 3.3 and 4.6 % that hold for 1 % on Pb. So with these energies Na adds few mobile vacancies, but this rests on dispersion and on the Na energies (caution above). The comparison joins a 400 K and a 300 K model and leaves out interstitial Na: a consistency
  check, not a prediction. Script: `figures/check_headlines.py`.
- **Two Na (DFT, 2026-12-25):** a vacancy between two Na is bound 225, 213, 206 and 79 meV more strongly than by two single Na (m02, m12, m16, m26). The
  sign repeats in all hosts; the 95 % interval over the three new ones (−353 to +21 meV) includes zero because m26 is much weaker. Why is not known. These sizes are probably too large, and in m26 the extra binding may vanish (caution above).
- "One vacancy per Na" is not a general rule: interstitial Na has the opposite charge and compensates Na on Pb.
- **Scope:** a site model at 300 K for Na on the Pb site; interstitial Na is not in it. 1 % Na is an assumed content; it may exceed what dissolves (Q13). The first two native contents are assumed; the last two are the
  ion densities reported for aged devices (arXiv:2508.19403), if all those ions were iodide vacancies. If Na can rearrange, the limit is 2.6 to 3.4 % and 8.0
  to 10.8 % at 500 K; at 400 K and below the model does not hold. Na mobility is unknown.
- **Authoritative:** `results/objective2/defect-transport-2026-12/figures-2026-12-25/README.md` (Figure 3), which supersedes the
  thresholds of 3 December in `results/objective2/defect-transport-2026-12/main-figures/` · `results/objective2/studies-2026-12/01-two-na-pairs/README.md`
- **Raw data:** `results/objective2/studies-2026-12/01-two-na-pairs/outputs/` · `results/objective2/defect-transport-2026-12/qe/` (b4, b6) ·
  `results/objective2/defect-transport-2026-12/figures-2026-12-25/na_threshold_model.py`
- **Next:** include interstitial Na, once the shares of Q13 are refined.

</details>

## Q8. Can fine-tuning MACE on DFT data replace DFT here? (methodology)

- **Current conclusion:** no. Fine-tuning lowered the force error about five-fold (validation host, 79.8 to 15.6 meV/Å) but removed most of the Sr repulsion (+11.6 meV
  against +129.4 meV in DFT at the m30 site). None of the re-tests V1 to V6 reached low force errors and kept the repulsion. No
  fine-tuned model is adopted.
- **Scope:** MACE-MP-0 medium, one training set; validation and held-out hosts as listed in the notes. The cause is not identified.
- **Authoritative:** `results/objective2/dopant_shell/WP3_RESULT.md` ·
  `results/objective2/dopant_shell/wp3_retests/` (`WP3_RETESTS.md`, `WP3_RETESTS_V4V5.md`, `WP3_RETESTS_V6.md`)
- **Raw data:** `results/objective2/dopant_shell/wp3/`
- **Next:** none scheduled.

## Q9. Which untrained potentials reproduce these binding energies? (methodology)

- **Current conclusion:** of 14 potentials, the two ORB v3 conservative models come closest for first-shell binding relative to far
  sites (RMSE 8.9 and 9.5 meV); MACE-MP-0, which made the geometries, has 36.0 meV. All 14 rank Sr as the most repulsive of Sr, Cl,
  Cs and GA by more than 50 meV.
- **Scope:** post hoc; 544 fixed geometries, all stationary points of MACE-MP-0; no thermal configurations.
- **Authoritative:** `results/objective2/defect-transport-2026-12/science/mlip-benchmark/MLIP_ZEROSHOT_BENCHMARK.md`
- **Raw data:** `results/objective2/defect-transport-2026-12/science/mlip-benchmark/` (per-cell and per-quartet tables)
- **Next:** none scheduled.

## Q10. Does strain change the vacancy barrier?

- **Current conclusion (DFT, 2026-12-26):** yes. 1 % compression raises the barrier by 40 meV, 95 % CI [37, 42] (hops: +38, +40, +38, +41); 1 % stretch lowers it by 45 meV [38, 52]. The rule fixed beforehand is met.
- **Scope:** four hops, two of them in one host; strain equal in three directions; DFT energies at saddles located with a potential; 0 K. The interval covers the spread between hops only. A film squeezed only in its plane
  gains about 15 to 18 meV per 1 % (DFT slope, elastic response from the potential or a Poisson ratio of 0.3). With D3 at fixed geometry: +37 and −42 meV. The cost of a vacancy changes with strain too (Q15).
- **Authoritative:** `results/objective2/studies-2026-12/03-barrier-vs-strain/README.md`
- **Raw data:** `results/objective2/studies-2026-12/03-barrier-vs-strain/dft-outputs/` · unstrained: `results/objective2/studies-2026-12/02-true-saddles/dft-outputs/`

## Q11. Does Sr still repel the vacancy at 300 K?

- **Current conclusion (runs with the potential, energies partly checked by DFT):** yes, +127 meV, 95 % CI [110, 143], eight hosts; the line fixed beforehand was 52 meV. The four new hosts alone: +133 [99, 166]. Without m06: +124 [106, 141].
- **Method spread:** three estimates give 113, 127 and 141 meV, so about ±15 meV beside the interval. The primary one was chosen after the first round but before the new runs. All three pass the line.
- **0 K against 300 K:** −4 meV [−54, +46]. It is not shown that heat weakens the repulsion.
- **Superseded (kept as a record):** the first round in four hosts, +109 [57, 162], or +113 [64, 163] with the two-way value for m16; and its remark that the runs were too cool. The low temperatures were a reading error of light atoms at a 3 fs step (`temp_test.py`).
- **Scope:** ORB v3, 3.5 ps per vacancy run and 2 ps per Sr run, fixed cell, one vacancy position per host.
- **DFT check (2026-12-26):** passed. Sr near minus Sr far in eight snapshots: 115.5 meV in DFT, 120.5 in the potential; RMS error 18.2 meV (limits fixed beforehand: mean 25, RMS 40). It tests the energies, not the length of the runs. The four new hosts have no DFT at 300 K.
- **Next:** none scheduled.

## Q12. How much can a dopant slow vacancies by blocking its neighbours?

- **Current conclusion (lattice model):** little. A Pb-site dopant that closes its six nearest iodide sites slows vacancies by 2 % at 1 % dopant and 8 % at 5 %. An
  A-site dopant that closes twelve: 4 and 21 %. Two closed shells (30 sites): 10 and 45 %.
- **Scope:** random dopants on a simple cubic lattice at 300 K; barriers elsewhere unchanged; no grain boundaries.
- **Authoritative:** `results/objective2/studies-2026-12/05-dopant-coverage/README.md`
- **Raw data:** `results/objective2/studies-2026-12/05-dopant-coverage/blocking_limit.csv`
- **Next:** look for changes that act on the whole lattice (Q10) or on the number of vacancies (Q15, Q16).

## Q13. Which site does Na occupy?

- **Current conclusion (2026-12-26, all 40 calculations):** with dispersion, about half on the Pb site (−1) and half interstitial (+1), in all four hosts. The two balance each other and few vacancies form.

  | method | Na on the Pb site | vacancies per dissolved Na |
  |---|---|---|
  | PBE | 51 to 99 %, by host and PbI₂ content | 0.03 to 0.99 |
  | PBE + D3(0) or D3(BJ) | 50 % | below 0.01 |
  | PBE + D4 | 50 %; m02: 56 to 50 % | below 0.01; m02: 0.12 to 0.01 |

  A share of 50 % is what charge balance gives, not a preference for the Pb site.
- **With every method:** interstitial Na repels the vacancy: +304, +360, +261, +97 meV in PBE (m02, m12, m16, m26; an FA ion turned in m16 and m26), +115 to +379 meV with dispersion ([caution](#caution-of-27-december-2026): fixed geometry, sizes may change). Every statement about attraction holds for Na on the Pb site only. The site shares were computed at other geometries than those of study 11 and were not redone.
- **Replaces** the reading of this morning ("not settled"). Withdrawn: the predicted effect of better geometries, because the DFT energy of interstitial Na rose (by 65 and 27 meV) instead of falling; and every value for how much Na dissolves, because it changes by orders of magnitude
  with the method.
- **Departure from the rules:** they would use the failed geometries. An interpolation between the two DFT points is used instead. With dispersion the split hardly changes (literal reading: 53 to 50 % in m02, 50 % elsewhere), but in m02 D3 then gives up to 0.06 vacancies per Na. m02 is the least certain host for the number of vacancies.
- **Scope:** 400 K, 1 % Na or saturation, equilibrium, PbI₂ chemical potential −0.2 to 0 eV; dispersion added at PBE geometries. Only Na on Pb, interstitial Na and the vacancy have energies for each host; the A site (at most 1 %) and pair binding are from m02. The tables by host and
  the D3(0) and D4 methods were added after the first reading. No surfaces, grain boundaries or kinetics.
- **Authoritative:** `results/objective2/studies-2026-12/06-site-check/README.md` · `results/objective2/studies-2026-12/06-site-check/RESULTS.md`
- **Raw data:** `results/objective2/studies-2026-12/06-site-check/outputs/` · `results/objective2/studies-2026-12/06-site-check/second/outputs/` · `results/objective2/studies-2026-12/06-site-check/results/`

## Q14. Which site does Sr occupy?

- **Current conclusion (2026-12-26, DFT):** the Pb site. With Sr as the only dopant, more than 99.99 % of the dissolved Sr is there, in four hosts, with PBE and with three dispersion methods. Rule 1 ("keep") of the rules fixed beforehand is met. Interstitial Sr would have to be a further 1.25 to 1.83 eV lower,
  or Sr on the A site 1.14 to 1.62 eV lower, before the share dropped below 90 %.
- **Exception, added after the first reading:** interstitial Sr (+2) can balance two fixed acceptors (−1). With 0.1 % acceptors at least 95 % stays on Pb; with 1 % acceptors and 1 % Sr 50 to 80 % does once dispersion is included (98 to 100 % in PBE).
- **How much dissolves:** at the per-cent level by the rule, which uses PBE. Upper limit only: ternary phases such as CsSrI₃ are not included. With D3(BJ) and an error of 0.15 eV it can fall to 0.4 %.
- **Scope:** 400 K, equilibrium, PbI₂ chemical potential −0.2 to 0 eV. The cells of interstitial Sr are not relaxed in DFT (largest force 1 to 2 eV/Å); an interpolation between two DFT points is used in m02 and m12, and the m02 value in m16 and m26. Sr on the Cs site and the pair with an FA vacancy come from m02.
  Bulk SrI₂ stopped one step before its threshold (last step 0.03 meV). No surfaces, kinetics or vibrational entropy.
- **Authoritative:** `results/objective2/studies-2026-12/06-site-check/README.md` · `results/objective2/studies-2026-12/06-site-check/sr/RESULTS_SR.md`
- **Raw data:** `results/objective2/studies-2026-12/06-site-check/sr/outputs/` · `results/objective2/studies-2026-12/06-site-check/sr/second/outputs/`

## Q15. Does strain change the cost of an iodide vacancy?

- **Current conclusion (DFT, 2026-12-26): not settled** by the rules fixed beforehand. Change per vacancy for 1 % compression, without and with dispersion, in two hosts (m26, m02c): formed with an interstitial +40, +70 and +45, +73 meV; PbI₂ leaves +36, +41 and +61, +64; FAI leaves −12, 0 and +21, +31.
  Three of these values fail the curvature test (m26: PbI₂ in PBE, FAI in both).
- **What holds:** the first reaction costs more under compression in every case. The change never cancels the gain in the barrier (Q10); the smallest sum is +28 meV.
- **Scope:** equal strain in three directions, one site per defect, MACE-MP-0 geometries with DFT forces up to 0.6 eV/Å, no temperature. A film held only in its plane is not calculated. Which reaction sets the number of vacancies is not known.
- **Authoritative:** `results/objective2/studies-2026-12/10-defect-cost-vs-strain/README.md`
- **Raw data:** `results/objective2/studies-2026-12/10-defect-cost-vs-strain/outputs/`

## Q16. Can a little La or Y lower the number of iodide vacancies?

- **Current conclusion (2026-12-26): only a little. Verdict by the rules fixed beforehand: "depends on dispersion"** (PBE: not settled; with dispersion: drop; La and Y, both hosts).
- **Size:** at 0.1 % La the number falls 4.5 times at best when it starts at 4.9 × 10⁻⁵ per Pb and 1.3 times from 1.1 × 10⁻³, the two ends of the measured range of mobile ions. With dispersion, at the middle PbI₂ content, 1.1 to 1.6 and 1.0 times, because only 0.003 to 0.010 % dissolves.
- **[Caution of 27 December](#caution-of-27-december-2026):** how much La or Y dissolves was computed with atoms placed by a potential and may change. The limit of 4.5 times follows from charge balance and does not depend on it.
- **Why:** Pb vacancies take up nearly all the extra charge, so iodide vacancies fall only with the square root of the dose.
- **Correction:** the first reading took a LaI₃ or YI₃ cell as one formula unit; it holds two. `check_dft.py` now counts them from the outputs. No rule, threshold or energy changed.
- **Scope:** equilibrium at 400 K, dopant on the Pb site only, MACE-MP-0 geometries, D3 at fixed geometry. The LaI₃ relaxations ran out of time; single points at their last geometry are used. The model's own number of vacancies without dopant is far below measurement and is not used.
- **Authoritative:** `results/objective2/studies-2026-12/09-la-y-donors/README.md`
- **Raw data:** `results/objective2/studies-2026-12/09-la-y-donors/outputs/`

## Historical (retained, superseded, do not cite as current)

| area | where | why superseded |
|---|---|---|
| Original MACE tracer-bullet screen | `results/dopant_screen/`, `archive/objective1_early/REPORT_objective1.md`, `archive/objective1_early/STATUS.md` | fixed-path single-point method superseded by relaxed NEB + paired design |
| Early FA baseline | `results/fa_host/REPORT_fa_baseline.md` | pool superseded by pool_v3_harmonised |
| q=0 diagnostic chain (spin-SCF saga) | `archive/objective1_q0_diagnostics/` | resolved by Q0_RESOLVED.md — kept as the record of HOW it was resolved |
| Early plans/handoffs | `archive/` | superseded by NEXT_STEP_GUIDE.md |
| Literature survey | `literature_survey/` | background material, still valid as a survey |

## Independent sub-project

- **`xrd/`** — experimental XRD passivator screening. Separate evidence chain, separate
  README, no shared conclusions with Q1–Q4.

### QX (XRD sub-project). Do the P1–P5 passivators change the film? (Generations-0726 screen)

- **Current conclusion:** all six films (control + P1–P5) are the same pseudo-cubic perovskite
  phase; the apparent lattice/crystallite-size differences are instrumental artifacts (the ITO
  substrate line moves — built-in control). Composition dispositions: P5 shows ~10% PbI₂
  (≈3.8× control, VALID); P3 PbI₂ below detection; remaining films per the per-film
  VALID/PROVISIONAL/NOT COMPARABLE table. **No efficacy/stability claim** — XRD composition
  and artifact analysis only, one generation of films.
- **Scope:** six films on ITO, DX-27Mini, identical protocol (absolute-intensity comparison
  permitted); sample-height/displacement artifacts dominate peak-position differences.
- **Authoritative:** `xrd/PASSIVATOR_SCREEN.md` (English) / `xrd/PASSIVATOR_SCREEN_CN.md`
- **Raw data:** `xrd/data/` (.txt + .mdi, byte-verified pairs), `xrd/results/summary_metrics.csv`,
  analysis code `xrd/analysis/`
- **Next:** nothing open — single-generation screen, complete as measured.
