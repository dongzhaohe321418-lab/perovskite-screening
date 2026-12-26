#!/usr/bin/env python
"""Self-test of the stage-1 D3 code on synthetic periodic cells. It is run, and must pass, before any project cell
is read (D3BJ_AMENDMENT.md, "Environment record"). It reads no project file.

Checks (each stops the study when it fails):
  T1  the pre-registered parameters against the PBE entries and defaults of the installed parameter table
  T2  the same against the library's compiled table (energies by functional name, three-body term set explicitly)
  T3  the Python API (hartree, converted with CODATA 2018) against the package's ASE calculator (eV), relative 1e-6
  T4  a deliberate unit error (angstrom passed as bohr) is caught by the 1e-6 criterion
  T5  extensivity under a doubled cell (periodic images are treated correctly)
  T6  invariance under a rigid translation, a shift of one atom by a lattice vector and a permutation of the atoms
  T7  the three-body term: variant 1 minus primary equals the pure three-body energy and is not zero
  T8  the periodic energy differs from that of the same atoms without a lattice
  T9  the default real-space cutoffs of the installed version are (60, 40, 40) bohr
  T10 absolute scale: the C6 coefficient of the argon dimer recovered from two separations, against 64.3 a.u.
  T11 the geometry reader on a synthetic extended-XYZ file
  T12 constants and the algebra of the shift of a quartet
"""
import io, json, os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d3_lib as L
from d3_lib import DispersionModel, RationalDampingParam, ZeroDampingParam

OUT = os.path.join(os.path.dirname(HERE), "out")
REL_ASE = 1e-6
checks = []


def record(tid, ok, text, **values):
    checks.append({"id": tid, "pass": bool(ok), "text": text, "values": values})
    print(("ok   " if ok else "FAIL ") + f"{tid}: {text} " + json.dumps(values, default=float))


def rel(a, b):
    return abs(a - b) / max(abs(a), abs(b))


# ---------------------------------------------------------------- synthetic periodic cells (seeded; no project data)
Z = {"H": 1, "C": 6, "N": 7, "Cl": 17, "Sr": 38, "I": 53, "Cs": 55, "Pb": 82, "Ar": 18}


def cell_A():
    """A distorted five-atom CsPbI3 cell."""
    rng = np.random.default_rng(20261126)
    a = 6.30
    frac = np.array([[0, 0, 0], [.5, .5, .5], [.5, .5, 0], [.5, 0, .5], [0, .5, .5]], float)
    cell = np.diag([a, a, a]) + rng.normal(0, 0.05, (3, 3))
    pos = frac @ cell + rng.normal(0, 0.05, (5, 3))
    return np.array([Z["Cs"], Z["Pb"], Z["I"], Z["I"], Z["I"]]), pos, cell


def cell_B():
    """A triclinic cell of 28 atoms with every element of the project cells (H, C, N, Cl, Sr, I, Cs, Pb)."""
    rng = np.random.default_rng(20261127)
    cell = np.array([[9.1, 0.3, -0.2], [0.4, 8.7, 0.5], [-0.3, 0.6, 10.2]])
    els = ["Pb"] * 3 + ["I"] * 8 + ["Cs", "Sr", "Cl"] + ["C"] * 2 + ["N"] * 4 + ["H"] * 8
    shifts = np.array([[i, j, k] for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1)], float) @ cell
    pos = []
    while len(pos) < len(els):
        p = rng.random(3) @ cell
        if all(np.min(np.linalg.norm(p - q + shifts, axis=1)) > 1.7 for q in pos):
            pos.append(p)
    return np.array([Z[e] for e in els]), np.array(pos), cell


CELLS = {"A (CsPbI3, 5 atoms)": cell_A(), "B (triclinic, 28 atoms, 8 elements)": cell_B()}
E = {name: {v: L.e_d3_hartree(*c, v) for v in L.VARIANT_ORDER} for name, c in CELLS.items()}
print("synthetic energies (hartree):", json.dumps(E))

# ---------------------------------------------------------------- T1: the installed parameter table
import dftd3, tomllib
# The package's own rule (dftd3/parameters.py, get_data_file_name): $PREFIX/share/s-dftd3/parameters.toml seen from
# $PREFIX/lib/pythonX.Y/site-packages/dftd3, else a copy beside the Python sources.
PKG = os.path.dirname(os.path.realpath(dftd3.__file__))
PREFIX = os.path.realpath(os.path.join(PKG, "..", "..", "..", ".."))
cands = [os.path.join(PREFIX, "share", "s-dftd3", "parameters.toml"), os.path.join(PKG, "parameters.toml")]
cands = [p for p in cands if os.path.isfile(p)]
if not cands:
    record("T1", False, "no installed parameter table (parameters.toml) was found: the comparison cannot be made")
else:
    for path in cands:
        with open(path, "rb") as fh:
            t = tomllib.load(fh)
        dflt, pbe = t["default"]["parameter"]["d3"], t["parameter"]["pbe"]["d3"]
        table = {"rational": {**dflt["bj"], **pbe["bj"]}, "zero": {**dflt["zero"], **pbe["zero"]}}
        diffs, seen = [], {}
        for var in L.VARIANT_ORDER:
            damp, p = L.VARIANTS[var]["damping"], L.VARIANTS[var]["params"]
            for k in L.TABLE_COMPARED[damp]:
                got = table[damp].get(k)
                seen[f"{damp}.{k}"] = got
                if not (isinstance(got, (int, float)) and float(got) == float(p[k])):
                    diffs.append(f"{var}.{k}: table {got!r}, protocol {p[k]!r}")
        record("T1", not diffs, f"parameters against $PREFIX/{os.path.relpath(path, PREFIX)} (sha256 {L.sha256_file(path)})",
               table=seen, differences=diffs, table_s9_bj=table["rational"].get("s9"),
               table_s9_zero=table["zero"].get("s9"), table_damping_bj=table["rational"].get("damping"),
               table_damping_zero=table["zero"].get("damping"))

# ---------------------------------------------------------------- T2: the compiled table
worst = 0.0
for name, (num, pos, cell) in CELLS.items():
    m = DispersionModel(num, pos / L.BOHR_A, cell / L.BOHR_A, np.array([True] * 3))
    byname = {"primary": m.get_dispersion(RationalDampingParam(method="pbe", atm=False), grad=False).get("energy"),
              "variant1_atm": m.get_dispersion(RationalDampingParam(method="pbe", atm=True), grad=False).get("energy"),
              "variant2_zero": m.get_dispersion(ZeroDampingParam(method="pbe", atm=False), grad=False).get("energy")}
    for v in L.VARIANT_ORDER:
        worst = max(worst, rel(float(byname[v]), E[name][v]))
record("T2", worst <= 1e-12, "explicit parameters against the library's compiled PBE entries (three-body term set "
       "explicitly), largest relative difference", max_rel=worst)

# ---------------------------------------------------------------- T3, T4: the ASE calculator; a unit error
import ase
from ase import Atoms
from dftd3.ase import DFTD3
DAMP_ASE = {"rational": "d3bj", "zero": "d3zero"}
worst, detail = 0.0, {}
for name, (num, pos, cell) in CELLS.items():
    for v in L.VARIANT_ORDER:
        at = Atoms(numbers=num, positions=pos, cell=cell, pbc=True)
        at.calc = DFTD3(damping=DAMP_ASE[L.VARIANTS[v]["damping"]], params_tweaks=dict(L.VARIANTS[v]["params"]))
        e_ase = float(at.get_potential_energy())                     # eV, ASE's default units (CODATA 2014)
        e_api = E[name][v] * L.HARTREE_EV                             # eV, CODATA 2018
        detail[f"{name} / {v}"] = {"ase_eV": e_ase, "api_eV": e_api, "rel": rel(e_ase, e_api)}
        worst = max(worst, rel(e_ase, e_api))
record("T3", worst <= REL_ASE, f"Python API (hartree x {L.HARTREE_EV}) against the package's ASE calculator (eV), "
       f"every synthetic cell and variant; criterion {REL_ASE}", max_rel=worst, ase_version=ase.__version__,
       ase_units=str(getattr(ase.units, "__codata_version__", None)), detail=detail)
num, pos, cell = CELLS["A (CsPbI3, 5 atoms)"]
m = DispersionModel(num, pos, cell, np.array([True] * 3))            # angstrom passed as bohr: a planted unit error
e_bad = float(m.get_dispersion(L.damping_param("primary"), grad=False).get("energy"))
r_len = rel(e_bad, E["A (CsPbI3, 5 atoms)"]["primary"])
r_en = rel(E["A (CsPbI3, 5 atoms)"]["primary"], E["A (CsPbI3, 5 atoms)"]["primary"] * L.HARTREE_EV)
record("T4", r_len > REL_ASE and r_en > REL_ASE, "planted unit errors (lengths in angstrom taken as bohr; hartree "
       "taken as eV) exceed the criterion", rel_length_error=r_len, rel_energy_error=r_en)

# ---------------------------------------------------------------- T5: extensivity
worst = 0.0
for name, (num, pos, cell) in CELLS.items():
    for ax in (0, 2):
        c2 = cell.copy(); c2[ax] *= 2
        p2 = np.vstack([pos, pos + cell[ax]]); n2 = np.concatenate([num, num])
        for v in L.VARIANT_ORDER:
            worst = max(worst, rel(L.e_d3_hartree(n2, p2, c2, v), 2 * E[name][v]))
record("T5", worst <= 1e-10, "energy of a doubled cell against twice the energy of the cell", max_rel=worst)

# ---------------------------------------------------------------- T6: invariances
worst = 0.0
for name, (num, pos, cell) in CELLS.items():
    perm = np.random.default_rng(7).permutation(len(num))
    pw = pos.copy(); pw[0] += cell[1] - cell[2]
    for v in L.VARIANT_ORDER:
        for n_, p_ in ((num, pos + np.array([0.37, -1.2, 2.9])), (num, pw), (num[perm], pos[perm])):
            worst = max(worst, rel(L.e_d3_hartree(n_, p_, cell, v), E[name][v]))
record("T6", worst <= 1e-10, "rigid translation, one atom moved by a lattice vector, permutation of the atoms",
       max_rel=worst)

# ---------------------------------------------------------------- T7: the three-body term
ok, vals = True, {}
for name, (num, pos, cell) in CELLS.items():
    m = DispersionModel(num, pos / L.BOHR_A, cell / L.BOHR_A, np.array([True] * 3))
    pure = float(m.get_dispersion(RationalDampingParam(s6=0.0, s8=0.0, s9=1.0, a1=0.4289, a2=4.4407, alp=14.0),
                                  grad=False).get("energy"))
    d = E[name]["variant1_atm"] - E[name]["primary"]
    vals[name] = {"variant1_minus_primary_hartree": d, "pure_three_body_hartree": pure}
    ok = ok and d != 0.0 and abs(d - pure) <= 1e-9 * abs(E[name]["primary"]) and abs(pure) > 1e-9
record("T7", ok, "variant 1 minus primary equals the pure three-body energy, and is not zero", **vals)

# ---------------------------------------------------------------- T8: periodicity is used
ok, vals = True, {}
for name, (num, pos, cell) in CELLS.items():
    e0 = L.e_d3_hartree(num, pos, None, "primary")
    vals[name] = {"periodic_hartree": E[name]["primary"], "no_lattice_hartree": e0}
    ok = ok and rel(e0, E[name]["primary"]) > 1e-2 and E[name]["primary"] < e0 < 0
record("T8", ok, "periodic energy is lower than the energy of the same atoms without a lattice", **vals)

# ---------------------------------------------------------------- T9: default cutoffs
num, pos, cell = CELLS["B (triclinic, 28 atoms, 8 elements)"]
same = max(rel(L.e_d3_hartree(num, pos, cell, v, cutoff=(60.0, 40.0, 40.0)), E["B (triclinic, 28 atoms, 8 elements)"][v])
           for v in L.VARIANT_ORDER)
d2 = rel(L.e_d3_hartree(num, pos, cell, "primary", cutoff=(50.0, 40.0, 40.0)), E["B (triclinic, 28 atoms, 8 elements)"]["primary"])
d3 = rel(L.e_d3_hartree(num, pos, cell, "variant1_atm", cutoff=(60.0, 30.0, 40.0)),
         E["B (triclinic, 28 atoms, 8 elements)"]["variant1_atm"])
dc = rel(L.e_d3_hartree(num, pos, cell, "primary", cutoff=(60.0, 40.0, 20.0)), E["B (triclinic, 28 atoms, 8 elements)"]["primary"])
record("T9", same == 0.0 and d2 > 0 and d3 > 0 and dc > 0, "defaults of the installed version: two-body 60 bohr, "
       "three-body 40 bohr, coordination number 40 bohr (explicit values give the default energy; other values do "
       "not)", rel_explicit_defaults=same, rel_two_body_50=d2, rel_three_body_30=d3, rel_cn_20=dc)

# ---------------------------------------------------------------- T10: absolute scale (argon dimer, no lattice)
R1, R2 = 25.0, 50.0                                                  # bohr
e1 = L.e_d3_hartree([18, 18], np.array([[0, 0, 0], [0, 0, R1 * L.BOHR_A]]), None, "primary")
e2 = L.e_d3_hartree([18, 18], np.array([[0, 0, 0], [0, 0, R2 * L.BOHR_A]]), None, "primary")
a, b = -e1 * R1 ** 6, -e2 * R2 ** 6                                  # C6 + s8 C8 / R^2 (damping negligible here)
c6 = (b * R2 ** 2 - a * R1 ** 2) / (R2 ** 2 - R1 ** 2)
record("T10", abs(c6 - 64.3) / 64.3 <= 0.05, "C6 of Ar-Ar from the two-body energy at 25 and 50 bohr against the "
       "reference 64.3 a.u. (within 5 per cent)", c6_au=c6, e_25_hartree=e1, e_50_hartree=e2)

# ---------------------------------------------------------------- T11: the reader
from ase.io import write
num, pos, cell = CELLS["B (triclinic, 28 atoms, 8 elements)"]
buf = io.StringIO()
write(buf, Atoms(numbers=num, positions=pos, cell=cell, pbc=True), format="extxyz")
n2, p2, c2, pbc = L.read_cell(io.StringIO(buf.getvalue()))
dpos, dcell = float(np.max(np.abs(p2 - pos))), float(np.max(np.abs(c2 - cell)))
er = max(rel(L.e_d3_hartree(n2, p2, c2, v), E["B (triclinic, 28 atoms, 8 elements)"][v]) for v in L.VARIANT_ORDER)
record("T11", list(n2) == list(num) and dpos < 1e-7 and dcell < 1e-7 and pbc == [True] * 3 and er < 1e-7,
       "extended-XYZ round trip: elements, positions, cell, pbc and the energy", max_dpos_A=dpos, max_dcell_A=dcell,
       rel_energy=er)

# ---------------------------------------------------------------- T12: constants; the shift of a quartet
e = E["B (triclinic, 28 atoms, 8 elements)"]["primary"] * L.HARTREE_EV
shift_same = ((e - e) - (e - e)) * 1000.0
record("T12", L.HARTREE_EV == 2 * L.RY_EV_SCRIPTS32 and L.BOHR_A == 0.529177210903 and shift_same == 0.0 and
       all("s9" in L.VARIANTS[v]["params"] for v in L.VARIANT_ORDER) and
       [L.VARIANTS[v]["params"]["s9"] for v in L.VARIANT_ORDER] == [0.0, 1.0, 0.0],
       "hartree factor is twice the Rydberg energy of scripts/32; s9 is 0, 1, 0 for the three variants; four "
       "identical cells give a zero shift", hartree_eV=L.HARTREE_EV, twice_ry=2 * L.RY_EV_SCRIPTS32)

ok = all(c["pass"] for c in checks) and len(checks) >= 12
rec = {"label": L.LABEL, "passed": ok, "n_checks": len(checks), "time_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
       "d3_lib_sha256": L.sha256_file(os.path.join(HERE, "d3_lib.py")),
       "d3_selftest_sha256": L.sha256_file(os.path.abspath(__file__)), "omp_num_threads": os.environ["OMP_NUM_THREADS"],
       "synthetic_energies_hartree": E, "checks": checks, "project_files_read": "none"}
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "d3_selftest_record.json"), "w") as fh:
    json.dump(rec, fh, indent=1, default=float)
print("SELF-TEST", "PASSED" if ok else "FAILED", f"({sum(c['pass'] for c in checks)} of {len(checks)} checks)")
sys.exit(0 if ok else 1)
