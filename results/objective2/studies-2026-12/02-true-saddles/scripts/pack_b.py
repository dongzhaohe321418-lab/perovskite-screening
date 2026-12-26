import hashlib,glob,shutil,subprocess;from lib import *
import importlib.util as iu;_a=sys.argv;sys.argv=['x','x','/tmp/x'];_s=iu.spec_from_file_location('mk','/root/w/s/make_inputs.py');mk=iu.module_from_spec(_s);_s.loader.exec_module(mk);R='/root/w/out'
D=_a[1];P=_a[2];labs=_a[3].split(',');I=D+'/inputs';shutil.rmtree(D,ignore_errors=True);os.makedirs(I)
rows=[]
def add(n,a,q,h,l,x,rec,ref):
    s=path(h);t=mk.text(a,n,q);open(f'{I}/{n}.in','w').write(t);b=read(f'{I}/{n}.in',format='espresso-in')
    assert b.get_chemical_symbols()==ref and np.allclose(b.positions,a.positions,atol=1e-10,rtol=0) and np.allclose(b.cell,s['ini'].cell,atol=1e-12,rtol=0)
    assert np.abs(mic(a.cell,(a.positions-s['ini'].positions)[~s['mobile']])).max()<1e-6 and rec['converged']
    ne=sum(mk.ZV[e] for e in ref)-q;assert ne in(1058,1062)
    rows.append(dict(cell=n,hop=h,label=l,point=x,part=P,charge=q,electrons=ne,fmax_mobile=rec['fmax32'],sha256=hashlib.sha256(t.encode()).hexdigest()))
for l in labs:
    el=l.split('_')[0]
    for h in PATHS:
        r=json.load(open(f'{R}/{h}/{l}.json'));ref=path(h)['ini'].get_chemical_symbols();ref2=list(ref);ref2[r['index232']]=el
        assert r['curv'][0]<-.05 and r['curv'][1]>0,(h,l,r['curv'])
        for x in('ini','ts','fin'): add(f's8_{h}_{l}_{x}',read(f'{R}/{h}/{l}_{x}.extxyz'),mk.Q[el],h,l,x,r[x],ref2)
        for x in('ini','ts','fin'):
            f=f'{R}/{h}/match_{l}_{x}.trial'
            if os.path.exists(f):
                m=json.load(open(f))
                if max(m['fa_vs_host'].values(),default=0)>10:
                    if x=='ts': assert m['curv'][0]<0<m['curv'][1]
                    add(f's8_{h}_match_{l}_{x}',read(f'{R}/{h}/match_{l}_{x}.extxyz'),1,h,'match_'+l,x,m,ref);rows[-1]['minus_host_orb_meV']=m['minus_host_meV']
open(f'{I}/ORDER_{P}','w').write(''.join(r['cell']+'\n' for r in rows));open(I+'/SHA256SUMS','w').write(''.join('%s  %s.in\n'%(r['sha256'],r['cell']) for r in rows));json.dump({'rows':rows},open(I+'/inputs.json','w'),indent=1)
subprocess.run(['sha256sum','-c','--quiet','SHA256SUMS'],cwd=I,check=True);shutil.copy('PROJECT_FILES/barriers-bi-na/scripts/queue_barriers.sh',D);print(P,len(rows),'points, of which matched dopant-free',sum(r['label'].startswith('match') for r in rows))
