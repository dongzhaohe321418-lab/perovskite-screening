"""Hop barriers at true saddle points against isotropic strain, ORB v3 conservative-inf-mpa (no charge information).
usage: saddle_strain_neb.py HOP OUT HOSTS BANDS CKPT      strains -1 % and +1 %; the 0 % values come from HOSTS/hosts.json.
Method and functions: barriers-bi-na/hosts/saddle.py (block above its line 'band=read('), used unchanged; force limit 0.002 eV/A.
Every strained start is the unstrained true saddle or end point, scaled, with each FA moved as a rigid body, so the FA arrangement stays matched.
At each strain: end points, saddle, mode check, and the two minima reached by going down from the saddle (conn_a, conn_b)."""
import sys,os,types,torch
if not hasattr(torch.jit,'script'): torch.jit.script=lambda f=None,**k:f if f is not None else (lambda g:g)
hop,out,HOSTS,BANDS,CK=sys.argv[1:6]
os.environ.update(NEBCOMMON=HOSTS,MODEL=CK,ARCH='/none'); sys.path.insert(0,HOSTS)
import lib
for m in ('m00','m01','m02'): lib.HF[m]=f'{BANDS}/hosts/{m}.extxyz'
src=open(f'{HOSTS}/saddle.py').read(); sys.argv=['saddle.py',out,hop]; exec(compile(src[:src.index("band=read(")],'saddle.py','exec'))
J=json.load(open(f'{HOSTS}/hosts.json')); J=J.get(hop,J); mj=[int(x) for x in J['mobile_index232']]; assert mj==[int(x) for x in mob],'mobile atoms differ'
st0={x:read(f'{HOSTS}/{hop}_{x}.extxyz') for x in ('ini','ts','fin')}
for a in st0.values(): a.calc=None; a.set_constraint()
E0={x:ef(a.copy())[0] for x,a in st0.items()}; g0=ef(st0['ts'].copy())[1]
log('unstrained check: energies',E0,'KRA %.1f'%(1e3*(E0['ts']-(E0['ini']+E0['fin'])/2)),'saddle fmax %.4f'%np.linalg.norm(g0.reshape(-1,3),axis=1).max())
v0=np.load(f'{HOSTS}/{hop}_hop_mode.npy').ravel(); H0=hessian(st0['ts']); w,V=np.linalg.eigh(H0); log('Hessian lowest',np.round(w[:5],3)); Hm=(V*np.maximum(np.abs(w),.1))@V.T
def strained(a,e):
    p=a.positions; q=p*(1+e)
    for m in s['mols']:
        u=p[m[0]]+mic(a.cell,p[m]-p[m[0]]); c=u.mean(0); q[m]=u-c+c*(1+e)
    b=a.copy(); b.set_cell(np.array(a.cell)*(1+e),scale_atoms=False); b.positions=q; return b
rot=lambda a,b: max(fa_rot(a,b,s['mols'],s['mobile_mols']).values())
for e in (0.0,-0.01,0.01):
    rf=f'{d}/{e:+.2f}.json'
    if os.path.exists(rf): continue
    rec=dict(hop=hop,strain=e); res={}
    for x,H,o in (('ini',Hm,0),('fin',Hm,0),('ts',H0,1)):
        if e==0.0: res[x]=(st0[x],H,v0); rec[x]=dict(E32=E0[x],converged=True,steps=0); continue
        f=f'{d}/{e:+.2f}_{x}.extxyz'
        b,H2,v,r=opt(strained(st0[x],e),H,o,f'{e:+.2f} {x}',v0 if o else None); save(b,f'{e:+.2f}_{x}'); r['fa_turn_vs_unstrained']=rot(b,st0[x]); r.pop('trace'); rec[x]=r; res[x]=(b,H2,v)
    ts,Hts,vf=res['ts']
    c,v,rs=davidson(ts,Hts,vf); v=v*np.sign(v@v0); rec.update(curv=list(map(float,c)),curv_residual=rs,mode_overlap=float(v@v0),mode_weight_iodide=float((v.reshape(-1,3)[list(mob).index(s['h_i'])]**2).sum()))
    E=[rec[x]['E32'] for x in ('ini','ts','fin')]; rec['KRA_meV']=1e3*(E[1]-(E[0]+E[2])/2)
    json.dump(rec,open(f'{d}/{e:+.2f}_part.json','w'),indent=1); log('=====',e,'KRA %.1f'%rec['KRA_meV'],'curv',np.round(c[:3],3),'fa turns',[round(rec[x].get('fa_turn_vs_unstrained',0),1) for x in ('ini','ts','fin')])
    for nm,sg in (('conn_a',-1),('conn_b',1)):
        b=ts.copy(); b.positions[mob]+=sg*0.12*v.reshape(-1,3)/np.linalg.norm(v.reshape(-1,3),axis=1).max()
        b,_,_,r=opt(b,Hm,0,f'{e:+.2f} {nm}',cap=400); save(b,f'{e:+.2f}_{nm}'); r.pop('trace'); rec[nm]=r
        r['fa_turn_vs_ini']=rot(b,st0['ini']); r['fa_turn_vs_fin']=rot(b,st0['fin']); r['iodide_to_ini_fin_A']=[float(np.linalg.norm(mic(b.cell,b.positions[s['h_i']]-strained(st0[x],e).positions[s['h_i']]))) for x in ('ini','fin')]
    rec['KRA_conn_meV']=1e3*(rec['ts']['E32']-(rec['conn_a']['E32']+rec['conn_b']['E32'])/2)
    json.dump(rec,open(rf,'w'),indent=1); log('=====',e,'KRA connected %.1f'%rec['KRA_conn_meV'])
log('ALL DONE evals',NE[0])
