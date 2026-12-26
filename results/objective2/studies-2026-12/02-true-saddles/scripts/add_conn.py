import hashlib;from lib import *;sys.argv=[sys.argv[0]]+['x','/tmp/x']
import importlib.util as iu;_s=iu.spec_from_file_location('mk','/root/w/s/make_inputs.py');mk=iu.module_from_spec(_s);_s.loader.exec_module(mk);text=mk.text
D='PROJECT_FILES/barriers-bi-na/partA/inputs';J=json.load(open(D+'/inputs.json'));o=open(D+'/ORDER_A').read().split()
for h,x in(('m00p0','ini'),('m00p0','fin'),('m02p1','ini')):
    a=read(f'/root/w/out/{h}/conn_{x}.extxyz');s=path(h);n=f's8_{h}_conn_{x}';t=text(a,n,1);r=json.load(open(f'/root/w/out/{h}/conn.json'))[x];assert r['converged'] and a.get_chemical_symbols()==s['ini'].get_chemical_symbols()
    assert np.abs(mic(a.cell,(a.positions-s['ini'].positions)[~s['mobile']])).max()<1e-6
    open(f'{D}/{n}.in','w').write(t);J['rows'].append(dict(cell=n,hop=h,label='conn',point=x,charge=1,electrons=1062,fmax_mobile=r['fmax32'],converged=True,part='A',sha256=hashlib.sha256(t.encode()).hexdigest()));o.append(n)
json.dump(J,open(D+'/inputs.json','w'),indent=1);open(D+'/ORDER_A','w').write(''.join(k+'\n' for k in o));open(D+'/SHA256SUMS','w').write(''.join('%s  %s.in\n'%(r['sha256'],r['cell']) for r in J['rows']))
