"""Iodide-vacancy energy rests on one site (I127) in every host; I175 exists in m02 only. How much do the shares move?"""
import sys, os, glob, re, gzip; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, analyse_nasite as A, s3lib as L
IDX={f: os.path.join(d,f) for d,_,fs in os.walk('/home/user/w/data/',followlinks=True) for f in fs if not f.startswith('._')}
def geom(n, host):     # last printed positions of the DFT output
    p=next(IDX[n+x] for x in ('.out.gz','.out') if n+x in IDX); from s49_d3 import last_geom
    return last_geom(gzip.open(p,'rt').read() if p.endswith('.gz') else open(p).read())
for m in ('m02','m12','m16','m26'):     # which host iodide is empty
    h = L.arch_cell('s2_%s_host'%m); r=set()
    for j in (53,90,175,222,126,138):
        if not any('s2_%s_VX%d'%(m,j)+x in IDX for x in ('.out.gz','.out')): print('no output for',m,j); continue
        a = geom('s2_%s_VX%d'%(m,j), h); d=[L.dist_to(a,h.positions[i]).min() for i in range(len(h))]; r.add(int(np.argmax(d)))
    print(m,'empty site of the six VX cells:',r)
E=A.read('/home/user/w/data'); T0=A.table(E); X0=A.Xset(E,T0); v127=np.mean(T0['V_I'][:-1]); v175=T0['V_I'][-1]; bind=X0['NaPb-V_I']-X0['Na_Pb']-X0['V_I']; print('m02 V127 %.3f V175 %.3f used %.3f'%(v127,v175,X0['V_I']))
for m in ('m02','m12','m16','m26'):
    T=A.table(E,m); base=dict(X0); base['Na_Pb']=np.mean(T['Na_Pb']); base['Na_i']=min(T['Na_i']); base['NaPb-Na_i']+=base['Na_Pb']+base['Na_i']-X0['Na_Pb']-X0['Na_i']; v1=v127 if m=='m02' else np.mean(T['V_I'])
    for nm,v in (('as reported',np.mean(T['V_I'])),('I127 only',v1),('mean of 2 sites (or +0.08)',v1+(v175-v127)/2),('I175-like',v1+v175-v127)):
        X=dict(base); X['V_I']=v; X['NaPb-V_I']=X['Na_Pb']+(v if nm=='as reported' else v1)+bind
        s=[A.solve(X,A.potentials(E,d),.01) for d in (-.2,-.1,0)]; print(m,'%-27s'%nm,[(round(x['share']['Pb'],2),round((x['conc']['V_I']+x['conc']['NaPb-V_I'])/min(.01,x['soluble']),2)) for x in s])
