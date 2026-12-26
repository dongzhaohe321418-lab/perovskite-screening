"""Fixed-geometry read-out in m30. usage: read_fixed.py <c1/raw dir> <outputs/fixed dir>
E_b(j) = E[X+V] - E[X] - E[VBj, charge +1] + E[host], in meV; near is Pb136, far is Pb76. The _q0 vacancy cells are not used."""
import glob, gzip, json, re, sys
R = 13605.693123; raw, runs = sys.argv[1:3]
def en(t):
    assert 'JOB DONE' in t and 'convergence NOT' not in t
    return float(re.findall(r'^!\s+total energy\s+=\s+(\S+)', t, re.M)[-1])
def arch(l):
    with gzip.open(f'{raw}/{l}.out.gz', 'rt') as f: return en(f.read())
def run(X, j, leg):
    f = glob.glob(f'{runs}/s4_m30_{X}{j}o0_{leg}/*.out'); assert len(f) == 1
    return en(open(f[0]).read())
h = arch('s2_m30_host'); vb = {j: arch(f's2_m30_VB{j}') for j in (136, 76)}; res = {}
for X in ('Na', 'Bi'):
    e = {j: (run(X, j, 'vac') - run(X, j, 'novac') - vb[j] + h) * R for j in (136, 76)}
    res[X] = {'Eb_136_meV': round(e[136], 2), 'Eb_76_meV': round(e[76], 2), 'near_minus_far_meV': round(e[136] - e[76], 2)}
print(json.dumps(res, indent=1))
