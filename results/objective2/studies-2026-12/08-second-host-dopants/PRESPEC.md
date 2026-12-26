# Nine more dopants in a second host: reading rules

Fixed on 2026-12-25, 14:22 UTC, before any DFT run of these cells and before any potential energy or geometry of them was looked at. Known beforehand: all DFT values in host m02, and the Na, Sr and Bi values in m12, m16 and m26. This is not a formal pre-registration.

## Question

In host m02, twelve substituents on the Pb site follow a pattern: acceptors attract the iodide vacancy, donors repel it, neutral ions go either way, and larger closed-shell ions of one charge are more repulsive. Only Na, Sr and Bi were tested in other hosts. Does the pattern hold for the other nine in a second host?

## Host: m26

m26 is the hardest available test. It is the host, of the three that already have Na, Sr and Bi, that differs most from m02 (root-mean-square difference over Na, Sr and Bi: m16 23, m12 27, m26 46 meV). All four hosts have the same composition and lattice vectors; only the arrangement of Cs and the FA orientations differ.

Consequence: agreement in m26 is strong support. Disagreement shows that the pattern is not general, but not how often it fails, because m26 was chosen as the extreme host.

## Cells

K, Tl, Ag (charge -1), Ca, Ba, Sn (0), Y, Sb, La (+1). Each on Pb124 and Pb136 (first shell of the vacancy at I127) and on Pb76 and Pb172 (far), without and with the vacancy: 72 cells. In and Zn are left out: In failed the force test below in m02, and Zn left the octahedron in all its cells.

Protocol of the m02 set: MACE-MP-0 medium geometry, archived free region of the site, 0.01 eV/A, then one PBE single point (50/400 Ry, settings of the archived m26 host input). The host and vacancy energies come from the archive.

## Quantity

- E_b(site) = E[dopant + V] - E[dopant] - E[V, same region] + E[host]
- A = mean E_b(Pb124, Pb136) - mean E_b(Pb76, Pb172), in meV. Negative means the dopant attracts the vacancy.

| | K | Tl | Ag | Ca | Ba | Sn | Y | Sb | La | Na | Sr | Bi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A in m02 | -106.7 | -147.5 | -292.9 (one near site) | +52.0 | +194.8 | -57.0 | +269.9 | +145.5 | +444.3 | -138.1 | +155.0 | +233.3 |
| A in m26 | ? | ? | ? | ? | ? | ? | ? | ? | ? | -101.5 | +166.5 | +162.9 |

**Resolution: 30 meV.** The spread of A between hosts is 21 (Na), 27 (Sr) and 32 meV (Bi), pooled 27 meV. A value or a gap smaller than 30 meV is called unresolved.

## Geometry gates, applied before DFT

1. Relaxation converged; vacant site not refilled (no I within 1.2 A).
2. Dopant within 1.0 A of the Pb site in both cells of the quartet. Otherwise the quartet is "off-centre".
3. No unmatched FA turn of 10 degrees or more within 6 A of the dopant or the vacancy. Otherwise one repair with the potential: the dopant-only cell is restarted from the relaxed dopant + vacancy cell with I127 put back, and the dopant + vacancy cell from the relaxed dopant-only cell with I127 removed. Of the combinations with an unmatched turn below 10 degrees, the one with the lowest sum of the two potential energies is used. If none exists, the quartet is "unmatched".

An off-centre or unmatched quartet is still reported if it is run, but does not enter the rules. An element needs at least one near and one far quartet that pass; with fewer it is not tested. Cells of failing quartets go to the end of the run order.

## Gate after DFT

4. SCF converged, JOB DONE, expected even electron count.
5. Root-mean-square DFT force on the six iodides around the dopant (dopant-only cells) at most 0.25 eV/A at every site used. In m02 the elements that were kept had 0.06 to 0.21, and In had 0.33. An element above the limit is reported but does not enter the rules. For In this limit was set after its value was seen; here it is set before.

## Rules

1. **Signs.** For each element that passes: "holds" if A has the m02 sign and is at least 30 meV in magnitude; "unresolved" if below 30 meV; "changed" if it has the opposite sign and is at least 30 meV.
   - Charged elements (K, Tl, Ag, Y, Sb, La): if none is changed and at most one is unresolved, the paper may say that acceptors attract and donors repel in two hosts. If any is changed, the statement that charge fixes the sign is withdrawn, and that element is named.
   - Neutral elements (Ca, Ba, Sn): each is stated on its own. "Neutral substituents go either way" needs Sn negative and Ba positive, both resolved.
2. **Size of the effect.** Root-mean-square difference between m26 and m02 over the passing elements, without Ag. Up to 60 meV: m02 values may be quoted as typical, with this spread. Above 60 meV: only signs and orders are quoted, not values. (Na, Sr and Bi give 46 meV.)
3. **Ion size.** Four comparisons between closed-shell ions of one charge: Ca < Sr, Sr < Ba, Y < La, Na < K. The size trend is kept if none is reversed by 30 meV or more and at least three are resolved in the stated order. Otherwise it is described as a finding of m02 only.
4. **Reported without a rule:** the two near sites and the two far sites separately, and the fitted charge step. No new descriptor model is fitted and claimed as predictive: the earlier ones failed their blind test.

One attempt per cell; one rerun with mixing_beta halved if the SCF fails; a second failure is reported. All values are reported, whatever the result.

## Which dopants rest on an untested site assumption

**All nine.** This project has never compared the Pb site with other sites for any dopant. A describes a dopant that is on the Pb site; it does not say that the dopant goes there. What published work says:

| Dopant | Evidence on the site | Assumption |
|---|---|---|
| Sn | Closest to Pb in size and electronegativity; forms APb(1-x)Sn(x)I3 solid solutions [1] | Well supported |
| Sb | Predicted to be suitable for the Pb site, as is Bi [1] | Plausible |
| La | Size fits, but [1] expects no substitution; a DFT study treats La on Pb as a stable defect in FAPbI3 [2] | Disputed |
| Ca | Size fits, but [1] expects surface species, not bulk doping | Disputed |
| Y | No source found that compares sites | Unknown |
| Ba | NMR on a CsPbBr3 model shows negligible Ba on Pb; Ba-rich phases separate in CsPbI2Br [3] | Evidence against |
| K | Too small for the A site and does not fit the Pb site [1]; interstitial K is discussed for small alkali ions [4] | Evidence against |
| Tl | Same verdict as K: no appropriate site [1] | Evidence against |
| Ag | DFT in MAPbI3 puts Ag between the lattice sites, by less than 0.4 eV [5]; [1] finds the Pb site possible | Evidence against |

The charge of the defect depends on the site. An interstitial K, Tl or Ag is a donor (or neutral), not an acceptor, so its effect on the vacancy may have the opposite sign, as our own interstitial Na does. For the chemistry question (what charge and size do on one site) the assumption is harmless. For any advice on doping with K, Tl, Ag or Ba it is not.

Sources, read as automatic summaries and not in full: [1] arXiv 2106.00447; [2] doi 10.1038/s41467-024-46044-x; [3] PMC6794321 (Nat. Commun. 2019); [4] Cao 2018, doi 10.1002/adma.201707350 (as reported in the project audit); [5] PMC12713506.

## What this test cannot show

Fixed geometry from a potential that does not know the charge of a cell; one vacancy site per host; two hosts out of many arrangements; static structures at 0 K; and nothing about solubility, stability or device behaviour.

## Amendment, 2026-12-25, 19:37 UTC, still before any DFT run: outcome of the geometry gates

The rules are unchanged. This records what gates 1 to 3 gave, and two consequences. The potential-level energies have been seen by now.

- **Passed:** all four quartets of K, Tl, Ca, Ba, Sn and Sb; Pb136, Pb76 and Pb172 of Y and La.
- **Unmatched:** Pb124 of Y (10.9 degrees) and of La (12.5 degrees). Both repairs were run and none of the combinations fell below 10 degrees. Y and La are therefore read with Pb136 as the only near site. Their m02 values on the same three sites are +262.3 (Y) and +432.1 meV (La); these are the ones to compare with. The dopant-only restarts are 28 (La) and 25 meV (Y) lower in the potential, with a larger FA turn (34 to 36 degrees): the FA next to Pb124 has a second, lower orientation.
- **Off-centre:** Ag on Pb124, Pb136 and Pb76 (1.6 to 1.7 A off the site, three short Ag-I distances); it stays centred on Pb172. Ag has no near quartet that passes, so it is **not tested**. Its eight cells are in ORDER_OPTIONAL. In m02 the same happened on Pb124, so the archived -292.9 meV for Ag would not have passed these gates either.
- The main order therefore has 60 cells, and rule 1 for charged elements is read on K, Tl, Y, Sb and La.

## Amendment 2, 2026-12-25, 19:38 UTC, before any DFT run: if only the smaller set is run

Smaller set: Sn, Sb, Ca, La, Y (36 cells, `inputs/ORDER_RUN_SMALL`), chosen because published evidence speaks against the Pb site for K, Tl and Ba. The limits of all rules stay as they are. What can then be said:

- **Donors:** Sb, Y and La, with Bi known. "Donors repel in two hosts" can be tested.
- **Neutral ions:** Sn and Ca, with Sr known (+166.5). "Neutral substituents go either way" then needs Sn negative and resolved; the positive side is Sr, not Ba.
- **Acceptors:** nothing new. Na stays the only acceptor in a second host, and its site is itself in question. No statement on acceptors, and so none that charge fixes the sign in general.
- **Ion size:** two of the four comparisons (Ca < Sr, Y < La). Rule 3 needs three, so the size trend can be contradicted but not confirmed.
