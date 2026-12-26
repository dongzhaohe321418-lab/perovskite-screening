"""Eight pw.x scf inputs on the MACE-relaxed m30 cells: the archived C1 single-point input of the Sr76 cell with prefix, tot_charge,
species line and positions replaced. usage: build_singlepoints.py <c1/raw dir> <mace out dir> <refs dir> <out dir>"""
import hashlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from relaxlib import *
raw, mace, refs, out = sys.argv[1:5]
SPEC = {'Na': 'Na 22.98976928 Na.pbe-spn-rrkjus_psl.1.0.0.UPF', 'Bi': 'Bi 208.9804 Bi.pbe-dn-rrkjus_psl.1.0.0.UPF'}
Q = {'Na': -1, 'Bi': 1}; Z = dict(Pb=14, I=7, C=4, H=1, N=5, Cs=9, Na=9, Bi=15); NEL = {'Na': (1066, 1058), 'Bi': (1070, 1062)}
os.makedirs(out, exist_ok=True); sums = []; hs, hp, cell = read_xyz(f'{refs}/s2_m30_host.relaxed.extxyz')
for X in ('Na', 'Bi'):
    for j in (136, 76):
        free = set(json.load(open(f'{refs}/m30_B{j}.json'))['free'])
        for v in (0, 1):
            leg = 'vac' if v else 'novac'; lab = f's4_m30_{X}{j}o0_{leg}'; t = text(f'{raw}/s2_m30_Sr76o0_{leg}.in.gz')
            s, p, c = read_xyz(f'{mace}/{X}{j}_{leg}.extxyz'); assert abs(c - cell).max() < 1e-9 and len(s) == 233 - v
            m = json.load(open(f'{mace}/{X}{j}_{leg}.json')); assert m['converged'] and m['fmax'] < 0.01
            h2 = to_host(v); assert max(abs(p[i] - hp[h]).max() for i, h in enumerate(h2) if h not in free) < 1e-7
            assert [s[i] for i, h in enumerate(h2) if h != j] == [hs[h] for h in h2 if h != j] and s[h2.index(j)] == X
            nel = sum(Z[e] for e in s) - Q[X] - v; assert nel == NEL[X][v]
            head = re.split(r'(?<=ATOMIC_POSITIONS angstrom\n)', t)[0]; assert "'scf'" in head
            for pat, new in ((r"(prefix\s+= )'[^']+'", rf"\g<1>'{lab}'"), (r'(tot_charge\s+= )\S+', rf'\g<1>{float(Q[X] + v)}'), (r'^Sr .*UPF$', SPEC[X])):
                head, k = re.subn(pat, new, head, flags=re.M); assert k == 1
            new = head + ''.join(f'{e} {q[0]:.10f} {q[1]:.10f} {q[2]:.10f}  \n' for e, q in zip(s, p))
            open(f'{out}/{lab}.in', 'w').write(new); sums.append(f'{hashlib.sha256(new.encode()).hexdigest()}  {lab}.in\n'); print(lab, nel, m['steps'])
open(f'{out}/SHA256SUMS', 'w').writelines(sums)
