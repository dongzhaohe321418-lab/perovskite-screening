#!/usr/bin/env python3
"""Bulk SrI2 (Pbca, Z = 8) inputs in the settings of the other bulk cells. s45_sri2.py <folder of bulk inputs>"""
import sys, os
import numpy as np
from ase.spacegroup import crystal
a = crystal(['Sr', 'I', 'I'], [(.1105, .4505, .2764), (.2020, .1077, .1630), (-.0341, .2682, .0054)], spacegroup=61, cellpar=[15.22, 8.22, 7.90, 90, 90, 90]); assert len(a) == 24
D = a.get_all_distances(mic=True); s = np.array(a.get_chemical_symbols())
print('Sr-I shells', np.round(np.sort(D[0][s == 'I'])[:9], 2), 'min I-I', round(D[np.ix_(s == 'I', s == 'I')][D[np.ix_(s == 'I', s == 'I')] > 0].min(), 2), 'min Sr-Sr', round(np.sort(D[0][s == 'Sr'])[1], 2), 'spread', np.ptp([np.sort(D[i][s == 'I'])[:7].sum() for i in np.flatnonzero(s == 'Sr')]).round(6))
for v in ('exp', 'vcr'):
    t = open(os.path.join(sys.argv[1], 's7_bulk_PbI2_%s.in' % v)).read(); L = 's8_bulk_SrI2_' + v; t = t.replace('s7_bulk_PbI2_' + v, L).replace('nat              = 3', 'nat              = 24')
    t = t.replace('Pb 207.2 Pb.pbe-dn-rrkjus_psl.1.0.0.UPF', 'Sr 87.62 Sr.pbe-spn-rrkjus_psl.1.0.0.UPF').replace('10 10 6 0 0 0', '2 4 4 0 0 0'); i = t.index('CELL_PARAMETERS')
    t = t[:i] + 'CELL_PARAMETERS angstrom\n' + '\n'.join(' '.join('%.10f' % x for x in r) for r in a.cell.array) + '\n\nATOMIC_POSITIONS crystal\n' + ''.join('%s %.10f %.10f %.10f\n' % (e, *p) for e, p in zip(s, a.get_scaled_positions()))
    open(os.path.join(sys.argv[2], L + '.in'), 'w').write(t)
