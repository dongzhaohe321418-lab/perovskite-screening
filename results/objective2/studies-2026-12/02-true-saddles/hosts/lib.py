import sys,json,os,warnings;warnings.filterwarnings('ignore')
sys.path.insert(0,os.environ.get('NEBCOMMON','/root/w/arch/neb_orb_scripts/neb_orb_scripts/scripts'))
import numpy as np
from ase.io import read,write
from nebcommon import setup_path,fa_rot,mic,PATHS
A=os.environ.get('ARCH','/root/w/arch');B=A+'/neb_orb_bands/neb_orb_bands/'
HF={'m00':A+'/pilot/sr-outer-shell-20261127/m00.extxyz','m01':A+'/pilot/sr-outer-shell-20261127/m01.extxyz','m02':B+'hosts/m02.extxyz'}
def path(pk):
    """Archived path set-up plus the outer Pb of each iodide site (Ei, Ej); mobile set = archived set + first-shell iodides of Ei and Ej."""
    P=PATHS[pk];h=read(HF[P['host']]);D=h.get_all_distances(mic=True);pb=np.where(h.numbers==82)[0]
    st=dict(P['sites'])
    for k,x in (('Ei',P['i']),('Ej',P['j'])):
        n2=pb[np.argsort(D[x,pb])[:2]];e=[int(q) for q in n2 if q!=st['N']];assert len(e)==1;st[k]=e[0]
    s=setup_path(h,P['i'],P['j'],P['sites']);t=lambda q:int(q-(q>P['j']));mob=s['mobile'].copy()
    for k in ('Ei','Ej'):
        o=[t(q) for q in np.where((D[st[k]]<3.9)&(h.numbers==53))[0] if q!=P['j']];mob[o]=True;s['sites'][k]=t(st[k])
        assert mob[s['sites'][k]]
    s['mobile0']=s['mobile'];s['mobile']=mob
    s['dist']={k:(float(D[v,P['i']]),float(D[v,P['j']])) for k,v in st.items()};s['host233']=st;s['P']=P
    return s
