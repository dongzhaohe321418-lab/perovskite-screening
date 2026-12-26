# B1, Bi beyond its first shell: DFT result (26 December 2026)

27 of 27 points converged. Rules fixed before any run: `PRESPEC.md`. Full output: `analysis_B1.txt`. PBE single points at ORB geometries, charge +2 (Bi) and +1 (host).

## Shift of KRA by Bi (meV), against the matched dopant-free cell

| position | m00p0 | m01p0 | m02p0 | m02p1 | mean [95 %], n = 4 hops | three hosts, m02 averaged | rule 1 |
|---|---|---|---|---|---|---|---|
| S2, about 7 A | +17.0 | -6.7 | -3.5 | +20.8 | +6.9 [-15.4, +29.2] | +6.3 [-23.5, +36.2] | undecided |
| F, about 10 A | -46.8 | +49.4 | +3.0 | +15.0 | +5.1 [-58.2, +68.5] | +3.8 [-116, +124] | undecided |

Against the common host point, S2 is +30.0, -12.7, -3.5, +20.8; F is unchanged. Largest one-way change: +99 meV (m01p0, F, start to end), mostly a tilt: the two end points shift against each other by 99 meV.

- **No mean shift is shown, and none is excluded.** The two single-hop shifts of about 50 meV at F have opposite signs.
- **Rule 4 passes.** Estimated relaxation changes the shifts by 0.9 meV on average (Sr and Bi), 2.6 at most. The Hessian is the host's, so this is an estimate.

## Is it the charge? (partly after the fact)

- The point-charge prediction, written before the runs, was -30, +13, -3, -30 at S2 and +2 to +6 at F. Three of four signs at S2 are wrong, and F is up to ten times larger than predicted. The long-range field does not explain the shifts.
- The ORB potential has no charge input and gave +26, -7, +8, +25 at S2 and -34, +54, +10, +21 at F before the DFT ran. It is within 13 meV of DFT in all eight hops and has every sign right except m02p0 S2 (-3.5 against +8.4).
- Post hoc, ORB only (`scripts/dec.py`): with Bi put into the frozen dopant-free geometries the F shifts are already -46, +42, +8, +15. So most of the scatter is there before anything relaxes around Bi: the hop slightly changes the Pb site 10 A away, and Bi responds to that. No simple measure of the site (bond lengths, off-centre shift, FA distance; `scripts/dec2.py`) explains it, |r| at most 0.47. The mechanism is not established.

## What follows

- A barrier shift read from one hop can be off by about 50 meV with a dopant 10 A away. Dopant effects on barriers need several hops.
- To settle Bi at F within k_BT, about 12 hops would be needed at this scatter (SD 40 meV).

## Limits

Two of four hops share a host. The scatter is for this cell size (one Bi per 20 Pb) and 0 K geometries. Bi is a test of charge, not a proposed ingredient. Saddles are those of ORB.

## Prepared inputs that were not run

- The other Bi points (hops into and out of Bi's first shell) and the same hops for Sr (`dft-inputs/partB`, `partC`) have not been run and are not scheduled. No current conclusion needs them.
- So "entering the first shell costs more, leaving is nearly unchanged" is a result of the ORB potential only and must not be stated as DFT.
