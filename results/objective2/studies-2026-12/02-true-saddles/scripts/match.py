from lib import *
import glob
R=sys.argv[1] if len(sys.argv)>1 else '/root/w/out'
for h in PATHS:
    s=path(h)
    for f in sorted(glob.glob(f'{R}/{h}/*.json')):
        l=os.path.basename(f)[:-5]
        if l in('host','conn'): continue
        r=json.load(open(f));H=json.load(open(f'{R}/{h}/host.json'));k=r['index232'];t=''
        for x in('ini','ts','fin'):
            a=read(f'{R}/{h}/{l}_{x}.extxyz');b=read(f'{R}/{h}/host_{x}.extxyz');fr=fa_rot(a,b,s['mols'],s['mobile_mols'])
            D=np.linalg.norm(mic(a.cell,a.positions-b.positions),axis=1);iI=np.where(a.numbers==53)[0];q=a.get_distances(k,iI,mic=True)
            t+=' | %s FA>5 %s dI %.2f M-I %.2f-%.2f'%(x,{m:round(v) for m,v in fr.items() if v>5},D[s['h_i']],*np.sort(q)[[0,5]])
        print(h,l,'dK %+.1f ddE %+.1f'%(r['KRA_meV']-H['KRA_meV'],r['dE_meV']-H['dE_meV']),t)
