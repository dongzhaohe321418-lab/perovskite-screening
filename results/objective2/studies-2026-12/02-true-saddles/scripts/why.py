from lib import *
import torch,warnings;warnings.filterwarnings('ignore')
R='/root/w/out'

for h in PATHS:
    s=path(h);mob=set(np.where(s['mobile'])[0])
    for l in('Bi_S2','Bi_F','Sr_F'):
        r=json.load(open(f'{R}/{h}/{l}.json'));k=r['index232'];P={x:read(f'{R}/{h}/{l}_{x}.extxyz') for x in('ini','ts','fin')};H={x:read(f'{R}/{h}/host_{x}.extxyz') for x in P}
        iI=np.where(H['ini'].numbers==53)[0];sh=iI[H['ini'].get_distances(k,iI,mic=True)<3.9]
        off={}
        for x,a in P.items():
            v=a.get_distances(k,sh,mic=True,vector=True);off[x]=-v.mean(0)
        spread=max(np.linalg.norm(off[a]-off[b]) for a in off for b in off)
        dk={x:round(float(np.linalg.norm(mic(a.cell,P[x].positions[k]-H[x].positions[k]))),2) for x,a in P.items()}
        dist=float(H['ts'].get_distance(k,s['h_i'],mic=True))
        img=min(np.linalg.norm(H['ts'].cell[i]) for i in range(3))
        print(h,l,'dopant mobile',k in mob,'shell mobile %d/%d'%(sum(int(i) in mob for i in sh),len(sh)),'d %.1f cell %.1f'%(dist,img),'off spread %.3f'%spread,'move',dk,'offc',{x:round(float(np.linalg.norm(o)),2) for x,o in off.items()})
