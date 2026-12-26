#!/usr/bin/env python
"""The environment record of the stage-1 D3 study (D3BJ_AMENDMENT.md, "Environment record"): package names and
versions, the sha256 of every installed file of the D3 packages, the Python, ASE and numpy versions, the constants
and the cutoffs. It reads no project file. Paths are written relative to the environment prefix."""
import glob, json, os, platform, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d3_lib as L
import dftd3, ase, numpy
import ase.units

PKG = os.path.dirname(os.path.realpath(dftd3.__file__))
PREFIX = os.path.realpath(os.path.join(PKG, "..", "..", "..", ".."))
HASHED = ("simple-dftd3", "dftd3-python", "mctc-lib", "toml-f", "jonquil")     # the D3 library and what it links
meta, files = {}, {}
for p in sorted(glob.glob(os.path.join(PREFIX, "conda-meta", "*.json"))):
    with open(p) as fh:
        m = json.load(fh)
    meta[m["name"]] = {"version": m["version"], "build": m.get("build"), "channel": m.get("channel"),
                       "package_sha256": m.get("sha256")}
    if m["name"] in HASHED:
        fl = {}
        for rel in m.get("files", []):
            q = os.path.join(PREFIX, rel)
            fl[rel] = L.sha256_file(q) if os.path.isfile(q) else "absent"
        files[m["name"]] = fl
rec = {
    "label": L.LABEL,
    "package": {"name": "simple-dftd3 (conda-forge simple-dftd3 with its Python API, conda-forge dftd3-python)",
                "version": dftd3.__version__, "pre_registered_version": "v1.2.1",
                "fallback_rule_used": False, "reason": "v1.2.1 was installable from conda-forge"},
    "environment_name": "d3bj",
    "python": platform.python_version(), "ase": ase.__version__, "numpy": numpy.__version__,
    "platform": platform.platform(), "machine": platform.machine(),
    "conda_packages": meta,
    "installed_file_sha256": files,
    "n_files_hashed": {k: len(v) for k, v in files.items()},
    "constants": {"set": L.CONSTANT_SET, "bohr_angstrom": L.BOHR_A, "hartree_eV": L.HARTREE_EV,
                  "note": "hartree_eV is twice the Rydberg energy of scripts/32 (13.605693122994 eV)",
                  "ase_units_default_codata": getattr(ase.units, "__codata_version__", None),
                  "ase_hartree_eV": ase.units.Hartree, "ase_bohr_angstrom": ase.units.Bohr},
    "cutoffs_bohr": {"two_body": 60.0, "three_body": 40.0, "coordination_number": 40.0,
                     "source": "defaults of the installed version, never set in a production call; confirmed by "
                               "self-test T9"},
    "parameters": {v: {"damping": L.VARIANTS[v]["damping"], **L.VARIANTS[v]["params"]} for v in L.VARIANT_ORDER},
    "threads": os.environ["OMP_NUM_THREADS"],
    "parameter_table": {"path": "$PREFIX/share/s-dftd3/parameters.toml",
                        "sha256": L.sha256_file(os.path.join(PREFIX, "share", "s-dftd3", "parameters.toml"))},
}
out = os.path.join(os.path.dirname(HERE), "out", "d3_env_record.json")
with open(out, "w") as fh:
    json.dump(rec, fh, indent=1)
print("dftd3", dftd3.__version__, "python", rec["python"], "ase", rec["ase"], "numpy", rec["numpy"])
print("files hashed:", rec["n_files_hashed"], "; conda packages:", len(meta))
print({k: meta[k]["version"] + " " + str(meta[k]["build"]) for k in HASHED if k in meta})
print("ASE units:", rec["constants"]["ase_units_default_codata"], rec["constants"]["ase_hartree_eV"], rec["constants"]["ase_bohr_angstrom"])
