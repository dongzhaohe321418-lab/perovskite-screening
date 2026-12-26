"""Rebuild the m02 double-Na cycle from two QE output archives and three C3b references."""
import argparse
import csv
import gzip
import hashlib
import re
import tarfile
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument('workspace', nargs='?', type=Path, help='Optional original Claude Science workspace')
ws = parser.parse_args().workspace
folder = Path(__file__).resolve().parent
entries = {}
ry_mev = 13605.693122994

def record(label, data, inp, source):
    out, deck = data.decode(), inp.decode()
    assert 'JOB DONE.' in out and 'convergence has been achieved' in out
    energies = re.findall(r'!\s+total energy\s+=\s+([-\d.]+) Ry', out)
    assert len(energies) == 1
    def setting(name, default=None):
        match = re.search(r'(?im)^\s*'+name+r'\s*=\s*([\d+.eE-]+)',deck)
        return float(match[1]) if match else default
    assert (setting('ecutwfc'),setting('ecutrho'),setting('degauss')) == (50,400,0.005)
    assert re.search(r'K_POINTS automatic\s+1 1 1\s+1 1 1',deck,re.I)
    entries[label] = dict(label=label,energy_Ry=float(energies[0]),charge=setting('tot_charge',0),
                          nat=int(setting('nat')),source=source,sha256=hashlib.sha256(data).hexdigest())

for batch in ['b4','b6']:
    src = ws/'redesign/node_2026-11-27'/(batch+'_outputs.tgz') if ws else folder.parent/'qe'/(batch+'.tar.gz')
    with tarfile.open(src) as archive:
        for member in archive.getmembers():
            name=Path(member.name)
            if name.suffix != '.out' or not re.fullmatch(
                r's3_m02_(NaPb(?:124|136)(?:_V127)?|Na2Pb124_136(?:_V127)?|V127u)',name.stem):
                continue
            deck = ((ws/'handoff/node_s3x'/name.with_suffix('.in')).read_bytes() if ws else archive.extractfile(name.with_suffix('.in').as_posix()).read())
            record(name.stem, archive.extractfile(member).read(), deck,src.name+'/'+name.as_posix())

raw=ws/'private/s2/c3b_private_root_2026-11-23/c3b/raw' if ws else folder.parent/'qe/references'
for suffix in ['host','VB124','VB136']:
    label='s2_m02_'+suffix
    record(label,gzip.decompress((raw/(label+'.out.gz')).read_bytes()),
           gzip.decompress((raw/(label+'.in.gz')).read_bytes()),'C3b/raw/'+label+'.out.gz')

def association(dopant, vacancy_doped, vacancy_ref):
    names = [vacancy_doped,dopant,vacancy_ref,'s2_m02_host']
    dv,d,v,h = [entries[n] for n in names]
    assert dv['charge'] - d['charge'] == v['charge'] - h['charge'] == 1
    assert dv['nat'] == v['nat'] == 232 and d['nat']==h['nat']==233
    return (dv['energy_Ry']-d['energy_Ry']-v['energy_Ry']+h['energy_Ry'])*ry_mev

def bind(label, ref):
    n='s3_m02_'+label
    return association(n,n+'_V127',ref)
double=bind('Na2Pb124_136','s3_m02_V127u')
with (folder/'double_Na_cycle.csv').open('w') as f:
    out=csv.writer(f);out.writerow(['vacancy_reference','Na124_meV','Na136_meV','double_meV','sum_meV','excess_meV'])
    for scenario in ['site_matched','common_V127u']:
        single=[bind('NaPb'+str(i),'s2_m02_VB'+str(i) if scenario=='site_matched' else 's3_m02_V127u') for i in [124,136]]
        row=[scenario,*single,double,sum(single),double-sum(single)]
        out.writerow(row); print(row)
with (folder/'double_Na_sources.csv').open('w') as f:
    writer=csv.DictWriter(f,fieldnames=next(iter(entries.values())).keys())
    writer.writeheader();writer.writerows(entries.values())
