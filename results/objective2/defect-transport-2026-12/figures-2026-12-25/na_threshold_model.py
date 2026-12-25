"""Compensation thresholds for Na on Pb, and Figure 3 (25 December 2026, revised with panel c). Na is assumed to sit on Pb.
Threshold: share (%) of the Na charge compensated by iodide vacancies at which the free vacancies (sites without a Na
neighbour, 300 K) reach the native content v0. All energies in meV. Usage: python na_threshold_model.py [cache folder]
The Coulomb lattice takes about 3 min; its result is kept in <cache folder>/coulomb_thresholds.json."""
import csv, json, os, sys
import numpy as np
from scipy.optimize import brentq
from scipy.special import erfc
kB=.08617333262; C0=.01; V0=(1e-5,5e-5)
E1,E2=-131.77,-501.75          # one Na: mean of 4 hosts; pair: host m02 (first minus far, PBE on MACE geometries)
EADD=(-314.5,-289.3); EDD=78.1 # m02, raw pw.x energies: E[Na2+V]+E[host]-E[Na_i+V]-E[Na_j]; E[Na2]+E[host]-E[Na_i]-E[Na_j]
CELL,ISO=2683.28,4474.22       # e^2/4 pi eps0 (meV * eps): cell potential, first minus far sites (Ewald); isolated pair, mean of 1/r
A=ISO-CELL                     # 1791: an isolated pair binds more strongly by A/eps

def occ(vt,g,E,T=300.):
    w=np.exp(-np.array(E)/(kB*T)); g=np.array(g,float); f=lambda l:g*np.exp(l)*w/(1+np.exp(l)*w)
    return f(brentq(lambda l:f(l).sum()-vt,-120,40,xtol=1e-13))
rand=lambda c:(3*(1-c)**2,6*c*(1-c),3*c*c)
def threshold(v0,e1=E1,e2=E2,counts=None,c=C0):
    counts=counts or (lambda v:rand(c)); G=lambda f:np.log(occ(v0+f*c,counts(v0+f*c),(0,e1,e2))[0]/v0)
    fs=np.linspace(0,1,201); y=[G(f) for f in fs]
    for i in range(200):
        if y[i]<0<=y[i+1]: return 100*brentq(G,fs[i],fs[i+1])
    return np.nan
def ordered(vt,Tf,eadd,edd=EDD,c=C0):
    """Site counts after Na and vacancies equilibrate at Tf. Summing over the vacancies gives a nearest-neighbour Na lattice gas
    with coupling w, solved in the Bethe approximation (within 1.3 % of Monte Carlo up to w = 4.5)."""
    b=1/(kB*Tf); K1,K2,KD=np.exp(-b*E1),np.exp(-b*(E1+eadd-edd)),np.exp(-b*edd)
    def st(x):
        l=np.exp(x); w=KD*(1+l*K2)*(1+l)/(1+l*K1)**2; p01=2*c*(1-c)/(1+np.sqrt(1-4*c*(1-c)*(1-w)))
        g=np.array([3*(1-c-p01),6*p01,3*(c-p01)]); K=np.array([1,K1,K2]); return g,(g*l*K/(1+l*K)).sum(),w
    g,_,w=st(brentq(lambda x:st(x)[1]-vt,-60,10,xtol=1e-12)); return g,w
def thr_ordered(v0,Tf,eadd):
    t=threshold(v0,E1,E1+eadd-EDD,lambda v:ordered(v,Tf,eadd)[0]); return t,(ordered(v0+t/100*C0,Tf,eadd)[1] if t==t else np.inf)
def coulomb_sites(eps,seed,L=48,a=6.4):
    """Site energies with the Coulomb field of every Na (uniform neutralising background); the DFT difference fixes the short-range part."""
    rng=np.random.default_rng(seed); na=np.zeros((L,)*3); na.flat[rng.choice(L**3,round(C0*L**3),False)]=1
    N=2*L; big=np.zeros((N,)*3); big[::2,::2,::2]=na; h=a/2; s=.6*a
    k=2*np.pi*np.fft.fftfreq(N,h); x,y,z=np.meshgrid(k,k,k,indexing='ij'); k2=x*x+y*y+z*z; k2[0,0,0]=np.inf
    m=np.arange(-6,7); i,j,l=np.meshgrid(m,m,m,indexing='ij'); R=h*np.sqrt(i*i+j*j+l*l); ok=R>0; ker=np.zeros((N,)*3); ker[i[ok],j[ok],l[ok]]=14399.645*erfc(R[ok]/s)/R[ok]
    V=np.fft.ifftn(np.fft.fftn(big)*(14399.645/h**3*4*np.pi/k2*np.exp(-k2*s*s/4)+np.fft.fftn(ker))).real
    V=-np.array([V[1::2,::2,::2],V[::2,1::2,::2],V[::2,::2,1::2]])/eps; nn=np.array([na+np.roll(na,-1,d) for d in range(3)]); f=(14399.645/(a/2)-ISO)/eps
    return (V+np.where(nn==1,E1+CELL/eps+f,np.where(nn==2,E2+2*CELL/eps+2*f,0))).ravel(),nn.ravel()
def thr_coulomb(eps,seeds=24):
    q=[coulomb_sites(eps,s) for s in range(seeds)]; e=np.concatenate([p[0] for p in q]); n=np.concatenate([p[1] for p in q]); N=len(e)/3; w=np.exp(-e/(kB*300))
    def G(f,v0):
        o=lambda l:np.exp(l)*w/(1+np.exp(l)*w); return o(brentq(lambda l:o(l).sum()/N-v0-f*C0,-60,20))[n==0].sum()/N-v0
    return [100*brentq(G,0,1,args=(v,),xtol=1e-4) for v in V0]

cache=(sys.argv[1] if len(sys.argv)>1 else globals().get('CACHE','.'))+'/coulomb_thresholds.json'
CO=json.load(open(cache)) if os.path.exists(cache) else {str(e):thr_coulomb(e) for e in (100,50,25,15)}
WMAX=4.6  # above this coupling 1 % Na would start to separate into Na-vacancy clusters (low-temperature estimate, c = w^-3)
rows=[('Random Na, DFT energies',[(threshold(v),)*2 for v in V0],(1,1))]
rows+=[('Pair energy \u2212364 meV',[(threshold(v,E1,2*E1-100),)*2 for v in V0],(1,1)),('Pair energy \u2212264 meV (two single Na)',[(threshold(v,E1,2*E1),)*2 for v in V0],(1,1))]
rows+=[('One-Na energy \u221298 to \u2212165 meV',[tuple(threshold(v,e,e-E1+E2) for e in (-98.2,-165.3)) for v in V0],(1,1))]
rows+=[(f'Long-range Coulomb, \u03b5 = {e}',[(CO[str(e)][i],)*2 for i in (0,1)],(1,1)) for e in (50,25)]
for T in (500,400,300):
    q=[[thr_ordered(v,T,ea) for ea in (-250,-302)] for v in V0]
    rows.append((f'Na equilibrated at {T} K',[tuple(p[0] for p in r) for r in q],tuple(tuple(p[1]<WMAX for p in r) for r in q)))
for r in rows: print(r[0],[tuple(round(x,2) for x in p) for p in r[1]],r[2])

if 'panel_letter' not in globals():
    def panel_letter(ax,l,dx=-.18,dy=1.02): ax.text(dx,dy,l,transform=ax.transAxes,fontweight='bold')

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
CN,CB,G='#0072B2','#C45100','#6B6B6B'
plt.rcParams.update({'font.size':7.5,'axes.labelsize':8,'axes.titlesize':8,'xtick.labelsize':7,'ytick.labelsize':7,'legend.fontsize':6.5,'legend.frameon':False,'axes.linewidth':.7,'axes.spines.top':False,'axes.spines.right':False})
VOL=276.17e-24  # cm3 per formula unit, host m02
# total mobile-ion densities (cm-3) from arXiv:2508.19403, Table 1, read as if all ions were iodide vacancies
MEAS=[(1.8e17,'fresh devices','left',1.06),(1.4e18,'aged MAPbI$_3$','center',.93),(4.4e18,'aged triple\ncation','center',1.12)]
def fig3():
    fig=plt.figure(figsize=(6.9,8.9),layout='constrained'); gs=fig.add_gridspec(3,2,height_ratios=[1,.95,1.1]); a,b,n,c=fig.add_subplot(gs[0,0]),fig.add_subplot(gs[0,1]),fig.add_subplot(gs[1,:]),fig.add_subplot(gs[2,:])
    v=np.logspace(-6,-2,200)
    for e2,cc,ls,l in [(E2,CN,'-','DFT pair energy (\u2212502 meV)'),(2*E1,CB,'--','twice the single value (\u2212264 meV)'),(E1,G,':','same as one Na (\u2212132 meV)')]:
        a.plot(v,[x/occ(x,rand(C0),(0,E1,e2))[0] for x in v],color=cc,ls=ls,lw=1.8,label=l)
    a.set(xscale='log',yscale='log',xlim=(1e-6,1e-2),ylim=(1,3e8)); a.axvline(3*C0*C0,color='k',lw=.7,ls=(0,(2,2)),ymax=.55)
    a.text(3.7e-4,2e4,'iodide sites\nbetween two Na\nare full',fontsize=7,va='top'); a.set_xlabel('Total vacancies per formula unit'); a.set_ylabel('Total / free vacancies')
    a.legend(loc='upper left',title='Energy between two Na',title_fontsize=7,alignment='left')
    f=np.logspace(-4,0,200)
    for v0,ls in zip(V0,('-','--')):
        for e2,cc,lw in ((E1,'#8C8C8C',1.1),(E2,CN,1.8)):
            b.plot(f*100,[occ(v0+x*C0,rand(C0),(0,E1,e2))[0]/v0 for x in f],color=cc,ls=ls,lw=lw); b.plot(threshold(v0,E1,e2),1,'o',ms=4.5,mfc='white',mec=cc,mew=1.2,zorder=5)
    b.axhline(1,color='k',lw=.7); b.set(xscale='log',yscale='log',xlim=(1e-2,100),ylim=(1e-8,3e3)); b.set_xticks([.01,.1,1,10,100],['0.01','0.1','1','10','100'])
    b.text(.012,2.2,'more free vacancies\nthan undoped',fontsize=7,va='bottom'); b.text(.012,.012,'fewer than undoped',fontsize=7,va='bottom')
    b.legend(handles=[Line2D([],[],color=CN,lw=1.8,label='DFT pair energy'),Line2D([],[],color='#8C8C8C',lw=1.1,label='same as one Na'),Line2D([],[],color='k',lw=1.1,label='native 10$^{-5}$'),Line2D([],[],color='k',lw=1.1,ls='--',label='native 5\u00d710$^{-5}$')],loc='lower right',fontsize=7,handlelength=1.8)
    b.set_xlabel('Na charge compensated by V$_\\mathrm{I}^{+}$ (%)'); b.set_ylabel('Free vacancies / native content')
    x=np.logspace(-6,-2.35,90); cap=lambda t:np.where(np.isnan(t),100,t); T=lambda e1,e2:cap(np.array([threshold(q,e1,e2) for q in x]))
    n.fill_between(x,T(-98.2,-98.2-E1+E2),T(-165.3,-165.3-E1+E2),color='#CFE3F1',lw=0,label='same, one-Na energy \u221298 to \u2212165 meV')
    n.plot(x,[threshold(q) for q in x],color=CN,lw=1.8,label='random Na, DFT energies'); n.plot(x,[threshold(q,E1,E1) for q in x],color='#8C8C8C',lw=1.1,label='pair traps like one Na')
    for q,mk,cc in zip(V0,'os',('#222222','#00876C')): n.plot(q,threshold(q),mk,ms=5,color=cc,zorder=4)
    for d,l,ha,dx in MEAS:
        q=d*VOL; n.axvline(q,color='k',lw=.7,ls=(0,(2,2)),ymax=.80,zorder=1); n.text(q*dx,.2 if ha=='left' else 155,l,fontsize=7,ha=ha,va='center')
    n.set(xscale='log',yscale='log',xlim=(1e-6,4.4e-3),ylim=(.1,300)); n.set_yticks([.1,1,10,100],['0.1','1','10','100']); n.legend(loc='upper left',fontsize=7)
    n.set_xlabel('Native vacancies per formula unit'); n.set_ylabel('Threshold (% of Na charge)')
    y=0; yt=[]; 
    for r,(name,val,ok) in enumerate(rows):
        if r in (1,4,6): y+=.45
        yt.append(y)
        for k,(p,mk,cc) in enumerate(zip(val,'os',('#222222','#00876C'))):
            yy=y+(-.17,.17)[k]; hi=p[1] if p[1]==p[1] else 100; good=ok[k] if isinstance(ok[k],tuple) else (True,True)
            c.plot([p[0],hi],[yy,yy],color=cc,lw=1.6,solid_capstyle='butt')
            for x,g in zip(p,good):
                if x==x: c.plot(x,yy,mk,ms=5,color=cc,mfc=cc if g else 'white',mew=1.1,zorder=3)
            if p[1]!=p[1]: c.plot(100,yy,'>',ms=5,color=cc,mfc='white',mew=1.1,clip_on=False,zorder=3)
        y+=1
    c.set_yticks(yt,[r[0] for r in rows]); c.set_ylim(y-.4,-.6); c.set(xscale='log',xlim=(.4,115)); c.set_xticks([.5,1,2,5,10,20,50,100],['0.5','1','2','5','10','20','50','100']); c.minorticks_off(); c.grid(axis='x',color='#E3E3E3',lw=.6); c.set_axisbelow(True)
    c.axvspan(3.33,4.65,color='#EDEDED',lw=0,zorder=0); c.tick_params(axis='y',length=0)
    c.set_xlabel('Threshold: Na charge compensated by V$_\\mathrm{I}^{+}$ above which doping adds free vacancies (%)')
    fig.legend(handles=[Line2D([],[],marker='o',color='#222222',lw=1.6,ms=5,label='native 10$^{-5}$'),Line2D([],[],marker='s',color='#00876C',lw=1.6,ms=5,label='native 5\u00d710$^{-5}$'),Line2D([],[],marker='o',ls='',color=G,mfc='white',mew=1.1,ms=5,label='open: Na\u2013vacancy clusters should grow, not a prediction'),Line2D([],[],marker='>',ls='',color=G,mfc='white',mew=1.1,ms=5,label='not reached')],loc='outside lower center',ncols=4,fontsize=7,handletextpad=.4,columnspacing=1.4)
    for ax,l,dx in ((a,'a',-.17),(b,'b',-.17),(n,'c',-.075),(c,'d',-.37)): panel_letter(ax,l,dx=dx)
    return fig

if __name__=='__main__' and 'CS_WORKDIR' not in os.environ: fig3().savefig('fig3_na_vacancies.png',dpi=300)
