#!/usr/bin/env python
"""Repeatability of E_D3 (stage 1): the 13 cells of the four Sr quartets of host m06 are computed a second time from
the archive and compared with the stored values. Label: fixed-geometry D3 sensitivity: not D3-relaxed, not the
Objective-1 fingerprint.

usage: d3_repeat_check.py <private root> <d3 energies json>
"""
import io, json, os, sys, tarfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d3_lib as L

root, path = sys.argv[1], sys.argv[2]
with open(path) as fh:
    stored = json.load(fh)["cells"]
wids = ["s2_m06_host"] + [f"s2_m06_VB{j}" for j in (124, 136, 76, 172)] + \
       [f"s2_m06_Sr{j}p0_{leg}" for j in (124, 136, 76, 172) for leg in ("novac", "vac")]
worst = 0.0
with tarfile.open(os.path.join(root, "c3b", "structures.tar.gz"), "r:gz") as tf:
    for w in wids:
        num, pos, cell, pbc = L.read_cell(io.StringIO(tf.extractfile(f"cells/{w}/relaxed.extxyz").read().decode()))
        e = L.e_d3_all(num, pos, cell)
        worst = max(worst, max(abs(e[v] - stored[w]["E_D3_hartree"][v]) for v in L.VARIANT_ORDER))
print(f"{len(wids)} cells repeated; largest |difference| of E_D3 = {worst:.3e} hartree = {worst * L.HARTREE_EV * 1000:.3e} meV")
