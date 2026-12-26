#!/usr/bin/env python3
"""pw.x inputs of bulk LaI3 and YI3, settings of the Na-site bulk cells (50/400 Ry, Gaussian 0.005 Ry, conv_thr 1e-10).
exp: experimental lattice, ions relaxed. vcr: cell and ions relaxed.   s9_bulk.py <output folder>
Lattices: LaI3 Cmcm 4.34 x 14.1 x 10.07 A (ICSD 31596, as listed at discover.materialscloud.org/materials/901);
YI3 R-3, a 7.4864, c 20.88 A (Acta Cryst. E 61, i151, 2005, as listed at discover.materialscloud.org/materials/9761).
Atom positions are starting values of the PuBr3 and BiI3 prototypes; they are relaxed in both runs.
K meshes: spacing no coarser than 10x10x6 of PbI2."""
import os, sys, math
import numpy as np
UPF = {'La': 'La.pbe-spfn-rrkjus_psl.1.0.0.UPF', 'Y': 'Y.pbe-spn-rrkjus_psl.1.0.0.UPF', 'I': 'I.pbe-n-rrkjus_psl.1.0.0.UPF'}
MASS = {'La': 138.90547, 'Y': 88.90584, 'I': 126.90447}


def lai3():
    a, b, c = 4.34, 14.1, 10.07; C = np.array([[a / 2, -b / 2, 0], [a / 2, b / 2, 0], [0, 0, c]])
    y1, y2, z2 = -.07, .36, -.05
    at = [('La', (0, .25, .25)), ('La', (0, -.25, .75)), ('I', (0, y1, .25)), ('I', (0, -y1, .75)),
          ('I', (0, y2, z2)), ('I', (0, -y2, -z2)), ('I', (0, -y2, z2 + .5)), ('I', (0, y2, .5 - z2))]
    return C, [(s, np.array(f) * [a, b, c]) for s, f in at], (11, 11, 5)


def yi3():
    a, c = 7.4864, 20.88; A = np.array([[a, 0, 0], [-a / 2, a * math.sqrt(3) / 2, 0], [0, 0, c]])
    C = np.array([[2 / 3, 1 / 3, 1 / 3], [-1 / 3, 1 / 3, 1 / 3], [-1 / 3, -2 / 3, 1 / 3]]) @ A
    x, y, z = 1 / 3, 0.0, .0785; at = [('Y', (0, 0, 1 / 6)), ('Y', (0, 0, -1 / 6))]
    at += [('I', p) for p in ((x, y, z), (-y, x - y, z), (y - x, -x, z), (-x, -y, -z), (y, y - x, -z), (x - y, x, -z))]
    return C, [(s, np.array(f) @ A) for s, f in at], (7, 7, 7)


def nn(C, at):
    m = at[0][1]; d = sorted(float(np.linalg.norm(p + np.array(n) @ C - m)) for s, p in at if s == 'I' for n in np.ndindex(7, 7, 7) for n in [tuple(np.array(n) - 3)])
    return [round(x, 2) for x in d[:9]]


def text(lab, C, at, k, vc):
    el = at[0][0]
    return f"""&CONTROL
   calculation      = '{'vc-relax' if vc else 'relax'}'
   verbosity        = 'low'
   tstress          = .true.
   tprnfor          = .true.
   outdir           = './tmp'
   prefix           = '{lab}'
   disk_io          = 'low'
   pseudo_dir       = '/data/pseudo'
   nstep            = 80
   etot_conv_thr    = 1e-06
   forc_conv_thr    = 1e-04
/
&SYSTEM
   ibrav            = 0
   nat              = 8
   ntyp             = 2
   ecutwfc          = 50.0
   ecutrho          = 400.0
   occupations      = 'smearing'
   smearing         = 'gaussian'
   degauss          = 0.005
/
&ELECTRONS
   electron_maxstep = 200
   conv_thr         = 1e-10
   mixing_beta      = 0.4
/
&IONS
   ion_dynamics     = 'bfgs'
/
&CELL
   cell_dynamics    = 'bfgs'
   press_conv_thr   = 0.1
/
ATOMIC_SPECIES
{el} {MASS[el]} {UPF[el]}
I {MASS['I']} {UPF['I']}

K_POINTS automatic
{k[0]} {k[1]} {k[2]}  0 0 0

CELL_PARAMETERS angstrom
""" + ''.join('%.12f %.12f %.12f\n' % tuple(v) for v in C) + '\nATOMIC_POSITIONS angstrom\n' + ''.join('%s %.12f %.12f %.12f\n' % (s, *p) for s, p in at)


if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for nm, f in (('LaI3', lai3), ('YI3', yi3)):
        C, at, k = f(); B = np.linalg.inv(C).T
        print(nm, 'volume per formula unit %.1f A3' % (abs(np.linalg.det(C)) / 2), 'M-I', nn(C, at), 'k spacing (1/A)', [round(float(np.linalg.norm(b)) / n, 4) for b, n in zip(B, k)])
        for v in ('exp', 'vcr'):
            lab = 's9_bulk_%s_%s' % (nm, v); open(os.path.join(out, lab + '.in'), 'w').write(text(lab, C, at, k, v == 'vcr'))
    a, c = 4.557, 6.979; print('PbI2 reference k spacing', round(2 / (math.sqrt(3) * a) / 10, 4), round(1 / c / 6, 4))
