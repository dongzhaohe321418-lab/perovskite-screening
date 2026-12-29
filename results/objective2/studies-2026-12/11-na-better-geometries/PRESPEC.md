# Rules, fixed 27 December 2026 before any run

48 single points: Na and Na pairs in hosts m02, m26, m12, m16. Settings are those of the earlier cells (PBE, 50/400 Ry, same k-point, smearing and pseudopotentials); only the positions changed.

1. A cell counts only if it converged and its energy is below the old one. If not, the old geometry is kept for the whole host.
2. E_1 (first shell minus far, one Na) and E_2 (pair relative to two far Na) are recomputed per host with V127u as the vacancy reference. The threshold and the trapping factor of the site model are recomputed from them.
3. If the four-host E_1 changes by at most 33 meV (25 %) and E_2 by at most 25 % in m02, m12 and m16, the threshold figure stays, with the new numbers. Otherwise the figure and the threshold claims are rewritten with the new numbers, or removed if the trapping factor is below 10 in two or more hosts.
4. "Na attracts the vacancy" stays if E_1 is below -25.7 meV in the mean and negative in at least three hosts.
5. The new forces show how much is left. If the harmonic remainder on Pb and I still differs between near and far by more than 30 meV, a second round of the same size is needed.

*(Copy of the reading rules. Practical notes on the machine and the queue are left out. "The threshold figure" is Figure 3 in `defect-transport-2026-12/figures-2026-12-25/`.)*
