"""Read the DFT points against PRESPEC.md. usage: analyse.py <folder with s8_*.out> <results folder with geometries, *.json, Hessians>"""
import re,glob
from lib import *
from scipy.stats import t as td
RY=13.605693122994;BO=.529177210903;KT=25.85
top,R=sys.argv[1:3];idx={f[:-4]:os.path.join(d,f) for d,_,fs in os.walk(top) for f in fs if f.endswith('.out') and not f.startswith('._')}
def rd(n):
    t=open(idx[n],errors='replace').read();e=re.findall(r'^!\s+total energy\s+=\s+(\S+)',t,re.M);assert len(e)==1 and 'JOB DONE' in t and 'convergence NOT achieved' not in t,n
    f=np.array([[float(x) for x in m] for m in re.findall(r'atom\s+\d+ type\s+\d+\s+force =\s+(\S+)\s+(\S+)\s+(\S+)',t)][:232])*RY/BO
    return float(e[0])*RY*1e3,f
def gain(F,H,order):
    """energy change to the stationary point, meV: -F H^-1 F / 2; |curvature| below 0.05 eV/A^2 is raised to 0.05"""
    w,V=np.linalg.eigh(H);w=np.where(np.abs(w)<.05,.05,w)
    if order==0: w=np.abs(w)
    else: w[1:]=np.abs(w[1:])
    return -500*float(((V.T@F)**2/w).sum())
def ci(x):
    x=np.asarray(x,float);h=td.ppf(.975,len(x)-1)*x.std(ddof=1)/len(x)**.5 if len(x)>1 else np.nan;return '%+.1f [%+.1f, %+.1f] n=%d'%(x.mean(),x.mean()-h,x.mean()+h,len(x))
O={}
for hop in PATHS:
    s=path(hop);mob=s['mobile'];Z=np.load(f'{R}/{hop}/host_H.npz') if os.path.exists(f'{R}/{hop}/host_H.npz') else None
    for lab in ('host','Sr_S2','Sr_F','Bi_S2','Bi_F','Bi_Ei','Bi_Ej','Sr_Ei','Sr_Ej','Na_S2','Na_F','Na_Ei','Na_Ej'):
        n=[f's8_{hop}_{lab}_{x}' for x in('ini','ts','fin')]
        if any(k not in idx for k in n): continue
        r=[rd(k) for k in n];E=[a for a,_ in r];o=dict(KRA=E[1]-(E[0]+E[2])/2,d=E[2]-E[0],frms=[float(np.sqrt((f[mob]**2).mean())) for _,f in r])
        if Z is not None:
            g=[gain(f[mob].ravel(),Z[k],k=='ts') for (_,f),k in zip(r,('ini','ts','fin'))];o['gKRA']=g[1]-(g[0]+g[2])/2;o['gd']=g[2]-g[0]
        O[hop,lab]=o
def ref(hop,lab):
    """host reference with matched dopant-free points where they exist (amendment 3)"""
    n=[f's8_{hop}_match_{lab}_{x}' for x in('ini','ts','fin')];n=[a if a in idx else f's8_{hop}_host_{x}' for a,x in zip(n,('ini','ts','fin'))]
    if any(k not in idx for k in n): return None
    r=[rd(k) for k in n];E=[a for a,_ in r];o=dict(KRA=E[1]-(E[0]+E[2])/2,d=E[2]-E[0])
    if os.path.exists(f'{R}/{hop}/host_H.npz'):
        Z=np.load(f'{R}/{hop}/host_H.npz');g=[gain(f[path(hop)['mobile']].ravel(),Z[k],k=='ts') for (_,f),k in zip(r,('ini','ts','fin'))];o['gKRA']=g[1]-(g[0]+g[2])/2
    return o
D={}
for (hop,lab),o in O.items():
    print(hop,lab,' '.join(f'{k} {v:+.1f}' for k,v in o.items() if k!='frms'),'force rms',np.round(o['frms'],3))
    h=ref(hop,lab) if lab!='host' else None;h0=O.get((hop,'host'))
    if lab=='host' or h is None: continue
    q=dict(dK=o['KRA']-h['KRA'],dd=o['d']-h['d'],gdK=o.get('gKRA',np.nan)-h.get('gKRA',np.nan))
    q['dK_common']=o['KRA']-h0['KRA'];q['fwd']=q['dK']+q['dd']/2;q['rev']=q['dK']-q['dd']/2
    if lab[-2:] in('Ei','Ej'):
        q['D']=q['dd'] if lab.endswith('Ei') else -q['dd']      # in = vacancy at i (image fin) for Ei, at j (ini) for Ej
        q['leave']=q['dK']-q['D']/2;q['enter']=q['dK']+q['D']/2;q['r']=q['dK']/(abs(q['D'])/2)
    D[hop,lab]=q;print('   shift',' '.join(f'{k} {v:+.1f}' if k!='r' else f'r {v:+.2f}' for k,v in q.items()))
hs=list(PATHS)
for hop in hs:                                                   # A1 (archived climbing images) and connected end points
    a=[k for k in idx if re.fullmatch(f'orbneb[AB]_{hop}_host_ci3',k)]
    if a and f's8_{hop}_host_ts' in idx: print(f'A1 {hop} true saddle minus archived top {rd(f"s8_{hop}_host_ts")[0]-rd(a[0])[0]:+.1f}')
    c=[f's8_{hop}_conn_{x}' for x in('ini','fin')]
    if any(k in idx for k in c) and (hop,'host') in O:
        E=[rd(k if k in idx else f's8_{hop}_host_{x}')[0] for k,x in zip(c,('ini','fin'))];print(f'{hop} KRA with connected end points {rd(f"s8_{hop}_host_ts")[0]-sum(E)/2:+.1f}')
for el in('Bi','Na','Sr'):
    for p in('S2','F'):
        x=[D[h,f'{el}_{p}']['dK'] for h in hs if (h,f'{el}_{p}') in D]
        if len(x)>1:
            m=np.mean(x);hw=td.ppf(.975,len(x)-1)*np.std(x,ddof=1)/len(x)**.5
            print(f'Rule 1 {el} {p} dKRA',ci(x),'->','shift' if abs(m)>KT and abs(m)>hw else 'no shift that matters' if abs(m)+hw<KT else 'undecided')
    for k in('dK','D','leave','enter','r'):
        x=[np.mean([D[h,f'{el}_{p}'][k] for p in('Ei','Ej')]) for h in hs if all((h,f'{el}_{p}') in D for p in('Ei','Ej'))]
        if len(x)>1: print(f'Edge {el} {k}',ci(x))
for el in('Bi','Na'):
    for k in('dK','D'):
        x=[np.mean([D[h,f'{el}_{p}'][k]-D[h,f'Sr_{p}'][k] for p in('Ei','Ej')]) for h in hs if all((h,f'{e}_{p}') in D for e in(el,'Sr') for p in('Ei','Ej'))]
        if len(x)>1: print(f'Rule 2 {el} minus Sr {k}',ci(x))
g=[v['gdK'] for v in D.values() if v['gdK']==v['gdK']]
if g: print('Rule 4 relaxation change of dKRA: mean %.1f, largest %.1f'%(np.mean(np.abs(g)),np.max(np.abs(g))))
