"""Standalone exact arithmetic for 'Two fields for the planar fermionic V1 gap'."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations
from math import comb, factorial as fac, gcd, lcm, prod

CHANNELS = (2, 4, 5, 6, 7, 8, 9)
C = {0: F(106,128), 2: F(42,128)}
DATA = {
    0: {5:(-63,97,-123,0,0,0,0), 6:(54,37,-84,-59,0,0,0),
        7:(287,12,-81,81,-181,0,0), 8:(-78,67,-21,43,-110,142,0)},
    2: {3:(107,-92,-83,0,0,0,0),4:(-90,41,0,-79,0,0,0),
        5:(429,-117,-74,-122,-61,0,0),7:(-5,-38,-86,5,-32,-71,-48)}}
ROOTS=(0,2,4,5,7,8,13,14,22,23)
TABLE = {5:((1,),(1000,)),7:((1,),(1000,)),8:((1,),(1000,)),
         9:((1,1),(463,875)),10:((1,),(1000,)),
         11:((1,1,1),(668,677,893)),12:((1,2),(42,626)),
         13:((10,5,7,5),(588,25,82,6)),14:((1,1,14),(31,540,922))}
PRIMITIVE_TOP=((11381224,1240575,-741090,-100661,10982400),
               (284672,-21252,-38283,1007,343200),
               (-35216,266,7521,-103,-42900),
               (29304,-5299,-8298,1,42900),(-5688,2443,2520,74,-10725))
KERNEL=(237936640,-152874880,120132456,139850226,28218159)

def choose(n,k):
    return comb(n,k) if 0<=k<=n else 0

@lru_cache(None)
def beam(m,p,j,a):
    if p<0 or j<0 or not 0<=a<=p+j:
        return 0
    return sum((-1)**i*choose(p,i)*choose(j,a-i)*m**(a-i)
               for i in range(max(0,a-j),min(a,p)+1))

def scalars():
    values=[-4*prod(F(k-r,1-r)for r in ROOTS)for k in range(len(ROOTS)+1)]
    g=[]
    while values:
        g.append(values[0]);values=[b-a for a,b in zip(values,values[1:])]
    B=2+2*sum(g);h=sum(F(2**t,fac(t))*c**2 for t,c in C.items())
    target=(*CHANNELS,10)
    e={a:F(4,3)*sum(F(z*choose(i,a)*2**a,3**i) for i,z in enumerate(g)) for a in target}
    for t,block in DATA.items():
        for j,row in block.items():
            for a,num in zip(CHANNELS,row):
                if not num:continue
                p=F(num,128)
                prob=F(choose(t+j,t),choose(t+j,a))*F(2)**(t-a)*F(beam(2,t,j,a)**2,3**(t+j))
                e[a]-=F(2,3)*prob*(F(fac(t),2**t)*p*p+2*C[t]*p)
    assert (h,B)==(F(3691,4096),F(16682,189189))
    assert [10**6*e[a]//1 for a in target]==[36859,3714,58,160,364,114,178,9239]
    assert min(e.values())==F(73853555,1271059485696)
    assert 1-h-B==F(8292073,774918144)>F(1,94)
    print('h, total exchange price, gap:',h,B,1-h-B)

def add(p,q):
    return [(p[i]if i<len(p)else 0)+(q[i]if i<len(q)else 0)for i in range(max(len(p),len(q)))]

def scale(p,c):
    return [c*x for x in p]

def mul(p,q):
    r=[0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):r[i+j]+=a*b
    return r

def power(p,n):
    r=[1]
    for i in range(n):r=mul(r,p)
    return r

def value(p,x):
    return sum(z*x**i for i,z in enumerate(p))

def lower_basis(m):
    if m<2:return [[1]]
    if m==2:return [[1,0,F(-1,4)],[0,0,F(1,4)]]
    a=[1,0,0,F(1,8)]
    b=add([0,0,1,F(1,2)],scale(a,F(-3,4)))
    cols=[a,b,[0,0,0,F(-1,8)]]
    if m==3:return cols
    q=[0,0,0,2,1];r=F(-17,8)
    assert m==4
    return [add(h,scale(q,-value(h,r)/value(q,r)))for h in cols]+[q]

def evaluations(d,h):
    eps=(d-5)%2;m=(d-5-3*eps)//2
    v=[0,-4,-1];u=[2,0,1]
    terms=[0]
    for i,a in enumerate(h):
        if a:terms=add(terms,scale(mul(power(v,i),power(u,m-i)),a))
    f=mul(mul(power([-2,1],1+2*eps),power(v,2)),mul(power([1,1],eps),terms))
    return [(f[a]if a<len(f) else 0)*2**a*fac(a)*fac(d-a)for a in range(d+1)]

def contact(y):
    d=len(y)-1
    return sum(z*(choose(d-1,a-1)-2*choose(d-1,a))for a,z in enumerate(y))

def amplitude(t,j,k,y):
    d=len(y)-1
    return sum(y[a]*F(z,128)*beam(2,t,j,a)*beam(3,t+j-a,k,d-a)
               for a,z in zip(CHANNELS,DATA[t][j]) if a<=d and z)

def matrix(d,ys):
    cc=[contact(y)for y in ys]
    M=[[F(x*z,2*3**d*fac(d-1))for z in cc]for x in cc]
    for t,block in DATA.items():
        for j in block:
            for k in block:
                n=t+j+k
                if n<d:continue
                q=F(fac(n-d),3**d*4**n*fac(j)*fac(k))
                left=[amplitude(t,j,k,y)for y in ys]
                right=[amplitude(t,k,j,y)for y in ys]
                for i,a in enumerate(left):
                    for l,b in enumerate(right):M[i][l]+=q*a*b
    assert M==list(map(list,zip(*M)))
    return M

def low():
    for d,(w,expected)in TABLE.items():
        m=(d-5-3*((d-5)%2))//2
        ys=[evaluations(d,h)for h in lower_basis(m)];M=matrix(d,ys)
        out=[]
        for i,(row,y)in enumerate(zip(M,ys)):
            norm=sum(F(v*v,2**a*fac(a)*fac(d-a))for a,v in enumerate(y))
            assert 2**17*row[i]>=norm>0
            off=sum(abs(row[j])*w[j]for j in range(len(w))if j!=i)
            out.append(1000*(1-off/(row[i]*w[i]))//1)
        assert tuple(out)==expected
        if d==5:assert M[0][0]==F(55153419907691,1358954496)
        print('d',d,'row margins',out)

def top():
    raw=[];prim=[]
    for j in [0,2,3,4,5]:
        y=evaluations(15,[0]*j+[1]);a=amplitude(0,7,8,y);b=amplitude(0,8,7,y)
        row=[8*(a-b),7*(a+b),F(3,4)*amplitude(0,8,8,y),2*amplitude(2,7,7,y),3200*contact(y)]
        raw.append(row)
        den=lcm(*(F(x).denominator for x in row));nums=[int(x*den)for x in row]
        prim.append(tuple(x//gcd(*nums)for x in nums))
        assert row[0]==sum(row[1:])
    assert tuple(prim)==PRIMITIVE_TOP
    for r in zip(*raw):
        assert sum(x*y for x,y in zip(r,KERNEL))==0
    sub=[r[1:]for r in prim[:4]]
    det=sum((-1)**sum(p[i]>p[j] for i in range(4)for j in range(i+1,4))*
            prod(sub[i][p[i]] for i in range(4))for p in permutations(range(4)))
    assert det%17==2
    w=F(1,2*3**15*4**15*fac(7)*fac(8))
    gain=F(1,2*3**15*fac(14))/w
    assert gain==F(2**30,429)
    assert F(1)-F(59,64)-400**2/gain==F(59555,4194304)>0
    assert all(j==k for t,block in DATA.items()for j in block for k in block if t+j+k>=16)
    assert max(t+j+k for t,block in DATA.items()for j in block for k in block)==16
    print('d 15 rank 4; contraction slack',F(59555,4194304))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run with assertions enabled.')
    scalars();low();top()
