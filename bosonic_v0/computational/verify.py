#!/usr/bin/env python3
"""Reproduce the two-tag bound from the published coefficient tables."""
from pathlib import Path
from tempfile import TemporaryDirectory
from fractions import Fraction as F
import hashlib
import json
import os
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'record'))
from record import TABLE, ELL, read_record, heat

def run(*args, capture=False):
    env=dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1')
    return subprocess.run([sys.executable, '-B', *(str(x) for x in args)],
                          cwd=ROOT, env=env, check=True, text=True, stdout=subprocess.PIPE if capture else None).stdout

def check_display():
    text=(ROOT/'bosonic_v0_two_tag_gap_rederivation.tex').read_text()
    def extract(name):
        a,b='% BEGIN '+name,'% END '+name
        assert text.count(a)==text.count(b)==1
        return text.split(a)[1].split(b)[0].strip().splitlines()
    octagon=[list(map(int,row.rstrip(' \\').split('&'))) for row in extract('OCTAGON')]
    assert octagon==[[r]+row for r,row in enumerate(TABLE)]
    coupons=extract('COUPONS')
    assert len(coupons)==2
    for j, row in enumerate(coupons):
        label,*values=row.rstrip(' \\').split('&')
        assert label.strip()==rf'$2^{{26}}\ell_{{{j}r}}$'
        assert list(map(int, values))==[v[j] for v in ELL]
    r,base=read_record()
    for j in range(2):
        num,den=re.search(rf'h_{j}=(\d+)/2\^{{(\d+)}}',text).groups()
        assert F(int(num),2**int(den))==r['h'][j]
    for name, target in [('u',base['W'][0]),('a',base['alpha'][0])]:
        values=re.search(r'2\^\{24\}'+name+r'=\(([\d,]+)\)',text)[1]
        assert [F(int(v),2**24) for v in values.split(',')]==target
    assert F(int(re.search(r"2\^\{24\}b'_0=(\d+)",text)[1]),2**24)==base['h'][0]
    assert heat()==[(F(37,50),F(707,2**26)),(F(19,20),F(1,2**26))]
    for fragment in (r'(37/50,707/2^{26})',r'(19/20,1/2^{26})'):
        assert fragment in text
    print('Main report matches the rational polygon rows, charges and heat amounts.',flush=True)


def main():
    if not __debug__ or os.environ.get('PYTHONOPTIMIZE'):
        raise SystemExit('Run with Python assertions enabled. Remove PYTHONOPTIMIZE.')
    for name,digest in [('uniform_two_tag_contact_gap.pdf','43cd1ec3f4b4ee9f8a6d6ab51a3cbba413145def8632cbdb1f75fd55b45bba49'),
                        ('Gap_of_gaps-7.pdf','20f501126739991d753b817da367bf6c4ee645d49b5a5e0a6529294237e7297b')]:
        assert hashlib.sha256((ROOT/'input'/name).read_bytes()).hexdigest()==digest
    run('record/recover_record.py','input/Gap_of_gaps-7.pdf')
    check_display()
    run('analytic/check_spectator.py')
    run('record/count_tail.py')
    run('direct_price.py')
    angular=json.loads(run('angle/angular.py',capture=True))
    assert angular==json.loads((ROOT/'angle/angular_checks.json').read_text())
    print('Certified angular inequalities for q=0..88 and q>=89, including the physical parity restrictions.',flush=True)
    with TemporaryDirectory() as tmp:
        path=Path(tmp)/'fresh_heads.json'
        run('heads/check_heads.py','--output',path)
        heads=json.loads(path.read_text())
        reference=json.loads((ROOT/'heads/local_ledger.json').read_text())
        for data,old,num,dim,margin in zip(heads,reference,(66,16),(1610,7),(F(149,10**6),F(49,10**8))):
            blocks=[(k['k'],v['residue'],v['dim']) for k in data['blocks'] for v in k['blocks']]
            old_blocks=[(k['k'],v['residue'],v['dim']) for k in old['blocks'] for v in k['blocks']]
            assert blocks==old_blocks and len(blocks)==num and max(v[2] for v in blocks)==dim
            assert F(data['minimum'])>margin and F(data['count_tail'])>0
        assert len(heads)==len(reference)==2
    print('PASS: all 82 nonempty local blocks; arbitrary local counts; infinite angular tail.')
    print('Physical bound for every N >= 2:',angular['gamma'],'= 0.273929630203939...')

if __name__=='__main__':
    main()
