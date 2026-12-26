"""End points reached by going down from a host saddle along its unstable mode. usage: connect.py OUT HOP"""
import sys
src=open('/root/w/s/saddle.py').read().split("band=read(")[0];exec(src)
a=read(f'{d}/host_ts.extxyz');z=np.load(f'{d}/host_H.npz');v=z['v'];sg=np.sign(v.reshape(-1,3)[list(mob).index(s['h_i'])]@s['d']);R={}
for x,o in(('fin',sg),('ini',-sg)):      # +d moves the iodide from site i to site j: end image fin
    b=a.copy();q=o*v.reshape(-1,3);b.positions[mob]+=.25*q/np.linalg.norm(q,axis=1).max()
    c,_,_,r=opt(b,z[x],0,f'connect {x}',trust=.1);r.pop('trace');save(c,f'conn_{x}');e=read(f'{d}/host_{x}.extxyz');e0=json.load(open(f'{d}/host.json'))[x]['E32']
    r['above_archived_meV']=1e3*(r['E32']-e0);r['I_shift_A']=float(np.linalg.norm(mic(c.cell,c.positions[s['h_i']]-e.positions[s['h_i']])));r['FA_turn']={k:round(w) for k,w in fa_rot(c,e,s['mols'],s['mobile_mols']).items() if w>8};R[x]=r;log(x,r)
E=json.load(open(f'{d}/host.json'))['ts']['E32'];R['KRA_connected_meV']=1e3*(E-(R['ini']['E32']+R['fin']['E32'])/2);log('CONNECTED KRA',R['KRA_connected_meV']);json.dump(R,open(f'{d}/conn.json','w'))
