"""Exact comparison of the LaTeX appendix and the verifier inputs."""
import json
import re
from pathlib import Path
if not __debug__:
    raise RuntimeError("Enable assertions.")
base=Path(__file__).resolve().parents[1]
src=(base/'fermion_cylinder.tex').read_text().split(r'\section{Integer data for the certificate}')[1]
paper,controls=re.findall(r'\\begin\{verbatim\}\n(.*?)\\end\{verbatim\}',src,re.S)
rows={0:[],2:[]}
for line in paper.split('t=')[1:]:
    order,*coeffs=map(int,line.split())
    rows[order].append(coeffs)
nodes=[]
for i,control in enumerate(controls.strip().split('\n\n')):
    head,*stars,diag=control.splitlines()
    assert head.split()[:5]==['i','=',str(i),'tau','=']
    full=[]
    for star in stars:
        parity,*vals=star.split()
        p=list(map(int,vals))
        assert len(p)==8 and (parity=='even' or parity=='odd' and p[0]==0)
        full.append([u if parity=='even' else -u for u in p[:0:-1]]+p)
    d,*ns=diag.split()
    assert d=='d' and len(ns)==17
    nodes.append(dict(tau=int(head.split()[-1]),stars=full,d=[0]*8+list(map(int,ns))))
assert len(nodes)==3 and [len(s) for s in rows.values()]==[1,2]
decoded=dict(m=100000,pad=2,nodes=nodes,q=list(rows.values()))
assert decoded==json.loads((base/'checks'/'data.json').read_text())
print("PASS. Printed fields and controls reproduce the entire integer certificate.")
