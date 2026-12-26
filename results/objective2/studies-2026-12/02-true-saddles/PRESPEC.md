# Vacancy barriers near a charged dopant: reading rules

Fixed on 2026-12-25, before any DFT run of these cells and before any barrier with Bi or Na had been computed with any method. This is not a formal pre-registration.

**Already known when this was written.** Sr barrier shifts on the same four hops (DFT single points); the DFT binding of Na, Sr and Bi to the vacancy in four hosts; the forces of the ORB potential against DFT in 55 archived cells with Na, Sr and Bi.

Bi is used here as a **test of charge**, not as a proposed ingredient: Bi is known to bring a deep trap.

## Question

Does a charged dopant (Bi on Pb, +1) change the hop barrier of V_I(+) beyond its first shell? And what does it do to the hops by which a vacancy enters or leaves that shell?

## Hops and positions

The four hops of the Sr study: m00p0, m01p0, m02p0, m02p1 (three hosts). One Pb per cell is replaced.

| position | where the dopant is | distance to the two iodide sites |
|---|---|---|
| S2 | nearest Pb outside both first shells | about 7 and 7.5 A |
| F | farthest Pb | about 10 A |
| Ei, Ej | the outer Pb of one of the two iodide sites: the vacancy leaves or enters the dopant's first shell | about 3.3 and 7.3 A |

Ei and Ej were never tested before. The earlier position N (Pb shared by both sites) is left out: it only concerns hops inside the first shell.

## Protocol

- Geometry: ORB v3 (mpa), fixed cell. Mobile atoms: those of the Sr study plus the first-shell iodides of Ei and Ej, the same for all cells of a hop.
- End points **and saddles** are converged to 0.002 eV/A. The saddle is a true first-order saddle (one negative curvature), not the climbing image of a band stopped at 0.03 eV/A. All dopant cells start from the converged host cells.
- DFT: PBE, 50/400 Ry, settings of the Sr study; charge +1 (host, Sr), +2 (Bi). Three points per hop and cell: start, saddle, end.
- The host is recomputed for every hop, because the mobile set and the saddle differ from the Sr study.

## Quantities

- KRA = E(saddle) - [E(start) + E(end)]/2; dKRA = KRA(dopant) - KRA(host).
- dE = shift of E(end) - E(start) against the host.
- For Ei and Ej, "in" is the end with the vacancy beside the dopant, "out" the other. D = [E(in) - E(out)] against the host. Leaving barrier shift = dKRA - D/2; entering barrier shift = dKRA + D/2.
- r = dKRA / (|D|/2). The lattice model assumes r = +1 (the saddle follows the higher end). r = 0 means that the saddle follows the mean of the two ends.

## Rules

1. **Beyond the first shell (main question).** For S2 and F separately: mean dKRA of the four hops with a 95 % t interval.
   - *Shift*: the interval excludes 0 and the mean exceeds 26 meV in size (k_BT at 300 K).
   - *No shift that matters*: the interval lies within -26 to +26 meV.
   - Otherwise *undecided*; the interval is reported.
   Forward and reverse barriers of single hops are reported too, since a charge can tilt a hop without changing its mean barrier. A tilt is an energy difference between two sites and is not called a barrier effect.
2. **Charge against size.** Sr at Ei and Ej is the neutral control. Charge effect = Bi minus Sr for dKRA and for D, averaged over Ei and Ej within each hop, then over the four hops (n = 4, not 8).
3. **Entering and leaving.** r is given for each hop with |D| above 50 meV. If the mean of r over hops differs from +1 by more than its 95 % interval, the saddle rule of the lattice model is wrong for this dopant and the transport numbers are recomputed with the measured value.
4. **Is a potential's geometry good enough for a charged dopant?** For each DFT point, the energy still to be gained by relaxation is estimated as -F.H^-1.F/2, with the DFT forces F on the mobile atoms and the ORB Hessian H at that point (at the saddle, H has its one negative mode).
   - If the resulting change of dKRA is below 10 meV in the mean and below 26 meV in every hop, the single points stand.
   - Otherwise dKRA is called geometry-limited and one hop is refined with DFT (a separate, capped request).
   - Calibration: the same estimate for the archived m00p0 host and S2 bands, whose DFT bands were converged, is reported beside it.
5. **Finite size.** All cells of one barrier have the same charge, so the constant image term cancels. The part that depends on the distance between dopant and vacancy is estimated with point charges and reported; it is not added.

## Prediction from charge alone (written before any Bi saddle was found)

Point charges with the DFT cell shape: dKRA at S2 is -30, +13, -3 and -30 meV for m00p0, m01p0, m02p0 and m02p1 if only electrons screen (dielectric constant 6), and four times smaller if the ions screen too (constant 25). At F it is +2 to +6 meV. So a pure charge effect on barriers beyond the first shell should stay below about 30 meV, and its sign should depend on the direction of the hop. A larger shift would mean that something other than charge acts.

## Validity

- A cell counts only with SCF converged, JOB DONE and an even electron count. One rerun with mixing_beta halved.
- Saddle: exactly one negative curvature among the lowest modes, carried mainly by the hopping iodide.
- FA cations: a cell whose FA differs by more than 10 degrees from the matching host cell is flagged, and the result is given with and without it. For Ei and Ej, a turn of an FA next to the dopant is reported as a response to the dopant.
- Every cell is reported.

## What this cannot show

- One dopant per 20 Pb is 5 %, and F is only about 10 A away.
- 0 K barriers, no FA rotation in time, PBE without spin-orbit coupling or dispersion.
- The potential does not know the charge. Its force error is larger in cells with a higher charge (0.035 eV/A at +2, 0.026 at +1), which is why rule 4 exists.
- Vacancies only. Iodide interstitials, which may carry much of the current, are not covered.

## Na

Built only for the site that the check "Which site does Na occupy" supports. Rules 1 to 5 apply unchanged, with charge 0 for Na on Pb plus the vacancy. The PRESPEC is amended before any Na run if Na turns out to be interstitial.

## Amendment 1, 2026-12-25 16:10 UTC, before any DFT run of this set

**Why.** The climbing images of the Sr study are not saddles: with the ORB potential the four dopant-free ones have 7 to 15 further downhill directions, mostly FA rotations. At true saddles the ORB barriers (KRA) are 242, 221, 289 and 325 meV instead of 438, 277, 324 and 361. The paper's Sr claim rests on the old tops.

**Seen when this was written.** ORB barriers of the dopant-free hops, of Bi at S2 (four hops) and of Bi at F (three hops). No DFT value of this set and no Sr value at a true saddle.

**Part A, run first: Sr check (36 points).** Host, Sr at S2 and Sr at F, four hops, start, saddle and end. Same protocol.

- A1. *Tops.* E_DFT(true saddle) minus E_DFT(archived climbing image) of the host, per hop (same atoms, charge and cell, so directly comparable). If it is negative in all four hops, DFT confirms that the archived tops were too high, and the absolute barriers in the paper are replaced by the new ones. If it is positive in a hop, the archived value stands there and the potential is said to mislead about that FA turn.
- A2. *Sr shifts.* Rule 1 applied to dKRA at S2 and at F. The sentence "no tested position of Sr shifts a barrier by more than 7 meV" is replaced by the largest shift found here, whatever it is. If a mean shift passes the 26 meV limit, the Sr conclusion of the paper is changed.
- A3. Rule 4 (energy still to be gained, from the DFT forces) is applied to every point.

**Part B: Bi (48 points).** S2 and F first, then Ei and Ej. **Part C: Sr at Ei and Ej (24 points)**, the neutral control of rule 2.

**End points.** They are the lowest known minima, not the minima reached by going down from the saddle. Where an FA has turned, KRA is the saddle energy above the lowest minima and assumes that the FA can turn between hops. The connected minima are found with the potential and reported beside it.

## Amendment 2, 2026-12-25 17:05 UTC, before any DFT run of this set

- **Seen since amendment 1:** all ORB values of part A (dKRA of Sr: S2 -2, 0, -1, +6; F +14, +11, +2, +5 meV) and of Bi at S2, F and part of Ei/Ej.
- Going down from the four host saddles gives the end points used here in m01p0 and m02p0. In m00p0 it gives a start 30 meV lower and an end 23 meV higher (FA turned), in m02p1 a start 24 meV higher. These three end points are added to part A (39 points). KRA with connected end points is reported for the host beside the main value; dKRA uses the matched end points as planned.
- **Dopant match.** If the off-centre displacement of the dopant differs by more than 0.10 A between the three points of a hop, the deviating point is restarted with the dopant and its six iodides displaced as in the others, and replaced if that is lower by more than 1 meV.

## Amendment 3, 2026-12-25 18:20 UTC, before any DFT value of this set was read

- **Seen since amendment 2:** all ORB values of Bi and Sr at S2, F, Ei and Ej.
- **Matched dopant-free points.** Where an FA of a dopant cell differs by more than 10 degrees from the host cell, the dopant was turned back to Pb and the cell relaxed. If the host then stays in the other orientation, that point is added to the DFT set and is the reference for this dopant and point. This is the main value of dKRA; the value against the common host point is reported beside it. With ORB the difference is up to 31 meV in a single point. 11 such points for Bi, 1 for Sr. (This includes FA next to the dopant.)
- The dopant match rule of amendment 2 was applied to the two hops over the limit, Bi at F (start) and Bi at S2 (start) in m01p0: both trials returned to the kept state (-0.1 and 0.0 meV). Nothing was replaced.
- **ORB values, for comparison with DFT** (matched, meV; m00p0, m01p0, m02p0, m02p1): Bi S2 +26, -7, +8, +25; Bi F -34, +54, +10, +21; Bi Ei +111, +82, +76, +65; Bi Ej +107, +60, +47, +99; Sr Ei +71, +62, +71, +30; Sr Ej +19, +42, +42, +41. The potential does not know the charge, so these are expectations, not results.
- **Order:** B1 = Bi at S2 and F (27 points), the main question. B2 = Bi at Ei and Ej (32 points). C = Sr at Ei and Ej (25 points).
