"""Minima and first-order saddles of the vacancy hops with ORB v3 (mpa), converged to 0.002 eV/A.
usage: saddle.py OUT HOP LABEL...   LABEL = host | <El>_<site>, site in Ei Ej N S2 F.  Restartable (finished cells are skipped)."""
import time,torch
from lib import *
torch.set_num_threads(int(os.environ.get('NT','1')));torch.set_num_interop_threads(1)
from orb_models.forcefield import pretrained
from orb_models.forcefield.calculator import ORBCalculator
MODEL=os.environ.get('MODEL','/root/w/m/orbmpa.ckpt')
calc=ORBCalculator(pretrained.ORB_PRETRAINED_MODELS['orb-v3-conservative-inf-mpa'](weights_path=MODEL,device='cpu',precision='float32-high',compile=False),device='cpu')
out,hop=sys.argv[1:3];s=path(hop);mob=np.where(s['mobile'])[0];d=f'{out}/{hop}';os.makedirs(d,exist_ok=True);T0=time.time();NE=[0]
def log(*a): print('%7.0f'%(time.time()-T0),hop,*a,flush=True)
def ef(a):
    a.calc=calc;NE[0]+=1;e=float(a.get_potential_energy());return e,-np.asarray(a.get_forces(),float)[mob].ravel()   # energy, gradient
def hessian(a,h=0.01):
    f=f'{d}/H.npy'
    if os.path.exists(f): return np.load(f)
    _,g0=ef(a);n=3*len(mob);H=np.zeros((n,n));x=a.positions.copy()
    pf=f+'.part.npz';k0=0
    if os.path.exists(pf): z=np.load(pf);H=z['H'];k0=int(z['k'])
    for k in range(k0,n):
        b=a.copy();b.positions[mob[k//3],k%3]+=h;H[k]=(ef(b)[1]-g0)/h
        if k%20==19: np.savez(pf,H=H,k=k+1);log('hessian',k+1,'/',n)
    H=(H+H.T)/2;np.save(f,H);return H
def hvp(a,q,g0,h=0.01):
    f=h/np.linalg.norm(q.reshape(-1,3),axis=1).max();b=a.copy();b.positions[mob]+=f*q.reshape(-1,3);return (ef(b)[1]-g0)/f
def opt(a,H,order,tag,vref=None,fmax=0.002,cap=250,trust=0.08):
    """Quasi-Newton (BFGS) in the mobile space. order 0: minimum. order 1: saddle; the energy is maximised along the fixed direction vref
    (the unstable mode of the hopping iodide) and minimised by BFGS in all directions perpendicular to it. The curvature along vref is
    measured every 20 steps. trust = largest atomic step (A). A step is rejected if the energy, less the part along vref, rises."""
    a=a.copy();e,g=ef(a);tr=[];n3=len(g);hv=None
    if order: v=vref/np.linalg.norm(vref);P=np.eye(n3)-np.outer(v,v)
    else: v=None;P=np.eye(n3)
    w,V=np.linalg.eigh(P@H@P);H=P@((V*np.maximum(np.abs(w),.1))@V.T)@P
    for n in range(cap+1):
        fm=float(np.linalg.norm(g.reshape(-1,3),axis=1).max());tr.append((e,fm))
        if order and n%20==0:
            hv=hvp(a,v,g)
            if v@hv>-0.10 and n:      # the unstable mode has turned: find it again and rebuild the perpendicular Hessian
                c,x,r=davidson(a,H+np.outer(v,P@hv)+np.outer(P@hv,v)+(v@hv)*np.outer(v,v),v,nmax=12);x=x*np.sign(x@v);iw=(x.reshape(-1,3)[list(mob).index(s['h_i'])]**2).sum()
                log(tag,n,'mode search: curvatures',np.round(c,3),'overlap %.2f iodide weight %.2f'%(x@v,iw))
                if c[0]<0 and iw>.3:
                    H=H+(v@hv)*np.outer(v,v);v=x;P=np.eye(n3)-np.outer(v,v);hv=hvp(a,v,g);w,V=np.linalg.eigh(P@H@P);H=P@((V*np.maximum(np.abs(w),.1))@V.T)@P
        if n%10==0: log(tag,n,'%.4f fmax %.4f trust %.3f'%(e,fm,trust),'' if v is None else 'g.v %+.4f curvature %+.3f'%(g@v,hv@v))
        if fm<fmax or n==cap: break
        if n%40==39: write(f'{d}/ckpt_{tag.replace(" ","_")}.extxyz',a,write_results=False)
        w,V=np.linalg.eigh(H);lam=np.maximum(w,0.08);dx=-P@(V@((V.T@(P@g))/lam));m=np.linalg.norm(dx.reshape(-1,3),axis=1).max()
        if m>trust: dx*=trust/m
        pp=dx;up=0.
        if order: up=np.clip((g@v)/max(-(v@hv),0.10),-.03,.03);dx=pp+up*v
        b=a.copy();b.positions[mob]+=dx.reshape(-1,3);e2,g2=ef(b)
        de=e2-e-(up*((g+g2)@v)/2 if order else 0.);pred=g@pp+.5*pp@H@pp
        y=P@(g2-g-(up*hv if order else 0.));yd=y@pp;Hd=H@pp
        if de>0.0015 and m>1e-3: trust=max(min(trust,m)*.4,.003)
        else:
            q=de/pred if abs(pred)>1e-6 else 1
            if .6<q<1.5: trust=min(trust*1.4,.15)
            elif abs(pred)>5e-4 and (q<.2 or q>4): trust=max(trust*.7,.01)
            a,e,g=b,e2,g2
        if yd>1e-3*(pp@pp) and pp@Hd>1e-14: H+=np.outer(y,y)/yd-np.outer(Hd,Hd)/(pp@Hd)
    log(tag,'END',n,'E %.4f fmax %.4f'%(e,fm));a.calc=None
    if order: c=P@hv;H=H+np.outer(v,c)+np.outer(c,v)+(v@hv)*np.outer(v,v)
    return a,H,v,dict(steps=n,E32=e,fmax32=fm,converged=fm<fmax,trace=tr)
def davidson(a,H,v,nmax=16,tol=0.01):
    """Lowest curvatures at a from force differences alone, started from v; H only as preconditioner. Returns (curvatures, lowest mode, residual)."""
    _,g0=ef(a);S=v[:,None]/np.linalg.norm(v);Y=hvp(a,S[:,0],g0)[:,None];w0,V0=np.linalg.eigh(H);add=[V0[:,i] for i in np.argsort(w0)[:4]]
    while True:
        M=S.T@Y;w,U=np.linalg.eigh((M+M.T)/2);x=S@U[:,0];r=Y@U[:,0]-w[0]*x
        if S.shape[1]>=nmax or (np.linalg.norm(r)<tol and not add): return w[:5].tolist(),x,float(np.linalg.norm(r))
        q=add.pop(0) if add else V0@((V0.T@r)/np.maximum(np.abs(w0-w[0]),.1))
        for _ in range(2): q=q-S@(S.T@q)
        if np.linalg.norm(q)<1e-6: continue
        q/=np.linalg.norm(q);S=np.column_stack([S,q]);Y=np.column_stack([Y,hvp(a,q,g0)])
def save(a,n): a.set_constraint();write(f'{d}/{n}.extxyz',a,write_results=False)
band=read(f'{B}{hop}/host_band_f64.extxyz',index=':')
for a in band: a.calc=None;a.set_constraint()
H0=hessian(band[3])
w,V=np.linalg.eigh(H0);kI=list(mob).index(s['h_i']);tg=mic(band[0].cell,band[4].positions-band[2].positions)[mob].ravel();im=int(np.argmax(np.abs(V[:,:12].T@tg)));log('host band Hessian lowest',np.round(w[:6],3),'number negative',int((w<0).sum()),'hop mode',im)
Hm=(V*np.maximum(np.abs(w),.1))@V.T
for lab in sys.argv[3:]:
    rf=f'{d}/{lab}.json'
    if os.path.exists(rf): log(lab,'done before');continue
    n0=NE[0];rec=dict(hop=hop,label=lab)
    if lab=='host':
        st=[read(f'{d}/host_{x}.extxyz') if os.path.exists(f'{d}/host_{x}.extxyz') else b for x,b in zip(('ini','ts','fin'),(band[0],band[3],band[6]))];Hs=[Hm,H0,Hm];v0=V[:,im]
    else:
        el,site=lab.split('_');k=s['sites'][site];st=[read(f'{d}/host_{x}.extxyz') for x in ('ini','ts','fin')];z=np.load(f'{d}/host_H.npz');Hs=[z['ini'],z['ts'],z['fin']];v0=z['v']
        for a in st: assert a[k].symbol=='Pb';a[k].symbol=el
        rec.update(el=el,site=site,index232=k)
    res={}
    for x,a,H,o in zip(('ini','ts','fin'),st,Hs,(0,1,0)):
        b,H2,v,r=opt(a,H,o,f'{lab} {x}',v0 if o else None);save(b,f'{lab}_{x}');rec[x]=r;res[x]=(b,H2,v)
    b,H2,vf=res['ts'];rec['curv'],v,rec['curv_residual']=davidson(b,H2,vf);v*=np.sign(v@vf);rec['mode_overlap_fixed']=float(v@vf);rec['mode_overlap_start']=float(abs(v@v0));q=v.reshape(-1,3);rec['mode_weight_iodide']=float((q[list(mob).index(s['h_i'])]**2).sum())
    E=[rec[x]['E32'] for x in ('ini','ts','fin')];rec['KRA_meV']=1e3*(E[1]-(E[0]+E[2])/2);rec['dE_meV']=1e3*(E[2]-E[0]);rec['evals']=NE[0]-n0
    if lab=='host': np.savez(f'{d}/host_H.npz',ini=res['ini'][1],ts=H2,fin=res['fin'][1],v=v)
    np.save(f'{d}/{lab}_mode.npy',v)
    json.dump(rec,open(rf,'w'));log('=====',lab,'KRA %.1f dE %.1f evals %d curv'%(rec['KRA_meV'],rec['dE_meV'],rec['evals']),np.round(rec['curv'],3),'I weight %.2f ov %.2f'%(rec['mode_weight_iodide'],rec['mode_overlap_start']))
log('ALL DONE evals',NE[0])
