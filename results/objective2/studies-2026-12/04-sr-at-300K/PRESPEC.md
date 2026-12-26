# Sr and the iodide vacancy at 300 K: rules fixed before the runs (2026-12-25, about 14:35Z)

**Question.** Does Sr on the Pb site still repel the iodide vacancy at 300 K?

**Model gate (done before this file was written).** ORB v3 conservative-inf (omat).
- Archived fixed geometries: Sr first-shell error 7.4 meV RMSE (benchmark of 27 Nov).
- Archived m30 DFT-relaxed cells, new here: near 127 (DFT 132), near minus far 95 (DFT 116) meV; force error 26-35 meV/A.
- Archived hop saddles, new here: Sr shifts of 12 paths within 9 meV of DFT.
- The faster conservative-20 model fails (near minus far 52 against 116 on the DFT-relaxed cells) and is not used.
- Not covered: no DFT exists for 300 K frames. Any result is an ORB result until such frames are checked.

**Dynamics.** Hosts m02, m12, m16, m26; vacancy at the archived site; start from the archived s2_*_VB124 cells; all atoms free; fixed cell;
300 K, BAOAB Langevin, friction 2/ps, step 3 fs, H mass 4 amu (masses do not change equilibrium averages of a classical system).

**Stage 1.** All-Pb vacancy cell, 3.5 ps per host, first 0.5 ps dropped. Every 99 fs the energy change G of replacing one Pb by Sr is
computed for every Pb site. The free energy of the swap at a site is <G> - var(G)/2kT (second order); the exponential average is reported beside it.
Repulsion = mean over the two Pb next to the vacancy minus mean over all other Pb, per host, then the mean over hosts.
**Stage 2.** Sr already in place, hosts m02 and m16, one near site and one far site each, 2 ps, first 0.5 ps dropped; the reverse swap,
combined with stage 1 by the Bennett method. This tests the one-sided estimate.

**Reading (mean over the 4 hosts, 95 % t interval over hosts, 3 degrees of freedom).**
- *Survives*: lower limit above 52 meV (2 kT; near sites at least 7 times less occupied).
- *Weakened*: lower limit between 0 and 52 meV.
- *Lost*: interval includes 0 with a mean below 52 meV. Otherwise *undecided*.
- Comparison with 0 K: the archived ORB Y_h(Sr) of the same hosts, 160.9, 118.7, 122.6, 166.4 (mean 142.2) meV.

**Checks.** Mean temperature 300 +- 10 K; first and second half of stage 1 agree within 40 meV; stage 1 and stage 2 agree within 30 meV,
otherwise the Bennett value is the one quoted; if the vacancy hops, frames after the hop are read with the new neighbours; the gaps of about 8 frames per host are repeated with the
independently trained ORB mpa model. Runs that break (I2 or lost bonds) are reported, not dropped silently.
How far the FA cations turn during the runs is reported: if they hardly turn, the result covers vibration but not full FA rotation.

**Amendment 1 (15:00Z, during the warm-up, before any near-far value was read).** Starting from rest, the thermostat was heating too slowly
(200 K at 0.3 ps). At 0.2-0.3 ps the velocities were redrawn once so that kinetic plus stored potential energy corresponds to 300 K.
The dropped warm-up is 0.8 ps instead of 0.5 ps, in both stages. Stage 2 starts from the thermalised end frame of stage 1 with one Pb changed to Sr.
