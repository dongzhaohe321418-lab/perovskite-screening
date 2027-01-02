#!/usr/bin/env python3
"""Inputs of the La/Y follow-up. make_followup.py <la-y-donor folder> <YI3 pre-relaxed positions .npy> <LaI3_vcr output> <LaI3_exp output of the first run>
Pairs: unchanged. YI3: same input, start positions pre-relaxed with MACE-MP-0 at the experimental lattice. LaI3: one SCF at the last cell and positions of the unfinished relaxation."""
import sys, os, re, hashlib, numpy as np
D, npy = sys.argv[1:3]; outs = dict(vcr=sys.argv[3], exp=sys.argv[4]); O = D + '/followup/inputs/'; R = lambda n: open('%s/inputs/%s.in' % (D, n)).read(); T = {}
for el in ('La', 'Y'): T['s9_m02_%sPb124_Ii49' % el] = R('s9_m02_%sPb124_Ii49' % el)
p = np.load(npy); q = p[:, :2]; c, s = -.5, 3 ** .5 / 2; C = np.array([[float(x) for x in l.split()] for l in R('s9_bulk_YI3_exp').split('CELL_PARAMETERS')[1].split('\n')[1:4]])
def same(a):      # is a the same structure as p, atoms in any order?
    for x, k in zip(a, 'YYIIIIII'):
        f = (p - x) @ np.linalg.inv(C); f -= np.round(f); i = np.linalg.norm(f @ C, axis=1).argmin(); assert np.linalg.norm(f @ C, axis=1)[i] < 1e-5 and 'YYIIIIII'[i] == k
same(-p); same(np.c_[c * q[:, 0] - s * q[:, 1], s * q[:, 0] + c * q[:, 1], p[:, 2]]); print('YI3 start keeps the inversion and the threefold axis')
for v in ('vcr', 'exp'):
    t = R('s9_bulk_YI3_' + v); h = t[:t.index('ATOMIC_POSITIONS')]; T['s9_bulk_YI3_' + v] = h + 'ATOMIC_POSITIONS angstrom\n' + ''.join('%s %.12f %.12f %.12f\n' % (k, *x) for k, x in zip('YYIIIIII', p))
for v, out in outs.items():
    b = open(out).read(); pos = re.findall(r'ATOMIC_POSITIONS \(angstrom\)\n((?:[A-Z].*\n){8})', b)[-1]
    t = R('s9_bulk_LaI3_' + v); cell = re.findall(r'CELL_PARAMETERS \(angstrom\)\n((?:.*\n){3})', b)[-1] if v == 'vcr' else ''.join(l + '\n' for l in t.split('CELL_PARAMETERS')[1].split('\n')[1:4])
    h = re.sub(r"calculation( *)= '[a-z-]+'", r"calculation\1= 'scf'", t[:t.index('CELL_PARAMETERS')]).replace('s9_bulk_LaI3_' + v, 's9_bulk_LaI3_%ssp' % v)
    h = re.sub(r'&(IONS|CELL)\b.*?\n/\n', '', h, flags=re.S); assert "'scf'" in h and '&IONS' not in h and '&CELL' not in h
    T['s9_bulk_LaI3_%ssp' % v] = h + 'CELL_PARAMETERS angstrom\n' + cell + '\nATOMIC_POSITIONS angstrom\n' + pos
order = ['s9_m02_LaPb124_Ii49', 's9_m02_YPb124_Ii49', 's9_bulk_YI3_vcr', 's9_bulk_YI3_exp', 's9_bulk_LaI3_vcrsp', 's9_bulk_LaI3_expsp']
for n in order: open(O + n + '.in', 'w').write(T[n])
open(O + 'ORDER_RUN', 'w').write('\n'.join(order) + '\n'); open(O + 'SHA256SUMS', 'w').write(''.join('%s  %s.in\n' % (hashlib.sha256(T[n].encode()).hexdigest(), n) for n in order))
