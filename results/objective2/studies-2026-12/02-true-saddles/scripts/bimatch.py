"""Dopant-match trial (PRESPEC amendment 2). usage: bimatch.py OUT HOP LABEL POINT DONOR"""
import sys
_o,_h,_l,_x,_y=sys.argv[1:6];sys.argv=['x',_o,_h]
src=open('/root/w/s/saddle.py').read().split("band=read(")[0];exec(src)
r=json.load(open(f'{d}/{_l}.json'));k=r['index232'];z=np.load(f'{d}/host_H.npz')
a=read(f'{d}/{_l}_{_x}.extxyz');b=read(f'{d}/{_l}_{_y}.extxyz');ha=read(f'{d}/host_{_x}.extxyz');hb=read(f'{d}/host_{_y}.extxyz')
I=np.where(ha.numbers==53)[0];sh=[k]+[int(i) for i in I[ha.get_distances(k,I,mic=True)<3.9] if i!=s['h_i']]
t=a.copy();t.positions[sh]=ha.positions[sh]+mic(a.cell,b.positions[sh]-hb.positions[sh])
c,_,_,q=opt(t,z[_x],0,'match');q.pop('trace');dE=1e3*(q['E32']-r[_x]['E32']);log(_l,_x,'trial minus kept %.1f meV'%dE,q)
if dE<-1 and q['converged']:
    os.rename(f'{d}/{_l}_{_x}.extxyz',f'{d}/{_l}_{_x}_superseded.xyz');save(c,f'{_l}_{_x}');r[_x+'_superseded']=dict(E32=r[_x]['E32']);r[_x]=q
    E=[r[x]['E32'] for x in('ini','ts','fin')];r['KRA_meV']=1e3*(E[1]-(E[0]+E[2])/2);r['dE_meV']=1e3*(E[2]-E[0]);json.dump(r,open(f'{d}/{_l}.json','w'));log('ADOPTED new KRA %.1f'%r['KRA_meV'])
