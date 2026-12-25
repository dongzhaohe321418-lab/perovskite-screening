#!/usr/bin/env python
"""Stage 1 of the fixed-geometry D3 sensitivity study: E_D3 of every one of the 544 cells of the private c3b
archive, at its archived relaxed geometry (cells/<work id>/relaxed.extxyz of c3b/structures.tar.gz), for the three
pre-registered variants. Periodic in three directions; no atom is moved and no cell is changed.

It runs only after d3_selftest.py has passed with the d3_lib.py that is used here (the record is checked). One
process, four threads. It reads from the private root: c3b/structures.tar.gz (geometries), c3b/raw/<label>.in.gz
(the pw.x input, to confirm that the archived geometry is the one the single point was computed at) and the
geometry hashes of c3b/records/<work id>.json. It reads no energy.

usage: d3_compute.py <private root> <output json>
"""
import gzip, hashlib, io, json, os, re, sys, tarfile, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d3_lib as L
import numpy as np
from ase.data import chemical_symbols, atomic_numbers

root, out_path = sys.argv[1], sys.argv[2]
with open(os.path.join(os.path.dirname(HERE), "out", "d3_selftest_record.json")) as fh:
    st = json.load(fh)
if st.get("passed") is not True or st.get("d3_lib_sha256") != L.sha256_file(os.path.join(HERE, "d3_lib.py")):
    sys.exit("STOP: the self-test has not passed with this d3_lib.py; no project cell is read")

POS_TOL_A, CELL_TOL_A = 1e-7, 1e-10          # extended XYZ holds 8 decimals, the pw.x input 10 (positions)
MEMBER = re.compile(r"cells/(s2_m\d\d_[A-Za-z0-9_]+)/relaxed\.extxyz")


def pw_input_geometry(path):
    """(symbols, positions in angstrom, cell in angstrom) of a pw.x input written with both cards in angstrom."""
    with gzip.open(path, "rt") as fh:
        lines = fh.read().split("\n")
    nat = int(next(re.search(r"nat\s*=\s*(\d+)", ln).group(1) for ln in lines if re.search(r"\bnat\s*=", ln)))
    ic = next(i for i, ln in enumerate(lines) if ln.strip().startswith("CELL_PARAMETERS"))
    ip = next(i for i, ln in enumerate(lines) if ln.strip().startswith("ATOMIC_POSITIONS"))
    if "angstrom" not in lines[ic] or "angstrom" not in lines[ip]:
        raise ValueError("cards are not in angstrom")
    cell = np.array([[float(x) for x in lines[ic + 1 + k].split()[:3]] for k in range(3)])
    sym, pos = [], []
    for ln in lines[ip + 1:ip + 1 + nat]:
        t = ln.split()
        sym.append(re.match(r"[A-Za-z]+", t[0]).group(0))
        pos.append([float(x) for x in t[1:4]])
    return sym, np.array(pos), cell


done = {}
if os.path.exists(out_path):                                   # a restart continues; nothing is recomputed
    with open(out_path) as fh:
        prev = json.load(fh)
    if prev.get("d3_lib_sha256") == st["d3_lib_sha256"]:
        done = prev.get("cells", {})
arch = os.path.join(root, "c3b", "structures.tar.gz")
arch_sha = L.sha256_file(arch)
t0 = time.time()
with tarfile.open(arch, "r:gz") as tf:
    members = sorted((m for m in tf.getmembers() if MEMBER.fullmatch(m.name)), key=lambda m: m.name)
    if len(members) != 544:
        sys.exit(f"STOP: {len(members)} relaxed geometries in the archive, 544 expected")
    for i, m in enumerate(members):
        wid = MEMBER.fullmatch(m.name).group(1)
        if wid in done:
            continue
        data = tf.extractfile(m).read()
        num, pos, cell, pbc = L.read_cell(io.StringIO(data.decode()))
        label = wid.replace("p0_", "o0_")
        sym, ipos, icell = pw_input_geometry(os.path.join(root, "c3b", "raw", f"{label}.in.gz"))
        with open(os.path.join(root, "c3b", "records", f"{wid}.json")) as fh:
            rec = json.load(fh)
        gsha = rec.get("geometry_sha256") if isinstance(rec.get("geometry_sha256"), dict) else {}
        fsha = rec.get("sha256") if isinstance(rec.get("sha256"), dict) else {}
        geo = {"n_atoms_input": len(sym), "elements_equal": [atomic_numbers[s] for s in sym] == [int(z) for z in num],
               "max_dpos_A": float(np.max(np.abs(ipos - pos))) if ipos.shape == pos.shape else None,
               "max_dcell_A": float(np.max(np.abs(icell - cell)))}
        if not (geo["elements_equal"] and geo["max_dpos_A"] is not None and geo["max_dpos_A"] <= POS_TOL_A and
                geo["max_dcell_A"] <= CELL_TOL_A and pbc == [True, True, True]):
            sys.exit(f"STOP: {wid}: the archived geometry is not the geometry of the pw.x input: {geo}, pbc {pbc}")
        tc = time.time()
        e = L.e_d3_all(num, pos, cell)
        counts = {}
        for z in num:
            counts[chemical_symbols[int(z)]] = counts.get(chemical_symbols[int(z)], 0) + 1
        done[wid] = {"label": label, "n_atoms": int(len(num)), "composition": dict(sorted(counts.items())),
                     "relaxed_extxyz_sha256": hashlib.sha256(data).hexdigest(),
                     "record_sha256_keys": {k: v for k, v in fsha.items() if "relaxed" in k},
                     "record_geometry_sha256": {k: v for k, v in gsha.items() if "relaxed" in k},
                     "volume_A3": float(abs(np.linalg.det(cell))), "pbc_in_file": pbc, "geometry_vs_pw_input": geo,
                     "E_D3_hartree": e, "E_D3_eV": {v: x * L.HARTREE_EV for v, x in e.items()},
                     "seconds": round(time.time() - tc, 3)}
        if len(done) % 16 == 0 or len(done) == 544:
            tmp = out_path + ".tmp"
            with open(tmp, "w") as fh:
                json.dump({"label": L.LABEL, "d3_lib_sha256": st["d3_lib_sha256"], "structures_tar_gz_sha256": arch_sha,
                           "hartree_eV": L.HARTREE_EV, "bohr_angstrom": L.BOHR_A, "n_cells": len(done),
                           "pos_tol_A": POS_TOL_A, "cell_tol_A": CELL_TOL_A, "cells": done}, fh, indent=1)
            os.replace(tmp, out_path)
            print(f"{len(done)} of 544 cells; {time.time() - t0:.0f} s; last {wid} {done[wid]['seconds']} s", flush=True)
print("done:", len(done), "cells;", f"{time.time() - t0:.0f} s")
