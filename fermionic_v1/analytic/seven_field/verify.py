"""Replay the published seven-field coefficient and integer worksheet proof with rational arithmetic."""
from fractions import Fraction as F
from math import comb, factorial as fac, prod
from pathlib import Path
from itertools import permutations
import json

PRIMARY = {0: {2:(-33,0),5:(-54,13),6:(-1,21),7:(-100,52),8:(93,0)},
           2: {2:(-21,14),5:(50,-8),6:(53,-16),7:(33,-13),8:(49,-57),9:(16,0)}}
SINGLE = [(2,10,{2:147}), (3,11,{2:37}), (6,10,{2:18,4:-44,6:46}), (4,12,{2:-48,4:189})]

def choose(n,k):
    return comb(n,k) if 0<=k<=n else 0

def coefficient(m,p,j,a):
    return sum((-1)**i * choose(p,i)*choose(j,a-i)*m**(a-i)
               for i in range(max(0,a-j),min(p,a)+1))

def product(polys):
    out=[1]
    for poly in polys:
        nxt=[0]*(len(out)+len(poly)-1)
        for i,x in enumerate(out):
            for j,y in enumerate(poly):
                nxt[i+j]+=x*y
        out=nxt
    return out

def basis_rows(d):
    eps=(d-5)%2
    m=(d-5-3*eps)//2
    degrees=[0]+list(range(2,m+1))
    raw=[]
    for i in degrees:
        # x=-z/2=u(u+4)/[2(u^2+2)], so x^i contributes 2^-i.
        poly=product([[-2,1]]*(1+2*eps)+[[0,4,1]]*(2+i)+[[1,1]]*eps+[[2,0,1]]*(m-i))
        raw.append([F(2**a*fac(a)*fac(d-a),2**i)*poly[a] for a in range(d+1)])
    return [[a-b for a,b in zip(p,q)] for p,q in zip(raw,raw[1:])]+[raw[-1]]


def rotation_square(p,j,a):
    if not 0<=a<=p+j:return F(0)
    return F(comb(p+j,p),comb(p+j,a))*F(2)**(p-a)*F(coefficient(2,p,j,a)**2,3**(p+j))

def six_fields(doc):
    b0,b2,l0,l2,g0,g1,g2,g3,y=map(F,doc['p'])
    assert doc['profile']=={'0':['mod0/0'],'2':['mod0/0']}
    h=F(0);sigma={};fields=[]
    for t,b,weight in [(0,b0,l0),(2,b2,l2)]:
        assert weight>0
        h+=weight*b*b*F(2**t,fac(t));rows={}
        for j in range((16-t)//2+1):
            rows[j]={}
            for a,(u,v) in PRIMARY[t].items():
                if a>t+j:continue
                p=u+v*(j-max(0,a-t));rows[j][a]=p*coefficient(2,t,j,a);p=F(p,64)
                scalar=F(fac(t),2**t)*p*p+2*b*p
                sigma[a]=sigma.get(a,0)-F(2,3)*weight*rotation_square(t,j,a)*scalar
        fields.append((t,weight/64**2,rows))
    mult=[g0,F(9,11)*g1,g3,F(100,99)*g2]
    for (T,j,cs),r in zip(SINGLE,mult):
        weight=F(49,50)*r;assert weight>0
        for a,c in cs.items():
            sigma[a]=sigma.get(a,0)-F(2,3)*weight*F(c*c*comb(T,a),64**2*2**a)
        fields.append((T-j,weight*F(3**T*fac(j),fac(T)*64**2),{j:{a:c*comb(T,a) for a,c in cs.items()}}))
    return h,sigma,fields

def scalar(doc,h,sigma):
    y=F(doc['p'][-1]);T=doc['T'];assert T==25 and y>0
    roots=list(map(F,doc['roots']));n=len(roots)
    def f(k):return -4*prod((k-r)/(1-r) for r in roots)
    assert all((2 if k==1 else 0)+F(1,2**k)*f(k)>=0 for k in range(39))
    assert max(roots)<39 and -4/prod(1-r for r in roots)>0
    values=[f(k) for k in range(n+1)];g=[]
    while values:
        g.append(values[0]);values=[v-u for u,v in zip(values,values[1:])]
    B=2+2*sum(g);c=1-B-h-y;assert c==F(doc['claim'])>F(1,50)
    rates={}
    for a in range(max(n,T+1)+1):
        if a in (0,1,3):continue
        V=F(2,3)*(rotation_square(T,0,a)+rotation_square(T,1,a))
        e=F(4,3)*sum(x*F(comb(j,a)*2**a,3**j) for j,x in enumerate(g) if j>=a)
        rates[a]=e+sigma.get(a,0)+y*V
    assert all(z>=0 for z in rates.values())
    floors=[int(10**6*rates[a]//1) for a in rates if a<=n];assert min(floors)>0
    print('h, B, c:',h,B,c);print('physical trimer floor(10^6 rate) up to degree 15:',floors)
    print('smallest rate through degree 15:',min(rates[a] for a in rates if a<=n))
    bmax=F(comb(T,T//2),2**(T+1));eta=F(doc['eta']);assert eta==F(3,20)
    z=1-eta-y*bmax;assert z>0;print('two-hole maximal double-contact coefficient, retained quartet budget:',bmax,z)
    return z

def quartets(d,fields,budget):
    cols=basis_rows(d);n=len(cols)
    w=[sum(y*(choose(d-1,a-1)-2*choose(d-1,a)) for a,y in enumerate(col)) for col in cols]
    M=[[budget*F(u*v,2*3**d*fac(d-1)) for v in w] for u in w]
    for t,weight,rows in fields:
        amplitudes={}
        for j,row in rows.items():
            for k in rows:
                if t+j+k>=d:
                    amplitudes[j,k]=[sum(y[a]*r*coefficient(3,t+j-a,k,d-a) for a,r in row.items() if a<=d) for y in cols]
        for (j,k),u in amplitudes.items():
            v=amplitudes[k,j];m=t+j+k
            z=weight*F(fac(m-d),3**d*4**m*fac(j)*fac(k))
            for i in range(n):
                for l in range(n):M[i][l]+=z*u[i]*v[l]
    assert all(M[i][j]==M[j][i] for i in range(n) for j in range(n))
    return M

def determinant(a):
    n=len(a)
    return sum((-1)**sum(p[i]>p[j] for j in range(n) for i in range(j))*prod(a[i][j] for i,j in enumerate(p)) for p in permutations(range(n)))

def worksheet(doc,fields,budget):
    num=0;rowcount=0;table=doc['worksheet'];assert [d for d,*_ in table]==[5,7,8,9,10,11,12,13,14,15]
    for d,exp,Z,weights,k,box,surplus in table:
        M=quartets(d,fields,budget);n=len(M);w=list(map(F,weights));assert len(Z)==n==len(w) and all(len(r)==n for r in Z) and min(w)>0 and k>0
        D=determinant(Z);assert D!=0
        M=[[F(k,fac(d)*2**(exp[i]+exp[j]))*v for j,v in enumerate(r)] for i,r in enumerate(M)]
        B=[[0]*n for _ in range(n)];values=iter(box)
        for i in range(n):
            for j in range(i,n):
                z=sum(u*v*M[p][q] for p,u in enumerate(Z[i]) for q,v in enumerate(Z[j]))/(w[i]*w[j]);b=next(values)
                assert abs(z-b)<=F(1,2);B[i][j]=B[j][i]=b;num+=1
                if d==5:print('first normalized quartet entry:',z)
        assert next(values,None) is None
        actual=[2*r[i]-2*sum(abs(v) for j,v in enumerate(r) if i!=j)-n for i,r in enumerate(B)]
        assert actual==surplus and min(actual)>0;rowcount+=n;print('d =',d,'basis determinant',D,'row surpluses',actual)
    assert num==47 and rowcount==23;print(num,'rational intervals and',rowcount,'strict row tests passed.')

if __name__=='__main__':
    doc=json.loads(Path(__file__).with_name('certificate.json').read_text())
    h,sigma,fields=six_fields(doc);budget=scalar(doc,h,sigma);worksheet(doc,fields,budget)
