# 08. Nine more dopants in a second host

**Answer: not known yet.** 72 DFT inputs are prepared and on hold; nothing has been run.

> **Caution, 27 December 2026.** The m02 values of the charged dopants (K, Tl, Y, Sb, La) are at fixed geometry and probably too large; this set would share that weakness. [Details](../../../../RESULTS_INDEX.md#caution-of-27-december-2026).

**Question.** In host m02, dopants with charge −1 attract the vacancy, those with charge +1 repel it, and neutral ones go either way. Only Na, Sr and Bi were tested
in other hosts. This set tests K, Tl, Ag, Ca, Ba, Sn, Y, Sb and La in m26, the host that differs most from m02.

**Already found while building the cells.**
- **Ag does not stay on the Pb site**: it moves by about 1.7 Å. The m02 value for Ag (−292.9 meV) has the same flaw and is withdrawn.
- Y and La can be read at one of the two near sites only, because FA turned at the other.

**Site.** All nine are assumed to sit on Pb. Published work speaks against it for K, Tl, Ag and Ba, disagrees for Ca and La, supports it for Sn and Sb; nothing was found for Y.
Sources and rules: [`PRESPEC.md`](PRESPEC.md).

**Files.** `inputs/` (`ORDER_RUN`: 60 cells; `ORDER_RUN_SMALL`: 36 cells with Ca, Sn, Sb, Y, La), `geometries.tar.gz`, `scripts/`
(`analyse_matrix_host.py` reads the outputs; the builders are a record).
