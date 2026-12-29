#!/usr/bin/env python3
"""Draw the ten overview figures from data files in this repository. usage: python figures/make_figures.py
Needs numpy, scipy and matplotlib. Every number is read from the files named in the code; the only typed values are the GA/Sr
intervals of figure 7, copied from section 3 of results/objective2/dopant_shell/WP2B_RESULT.md."""
import csv, json, os, re
import numpy as np
from scipy import stats
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
O2 = os.path.join(HERE, '../results/objective2'); DT = f'{O2}/defect-transport-2026-12'; ST = f'{O2}/studies-2026-12'
BLUE, ORANGE, GREEN, GREY, DARK = '#0072B2', '#C44E00', '#00805E', '#6B6B6B', '#222222'
HOPS = ('m00p0', 'm01p0', 'm02p0', 'm02p1'); MARK = dict(zip(HOPS, 'osD^'))
HOSTS = ('m02', 'm12', 'm16', 'm26'); HMARK = dict(zip(HOSTS, 'osD^'))
STYLE = {'font.size': 9, 'axes.titlesize': 9, 'axes.labelsize': 9, 'legend.fontsize': 8, 'xtick.labelsize': 8,
                     'ytick.labelsize': 8, 'axes.spines.top': False, 'axes.spines.right': False, 'legend.frameon': False,
                     'axes.titlelocation': 'left', 'axes.linewidth': .8, 'font.family': 'DejaVu Sans'}
plt.rcParams.update(STYLE)


def table(path):
    return list(csv.DictReader(open(path)))


def interval(v):
    v = np.array(v, float)
    return v.mean(), stats.t.ppf(.975, len(v) - 1) * v.std(ddof=1) / len(v) ** .5


def letter(ax, s, dx=-.13):
    ax.text(dx, 1.03, s, transform=ax.transAxes, fontweight='bold', fontsize=11, va='bottom')


def save(fig, name):
    fig.savefig(os.path.join(HERE, name), dpi=220)
    return fig


def caution(fig, s):
    """Dated note under a figure whose charged-dopant energies are at fixed geometry (RESULTS_INDEX.md, caution of 27 December 2026)."""
    fig.supxlabel(s, fontsize=8, color='#A33A00', x=.01, ha='left')


def na_new():
    """Na at the improved positions and at the old ones: {(host, quantity): (old, new)}, results/objective2/studies-2026-12/11-na-better-geometries/."""
    return {(r['host'], r['quantity']): (float(r['old_meV']), float(r['new_meV'])) for r in table(f'{ST}/11-na-better-geometries/na_better_geometry.csv')}


def fig1():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.95), layout='constrained', width_ratios=[1, 1.5])
    rows = [r for r in table(f'{DT}/figures-2026-12-25/fig1_data.csv') if r['host'] in HOSTS]
    off = np.linspace(-.27, .0, 4)
    for x, (el, c) in enumerate((('Na', BLUE), ('Sr', DARK), ('Bi', ORANGE))):
        v = {r['host']: float(r['first_minus_far_meV']) for r in rows if r['substituent'] == el}
        if el == 'Na':              # new values in colour, the old ones in grey
            for h, o in zip(HOSTS, off): a.plot(x + o, v[h], HMARK[h], color='#9A9A9A', ms=4.5, mfc='white', mew=1)
            a.text(.32, -135, 'grey: Na at the old\npositions, superseded', fontsize=8, color=GREY, va='center'); v = {h: na_new()[h, 'E1'][1] for h in HOSTS}
        for h, o in zip(HOSTS, off):
            a.plot(x + o, v[h], HMARK[h], color=c, ms=5, mfc='white', mew=1.2, label=h if x == 1 else None)
        m, e = interval(list(v.values())); a.errorbar(x + .22, m, e, fmt='_', color=c, ms=12, mew=2.2, lw=2, capsize=4)
    a.set_xticks(range(3), ['Na (−1)', 'Sr (0)', 'Bi (+1)']); a.set_xlim(-.5, 2.5); a.set_ylim(-220, 400)
    a.set_title('In four hosts, Na attracts the\nvacancy; Sr and Bi repel it'); a.set_xlabel('Element on the Pb site (charge)')
    a.legend(ncols=2, loc='upper left', title='open: host; bar: mean, 95 %', title_fontsize=8, handletextpad=.2, columnspacing=.8)
    rows = [r for r in table(f'{DT}/dft-readings/matrix_m02_table.csv') if r['el'] != 'In']
    rows.sort(key=lambda r: (int(r['q']), float(r['first_minus_far_meV'])))
    x, ticks = 0, []
    for q, c in ((-1, BLUE), (0, DARK), (1, ORANGE)):
        x0 = x
        for r in [r for r in rows if int(r['q']) == q]:
            y = float(r['first_minus_far_meV'])
            if r['el'] == 'Ag':
                b.bar(x, y, .72, facecolor='white', edgecolor=c, hatch='////', lw=1)
                b.annotate('Ag: withdrawn,\nit leaves the Pb site', (x + .4, y + 45), xytext=(x + 1.3, y + 45), fontsize=8, va='center',
                           arrowprops=dict(arrowstyle='-', color=GREY, lw=.8))
            else:
                b.bar(x, y, .72, color=c)
            ticks.append((x, r['el'])); x += 1
        b.text((x0 + x - 1) / 2, 505, {-1: 'charge −1', 0: 'charge 0', 1: 'charge +1'}[q], ha='center', color=c)
        x += .6
    b.set_xticks(*zip(*ticks)); b.set_ylim(-340, 550); b.set_title('In one host (m02), charge −1 attracts, charge +1\nrepels (In left out, see caption), neutral: either way'); b.set_xlabel('Element on the Pb site')
    for ax in (a, b):
        ax.axhline(0, color='k', lw=.8); ax.grid(axis='y', color='#E6E6E6', lw=.6); ax.set_axisbelow(True)
    a.set_ylabel('Binding to the iodide vacancy (meV)\n← attracts      repels →')
    letter(a, 'a', -.3); letter(b, 'b'); caution(fig, 'Caution: only Na in (a) is at improved positions (29 Dec 2026). Elsewhere the atoms were held where a potential put them:\nthe sizes for charges −1 and +1 in (b) and for Bi in (a) are probably too large. Sr stands.')
    return save(fig, 'fig1_dopant_binding.png')


def fig2():
    """Na and Na pairs at the improved positions (study 11). The earlier panel (b), a threshold, was withdrawn on 29 December 2026."""
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.9), layout='constrained', width_ratios=[1.15, 1]); R = na_new()
    for x, h in enumerate(HOSTS):
        two, one = R[h, 'pair'][1], R[h, 'singles'][1]
        a.bar(x - .2, one, .37, facecolor='white', edgecolor=BLUE, lw=1.2, hatch='///', label='two single Na, added' if x == 0 else None)
        a.bar(x + .2, two, .37, color=BLUE, label='two Na together' if x == 0 else None)
        a.text(x + .2, min(two, 0) - 8, f"{R[h, 'excess'][1]:.0f}".replace('-', '−'), ha='center', va='top', fontsize=8)
    a.axhline(0, color='k', lw=.8); a.set_xticks(range(4), HOSTS); a.set_ylim(-480, 60); a.set_xlabel('Host (number: extra binding, meV)'); a.grid(axis='y', color='#E6E6E6', lw=.6); a.set_axisbelow(True)
    a.set_ylabel('Binding of a vacancy next to Na (meV)'); a.legend(loc='lower left'); a.set_title('A pair of Na holds a vacancy more\nstrongly than two single Na')
    for x0, k, c in ((0, 'E1', BLUE), (2, 'E2', GREEN)):
        for h in HOSTS:
            b.plot([x0, x0 + 1], R[h, k], marker=HMARK[h], color=c, lw=1, ms=5, mfc='white', mew=1.2, alpha=.75)
        m = [np.mean([R[h, k][i] for h in HOSTS]) for i in (0, 1)]; b.plot([x0, x0 + 1], m, '_-', color=c, lw=2.6, ms=14, mew=2.6)
        b.text(x0 + .5, 22, {'E1': 'one Na', 'E2': 'pair of Na'}[k], color=c, ha='center', va='bottom')
        b.text(x0 + 1.2, m[1], f'{m[1]:.0f}'.replace('-', '−'), color=c, va='center', fontsize=8); b.text(x0 - .2, m[0], f'{m[0]:.0f}'.replace('-', '−'), color=c, va='center', ha='right', fontsize=8)
    b.axhline(0, color='k', lw=.8); b.set_xticks([0, 1, 2, 3], ['old', 'new', 'old', 'new']); b.set_xlim(-.75, 3.75); b.set_ylim(-560, 80); b.grid(axis='y', color='#E6E6E6', lw=.6); b.set_axisbelow(True)
    b.set_xlabel('Positions of Pb, I and Na'); b.set_ylabel('Binding relative to far Na (meV)'); b.set_title('At better positions, Na binds the\nvacancy about half as strongly')
    b.legend(handles=[plt.Line2D([], [], marker=HMARK[h], ls='', color=GREY, mfc='white', mew=1.2, ms=5, label=h) for h in HOSTS] + [plt.Line2D([], [], color=GREY, lw=2.6, label='mean')], loc='lower left', ncols=1, handletextpad=.4)
    letter(a, 'a', -.2); letter(b, 'b', -.22); caution(fig, 'The threshold shown here before was withdrawn on 29 Dec 2026.\nFA and Cs were held fixed; the value of a single host is uncertain by some tens of meV.')
    return save(fig, 'fig2_two_na.png')


def fig3():
    """DFT barriers and the shifts by Sr and Bi at true saddle points, from raw outputs by results/objective2/studies-2026-12/check_dft.py."""
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(7.2, 3.9), layout='constrained', width_ratios=[1, 1.25, 1.25]); c.sharey(b)
    R = {r['hop']: r for r in table(f'{ST}/02-true-saddles/true_saddle_dft.csv')}
    for h in HOPS:
        y = [float(R[h][k]) for k in ('KRA_old_top_meV', 'KRA_true_saddle_meV')]
        a.plot([0, 1], y, '-', color=GREY, lw=1); a.plot(0, y[0], MARK[h], color=GREY, mfc='white', mew=1.3, ms=6); a.plot(1, y[1], MARK[h], color=BLUE, ms=6)
    a.set_xticks([0, 1], ['old top\n(superseded)', 'true\nsaddle']); a.set_xlim(-.4, 1.4); a.set_ylim(150, 440); a.grid(axis='y', color='#E6E6E6', lw=.6)
    a.set_ylabel('Barrier without dopant (meV)'); a.set_title('Old barriers were\ntoo high (DFT)'); a.set_xlabel('Where the barrier is read')
    P = {(r['dopant'], r['hop'], r['position']): float(r['dKRA_matched_meV']) for r in table(f'{ST}/02-true-saddles/true_saddle_orb.csv') if r['dopant'] != 'none'}
    for ax, d, title in ((b, 'Sr', 'Sr: less than the\nthermal energy'), (c, 'Bi', 'Bi: no clear mean shift,\nlarge scatter')):
        for x, (k, p) in enumerate((('second_shell', 'S2'), ('far', 'F'))):
            v = [float(R[h][f'{d}_shift_{k}_meV']) for h in HOPS]; m, e = interval(v)
            for i, h in enumerate(HOPS):
                ax.plot(x + (i - 1.5) * .14 - .1, v[i], MARK[h], color=BLUE, ms=5.5); ax.plot(x + (i - 1.5) * .14 - .04, P[d, h, p], MARK[h], color=ORANGE, mfc='none', ms=4.5)
            ax.errorbar(x + .32, m, e, fmt='_', color=DARK, ms=9, mew=2.2, lw=2, capsize=3)
        ax.axhspan(-25.9, 25.9, color='#EEEEEE', lw=0); ax.axhline(0, color='k', lw=.8); ax.set_ylim(-75, 75); ax.set_xlim(-.5, 1.5)
        ax.set_xticks([0, 1], ['2nd shell\n(about 7 Å)', 'far\n(about 10 Å)']); ax.set_xlabel(f'Position of {d}'); ax.set_title(title)
    b.text(-.46, -37, 'grey: ±$k_BT$, 300 K', fontsize=8); b.set_ylabel('Change of the barrier (meV)'); c.tick_params(labelleft=False)
    L = [plt.Line2D([], [], marker=MARK[h], ls='', color=GREY, ms=5.5, label=f'hop {h}') for h in HOPS]
    L += [plt.Line2D([], [], marker='o', ls='', color=BLUE, ms=6, label='DFT'), plt.Line2D([], [], marker='o', ls='', color=ORANGE, mfc='none', ms=4.5, label='potential'),
          plt.Line2D([], [], marker='_', ls='', color=DARK, ms=12, mew=2.2, label='DFT mean, 95 %')]
    fig.legend(handles=L, loc='outside lower center', ncols=4)
    letter(a, 'a', -.33); letter(b, 'b', -.24); letter(c, 'c', -.06)
    return save(fig, 'fig3_sr_barriers.png')


def fig4():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 4.1), layout='constrained', width_ratios=[1.15, 1])
    R = table(f'{ST}/03-barrier-vs-strain/strain_dft.csv'); V = {}
    for k, c in (('KRA_dft', BLUE), ('KRA_orb', ORANGE)):
        V[k] = [[float(r[k]) for s in (-1, 0, 1) for r in R if r['hop'] == h and int(r['strain_pct']) == s] for h in HOPS]
    for h, v in zip(HOPS, V['KRA_dft']):
        a.plot([-1, 0, 1], v, marker=MARK[h], color=GREY, lw=1, ms=5, mfc='white'); a.text(1.07, v[2], h, va='center', fontsize=8, color=GREY)
    m, o = np.mean(V['KRA_dft'], 0), np.mean(V['KRA_orb'], 0)
    a.plot([-1, 0, 1], o, '--', color=ORANGE, lw=1.8, label='mean of the four hops, potential'); a.plot([-1, 0, 1], m, '-', color=BLUE, lw=2.8, label='mean of the four hops, DFT')
    a.text(1.36, 348, f'DFT, 1 % squeezed: +{m[0] - m[1]:.0f} meV\nDFT, 1 % stretched: −{m[1] - m[2]:.0f} meV', color=BLUE, ha='right', va='center')
    a.set_xticks([-1, 0, 1], ['−1 %\n(squeezed)', '0', '+1 %\n(stretched)']); a.set_xlim(-1.2, 1.4); a.set_ylim(120, 370); a.grid(axis='y', color='#E6E6E6', lw=.6)
    a.set_xlabel('Strain, equal in all three directions'); a.set_ylabel('Vacancy migration barrier (meV)'); a.set_title('Squeezing the lattice raises\nthe barrier (DFT)')
    a.legend(loc='upper center', bbox_to_anchor=(.45, -.24))
    W = table(f'{ST}/10-defect-cost-vs-strain/strain_defects.csv')
    for x, q in enumerate('FPA'):
        for i, (m, h) in enumerate((m, h) for m in ('PBE', 'PBE+D3') for h in ('m26', 'm02c')):
            w = next(o for o in W if (o['method'], o['host'], o['reaction']) == (m, h, q)); c = BLUE if m == 'PBE' else GREEN
            b.plot(x + (i - 1.5) * .17, float(w['change_per_vacancy_meV']), 'o' if h == 'm26' else 's', color=c, mfc=c if w['resolved'] == 'yes' else 'white', mew=1.4, ms=6)
    b.axhline(0, color='k', lw=.8); b.grid(axis='y', color='#E6E6E6', lw=.6); b.set_axisbelow(True); b.set_xlim(-.5, 2.5); b.set_ylim(-20, 85)
    b.set_xticks(range(3), ['with an\ninterstitial', 'PbI$_2$\nleaves', 'FAI\nleaves']); b.set_xlabel('How the vacancy forms')
    b.set_ylabel('Change of its cost, 1 % squeezed (meV)'); b.set_title('The cost of a vacancy: depends on\nhow it forms (DFT; not settled)')
    P = lambda mk, c, f, l: plt.Line2D([], [], marker=mk, ls='', color=c, mfc=f, mew=1.4, ms=6, label=l)
    b.legend(handles=[P('o', GREY, GREY, 'host m26'), P('s', GREY, GREY, 'host m02c'), P('o', GREY, 'white', 'open: unresolved'), P('D', BLUE, BLUE, 'PBE'), P('D', GREEN, GREEN, 'with dispersion')], loc='upper center', bbox_to_anchor=(.45, -.24), ncols=2)
    letter(a, 'a', -.17); letter(b, 'b', -.2)
    return save(fig, 'fig4_strain.png')


def fig5():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.5), layout='constrained', width_ratios=(1.35, 1))
    R = json.load(open(f'{ST}/04-sr-at-300K/run/round2_table.json')); hosts = sorted(R); shape = {**HMARK, **dict(zip([h for h in hosts if h not in HMARK], ('v', 'P', 'X', '*')))}; assert len(hosts) == 8
    for x, k in enumerate(('static', 'D')):
        m, e = interval([R[h][k] for h in hosts])
        a.errorbar(x + (.22 if x else -.22), m, e, fmt='s', color=(DARK, ORANGE)[x], ms=7, lw=2, capsize=5); a.text(x + (.29 if x else -.29), m, f'{m:.0f}', ha='left' if x else 'right', va='center')
    for h in hosts:
        y = [R[h]['static'], R[h]['D']]; a.plot([0, 1], y, '-', color='#BBBBBB', lw=1, zorder=0)
        for x in (0, 1): a.plot(x, y[x], shape[h], color=GREY, mfc='white', mew=1.2, ms=5.5, label=h if x == 0 else None)
    a.annotate('m06: one FA ion\nturned wrongly', (.04, R['m06']['static']), (.2, 24), fontsize=8, color=GREY, va='center', arrowprops=dict(arrowstyle='-', color=GREY, lw=.8))
    a.axhline(51.7, color=BLUE, lw=1, ls='--'); a.text(1.55, 48, 'pass line set\nbeforehand (2$k_BT$)', color=BLUE, fontsize=8, va='top', ha='right')
    a.axhline(0, color='k', lw=.8); a.set_xticks([0, 1], ['0 K', '300 K']); a.set_xlim(-.55, 1.6); a.set_ylim(-14, 245); a.legend(ncols=4, loc='upper center', columnspacing=1, handletextpad=.2)
    a.set_xlabel('Bars: mean and 95 % interval, 8 hosts'); a.set_ylabel('Repulsion between Sr and vacancy (meV)'); a.set_title('Sr still repels the vacancy at 300 K\n(runs with the potential)')
    P = [(h, float(x), float(y)) for h, x, y in re.findall(r'thermal_(m\d\d)_f\d+ near-far DFT (\S+) ORB (\S+)', open(f'{ST}/04-sr-at-300K/dft-check/dft_result.txt').read())]; assert len(P) == 8
    b.plot([-50, 320], [-50, 320], color='#BBBBBB', lw=1, zorder=0); b.text(312, -15, 'grey line: equal', fontsize=8, color=GREY, ha='right', va='top')
    for h, x, y in P: b.plot(x, y, HMARK[h], color=BLUE, mfc='white', mew=1.4, ms=6)
    b.set_xlim(-50, 320); b.set_ylim(-50, 320); b.set_aspect('equal'); b.set_xticks(range(0, 301, 100)); b.set_yticks(range(0, 301, 100))
    b.set_xlabel('DFT (meV)'); b.set_ylabel('Potential (meV)'); b.set_title('DFT confirms the energies\nof 8 snapshots at 300 K'); letter(a, 'a', -.16); letter(b, 'b', -.24)
    return save(fig, 'fig5_sr_300K.png')


def fig6():
    fig, a = plt.subplots(figsize=(5.6, 3.6), layout='constrained')
    R = table(f'{ST}/05-dopant-coverage/blocking_limit.csv')
    for key, l, c, mk, dy in (('B site, first shell fully', 'Pb site, nearest\n6 iodides closed', BLUE, 'o', 0), ('A site', 'A site, nearest\n12 iodides closed', GREEN, 's', 0),
                              ('B site, first+second', 'Pb site, nearest\n30 iodides closed', ORANGE, 'D', 0)):
        r = [q for q in R if q['case'].startswith(key)]; x = [0] + [100 * float(q['dopant_fraction']) for q in r]; y = [100] + [100 * float(q['D_over_D0_300K']) for q in r]
        a.plot(x, y, marker=mk, color=c, lw=2, ms=5); a.text(x[-1] + .25, y[-1] + dy, l, color=c, va='center', fontsize=8, bbox=dict(facecolor='white', edgecolor='none', pad=1))
    a.set_xlim(0, 13.6); a.set_ylim(0, 105); a.set_xticks([0, 1, 3, 5, 10]); a.grid(axis='y', color='#E6E6E6', lw=.6)
    a.set_xlabel('Dopant share of its site (%)'); a.set_ylabel('Vacancy diffusion, % of undoped (300 K)'); a.set_title('A dopant that only blocks its neighbours hardly\nslows vacancies at 1 % (lattice model)')
    return save(fig, 'fig6_blocking_limit.png')


def fig7():
    fig, a = plt.subplots(figsize=(6.2, 2.9), layout='constrained')
    rows = [('GA, potential (11 hosts)', 6.8, -25.0, 38.6, False), ('Sr, potential (12 hosts)', -4.3, -42.2, 33.6, False),
            ('GA, DFT (9 hosts)', 11.9, -27.8, 51.6, True), ('Sr, DFT (9 hosts)', 7.9, -44.1, 59.8, True)]
    a.axvspan(-59.5, 59.5, color='#EEEEEE', lw=0); a.axvline(0, color='k', lw=.8)
    for y, (l, m, lo, hi, dft) in enumerate(rows):
        a.plot([lo, hi], [y, y], '-', color=BLUE if dft else GREY, lw=2.4); a.plot(m, y, 'o' if dft else 's', color=BLUE if dft else GREY, ms=7)
        a.text(68, y, 'misses by 0.3 meV' if hi > 59.5 else 'inside', va='center', fontsize=8)
    a.set_yticks(range(4), [r[0] for r in rows]); a.set_ylim(3.6, -.6); a.set_xlim(-72, 112); a.set_xticks([-60, -30, 0, 30, 60])
    a.set_xlabel('Change of the migration barrier (meV); 95 % intervals; grey: ±59.5 meV')
    a.set_title('GA changes the hopping rate by less than a factor of ten;\nfor Sr, DFT does not settle it')
    return save(fig, 'fig7_ga_sr_equivalence.png')


def fig8():
    """Site of Na: two DFT readings, results/objective2/studies-2026-12/06-site-check/."""
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.85), layout='constrained', width_ratios=[1.25, 1])
    S = table(f'{ST}/06-site-check/results/na_site_readings.csv'); C = dict(zip(HOSTS, (BLUE, GREEN, DARK, ORANGE)))
    for h in HOSTS:
        for m in ('PBE', 'PBE+D4'):
            r = [o for o in S if (o['host'], o['method'], o['geometry']) == (h, m, 'best')]; x, y = ([float(o[k]) for o in r] for k in ('mu_PbI2_eV', 'share_on_Pb_pct'))
            if m == 'PBE': a.plot(x, y, marker=HMARK[h], color=C[h], lw=1.2, ms=5, mfc='white', mew=1.3, label=h)
            elif h == 'm02': a.plot(x, y, marker=HMARK[h], color=C[h], lw=2.2, ms=5)
    v = [float(o['share_on_Pb_pct']) for o in S if o['geometry'] == 'best' and o['method'] != 'PBE' and (o['method'], o['host']) != ('PBE+D4', 'm02')]; assert max(v) - min(v) < .3   # one line stands for these eleven
    a.plot([-.2, 0], [np.mean(v)] * 2, color=GREY, lw=3, zorder=3); a.text(-.2, 47.5, 'thick: with dispersion, three methods;\n50 % except m02 in one of them (D4, filled)', fontsize=8, color=GREY, va='top')
    a.text(-.002, 98, 'open: without dispersion', fontsize=8, ha='right')
    a.set_xlim(-.215, .015); a.set_ylim(28, 104); a.set_xticks([-.2, -.15, -.1, -.05, 0], ['−0.20', '−0.15', '−0.10', '−0.05', '0']); a.legend(loc='lower left', ncols=4, columnspacing=1, handlelength=1.6)
    a.set_xlabel('PbI$_2$ chemical potential (eV); 0 = with solid PbI$_2$'); a.set_ylabel('Share of dissolved Na on the Pb site (%)')
    a.set_title('With dispersion, half of the Na sits on\nthe Pb site and half between the sites')
    N = {h: na_new()[h, 'E1'][1] for h in HOSTS}
    I = json.load(open(f'{ST}/06-site-check/results/na_read1.json'))['assoc_meV']
    for x, h in enumerate(HOSTS):
        b.bar(x - .2, N[h], .37, color=BLUE, label='on the Pb site' if x == 0 else None)
        flag = h in ('m16', 'm26')
        b.bar(x + .2, I[h]['near_minus_far'], .37, facecolor='white' if flag else ORANGE, edgecolor=ORANGE, hatch='////' if flag else None, lw=1, label={0: 'interstitial', 2: 'interstitial, FA turned'}.get(x))
    b.axhline(0, color='k', lw=.8); b.grid(axis='y', color='#E6E6E6', lw=.6); b.set_axisbelow(True); b.set_xticks(range(4), HOSTS); b.set_xlabel('Host'); b.set_ylim(-190, 640)
    b.legend(loc='upper left'); b.set_ylabel('Binding to the iodide vacancy (meV)\n← attracts      repels →'); b.set_title('Only Na on the Pb site attracts\nthe vacancy')
    letter(a, 'a', -.15); letter(b, 'b', -.3); caution(fig, 'In (b), Na on the Pb site is at improved positions (29 Dec 2026). Interstitial Na is not, so its size may change.')
    return save(fig, 'fig8_na_site.png')


def fig9():
    """Site of Sr against fixed acceptors: DFT energies in a defect model, results/objective2/studies-2026-12/06-site-check/sr/."""
    fig, a = plt.subplots(figsize=(4.8, 3.5), layout='constrained'); R = json.load(open(f'{ST}/06-site-check/sr/results/sr_final.json')); K = ('0', '1e-05', '0.001', '0.01')
    for pbe, c, m, lab in ((True, GREY, 'o', 'PBE without dispersion'), (False, BLUE, 's', 'with dispersion, three methods')):
        v = [[100 * p[0] for r in R if (r['disp'] == 'PBE') == pbe for p in r['acceptor'][k]] for k in K]; x = np.arange(4) + (-.06 if pbe else .06)
        lo, hi = [min(q) for q in v], [max(q) for q in v]
        a.errorbar(x, [(p + q) / 2 for p, q in zip(lo, hi)], [(q - p) / 2 for p, q in zip(lo, hi)], fmt='none', color=c, lw=2.2, capsize=4); a.plot(x, lo, marker=m, color=c, ms=5.5, lw=1.2, mfc='white' if pbe else c, mew=1.3, label=lab)
    a.set_xticks(range(4), ['none', '0.001 %', '0.1 %', '1 %']); a.set_xlim(-.4, 3.4); a.set_ylim(0, 106); a.grid(axis='y', color='#E6E6E6', lw=.6); a.set_axisbelow(True)
    a.set_xlabel('Other dopants with charge −1, fixed in the film (per Pb)'); a.set_ylabel('Share of dissolved Sr on the Pb site (%)')
    a.set_title('Sr sits on the Pb site, unless the film also\nholds about 1 % of fixed acceptors'); a.legend(loc='lower left', title='marks: lowest value; bars: range over\n4 hosts and PbI$_2$ content', title_fontsize=8, alignment='left', frameon=True, facecolor='white', edgecolor='none', framealpha=1)
    return save(fig, 'fig9_sr_site.png')


def fig10():
    """La and Y: fall of the vacancy number against the dissolved dose, results/objective2/studies-2026-12/09-la-y-donors/."""
    fig, a = plt.subplots(figsize=(4.8, 4.2), layout='constrained'); R = [r for r in table(f'{ST}/09-la-y-donors/la_y_table.csv') if r['mu_PbI2_eV'] == '-0.1']; x = np.logspace(-6.3, -1.9, 200)
    for v0, c, name in ((4.9e-5, BLUE, 'few vacancies at the start\n(4.9 × 10$^{-5}$ per Pb)'), (1.1e-3, ORANGE, 'many at the start\n(1.1 × 10$^{-3}$ per Pb)')):
        v = np.array([np.roots([1, d, 0, -v0 ** 3]).real.max() for d in x]); a.plot(100 * x, v0 / v, '-' if v0 < 1e-4 else '--', color=c, lw=1.6)          # neutrality with Pb vacancies alone: (V + dose) V^2 = V0^3
        a.text(.0004 if v0 < 1e-4 else .05, 2.3 if v0 < 1e-4 else .73, name, color=c, fontsize=8, va='center')
        for r in R:
            if float(r['undoped_vacancies_per_Pb']) == v0: a.plot(100 * min(float(r['dissolved_per_Pb']), 1e-3), float(r['vacancies_fall_by']), 'o' if r['dopant'] == 'La' else '^', color=c, mfc=c if r['method'] == 'PBE' else 'white', mew=1.3, ms=6)
    a.axhline(10, color=GREY, lw=1, ls=':'); a.text(6e-5, 10.6, 'goal fixed beforehand: 10 times fewer', color=GREY, fontsize=8)
    a.set_xscale('log'); a.set_yscale('log'); a.set_xlim(5e-5, 1.2); a.set_ylim(.6, 14); a.set_yticks([1, 2, 5, 10], ['1', '2', '5', '10']); a.minorticks_off(); a.set_xticks([1e-4, 1e-3, .01, .1, 1], ['0.0001', '0.001', '0.01', '0.1', '1'])
    a.grid(color='#E6E6E6', lw=.6); a.set_axisbelow(True); a.set_xlabel('Dissolved La or Y (% of Pb; at most 0.1 % used)'); a.set_ylabel('Iodide vacancies fall by this factor'); a.set_title('0.1 % La lowers the number of vacancies\n4.5 times at best')
    P = lambda m, f, l: plt.Line2D([], [], marker=m, ls='', color=GREY, mfc=f, mew=1.3, ms=6, label=l)
    fig.legend(handles=[P('o', GREY, 'La, PBE'), P('^', GREY, 'Y, PBE'), P('o', 'white', 'La, with dispersion'), P('^', 'white', 'Y, with dispersion'), plt.Line2D([], [], color=GREY, lw=1.6, label='lines: Pb vacancies\ntake all the charge')], loc='outside lower center', ncols=3)
    return save(fig, 'fig10_la_y.png')


FIGS = [fig1, fig2, fig3, fig4, fig5, fig6, fig7, fig8, fig9, fig10]
if __name__ == '__main__':
    for f in FIGS:
        f()
