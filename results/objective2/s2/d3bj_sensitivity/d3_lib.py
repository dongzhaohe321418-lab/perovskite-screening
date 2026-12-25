#!/usr/bin/env python
"""Fixed-geometry D3 sensitivity study, stage 1 (D3BJ_AMENDMENT.md, "Pre-registered sensitivity study"): the one
place that holds the constants, the damping parameters of the three variants and the call into simple-dftd3.

Label of every number computed with this module: "fixed-geometry D3 sensitivity: not D3-relaxed, not the
Objective-1 fingerprint".

The module reads no project file. It is imported by d3_selftest.py (synthetic periodic cells only) and, after the
self-test has passed, by d3_compute.py.
"""
import os

# One process, at most four threads (laptop rule of the task). Set before the library is loaded.
os.environ["OMP_NUM_THREADS"] = "4"
os.environ.setdefault("OMP_STACKSIZE", "512M")

import hashlib
import numpy as np
from dftd3.interface import DispersionModel, RationalDampingParam, ZeroDampingParam

LABEL = "fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint"

# CODATA 2018 (the amendment's "Environment record"; scripts/32 lines 25-26: RY = 13.605693122994 eV,
# BOHR = 0.529177210903 angstrom). The hartree factor is twice the Rydberg energy of scripts/32.
BOHR_A = 0.529177210903
HARTREE_EV = 27.211386245988
RY_EV_SCRIPTS32 = 13.605693122994
CONSTANT_SET = "CODATA 2018"

# The pre-registered parameters (PBE). s9 is stated in every call; alp is stated in every call as well (in the
# rational-damping route it enters the three-body term only).
VARIANTS = {
    "primary": {"damping": "rational", "text": "D3(BJ), two-body",
                "params": {"s6": 1.0, "s8": 0.7875, "s9": 0.0, "a1": 0.4289, "a2": 4.4407, "alp": 14.0}},
    "variant1_atm": {"damping": "rational", "text": "D3(BJ) with the three-body (ATM) term",
                     "params": {"s6": 1.0, "s8": 0.7875, "s9": 1.0, "a1": 0.4289, "a2": 4.4407, "alp": 14.0}},
    "variant2_zero": {"damping": "zero", "text": "D3 with zero damping, two-body",
                      "params": {"s6": 1.0, "s8": 0.722, "s9": 0.0, "rs6": 1.217, "rs8": 1.0, "alp": 14.0}},
}
VARIANT_ORDER = ("primary", "variant1_atm", "variant2_zero")
# What is compared with the installed parameter table before the first project cell (s9 is not compared).
TABLE_COMPARED = {"rational": ("s6", "a1", "s8", "a2", "alp"), "zero": ("s6", "rs6", "s8", "rs8", "alp")}
_CLASS = {"rational": RationalDampingParam, "zero": ZeroDampingParam}


def damping_param(variant):
    """The damping-parameter object of a variant, built from explicit numbers (never by functional name)."""
    v = VARIANTS[variant]
    p = v["params"]
    assert "s9" in p, "s9 is stated in every call"
    return _CLASS[v["damping"]](**p)


def e_d3_hartree(numbers, positions_A, cell_A, variant, *, periodic=(True, True, True), cutoff=None):
    """E_D3 in hartree of one cell: atomic numbers, positions and the three cell vectors in angstrom, as given (no
    atom is moved, no cell is changed). The real-space and coordination-number cutoffs stay at the defaults of the
    installed version unless `cutoff` = (disp2, disp3, cn) in bohr is given (the self-test alone uses it)."""
    numbers = np.asarray(numbers, dtype=int)
    pos = np.asarray(positions_A, dtype=float) / BOHR_A
    if cell_A is None:
        model = DispersionModel(numbers, pos)
    else:
        lat = np.asarray(cell_A, dtype=float) / BOHR_A
        assert lat.shape == (3, 3) and abs(np.linalg.det(lat)) > 1e-6, "three cell vectors are needed"
        model = DispersionModel(numbers, pos, lat, np.asarray(periodic, dtype=bool))
    if cutoff is not None:
        model.set_realspace_cutoff(*[float(x) for x in cutoff])
    res = model.get_dispersion(damping_param(variant), grad=False)
    return float(res.get("energy"))


def e_d3_all(numbers, positions_A, cell_A):
    """{variant: E_D3 in hartree} for the three variants, periodic in three directions."""
    return {v: e_d3_hartree(numbers, positions_A, cell_A, v) for v in VARIANT_ORDER}


def read_cell(fileobj_or_path):
    """One archived geometry (extended XYZ): (atomic numbers, positions in angstrom, cell in angstrom, the pbc flags
    of the file). Nothing is wrapped or reordered."""
    from ase.io import read
    at = read(fileobj_or_path, format="extxyz", index=-1)
    return (np.array(at.get_atomic_numbers(), dtype=int), np.array(at.get_positions(), dtype=float),
            np.array(at.get_cell()[:], dtype=float), [bool(x) for x in at.get_pbc()])


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()
