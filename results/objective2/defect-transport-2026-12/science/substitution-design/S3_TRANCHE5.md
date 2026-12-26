# s3 tranche 5: charge × size matrix in m02, all eleven elements, 88 cells

No DFT was run and the node was not contacted. Geometries are from MACE-MP-0 medium; the potential does not know the charge of a cell. **Every E_b in this note is potential-level and not a result about the material.**

## What could not be done, and what differs from the tranche-2 recipe

- **All 88 cells were built, relaxed and written as inputs; nothing of the order is missing.** Part A (Ca, K, Tl, Y, Sn, Sb; 48 inputs) went out at 02:30Z, part B (La, Ba, Ag, In, Zn; 40 inputs) with this note. The full bundle holds the same 88 files as the two parts, byte for byte (checked against the part-A archive as delivered).
- **Ag and Zn do not stay on the B site in the potential's geometry** (next section). Their sixteen cells are delivered and flagged, as instructed, not repaired; thirteen of them have the substituent more than 1 Å from the site.
- **Threads:** 2 per process, three processes side by side (tranche 2: one process, 4 threads; the campaign: 6). **Step cap:** 3000 as instructed (tranche 2: 10000; no cell came near it, the longest took 1306 steps).
- **z_valence** is taken from your table. Only Ca could be checked here, and only against the archive's `upf_check.json` (z_valence 10), not against a file; no UPF file is on this machine. The electron counts below follow from your table and are for you to check against pw.x.
- Nothing else of the recipe was changed: the archived Sr starts of m02 with Sr replaced (pose 'swap', partners 'relaxed'; each start checked to be the archived relaxed host, or the archived relaxed vacancy cell `s2_m02_VB<j>`, with the substituent on the site), the archived free set of the site, every other atom at its relaxed-host position, FIRE to 0.01 eV/Å with the project's `relax_frozen`, vacancy at I127.

## Two elements whose quartets are not clean: Ag and Zn

These sixteen cells are delivered as relaxed and are flagged in the table; **I would not read their single points as an association energy without looking at the geometry first.**

- **Zn leaves the octahedron in all eight cells** and ends three-coordinate (Zn–I 2.54–2.64 Å to the nearest iodides; one cell, `s3_m02_ZnPb124`, is four-coordinate at 0.96 Å from the site). The far cells end 2.64–2.81 Å from the Pb site after 624–905 steps. The first-shell cells do not end in the same state within a quartet: on Pb136 the dopant-alone cell stops 1.59 Å from the site (223 steps) and the cell with the vacancy 2.87 Å from it (1306 steps), 3.76 Å apart; on Pb124 the two are 1.11 Å apart. The dopant-alone cells on Pb124 and Pb136 lie 214 and 137 meV above those on Pb76 and Pb172 at potential level, so they are probably not in the lowest state the potential has. The potential-level E_b of the Zn quartets (−223.6, −410.7 meV) therefore mix states and are not association energies even at potential level.
- **Ag sits off-centre on three of the four sites** (1.68–1.81 Å from the Pb site on Pb124, Pb136, Pb172; three iodides within 3.6 Å, Ag–I from 2.74 Å) **and stays centred on Pb76** (0.15 Å; six iodides within 3.6 Å). The centred cell `s3_m02_AgPb76` lies 185 meV above the off-centre far cell `s3_m02_AgPb172` and 194 meV above the lowest of the four, `s3_m02_AgPb136`, at potential level; among K or Tl the four sites differ by at most 43 meV. The two far quartets of Ag are thus in different states, and the far reference of Ag is not one number. On Pb136 the Ag of the cell with the vacancy is 2.90 Å from the Ag of the dopant-alone cell (a different off-centre position), with an unmatched FA turn of 39° (C92).
- Whether Zn²⁺ and Ag⁺ leave the B site in the material is not something this potential can settle; both are small for the site, and the potential does not know their charge. A repair is possible on request (for instance the dopant-alone cell started from the geometry of the cell with the vacancy, I127 put back), but it would change the recipe and was not done.

## Status

- **All 88 relaxations converged** (22 to 1306 steps; 11.48 h of process time). All electron counts are even.
- **Read-out per quartet**, as in tranche 2: E_b = E[`s3_m02_<El>Pb<j>_V127`] − E[`s3_m02_<El>Pb<j>`] − E[`s2_m02_VB<j>`, archived] + E[`s2_m02_host`, archived].
- **Electron counts** pw.x should print (dopant alone / dopant + vacancy): Ca 1066 / 1058; La 1066 / 1058; K 1066 / 1058; Tl 1070 / 1062; Ba 1066 / 1058; Y 1066 / 1058; Ag 1068 / 1060; Sn 1070 / 1062; Sb 1060 / 1052; In 1068 / 1060; Zn 1068 / 1060.
- **Unusual:** Ag and Zn as above. La and Y: FA C92 is turned by 22° and 33° against the host in the two La cells on Pb136 and by 32° in `s3_m02_YPb136_V127` (unmatched turns 13° and 15°); FA C152 is turned by 23° in both La cells on Pb76 (matched within the quartet, 4°). These cells needed 702 to 1152 steps. The other nine elements are unremarkable (largest displacement from the Pb site 0.37 Å, Y). In has a negative potential-level E_b on both first-shell sites (−84.1, −64.4 meV) although it is entered as a donor; the potential does not know the charge. No I–I contact below 3.6 Å (shortest 3.96 Å, in `s3_m02_ZnPb124`), no vacant site refilled (nearest atom to the vacant site 3.10 Å or more).
- **Input writer:** the template is the archived m02 host input; the writer reproduces five archived m02 inputs byte for byte. Settings are those of the tranche-2 inputs; only `prefix`, `tot_charge`, `ntyp`, `nat`, species and positions differ.
- `ORDER_RUN`: per element Pb124, Pb124_V127, Pb136, Pb136_V127, then Pb76, Pb76_V127, Pb172, Pb172_V127; paths are relative to the directory that holds `ORDER_RUN`.
- **Process allocation:** three processes of 2 threads throughout; cells were moved between the three queues as elements finished, never more than three at once. This changes nothing in a relaxation.

Reference for the bridging iodide in the relaxed host: I127 at t = 0.506 of the Pb124→Pb136 vector, 0.56 Å off the axis.

## Per element (potential level; not results; meV and Å)

| element | q | E_b Pb124 | E_b Pb136 | E_b Pb76 | E_b Pb172 | first shell − far | mean M–I, dopant alone, four sites (Å) | largest displacement from the Pb site (Å) | I127 t, offset on Pb124 (Å) | on Pb136 (Å) |
|---|---|---|---|---|---|---|---|---|---|---|
| Ca | +0 | 129.8 | 131.4 | 13.5 | 15.2 | 116.3 | 3.196 | 0.31 | 0.496, 0.52 | 0.513, 0.52 |
| La | +1 | 524.1 | 510.4 | 34.7 | 31.9 | 483.9 | 3.162 | 0.34 | 0.480, 0.58 | 0.529, 0.63 |
| K | -1 | -114.5 | -159.2 | -27.3 | -31.9 | -107.2 | 3.456 | 0.08 | 0.532, 0.69 | 0.474, 0.67 |
| Tl | -1 | -160.8 | -206.8 | -27.8 | -30.3 | -154.8 | 3.442 | 0.06 | 0.529, 0.69 | 0.480, 0.66 |
| Ba | +0 | 148.1 | 135.6 | -3.7 | -12.5 | 149.9 | 3.387 | 0.11 | 0.518, 0.73 | 0.489, 0.76 |
| Y | +1 | 391.5 | 369.8 | 36.1 | 41.7 | 341.8 | 3.052 | 0.37 | 0.465, 0.52 | 0.545, 0.55 |
| Ag | -1 | -240.0 | -193.1 | -7.7 | -25.4 | -200.0 | 3.602 | 1.81 | 0.608, 1.02 | 0.546, 1.11 |
| Sn | +0 | -11.4 | -14.3 | 5.8 | 6.7 | -19.1 | 3.233 | 0.19 | 0.502, 0.52 | 0.517, 0.53 |
| Sb | +1 | 11.7 | 56.8 | 22.6 | 26.3 | 9.8 | 3.103 | 0.25 | 0.477, 0.47 | 0.549, 0.48 |
| In | +1 | -84.1 | -64.4 | 6.2 | 1.6 | -78.2 | 3.224 | 0.34 | 0.503, 0.59 | 0.531, 0.56 |
| Zn | +0 | -223.6 | -410.7 | -10.7 | -14.3 | -304.6 | 3.728 | 2.87 | 0.418, 0.85 | 0.597, 1.31 |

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
| `s3_m02_LaPb124` | +1 | +1 | 1066 | yes | 124 | 0.0100 | 0.05 | 3.13 / 3.17 / 3.21 (6) | 6 | 0.480, 0.58 | – | – | 2.2 | 2.7 (C224) | 4.29 | – |
| `s3_m02_LaPb124_V127` | +1 | +2 | 1058 | yes | 178 | 0.0098 | 0.31 | 2.99 / 3.10 / 3.15 (5) | 5 | – | 524.1 | 0.33 | 2.2 | 6.0 (C224) | 4.25 | – |
| `s3_m02_LaPb136` | +1 | +1 | 1066 | yes | 840 | 0.0100 | 0.03 | 3.10 / 3.16 / 3.21 (6) | 6 | 0.529, 0.63 | – | – | 12.6 | 21.7 (C92) | 4.26 | FA C92 turned 22 deg against the host; unmatched FA turn 13 deg (C104) |
| `s3_m02_LaPb136_V127` | +1 | +2 | 1058 | yes | 1147 | 0.0099 | 0.34 | 3.00 / 3.09 / 3.15 (5) | 5 | – | 510.4 | 0.33 | 12.6 | 32.9 (C92) | 4.20 | FA C92 turned 33 deg against the host; unmatched FA turn 13 deg (C104) |
| `s3_m02_LaPb76` | +1 | +1 | 1066 | yes | 1096 | 0.0099 | 0.04 | 3.13 / 3.16 / 3.19 (6) | 6 | 0.506, 0.53 | – | – | 4.2 | 22.8 (C152) | 4.29 | FA C152 turned 23 deg against the host |
| `s3_m02_LaPb76_V127` | +1 | +2 | 1058 | yes | 1000 | 0.0100 | 0.05 | 3.13 / 3.16 / 3.19 (6) | 6 | – | 34.7 | 0.01 | 4.2 | 22.8 (C152) | 4.28 | FA C152 turned 23 deg against the host |
| `s3_m02_LaPb172` | +1 | +1 | 1066 | yes | 270 | 0.0096 | 0.04 | 3.15 / 3.16 / 3.17 (6) | 6 | 0.506, 0.55 | – | – | 2.3 | 6.5 (C200) | 4.21 | – |
| `s3_m02_LaPb172_V127` | +1 | +2 | 1058 | yes | 260 | 0.0100 | 0.05 | 3.15 / 3.16 / 3.17 (6) | 6 | – | 31.9 | 0.01 | 2.3 | 6.7 (C140) | 4.21 | – |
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
| `s3_m02_BaPb124` | +0 | +0 | 1066 | yes | 96 | 0.0096 | 0.04 | 3.35 / 3.40 / 3.43 (6) | 6 | 0.518, 0.73 | – | – | 0.8 | 1.8 (C224) | 4.23 | – |
| `s3_m02_BaPb124_V127` | +0 | +1 | 1058 | yes | 84 | 0.0083 | 0.11 | 3.27 / 3.35 / 3.39 (5) | 5 | – | 148.1 | 0.14 | 0.8 | 3.4 (C128) | 4.29 | – |
| `s3_m02_BaPb136` | +0 | +0 | 1066 | yes | 130 | 0.0085 | 0.05 | 3.33 / 3.38 / 3.43 (6) | 6 | 0.489, 0.76 | – | – | 1.4 | 1.9 (C140) | 4.25 | – |
| `s3_m02_BaPb136_V127` | +0 | +1 | 1058 | yes | 118 | 0.0089 | 0.06 | 3.30 / 3.34 / 3.38 (5) | 5 | – | 135.6 | 0.11 | 1.4 | 3.2 (C128) | 4.26 | – |
| `s3_m02_BaPb76` | +0 | +0 | 1066 | yes | 78 | 0.0100 | 0.06 | 3.37 / 3.38 / 3.39 (6) | 6 | 0.506, 0.56 | – | – | 0.5 | 1.9 (C80) | 4.30 | – |
| `s3_m02_BaPb76_V127` | +0 | +1 | 1058 | yes | 78 | 0.0098 | 0.06 | 3.37 / 3.39 / 3.40 (6) | 6 | – | -3.7 | 0.01 | 0.5 | 2.9 (C128) | 4.28 | – |
| `s3_m02_BaPb172` | +0 | +0 | 1066 | yes | 96 | 0.0099 | 0.04 | 3.36 / 3.38 / 3.40 (6) | 6 | 0.507, 0.56 | – | – | 2.5 | 1.5 (C140) | 4.29 | – |
| `s3_m02_BaPb172_V127` | +0 | +1 | 1058 | yes | 157 | 0.0100 | 0.03 | 3.36 / 3.39 / 3.41 (6) | 6 | – | -12.5 | 0.01 | 2.5 | 5.3 (C140) | 4.28 | – |
| `s3_m02_YPb124` | +1 | +1 | 1066 | yes | 103 | 0.0092 | 0.07 | 3.02 / 3.06 / 3.12 (6) | 6 | 0.465, 0.52 | – | – | 2.4 | 2.1 (C224) | 4.18 | – |
| `s3_m02_YPb124_V127` | +1 | +2 | 1058 | yes | 199 | 0.0098 | 0.36 | 2.88 / 2.98 / 3.04 (5) | 5 | – | 391.5 | 0.39 | 2.4 | 5.3 (C224) | 4.11 | – |
| `s3_m02_YPb136` | +1 | +1 | 1066 | yes | 702 | 0.0100 | 0.02 | 2.99 / 3.05 / 3.10 (6) | 6 | 0.545, 0.55 | – | – | 15.4 | 16.4 (C92) | 4.16 | unmatched FA turn 15 deg (C92) |
| `s3_m02_YPb136_V127` | +1 | +2 | 1058 | yes | 1152 | 0.0100 | 0.37 | 2.89 / 2.97 / 3.04 (5) | 5 | – | 369.8 | 0.36 | 15.4 | 31.9 (C92) | 4.06 | FA C92 turned 32 deg against the host; unmatched FA turn 15 deg (C92) |
| `s3_m02_YPb76` | +1 | +1 | 1066 | yes | 208 | 0.0100 | 0.03 | 3.02 / 3.05 / 3.07 (6) | 6 | 0.506, 0.53 | – | – | 1.2 | 4.4 (C152) | 4.18 | – |
| `s3_m02_YPb76_V127` | +1 | +2 | 1058 | yes | 217 | 0.0100 | 0.03 | 3.03 / 3.05 / 3.07 (6) | 6 | – | 36.1 | 0.01 | 1.2 | 5.1 (C152) | 4.19 | – |
| `s3_m02_YPb172` | +1 | +1 | 1066 | yes | 281 | 0.0098 | 0.06 | 3.04 / 3.05 / 3.06 (6) | 6 | 0.506, 0.54 | – | – | 2.3 | 6.9 (C200) | 4.10 | – |
| `s3_m02_YPb172_V127` | +1 | +2 | 1058 | yes | 246 | 0.0099 | 0.06 | 3.04 / 3.05 / 3.06 (6) | 6 | – | 41.7 | 0.01 | 2.3 | 6.8 (C200) | 4.11 | – |
| `s3_m02_AgPb124` | -1 | -1 | 1068 | yes | 341 | 0.0100 | 1.68 | 2.76 / 3.69 / 4.68 (6) | 3 | 0.608, 1.02 | – | – | 1.6 | 4.2 (C80) | 4.23 | substituent 1.68 A off the Pb site; 3 of 6 iodides within 3.6 A |
| `s3_m02_AgPb124_V127` | -1 | +0 | 1060 | yes | 228 | 0.0099 | 1.74 | 2.76 / 3.55 / 4.75 (5) | 3 | – | -240.0 | 0.07 | 1.6 | 4.8 (C128) | 4.24 | substituent 1.74 A off the Pb site; 3 of 5 iodides within 3.6 A |
| `s3_m02_AgPb136` | -1 | -1 | 1068 | yes | 1111 | 0.0100 | 1.72 | 2.76 / 3.72 / 4.80 (6) | 3 | 0.546, 1.11 | – | – | 38.9 | 26.8 (C92) | 4.24 | substituent 1.72 A off the Pb site; 3 of 6 iodides within 3.6 A; FA C92 turned 27 deg against the host; unmatched FA turn 39 deg (C92) |
| `s3_m02_AgPb136_V127` | -1 | +0 | 1060 | yes | 1136 | 0.0100 | 1.74 | 2.74 / 3.48 / 4.75 (5) | 3 | – | -193.1 | 2.90 | 38.9 | 20.3 (C40) | 4.23 | substituent 1.74 A off the Pb site; 3 of 5 iodides within 3.6 A; FA C40 turned 20 deg against the host; unmatched FA turn 39 deg (C92) |
| `s3_m02_AgPb76` | -1 | -1 | 1068 | yes | 297 | 0.0096 | 0.15 | 2.80 / 3.22 / 3.50 (6) | 6 | 0.503, 0.59 | – | – | 1.7 | 5.4 (C152) | 4.24 | – |
| `s3_m02_AgPb76_V127` | -1 | +0 | 1060 | yes | 298 | 0.0100 | 0.15 | 2.80 / 3.23 / 3.57 (6) | 6 | – | -7.7 | 0.05 | 1.7 | 5.2 (C152) | 4.26 | – |
| `s3_m02_AgPb172` | -1 | -1 | 1068 | yes | 348 | 0.0100 | 1.78 | 2.74 / 3.77 / 4.82 (6) | 3 | 0.506, 0.57 | – | – | 3.3 | 4.6 (C188) | 4.22 | substituent 1.78 A off the Pb site; 3 of 6 iodides within 3.6 A |
| `s3_m02_AgPb172_V127` | -1 | +0 | 1060 | yes | 358 | 0.0100 | 1.81 | 2.75 / 3.79 / 4.86 (6) | 3 | – | -25.4 | 0.03 | 3.3 | 4.7 (C188) | 4.21 | substituent 1.81 A off the Pb site; 3 of 6 iodides within 3.6 A |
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
| `s3_m02_InPb124` | +1 | +1 | 1068 | yes | 76 | 0.0097 | 0.13 | 3.03 / 3.23 / 3.51 (6) | 6 | 0.503, 0.59 | – | – | 0.9 | 0.5 (C212) | 4.30 | – |
| `s3_m02_InPb124_V127` | +1 | +2 | 1060 | yes | 83 | 0.0099 | 0.33 | 2.88 / 3.12 / 3.35 (5) | 5 | – | -84.1 | 0.30 | 0.9 | 2.7 (C128) | 4.29 | – |
| `s3_m02_InPb136` | +1 | +1 | 1068 | yes | 74 | 0.0098 | 0.10 | 2.99 / 3.21 / 3.39 (6) | 6 | 0.531, 0.56 | – | – | 0.9 | 0.4 (C92) | 4.30 | – |
| `s3_m02_InPb136_V127` | +1 | +2 | 1060 | yes | 71 | 0.0081 | 0.34 | 2.95 / 3.14 / 3.23 (5) | 5 | – | -64.4 | 0.42 | 0.9 | 2.9 (C128) | 4.29 | – |
| `s3_m02_InPb76` | +1 | +1 | 1068 | yes | 82 | 0.0092 | 0.03 | 3.11 / 3.21 / 3.25 (6) | 6 | 0.506, 0.56 | – | – | 0.4 | 0.6 (C212) | 4.29 | – |
| `s3_m02_InPb76_V127` | +1 | +2 | 1060 | yes | 75 | 0.0098 | 0.03 | 3.19 / 3.25 / 3.31 (6) | 6 | – | 6.2 | 0.01 | 0.4 | 2.8 (C128) | 4.29 | – |
| `s3_m02_InPb172` | +1 | +1 | 1068 | yes | 62 | 0.0100 | 0.10 | 3.08 / 3.25 / 3.41 (6) | 6 | 0.506, 0.56 | – | – | 0.5 | 0.5 (C200) | 4.30 | – |
| `s3_m02_InPb172_V127` | +1 | +2 | 1060 | yes | 49 | 0.0092 | 0.10 | 3.10 / 3.28 / 3.44 (6) | 6 | – | 1.6 | 0.01 | 0.5 | 2.8 (C128) | 4.28 | – |
| `s3_m02_ZnPb124` | +0 | +0 | 1068 | yes | 263 | 0.0096 | 0.96 | 2.64 / 3.20 / 4.31 (6) | 4 | 0.418, 0.85 | – | – | 2.8 | 4.4 (C80) | 3.96 | 4 of 6 iodides within 3.6 A |
| `s3_m02_ZnPb124_V127` | +0 | +1 | 1060 | yes | 315 | 0.0098 | 1.47 | 2.56 / 3.35 / 4.57 (5) | 3 | – | -223.6 | 1.11 | 2.8 | 5.1 (C128) | 4.24 | substituent 1.47 A off the Pb site; 3 of 5 iodides within 3.6 A |
| `s3_m02_ZnPb136` | +0 | +0 | 1068 | yes | 223 | 0.0100 | 1.59 | 2.54 / 3.57 / 4.66 (6) | 3 | 0.597, 1.31 | – | – | 45.9 | 3.2 (C92) | 4.25 | substituent 1.59 A off the Pb site; 3 of 6 iodides within 3.6 A; unmatched FA turn 46 deg (C104) |
| `s3_m02_ZnPb136_V127` | +0 | +1 | 1060 | yes | 1306 | 0.0100 | 2.87 | 2.60 / 3.80 / 5.63 (5) | 3 | – | -410.7 | 3.75 | 45.9 | 45.8 (C104) | 4.22 | substituent 2.87 A off the Pb site; 3 of 5 iodides within 3.6 A; FA C104 turned 46 deg against the host; unmatched FA turn 46 deg (C104) |
| `s3_m02_ZnPb76` | +0 | +0 | 1068 | yes | 905 | 0.0099 | 2.81 | 2.60 / 4.09 / 5.62 (6) | 3 | 0.506, 0.60 | – | – | 2.6 | 16.9 (C200) | 4.25 | substituent 2.81 A off the Pb site; 3 of 6 iodides within 3.6 A |
| `s3_m02_ZnPb76_V127` | +0 | +1 | 1060 | yes | 892 | 0.0100 | 2.80 | 2.60 / 4.10 / 5.63 (6) | 3 | – | -10.7 | 0.01 | 2.6 | 16.8 (C200) | 4.26 | substituent 2.80 A off the Pb site; 3 of 6 iodides within 3.6 A |
| `s3_m02_ZnPb172` | +0 | +0 | 1068 | yes | 650 | 0.0100 | 2.64 | 2.61 / 4.05 / 5.57 (6) | 3 | 0.506, 0.57 | – | – | 6.7 | 23.3 (C152) | 4.23 | substituent 2.64 A off the Pb site; 3 of 6 iodides within 3.6 A; FA C152 turned 23 deg against the host |
| `s3_m02_ZnPb172_V127` | +0 | +1 | 1060 | yes | 624 | 0.0099 | 2.66 | 2.60 / 4.07 / 5.59 (6) | 3 | – | -14.3 | 0.02 | 6.7 | 23.3 (C152) | 4.23 | substituent 2.66 A off the Pb site; 3 of 6 iodides within 3.6 A; FA C152 turned 23 deg against the host |


## Reading the table

- Displacement: of the substituent from the relaxed-host position of the Pb it replaces. M–I: to the iodides that are the six neighbours of that Pb in the relaxed host (five in a first-shell cell with the vacancy, where I127 is one of the six).
- I127 along 124→136 (dopant-alone cells): fraction t of the vector from the atom on site 124 to the atom on site 136, and the distance of I127 from that axis. For far cells it is the host value within rounding.
- Shift D+V against D: distance between the substituent in the cell with the vacancy and the substituent in the dopant-alone cell of the same site.
- Unmatched FA turn: the rotation of an FA in D+V that is not the product of its rotations in D and in the archived vacancy cell, over the FA within 6 Å of the site or of I127; listed above 10°. FA rotation against the host is listed above 20°.
- The potential-level E_b are given so that an odd single point can be spotted. In tranche 2 the potential had the sign of Na right and put Bi below Sr where DFT put it above.
- Flags ('unusual'): not converged; substituent more than 1.0 Å from the Pb site; fewer than all of the host's iodide neighbours within 3.6 Å; FA rotation above 20°; unmatched FA turn above 10°; I–I below 3.6 Å; an atom within 1.2 Å of the vacant site.
