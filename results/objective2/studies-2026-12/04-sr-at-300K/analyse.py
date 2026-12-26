"""usage: analyse.py RUNDIR [drop_steps]  -- reads *_V.npz (stage 1) and *_Sr*.npz (stage 2)"""
import sys,glob,os
import numpy as np
from ase.geometry import find_mic
from ase import units
from scipy import stats
from scipy.optimize import brentq
kT=300*units.kB*1e3; R=sys.argv[1]; DROP=int(sys.argv[2]) if len(sys.argv)>2 else 264
def mic(d,c): s=d.shape; return find_mic(d.reshape(-1,3),c)[0].reshape(s)
def neighbours(z):
    """per frame: the two B sites either side of the empty iodide position, from B-B bonds with no iodide at the middle"""
    n=z['numbers'];c=z['cell'];B=np.where((n==82)|(n==38))[0];I=np.where(n==53)[0];p0=z['pos'][0]
    d=mic(p0[B][None]-p0[B][:,None],c);r=np.linalg.norm(d,axis=-1)
    pairs=[(i,j) for i in range(len(B)) for j in range(i+1,len(B)) if r[i,j]<7.6]
    out=[]
    for p in z['pos']:
        dd=mic(p[B][[j for i,j in pairs]]-p[B][[i for i,j in pairs]],c); mid=p[B][[i for i,j in pairs]]+dd/2
        D=np.linalg.norm(mic(p[I][None]-mid[:,None],c),axis=-1); own=D.argmin(0)
        out.append([tuple(sorted((int(B[pairs[k][0]]),int(B[pairs[k][1]])))) for k in range(len(pairs)) if k not in set(own)])
    return len(pairs),len(I),out
def turn(z):
    n=z['numbers'];c=z['cell'];C=np.where(n==6)[0];N=np.where(n==7)[0];p0=z['pos'][0]
    nn=[N[np.argsort(np.linalg.norm(mic(p0[N]-p0[i],c),axis=1))[:2]] for i in C]
    def ax(p): u=np.array([mic(p[a]-p[i],c).sum(0) for i,a in zip(C,nn)]); return u/np.linalg.norm(u,axis=1)[:,None]
    a=np.array([ax(p) for p in z['pos']]); k=z['step']>=DROP; a=a[k]
    return np.degrees(np.arccos(np.clip((a[0]*a[-1]).sum(-1),-1,1)))
def cum(g): return g.mean(0)-g.var(0,ddof=1)/2/kT
def expo(g): return -kT*np.log(np.exp(-(g-g.min(0))/kT).mean(0))+g.min(0)
def bar(f,b): # f: U_Sr-U_Pb in Pb ensemble; b: same quantity in Sr ensemble
    M=kT*np.log(len(f)/len(b)); fn=lambda x:(1/(1+np.exp((M+f-x)/kT))).sum()-(1/(1+np.exp(-(M+b-x)/kT))).sum()
    return brentq(fn,min(f.min(),b.min())-500,max(f.max(),b.max())+500)
Y={};V={}
for fn in sorted(glob.glob(f'{R}/*_V.npz')):
    h=os.path.basename(fn)[:3]; z=np.load(fn); k=z['step']>=DROP; npair,nI,vac=neighbours(z); vac=[v for v,q in zip(vac,k) if q]
    g=z['gap'][k]*1e3; s=list(z['sites'])
    from collections import Counter
    cnt=Counter(tuple(v) for v in vac); nb=cnt.most_common(1)[0][0][0]; near=[s.index(i) for i in nb]; far=[i for i in range(len(s)) if i not in near]
    V[h]=(g,s,near,far); f=len(g)//2; e=lambda x,F=cum:F(x)[near].mean()-F(x)[far].mean()
    Y[h]=e(g); t=turn(z)
    print(h,'frames',len(g),'T %.0f'%z['Tkin'][k].mean(),'near',nb,'empty-site census',cnt.most_common(3),'pairs',npair,'I',nI)
    print('   near-far: cumulant %.1f exp %.1f mean gap only %.1f | halves %.1f %.1f | sigma near %.0f far %.0f | near sites %s | SD over far sites %.0f | FA axis turned: median %.0f, >45 deg %d of %d'%(Y[h],e(g,expo),e(g,lambda x:x.mean(0)),e(g[:f]),e(g[f:]),g.std(0)[near].mean(),g.std(0)[far].mean(),np.round(cum(g)[near]-cum(g)[far].mean(),0),cum(g)[far].std(),np.median(t),(t>45).sum(),len(t)))
y=np.array(list(Y.values()))
if len(y)>1:
    w=stats.t.ppf(.975,len(y)-1)*y.std(ddof=1)/len(y)**.5; print('MEAN %.1f  95%% t interval %.1f to %.1f  (2kT = %.1f)'%(y.mean(),y.mean()-w,y.mean()+w,2*kT))
S={}
for fn in sorted(glob.glob(f'{R}/*_Sr*.npz')):
    h=os.path.basename(fn)[:3]; s=int(fn.split('_Sr')[1][:-4]); z=np.load(fn); k=z['step']>=DROP; b=-z['gap'][k][:,0]*1e3
    g,ss,near,far=V[h]; f=g[:,ss.index(s)]; S[h,ss.index(s) in near]=(cum(f[:,None])[0],bar(f,b),b.mean()+b.var(ddof=1)/2/kT)
    print(h,'Sr',s,'near' if ss.index(s) in near else 'far','n',len(b),'T %.0f'%z['Tkin'][k].mean(),'swap free energy: forward %.0f Bennett %.0f reverse %.0f'%S[h,ss.index(s) in near],'empty',Counter(tuple(v) for v,q in zip(neighbours(z)[2],k) if q).most_common(2))
for h in sorted({a for a,_ in S}):
    if (h,True) in S and (h,False) in S: print(h,'near minus far for this pair: forward %.0f Bennett %.0f reverse %.0f'%tuple(np.subtract(S[h,True],S[h,False])))
