#!/usr/bin/env python
"""Stage 1 of the fixed-geometry D3 sensitivity study (D3BJ_AMENDMENT.md with its notice of 2026-11-12): the A1 tier
of the eight production hosts (block 4 of E) with and without the fixed-geometry D3 shift.

Label of every number: "fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint".

Order of work (each step stops the study when it fails):
  1. E's printed output is identified by its sha256; E's code (e_block4.py, e_guard.py) at the checkout is the code
     of the commit of E; scripts/48 and scripts/49 are taken from a git archive of 8bff03e and their blob ids are
     checked against E's pins. No file under scripts/ or ehpc/ is changed; scripts/48 `assemble` is never called.
  2. The production table is rebuilt from the private c3b archive with E's own functions where they are pure
     (e_block4.ALL_CELLS, _validity; scripts/48 host_values, tier_a1, classify, heterogeneity, c2_noise, ... through
     e_block4.evaluate_tier, _compose, _ranking), from the unshifted PBE energies (the '!' line of each pw.x output).
  3. Before any energy is replaced, the rows of block 4 are printed with E's own e_block4.rows and compared, line
     by line, with sections 4.0 to 4.5 and 4.7 of E's printed output. Any difference stops the study.
  4. For each variant every PBE cell energy F is replaced by F + E_D3 (eV, CODATA 2018) at its own geometry and
     block 4 is evaluated again with the same functions. Validity, sites, n_d, the gate decisions, the far-bias
     allowance and every MACE energy are held at E's values.

It reads from the private root only c3b/records, c3b/raw (*.out.gz), c3b/pairs, c3b/state_end.json and
c3b/MANIFEST.sha256, and from the repository only E's output, E's code under s2b/ and the git objects of scripts/.
It opens nothing under c1/, c2/ or fr/.

usage: stage1_classes.py <repo> <private root> <d3 energies json> <out dir>
"""
import copy, csv, gzip, hashlib, importlib.util, json, math, os, platform, re, subprocess, sys, tarfile, time, types

repo, root, d3_path, out_dir = [os.path.abspath(x) for x in sys.argv[1:5]]
LABEL = "fixed-geometry D3 sensitivity: not D3-relaxed, not the Objective-1 fingerprint"
S2 = os.path.join(repo, "results", "objective2", "s2")
E_OUT = os.path.join(S2, "s2b", "E_output.txt")
E_OUT_PUBLIC_SHA = "30804fefabc8fff35866cbcec5d8dccf8ee0f9f67b2b5d80e95bc66f8dadafb5"   # the public copy (S2B_RESULT 9.1)
E_OUT_WRITTEN_SHA = "3273f0a2241ecd4cc636f073f7bbfac6666db6719102de7440df03419ed34e12"  # the file E wrote (one line differs)
E_COMMIT = "98bb606b030d4f1da28a23b44152a0e0c0bf0e19"
PIN = "8bff03ede8b9d0f380b6ef373b239e7deb87817f"
RY_EV = 13.605693122994                                   # scripts/32 line 25 (CODATA 2018)
VARIANTS = ("primary", "variant1_atm", "variant2_zero")


def stop(msg):
    print("STOP:", msg)
    sys.exit(1)


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def git(*a):
    r = subprocess.run(["git", "-C", repo, *a], capture_output=True)
    if r.returncode:
        stop(f"git {a[0]} failed")
    return r.stdout


def load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


# ---------------------------------------------------------------- 1. identities
if sha256_file(E_OUT) != E_OUT_PUBLIC_SHA:
    stop("E_output.txt is not the public copy named in S2B_RESULT.md section 9")
head = git("rev-parse", "HEAD").decode().strip()
for f in ("e_block4.py", "e_guard.py", "e_read.py"):
    rel = f"results/objective2/s2/s2b/{f}"
    if git("rev-parse", f"{E_COMMIT}:{rel}") != git("rev-parse", f"HEAD:{rel}") or \
            git("hash-object", os.path.join(repo, rel)) != git("rev-parse", f"HEAD:{rel}"):
        stop(f"{f} of the checkout is not the file of the commit of E")
eb = load("d3s1_e_block4", os.path.join(S2, "s2b", "e_block4.py"))        # E's tier code (pure functions only)
er = eb._sibling("e_read")
if er.PIN_8BFF03E != PIN:
    stop("pin of the 8bff03e import")
x8 = os.path.join(out_dir, "x_8bff03e")
if not os.path.isdir(os.path.join(x8, "scripts")):
    os.makedirs(x8, exist_ok=True)
    tarp = os.path.join(x8, "scripts.tar")
    git("archive", "-o", tarp, PIN, "scripts")                               # scripts only; no data file is extracted
    with tarfile.open(tarp) as t:
        t.extractall(x8, filter="data")
    os.remove(tarp)
blob = {}
for f in ("scripts/48_s2_analysis.py", "scripts/49_s2_gates.py"):
    blob[f] = git("hash-object", os.path.join(x8, f)).decode().strip()
    if blob[f] != git("rev-parse", f"{PIN}:{f}").decode().strip() or not blob[f].startswith(er.BLOB_PINS[f]):
        stop(f"{f}: blob id against 8bff03e and E's pin")
m48 = load("d3s1_a48_8bff03e", os.path.join(x8, "scripts", "48_s2_analysis.py"))
g49 = m48.g49
ex = types.SimpleNamespace(m48=m48, g49=g49)
eb._assert_restated(ex)                                    # E's INT-IMPORT pins of block 4 against the 8bff03e objects
import numpy, scipy
versions = {"python": platform.python_version(), "numpy": numpy.__version__, "scipy": scipy.__version__}

# ---------------------------------------------------------------- E's printed block 4
with open(E_OUT, encoding="utf-8") as fh:
    e_lines = fh.read().split("\n")
i4 = next(i for i, ln in enumerate(e_lines) if ln.startswith("BLOCK 4."))
i5 = next(i for i, ln in enumerate(e_lines) if ln.startswith("BLOCK 5."))
block4 = e_lines[i4:i5]
block4_sha = hashlib.sha256("\n".join(block4).encode("utf-8")).hexdigest()
e_text = [ln[2:].split("  -- ")[0] for ln in block4 if ln.startswith("  ")]     # the row text, labels removed


def e_section(k):
    """The row texts of section 4.k of E's output, the title excluded."""
    a = e_text.index(eb.TITLES[k])
    b = e_text.index(eb.TITLES[k + 1]) if k + 1 < len(eb.TITLES) else len(e_text)
    return [t for t in e_text[a + 1:b] if t.strip()]


# ---------------------------------------------------------------- held quantities, read from E's printed rows
held = {"n_d": {}, "gate_N": {}, "C3": {}, "C4": {}, "a_pose_meV": {}, "dopant_specific_applies": {}}
for t in e_section(0):
    m = re.match(r"valid hosts n_d .*: Sr (\d+), Cl (\d+), Cs (\d+), GA (\d+); A1 tier computable: (True|False)", t)
    if m:
        held["n_d"] = dict(zip(eb.DOPANTS, (int(x) for x in m.groups()[:4])))
        held["computable"] = m.group(5) == "True"
for t in e_section(3):
    m = re.match(r"(Sr|Cl|Cs|GA): n_d = \d+; .*a_pose,d = (-?\d+\.\d\d) meV", t)
    if m:
        held["a_pose_meV"][m.group(1)] = float(m.group(2))
    m = re.match(r"(Sr|Cl|Cs|GA): controls: .*\(gate N (True|False);.*; C3 (True|False); C4 (True|False) .*dopant-specific "
                 r"rule applies (True|False)", t)
    if m:
        d = m.group(1)
        held["gate_N"][d], held["C3"][d], held["C4"][d] = (m.group(k) == "True" for k in (2, 3, 4))
        held["dopant_specific_applies"][d] = m.group(5) == "True"
sens_e = {}
for t in e_section(5):
    m = re.match(r"δ_far\(FA188\) = (-?\d+\.\d\d) meV", t)
    if m:
        held["delta_far_FA188_printed_meV"] = float(m.group(1))
    m = re.match(r"(Sr|Cl|Cs|GA): I\^A1_d with \|δ_far\(FA188\)\| added = \[(-?\d+\.\d\d), (-?\d+\.\d\d)\] meV; U_d = "
                 r"(-?\d+\.\d\d) meV; class (.*) \((unchanged|without the far bias: .*)\)$", t)
    if m:
        sens_e[m.group(1)] = {"lo": m.group(2), "hi": m.group(3), "U": m.group(4), "class": m.group(5)}
if set(held["n_d"]) != set(eb.DOPANTS) or any(set(held[k]) != set(eb.DOPANTS) for k in
                                               ("gate_N", "C3", "C4", "a_pose_meV", "dopant_specific_applies")) \
        or set(sens_e) != set(eb.DOPANTS) or "delta_far_FA188_printed_meV" not in held:
    stop("the held quantities could not be read from E's printed rows")
if any(v != 0.0 for v in held["a_pose_meV"].values()):
    stop("a printed a_pose,d is not 0.00: the value cannot be held from a two-decimal print")
# The gates of rule V as E's table holds them, built from E's printed values (c1/gates is not opened in stage 1).
gates = {"G1": {"Cl": held["C3"]["Cl"]}, "N": {d: {"pass": held["gate_N"][d]} for d in eb.DOPANTS},
         "pose": {d: {"mode": "default", "a_pose_meV": held["a_pose_meV"][d]} for d in ("Cs", "Cl")}}
with open(os.path.join(root, "c3b", "state_end.json")) as fh:
    st = json.load(fh)
state_agrees = (all(st["gateN"].get(d) is held["gate_N"][d] for d in eb.DOPANTS) and st["G1"].get("Cl") is True and
                st["pose"].get("Cs") == "default" and st["pose"].get("Cl") == "default" and st["n"] == eb.N_HOSTS and
                st["stage0"]["production_n8"] == list(eb.PROD8) and
                {d: st["c3b_tier"]["n_d"][d] for d in eb.DOPANTS} == held["n_d"])
if not state_agrees:
    stop("c3b/state_end.json disagrees with the gate values and n_d printed by E")

# ---------------------------------------------------------------- 2. the production table (as e_block4.build_tier_table)
man_sha = sha256_file(os.path.join(root, "c3b", "MANIFEST.sha256"))
with open(os.path.join(S2, "C3B_NOTE.md"), encoding="utf-8") as fh:
    man_note = eb.MANIFEST_LINE.findall(fh.read())
if man_note != [man_sha]:
    stop("c3b/MANIFEST.sha256 against the line of the committed c3b note")
with open(os.path.join(root, "c3b", "MANIFEST.sha256")) as fh:
    man = dict(reversed(ln.split("  ", 1)) for ln in fh.read().split("\n") if ln)
BANG = re.compile(r"^!\s+total energy\s+=\s+([-\d.]+)\s+Ry", re.M)


def read_F(label):
    """F in eV of one single point: the '!' line of the pw.x output times the Rydberg energy of scripts/32. The
    file is checked against the manifest first."""
    rel = f"raw/{label}.out.gz"
    p = os.path.join(root, "c3b", rel)
    if sha256_file(p) != man[rel]:
        stop(f"{rel}: sha256 against the manifest")
    with gzip.open(p, "rt", errors="replace") as fh:
        txt = fh.read()
    v = BANG.findall(txt)
    if "JOB DONE" not in txt or len(v) != 1 or "convergence has been achieved" not in txt:
        stop(f"{rel}: not one complete, converged single point")
    return float(v[0]) * RY_EV, float(v[0])


hosts, cells, F_Ry = {}, {}, {}
for h in eb.PROD8:
    H = {"host_valid": False, "F": {}, "cell_valid": {}, "failed_checks": {}, "pair_rejected": {},
         "pose": {"Cs": {"mode": "default", "start_failed": {}}, "Cl": {"mode": "default", "start_failed": {}}},
         "E_mace": {}, "forces": {}}
    for wid, kind, lab, L, j, d, leg in eb.ALL_CELLS[h]:
        rel = f"records/{wid}.json"
        p = os.path.join(root, "c3b", rel)
        if sha256_file(p) != man[rel]:
            stop(f"{rel}: sha256 against the manifest")
        with open(p, "rb") as fh:
            rec = json.loads(fh.read())
        if rec.get("work_id") != wid or rec.get("member") != h or rec.get("cell_kind") != kind or rec.get("labels") != [lab]:
            stop(f"{rel}: work_id, member, cell_kind, labels")
        v = eb._validity(rec.get("validity"), kind, f"c3b/{rel}")           # E's own reading of the validity leaves
        info = {"host": h, "kind": kind, "label": lab, "L": L, "site": j, "dopant": d, "leg": leg, "record": True,
                "sp": "complete", "missing_reason": None, **v}
        H["cell_valid"][lab], H["failed_checks"][lab] = v["valid"] is True, v["failed"]
        H["E_mace"][lab] = (rec.get("relax") or {}).get("E_mace_eV")
        if kind == "host":
            H["host_valid"] = v["valid"] is True
        H["F"][lab], F_Ry[lab] = read_F(lab)
        cells[wid] = info
    for d in eb.DOPANTS:
        for j in eb.FIRST[eb.SUBLATTICE[d]] + eb.FAR[h][eb.SUBLATTICE[d]]:
            p = os.path.join(root, "c3b", "pairs", f"{h}_{d}{j}p0.json")
            if os.path.exists(p):
                with open(p, "rb") as fh:
                    if json.loads(fh.read()).get("status") == "rejected":
                        H["pair_rejected"].setdefault(f"{d}{j}", []).append("p0")
    hosts[h] = H
if len(cells) != 544:
    stop("544 cells are expected")
route = {"id": "C4B-NOTRUN", "c3b": {"n_d": dict(held["n_d"]), "computable": held["computable"]}}


def make_table(F_by_host):
    hs = copy.deepcopy(hosts)
    for h in hs:
        hs[h]["F"] = dict(F_by_host[h])
    return {"schema": "s2-evaltable-1", "n": eb.N_HOSTS, "production": list(eb.PROD8), "dopants": list(eb.DOPANTS),
            "sites": {h: {L: {"first": list(eb.FIRST[L]), "far": list(eb.FAR[h][L])} for L in "BAX"} for h in eb.PROD8},
            "hosts": hs, "a2": {}, "a2_sites": {p: dict(eb.eg.CAL[p]) for p in eb.eg.PILOTS}, "gates": copy.deepcopy(gates), "sp_labels": sorted(eb.ALL_LABELS),
            "b4": {"ex": ex, "route": route, "cells": cells, "state": None, "n_manifest": len(man) + 1}}


F0 = {h: dict(hosts[h]["F"]) for h in eb.PROD8}

# ---------------------------------------------------------------- 3. reproduce E's printed block 4 (unshifted)
# The far-bias allowance |δ_far(FA188)| is a pilot quantity of block 2, printed by E to two decimals. Stage 1 does
# not read the pilot data, so the value is recovered from E's own printed rows of section 4.5: the set of values in
# [printed - 0.005, printed + 0.005] that reproduce all the printed bounds; its midpoint is held.
base = eb.evaluate_tier(make_table(F0), {"FA188": {"delta": held["delta_far_FA188_printed_meV"]}})
p0 = abs(held["delta_far_FA188_printed_meV"])
feasible = []
for k in range(-500, 501):
    x = p0 + k * 1e-5
    ok = True
    for d in eb.DOPANTS:
        a1 = base["per_dopant"][d]["a1"]
        half = a1["half_width_meV"] + x
        lo, hi = a1["Ybar_meV"] - half, a1["Ybar_meV"] + half
        ok = ok and (eb.fm(lo), eb.fm(hi), eb.fm(abs(a1["Ybar_meV"]) + half)) == (sens_e[d]["lo"], sens_e[d]["hi"], sens_e[d]["U"])
    if ok and eb.fm(-x) == eb.fm(held["delta_far_FA188_printed_meV"]):
        feasible.append(x)
if not feasible:
    stop("no far-bias allowance within the printed precision reproduces section 4.5 of E")
extra_lo, extra_hi = feasible[0], feasible[-1]
extra = 0.5 * (extra_lo + extra_hi)
held["far_bias_allowance_meV"] = {"held": extra, "feasible_interval": [extra_lo, extra_hi],
                                  "source": "E's printed rows of section 4.5 (δ_far(FA188) printed -2.16 meV)"}
FR = {"FA188": {"delta": math.copysign(extra, held["delta_far_FA188_printed_meV"])}}
base = eb.evaluate_tier(make_table(F0), FR)
rows = eb.rows(base, eb.LABELS)
mine, sec = {}, None
for r in rows:
    if r.id.startswith("B4.title."):
        sec = int(r.id.rsplit(".", 1)[1])
        mine[sec] = []
    else:
        mine[sec].append(r.text)
repro = {"sections_compared": [0, 1, 2, 3, 4, 5, 7], "lines_compared": 0, "lines_differing": 0, "differences": []}
for k in repro["sections_compared"]:
    a, b = e_section(k), mine[k]
    if len(a) != len(b):
        repro["differences"].append(f"section 4.{k}: {len(a)} rows printed by E, {len(b)} recomputed")
    for x, y in zip(a, b):
        repro["lines_compared"] += 1
        if x != y:
            repro["lines_differing"] += 1
            if len(repro["differences"]) < 20:
                repro["differences"].append(f"4.{k}: E '{x}' / recomputed '{y}'")
print(f"reproduction of E's block 4 (unshifted): {repro['lines_compared']} rows compared, "
      f"{repro['lines_differing']} differ; far-bias allowance held at {extra:.5f} meV "
      f"(feasible [{extra_lo:.5f}, {extra_hi:.5f}])")
if repro["lines_differing"] or repro["differences"] or repro["lines_compared"] < 400:
    for x in repro["differences"]:
        print("  ", x)
    stop("E's printed block 4 is not reproduced from the unshifted energies at printed precision")

# ---------------------------------------------------------------- 4. the shift
with open(d3_path) as fh:
    d3 = json.load(fh)
if set(d3["cells"]) != set(eb.ALL_WIDS) or d3["hartree_eV"] != 2 * RY_EV:
    stop("the D3 energies do not cover the 544 cells of the production graph, or the hartree factor differs")
lab_of = {c[0]: c[2] for h in eb.PROD8 for c in eb.ALL_CELLS[h]}
ED3 = {v: {lab_of[w]: d3["cells"][w]["E_D3_eV"][v] for w in d3["cells"]} for v in VARIANTS}


def sd(v):
    m = math.fsum(v) / len(v)
    return math.sqrt(math.fsum((x - m) ** 2 for x in v) / (len(v) - 1)) if len(v) > 1 else None


def stats(v):
    return {"n": len(v), "mean": math.fsum(v) / len(v), "sd": sd(v), "min": min(v), "max": max(v)} if v else {"n": 0}


def summary(res):
    """What block 4 forms from E_b, per dopant, with the ranking and the far-bias sensitivity."""
    out = {"per_dopant": {}, "ranking": {}, "far_bias_sensitivity": {}}
    for d in eb.DOPANTS:
        p, hv = res["per_dopant"][d], res["hv"][d]
        a1, het = p["a1"], p["het"]
        out["per_dopant"][d] = {
            "n_d": a1["n_d"], "valid_hosts": list(p["hosts"]), "Ybar_meV": a1["Ybar_meV"], "s_Y_meV": a1["s_Y_meV"],
            "t": a1["t"], "a_pose_meV": a1["a_pose_meV"], "half_width_meV": a1["half_width_meV"],
            "interval_meV": a1["interval_meV"], "U_meV": a1["U_meV"], "class_rule_v": a1["class_rule_v"],
            "class_displayed": p["class"],
            "controls": {"Sr_repels_A1": p["Sr_repels_A1"],
                         "C2": {"pass": p["C2"]["pass"], "gate_N_held": p["C2"]["gate_N"],
                                "sd_over_sqrt2_meV": p["C2"]["sd_over_sqrt2_meV"], "mean_Delta_h_meV": p["C2"]["mean_meV"]},
                         "C3_held": p["C3"], "C4_held": p["C4"]["pass"], "no_heterogeneity_flag": not p["flag"],
                         "dopant_specific_applies_held": p["ds"]["applies"]},
            "G_d_meV": het["G_meV"], "mean_site_meV": het["mean_meV"], "site_Ebar_meV": het["Ebar_meV"],
            "site_intervals_meV": het["intervals"], "site_n_j": het["n_j"], "required_hosts": p["required_hosts"],
            "hosts": {h: {"valid": hv[h]["valid"], "Y_h_meV": hv[h]["Y_h_meV"], "Delta_h_meV": hv[h]["Delta_h_meV"],
                          "far_mean_meV": hv[h]["far_mean_meV"],
                          "e_h_meV": {str(j): e for j, e in hv[h]["e_meV"].items()},
                          "Eb_meV": {str(j): q["Eb_meV"] for j, q in list(hv[h]["first"].items()) + list(hv[h]["far"].items())}}
                      for h in eb.PROD8}}
        s = res["sens"]["per_dopant"][d]
        out["far_bias_sensitivity"][d] = {"interval_meV": s["a1"]["interval_meV"], "U_meV": s["a1"]["U_meV"],
                                          "class_displayed": s["class"], "class_rule_v": s["a1"]["class_rule_v"],
                                          "changed_by_far_bias": s["changed"]}
    for k, r in res["ranking"].items():
        out["ranking"][k] = {x: r.get(x) for x in ("hosts", "n", "mean_meV", "sd_meV", "half_width_meV", "interval_meV")}
    return out


S0 = summary(base)
quartets = []
for h in eb.PROD8:
    for d in eb.DOPANTS:
        L, r = eb.SUBLATTICE[d], base["hv"][d][h]
        for j, q in list(r["first"].items()) + list(r["far"].items()):
            role = "first shell" if j in r["first"] else ("far f1", "far f2")[list(r["far"]).index(j)]
            lb = q["labels"]
            quartets.append({"host": h, "dopant": d, "sublattice": L, "site": j, "role": role, "valid_in_E": q["valid"],
                             "host_valid_for_dopant_in_E": r["valid"], "Eb_A1_unshifted_meV": q["Eb_meV"],
                             "labels": {"DV": lb["DV"][0], "D": lb["D"][0], "V": lb["V"], "host": lb["host"]}})
if len(quartets) != 192:
    stop("192 quartets are expected")
variants, worst_consistency = {}, 0.0
for v in VARIANTS:
    Fv = {h: {lab: F0[h][lab] + ED3[v][lab] for lab in F0[h]} for h in eb.PROD8}        # F + E_D3 at its own geometry
    res = eb.evaluate_tier(make_table(Fv), FR)
    Sv = summary(res)
    # held quantities are unchanged by construction; this is asserted
    for d in eb.DOPANTS:
        if Sv["per_dopant"][d]["valid_hosts"] != S0["per_dopant"][d]["valid_hosts"] or \
                Sv["per_dopant"][d]["n_d"] != held["n_d"][d]:
            stop("a held quantity changed under the shift")
    qs = []
    for q in quartets:
        lb = q["labels"]
        sh = g49.eb_meV(ED3[v][lb["DV"]], ED3[v][lb["D"]], ED3[v][lb["V"]], ED3[v][lb["host"]])
        ebs = res["hv"][q["dopant"]][q["host"]]
        ebs = (ebs["first"].get(q["site"]) or ebs["far"].get(q["site"]))["Eb_meV"]
        if q["valid_in_E"]:
            worst_consistency = max(worst_consistency, abs((ebs - q["Eb_A1_unshifted_meV"]) - sh))
        qs.append({**{k: q[k] for k in ("host", "dopant", "sublattice", "site", "role", "valid_in_E")},
                   "shift_meV": sh, "Eb_A1_shifted_meV": ebs})
    st_d = {}
    for d in eb.DOPANTS:
        fs = [q["shift_meV"] for q in qs if q["dopant"] == d and q["role"] == "first shell" and q["valid_in_E"]]
        fa = [q["shift_meV"] for q in qs if q["dopant"] == d and q["role"] != "first shell" and q["valid_in_E"]]
        al = [q["shift_meV"] for q in qs if q["dopant"] == d]
        dY = {h: Sv["per_dopant"][d]["hosts"][h]["Y_h_meV"] - S0["per_dopant"][d]["hosts"][h]["Y_h_meV"]
              for h in S0["per_dopant"][d]["valid_hosts"]}
        e_sh = [Sv["per_dopant"][d]["hosts"][h]["e_h_meV"][j] - S0["per_dopant"][d]["hosts"][h]["e_h_meV"][j]
                for h in S0["per_dopant"][d]["valid_hosts"] for j in S0["per_dopant"][d]["hosts"][h]["e_h_meV"]]
        st_d[d] = {"raw_Eb_shift_first_shell_valid_meV": stats(fs), "raw_Eb_shift_far_valid_meV": stats(fa),
                   "raw_Eb_shift_all_quartets_meV": stats(al), "far_referenced_e_h_shift_meV": stats(e_sh),
                   "Y_h_shift_by_host_meV": dY, "Y_h_shift_meV": stats(list(dY.values())),
                   "Ybar_shift_meV": Sv["per_dopant"][d]["Ybar_meV"] - S0["per_dopant"][d]["Ybar_meV"],
                   "s_Y_shift_meV": Sv["per_dopant"][d]["s_Y_meV"] - S0["per_dopant"][d]["s_Y_meV"]}
    ch = {d: {"class_rule_v": [S0["per_dopant"][d]["class_rule_v"], Sv["per_dopant"][d]["class_rule_v"]],
              "class_displayed": [S0["per_dopant"][d]["class_displayed"], Sv["per_dopant"][d]["class_displayed"]],
              "rule_v_changed": S0["per_dopant"][d]["class_rule_v"] != Sv["per_dopant"][d]["class_rule_v"],
              "displayed_changed": S0["per_dopant"][d]["class_displayed"] != Sv["per_dopant"][d]["class_displayed"],
              "far_bias_class": [S0["far_bias_sensitivity"][d]["class_displayed"], Sv["far_bias_sensitivity"][d]["class_displayed"]],
              "far_bias_class_changed": S0["far_bias_sensitivity"][d]["class_displayed"] != Sv["far_bias_sensitivity"][d]["class_displayed"]}
          for d in eb.DOPANTS}
    # the classes at the two ends of the feasible far-bias allowance (the print of E fixes it to this interval only)
    ends = {}
    for x in (extra_lo, extra_hi):
        r2 = eb.evaluate_tier(make_table(Fv), {"FA188": {"delta": -x}})
        ends[f"{x:.5f}"] = {d: r2["sens"]["per_dopant"][d]["class"] for d in eb.DOPANTS}
    sr = Sv["per_dopant"]["Sr"]["hosts"]
    others = [sr[h]["Y_h_meV"] for h in eb.PROD8 if h != "m06"]
    variants[v] = {"quartet_shifts": qs, "with_shift": Sv, "class_changes": ch,
                   "any_class_changed": any(c["rule_v_changed"] or c["displayed_changed"] for c in ch.values()),
                   "any_far_bias_class_changed": any(c["far_bias_class_changed"] for c in ch.values()),
                   "far_bias_classes_at_allowance_ends": ends, "shift_statistics": st_d,
                   "m06_Sr": {"Y_h_m06_meV": sr["m06"]["Y_h_meV"], "mean_other_seven_meV": math.fsum(others) / 7,
                              "sd_other_seven_meV": sd(others), "min_other_seven_meV": min(others),
                              "gap_m06_minus_mean_others_meV": sr["m06"]["Y_h_meV"] - math.fsum(others) / 7}}
if worst_consistency > 1e-6:
    stop(f"shift of a quartet against the difference of the recomputed E_b: {worst_consistency} meV")
sr0 = S0["per_dopant"]["Sr"]["hosts"]
oth0 = [sr0[h]["Y_h_meV"] for h in eb.PROD8 if h != "m06"]
m06_0 = {"Y_h_m06_meV": sr0["m06"]["Y_h_meV"], "mean_other_seven_meV": math.fsum(oth0) / 7, "sd_other_seven_meV": sd(oth0),
         "min_other_seven_meV": min(oth0), "gap_m06_minus_mean_others_meV": sr0["m06"]["Y_h_meV"] - math.fsum(oth0) / 7}

# ---------------------------------------------------------------- outputs
with open(os.path.join(out_dir, "d3_env_record.json")) as fh:
    env = json.load(fh)
with open(os.path.join(out_dir, "d3_selftest_record.json")) as fh:
    stest = json.load(fh)
geo = [c["geometry_vs_pw_input"] for c in d3["cells"].values()]
env_full = {
    "d3_environment": env, "self_test": {"passed": stest["passed"], "n_checks": stest["n_checks"], "time_utc": stest["time_utc"],
                                         "d3_lib_sha256": stest["d3_lib_sha256"],
                                         "checks": [{k: c[k] for k in ("id", "pass", "text")} for c in stest["checks"]],
                                         "ase_vs_api_max_rel": next(c["values"]["max_rel"] for c in stest["checks"] if c["id"] == "T3")},
    "class_environment": {"name": "e4dev", **versions},
    "commit_of_E": E_COMMIT, "checkout_head": head, "scripts_48_49_commit": PIN, "blob_ids": blob,
    "E_output_sha256_public_copy": E_OUT_PUBLIC_SHA, "E_output_sha256_file_E_wrote_as_stated_in_S2B_RESULT": E_OUT_WRITTEN_SHA,
    "E_block4_text_sha256": block4_sha, "E_block4_lines": [i4 + 1, i5],
    "s2_eval_json": "not used (notice of 2026-11-12: E's printed tables and their sha256 take its place)",
    "structures_tar_gz": {"c3b": d3["structures_tar_gz_sha256"]}, "c3b_manifest_sha256": man_sha,
    "geometry_check": {"n_cells": len(geo), "max_dpos_A": max(g["max_dpos_A"] for g in geo),
                       "max_dcell_A": max(g["max_dcell_A"] for g in geo), "tolerance_pos_A": d3["pos_tol_A"],
                       "tolerance_cell_A": d3["cell_tol_A"],
                       "text": "every archived relaxed.extxyz against the ATOMIC_POSITIONS and CELL_PARAMETERS of the pw.x input of its single point"},
}
result = {
    "label": LABEL, "study": "D3BJ_AMENDMENT.md, pre-registered sensitivity study; notice of 2026-11-12 (S2b)",
    "stage": 1, "written_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    "scope": "A1 tier of the eight production hosts (block 4 of E): the 544 cells and 192 quartets of the private c3b "
             "archive. The pilot cells and the A2 relaxations (blocks 1 to 3 of E) are left to stage 2.",
    "n_cells": 544, "n_quartets": 192, "variants_order": list(VARIANTS),
    "parameters": env["parameters"],
    "environment": env_full,
    "held_at_E_values": {
        **held,
        "validity": "cell validity and failed checks from the c3b records with E's _validity (nine invalid cells, as section 4.1 of E)",
        "invalid_cells": sorted(w for w, c in cells.items() if c["valid"] is not True),
        "sites": {"first": {L: list(v) for L, v in eb.FIRST.items()}, "far": {h: {L: list(v) for L, v in eb.FAR[h].items()} for h in eb.PROD8}},
        "gates": gates, "pose_mode": "default (Cs, Cl)", "MACE_energies": "unchanged; not shifted",
        "constants": {"k_BT_meV": m48.KT, "Q_STAR": g49.RULES["Q_STAR"], "Q_RANK": g49.RULES["Q_RANK"], "Q_SITE": g49.RULES["Q_SITE"],
                      "C2_SD_MAX_MEV": g49.RULES["C2_SD_MAX_MEV"], "C2_MEAN_MAX_MEV": g49.RULES["C2_MEAN_MAX_MEV"]},
        "controls_resting_on_held_inputs": "C3, C4, the gate-N part of C2, the no-class reasons, the dopant-specific rule"},
    "controls_named_by_the_amendment": {
        "C1": "not formed by E (no calibrated tier: C4b not run); nothing to recompute",
        "C5": "not formed by E (no calibrated tier: C4b not run); nothing to recompute",
        "C2": "recomputed (its gate-N part held)", "A1_tier_control_Sr_repels": "recomputed"},
    "reproduction_of_E_block4_unshifted": repro,
    "shift_consistency_max_meV": worst_consistency,
    "without_shift": {**S0, "m06_Sr": m06_0},
    "variants": variants,
    "any_class_changed": {v: variants[v]["any_class_changed"] for v in VARIANTS},
}
with open(os.path.join(out_dir, "d3bj_stage1.json"), "w", encoding="utf-8") as fh:
    json.dump(result, fh, indent=1, ensure_ascii=False)
with open(os.path.join(out_dir, "d3bj_stage1_quartet_shifts.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow([f"# {LABEL}; stage 1 (A1 tier, c3b); shift = E_D3[D+V] - E_D3[D] - E_D3[V] + E_D3[host] in meV; "
                "E_b^A1 (PBE) is not formed by E for a quartet that is not valid"])
    w.writerow(["host", "dopant", "sublattice", "site", "role", "valid_in_E", "host_valid_for_dopant_in_E",
                "Eb_A1_PBE_meV", "shift_primary_meV", "shift_variant1_atm_meV", "shift_variant2_zero_meV",
                "three_body_part_meV"])
    for i, q in enumerate(quartets):
        s = [variants[v]["quartet_shifts"][i]["shift_meV"] for v in VARIANTS]
        w.writerow([q["host"], q["dopant"], q["sublattice"], q["site"], q["role"], q["valid_in_E"],
                    q["host_valid_for_dopant_in_E"],
                    "" if q["Eb_A1_unshifted_meV"] is None else f"{q['Eb_A1_unshifted_meV']:.4f}",
                    f"{s[0]:.4f}", f"{s[1]:.4f}", f"{s[2]:.4f}", f"{s[1] - s[0]:.4f}"])
print("any class changed:", result["any_class_changed"])
for v in VARIANTS:
    print(v, {d: (round(variants[v]["shift_statistics"][d]["Ybar_shift_meV"], 2), variants[v]["with_shift"]["per_dopant"][d]["class_displayed"]) for d in eb.DOPANTS})
print("written:", os.path.join(out_dir, "d3bj_stage1.json"))
