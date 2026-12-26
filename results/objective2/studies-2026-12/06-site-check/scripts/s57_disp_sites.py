"""Na site shares and Sr solubility with PBE alone and with D3(0), D4, D3(BJ), at the first geometries and with the line-minimum geometry shifts (s55_line.py)."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, analyse_nasite as A, analyse_srsite as R, s54_final_na as Z
E = R.read_sr('/home/user/w/data'); disp = json.load(open(sys.argv[1])); out = []
for k in disp: disp[k]['s8_bulk_SrI2_vcr'] = disp[k]['s8_bulk_SrI2_exp']
LM = {'m02': dict(Na_i=-.067, Na_Pb=-.030, V_I=-.006), 'm26': dict(Na_i=-.120, Na_Pb=-.015, V_I=-.059)}; LM['m12'] = LM['m16'] = {k: (LM['m02'][k] + LM['m26'][k]) / 2 for k in LM['m02']}
Z0 = {k: 0. for k in LM['m02']}
for nm in ('PBE', 'd3zero', 'd4', 'd3bj'):
    D = disp.get(nm); e = {n: E[n] + (D[n] if D else 0) for n in E if n in disp['d4']}
    for g, S in (('first geometry', None), ('line minimum', LM)):
        o = []
        for m in ('m02', 'm12', 'm16', 'm26'):
            X = Z.model(e, m, S[m] if S else Z0); s = [A.solve(X, A.potentials(e, d), .01) for d in (-.2, -.1, 0)]; v = [(x['conc']['V_I'] + x['conc']['NaPb-V_I']) / min(.01, x['soluble']) for x in s]
            out.append(dict(disp=nm, geom=g, host=m, f_Pb=[x['share']['Pb'] for x in s], V_per_Na=v, soluble=[x['soluble'] for x in s])); o.append(m + ' ' + '/'.join('%.0f' % (100 * x['share']['Pb']) for x in s) + ' V ' + '/'.join('%.2f' % x for x in v))
        print('%-7s %-15s' % (nm, g), ' | '.join(o))
    mu = A.potentials(e, 0); r = {m: round(float(min(A.table(e, m)['Na_i']) - np.mean(A.table(e, m)['Na_Pb']) - 2 * np.mean(A.table(e, m)['V_I']) - mu['PbI2']), 2) for m in LM}; q = R.pots(e, 0, 'vcr')
    print('   reaction', r, 'near-far', {k: round(v['near_minus_far']) for k, v in A.assoc(e).items() if v['near_minus_far']}, 'Sr dH', {m: round(float(np.mean(R.srpb(e, m)) + q['PbI2'] - q['SrI2']), 3) for m in ('m02', 'm12', 'm16', 'm26')})
json.dump(out, open(sys.argv[2], 'w'), indent=1, default=float)
