#!/usr/bin/env python3
"""Tranche 9 (2026-12-25): La and Y on Pb124 with the iodide interstitial at bridge I49, host m02. No DFT is run.
Same recipe as s3_m02_BiPb124_Ii49: archived relaxed Bi cell with Bi -> La or Y, archived free set, I...I wall, FIRE to 0.01 eV/A.
Goes into the scripts/ folder of s3_scripts.tar.gz.   s9_pairs.py <threads> <el> [<el>]"""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s3lib as L
P6 = os.path.join(L.CELLS, 'P6'); R9 = os.path.join(L.CELLS, 'T9'); SRC = 's3_m02_BiPb124_Ii49'
if __name__ == '__main__':
    L.THREADS = int(sys.argv[1]); host = L.host_atoms(); calc, _ = L.mace_calc()
    me = L.read_meta(SRC, P6); src = L.read_geom(SRC, L.adopted(SRC, P6), P6); k = [i for i, s in enumerate(L.syms(src)) if s == 'Bi']; assert len(k) == 1 and me['hmap'][k[0]] == 124
    ex = me['hmap'].index(-1); wall = (me['hmap'].index(49), ex)
    for el in sys.argv[2:]:
        n = 's9_m02_%sPb124_Ii49' % el; d = L.cdir(n, R9)
        if os.path.exists(os.path.join(d, 'relaxed.extxyz')): continue
        at = src.copy(); at.symbols[k[0]] = el
        L.new_cell(n, at, me['hmap'], me['free'], {'member': 'm02', 'kind': 'DX', 'el': el, 'sites': [124], 'tot_charge': 0, 'pair': list(wall), 'built_from': SRC + ' (Bi -> %s)' % el}, root=R9)
        L.assert_fixed_at_host(at, me['hmap'], me['free'], host)
        snap, rec = L.relax_wall(at, calc, me['free'], 0.01, wall, logfile=os.path.join(d, 'fire.log'), steps=4000)
        json.dump(rec, open(os.path.join(d, 'relax.json'), 'w'), indent=1); L.write_geom(n, 'relaxed', snap, R9)
        print(time.strftime('%H:%M'), n, rec['steps'], rec['converged'], '%.5f' % rec['E_mace_eV'], rec['pair_I_contacts_lt_4.2A'], '%.0fs' % rec['wall_s'], flush=True)
