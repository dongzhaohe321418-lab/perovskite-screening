# DFT check: iodide barrier against lattice strain. Reading rules

Fixed on 2026-12-25 before any DFT run of a strained hop. The learned-potential (ORB) result was already known. This is not a formal pre-registration.

**Question.** ORB says that 1 % compression raises the barrier (KRA) of four vacancy hops by 39.6, 42.2, 36.7 and 40.0 meV (mean 39.6), and that 1 % stretch lowers it by 45.5, 44.5, 50.7 and 48.1 meV (mean 47.2). Does PBE agree?

**Cells.** Hops m00p0, m01p0, m02p0, m02p1; strain -1 % and +1 %, equal in all three directions; start, saddle, end: 24 single points. The 12 unstrained cells are `s8_<hop>_host_{ini,ts,fin}` of barriers-bi-na/partA, which run anyway. Geometry: ORB, 0.002 eV/A, true first-order saddles, unchanged from design-plan/strain-orb/true-saddles. DFT settings: those of part A, charge +1.

**Quantities.** KRA = E(saddle) - [E(start) + E(end)]/2. C = KRA(-1 %) - KRA(0); T = KRA(+1 %) - KRA(0); slope = [KRA(-1 %) - KRA(+1 %)]/2 per 1 %.
Fixed-volume energies are compared only inside one cell, so the change of the plane-wave basis with volume and the image-charge term cancel in KRA to first order.

**Reading.**
1. Confirmed: mean C at least 25 meV and C positive in all four hops.
2. Rejected: mean C below 10 meV, or C negative in two or more hops.
3. Otherwise: undecided; strain is kept only as a secondary lever.
4. ORB is trusted for later strain and Cs-share barriers only if its mean C and mean T each lie within 25 meV of DFT.
5. If one of the three points of a hop fails, that hop is left out of the means and named; no replacement.

**Checks.** SCF converged; largest and rms DFT force on the moving atoms at each point, compared with part A; the size of the energy error that these forces allow is reported beside C.

**Flags known in advance.** m02p0 at -1 %: one FA at the saddle turned 19 degrees against the unstrained saddle, and the hop mode has only 59 % iodide weight. m01p0 at +1 %: one FA at the start turned 12 degrees. Both stay in. The means are also given without them.

**Cost.** 24 cells x 6.2 min = 2.5 node-hours, own cap 3.0.

**Limits.** Equal strain in three directions, four hops, three FA arrangements, no temperature. A film strained only in its plane will change less.
