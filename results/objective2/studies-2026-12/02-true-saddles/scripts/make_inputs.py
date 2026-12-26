"""pw.x inputs (start, saddle, end) in the format of the Sr band study. usage: make_inputs.py RESULTS_DIR DEST   (labels found by their .json)"""
import re,hashlib,glob
from lib import *
Q={'host':1,'Sr':1,'Bi':2,'Na':0};ZV=dict(Pb=14,I=7,C=4,H=1,N=5,Cs=9,Sr=10,Bi=15,Na=9)
MASS=dict(Bi='Bi 208.9804 Bi.pbe-dn-rrkjus_psl.1.0.0.UPF',Na=None)
R,D=sys.argv[1:3];os.makedirs(D,exist_ok=True)
hdr=open(A+'/pilot/sr-outer-shell-20261127/qe_header.template').read()
assert hashlib.sha256(hdr.encode()).hexdigest()=='eefc6f161d3ca446e80000b7900dc6796ff8e3858266eda349d9f913204dd0f3'
MASS['Na']=[l for f in glob.glob(A+'/na_in/*.in') for l in open(f) if l.startswith('Na 22')][0].strip() if glob.glob(A+'/na_in/*.in') else None
def text(a,lab,q):
    cell=np.array(a.cell);sy=a.get_chemical_symbols();s=hdr.replace('s2_m06_Sr124o0_vac',lab)
    el=[e for e in('Bi','Na') if e in sy]
    if el: s=re.sub(r'^Sr [^\n]*$',MASS[el[0]],s,flags=re.M)
    elif 'Sr' not in sy: s=re.sub(r'^Sr [^\n]*\n','',s,flags=re.M)
    s=re.sub(r'ntyp\s*= 7','ntyp = %d'%len(set(sy)),s);s,n=re.subn(r'tot_charge(\s*)= 1.0',r'tot_charge\g<1>= %.1f'%q,s);assert n==1
    s+='CELL_PARAMETERS angstrom\n'+''.join(' '.join(repr(float(x)) for x in v)+'\n' for v in cell)
    s+='\nATOMIC_POSITIONS angstrom\n'+''.join(e+' '+' '.join('%.12f'%v for v in p)+'\n' for e,p in zip(sy,a.positions));return s
if __name__=='__main__':
    # the writer must reproduce archived inputs of the Sr study byte for byte
    for pk,T in (('m00p0','A'),('m02p1','B')):
        for pl in('host','S2'):
            for k,x in((0,'ini0'),(3,'ci3'),(6,'fin6')):
                l=f'orbneb{T}_{pk}_{pl}_{x}';ref=glob.glob(f'{A}/neb_orb_tranche{T}_inputs/*/{l}.in')[0]
                assert text(read(f'{B}{pk}/{pl}_band_f64.extxyz',index=k),l,1)==open(ref).read(),l
    print('writer reproduces 12 archived inputs')
    rows=[]
    for hop in PATHS:
        s=path(hop)
        for f in sorted(g for g in glob.glob(f'{R}/{hop}/*.json') if os.path.basename(g)!='conn.json'):
            lab=os.path.basename(f)[:-5];rec=json.load(open(f));el=lab.split('_')[0]
            for x in('ini','ts','fin'):
                a=read(f'{R}/{hop}/{lab}_{x}.extxyz');n=f's8_{hop}_{lab}_{x}';q=Q[el];t=text(a,n,q)
                open(f'{D}/{n}.in','w').write(t);b=read(f'{D}/{n}.in',format='espresso-in')
                ref=s['ini'].get_chemical_symbols()
                if el!='host': ref[rec['index232']]=el
                assert b.get_chemical_symbols()==ref and np.allclose(b.positions,a.positions,atol=1e-10,rtol=0) and np.allclose(b.cell,s['ini'].cell,atol=1e-12,rtol=0)
                assert np.abs(mic(a.cell,(a.positions-s['ini'].positions)[~s['mobile']])).max()<1e-6
                ne=sum(ZV[e] for e in ref)-q;assert ne%2==0
                assert len(re.findall('UPF',t))==len(set(ref))
                dm=b.get_all_distances(mic=True)+9*np.eye(232);heavy=[i for i,e in enumerate(ref) if e in('Pb','I','Cs','Bi','Sr','Na')]
                rows.append(dict(cell=n,hop=hop,label=lab,point=x,charge=q,electrons=ne,fmax_mobile=rec[x]['fmax32'],converged=rec[x]['converged'],curv=[round(c,3) for c in rec['curv']] if x=='ts' else None,min_dist_heavy=float(dm[np.ix_(heavy,heavy)].min()),min_dist_all=float(dm.min()),sha256=hashlib.sha256(t.encode()).hexdigest()))
    PART={'host':'A','Sr_S2':'A','Sr_F':'A','Bi_S2':'B','Bi_F':'B','Bi_Ei':'B','Bi_Ej':'B','Sr_Ei':'C','Sr_Ej':'C'};L=list(PART)
    rows=[r for r in rows if r['label'] in PART]
    for r in rows: r['part']=PART[r['label']]
    rows.sort(key=lambda r:(r['part'],L.index(r['label']) if r['part']!='A' else 0,list(PATHS).index(r['hop']),L.index(r['label']),('ini','ts','fin').index(r['point'])))
    for p in 'ABC': open(f'{D}/ORDER_{p}','w').write(''.join(r['cell']+'\n' for r in rows if r['part']==p))
    open(f'{D}/SHA256SUMS','w').write(''.join('%s  %s.in\n'%(r['sha256'],r['cell']) for r in rows));json.dump({'rows':rows},open(f'{D}/inputs.json','w'),indent=1)
    print({p:sum(r['part']==p for r in rows) for p in 'ABC'})
    print(len(rows),'cells; all converged',all(r['converged'] for r in rows),'min heavy',min(r['min_dist_heavy'] for r in rows),'min',min(r['min_dist_all'] for r in rows),'electrons',{r['electrons'] for r in rows})
