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

