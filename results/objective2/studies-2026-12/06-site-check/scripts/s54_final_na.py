#!/usr/bin/env python3
"""Final Na read-out: the site model with the force-corrected DFT energies.  s54_final_na.py <outputs> <d3.json> <out.json>
Shift of a defect = (E[s9 defect] - E[s9 host, same region]) - (E[first defect] - E[host]); measured in m02 and m26 and applied to that defect's energy.
m12 and m16 have no corrected cells: they get the mean of the two shifts (extrapolation)."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, analyse_nasite as A
SRC = {'m02': dict(Na_i='s3_m02_Nai', Na_Pb='s3_m02_NaPb124', V_I='s2_m02_VX53'), 'm26': dict(Na_i='s7_m26_Naifar', Na_Pb='s3_m26_NaPb124', V_I='s2_m26_VX53')}; LAB = dict(Na_i='Nai', Na_Pb='NaPb', V_I='V')


def shifts(e):
    s = {m: {k: e['s9_%s_%s' % (m, LAB[k])] - e['s9_%s_%s_host' % (m, LAB[k])] - e[n] + e['s2_%s_host' % m] for k, n in c.items()} for m, c in SRC.items()}
    s['m12'] = s['m16'] = {k: (s['m02'][k] + s['m26'][k]) / 2 for k in LAB}; return s


def model(e, m, sh):
    T0 = A.table(e); X0 = A.Xset(e, T0); T = A.table(e, m); X = dict(X0); b = X0['NaPb-V_I'] - X0['Na_Pb'] - T0['V_I'][0]; p = X0['NaPb-Na_i'] - X0['Na_Pb'] - X0['Na_i']
    X['Na_Pb'] = np.mean(T['Na_Pb']) + sh['Na_Pb']; X['V_I'] = np.mean(T['V_I']) + sh['V_I']; X['Na_i'] = min(T['Na_i']) + sh['Na_i']
    X['NaPb-V_I'] = X['Na_Pb'] + T['V_I'][0] + sh['V_I'] + b; X['NaPb-Na_i'] = X['Na_Pb'] + X['Na_i'] + p; return X


if __name__ == '__main__':
    E = A.read(sys.argv[1]); D = json.load(open(sys.argv[2])); F = {n: E[n] + D[n] for n in E if n in D}; P = {n: E[n] for n in F}
    out = {'shifts_eV': shifts(P), 'gain_eV': {n: E[n] - E[s] for n, s in ((f's9_{m}_{LAB[k]}', SRC[m][k]) for m in SRC for k in LAB)} | {f's9_{m}_{LAB[k]}_host': E[f's9_{m}_{LAB[k]}_host'] - E[f's2_{m}_host'] for m in SRC for k in LAB}, 'scan': []}
    print('DFT gain, meV:', {k: round(1000 * v) for k, v in out['gain_eV'].items()}); print('shift, meV:', {m: {k: round(1000 * v) for k, v in s.items()} for m, s in out['shifts_eV'].items()})
    for nm, e in (('PBE', P), ('PBE+D3', F)):
        S = shifts(e)
        for m in ('m02', 'm12', 'm16', 'm26'):
            X = model(e, m, S[m])
            for case, sh, eps in (('central', {}, 10), ('Na_i,Na_A -0.15', {'Na_i': -.15, 'Na_FA': -.15, 'Na_Cs': -.15, 'NaPb-Na_i': -.15}, 10), ('Na_Pb -0.15', {'Na_Pb': -.15, 'NaPb-V_I': -.15, 'NaPb-Na_i': -.15}, 10), ('eps 5', {}, 5), ('eps 25', {}, 25)):
                row = []
                for d in np.arange(-.4, .001, .05):
                    s = A.solve(X, A.potentials(e, d), .01, eps=eps, shift=sh); n = min(.01, s['soluble']); c = s['conc']
                    row.append(dict(xc=nm, host=m, case=case, eps=eps, d=round(float(d), 2), f_Pb=s['share']['Pb'], f_i=s['share']['i'], V_per_Na=(c['V_I'] + c['NaPb-V_I']) / n, soluble=s['soluble']))
                out['scan'] += row; r = [row[4], row[6], row[8]]
                print('%-7s %s %-16s d=-0.2/-0.1/0: Pb %s  V/Na %s  sol%% %s' % (nm, m, case, ' '.join('%.3f' % x['f_Pb'] for x in r), ' '.join('%.3f' % x['V_per_Na'] for x in r), ' '.join('%.2g' % (100 * x['soluble']) for x in r)))
        r0 = lambda m: A.table(e, m)
        out['reaction_' + nm] = {m: float(min(r0(m)['Na_i']) + S[m]['Na_i'] - np.mean(r0(m)['Na_Pb']) - S[m]['Na_Pb'] - 2 * (np.mean(r0(m)['V_I']) + S[m]['V_I']) - A.potentials(e, 0)['PbI2']) for m in S}; print(nm, 'reaction', out['reaction_' + nm])
    json.dump(out, open(sys.argv[3], 'w'), indent=1, default=float)
