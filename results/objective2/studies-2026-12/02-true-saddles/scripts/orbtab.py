from lib import *
R='/root/w/out'
for l in('Bi_S2','Bi_F','Bi_Ei','Bi_Ej','Sr_S2','Sr_F','Sr_Ei','Sr_Ej'):
    o=[];dd=[]
    for h in PATHS:
        r=json.load(open(f'{R}/{h}/{l}.json'));H=json.load(open(f'{R}/{h}/host.json'));e={x:H[x]['E32'] for x in('ini','ts','fin')}
        for x in e:
            f=f'{R}/{h}/match_{l}_{x}.trial'
            if os.path.exists(f):
                m=json.load(open(f))
                if max(m['fa_vs_host'].values(),default=0)>10: e[x]=m['E32']
        k=1e3*(e['ts']-(e['ini']+e['fin'])/2);o.append(r['KRA_meV']-k);dd.append(r['dE_meV']-1e3*(e['fin']-e['ini']))
    print(l,'matched dKRA',np.round(o,1),'mean %.1f'%np.mean(o),'ddE',np.round(dd,0),('r '+str(np.round([2*a/abs(b) for a,b in zip(o,dd)],2))) if l[-2]=='E' else '')
