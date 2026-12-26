"""usage: compare.py OUTPUTS_DIR   DFT against ORB on the 300 K frames (needs ase; ORB values stored in orb_ef.npz)"""
import sys,glob,os,numpy as np
from ase.io import read
z=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'orb_ef.npz')); E={};R=[]
for n in [k[2:] for k in z.files if k.startswith('E_')]:
    f=glob.glob(f'{sys.argv[1]}/**/{n}.out',recursive=True)
    if not f: print('missing',n); continue
    assert 'JOB DONE' in open(f[0]).read() and 'convergence NOT achieved' not in open(f[0]).read(),n
    a=read(f[0],format='espresso-out'); E[n]=a.get_potential_energy(); R.append(((a.get_forces()-z['F_'+n])**2).mean())
P=[]
for n in E:
    if n.endswith('Sr124') and n[:-3]+'76' in E:
        m=n[:-3]+'76'; P.append(((E[n]-E[m])*1e3,(z['E_'+n]-z['E_'+m])*1e3)); print(n[:-6],'near-far DFT %.1f ORB %.1f'%P[-1])
P=np.array(P); d=P[:,1]-P[:,0]; print('mean DFT %.1f ORB %.1f | mean error %.1f (limit 25) RMSE %.1f (limit 40) | force RMSE %.0f meV/A'%(*P.mean(0),d.mean(),(d**2).mean()**.5,1e3*np.mean(R)**.5))
