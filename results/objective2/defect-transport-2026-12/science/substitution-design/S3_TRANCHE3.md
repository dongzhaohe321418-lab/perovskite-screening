# s3 tranche 3: shell-overlap test in m02, the dopant on both Pb neighbours of the vacancy (2026-11-27)

No DFT was run here. Geometries are from MACE-MP-0 medium (2 threads); the potential does not know the charge of a cell, and the potential-level E_b below are not results about the material. The DFT numbers of tranche 2 quoted here were reported by the lead.

## What is in the archive

Seven pw.x inputs, `SHA256SUMS`, `ORDER`, this file. **All seven are final; all relaxations converged.** Nothing asked for is missing.

- `s3_m02_V127u.in`: the vacancy at I127 alone, relaxed in the union region (see below).
- `s3_m02_<el>2Pb124_136.in`, el = Na, Sr, Bi: el on both Pb124 and Pb136, no vacancy (tot_charge −2, 0, +2).
- `s3_m02_<el>2Pb124_136_V127.in`: the same with the vacancy at I127, which bridges the two sites (tot_charge −1, +1, +3).

## How the cells were built

- **Free atoms:** the union of the archived regions `m02_B124` (63 atoms) and `m02_B136` (71 atoms): 96 host atoms (95 in the cells without I127). It equals the project's rule applied to the three centres I127, Pb124, Pb136; all other atoms are at relaxed-host positions.
- **Which vacancy cell.** No archived vacancy cell of m02 has a region that contains this union (checked over all 19 regions). The vacancy alone was therefore relaxed in the union region too: `s3_m02_V127u`, started as the archived vacancy cells were (the relaxed host with I127 removed; equality with the archived start of `s2_m02_VB124` checked). Its input is included and has to be run.
- **Starts** (pose 'swap', partners 'relaxed', as in the Sr quartets): 2el = the archived relaxed host with Pb124 and Pb136 replaced; 2el+V = the relaxed `s3_m02_V127u` with the two Pb replaced.
- ASE FIRE to 0.01 eV/Å with the project's `relax_frozen`; 62 to 123 steps.

## Read-out

E_b(double) = E[`<el>2Pb124_136_V127`] − E[`<el>2Pb124_136`] − E[`s3_m02_V127u`] + E[`s2_m02_host`, archived]

to be compared with the tranche-2 values (DFT, reported by the lead; meV):

| dopant | E_b(Pb124) | E_b(Pb136) | additive: sum | saturating: one site |
|---|---|---|---|---|
| Na_Pb(−) | −138.09 | −159.76 | −297.85 | −138 to −160 |
| Sr_Pb(0) (archived) | +151.12 | +154.72 | +305.84 | +151 to +155 |
| Bi_Pb(+) | +256.72 | +326.89 | +583.61 | +257 to +327 |

- **Additive** means the two shells act independently on the vacancy; **saturating** means a second dopant on the other side of the same vacancy adds little.
- In the continuum picture of point charges the vacancy–dopant interaction is exactly additive; the dopant–dopant interaction is in both the 2el and the 2el+V cell and cancels.
- **Two things differ from the single-site quartets and limit the comparison to about 10 meV:** the vacancy-alone cell (union region here, the region of one site there; at MACE level `s3_m02_V127u` lies 12.2 meV below `s2_m02_VB124` and 10.4 meV below `s2_m02_VB136`), and the free region of the dopant cells.
- The far-site values of tranche 2 (Na −8, −14; Bi +55, +62 meV) show an offset that is not short-ranged. If the association energy (first shell minus far) is the quantity of interest, the additive expectation for it is the sum of the two first-shell values minus the far value counted once per dopant, which needs a far reference for the double cell that was not asked for and was not built.

## Per input

| input | host | dopant (q) | cell | site | role | dopant–vacancy distance (Å) | tot_charge | nat | valence electrons | free atoms | converged | FIRE steps | final max force, free atoms (eV/Å) | largest unmatched FA turn of the quartet (°) | dopant shift D+X against D (Å) | nearest atom to the vacant site (Å) | archived energies of the quartet | potential-level E_b (meV; not a result) | pseudopotentials (order of ATOMIC_SPECIES) | sha256 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `s3_m02_V127u.in` | m02 | – | vacancy alone | – | – | – | +1 | 232 | 1062 | 95 | yes | 123 | 0.0098 | – | – | – | – | – | Pb.pbe-dn-rrkjus_psl.1.0.0.UPF, I.pbe-n-rrkjus_psl.1.0.0.UPF, C.pbe-n-rrkjus_psl.1.0.0.UPF, H.pbe-rrkjus_psl.1.0.0.UPF, N.pbe-n-rrkjus_psl.1.0.0.UPF, Cs.pbe-spn-rrkjus_psl.1.0.0.UPF | `92cfdeaf62920da51603271454d7aa17eeec094d4cc44d66ed9668aaa7a12111` |
| `s3_m02_Na2Pb124_136.in` | m02 | Na (-1) | dopant alone | Pb124, Pb136 | both first-shell sites | – | -2 | 233 | 1062 | 96 | yes | 86 | 0.0099 | 0.6 (C92) | – | – | – | – | Pb.pbe-dn-rrkjus_psl.1.0.0.UPF, I.pbe-n-rrkjus_psl.1.0.0.UPF, C.pbe-n-rrkjus_psl.1.0.0.UPF, H.pbe-rrkjus_psl.1.0.0.UPF, N.pbe-n-rrkjus_psl.1.0.0.UPF, Na.pbe-spn-rrkjus_psl.1.0.0.UPF, Cs.pbe-spn-rrkjus_psl.1.0.0.UPF | `45d1762ce457531c4587f38c17b27acbf5e9661c6c6936b5b785f0fbed537bdf` |
| `s3_m02_Na2Pb124_136_V127.in` | m02 | Na (-1) | dopant + vacancy | Pb124, Pb136 | both first-shell sites | 3.56, 3.49 | -1 | 232 | 1054 | 95 | yes | 65 | 0.0084 | 0.6 (C92) | 0.39, 0.38 | Na 3.49 | – | -280.2 | Pb.pbe-dn-rrkjus_psl.1.0.0.UPF, I.pbe-n-rrkjus_psl.1.0.0.UPF, C.pbe-n-rrkjus_psl.1.0.0.UPF, H.pbe-rrkjus_psl.1.0.0.UPF, N.pbe-n-rrkjus_psl.1.0.0.UPF, Na.pbe-spn-rrkjus_psl.1.0.0.UPF, Cs.pbe-spn-rrkjus_psl.1.0.0.UPF | `85a75781015f88d27564af21738da7e0ee9b1d9a80d5466892e68a2413b6178d` |
| `s3_m02_Sr2Pb124_136.in` | m02 | Sr (+0) | dopant alone | Pb124, Pb136 | both first-shell sites | – | +0 | 233 | 1062 | 96 | yes | 78 | 0.0099 | 0.9 (C128) | – | – | – | – | Pb.pbe-dn-rrkjus_psl.1.0.0.UPF, I.pbe-n-rrkjus_psl.1.0.0.UPF, C.pbe-n-rrkjus_psl.1.0.0.UPF, H.pbe-rrkjus_psl.1.0.0.UPF, N.pbe-n-rrkjus_psl.1.0.0.UPF, Sr.pbe-spn-rrkjus_psl.1.0.0.UPF, Cs.pbe-spn-rrkjus_psl.1.0.0.UPF | `5761132d985be1685184d2461ff50b108840b5c2b09c5a01c0d7228bbbf4e373` |
| `s3_m02_Sr2Pb124_136_V127.in` | m02 | Sr (+0) | dopant + vacancy | Pb124, Pb136 | both first-shell sites | 3.45, 3.38 | +1 | 232 | 1054 | 95 | yes | 78 | 0.0099 | 0.9 (C128) | 0.19, 0.18 | Sr 3.38 | – | 423.1 | Pb.pbe-dn-rrkjus_psl.1.0.0.UPF, I.pbe-n-rrkjus_psl.1.0.0.UPF, C.pbe-n-rrkjus_psl.1.0.0.UPF, H.pbe-rrkjus_psl.1.0.0.UPF, N.pbe-n-rrkjus_psl.1.0.0.UPF, Sr.pbe-spn-rrkjus_psl.1.0.0.UPF, Cs.pbe-spn-rrkjus_psl.1.0.0.UPF | `8ef9aa56e47dc242f29a242e0baa4dbb4ad3ea86a356d1c34712b7122a74dc75` |
| `s3_m02_Bi2Pb124_136.in` | m02 | Bi (+1) | dopant alone | Pb124, Pb136 | both first-shell sites | – | +2 | 233 | 1070 | 96 | yes | 62 | 0.0093 | 0.9 (C140) | – | – | – | – | Pb.pbe-dn-rrkjus_psl.1.0.0.UPF, I.pbe-n-rrkjus_psl.1.0.0.UPF, C.pbe-n-rrkjus_psl.1.0.0.UPF, H.pbe-rrkjus_psl.1.0.0.UPF, N.pbe-n-rrkjus_psl.1.0.0.UPF, Bi.pbe-dn-rrkjus_psl.1.0.0.UPF, Cs.pbe-spn-rrkjus_psl.1.0.0.UPF | `fea8128eabba070395ac3fefbde7d0d65aa8e3085198566026c52d104feb0cef` |
| `s3_m02_Bi2Pb124_136_V127.in` | m02 | Bi (+1) | dopant + vacancy | Pb124, Pb136 | both first-shell sites | 3.45, 3.42 | +3 | 232 | 1062 | 95 | yes | 73 | 0.0097 | 0.9 (C140) | 0.16, 0.23 | Bi 3.42 | – | 130.8 | Pb.pbe-dn-rrkjus_psl.1.0.0.UPF, I.pbe-n-rrkjus_psl.1.0.0.UPF, C.pbe-n-rrkjus_psl.1.0.0.UPF, H.pbe-rrkjus_psl.1.0.0.UPF, N.pbe-n-rrkjus_psl.1.0.0.UPF, Bi.pbe-dn-rrkjus_psl.1.0.0.UPF, Cs.pbe-spn-rrkjus_psl.1.0.0.UPF | `bbc7821fea4d0c0c1245b7a84af2b94bf673af1d4e63d384ada9f4311c963239` |


- **Potential level, for orientation only (not results):** E_b(double) = −280.2 meV (Na), +423.1 meV (Sr), +130.8 meV (Bi), against the sums of the single-site potential-level values −220.8, +405.1, +172.3 meV. For Sr and Na the potential is close to additive or beyond it; it placed Bi below Sr in tranche 2 already, where DFT places it above, so its Bi value carries no information.
- **FA match:** the largest unmatched FA turn of the three quartets is 0.9°. **Dopant shift** in the cell with the vacancy against the cell without: 0.38 and 0.39 Å (Na), 0.18 and 0.19 Å (Sr), 0.16 and 0.23 Å (Bi). No vacant site is refilled (nearest atom: the dopant itself at 3.38 to 3.49 Å).
- **Electron counts** pw.x should print: 1062 (`V127u`, `Na2`, `Sr2`, `Bi2+V`), 1054 (`Na2+V`, `Sr2+V`), 1070 (`Bi2`). All even; closed shell expected at the given tot_charge.
- **Settings:** the namelists of the archived m02 host input byte for byte; only `prefix`, `tot_charge`, `ntyp`, `nat`, species and positions differ. The writer reproduces the archived inputs `s2_m02_host`, `s2_m02_Sr124o0_vac` and `s2_m02_VB76` byte for byte. Pseudopotentials as in tranche 2 (`Na.pbe-spn-…`, `Bi.pbe-dn-…`, and the archived `Sr.pbe-spn-…`).
- **Order** (file `ORDER`): `V127u` first, since all three read-outs need it, then Na, Sr, Bi, each without and with the vacancy.
- **To be minded:** the Bi cell with the vacancy is +3 and the Na cell without it −2; they may need more SCF iterations than the 13 of the archived cells. The DFT forces on the two dopants in the 2el outputs tell whether the geometry is as good as in tranche 2.

**Not done:** no far-site double cell (both dopants far from the vacancy); no all-free relaxation; no second vacancy-alone reference in the single-site regions for a like-for-like check of the region effect in DFT (the archived `s2_m02_VB124` and `VB136` energies give it against `V127u` without a new run).
