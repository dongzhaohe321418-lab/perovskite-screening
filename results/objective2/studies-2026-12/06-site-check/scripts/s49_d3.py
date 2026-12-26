#!/usr/bin/env python3
"""D3(BJ)-PBE sensitivity of the site model: D3 energies at the DFT geometries (no re-relaxation), added to the PBE energies.  s49_d3.py <out.json>"""
import sys, os, re, gzip, json
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, analyse_nasite as A
RYA = .529177210903; ROOTS = '/home/user/w/data'


def last_geom(t):
    """Species, positions (A), cell (A) of the last SCF printed in a pw.x output."""
    from ase import Atoms
    al = float(re.search(r'lattice parameter \(alat\)\s+=\s+(\S+)', t).group(1)) * RYA
    c = np.array([[float(x) for x in r] for r in re.findall(r'a\(\d\) = \(\s*(\S+)\s+(\S+)\s+(\S+)', t)[-3:]]) * al
    s = re.findall(r'^\s+\d+\s+(\S+)\s+tau\(\s*\d+\) = \(\s*(\S+)\s+(\S+)\s+(\S+)', t, re.M); nat = int(re.search(r'number of atoms/cell\s+=\s+(\d+)', t).group(1)); s = s[-nat:]
    p = np.array([[float(x) for x in r[1:]] for r in s]) * al; sy = [re.match('[A-Z][a-z]?', r[0]).group(0) for r in s]
    if 'CELL_PARAMETERS' in t:
        m = re.findall(r'CELL_PARAMETERS \(?(\w+)[^\n]*\n((?:\s+\S+\s+\S+\s+\S+\n){3})', t)[-1]; u = {'angstrom': 1., 'bohr': RYA}.get(m[0], al); c = np.array(m[1].split(), float).reshape(3, 3) * u
    ap = re.findall(r'ATOMIC_POSITIONS \(?(\w+)\)?\n((?:[A-Z]\S*\s+-?\d\S*\s+-?\d\S*\s+-?\d\S*[^\n]*\n)+)', t)
    if ap and 'tau' in t:
        u, b = ap[-1]; r = [x.split() for x in b.strip().split('\n')]; q = np.array([[float(v) for v in x[1:4]] for x in r])
        p = q @ c if u == 'crystal' else q * {'angstrom': 1., 'bohr': RYA, 'alat': al}[u]; sy = [re.match('[A-Z][a-z]?', x[0]).group(0) for x in r]
    return Atoms(sy, positions=p, cell=c, pbc=True)


def one(a):
    from dftd3.ase import DFTD3
    n, p = a; t = gzip.open(p, 'rt', errors='replace').read() if p.endswith('.gz') else open(p, errors='replace').read(); at = last_geom(t); at.calc = DFTD3(method='PBE', damping='d3bj'); return n, float(at.get_potential_energy()), len(at)


if __name__ == '__main__':
    E = A.read(ROOTS); need = set(n for n in E if n.startswith(('s7_', 's8_')) or re.match(r's2_m(02|12|16|26)_Sr\d+o0_novac', n) or n.startswith('s9_'))
    for m in ('m02', 'm12', 'm16', 'm26'): need |= {'s2_%s_host' % m, 's2_%s_VX53' % m} | {'s2_%s_VX%d' % (m, j) for j in (90, 175, 222, 126, 138)} | {'s3_%s_NaPb%d' % (m, j) for j in (124, 136, 76, 172)}
    need |= {'s3_m02_V175', 's3_m02_Nai', 's3_m02_Ii49', 's3_m02_Ii175', 's3_m02_Ii222', 's2_m02_VB124', 's2_m02_VB136', 's3_m02_NaPb124_V127', 's3_m02_NaPb136_V127', 's3_m02_Nai_V127', 's3_m02_Nai_V175'}; need &= set(E)
    P = {}
    for d, _, fs in os.walk(ROOTS, followlinks=True):
        for f in fs:
            m = re.match(r'(s\d\w*?_.*?)(\.p\d)?\.out(\.gz)?$', f)
            if m and not f.startswith('._') and m.group(1) in need: P.setdefault(m.group(1), os.path.join(d, f))
    with Pool(4) as pool: D = {n: e for n, e, k in pool.imap_unordered(one, sorted(P.items()))}
    json.dump(D, open(sys.argv[1], 'w'), indent=0); print(len(D), 'of', len(need))
