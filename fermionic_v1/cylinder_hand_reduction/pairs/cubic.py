"""No common polynomial row weights of degree at most three
for the compact certificate, even on a principal ten by ten part."""
from check import *

def negative():
    d=json.loads((root/'compact.json').read_text())
    c=json.loads((root/'cubic.json').read_text())
    fields,_=m.load()
    chs=m.channels(fields)
    rows=controls(d)
    I=c['I']
    R=[I[i]for i in c['ref']]
    assert len(R)==4 and len(set(R))==4
    out=[[ZERO]*10 for _ in R]
    for j,z in zip(I,c['z']):
        assert min(z)>=0 and len(z)==10 and 0<=j<=68
        V=sample(rat(70*68+25*j,100*68),fields,chs,rows)[3]
        def entry(i,l):
            a,b=sorted([i,l])
            p=V[b*(b+1)//2+a]
            q=BASE//m.Q
            return Ball(p*q,(p+2)*q)
        def ratio(i,l):
            if i==l:return ONE
            x=entry(i,l)
            return -Ball(max(0,x.lo,-x.hi),max(-x.lo,x.hi))/entry(i,i)
        for l in range(10):
            v=sum(z[i]*ratio(i,l)for i in range(10))
            for y,r in zip(out,R):
                a=F(1)
                for u in R:
                    if u!=r:a*=F(j-u,r-u)
                y[l]+=v*a.numerator/a.denominator
    val=max(z.hi for y in out for z in y)
    print('maximum among 40 coefficients (upper bound in millionths)',-((-val)*10**6//BASE))
    assert val<0
if __name__=="__main__":negative()
