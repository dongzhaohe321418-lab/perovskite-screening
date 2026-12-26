"""Figure 2 (version 2): Sr binding, Sr barrier shifts and barriers at true saddles, from raw pw.x outputs.
Usage: python fig2_true_saddles.py     (numpy, scipy, matplotlib). Writes fig2_sr_barriers.png and fig2_true_saddles.csv beside this script.
"""
import csv, gzip, os, re, tarfile
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from scipy import stats

RY = 13605.693123  # meV
out = os.path.dirname(os.path.abspath(__file__)); fig1 = os.path.join(out, 'fig1_data.csv')
partA = os.path.join(out, '../../studies-2026-12/02-true-saddles/dft-outputs/partA'); b5, b7 = (os.path.join(out, f'../qe/{b}.tar.gz') for b in ('b5', 'b7'))
H = ['m00p0', 'm01p0', 'm02p0', 'm02p1']

def energy(txt, name):
    if 'JOB DONE' not in txt or 'convergence NOT achieved' in txt:
        raise ValueError(name + ' did not finish')
    return float(re.findall(r'^!\s+total energy\s+=\s+(\S+) Ry', txt, re.M)[-1]) * RY

new, old = {}, {}
for folder, _, files in os.walk(partA):
    for n in files:
        if re.match(r's8_\w+\.out\.gz$', n):
            new[n[:-7]] = energy(gzip.open(os.path.join(folder, n), 'rt', errors='replace').read(), n)
for p in (b5, b7):
    with tarfile.open(p) as t:
        for m in t.getmembers():
            n = os.path.basename(m.name); q = re.search(r'(m0\dp\d_\w+)\.out$', n)
            if m.isfile() and q and not n.startswith('._'):
                old[q[1]] = energy(t.extractfile(m).read().decode(errors='replace'), n)

kra = lambda E, ts, i, f: E[ts] - (E[i] + E[f]) / 2
K1 = {(h, l): kra(new, *(f's8_{h}_{l}_{x}' for x in ('ts', 'ini', 'fin'))) for h in H for l in ('host', 'Sr_S2', 'Sr_F')}
K0 = {(h, l): kra(old, *(f'{h}_{l}_{x}' for x in ('ci3', 'ini0', 'fin6'))) for h in H for l in ('host', 'N', 'S2', 'F')}
s_new = {(h, q): K1[h, 'Sr_' + q] - K1[h, 'host'] for h in H for q in ('S2', 'F')}
s_old = {(h, q): K0[h, q] - K0[h, 'host'] for h in H for q in ('N', 'S2', 'F')}

with open(os.path.join(out, 'fig2_true_saddles.csv'), 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['hop', 'sr', 'KRA_old_top_meV', 'KRA_true_saddle_meV', 'shift_old_top_meV', 'shift_true_saddle_meV'])
    for h in H: w.writerow([h, 'none', f"{K0[h,'host']:.2f}", f"{K1[h,'host']:.2f}", '', ''])
    for q in ('N', 'S2', 'F'):
        for h in H:
            t = (h, q) in s_new
            w.writerow([h, q, f'{K0[h,q]:.2f}', f"{K1[h,'Sr_'+q]:.2f}" if t else '', f'{s_old[h,q]:.2f}', f'{s_new[h,q]:.2f}' if t else ''])

bind = {r['host']: float(r['first_minus_far_meV']) for r in csv.DictReader(open(fig1)) if r['substituent'] == 'Sr' and r['host'] in ('m02', 'm12', 'm16', 'm26')}  # the table also holds a mean row
assert len(bind) == 4

def ci(v):
    v = np.array(v, float)
    return v.mean(), stats.t.ppf(.975, len(v) - 1) * v.std(ddof=1) / len(v) ** .5

plt.rcParams.update({'font.size': 9, 'axes.labelsize': 9, 'legend.fontsize': 7, 'xtick.labelsize': 7, 'ytick.labelsize': 7,
                     'axes.spines.top': False, 'axes.spines.right': False, 'legend.frameon': False, 'savefig.dpi': 400, 'savefig.bbox': 'tight'})
BLUE, DARK, G = '#0072B2', '#444444', '#6B6B6B'
col = {'S2': BLUE, 'F': '#555555'}; mk = dict(zip(H, 'osD^')); kT = 25.852
fig = plt.figure(figsize=(7.05, 3.5), layout='constrained'); gs = fig.add_gridspec(1, 3, width_ratios=[.7, 1.75, 1.3])
a, b, c = [fig.add_subplot(g) for g in gs]
for i, h in enumerate(['m02', 'm12', 'm16', 'm26']):
    a.plot(-.24 + .16*i, bind[h], 'P', color=DARK, ms=5, mec='white', mew=.4)
    a.text(-.24 + .16*i, bind[h] - 9, h, fontsize=7, ha='center', va='top', rotation=90, color=G)
m, e = ci(list(bind.values())); print('binding mean %.1f, 95 %% CI %.1f to %.1f meV' % (m, m - e, m + e)); a.errorbar(.55, m, yerr=e, fmt='_', color=DARK, ms=9, mew=2, capsize=3, lw=1.4)
a.axhline(0, color='k', lw=.7); a.set_xlim(-.42, .75); a.set_ylim(-20, 210); a.set_xticks([.1], ['nearest\nneighbour'])
a.set_xlabel('Sr position'); a.set_ylabel('Sr\u2013V$_\\mathrm{I}^{+}$ binding vs far site (meV)')
b.axhspan(-kT, kT, color='#EDEDED', lw=0, zorder=0); b.axhline(0, color='k', lw=.7, zorder=1)
for j, q in enumerate(('N', 'S2', 'F')):
    for i, h in enumerate(H):
        b.plot(j - .32 + .09*i, s_old[h, q], mk[h], mfc='white', mec=G, ms=4, mew=.9, zorder=3)
        if q != 'N': b.plot(j + .10 + .09*i, s_new[h, q], mk[h], color=col[q], ms=4.8, mec='white', mew=.4, zorder=3)
    if q != 'N':
        m, e = ci([s_new[h, q] for h in H]); print(q, 'mean %.1f, 95 %% CI %.1f to %.1f meV' % (m, m - e, m + e))
        b.errorbar(j + .50, m, yerr=e, fmt='_', color=col[q], ms=8, mew=2, capsize=3, lw=1.4, zorder=3)
b.text(-.44, -29, 'no value at true\nsaddles yet', fontsize=7, color=G, va='top')
b.text(2.7, kT + 1.5, '\u00b1$k_\\mathrm{B}T$ (300 K)', fontsize=7, color=G, ha='right', va='bottom')
b.set_xlim(-.5, 2.75); b.set_ylim(-42, 68); b.set_xticks([-.1, 1.05, 2.05], ['nearest\nneighbour', 'second\nshell', 'far'])
b.set_xlabel('Sr position relative to the hop'); b.set_ylabel('Barrier shift caused by Sr (meV)')
for i, h in enumerate(H):
    k0, k1 = K0[h, 'host'], K1[h, 'host']
    if k0 - k1 > 25: c.annotate('', (i, k1 + 9), (i, k0 - 9), arrowprops=dict(arrowstyle='-|>', color='#A0A0A0', lw=.9, mutation_scale=7, shrinkA=0, shrinkB=0), zorder=1)
    c.plot(i, k0, mk[h], mfc='white', mec=G, ms=5, mew=1); c.plot(i, k1, mk[h], color='k', ms=5.5, mec='white', mew=.4)
c.set_xticks(range(4), [f'{h[:3]}\nhop {int(h[-1])+1}' for h in H]); c.set_xlim(-.5, 3.5); c.set_ylim(0, 460)
c.set_xlabel('Host and hop'); c.set_ylabel('Barrier without Sr (meV)')
hd = [Line2D([], [], marker=mk[h], ls='', color=G, ms=4.5, label=f'{h[:3]}, hop {int(h[-1])+1}') for h in H]
hd += [Line2D([], [], marker='o', ls='', color='k', ms=5, label='at true saddle (DFT)'),
       Line2D([], [], marker='o', ls='', mfc='white', mec=G, ms=4.5, label='at earlier band top (DFT)'),
       Line2D([], [], color=G, marker='_', ls='', ms=8, mew=2, label='mean, 95 % CI (true saddles)')]
fig.legend(handles=hd, loc='outside lower center', ncols=4, handletextpad=.4, columnspacing=1.4)
for ax, l, dx in ((a, 'a', -.62), (b, 'b', -.17), (c, 'c', -.24)):
    ax.text(dx, 1.02, l, transform=ax.transAxes, fontsize=10, fontweight='bold', va='bottom')
fig.savefig(os.path.join(out, 'fig2_sr_barriers.png'))
