"""Independent illustrative lattice calculation; no material diffusivity prediction."""
import csv, itertools, json
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import splu
OUT=Path(__file__).resolve().parent
KT=8.617333262e-5*300

def lattice(L):
    index=lambda r,a: int(np.ravel_multi_index(tuple(np.asarray(r)%L),(L,L,L)))*3+a
    eye=np.eye(3,dtype=int); edges=[]; near=np.zeros((3*L**3,2),int)
    for r in itertools.product(range(L),repeat=3):
        r=np.array(r); b=int(np.ravel_multi_index(tuple(r),(L,L,L)))
        verts=[(index(r if sign==1 else r-eye[a],a),sign*eye[a]/2,a) for a in range(3) for sign in (-1,1)]
        for i,ri,a in verts:
            near[i,0 if np.dot(ri,eye[a])>0 else 1]=b
            for j,rj,c in verts:
                if a!=c: edges.append((i,j,*(rj-ri),b))
    ed=np.array(edges); return ed[:,0].astype(int),ed[:,1].astype(int),ed[:,2:5],ed[:,5].astype(int),near

def solve(E,S,I,J,dr):
    N=len(E); c=np.exp(-S/KT); w=np.exp(-E/KT)
    lap=coo_matrix((-c,(I,J)),shape=(N,N)).tocsr(); lap+=diags(-np.asarray(lap.sum(axis=1)).ravel())
    rhs=np.column_stack([np.bincount(I,weights=c*dr[:,a],minlength=N) for a in range(3)])
    chi=np.zeros((N,3)); chi[1:]=splu(lap[1:,1:].tocsc()).solve(rhs[1:])
    resid=float(np.max(np.abs(lap@chi-rhs)))
    assert resid<1e-7*max(1,float(np.max(np.abs(rhs))))
    flux=dr+chi[J]-chi[I]
    d=np.sum(c[:,None]*flux**2,axis=0)/(2*N*w.mean())/(2/3)
    # Symmetric conductance is exactly pi_i*k_ij up to common normalisation.
    assert np.allclose(w[I]*np.exp(-(S-E[I])/KT),c)
    return float(d.mean()),resid

rows=[]
with (OUT/'samples.csv').open('w') as f:
    writer=None
    for L in (6,8):
        I,J,dr,shared,near=lattice(L); N=len(near)
        assert len(I)==N*8 and np.allclose(np.sum(dr*dr,axis=1),0.5)
        zero=np.zeros(N); base,_=solve(zero,np.zeros(len(I)),I,J,dr); assert abs(base-1)<1e-12
        reverse={(int(i),int(j)):d for i,j,d in zip(I,J,dr)}
        assert all(np.allclose(d,-reverse[(int(j),int(i))]) for i,j,d in zip(I,J,dr))
        for x in (.01,.05):
            for seed in range(4):
                rng=np.random.default_rng([20261126,L,seed,int(x*1000)])
                dop=rng.random(L**3)<x; n=dop[near].sum(axis=1)
                for U in (.124,0.,-.2):
                    E=n*U
                    cases=[('trap',0.,None)]
                    cases += [(geom,delta,((n[I]>0)|(n[J]>0)) if geom=='endpoint' else dop[shared]) for geom in ('endpoint','shared_B') for delta in (0.,.05,.10)]
                    for geom,delta,affected in cases:
                        if geom=='trap': value=1/np.exp(-E/KT).mean(); residual=0.
                        else: value,residual=solve(E,np.maximum(E[I],E[J])+delta*affected,I,J,dr)
                        row=dict(L=L,x=x,seed=seed,U_eV=U,delta_eV=delta,geometry=geom,D_over_D0=value,actual_x=float(dop.mean()),shell_fraction=float((n>0).mean()),double_fraction=float((n==2).mean()),residual=residual)
                        if writer is None: writer=csv.DictWriter(f,fieldnames=row); writer.writeheader()
                        writer.writerow(row); f.flush(); rows.append(row)
        print('completed L',L,flush=True)
summary=[]
for key in sorted(set((r['L'],r['x'],r['U_eV'],r['delta_eV'],r['geometry']) for r in rows)):
    vals=[r['D_over_D0'] for r in rows if (r['L'],r['x'],r['U_eV'],r['delta_eV'],r['geometry'])==key]
    summary.append(dict(zip(('L','x','U_eV','delta_eV','geometry'),key),mean=float(np.mean(vals)),sd=float(np.std(vals,ddof=1)),n=len(vals)))
with (OUT/'summary.csv').open('w') as f:
    wr=csv.DictWriter(f,fieldnames=summary[0]); wr.writeheader(); wr.writerows(summary)
print('sample rows',len(rows))
