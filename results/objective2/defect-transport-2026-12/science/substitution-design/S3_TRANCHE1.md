# s3 tranche 1: pw.x inputs that are final (interim delivery, 2026-11-27)

No DFT was run. Geometries are from MACE-MP-0 medium (protocol P6: atoms within 6 Å of the dopant and of the defect free, the rest at relaxed-host positions). The potential does not know the charge of a cell: the potential-level numbers below are not results about the material.

## What is in the archive

Eight inputs of the first tranche (T1: 7, T1b: 1 of 3), `SHA256SUMS`, this file.

**Not final, left out:** `s3_m02_Nai.in` and `s3_m02_Lai.in` (T1b, the dopant-alone cells of Na and La). Both are queued for a continuation to 0.003 eV/Å that had not finished when this archive was made. They are not needed for the association energies (see below); they are needed only for the individual E_b.

## What the first tranche decides

- For D = Na_i(+1), Ca_i(+2), La_i(+3) and the vacancy V_I(+1): the association energy with one near and one far position,
  A(D) = [E(D+V127) − E(s2_m02_VX53)] − [E(D+V175) − E(s3_m02_V175)].
  The dopant-alone cell and the host cancel. It answers whether A is ordered Na < Ca < La and how large it is.
- Archived energy it combines with: the DFT total energy of `s2_m02_VX53` (c3b, `raw/s2_m02_VX53.out.gz`; the vacancy at I127 relaxed in the region of I127 and I53). With T1b also `s2_m02_host`, for E_b = E[D+X] − E[D] − E[X] + E[host] of each pair.
- The choice of the archived vacancy cell matters little: over the 13 first-shell regions of m02 the vacancy-alone energy spans 11.5 meV (MACE) and 10.2 meV (DFT); `s2_m02_VX53` is the lowest in both.

## Interstitial site

One site for the three cations ("site 13" of the search): the cation caps the Pb124–I127–Pb136 bridge inside the cage of the formamidinium with carbon 28, coordinated by I127, I53, I90, I102, I49 (Na: four of them within 3.75 Å, 3.11 to 3.47 Å; Ca and La: all five, 3.11 to 3.27 Å). At potential level it is the lowest site found for La by 0.277 eV, and lies 0.029 eV (Na) and 0.082 eV (Ca) above the lowest site found for those two (a window site 5.5 Å from I127). The formamidinium C28 is turned against the host by 29° (Na), 35° (Ca), 60° (La) in the dopant-alone cells; this turn belongs to the site.

## Cells in which the dopant or the defect moved

- In this tranche: none beyond relaxation. Dopant displacement against its dopant-alone cell: 0.16 Å (`Nai_V127`), 0.52 Å (`Cai_V127`), 0.38 Å (`Lai_V127`), 0.01 Å in the three far cells. No vacant site is refilled (nearest atom to the vacant I127 site: 3.10 Å, the Na itself, in `Nai_V127`; 3.3 Å otherwise).
- `s3_m02_Cai_V127`: C28 differs by 33° between D (35°) and D+X (62°) after both were continued to 0.003 eV/Å. It is the cation's own cage partner (2.7 Å from Ca); the difference persisted under the tighter stop and is reported, not removed.
- `s3_m02_V175` (vacancy alone at I175): the formamidinium C200 next to the removed iodide turned by 26° (636 FIRE steps). The three D+V175 cells inherit that state (largest unmatched turn 0.4° to 7.8°).
- Outside this tranche, for information: with the vacancy at I53 the cation leaves its site (Na by 2.20 Å, La 1.14 Å, Nd 1.10 Å). Those cells are not part of tranche 1; a further near position (I90) was built instead.

## Per input

| input | tranche | role in quartets | dopant | defect | near/far, distance | tot_charge | nat | valence electrons | protocol | converged | final max force on free atoms (eV/Å) | FA match | pseudopotentials (order of ATOMIC_SPECIES) | sha256 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `s3_m02_V175.in` | T1 | X of Cai_V175, Lai_V175, Nai_V175 | – | V175 | – | +1 | 232 | 1062 | P6, MACE-MP-0 medium, FIRE to 0.01 eV/Å | yes | 0.0099 | in 4 quartets; largest unmatched FA turn among the T1 quartets 7.8° | Pb.pbe-dn-rrkjus_psl.1.0.0.UPF, I.pbe-n-rrkjus_psl.1.0.0.UPF, C.pbe-n-rrkjus_psl.1.0.0.UPF, H.pbe-rrkjus_psl.1.0.0.UPF, N.pbe-n-rrkjus_psl.1.0.0.UPF, Cs.pbe-spn-rrkjus_psl.1.0.0.UPF | `1ea4a11a3bd741826cae6318c5fa8258bac19b988418c764ccc83f36cc9b90c3` |
| `s3_m02_Nai_V127.in` | T1 | D+X of (s3_m02_Nai, s2_m02_VX53) | Na | V127 | near, 3.10 Å | +2 | 233 | 1070 | P6, MACE-MP-0 medium, FIRE to 0.01 eV/Å | yes | 0.0098 | largest unmatched FA turn 2.6° (C28); dopant shift against D 0.16 Å | Pb.pbe-dn-rrkjus_psl.1.0.0.UPF, I.pbe-n-rrkjus_psl.1.0.0.UPF, C.pbe-n-rrkjus_psl.1.0.0.UPF, H.pbe-rrkjus_psl.1.0.0.UPF, N.pbe-n-rrkjus_psl.1.0.0.UPF, Cs.pbe-spn-rrkjus_psl.1.0.0.UPF, Na.pbe-spn-rrkjus_psl.1.0.0.UPF | `2c18e992af33c8cc985c2f10dcb8201280b65793ede3a094c42850edf5921ccc` |
| `s3_m02_Nai_V175.in` | T1 | D+X of (s3_m02_Nai, s3_m02_V175) | Na | V175 | far, 10.98 Å | +2 | 233 | 1070 | P6, MACE-MP-0 medium, FIRE to 0.01 eV/Å | yes | 0.0091 | largest unmatched FA turn 0.4° (C28); dopant shift against D 0.01 Å | Pb.pbe-dn-rrkjus_psl.1.0.0.UPF, I.pbe-n-rrkjus_psl.1.0.0.UPF, C.pbe-n-rrkjus_psl.1.0.0.UPF, H.pbe-rrkjus_psl.1.0.0.UPF, N.pbe-n-rrkjus_psl.1.0.0.UPF, Cs.pbe-spn-rrkjus_psl.1.0.0.UPF, Na.pbe-spn-rrkjus_psl.1.0.0.UPF | `7ff93804b601ab939d5e84877d32072cecfac123443c6e9af5ddabada72a2c93` |
| `s3_m02_Cai_V127.in` | T1 | D+X of (s3_m02_Cai, s2_m02_VX53) | Ca | V127 | near, 3.40 Å | +3 | 233 | 1070 | P6, MACE-MP-0 medium, FIRE to 0.003 eV/Å | yes | 0.0030 | largest unmatched FA turn 33.3° (C28); dopant shift against D 0.52 Å | Pb.pbe-dn-rrkjus_psl.1.0.0.UPF, I.pbe-n-rrkjus_psl.1.0.0.UPF, C.pbe-n-rrkjus_psl.1.0.0.UPF, H.pbe-rrkjus_psl.1.0.0.UPF, N.pbe-n-rrkjus_psl.1.0.0.UPF, Cs.pbe-spn-rrkjus_psl.1.0.0.UPF, Ca.pbe-spn-rrkjus_psl.1.0.0.UPF | `3ed81c65d33795e20cb324b55d1d52d49e232abd4749cfac473c95b456f88cf1` |
| `s3_m02_Cai_V175.in` | T1 | D+X of (s3_m02_Cai, s3_m02_V175) | Ca | V175 | far, 11.28 Å | +3 | 233 | 1070 | P6, MACE-MP-0 medium, FIRE to 0.01 eV/Å | yes | 0.0100 | largest unmatched FA turn 7.8° (C92); dopant shift against D 0.01 Å | Pb.pbe-dn-rrkjus_psl.1.0.0.UPF, I.pbe-n-rrkjus_psl.1.0.0.UPF, C.pbe-n-rrkjus_psl.1.0.0.UPF, H.pbe-rrkjus_psl.1.0.0.UPF, N.pbe-n-rrkjus_psl.1.0.0.UPF, Cs.pbe-spn-rrkjus_psl.1.0.0.UPF, Ca.pbe-spn-rrkjus_psl.1.0.0.UPF | `33aa464b19e819bac9e9b89bb756cbcaeaed93ce2019b177ad006661c31a9e90` |
| `s3_m02_Lai_V127.in` | T1 | D+X of (s3_m02_Lai, s2_m02_VX53) | La | V127 | near, 3.53 Å | +4 | 233 | 1070 | P6, MACE-MP-0 medium, FIRE to 0.01 eV/Å | yes | 0.0100 | largest unmatched FA turn 2.9° (C28); dopant shift against D 0.38 Å | Pb.pbe-dn-rrkjus_psl.1.0.0.UPF, I.pbe-n-rrkjus_psl.1.0.0.UPF, C.pbe-n-rrkjus_psl.1.0.0.UPF, H.pbe-rrkjus_psl.1.0.0.UPF, N.pbe-n-rrkjus_psl.1.0.0.UPF, Cs.pbe-spn-rrkjus_psl.1.0.0.UPF, La.pbe-spfn-rrkjus_psl.1.0.0.UPF | `ebd26855af163915069985a21bc30caff4fd3affd64351326161b6024f03299a` |
| `s3_m02_Lai_V175.in` | T1 | D+X of (s3_m02_Lai, s3_m02_V175) | La | V175 | far, 11.06 Å | +4 | 233 | 1070 | P6, MACE-MP-0 medium, FIRE to 0.01 eV/Å | yes | 0.0097 | largest unmatched FA turn 1.7° (C92); dopant shift against D 0.01 Å | Pb.pbe-dn-rrkjus_psl.1.0.0.UPF, I.pbe-n-rrkjus_psl.1.0.0.UPF, C.pbe-n-rrkjus_psl.1.0.0.UPF, H.pbe-rrkjus_psl.1.0.0.UPF, N.pbe-n-rrkjus_psl.1.0.0.UPF, Cs.pbe-spn-rrkjus_psl.1.0.0.UPF, La.pbe-spfn-rrkjus_psl.1.0.0.UPF | `8951d84790c4893b4de6155686e032864ed870a8d397700dee567f65f5a88bb6` |
| `s3_m02_Cai.in` | T1b | D of Cai_V127, Cai_V175 | Ca | – | – | +2 | 234 | 1078 | P6, MACE-MP-0 medium, FIRE to 0.003 eV/Å | yes | 0.0030 | in 9 quartets; largest unmatched FA turn among the T1 quartets 33.3° | Pb.pbe-dn-rrkjus_psl.1.0.0.UPF, I.pbe-n-rrkjus_psl.1.0.0.UPF, C.pbe-n-rrkjus_psl.1.0.0.UPF, H.pbe-rrkjus_psl.1.0.0.UPF, N.pbe-n-rrkjus_psl.1.0.0.UPF, Cs.pbe-spn-rrkjus_psl.1.0.0.UPF, Ca.pbe-spn-rrkjus_psl.1.0.0.UPF | `8beee3f1116ed5b647cd8f9af5e4538e754dac862dcbc22d1f648f7565ee5777` |

Not final, left out: `s3_m02_Nai`, `s3_m02_Lai`

All eight relaxations converged (ASE FIRE, project's `relax_frozen`). Electron counts assume z_valence 9 (Na), 10 (Ca), 11 (La), 14 (Pb), 7 (I), 9 (Cs), 4/5/1 (C/N/H); every cell has an even number and is expected to be closed-shell at its tot_charge.

## Continuum reference for these six pairs (periodic point charges with background, relaxed positions) and the potential-level values

| dopant | r near (Å) | r far (Å) | Ewald near − far (meV), ε = 5 / 10 / 25 / 50 | potential-level E_b near (meV) | far (meV) | near − far (meV) | dopant shift, near cell (Å) |
|---|---|---|---|---|---|---|---|
| Na_i (+1) | 3.10 | 10.98 | 570 / 285 / 114 / 57 | 194.9 | 10.9 | 184.0 | 0.2 |
| Ca_i (+2) | 3.40 | 11.28 | 979 / 490 / 196 / 98 | 285.9 | 15.4 | 270.5 | 0.5 |
| La_i (+3) | 3.53 | 11.06 | 1376 / 688 / 275 / 138 | 557.6 | 25.6 | 532.0 | 0.4 |

## To be minded when running

1. **Settings** are those of the archived m02 inputs (namelists copied byte for byte from `s2_m02_host.in`; only `prefix`, `tot_charge`, `ntyp`, `nat`, species and positions differ). The writer reproduces five archived m02 inputs byte for byte. `pseudo_dir = '/data/pseudo'` and `outdir = './tmp'` are the archived values; the prefixes (`s3_m02_...`) are not in the project's label grammar.
2. **Pseudopotentials to add on the node:** `Na.pbe-spn-rrkjus_psl.1.0.0.UPF`, `La.pbe-spfn-rrkjus_psl.1.0.0.UPF` (11 valence electrons; the 4f channel is an empty valence channel). `Ca.pbe-spn-rrkjus_psl.1.0.0.UPF` is already in the archive's `upf_check.json`. Check z_valence in the UPF headers against the numbers above before running (pw.x prints "number of electrons": 1070 for the six D+V cells, 1062 for `V175`, 1078 for `Cai`).
3. **Screening.** These are single points at geometries from a potential that does not respond to charge. The lattice has not relaxed in the field of the charges, so the interaction is screened mainly electronically; the ε = 5 column, not the ε = 25 to 50 columns, is the relevant continuum scale, and near-minus-far values well above 0.5 eV would not by themselves contradict the 0.1 to 0.5 eV expectation for relaxed pairs.
4. **The ordering alone does not separate charge from chemistry:** the charge-blind potential already gives Na < Ca < La for near minus far (184, 271, 532 meV), because removing an iodide from the cation's coordination shell costs more for the higher-valent cation. The size against the Ewald columns, and the sign test with Na_Pb(−) and Bi_Pb(+) (tranche T2, to follow), carry the information.
5. The +2 to +4 cells may need more SCF iterations than the 13 of the archived cells.
