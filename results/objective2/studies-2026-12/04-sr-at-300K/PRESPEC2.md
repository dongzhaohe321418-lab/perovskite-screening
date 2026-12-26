# Second round, 8 hosts: rules fixed before the new runs (2026-12-26, 04:15Z)

**Why.** Round 1 gave +109 meV, 95 % 57 to 162, against a line of 52. The result is known, so this round fixes its size now and is reported whichever way
it goes. No further extension will be made on the basis of the result.

**What limits round 1.** (a) Only 4 hosts. (b) The second-order formula subtracts var(G)/2kT, and a variance from 2.7 ps is noisy (tens of meV per site),
while the mean gaps are steady (near minus far 139 to 154 meV in the 4 hosts).

**Runs.** Same model, settings and warm-up (0.8 ps dropped); velocities are drawn at 600 K from rest at the start, which replaces the redraw of amendment 1.
- Vacancy cell, 3.5 ps: the other 4 archived hosts, m06, m22, m23, m32. Total 8 hosts.
- Sr in place, 2 ps: site 124 (near) and 76 (far) in the 6 hosts that lack them (m02 and m16 exist).

**Primary estimate (per host).** D = [mean G near - mean G far, all sites, vacancy run] - [L(124) - L(76)], with
L(s) = half of (mean G at s in the vacancy run - mean G at s in the Sr run). L is the relaxation after the swap. This is the two-ended linear-response
free energy; it needs means only. Then the mean over 8 hosts with a 95 % t interval (7 degrees of freedom).
**Reading.** Unchanged: *survives* if the lower limit is above 52 meV; *weakened* if it is between 0 and 52; *lost* if the interval includes 0 with a mean
below 52; otherwise *undecided*.

**Secondary, reported whatever they show.**
1. The same estimate in the 4 new hosts alone (independent of round 1; 3 degrees of freedom).
2. Bennett for the pair 124/76 in 8 hosts; the round-1 second-order formula in 8 hosts.
3. Halves of the vacancy runs. 4. Every single host, including m06, whose static value was disturbed by one FA cation.
5. Against 0 K: paired difference with the archived ORB Y_h(Sr) per host. "Heat weakens it" is said only if that 95 % interval excludes 0.
   (Y_h also removes the site energies without a vacancy; D does not. This adds scatter between hosts, not a known bias.)
**Time step.** One vacancy run (m12) continued with 1.5 fs. If the 280 to 294 K readings are an artefact, light atoms read colder than I and Pb at 3 fs
and the gap shrinks about fourfold at 1.5 fs.
**Exclusion.** Only a run that breaks (vacancy hop out of site, I2, lost cation) may be left out, and then it is shown with and without.

**Addendum on temperature (26 Dec, about 11:00Z, after the energies were read; it cannot change them).** The 1.5 fs run is too short and starts from
one state (H 264 K, about 15 to 20 K uncertain), so it does not separate the two explanations. Sharper test: for BAOAB in a harmonic well the velocity at a full step reads low by (w dt)^2/4 while
the velocity in the middle of the step is exact. The final states of all 16 vacancy and Sr runs (one per file with stored species temperatures) are
continued 40 steps at 3 fs and both are read. *Artefact* if the mid-step light-atom temperature is 300 +- 12 K while the full step reads at least 10 K lower.
*Real* (the FA cations are cold) if the mid-step value is also low.
