"""Read-out. usage: analyse.py <c2/raw dir> <refs dir> <runs dir | selftest>. Energies are used only for cells that converged."""
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from relaxlib import *
raw, refs, runs = sys.argv[1:4]
host = read_xyz(f'{refs}/s2_m30_host.relaxed.extxyz'); cell = host[2]
free = {j: json.load(open(next(f'{refs}/{f}' for f in os.listdir(refs) if re.search(rf'B{j}\D', f) and f.endswith('.json'))))['free'] for j in (136, 76)}
def ref(l):
    f = sorted(glob.glob(f'{raw}/s2r_m30_{l}.p*.out.gz')); s, p, c = read_xyz(f'{refs}/s2r_m30_{l}.final.extxyz')
    r = parse_relax(f, len(s), c); assert r['conv'] and abs(r['pos'] - p).max() < 1e-6; return r['E'][-1], (s, p, c)
R = {l: ref(l) for l in ('hostB136', 'VB136', 'hostB76', 'VB76')}
def cell_result(X, j, vac):
    leg = 'vac' if vac else 'novac'
    if runs == 'selftest': f = sorted(glob.glob(f'{raw}/s2r_m30_{X}{j}o0_{leg}.p*.out.gz'))
    else: f = sorted(glob.glob(f'{runs}/s4r_m30_{X}{j}o0_{leg}/*.p?.out'))
    if not f: return None
    r = parse_relax(f, 233 - vac, cell)
    if not r['conv']: return dict(converged=False, n_config=r['n'])
    c = (r['sym'], r['pos'], cell); st = read_xyz(f'{refs}/s2r_m30_Sr{j}o0_{leg}.final.extxyz')
    par = ('VB' if vac else 'hostB') + str(j)
    return dict(converged=True, n_config=r['n'], E_Ry=r['E'][-1], dE_from_start_meV=(r['E'][-1] - r['E'][0]) * RY_MEV, partner=par,
                check4_bonds_kept=bonds(*st) == bonds(*c), check5=partner(c, R[par][1], vac, vac, j, free[j], host))
res = {}
for X in (('Sr',) if runs == 'selftest' else ('Na', 'Bi')):
    d = {f'{j}{"_V" if v else ""}': cell_result(X, j, v) for j in (136, 76) for v in (0, 1)}
    for j in (136, 76):
        a, b = d[f'{j}'], d[f'{j}_V']
        if a and b and a['converged'] and b['converged']:
            d[f'Eb_{j}_meV'] = (b['E_Ry'] - a['E_Ry'] - R[f'VB{j}'][0] + R[f'hostB{j}'][0]) * RY_MEV
            d[f'valid_{j}'] = all(x['check4_bonds_kept'] and x['check5']['check5'] and x['check5']['fa_turn_below_10'] for x in (a, b))
    if 'Eb_136_meV' in d and 'Eb_76_meV' in d: d['near_minus_far_meV'] = d['Eb_136_meV'] - d['Eb_76_meV']
    res[X] = d
if runs == 'selftest':
    res['VB76_vs_hostB76'] = partner(R['VB76'][1], R['hostB76'][1], 1, 0, IV, free[76], host)
print(json.dumps(res, indent=1))
