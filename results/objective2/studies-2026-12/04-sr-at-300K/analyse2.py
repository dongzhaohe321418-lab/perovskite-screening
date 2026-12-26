"""Round 2 read-out (PRESPEC2.md). usage: analyse2.py RUNDIR"""
import sys,glob,os,io,contextlib,json
import numpy as np
from scipy import stats
R=sys.argv[1]; sys.argv=[sys.argv[0],R]
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'analyse.py')).read())
Y0=dict(m06=23.0,m02=160.9,m16=122.6,m12=118.7,m32=144.6,m26=166.4,m22=159.7,m23=151.2)  # ORB omat, MLIP_ZEROSHOT_BENCHMARK.md 4.3
def ci(v): v=np.array(v); w=stats.t.ppf(.975,len(v)-1)*v.std(ddof=1)/len(v)**.5; return 'mean %.1f, 95%% %.1f to %.1f, SD %.1f, n %d'%(v.mean(),v.mean()-w,v.mean()+w,v.std(ddof=1),len(v))
T={}
for h in sorted(Y0):
    if not all(os.path.exists(f'{R}/{h}_{k}.npz') for k in ('V','Sr124','Sr76')): continue
    g,s,near,far=V[h]; assert s.index(124) in near and s.index(76) in far
    z=np.load(f'{R}/{h}_V.npz'); census=set(tuple(v) for v,q in zip(neighbours(z)[2],z['step']>=DROP) if q)
    def b(site): y=np.load(f'{R}/{h}_Sr{site}.npz'); census.update(tuple(v) for v,q in zip(neighbours(y)[2],y['step']>=DROP) if q); return -y['gap'][y['step']>=DROP][:,0]*1e3
    L={}
    B={}
    for site in (124,76): f=g[:,s.index(site)]; r=b(site); L[site]=(f.mean()-r.mean())/2; B[site]=bar(f,r)
    m=lambda q:q.mean(0)[near].mean()-q.mean(0)[far].mean(); dL=L[124]-L[76]; k=len(g)//2
    T[h]=dict(D=m(g)-dL,gap=m(g),Lnear=L[124],Lfar=L[76],bennett=B[124]-B[76],second=Y[h],h1=m(g[:k])-dL,h2=m(g[k:])-dL,static=Y0[h],T=float(z['Tkin'][z['step']>=DROP].mean()),turn45=int((turn(z)>45).sum()))
    print(h,{a:round(float(v),1) for a,v in T[h].items()},'empty-site census',census)
if len(T)>1:
    c=lambda k,hs=T:[T[h][k] for h in hs]
    print('PRIMARY',ci(c('D')))
    n=[h for h in T if h in('m06','m22','m23','m32')]
    if len(n)>1: print('new hosts only',ci(c('D',n))); print('without m06',ci(c('D',[h for h in T if h!='m06'])))
    for k in ('bennett','second','gap','Lnear','Lfar','h1','h2'): print(k,ci(c(k)))
    print('300 K minus 0 K, paired',ci(np.subtract(c('D'),c('static'))),'| without m06',ci([T[h]['D']-T[h]['static'] for h in T if h!='m06']))
json.dump(T,open(f'{R}/round2_table.json','w'),indent=1,default=float)
