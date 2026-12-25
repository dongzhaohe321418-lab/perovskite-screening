# Prepared DFT runs (25 December 2026)

**Status when these files were committed: no DFT cell in this folder had been run. Nothing here is a result.**
Results will be added next to the inputs, in `outputs/`, when they exist.

| folder | question | cells | status |
|---|---|---|---|
| [`na-pair-hosts/`](na-pair-hosts/) | Is a vacancy between two Na held more strongly than two single Na suggest, in hosts other than m02? | 21 PBE single points (m12, m16, m26) | inputs built and checked; reading rules fixed in [`PRESPEC.md`](na-pair-hosts/PRESPEC.md) before any run |
| [`m30-na-bi-relax/`](m30-na-bi-relax/) | Do the Na attraction and the Bi repulsion survive DFT relaxation? | 8 PBE relaxations and 8 fixed-geometry single points (m30) | inputs built and checked |

The plan in [`../main-figures/relaxation_plan.md`](../main-figures/relaxation_plan.md) (3 December) is the earlier version of
the second set. It listed nine relaxations, one of them a new far-site vacancy reference. The present set has eight and starts
every cell from the DFT-relaxed Sr cell of the same site; see the folder's README for how the far reference is handled.

Both sets place Na on the Pb site. That is an assumption which has not been tested; a check of the site Na occupies comes before the
Na relaxations.
