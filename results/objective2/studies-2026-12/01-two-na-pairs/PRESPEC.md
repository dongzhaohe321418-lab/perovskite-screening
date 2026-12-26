# Two Na beside one iodide vacancy, in three more hosts: reading rules

Fixed on 2026-12-25, before any DFT run of these cells. The DFT values of host m02 (batches 4 and 6) and the single-Na values of m12, m16 and m26 (batch 8) were already known, so m02 generated the hypothesis and only m12, m16 and m26 test it. This is not a formal pre-registration.

## Question

The compensation claim of Figure 3 uses E_2, the energy of a vacancy between two Na, from one host (m02). Does it hold in other hosts?

## Cells

Hosts m12, m16, m26. Vacancy at I127, substituents on Pb124 and Pb136. For each host:

- V127u: vacancy alone, relaxed in the union of the regions B124 and B136 (+1)
- X2: both sites substituted, no vacancy (Na -2, Sr 0, Bi +2)
- X2 + V127 (Na -1, Sr +1, Bi +3)

Protocol of tranche 3: MACE-MP-0 medium, free union region, 0.01 eV/A; then one PBE single point, 50/400 Ry, the settings of the archived host input. Host and single-substituent energies come from the archive.

## Quantities, per host

- E_b(2) = E[X2+V] - E[X2] - E[V127u] + E[host]
- excess = E_b(2) - E_b(124) - E_b(136), singles with their site-matched vacancy cells
- E_2 = E_b(2) - 2 x mean far-site E_b of the same element
- E_add = E[Na2+V] + E[host] - E[Na_i+V] - E[Na_j], mean of (i,j) = (124,136) and (136,124): a second Na joining a Na-vacancy pair

## Rules

1. **Replication.** The Na excess is called replicated if it is negative in all three new hosts. Report each value, and the mean with a 95 % t interval over the three new hosts, and over all four hosts separately.
2. **Figure 3 thresholds.** In the site model with random Na, the thresholds lie within 10 % of their deep-trap limit if E_2 is below -380 meV (all four combinations of 1 or 5 % Na and native content 1e-5 or 5e-5).
   - E_2 below -380 meV in all new hosts: the thresholds do not depend on which host supplies E_2.
   - Any new host above -380 meV: the thresholds are given as a range over hosts.
   - Any new host at or above twice its own single-Na value: the statement that a pair traps more strongly than two single Na is withdrawn.
3. **Na arrangement.** If E_add is below -200 meV in all new hosts, the paper must give the thresholds for ordered Na (equilibrated at 300 K and at 400 K) beside the random ones, because the arrangement of Na then changes them. Between -100 and -200 meV in any host: state as host-dependent. Above -100 meV in any host: no statement on ordering.
4. **Control.** Sr should be close to additive (m02: +7 meV). If the Sr excess exceeds 50 meV in magnitude in a host, the Na excess of that host is reported with this warning, because the protocol then produces an excess without a charge.
5. **Bi** is reported without a rule (m02: -148 meV).

## Validity and stopping

- A cell counts only if the SCF converged, JOB DONE is printed, and the electron count is the expected even number.
- Geometry: unmatched FA turn below 10 degrees in every quartet; vacant site not refilled.
- One attempt per cell; one rerun with mixing_beta halved if the SCF fails. A second failure is reported, not replaced.
- All cells are reported, whatever the result.

## What this test cannot show

Fixed MACE geometry (no DFT relaxation of the pair), one iodide site per host, and finite-size terms beyond point charges remain untested.

## Amendment, 2026-12-25, still before any DFT run

Rule 3 first said that the random-Na thresholds are lower limits with respect to ordering. The site model shows that this is not always so: with E_add = -250 meV, Na equilibrated at 400 K gives 2.7 % against 3.3 % for random Na (1 % Na, native content 1e-5), because Na-Na repulsion removes some pair sites. The energy limits of the rule are unchanged; only the required statement was corrected.

## Amendment 2, 2026-12-25, still before any DFT run

- Also report, without a rule, E_dd = E[Na2] + E[host] - E[Na_124] - E[Na_136], the Na-Na repulsion (m02: +78 meV).
- Thresholds for rules 2 and 3 are computed with `paper-figures/na_threshold_model.py`, which allows clusters of any size. At 300 K that model predicts growing Na-vacancy clusters, so the ordered case is given at 400 K and 500 K only. The 2.7 % in the first amendment came from an earlier, simpler model; the later model gives 3.1 % for the same energies.
