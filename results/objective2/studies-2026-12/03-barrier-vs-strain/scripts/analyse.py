"""Reads the 24 strained and 12 unstrained single points; applies PRESPEC.md. usage: analyse.py SET_DIR PARTA_OUTPUTS STRAIN_ORB_CSV HOSTS_JSON"""
import sys,re,json,csv,math,glob,os,numpy as np
D,A,C,HJ=sys.argv[1:5];H=['m00p0','m01p0','m02p0','m02p1'];RY=13605.693123
J=json.load(open(HJ))
def out(f):
    t=open(f).read();assert 'JOB DONE' in t and 'convergence NOT achieved' not in t and 'convergence has been achieved' in t,f
    e=float(re.findall(r'^!\s+total energy\s+=\s+(\S+) Ry',t,re.M)[-1])*RY;ne=float(re.search(r'number of electrons\s+=\s+(\S+)',t)[1])
    b=t[t.index('Forces acting on atoms'):];F=np.array([[float(x) for x in m] for m in re.findall(r'atom\s+\d+ type\s+\d+\s+force =\s+(\S+)\s+(\S+)\s+(\S+)',b)[:232]])*RY/1000/0.529177
    assert F.shape==(232,3) and ne==1062;return e,F
K={};rows=[]
for h in H:
    mob=J.get(h,J)
    mob=np.array(mob['mobile_index232'])
    for s,tag in((-1,'c1'),(0,None),(1,'e1')):
        r={}
        for x in('ini','ts','fin'):
            l=f's10_{h}_{tag}_{x}' if tag else f's8_{h}_host_{x}';r[x]=out(f'{D}/outputs/{l}/{l}.out' if tag else f'{A}/{l}/{l}.out')
        k=r['ts'][0]-(r['ini'][0]+r['fin'][0])/2;K[h,s]=k
        n={x:np.linalg.norm(r[x][1][mob],axis=1) for x in r}
        rows.append(dict(hop=h,strain_pct=s,KRA_dft=round(k,1),end_diff=round(r['fin'][0]-r['ini'][0],1),**{f'fmax_{x}':round(float(n[x].max()),3) for x in n},**{f'frms_{x}':round(float((n[x]**2).mean()**.5),3) for x in n}))
orb={(r['hop'],round(float(r['strain_pct']))):float(r['KRA_meV']) for r in csv.DictReader(open(C))}
for r in rows: r['KRA_orb']=orb[r['hop'],r['strain_pct']];print(r)
c=[K[h,-1]-K[h,0] for h in H];t=[K[h,1]-K[h,0] for h in H];co=[orb[h,-1]-orb[h,0] for h in H];to=[orb[h,1]-orb[h,0] for h in H]
f=lambda v:[round(x,1) for x in v]
print('C dft',f(c),'mean %.1f sd %.1f'%(np.mean(c),np.std(c,ddof=1)),'orb mean %.1f'%np.mean(co));print('T dft',f(t),'mean %.1f'%np.mean(t),'orb mean %.1f'%np.mean(to));print('slope',f([(a-b)/2 for a,b in zip(c,t)]))
print('C without m02p0 %.1f; T without m01p0 %.1f'%(np.mean([c[0],c[1],c[3]]),np.mean([t[0],t[2],t[3]])))
print('verdict','confirmed' if np.mean(c)>=25 and min(c)>0 else 'rejected' if np.mean(c)<10 or sum(x<0 for x in c)>=2 else 'undecided','| ORB trusted',abs(np.mean(c)-np.mean(co))<=25 and abs(np.mean(t)-np.mean(to))<=25)
print('slowdown 300K %.1f, 358K %.1f'%(math.exp(np.mean(c)/25.852),math.exp(np.mean(c)/30.85)))
w=csv.DictWriter(open(D+'/results.csv','w',newline=''),rows[0].keys());w.writeheader();w.writerows(rows)
