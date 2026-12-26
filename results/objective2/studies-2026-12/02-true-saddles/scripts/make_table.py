#!/usr/bin/env python3
"""Write true_saddle_orb.csv from the ORB records in geometries.tar.gz. usage: python make_table.py   (standard library only)

KRA = E(saddle) - [E(start) + E(end)]/2. dKRA_matched uses the dopant-free cell with the same FA orientation where an FA of the
dopant cell differs by more than 10 degrees from the common dopant-free cell (amendment 3 of PRESPEC.md)."""
import csv, json, os, tarfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
J = {}
with tarfile.open(os.path.join(ROOT, 'geometries.tar.gz')) as t:
    for m in t:
        if m.name.endswith(('.json', '.trial')):
            J[m.name.split('/', 1)[1]] = json.load(t.extractfile(m))
rows = []
for hop in ('m00p0', 'm01p0', 'm02p0', 'm02p1'):
    host = J[f'{hop}/host.json']
    rows.append([hop, 'none', '', round(host['KRA_meV'], 1), '', '', ''])
    for el in ('Sr', 'Bi'):
        for pos in ('S2', 'F', 'Ei', 'Ej'):
            d = J[f'{hop}/{el}_{pos}.json']
            e = {x: host[x]['E32'] for x in ('ini', 'ts', 'fin')}
            for x in e:
                m = J.get(f'{hop}/match_{el}_{pos}_{x}.trial')
                if m and max(m['fa_vs_host'].values(), default=0) > 10:
                    e[x] = m['E32']
            matched = d['KRA_meV'] - 1e3 * (e['ts'] - (e['ini'] + e['fin']) / 2)
            tilt = d['dE_meV'] - 1e3 * (e['fin'] - e['ini'])
            rows.append([hop, el, pos, round(d['KRA_meV'], 1), round(d['KRA_meV'] - host['KRA_meV'], 1), round(matched, 1), round(tilt, 1)])
with open(os.path.join(ROOT, 'true_saddle_orb.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['hop', 'dopant', 'position', 'KRA_meV', 'dKRA_common_host_meV', 'dKRA_matched_meV', 'd_end_minus_start_matched_meV'])
    w.writerows(rows)
