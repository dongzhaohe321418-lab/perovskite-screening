#!/usr/bin/env python3
"""Figure 1 and the superseded Figure 2 (old barrier tops) from fig1_data.csv, fig2_data.csv and the converged NEB in ../qe/. usage: python make_figures_1_2.py
Figure 3 is drawn by na_threshold_model.py. The numbers are checked against the raw outputs by check_numbers.py."""
import csv, io, os, tarfile
import numpy as np
from scipy import stats
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({'font.size': 8, 'axes.labelsize': 8, 'xtick.labelsize': 7.5, 'ytick.labelsize': 7.5, 'legend.frameon': False,
                     'axes.spines.top': False, 'axes.spines.right': False, 'axes.linewidth': .7})
NA, SR, BI, SECOND, GREY = '#0072B2', '#444444', '#C45100', '#0072B2', '#6B6B6B'
HOSTS = ('m02', 'm12', 'm16', 'm26'); HOPS = ('m00p0', 'm01p0', 'm02p0', 'm02p1'); MARK = 'osD^'; KT = .08617333262 * 300
rows = lambda f: list(csv.DictReader(open(os.path.join(HERE, f))))
r1, r2 = rows('fig1_data.csv'), rows('fig2_data.csv')
A = {el: [float(r['first_minus_far_meV']) for h in HOSTS for r in r1 if r['host'] == h and r['substituent'] == el] for el in ('Na', 'Sr', 'Bi')}
def shifts(series, pos, hops): return [float(r['barrier_shift_meV']) for h in hops for r in r2 if (r['series'], r['Sr_position'], r['hop']) == (series, pos, h)]


def bar(ax, x, v, c, **k):
    v = np.array(v); m = v.mean(); h = stats.t.ppf(.975, len(v) - 1) * v.std(ddof=1) / len(v) ** .5
    ax.errorbar(x, m, yerr=h, fmt='_', color=c, ms=9, mew=2, capsize=3, lw=1.4, zorder=4); return m, h


def letter(ax, s, dx): ax.text(dx, 1.03, s, transform=ax.transAxes, fontweight='bold', fontsize=10)


def fig1():
    fig, ax = plt.subplots(figsize=(3.5, 3.4), layout='constrained')
    for i in range(4):
        o = -.09 + .06 * i; ax.plot([o, 1 + o, 2 + o], [A[el][i] for el in A], color='#B5B5B5', lw=.8, zorder=1)
        for j, (el, c) in enumerate(zip(A, (NA, SR, BI))): ax.plot(j + o, A[el][i], MARK[i], ms=4.8, mfc=c, mec='white', mew=.4, zorder=3)
    for j, (el, c, o) in enumerate(zip(A, (NA, SR, BI), (-.32, -.32, .32))):
        m, h = bar(ax, j + o, A[el], c); ax.text(j + o, m + h + 9, f'{m:+.0f}'.replace('-', '\u2212'), ha='center', va='bottom', color=c)
    ax.axhline(0, color='k', lw=.7, zorder=0); ax.set(xlim=(-.6, 2.65), ylim=(-200, 300), ylabel='Binding to V$_\\mathrm{I}^{+}$ relative to a far site (meV)')
    ax.set_xticks([0, 1, 2], ['Na on Pb\n(charge \u22121)', 'Sr on Pb\n(neutral)', 'Bi on Pb\n(charge +1)'])
    ax.text(2.6, 6, 'repels', color=GREY, fontsize=7, va='bottom', ha='right'); ax.text(2.6, -8, 'attracts', color=GREY, fontsize=7, va='top', ha='right')
    hd = [Line2D([], [], marker=m, ls='', color=GREY, ms=4.5, label=h) for h, m in zip(HOSTS, MARK)] + [Line2D([], [], color=GREY, marker='|', ms=5, label='mean, 95 % CI')]
    fig.legend(handles=hd, loc='outside lower center', ncols=5, fontsize=7, handletextpad=.4, columnspacing=.8, title='Host cell', title_fontsize=7)
    fig.savefig(os.path.join(HERE, 'fig1_binding.png'), dpi=300)


def fig2():
    fig = plt.figure(figsize=(7.1, 3.6), layout='constrained'); a, b, c = (fig.add_subplot(g) for g in fig.add_gridspec(1, 3, width_ratios=[.7, 1.75, 1.3]))
    for i, h in enumerate(HOSTS):
        x = -.24 + .16 * i; a.plot(x, A['Sr'][i], 'o', color=SR, ms=4.8); a.text(x, A['Sr'][i] - 9, h, fontsize=7, ha='center', va='top', rotation=90, color=GREY)
    bar(a, .55, A['Sr'], SR); a.axhline(0, color='k', lw=.7)
    a.set(xlim=(-.42, .75), ylim=(-20, 210), xlabel='Sr position', ylabel='Sr\u2013V$_\\mathrm{I}^{+}$ binding vs far site (meV)'); a.set_xticks([.1], ['nearest\nneighbour'])
    b.axhspan(-KT, KT, color='#EDEDED', lw=0, zorder=0); b.axhline(0, color='k', lw=.7, zorder=1)
    for j, (q, col) in enumerate((('nearest', '#8A5A00'), ('second shell', SECOND), ('far', '#555555'))):
        v = shifts('free FA, DFT on ORB band', q, HOPS); bar(b, j + .2, v, col)
        for i in range(4): b.plot(j - .28 + .12 * i, v[i], MARK[i], color=col, ms=4.8, mec='white', mew=.4, zorder=3)
        for i, y in enumerate(shifts('fixed FA, DFT on MACE band', q, HOPS[:2])): b.plot(j + .32 + .1 * i, y, MARK[i], mfc='white', mec=GREY, ms=4, mew=.9, zorder=3)
    b.plot(.6, shifts('converged DFT NEB', 'second shell', HOPS[:1])[0], '*', mfc='white', mec=SECOND, ms=7, mew=.9, zorder=4)
    b.set(xlim=(-.55, 2.6), ylim=(-42, 68), xlabel='Sr position relative to the hop', ylabel='Barrier shift caused by Sr (meV)'); b.set_xticks([0, 1, 2], ['nearest\nneighbour', 'second\nshell', 'far'])
    b.text(2.57, KT - 1.5, '\u00b1$k_\\mathrm{B}T$ (300 K)', fontsize=7, color=GREY, ha='right', va='top')
    with tarfile.open(os.path.join(HERE, '..', 'qe', 'm00-converged-NEB.tar.gz')) as t:
        for k, col, mk, ls, l in (('host', 'k', 'o', '-', 'no Sr'), ('S2', SECOND, 's', '--', 'second shell')):
            n = np.loadtxt(io.BytesIO(t.extractfile(f'{k}/m00ref_{k}.dat').read())); e = 1e3 * n[:, 1]
            c.plot(n[:, 0], e, mk + ls, color=col, ms=6 if k == 'host' else 4.5, lw=1.1, mfc='white' if k == 'host' else col, label=f'{l}: barrier {e.max() - (e[0] + e[-1]) / 2:.1f} meV')
    c.set(xlim=(-.05, 1.05), ylim=(-50, 540), xlabel='Reaction coordinate', ylabel='Energy (meV)'); c.legend(loc='upper center', fontsize=7); c.set_xticks([0, .25, .5, .75, 1], ['0', '0.25', '0.5', '0.75', '1'])
    hd = [Line2D([], [], marker=m, ls='', color=GREY, ms=4.5, label=f'{p[:3]}, hop {int(p[-1]) + 1}') for p, m in zip(HOPS, MARK)]
    hd += [Line2D([], [], marker='*', ls='', mfc='white', mec=SECOND, ms=7, label='m00, converged DFT NEB'), Line2D([], [], marker='o', ls='', mfc='white', mec=GREY, ms=4, label='same hops, FA held fixed'),
           Line2D([], [], color=GREY, marker='|', ms=5, label='mean, 95 % CI (filled points)')]
    fig.legend(handles=hd, loc='outside lower center', ncols=4, fontsize=7, handletextpad=.4, columnspacing=1.4)
    for ax, l, dx in ((a, 'a', -.55), (b, 'b', -.17), (c, 'c', -.24)): letter(ax, l, dx)
    fig.savefig(os.path.join(HERE, 'fig2_sr_barriers_old_tops.png'), dpi=300)


fig1(); fig2()
