# CL_TWO_MINIMA_INPUTS: pw.x inputs for the DFT single points of section 6 of CL_TWO_MINIMA_MACE.md

Date: 2026-11-27. Input files only: **no DFT and no relaxation was run**; nothing here changes the evaluation E. Script `r14_cl_inputs.py`; details per file in `cl_inputs.json` (both attached).

## What was written

- **Twelve inputs** in `cl_two_minima_inputs.tar.gz`, with `SHA256SUMS.txt` inside: five decisive (the relaxed other Cl position of the five cells in which MACE finds two positions) and seven probing (the constructed, unrelaxed collapsed start of one bridging cell per host).
- **Procedure, as for the m06 repair inputs.** Each file is the archived input of the corresponding D+V cell (`raw/s2_<host>_Cl<site>o0_vac.in.gz`) with the rows of `ATOMIC_POSITIONS` replaced by the new positions (the stored geometry, 1e-8 Å, in the archived row format). Species order, cell and all settings are unchanged; `tot_charge = 1.0` and 232 atoms in all twelve.
- **This time each input has its own `prefix`, equal to its file name stem** (for example `prefix = 's2y_m02_Cl125_collB'` in `s2y_m02_Cl125_collB.in`). The `prefix` line is therefore the one changed line outside `ATOMIC_POSITIONS`; no other line differs from the archived input (asserted in the script). `outdir = './tmp'` and `pseudo_dir = '/data/pseudo'` are the archived ones.
- **Formatter control.** The position replacement applied to the archived relaxed geometry of each of the twelve cells gives back the archived input byte for byte (12 of 12).
- **Fixed atoms** of every new geometry are bitwise at their archived positions (asserted); the changed rows are a subset of the free atoms. For the seven probing starts exactly three rows change (Pb_a, Pb_b, Cl), as constructed.

## Which energies already exist

For all twelve cells the archived position is the archived D+V cell itself, whose DFT single point is in the c3b archive (one `!` line, `JOB DONE`, checked). **No new single point is needed for any archived position**; only the twelve new geometries below need one.

| cell | archived single point (already computed; no new one needed) |
|---|---|
| m02 Cl X125 | `s2_m02_Cl125o0_vac.out.gz` |
| m26 Cl X53 | `s2_m26_Cl53o0_vac.out.gz` |
| m22 Cl X90 | `s2_m22_Cl90o0_vac.out.gz` |
| m22 Cl X125 | `s2_m22_Cl125o0_vac.out.gz` |
| m23 Cl X126 | `s2_m23_Cl126o0_vac.out.gz` |
| m02 Cl X49 | `s2_m02_Cl49o0_vac.out.gz` |
| m12 Cl X125 | `s2_m12_Cl125o0_vac.out.gz` |
| m16 Cl X126 | `s2_m16_Cl126o0_vac.out.gz` |
| m22 Cl X137 | `s2_m22_Cl137o0_vac.out.gz` |
| m23 Cl X137 | `s2_m23_Cl137o0_vac.out.gz` |
| m26 Cl X125 | `s2_m26_Cl125o0_vac.out.gz` |
| m32 Cl X137 | `s2_m32_Cl137o0_vac.out.gz` |

## The inputs

| file | archived input it derives from | which position | changed lines (position rows + prefix) | MACE energy against the archived cell (meV) | what the single point decides |
|---|---|---|---|---|---|
| `s2y_m02_Cl125_collB.in` | `s2_m02_Cl125o0_vac.in.gz` | relaxed other position: collapsed, s = 1.00 A (archived: bridging, s = 0.44 A) | 60 (59 + 1) | -5.30 | E_DFT(other position) - E_DFT(archived position) of the same cell: whether DFT separates the two Cl positions that MACE finds degenerate |
| `s2y_m26_Cl53_bridgeB.in` | `s2_m26_Cl53o0_vac.in.gz` | relaxed other position: bridging, s = 0.22 A (archived: collapsed, s = 1.05 A) | 61 (60 + 1) | -2.13 | E_DFT(other position) - E_DFT(archived position) of the same cell: whether DFT separates the two Cl positions that MACE finds degenerate |
| `s2y_m22_Cl90_collB.in` | `s2_m22_Cl90o0_vac.in.gz` | relaxed other position: collapsed, s = 0.73 A (archived: bridging, s = -0.15 A) | 59 (58 + 1) | -3.74 | E_DFT(other position) - E_DFT(archived position) of the same cell: whether DFT separates the two Cl positions that MACE finds degenerate |
| `s2y_m22_Cl125_collB.in` | `s2_m22_Cl125o0_vac.in.gz` | relaxed other position: towards Pb_a, s = 0.68 A (archived: bridging, s = -0.41 A) | 60 (59 + 1) | +19.51 | E_DFT(other position) - E_DFT(archived position) of the same cell: whether DFT separates the two Cl positions that MACE finds unseparated (19.5 meV apart, no barrier) |
| `s2y_m23_Cl126_bridgeB.in` | `s2_m23_Cl126o0_vac.in.gz` | relaxed other position: bridging, s = 0.41 A (archived: collapsed, s = 0.95 A) | 60 (59 + 1) | +1.15 | E_DFT(other position) - E_DFT(archived position) of the same cell: whether DFT separates the two Cl positions that MACE finds degenerate |
| `s2y_m02_Cl49_collB_start.in` | `s2_m02_Cl49o0_vac.in.gz` | constructed collapsed start, NOT relaxed: s = 0.91 A (archived: bridging, s = 0.34 A; returned to s = 0.47 A in MACE) | 4 (3 + 1) | +49.78 | upper bound: a DFT energy below that of the archived cell would prove a lower collapsed arrangement in DFT where MACE has none; above it proves nothing |
| `s2y_m12_Cl125_collB_start.in` | `s2_m12_Cl125o0_vac.in.gz` | constructed collapsed start, NOT relaxed: s = 0.83 A (archived: bridging, s = -0.23 A; returned to s = -0.20 A in MACE) | 4 (3 + 1) | +58.17 | upper bound: a DFT energy below that of the archived cell would prove a lower collapsed arrangement in DFT where MACE has none; above it proves nothing |
| `s2y_m16_Cl126_collB_start.in` | `s2_m16_Cl126o0_vac.in.gz` | constructed collapsed start, NOT relaxed: s = 0.97 A (archived: bridging, s = 0.60 A; returned to s = 0.84 A in MACE) | 4 (3 + 1) | +31.97 | upper bound: a DFT energy below that of the archived cell would prove a lower collapsed arrangement in DFT where MACE has none; above it proves nothing |
| `s2y_m22_Cl137_collB_start.in` | `s2_m22_Cl137o0_vac.in.gz` | constructed collapsed start, NOT relaxed: s = 0.96 A (archived: bridging, s = 0.15 A; returned to s = 0.27 A in MACE) | 4 (3 + 1) | +64.95 | upper bound: a DFT energy below that of the archived cell would prove a lower collapsed arrangement in DFT where MACE has none; above it proves nothing |
| `s2y_m23_Cl137_collB_start.in` | `s2_m23_Cl137o0_vac.in.gz` | constructed collapsed start, NOT relaxed: s = 0.95 A (archived: bridging, s = 0.27 A; returned to s = 0.36 A in MACE) | 4 (3 + 1) | +50.95 | upper bound: a DFT energy below that of the archived cell would prove a lower collapsed arrangement in DFT where MACE has none; above it proves nothing |
| `s2y_m26_Cl125_collB_start.in` | `s2_m26_Cl125o0_vac.in.gz` | constructed collapsed start, NOT relaxed: s = 0.95 A (archived: bridging, s = 0.46 A; returned to s = 0.62 A in MACE) | 4 (3 + 1) | +19.90 | upper bound: a DFT energy below that of the archived cell would prove a lower collapsed arrangement in DFT where MACE has none; above it proves nothing |
| `s2y_m32_Cl137_collB_start.in` | `s2_m32_Cl137o0_vac.in.gz` | constructed collapsed start, NOT relaxed: s = 0.96 A (archived: bridging, s = 0.28 A; returned to s = 0.40 A in MACE) | 4 (3 + 1) | +30.64 | upper bound: a DFT energy below that of the archived cell would prove a lower collapsed arrangement in DFT where MACE has none; above it proves nothing |

- **Decisive five.** For each cell, E_DFT(new) − E_DFT(archived) compares the two Cl positions of one cell with everything else archived. The D, V and host energies cancel in that difference, so it is also the change of the fixed-geometry E_b of that quartet if the other position were taken.
- **Probing seven.** These geometries are not relaxed; each gives only an upper bound on the energy of a collapsed arrangement in that cell. They were chosen as the bridging cell of each host whose collapsed start costs least in MACE among the cells that returned.

## sha256

```
33273c1ca8fba1bc6432e133447808e7429cc2c4f50b6feaba4cdbe31583bc1a  s2y_m02_Cl125_collB.in
cff94123beea222c190c1906494f44e3bcfd0619b57c8fbcaf3f9fd99f407ad4  s2y_m26_Cl53_bridgeB.in
dc006c1e057977809d2b977e12086e9e473214f2e2ad9dbc854065e8fe8528d7  s2y_m22_Cl90_collB.in
8ef543fc59481b114a0caa921991405bbadf36bf7031cabc496f753bbdda48ef  s2y_m22_Cl125_collB.in
658d835c8fab33c9f2bae46f64226235686329517545b02216276022455a9e82  s2y_m23_Cl126_bridgeB.in
f58f8e0a9ef57c01f065a41fa492a562a9ae2b4466f82927604b105f8bc77cb9  s2y_m02_Cl49_collB_start.in
a83050916547ec5059f30ead76eeb7e933f08fffb9df7aaff4c5563ae86865fa  s2y_m12_Cl125_collB_start.in
c6bdb8e6e026fb1546cb1fee7f960c3b346584af62d524462df45f49325e71cc  s2y_m16_Cl126_collB_start.in
8521b9f6b6e615b15c6514596225ea1eb5d771d258d39e2a5089495c956908df  s2y_m22_Cl137_collB_start.in
3efccda415fedd55660714ca5b8b56b574649cd430f9cec14b14d0749a3f9f67  s2y_m23_Cl137_collB_start.in
9ca79608ba07e57f5dd99ac6cf5abd494173bce67b87b95a4787ed5ad73a2726  s2y_m26_Cl125_collB_start.in
122c0d8b3db0524072101e065318c4862615af2b6576c96fb8012e010f5c2cbf  s2y_m32_Cl137_collB_start.in
```

## Not done

- No DFT calculation; no relaxation; no MACE evaluation in this step.
- No inputs for the archived positions (their single points exist).
- No inputs for the reverse test of the five collapsed cells' constructed starts, nor for the other 43 bridging cells' collapsed starts; section 6 of `CL_TWO_MINIMA_MACE.md` lists only the twelve geometries above.
- The inputs were not parsed by pw.x or by the project's `scripts/47` input checker; their identity with the archived inputs outside the changed lines is shown by the line comparison only.
- Nothing was committed or pushed. No step was held by the platform in this follow-up.
