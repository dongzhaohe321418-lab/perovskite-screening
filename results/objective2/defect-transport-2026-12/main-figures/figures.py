"""Render three figures from the neighbouring archived project tables, using SciencePlots."""
import csv
import json
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import scienceplots

out = Path(__file__).resolve().parent
src = out/'source_data'
plt.style.use(['science','nature','no-latex'])
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.labelsize':9,
                     'axes.titlesize':10,'xtick.labelsize':8,'ytick.labelsize':8,'legend.fontsize':8,
                     'xtick.top':False,'ytick.right':False,'axes.spines.top':False,
                     'axes.spines.right':False,'pdf.fonttype':42,'axes.linewidth':0.8})
blue, orange, green, grey = '#20698B','#AB4D22','#146A5D','#5E6572'
rows=list(csv.DictReader((src/'Na_Sr_Bi_four_hosts.csv').open()))
hosts=[r['host'] for r in rows]
elems=['Na','Sr','Bi']
assoc=np.array([[float(r[e+'_near_minus_far_meV']) for e in elems] for r in rows])
def save(fig, name, pdf):
    fig.savefig(out/(name+'.png'), dpi=320, facecolor='white')
    fig.savefig(out/(name+'.pdf'),facecolor='white')
    pdf.savefig(fig,facecolor='white')
    plt.close(fig)

def panel(ax, title):
    ax.set_title(title,loc='left',fontweight='bold',pad=9)

def write_csv(name, headers, data):
    with (out/name).open('w') as f:
        w=csv.writer(f); w.writerow(headers); w.writerows(data)

with PdfPages(out/'main_figures.pdf') as pdf:
    fig,ax=plt.subplots(figsize=(6.7,3.7),layout='constrained')
    ax.axvline(0,color='#777777',lw=.75,ls='--')
    ypos=np.array([2,1,0])
    for h,(r,offset,marker,colour) in enumerate(zip(assoc,[-.19,-.065,.065,.19],['o','s','^','D'],[blue,orange,green,grey])):
        ax.scatter(r,ypos+offset,s=32,c=colour,marker=marker,label=hosts[h],zorder=4)
    for y,mu in zip(ypos,assoc.mean(0)):
        ax.plot([mu,mu],[y-.26,y+.26],color='#272A31',lw=1.25)
        ax.text(258,y,f'{mu:+.0f}',va='center',ha='right',fontweight='bold')
    ax.text(258,2.46,'Mean',ha='right',fontsize=8)
    ax.set(xlim=(-180,268),ylim=(-.45,2.64),yticks=ypos,yticklabels=elems,
           xlabel='First-shell minus far-site association energy (meV)')
    ax.legend(loc='lower center',bbox_to_anchor=(.48,1.01),ncol=4,frameon=False,handletextpad=.3)
    save(fig,'fig1_association',pdf)

    summary=json.loads((src/'m00_stage2_paired_profiles.json').read_text())
    screens={}
    for f in ['batch5_independent_barriers','batch7_independent_barriers']:
        for name,p in json.loads((src/(f+'.json')).read_text())['paths'].items():
            screens[name]=p['differences_meV']['S2_minus_host']['symmetric']
    delta=summary['Sr_minus_host']['symmetric_meV']
    controls={}
    for f in ['batch5_independent_barriers','batch7_independent_barriers']:
        for name,path in json.loads((src/(f+'.json')).read_text())['paths'].items():
            controls[name]=path['differences_meV']
    fig,(static,ax,profile)=plt.subplots(1,3,figsize=(8,3.6),layout='constrained',gridspec_kw={'width_ratios':[.75,1.25,1.32]})
    panel(static,'a   Association')
    static.scatter(assoc[:,1],range(4),c=green,s=24,marker='s')
    static.set(yticks=range(4),yticklabels=hosts,xlim=(0,200),ylim=(3.55,-.55),xlabel='Near − far (meV)')
    static.axvline(0,color=grey,lw=.7)
    panel(ax,'b   Barrier shifts')
    ax.axvline(0,lw=.8,ls=':',color=grey)
    y=np.arange(len(screens))
    for key,shift,colour,marker,label in [('N_minus_host',-.18,grey,'^','Nearest Sr'),('F_minus_host',0,green,'s','Far Sr'),
                                          ('S2_minus_host',.18,blue,'o','Second-shell Sr')]:
        ax.scatter([controls[n][key]['symmetric'] for n in screens],y+shift,
                   facecolors='white',edgecolors=colour,marker=marker,s=33,label=label)
    ax.scatter([delta],[.18],color=orange,marker='x',s=54,linewidth=1.5,label='Second-shell DFT-NEB')
    ax.set(xlim=(-22,53),ylim=(3.55,-.55),xlabel='Sr − undoped KRA (meV)',yticks=y,yticklabels=list(screens))
    ax.legend(loc='upper left',bbox_to_anchor=(-.20,-.19),frameon=False,ncol=1,borderaxespad=0)
    panel(profile,'c   DFT-NEB · m00p0')
    for key,label,colour,marker,style in [('host','Undoped · 413.2 meV',blue,'o','-'),('second_shell_Sr','Second-shell Sr · 406.7 meV',orange,'s','--')]:
        band=np.array(summary[key]['profile'])
        profile.plot(band[:,0],1000*band[:,1],color=colour,marker=marker,fillstyle='none',ls=style,lw=1.3,ms=4,label=label)
    profile.set(xlabel='Fractional path length',ylabel='Energy from initial state (meV)',xlim=(-.035,1.035),ylim=(-55,435))
    profile.legend(loc='upper left',bbox_to_anchor=(0,-.20),frameon=False,borderaxespad=0)
    save(fig,'fig2_sr_barriers',pdf)
    write_csv('fig2_barrier_values.csv',['path','method','comparison','KRA_shift_meV'],
              [[p,'PBE single point on ORB geometry',k,d['symmetric']] for p,items in controls.items() for k,d in items.items()]+[['m00p0','PBE CI-NEB','S2_minus_host',delta]])

    # Fixed absolute saddle, dilute independent vacancies, random B sites, equal prefactors.
    T=300
    kT=8.617333262e-5*T
    x=np.linspace(0,.05,201)
    u=assoc[:,0].mean()/1000
    def threshold(frac,E,additive):
        w=np.exp(-E/kT)
        return ((1-frac)+frac*w)**2 if additive else 1+(1-(1-frac)**2)*(w-1)
    fig,(ax,capacity)=plt.subplots(1,2,figsize=(7.65,3.55),layout='constrained')
    panel(ax,'a   Equal-conductivity threshold')
    panel(capacity,'b   Capacity of double-Na sites')
    models=[('Saturating trap',False,green,'-'),('Additive trap',True,orange,'--')]
    for label,add,colour,style in models:
        limit=threshold(x,u,add)
        ax.plot(100*x,limit,color=colour,ls=style,lw=1.7,label=label)
        for xx in [.01,.05]:
            val=threshold(xx,u,add)
            ax.scatter(xx*100,val,color=colour,s=19,clip_on=False,zorder=4)
            ax.annotate(f'{val:.1f}×',(xx*100,val),xytext=(-3 if xx==.05 or add else 4,9 if add else -12),
                        textcoords='offset points',ha='right' if xx==.05 or add else 'left',color=colour,fontsize=8)
    ax.axhline(1,lw=.7,color=grey,ls=':')
    ax.set(xlim=(-.08,5.15),ylim=(.77,150),yscale='log',xlabel='Na on Pb sites (%)',
           ylabel='Required concentration ratio, $c/c_0$')
    ax.set_yticks([1,2,5,10,20,50,100],labels=['1','2','5','10','20','50','100'])
    ax.legend(loc='upper left',frameon=False)
    ax.text(.04,.70,'300 K · fixed saddle\nDilute vacancies',transform=ax.transAxes,fontsize=8)
    concentration = np.geomspace(1e-5,.10,350)
    for frac,colour,style in [(.01,blue,'-'),(.05,orange,'--')]:
        bound = np.minimum(1,3*frac**2/concentration)
        capacity.plot(concentration,100*bound,color=colour,ls=style,lw=1.6,label=f'{100*frac:.0f}% Na')
        capacity.scatter(frac,300*frac,s=24,facecolor='white',edgecolor=colour,zorder=4)
        capacity.annotate(f'{300*frac:.0f}%',(frac,300*frac),xytext=(-4,-11),textcoords='offset points',
                          ha='right',color=colour,fontsize=8)
    capacity.set(xscale='log',yscale='log',xlim=(8e-6,.115),ylim=(.2,140),
                 xlabel='Vacancies per formula unit',ylabel='Maximum vacancies on double-Na sites (%)')
    capacity.set_yticks([.3,1,3,10,30,100],labels=['0.3','1','3','10','30','100'])
    capacity.legend(loc='lower left',frameon=False)
    write_csv('fig3_capacity.csv',['vacancies_per_fu','max_fraction_at_1pct','max_fraction_at_5pct'],
              zip(concentration,np.minimum(1,3*.01**2/concentration),np.minimum(1,3*.05**2/concentration)))
    save(fig,'fig3_compensation',pdf)
    write_csv('fig3_thresholds.csv',['Na_B_site_fraction','T_K','E1_eV','saturating_c_over_c0','additive_c_over_c0'],
              zip(x,np.full_like(x,T),np.full_like(x,u),threshold(x,u,False),threshold(x,u,True)))
