# s3 tranche 5, part A: charge × size matrix in m02, the six elements complete at 02:20Z on 28 Nov 2026

No DFT was run and the node was not contacted. Geometries are from MACE-MP-0 medium; the potential does not know the charge of a cell. **Every E_b in this note is potential-level and not a result about the material.**

## What could not be done, and what differs from the tranche-2 recipe

- **Part A holds six of the eleven elements: Ca, K, Tl, Y, Sn, Sb** (48 inputs), in the element order given. La, Ba, Ag, In, Zn were not complete when this part was packed; they follow in part B.
- **Threads:** 2 per process, three processes side by side (tranche 2: one process, 4 threads; the campaign: 6). **Step cap:** 3000 as instructed (tranche 2: 10000; no cell of this part came near it, the longest took 1152 steps).
- **z_valence** is taken from your table. Only Ca could be checked here, and only against the archive's `upf_check.json` (z_valence 10), not against a file; no UPF file is on this machine. The electron counts below follow from your table and are for you to check against pw.x.
- Nothing else of the recipe was changed: the archived Sr starts of m02 with Sr replaced (pose 'swap', partners 'relaxed'; each start checked to be the archived relaxed host, or the archived relaxed vacancy cell `s2_m02_VB<j>`, with the substituent on the site), the archived free set of the site, every other atom at its relaxed-host position, FIRE to 0.01 eV/Å with the project's `relax_frozen`, vacancy at I127.

## Status

- **All 48 relaxations converged** (22 to 1152 steps; 3.04 h of process time). All electron counts are even.
- **Read-out per quartet**, as in tranche 2: E_b = E[`s3_m02_<El>Pb<j>_V127`] − E[`s3_m02_<El>Pb<j>`] − E[`s2_m02_VB<j>`, archived] + E[`s2_m02_host`, archived].
- **Electron counts** pw.x should print (dopant alone / dopant + vacancy): Ca 1066 / 1058; K 1066 / 1058; Tl 1070 / 1062; Y 1066 / 1058; Sn 1070 / 1062; Sb 1060 / 1052.
- **Unusual, this part:** only Y on Pb136. FA C92 is turned by 32° against the host in `s3_m02_YPb136_V127`, and the quartet has an unmatched FA turn of 15°; both Y cells on Pb136 needed 702 and 1152 steps. No substituent left its octahedron (largest displacement from the Pb site 0.37 Å), no I–I contact below 3.6 Å, no vacant site refilled.
- **Input writer:** the template is the archived m02 host input; the writer reproduces five archived m02 inputs byte for byte. Settings are those of the tranche-2 inputs; only `prefix`, `tot_charge`, `ntyp`, `nat`, species and positions differ.
- `ORDER_RUN`: per element Pb124, Pb124_V127, Pb136, Pb136_V127, then Pb76, Pb76_V127, Pb172, Pb172_V127; paths are relative to the directory that holds `ORDER_RUN`.

Reference for the bridging iodide in the relaxed host: I127 at t = 0.506 of the Pb124→Pb136 vector, 0.56 Å off the axis.

## Per element (potential level; not results; meV and Å)

| element | q | E_b Pb124 | E_b Pb136 | E_b Pb76 | E_b Pb172 | first shell − far | mean M–I, dopant alone, four sites (Å) | largest displacement from the Pb site (Å) | I127 t, offset on Pb124 (Å) | on Pb136 (Å) |
|---|---|---|---|---|---|---|---|---|---|---|
| Ca | +0 | 129.8 | 131.4 | 13.5 | 15.2 | 116.3 | 3.196 | 0.31 | 0.496, 0.52 | 0.513, 0.52 |
| K | -1 | -114.5 | -159.2 | -27.3 | -31.9 | -107.2 | 3.456 | 0.08 | 0.532, 0.69 | 0.474, 0.67 |
| Tl | -1 | -160.8 | -206.8 | -27.8 | -30.3 | -154.8 | 3.442 | 0.06 | 0.529, 0.69 | 0.480, 0.66 |
| Y | +1 | 391.5 | 369.8 | 36.1 | 41.7 | 341.8 | 3.052 | 0.37 | 0.465, 0.52 | 0.545, 0.55 |
| Sn | +0 | -11.4 | -14.3 | 5.8 | 6.7 | -19.1 | 3.233 | 0.19 | 0.502, 0.52 | 0.517, 0.53 |
| Sb | +1 | 11.7 | 56.8 | 22.6 | 26.3 | 9.8 | 3.103 | 0.25 | 0.477, 0.47 | 0.549, 0.48 |

## Per cell

| cell | q of substituent | tot_charge | electrons | converged | steps | final max force (eV/Å) | displacement from the Pb site (Å) | M–I min / mean / max (Å) (number of iodides) | iodides within 3.6 Å | I127 along 124→136: t, offset (Å) | potential-level E_b (meV; not a result) | shift D+V against D (Å) | largest unmatched FA turn of the quartet (°) | largest FA rotation against host (°) | shortest I–I (Å) | unusual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `s3_m02_CaPb124` | +0 | +0 | 1066 | yes | 53 | 0.0075 | 0.03 | 3.17 / 3.20 / 3.26 (6) | 6 | 0.496, 0.52 | – | – | 0.4 | 0.3 (C212) | 4.30 | – |
| `s3_m02_CaPb124_V127` | +0 | +1 | 1058 | yes | 64 | 0.0095 | 0.29 | 3.02 / 3.12 / 3.18 (5) | 5 | – | 129.8 | 0.30 | 0.4 | 2.6 (C128) | 4.28 | – |
| `s3_m02_CaPb136` | +0 | +0 | 1066 | yes | 39 | 0.0097 | 0.03 | 3.13 / 3.19 / 3.22 (6) | 6 | 0.513, 0.52 | – | – | 0.8 | 0.2 (C104) | 4.31 | – |
| `s3_m02_CaPb136_V127` | +0 | +1 | 1058 | yes | 78 | 0.0078 | 0.31 | 3.04 / 3.10 / 3.14 (5) | 5 | – | 131.4 | 0.29 | 0.8 | 3.0 (C128) | 4.23 | – |
| `s3_m02_CaPb76` | +0 | +0 | 1066 | yes | 46 | 0.0094 | 0.01 | 3.17 / 3.19 / 3.21 (6) | 6 | 0.506, 0.56 | – | – | 0.2 | 0.3 (C212) | 4.29 | – |
| `s3_m02_CaPb76_V127` | +0 | +1 | 1058 | yes | 46 | 0.0098 | 0.01 | 3.18 / 3.20 / 3.22 (6) | 6 | – | 13.5 | 0.01 | 0.2 | 2.7 (C128) | 4.28 | – |
| `s3_m02_CaPb172` | +0 | +0 | 1066 | yes | 53 | 0.0080 | 0.03 | 3.18 / 3.20 / 3.22 (6) | 6 | 0.506, 0.56 | – | – | 0.3 | 0.4 (C152) | 4.22 | – |
| `s3_m02_CaPb172_V127` | +0 | +1 | 1058 | yes | 35 | 0.0100 | 0.03 | 3.18 / 3.21 / 3.22 (6) | 6 | – | 15.2 | 0.00 | 0.3 | 2.7 (C128) | 4.23 | – |
| `s3_m02_KPb124` | -1 | -1 | 1066 | yes | 121 | 0.0100 | 0.02 | 3.43 / 3.47 / 3.50 (6) | 6 | 0.532, 0.69 | – | – | 0.9 | 0.9 (C80) | 4.20 | – |
| `s3_m02_KPb124_V127` | -1 | +0 | 1058 | yes | 89 | 0.0097 | 0.04 | 3.41 / 3.45 / 3.48 (5) | 5 | – | -114.5 | 0.03 | 0.9 | 3.0 (C128) | 4.22 | – |
| `s3_m02_KPb136` | -1 | -1 | 1066 | yes | 110 | 0.0100 | 0.03 | 3.40 / 3.44 / 3.48 (6) | 6 | 0.474, 0.67 | – | – | 0.9 | 1.1 (C92) | 4.21 | – |
| `s3_m02_KPb136_V127` | -1 | +0 | 1058 | yes | 79 | 0.0099 | 0.08 | 3.39 / 3.43 / 3.50 (5) | 5 | – | -159.2 | 0.09 | 0.9 | 2.9 (C128) | 4.23 | – |
| `s3_m02_KPb76` | -1 | -1 | 1066 | yes | 68 | 0.0098 | 0.07 | 3.44 / 3.46 / 3.48 (6) | 6 | 0.506, 0.57 | – | – | 0.3 | 0.6 (C152) | 4.26 | – |
| `s3_m02_KPb76_V127` | -1 | +0 | 1058 | yes | 62 | 0.0097 | 0.07 | 3.45 / 3.46 / 3.49 (6) | 6 | – | -27.3 | 0.01 | 0.3 | 2.7 (C128) | 4.25 | – |
| `s3_m02_KPb172` | -1 | -1 | 1066 | yes | 65 | 0.0095 | 0.03 | 3.42 / 3.46 / 3.48 (6) | 6 | 0.506, 0.57 | – | – | 0.7 | 0.5 (C152) | 4.25 | – |
| `s3_m02_KPb172_V127` | -1 | +0 | 1058 | yes | 65 | 0.0097 | 0.03 | 3.42 / 3.46 / 3.49 (6) | 6 | – | -31.9 | 0.00 | 0.7 | 2.9 (C128) | 4.24 | – |
| `s3_m02_TlPb124` | -1 | -1 | 1070 | yes | 112 | 0.0085 | 0.05 | 3.37 / 3.45 / 3.52 (6) | 6 | 0.529, 0.69 | – | – | 0.6 | 0.8 (C80) | 4.22 | – |
| `s3_m02_TlPb124_V127` | -1 | +0 | 1062 | yes | 74 | 0.0098 | 0.05 | 3.33 / 3.42 / 3.47 (5) | 5 | – | -160.8 | 0.07 | 0.6 | 2.8 (C128) | 4.24 | – |
| `s3_m02_TlPb136` | -1 | -1 | 1070 | yes | 118 | 0.0100 | 0.03 | 3.33 / 3.42 / 3.48 (6) | 6 | 0.480, 0.66 | – | – | 0.7 | 0.9 (C92) | 4.22 | – |
| `s3_m02_TlPb136_V127` | -1 | +0 | 1062 | yes | 68 | 0.0084 | 0.03 | 3.37 / 3.40 / 3.43 (5) | 5 | – | -206.8 | 0.01 | 0.7 | 2.8 (C128) | 4.24 | – |
| `s3_m02_TlPb76` | -1 | -1 | 1070 | yes | 63 | 0.0094 | 0.06 | 3.43 / 3.44 / 3.47 (6) | 6 | 0.506, 0.57 | – | – | 0.3 | 0.5 (C152) | 4.26 | – |
| `s3_m02_TlPb76_V127` | -1 | +0 | 1062 | yes | 65 | 0.0098 | 0.06 | 3.43 / 3.45 / 3.49 (6) | 6 | – | -27.8 | 0.01 | 0.3 | 2.7 (C128) | 4.25 | – |
| `s3_m02_TlPb172` | -1 | -1 | 1070 | yes | 78 | 0.0074 | 0.03 | 3.39 / 3.45 / 3.50 (6) | 6 | 0.506, 0.56 | – | – | 0.5 | 0.6 (C188) | 4.24 | – |
| `s3_m02_TlPb172_V127` | -1 | +0 | 1062 | yes | 67 | 0.0099 | 0.03 | 3.39 / 3.46 / 3.51 (6) | 6 | – | -30.3 | 0.00 | 0.5 | 2.8 (C128) | 4.24 | – |
| `s3_m02_YPb124` | +1 | +1 | 1066 | yes | 103 | 0.0092 | 0.07 | 3.02 / 3.06 / 3.12 (6) | 6 | 0.465, 0.52 | – | – | 2.4 | 2.1 (C224) | 4.18 | – |
| `s3_m02_YPb124_V127` | +1 | +2 | 1058 | yes | 199 | 0.0098 | 0.36 | 2.88 / 2.98 / 3.04 (5) | 5 | – | 391.5 | 0.39 | 2.4 | 5.3 (C224) | 4.11 | – |
| `s3_m02_YPb136` | +1 | +1 | 1066 | yes | 702 | 0.0100 | 0.02 | 2.99 / 3.05 / 3.10 (6) | 6 | 0.545, 0.55 | – | – | 15.4 | 16.4 (C92) | 4.16 | unmatched FA turn 15 deg (C92) |
| `s3_m02_YPb136_V127` | +1 | +2 | 1058 | yes | 1152 | 0.0100 | 0.37 | 2.89 / 2.97 / 3.04 (5) | 5 | – | 369.8 | 0.36 | 15.4 | 31.9 (C92) | 4.06 | FA C92 turned 32 deg against the host; unmatched FA turn 15 deg (C92) |
| `s3_m02_YPb76` | +1 | +1 | 1066 | yes | 208 | 0.0100 | 0.03 | 3.02 / 3.05 / 3.07 (6) | 6 | 0.506, 0.53 | – | – | 1.2 | 4.4 (C152) | 4.18 | – |
| `s3_m02_YPb76_V127` | +1 | +2 | 1058 | yes | 217 | 0.0100 | 0.03 | 3.03 / 3.05 / 3.07 (6) | 6 | – | 36.1 | 0.01 | 1.2 | 5.1 (C152) | 4.19 | – |
| `s3_m02_YPb172` | +1 | +1 | 1066 | yes | 281 | 0.0098 | 0.06 | 3.04 / 3.05 / 3.06 (6) | 6 | 0.506, 0.54 | – | – | 2.3 | 6.9 (C200) | 4.10 | – |
| `s3_m02_YPb172_V127` | +1 | +2 | 1058 | yes | 246 | 0.0099 | 0.06 | 3.04 / 3.05 / 3.06 (6) | 6 | – | 41.7 | 0.01 | 2.3 | 6.8 (C200) | 4.11 | – |
| `s3_m02_SnPb124` | +0 | +0 | 1070 | yes | 54 | 0.0098 | 0.01 | 3.17 / 3.24 / 3.32 (6) | 6 | 0.502, 0.52 | – | – | 0.3 | 0.3 (C128) | 4.30 | – |
| `s3_m02_SnPb124_V127` | +0 | +1 | 1062 | yes | 32 | 0.0087 | 0.15 | 2.96 / 3.17 / 3.29 (5) | 5 | – | -11.4 | 0.14 | 0.3 | 2.4 (C128) | 4.29 | – |
| `s3_m02_SnPb136` | +0 | +0 | 1070 | yes | 48 | 0.0099 | 0.01 | 3.11 / 3.23 / 3.32 (6) | 6 | 0.517, 0.53 | – | – | 0.4 | 0.4 (C92) | 4.30 | – |
| `s3_m02_SnPb136_V127` | +0 | +1 | 1062 | yes | 29 | 0.0076 | 0.19 | 3.01 / 3.16 / 3.24 (5) | 5 | – | -14.3 | 0.19 | 0.4 | 2.7 (C128) | 4.29 | – |
| `s3_m02_SnPb76` | +0 | +0 | 1070 | yes | 22 | 0.0095 | 0.02 | 3.18 / 3.23 / 3.28 (6) | 6 | 0.506, 0.56 | – | – | 0.2 | 0.3 (C152) | 4.30 | – |
| `s3_m02_SnPb76_V127` | +0 | +1 | 1062 | yes | 24 | 0.0094 | 0.02 | 3.17 / 3.24 / 3.29 (6) | 6 | – | 5.8 | 0.00 | 0.2 | 2.6 (C128) | 4.29 | – |
| `s3_m02_SnPb172` | +0 | +0 | 1070 | yes | 22 | 0.0082 | 0.01 | 3.15 / 3.24 / 3.32 (6) | 6 | 0.506, 0.56 | – | – | 0.2 | 0.5 (C200) | 4.28 | – |
| `s3_m02_SnPb172_V127` | +0 | +1 | 1062 | yes | 22 | 0.0099 | 0.01 | 3.15 / 3.25 / 3.34 (6) | 6 | – | 6.7 | 0.00 | 0.2 | 2.6 (C128) | 4.29 | – |
| `s3_m02_SbPb124` | +1 | +1 | 1060 | yes | 46 | 0.0099 | 0.03 | 3.01 / 3.11 / 3.25 (6) | 6 | 0.477, 0.47 | – | – | 1.0 | 0.5 (C212) | 4.23 | – |
| `s3_m02_SbPb124_V127` | +1 | +2 | 1052 | yes | 74 | 0.0096 | 0.19 | 2.84 / 3.05 / 3.23 (5) | 5 | – | 11.7 | 0.20 | 1.0 | 2.5 (C128) | 4.29 | – |
| `s3_m02_SbPb136` | +1 | +1 | 1060 | yes | 69 | 0.0100 | 0.02 | 2.94 / 3.10 / 3.27 (6) | 6 | 0.549, 0.48 | – | – | 1.6 | 1.2 (C92) | 4.24 | – |
| `s3_m02_SbPb136_V127` | +1 | +2 | 1052 | yes | 103 | 0.0092 | 0.25 | 2.89 / 3.04 / 3.14 (5) | 5 | – | 56.8 | 0.24 | 1.6 | 2.9 (C128) | 4.20 | – |
| `s3_m02_SbPb76` | +1 | +1 | 1060 | yes | 73 | 0.0093 | 0.02 | 3.05 / 3.10 / 3.17 (6) | 6 | 0.507, 0.55 | – | – | 0.3 | 0.6 (C152) | 4.22 | – |
| `s3_m02_SbPb76_V127` | +1 | +2 | 1052 | yes | 54 | 0.0099 | 0.01 | 3.04 / 3.10 / 3.18 (6) | 6 | – | 22.6 | 0.01 | 0.3 | 2.8 (C128) | 4.22 | – |
| `s3_m02_SbPb172` | +1 | +1 | 1060 | yes | 78 | 0.0098 | 0.02 | 3.03 / 3.10 / 3.17 (6) | 6 | 0.506, 0.55 | – | – | 0.7 | 1.0 (C200) | 4.16 | – |
| `s3_m02_SbPb172_V127` | +1 | +2 | 1052 | yes | 68 | 0.0099 | 0.03 | 3.03 / 3.11 / 3.19 (6) | 6 | – | 26.3 | 0.00 | 0.7 | 2.8 (C128) | 4.18 | – |


## Reading the table

- Displacement: of the substituent from the relaxed-host position of the Pb it replaces. M–I: to the iodides that are the six neighbours of that Pb in the relaxed host (five in a first-shell cell with the vacancy, where I127 is one of the six).
- I127 along 124→136 (dopant-alone cells): fraction t of the vector from the atom on site 124 to the atom on site 136, and the distance of I127 from that axis. For far cells it is the host value within rounding.
- Unmatched FA turn: the rotation of an FA in D+V that is not the product of its rotations in D and in the archived vacancy cell, over the FA within 6 Å of the site or of I127; listed above 10°. FA rotation against the host is listed above 20°.
- The potential-level E_b are given so that an odd single point can be spotted. In tranche 2 the potential had the sign of Na right and put Bi below Sr where DFT put it above.
