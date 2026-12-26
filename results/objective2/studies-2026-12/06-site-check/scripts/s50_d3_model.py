import sys,json; sys.path.insert(0,'/home/user/w/s7/scripts')
import numpy as np, analyse_nasite as A
E=A.read('/home/user/w/data'); D=json.load(open('/home/user/w/s7/d3.json'))
print({k:round(v,3) for k,v in D.items() if 'bulk' in k}, D['s2_m02_host'])
# independent geometry check: host volume & bulk volumes
import s49_d3 as S, glob
for k in ('NaI','PbI2','CsI'):
  for w in ('exp','vcr'):
    a=S.last_geom(open(glob.glob('/home/user/w/data/s7/s7_bulk_%s_%s/*.out'%(k,w))[0]).read()); print(k,w,a.get_chemical_formula(),np.round(a.cell.lengths(),3))
F={n:E[n]+D.get(n,0) for n in E if n in D}
for name,e in (('PBE',{n:E[n] for n in F}),('PBE+D3',F)):
  T0=A.table(e); X0=A.Xset(e,T0)
  for w in ('vcr','exp'):
   for m in ('m02','m12','m16','m26'):
    T=A.table(e,m); X=dict(X0); b=X0['NaPb-V_I']-X0['Na_Pb']-T0['V_I'][0]; p=X0['NaPb-Na_i']-X0['Na_Pb']-X0['Na_i']
    X['Na_Pb']=np.mean(T['Na_Pb']); X['V_I']=np.mean(T['V_I']); X['Na_i']=min(T['Na_i']); X['NaPb-V_I']=X['Na_Pb']+T['V_I'][0]+(sh[2] if 'sh' in globals() else 0)+b; X['NaPb-Na_i']=X['Na_Pb']+X['Na_i']+p
    R=X['Na_i']-X['Na_Pb']-2*X['V_I']-A.potentials(e,0,w)['PbI2']
    r=[A.solve(X,A.potentials(e,d,w),.01) for d in (-.2,-.1,0)]
    print(name,w,m,'react %.2f'%R,[(round(s['share']['Pb'],2),round((s['conc']['V_I']+s['conc']['NaPb-V_I'])/min(.01,s['soluble']),2),'%.2g'%s['soluble']) for s in r])
  print(name,{k:round(v['near_minus_far']) for k,v in A.assoc(e).items() if v['near_minus_far'] is not None})
print('--- D3 parts')
for m in ('m02','m26'):
  T={k:np.mean(v) for k,v in A.table(D|{},m).items() if v and k in('Na_Pb','V_I')}; ti=A.table(D,m)['Na_i']; print(m,{k:round(float(v),3) for k,v in T.items()},'Na_i',np.round(ti,3))
T0=A.table(F);X0=A.Xset(F,T0)
for d in(-.4,-.2,-.1,0):
  s=A.solve(X0,A.potentials(F,d),.01); print(d,'%.4f'%s['share']['Pb'],{k:'%.1g'%(v/min(.01,s['soluble'])) for k,v in s['conc'].items()})
