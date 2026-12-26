"""For every dopant point whose FA differ by >10 deg from the host point: replace the dopant by Pb and relax. Does the host fall into another, lower state?
usage: hosttrial.py OUT HOP LABEL:POINT..."""
import sys
T=sys.argv[3:];sys.argv=sys.argv[:3]
src=open('/root/w/s/saddle.py').read().split("band=read(")[0];exec(src)
z=np.load(f'{d}/host_H.npz');hr=json.load(open(f'{d}/host.json'))
for t in T:
    l,x=t.split(':');n=f'match_{l}_{x}'
    if os.path.exists(f'{d}/{n}.trial'): continue
    k=json.load(open(f'{d}/{l}.json'))['index232'];a=read(f'{d}/{l}_{x}.extxyz');a[k].symbol='Pb';h=read(f'{d}/host_{x}.extxyz')
    c,H2,v,r=opt(a,z[x],int(x=='ts'),n,z['v'] if x=='ts' else None);r.pop('trace');save(c,n)
    r['minus_host_meV']=1e3*(r['E32']-hr[x]['E32']);r['fa_vs_host']={m:round(w) for m,w in fa_rot(c,h,s['mols'],s['mobile_mols']).items() if w>8};b=read(f'{d}/{l}_{x}.extxyz');r['fa_vs_dopant']={m:round(w) for m,w in fa_rot(c,b,s['mols'],s['mobile_mols']).items() if w>8}
    if x=='ts': r['curv']=davidson(c,H2,v)[0]
    json.dump(r,open(f'{d}/{n}.trial','w'));log('TRIAL',l,x,r)
