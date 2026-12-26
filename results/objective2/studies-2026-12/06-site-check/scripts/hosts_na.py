"""Per-host version of the site model (added after the first read-out). X(Na_Pb), X(V_I), X(Na_i) and the pair binding offsets come from each host;
the other defects exist only in m02 and keep their m02 energies."""
import sys, numpy as np, json
import analyse_nasite as A
E = A.read(sys.argv[1]); T0 = A.table(E); X0 = A.Xset(E, T0)
for m in ('m02','m12','m16','m26'):
    T = A.table(E, m); X = dict(X0); X['Na_Pb']=np.mean(T['Na_Pb']); X['V_I']=np.mean(T['V_I']); X['Na_i']=min(T['Na_i'])
    X['NaPb-V_I'] += X['Na_Pb']+T['V_I'][0]-X0['Na_Pb']-T0['V_I'][0]; X['NaPb-Na_i'] += X['Na_Pb']+X['Na_i']-X0['Na_Pb']-X0['Na_i']
    print(m, {k: round(float(X[k]-X0[k]),3) for k in ('Na_Pb','V_I','Na_i')}, 'n sites', {k: len(T[k]) for k in ('Na_Pb','V_I','Na_i')}, 'spread', {k: round(float(np.ptp(T[k])),3) for k in ('Na_Pb','V_I','Na_i')})
    for nm, sh in (('central',{}),('Na_i -0.15',{'Na_i':-.15,'Na_FA':-.15,'Na_Cs':-.15,'NaPb-Na_i':-.15})):
        r=[A.solve(X, A.potentials(E,d), .01, shift=sh) for d in np.arange(-.4,.001,.05)]
        print('  %-11s f_Pb %%'%nm, [round(100*s['share']['Pb']) for s in r], 'f_i', [round(100*s['share']['i']) for s in r])
        print('      max soluble Na %', ['%.2g'%(100*s['soluble']) for s in r], 'pairs', ['%.2f'%s['pairs'] for s in r])
    for d in (-.2,0):
        s=A.solve(X, A.potentials(E,d), .01); n=sum(A.D[k][2].get('Na',0)*v for k,v in s['conc'].items())
        print('   d=%.1f per Na:'%d, {k:'%.2g'%(v/n) for k,v in s['conc'].items() if v/n>1e-3}, 'Na %.3g%%'%(100*n))
import json
out=[]
for m in ('m02','m12','m16','m26'):
    T=A.table(E,m); X=dict(X0); X['Na_Pb']=np.mean(T['Na_Pb']); X['V_I']=np.mean(T['V_I']); X['Na_i']=min(T['Na_i'])
    X['NaPb-V_I'] += X['Na_Pb']+T['V_I'][0]-X0['Na_Pb']-T0['V_I'][0]; X['NaPb-Na_i'] += X['Na_Pb']+X['Na_i']-X0['Na_Pb']-X0['Na_i']
    for w in ('vcr','exp'):
        for eps in (5,10,25):
            for nm,sh in (('central',{}),('Na_i,Na_A -0.15',{'Na_i':-.15,'Na_FA':-.15,'Na_Cs':-.15,'NaPb-Na_i':-.15}),('Na_Pb -0.15',{'Na_Pb':-.15,'NaPb-V_I':-.15,'NaPb-Na_i':-.15})):
                for d in np.arange(-.4,.001,.05):
                    s=A.solve(X,A.potentials(E,d,w),.01,eps=eps,shift=sh); c=s['conc']; n=min(.01,s['soluble'])
                    out.append(dict(host=m,bulk=w,eps=eps,case=nm,d=round(float(d),2),f_Pb=s['share']['Pb'],f_i=s['share']['i'],f_A=s['share']['A'],Na_dissolved=n,V_per_Na=(c['V_I']+c['NaPb-V_I'])/n,soluble=s['soluble']))
json.dump(out,open(sys.argv[2],'w'),indent=0,default=float)
g=lambda **k:[o for o in out if all(o[a]==b for a,b in k.items())]
for m in ('m02','m12','m16','m26'):
    r=[o for o in g(host=m,bulk='vcr',eps=10,case='central') if o['d']>=-.2]; print(m,'d',[o['d'] for o in r],'V per Na',[round(o['V_per_Na'],2) for o in r],'fPb',[round(o['f_Pb'],2) for o in r])
w=[o for o in out if o['d']>=-.2]; print('min f_Pb all variants',min(w,key=lambda o:o['f_Pb'])); print('max A share',max(o['f_A'] for o in w))
