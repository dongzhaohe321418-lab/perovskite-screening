"""Eight pw.x relax inputs: the C2 part-1 input of the matching Sr cell with (1) Sr -> Na/Bi, (2) tot_charge, (3) prefix,
(4) positions = final DFT geometry of that Sr cell. Everything else is kept byte for byte.
usage: build_inputs.py <c2/raw dir> <refs dir> <out dir>"""
import json, os, re, sys, hashlib
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from relaxlib import *
raw, refs, out = sys.argv[1:4]
Z = dict(Pb=14, I=7, C=4, H=1, N=5, Cs=9, Sr=10, Na=9, Bi=15)
SPEC = {'Na': 'Na 22.98976928 Na.pbe-spn-rrkjus_psl.1.0.0.UPF', 'Bi': 'Bi 208.9804 Bi.pbe-dn-rrkjus_psl.1.0.0.UPF'}
Q = {('Na', 0): -1, ('Na', 1): 0, ('Bi', 0): 1, ('Bi', 1): 2}; NEL = {('Na', 0): 1066, ('Na', 1): 1058, ('Bi', 0): 1070, ('Bi', 1): 1062}
os.makedirs(out, exist_ok=True); table = []
for X in ('Na', 'Bi'):
    for j in (136, 76):
        for vac in (0, 1):
            leg = 'vac' if vac else 'novac'; src = f's2r_m30_Sr{j}o0_{leg}'; lab = f's4r_m30_{X}{j}o0_{leg}'
            t = text(f'{raw}/{src}.p1.in.gz'); s, p, cell = read_xyz(f'{refs}/{src}.final.extxyz')
            head, body = re.split(r'(?<=ATOMIC_POSITIONS angstrom\n)', t); lines = body.splitlines(); n = len(p)
            assert len([l for l in lines if l.strip()]) == n == 233 - vac
            old = np.array([[float(v) for v in l.split()[1:4]] for l in lines[:n]]); fixed = [l.split()[4:7] == ['0', '0', '0'] for l in lines[:n]]
            site = j - (1 if vac and j > IV else 0)
            assert [l.split()[0] for l in lines[:n]] == s and [i for i, x in enumerate(s) if x == 'Sr'] == [site]
            dfix = float(np.abs(old - p)[fixed].max()); assert dfix < 1e-6
            free_host = json.load(open(next(f'{refs}/{f}' for f in os.listdir(refs) if re.search(rf'B{j}\D', f) and f.endswith('.json'))))['free']
            assert [to_host(vac)[i] for i in range(n) if not fixed[i]] == [h for h in free_host if not (vac and h == IV)]
            sym = [X if i == site else x for i, x in enumerate(s)]
            h = head
            for pat, new in ((r"(prefix\s+= )'[^']+'", rf"\g<1>'{lab}'"), (r'(tot_charge\s+= )\S+', rf'\g<1>{float(Q[X, vac])}'),
                             (r'^Sr .*UPF$', SPEC[X])):
                h, k = re.subn(pat, new, h, flags=re.M); assert k == 1
            pos = ''.join(f'{e} {q[0]:.10f} {q[1]:.10f} {q[2]:.10f}  {" 0 0 0" if fx else ""}\n' for e, q, fx in zip(sym, p, fixed))
            new = h + pos; nel = sum(Z[e] for e in sym) - Q[X, vac]; assert nel == NEL[X, vac], nel
            diff = [b for a, b in zip(head.splitlines(), h.splitlines()) if a != b]; assert len(diff) <= 3
            open(f'{out}/{lab}.p1.in', 'w').write(new)
            dd = np.sort(mdist(np.delete(p, site, 0), p[site], cell)); near = [i for i in range(n) if s[i] == 'I' and mdist(p[i], p[site], cell)[0] < 4]
            table.append(dict(label=lab, start=src, tot_charge=Q[X, vac], nat=n, n_electrons=nel, free=fixed.count(False), nearest_iodide_A=[round(float(mdist(p[i], p[site], cell)[0]), 3) for i in near],
                              fixed_atom_max_shift_A=dfix, closest_atom_A=round(float(dd[0]), 3), sha256=hashlib.sha256(new.encode()).hexdigest()))
            print(table[-1]); print('   changed header lines:', [x.strip() for x in diff])
json.dump(table, open(f'{out}/inputs.json', 'w'), indent=1)
open(f'{out}/SHA256SUMS', 'w').writelines(f"{r['sha256']}  {r['label']}.p1.in\n" for r in table)
