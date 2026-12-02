"""Recover and compare the physical input from the optically printed Appendix A.

Usage: python -BS recover_record.py [path-to-pdf]. Requires Poppler pdftotext
only when a PDF argument is supplied. Pure standard library otherwise.
Exports rational values as integer-or-numerator/denominator strings.
"""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import sys,json,re,subprocess
from record import read_record,TABLE,ELL,heat

HERE=Path(__file__).resolve().parent
PUBLISHED='e9b171fea65a78beaddb47e4fa77d5fdec3280c4773ca83557d77481b250d109'
def convert(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,list):return [convert(v)for v in x]
    if isinstance(x,tuple):return [convert(v)for v in x]
    if isinstance(x,dict):return {k:convert(v)for k,v in x.items()}
    return x
def audit_pdf(path):
    text=subprocess.check_output(['pdftotext','-layout',str(path),'-']).decode()
    tail=text.split('Rational data for the physical theorem',1)[1].split('The separate first-moment estimate',1)[0]
    big=[[int(n) for n in line.split()]for line in tail.splitlines()if re.fullmatch(r'\s*[0-7](?:\s+-?\d+){7}\s*',line)]
    assert big==[[i]+v for i,v in enumerate(TABLE)]
    ell=[[int(n)for n in line.split()]for line in tail.splitlines()if re.fullmatch(r'\s*[0-7](?:\s+\d+){4}\s*',line)]
    assert [v[:3] for v in ell]==[[i]+v for i,v in enumerate(ELL)]
    compact=re.sub(r'\s+','',tail)
    for s in ('71279605/226','6243335/223','7125665/224','2501917/223',
            '(5754,5497,5599)','(8824,8494,9265)','224b=16971'):
        assert s in compact,s
    for phrase in ('commondenominator226','x0=16,v=3','224(u0,u1,u2)=(5754,5497,5599)',
                   '224(a0,a1,a2)=(8824,8494,9265)'):
        assert phrase in compact,phrase
    lines=text.splitlines()
    idx=next(i for i,l in enumerate(lines) if '(5.2)' in l)
    assert lines[idx-1].split()==['37','19','707','1']
    assert lines[idx+1].split()==['50','20','2','2']
    assert len(re.findall(r'26',lines[idx]))==2
    assert heat()==[(F(37,50),F(707,2**26)),(F(19,20),F(1,2**26))]
    assert PUBLISHED in text
if __name__=='__main__':
    p=HERE/'sharper_reconstructed.json'
    v=dict(polygons=read_record(),heat=heat())
    out=json.dumps(convert(v),indent=2)+'\n'
    if '--write' in sys.argv: p.write_text(out)
    else: assert p.read_text()==out
    args=[t for t in sys.argv[1:] if t!='--write']
    if args: audit_pdf(args[0]);print('Appendix A matches all angular/local table entries.')
    print('Reconstructed data SHA-256:',sha256(out.encode()).hexdigest())
    print('Historical input digest:',PUBLISHED,'(different serialization)')
