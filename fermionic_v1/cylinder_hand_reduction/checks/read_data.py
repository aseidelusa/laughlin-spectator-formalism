"""Decode the fixed triple of fields and the three auxiliary coefficient rows."""
import json
from pathlib import Path
from arith import *

def load():
    raw=json.loads(Path(__file__).with_name('data.json').read_text())
    assert len(raw['q'])==2
    fields=[]
    for t,cols in zip((0,2),raw['q']):
        indices=[(j,a) for j in range(2-t,9-t//2) for a in range(2,j+t+1) if a!=3]
        for col in cols:
            assert len(col)==len(indices)+1 and all(type(e)==int for e in col)
            vals=[rat(z,10**6) for z in col]
            fields.append((t,vals[0],dict(zip(indices,vals[1:]))))
    assert sum(b*b for t,b,v in fields).hi<BASE
    assert sum(a*a for t,b,v in fields for a in v.values()).hi<10*BASE
    nodes=[]
    m=raw["m"]
    assert m==10**5
    pad=raw['pad']
    assert type(pad)==int and 0<=pad<=100
    for entry in raw["nodes"]:
        stars=entry['stars']
        for row in stars:
            assert len(row)==15 and all(type(v)==int for v in row)
            assert row==row[::-1] or row==[-j for j in row[::-1]]
        G=[[rat(sum(r[i]*r[j] for r in stars),m**2) for j in range(15)] for i in range(15)]
        assert sum(G[i][i] for i in range(15)).hi<2*BASE
        h=entry['d']
        assert all(type(a)==int and 0<=a<=m for a in h) and len(h)<=32
        h=[rat(x+pad,m) for x in (h+[0]*(32-len(h)))]
        assert type(entry['tau'])==int and 0<=entry['tau']<=m
        nodes.append((rat(entry['tau'],m),G,h))
    assert len(nodes)==3
    return fields,nodes
