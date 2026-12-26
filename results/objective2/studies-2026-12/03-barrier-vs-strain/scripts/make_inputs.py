"""24 strained pw.x inputs from the part A host inputs. usage: make_inputs.py PARTA_INPUTS HOSTS_DIR STRAIN_DIR DEST"""
import sys,re,json,hashlib,numpy as np
from ase.io import read
PA,H,S,D=sys.argv[1:5];HOPS=['m00p0','m01p0','m02p0','m02p1'];ZV=dict(Pb=14,I=7,C=4,H=1,N=5,Cs=9)
def text(tm,a,old,new):
    s=tm.split('CELL_PARAMETERS')[0];assert s.count(old)==1;s=s.replace(old,new)
    s+='CELL_PARAMETERS angstrom\n'+''.join(' '.join(repr(float(x)) for x in v)+'\n' for v in np.array(a.cell))
    return s+'\nATOMIC_POSITIONS angstrom\n'+''.join(e+' '+' '.join('%.12f'%v for v in p)+'\n' for e,p in zip(a.get_chemical_symbols(),a.positions))
rows=[]
for h in HOPS:
    for x in('ini','ts','fin'):
        l=f's8_{h}_host_{x}';tm=open(f'{PA}/{l}.in').read();a0=read(f'{H}/{h}_{x}.extxyz')
        assert text(tm,a0,l,l)==tm,('writer differs from part A',l)
        for s in('-0.01','+0.01'):
            a=read(f'{S}/{h}/{s}_{x}.extxyz');n=f's10_{h}_{"c1" if s[0]=="-" else "e1"}_{x}';t=text(tm,a,l,n)
            open(f'{D}/{n}.in','w').write(t);b=read(f'{D}/{n}.in',format='espresso-in')
            f=1+float(s);assert np.allclose(b.cell,f*np.array(a0.cell),atol=1e-9) and b.get_chemical_symbols()==a0.get_chemical_symbols() and np.allclose(b.positions,a.positions,atol=1e-10)
            j=json.load(open(f'{S}/{h}/{s}.json'));assert j[x]['converged']
            sy=b.get_chemical_symbols();ne=sum(ZV[e] for e in sy)-1;assert ne%2==0 and len(b)==232
            dm=b.get_all_distances(mic=True)+9*np.eye(232);hv=[i for i,e in enumerate(sy) if e in('Pb','I','Cs')]
            rows.append(dict(cell=n,hop=h,strain=float(s),point=x,electrons=ne,E_orb=j[x]['E32'],fmax=j[x]['fmax32'],min_heavy=float(dm[np.ix_(hv,hv)].min()),min_all=float(dm.min()),sha256=hashlib.sha256(t.encode()).hexdigest()))
rows.sort(key=lambda r:(r['strain'],HOPS.index(r['hop']),('ini','ts','fin').index(r['point'])))
open(D+'/ORDER_RUN','w').write(''.join(r['cell']+'\n' for r in rows));open(D+'/SHA256SUMS','w').write(''.join('%s  %s.in\n'%(r['sha256'],r['cell']) for r in rows))
json.dump(rows,open(D+'/inputs.json','w'),indent=1)
print('writer reproduces 12 part A inputs;',len(rows),'cells; electrons',{r['electrons'] for r in rows},'min heavy',min(r['min_heavy'] for r in rows),'min',min(r['min_all'] for r in rows),'fmax',max(r['fmax'] for r in rows))
