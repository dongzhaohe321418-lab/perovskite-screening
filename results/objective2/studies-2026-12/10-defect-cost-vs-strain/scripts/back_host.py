#!/usr/bin/env python3
"""Release a strained relaxed host to zero strain and relax. Same minimum as the zero-strain host = smooth response. back_host.py <member> <tag>"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s8_strain as X
L = X.L; m, t = sys.argv[1:3]; root = X.ROOT8(m); L.THREADS = 1; calc, _ = L.mace_calc(); z = X.host_of(m); a = L.read_geom(X.name(m, t, 'host'), 'relaxed', root); N = list(range(X.N))
b = X.rigid_strain(a, L.molecules(a), 1 / (1 + X.STRAIN[t]) - 1); assert np.allclose(b.cell.array, z.cell.array, atol=1e-8); b.set_cell(z.cell.array, scale_atoms=False)
r2 = root + '/back'; os.makedirs(r2, exist_ok=True); n = '%s_from_%s' % (X.name(m, 'z', 'host'), t)
if not os.path.exists(os.path.join(r2, n, 'meta.json')): L.new_cell(n, b, N, N, {'member': m, 'defect': 'host', 'tot_charge': 0, 'diagnostic': True}, root=r2)
X.do_relax(r2, n, calc, None, fmax=0.005); b = L.read_geom(n, 'relaxed', r2); e = lambda p: json.load(open(p + '/relax.json'))['E_mace_eV']
print('released host against the zero-strain host: dE %.1f meV, largest FA difference %.1f deg, largest shift of a heavy atom %.3f A' % (1e3 * (e(L.cdir(n, r2)) - e(L.cdir(X.name(m, 'z', 'host'), root))), max(v[0] for v in L.fa_rotations(b, N, z).values()), np.linalg.norm(L.mic(b.positions - z.positions, z.cell.array), axis=1)[np.array(L.syms(z)) != 'H'].max()), flush=True)
