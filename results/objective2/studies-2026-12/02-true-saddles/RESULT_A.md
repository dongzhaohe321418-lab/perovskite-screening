# Part A, Sr check at true saddles: DFT result (26 December 2026)

39 of 39 points converged, 4.09 node-hours. Rules fixed before any run: `../PRESPEC.md` (A1 to A3). Full output: `analysis_partA.txt`. PBE single points at geometries of the ORB potential, charge +1.

## Dopant-free hops (meV)

| hop | KRA, archived top | KRA, true saddle | true saddle minus archived top (A1) | KRA, connected end points |
|---|---|---|---|---|
| m00p0 | 414 | 225 | -195 | 225 |
| m01p0 | 234 | 177 | -75 | same end points |
| m02p0 | 269 | 250 | -21 | same end points |
| m02p1 | 325 | 293 | -40 | 290 |

A1: negative in all four hops, so the archived tops were too high and the absolute barriers are replaced by these.

## Shift of KRA by Sr (meV)

| position | m00p0 | m01p0 | m02p0 | m02p1 | mean [95 %], n = 4 hops | three hosts, m02 averaged |
|---|---|---|---|---|---|---|
| S2, about 7 A | -8.5 | +8.0 | -4.6 | +5.1 | 0.0 [-12.4, +12.4] | -0.1 [-20.6, +20.4] |
| F, about 10 A | +13.2 | +9.7 | +0.4 | +6.3 | +7.4 [-1.2, +16.1] | +8.8 [-3.6, +21.1] |

A2: both positions read "no shift that matters" (interval inside 25.85 meV, k_BT at 300 K). The largest shift is +13.2 meV, so "no tested shift above 7 meV" is replaced by "no tested shift above 14 meV". The Sr conclusion does not change.

One-way barriers move more, up to +24 meV (m01p0, F, start to end), because Sr also changes the energy difference between the end points there by 28 meV.

A3 (rule 4): the energy still to be gained, estimated from the DFT forces, changes the shifts by at most 1.5 meV.

ORB against DFT: shifts agree within 1.3 meV at F and within 8 meV at S2. The absolute KRA of ORB is 17 to 44 meV too high.

## Limits

Two of the four hops share a host. No FA turned by more than 6 degrees between Sr and Sr-free cells. The saddles are those of ORB; DFT curvatures were not computed. 0 K, PBE without spin-orbit coupling or dispersion.
