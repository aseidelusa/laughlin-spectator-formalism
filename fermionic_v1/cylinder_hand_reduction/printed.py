"""Compare the printed proof tables with the integer inputs of the replays."""
import json
from pathlib import Path
root=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('Enable assertions')
def load(name):
    return json.loads((root/name).read_text())
s=(root/'reduction.tex').read_text()
def seq(values,sep='&'):
    return sep.join(str(v) for v in values)
def rows(fragment,n):
    lines=s.split(fragment,1)[1].splitlines()[1:]
    return [line.strip().split('\\')[0]for line in lines if '&'in line][:n]
o=load('one/single.json')
d=load('pairs/compact.json')
c=load('pairs/cubic.json')
assert (o['m'],o['t'],o['h'],o['add'])==(1000,1000,1000,125)
assert o['tau']==[1000,1000,975]
assert '1-t^2/40' in s and '1/8000' in s
for j,y in enumerate(o['d']):
    assert not any(y[:8]+y[22:])
    assert 'd_'+str(j)+'&'+seq(y[8:22]) in s
for y in o['g']:assert '('+seq(y,',')+')' in s
assert (d['m'],d['pad'],d['price'],d['tm'],d['J'])==(3000,34,20000,10000,8)
assert seq([r['tau']for r in d['rows']],',') in s
assert '34\\cdot10^{-6}' in s and '20000 h' in s
starrows=rows('0&1&2&3&4&5&6&7&8',9)
edges=rows('m&8&9&10&11&12&13&14&15&16&17&18&19&20',3)
for j,y in enumerate(d['rows']):
    e,(u,v)=y['stars']
    assert len(e)==1
    assert starrows[3*j:3*j+3]==[str(j)+'&+&'+seq(e[0]),'&-&0&'+seq(u),'&-&0&'+seq(v)]
    assert all(8<=int(i)<=20 for i in y['edges'])
    assert edges[j]==str(j)+'&'+seq(y['edges'].get(str(k),0)for k in range(8,21))
assert 'I=('+seq(c['I'],',')+')' in s
assert [c['I'][i]for i in c['ref']]==[0,26,42,68]
assert rows('Z=\\begin{pmatrix}',9)==[seq(row)for row in c['z']]
print('The one-star and compact controls and the cubic witness match the LaTeX tables.')
