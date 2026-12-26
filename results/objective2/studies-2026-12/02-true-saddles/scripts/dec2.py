import re
src=open('/root/w/s/dec.py').read().split('K=lambda')[0];exec(src)
rows=[]
for h in PATHS:
    s=path(h)
    for x in('ini','ts','fin'):
        a=read(f'out/{h}/host_{x}.extxyz');e0=E(a);I=np.where(a.numbers==53)[0]
        for l in('Bi_S2','Bi_F'):
            k=json.load(open(f'out/{h}/{l}.json'))['index232'];v=a.get_distances(k,I,mic=True,vector=True);r=np.linalg.norm(v,axis=1);o=np.argsort(r)[:6];r=r[o];v=v[o]
            N=np.where((a.numbers==7)|(a.numbers==1))[0];hN=np.sort(a.get_distances(k,N,mic=True))[:4].mean()
            rows.append(dict(h=h,l=l,x=x,E=E(a,k,83)-e0,mean=r.mean(),sd=r.std(),bv=np.exp((2.93-r)/.37).sum(),off=np.linalg.norm(v.mean(0)),mn=r.min(),hN=hN))
json.dump(rows,open('out/dec2.json','w'))
import collections
g=collections.defaultdict(list)
for r in rows: g[r['h'],r['l']].append(r)
y=np.concatenate([np.array([r['E'] for r in q])-np.mean([r['E'] for r in q]) for q in g.values()])
for d in('mean','sd','bv','off','mn','hN'):
    x=np.concatenate([np.array([r[d] for r in q])-np.mean([r[d] for r in q]) for q in g.values()]);b=(x@y)/(x@x)
    print(d,'within-site r %+.2f slope %.0f'%((x@y)/np.sqrt((x@x)*(y@y)),b),'dKRA fit',np.round([b*(q[1][d]-(q[0][d]+q[2][d])/2) for q in g.values()],0))
print([ (k,round(q[1]['E']-(q[0]['E']+q[2]['E'])/2)) for k,q in g.items()])
