"""Prepare and round-trip check charged PBE single points on MACE geometries."""
import json,re
from pathlib import Path
import numpy as np
from ase.io import read
p=Path(__file__).resolve().parent
dest=p/'qe-qplus1'
dest.mkdir(exist_ok=True)
header=(p/'qe_header.template').read_text()
for line in (p/'neb.jsonl').read_text().splitlines():
    r=json.loads(line)
    if not (all(r['endpoints_ok']) and r['band_ok']): continue
    name=f"{r['host']}-{r['path']}-{r['class_name']}"
    band=read(p/(name+'.extxyz'),index=':')
    for index in (0,r['peak'],len(band)-1):
        atoms=band[index]
        label=f'{name}-{index}'
        s=header.replace('s2_m06_Sr124o0_vac',label)
        if 'Sr' not in atoms.get_chemical_symbols():
            s=re.sub(r'^Sr [^\n]*\n','',s,flags=re.M)
        s=re.sub(r'ntyp\s*= 7',f'ntyp = {len(set(atoms.numbers))}',s)
        s+='CELL_PARAMETERS angstrom\n'
        for pos in atoms.cell: s+=' '.join(f'{v:.12f}' for v in pos)+'\n'
        s+='\nATOMIC_POSITIONS angstrom\n'
        for atom in atoms: s+=atom.symbol+' '+' '.join(f'{v:.12f}' for v in atom.position)+'\n'
        f=dest/(label+'.in')
        f.write_text(s)
        new=read(f,format='espresso-in')
        assert len(new)==232 and np.array_equal(new.numbers,atoms.numbers)
        assert np.allclose(new.positions,atoms.positions,atol=1e-10,rtol=0)
        assert np.allclose(new.cell,atoms.cell)
        assert re.search(r'tot_charge\s*= 1.0',s)
