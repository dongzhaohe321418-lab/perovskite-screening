"""How much would a film gain that is squeezed only in its plane? ORB v3 conservative-inf-mpa.
usage: inplane_strain.py OUT HOSTS BANDS CKPT
1. d(KRA)/d(strain along each pseudo-cubic axis): central difference at +-0.5 % of the energies of start, saddle and end, all scaled along that axis with rigid FA.
   The moving atoms carry no force there, so to first order this equals the relaxed derivative. Check: the three axes must add up to the isotropic slope.
2. C11 and C12 of the host: stress at +-0.5 % uniaxial strain, ions scaled only (clamped) and relaxed to 0.02 eV/A (at most 60 steps).
A film with in-plane strain e and free thickness has out-of-plane strain -2 C12/C11 e."""
import sys,os,torch,time
if not hasattr(torch.jit,'script'): torch.jit.script=lambda f=None,**k:f if f is not None else (lambda g:g)
OUT,HOSTS,BANDS,CK=sys.argv[1:5]; os.environ.update(NEBCOMMON=HOSTS,MODEL=CK,ARCH='/none'); sys.path.insert(0,HOSTS)
import lib
for m in ('m00','m01','m02'): lib.HF[m]=f'{BANDS}/hosts/{m}.extxyz'
src=open(f'{HOSTS}/saddle.py').read(); sys.argv=['saddle.py',OUT,'m00p0']; exec(compile(src[:src.index("band=read(")],'saddle.py','exec'))
from ase.optimize import BFGS
from lib import path
def axes(a):
    pb=[i for i,x in enumerate(a.get_chemical_symbols()) if x=='Pb']; V=[]
    for i in pb:
        for j in pb:
            v=mic(np.array(a.cell),(a.positions[j]-a.positions[i])[None])[0]; n=np.linalg.norm(v)
            if 5.5<n<7.2: V.append(v/n)
    V=np.array(V); ax=[V[0]]
    for _ in range(2):
        c=[v for v in V if all(abs(v@x)<.4 for x in ax)]; ax.append(c[0])
    A=np.array([np.mean([v*np.sign(v@x) for v in V if abs(v@x)>.8],0) for x in ax]); U,_,W=np.linalg.svd(A); return U@W,len(V)/len(pb)
def strain(a,M,mols):
    p=a.positions; C=np.array(a.cell); q=p@M
    for m in mols:
        u=p[m[0]]+mic(C,p[m]-p[m[0]]); c=u.mean(0); q[m]=u-c+c@M
    b=a.copy(); b.set_cell(C@M,scale_atoms=False); b.positions=q; return b
R={'hops':{},'elastic':{}}; h=.005
calc_of=lambda a:setattr(a,'calc',calc)
for hop in ('m00p0','m01p0','m02p0','m02p1'):
    s=path(hop); st={x:read(f'{HOSTS}/{hop}_{x}.extxyz') for x in('ini','ts','fin')}
    for a in st.values(): a.calc=None; a.set_constraint()
    ax,nn=axes(st['ini']); g=[]
    for n in list(ax)+['iso']:
        E=np.eye(3) if isinstance(n,str) else np.outer(n,n); k=[]
        for sg in(1,-1):
            e={}
            for x,a in st.items():
                b=strain(a,np.eye(3)+sg*h*E,s['mols']); b.calc=calc; e[x]=b.get_potential_energy()
            k.append(1e3*(e['ts']-(e['ini']+e['fin'])/2))
        g.append(-(k[0]-k[1])/(2*h)/100)
    d=mic(np.array(st['ini'].cell),(st['fin'].positions[s['h_i']]-st['ini'].positions[s['h_i']])[None])[0]; d/=np.linalg.norm(d)
    R['hops'][hop]=dict(per_axis=g[:3],iso=g[3],hop_dir=[float(abs(d@x)) for x in ax]); print(hop,'nn',nn,'gain per 1 % compression along each axis',np.round(g[:3],1),'sum %.1f iso %.1f'%(sum(g[:3]),g[3]),'hop direction',np.round(R['hops'][hop]['hop_dir'],2),flush=True); json.dump(R,open(OUT+'/inplane.json','w'),indent=1)
for m,hop in(('m00','m00p0'),('m01','m01p0')):
    from ase.io import read as rd
    host=rd(lib.HF[m]); host.calc=None; host.set_constraint(); ax,_=axes(host); sy=host.get_chemical_symbols()
    D=host.get_all_distances(mic=True); mols=[[i]+[j for j in np.where(D[i]<2.3)[0] if j!=i and sy[j] in 'NH'] for i in range(len(sy)) if sy[i]=='C']; assert all(len(q)==8 for q in mols)
    S={}
    for i,n in enumerate(ax):
        for sg in(1,-1):
            b=strain(host,np.eye(3)+sg*h*np.outer(n,n),mols); b.calc=calc; c0=ax@b.get_stress(voigt=False)@ax.T; o=BFGS(b,logfile=None,maxstep=.05); o.run(fmax=.02,steps=60); c1=ax@b.get_stress(voigt=False)@ax.T
            S[i,sg]=(np.diag(c0),np.diag(c1)); print(m,i,sg,'steps',o.get_number_of_steps(),np.round(np.diag(c1)*160.2177,3),flush=True)
    for q,nm in((0,'clamped'),(1,'relaxed')):
        C=np.array([(S[i,1][q]-S[i,-1][q])/(2*h)*160.2177 for i in range(3)]); c11=np.trace(C)/3; c12=(C.sum()-np.trace(C))/6
        R['elastic'][f'{m}_{nm}']=dict(C11=c11,C12=c12,ratio=2*c12/c11); print(m,nm,'C11 %.1f C12 %.1f GPa, thickness strain ratio %.2f'%(c11,c12,2*c12/c11),flush=True)
    json.dump(R,open(OUT+'/inplane.json','w'),indent=1)
