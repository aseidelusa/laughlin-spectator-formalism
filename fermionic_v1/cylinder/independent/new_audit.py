"""Independent high-precision audit, reading the two verbatim tables in the paper.

No certificate modules or optimizer output are used. Signed real Fourier matrices
come directly from the Hermite generating function. A Bernstein collocation
matrix is inverted numerically, independently of the paper's Lagrange formula.
"""
from decimal import Decimal as D, getcontext, ROUND_FLOOR
from functools import lru_cache
from math import comb, factorial
from pathlib import Path
import re
import sys

getcontext().prec = int(sys.argv[2]) if len(sys.argv) > 2 else 116
N = 60
ORD = (2, 4, 5, 6, 7, 8, 9)
ZERO, ONE = D(0), D(1)
TWO = D(2)
ROOT2, ROOT3 = TWO.sqrt(), D(3).sqrt()
Q = D(10)**62

def pi():
    # Arithmetic-geometric mean (Gauss-Legendre).
    a,b,t,p = ONE, ONE/ROOT2, ONE/4, ONE
    for _ in range(9):
        c=(a+b)/2
        b=(a*b).sqrt()
        t -= p*(a-c)**2
        a,p=c,2*p
    return (a+b)**2/(4*t)

PI=pi()
C=(TWO/PI).sqrt()
H0=PI**D('-0.25')
R=range

def floor(x):
    return int(x.to_integral_value(rounding=ROUND_FLOOR))

def parse_tables(path):
    text=path.read_text().split(r'\section{Integer data for the certificate}',1)[1]
    cols,blocks=re.findall(r'\\begin\{verbatim\}\n(.*?)\\end\{verbatim\}',text,re.S)
    fields=[]
    for m in re.finditer(r'^t=(\d)\s+(.*?)(?=^t=|\Z)',cols,re.M|re.S):
        t=int(m.group(1))
        z=[D(i)/10**6 for i in m.group(2).split()]
        ids=[(j,a) for j in R(2-t,(16-t)//2+1) for a in R(2,t+j+1) if a!=3]
        assert len(ids)+1==len(z)
        fields.append((t,z[0],dict(zip(ids,z[1:]))))
    rows=[]
    for block in blocks.strip().split('\n\n'):
        lines=block.splitlines()
        tau=D(lines[0].split()[-1])/10**5
        stars=[]
        for row in lines[1:-1]:
            parity,*samples=row.split()
            r=[D(i)/10**5 for i in samples]
            assert len(r)==8 and (parity=='even' or parity=='odd' and r[0]==0)
            sgn=1 if parity=='even' else -1
            stars.append([sgn*i for i in r[:0:-1]]+r)
        d=[D(2)/10**5]*32
        key,*nums=lines[-1].split()
        assert key=='d' and len(nums)==17
        for x,val in enumerate(nums,8):d[x]+=D(val)/10**5
        G=[[sum(star[i]*star[j] for star in stars) for j in R(15)] for i in R(15)]
        rows.append((tau,G,d))
    assert [t for t,b,v in fields]==[0,2,2] and len(rows)==3
    return fields,rows

@lru_cache(None)
def rotation(t,j,a):
    # Expand the two normalized monomials in center c and relative r.
    L=t+j
    coeff=sum((-1)**u*comb(t,u)*comb(j,a-u)*ROOT2**(t+a-2*u)
              for u in R(max(0,a-j),min(a,t)+1))
    return coeff*(D(factorial(a)*factorial(L-a))/(factorial(t)*factorial(j)*3**L)).sqrt()

def fourier_hermites(z):
    # [u^iv^j] exp(z(u+v)-uv), including normalization and Gaussian.
    # The phase omitted in this real symmetric matrix is (-i)^(i+j).
    gaussian=(-z*z/2).exp()
    def entry(i,j):
        pol=sum((-1)**u*factorial(u)*comb(i,u)*comb(j,u)*z**(i+j-2*u)
                for u in R(min(i,j)+1))
        return gaussian*pol/D(factorial(i)*factorial(j)).sqrt()
    return [[entry(i,j) for j in R(9)] for i in R(9)]

def field_matrices(k,fields):
    base=[-TWO/3*sum(v*(v+2*b*rotation(t,j,a))
        for t,b,vals in fields for (j,q),v in vals.items() if a==q) for a in ORD]
    result=[[[base[i] if i==j else ZERO for j in R(7)] for i in R(7)] for T in R(2)]
    for ell in (1,2):
        z=ROOT2*PI*ell/k
        A,B=fourier_hermites(z),fourier_hermites(z/ROOT3)
        for t,b,values in fields:
            by=[[ (j,v) for (j,q),v in values.items() if q==a ] for a in ORD]
            for i,a in enumerate(ORD):
                for n in R(i+1):
                    c=ORD[n]
                    coef=sum(v*w*A[j][j1]*B[t+j-a][t+j1-c]
                             for j,v in by[i] for j1,w in by[n])
                    phase=(2*t-a-c)%4
                    for T in R(2):
                        # 2 Re exp(-2pi i ell T/3) i^(2t-a-c)
                        u=ell*T%3
                        rad=(2,0,-2,0) if u==0 else (-1,ROOT3*(1 if u==1 else -1),1,ROOT3*(-1 if u==1 else 1))
                        result[T][i][n]-=TWO/3*coef*rad[phase]
                        result[T][n][i]=result[T][i][n]
    return result

def det3(U):
    a,b,c=U
    return (a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])
            +a[2]*(b[0]*c[1]-b[1]*c[0]))

def phi(z):
    a=[H0*(-z*z/2).exp()]
    a.append(ROOT2*z*a[0])
    for n in R(1,9):
        a.append((ROOT2*z*a[n]-D(n).sqrt()*a[n-1])/D(n+1).sqrt())
    return a

def compressed(k,T,field,tau,star,d):
    X=[x for x in R(-31,32) if (x+T)%3==0]
    sites=list(R(len(X)))
    P=([-3,0,6],[-4,-1,2])[T]
    piv=[X.index(p) for p in P]
    h=k*(D(3)/2).sqrt()
    E=[[h.sqrt()*v for v in phi(h*x/3)] for x in X]
    # Solve three physical moments for the pivot coordinates by Cramer's rule.
    M=[[E[p][a] for p in piv] for a in [0,1,3]]
    cols=[]
    for i in sites:
        if i in piv: continue
        col=[(i,ONE)]
        for s,p in enumerate(piv):
            m=[[row[q] if q!=s else E[i][a] for q in R(3)]
               for row,a in zip(M,[0,1,3])]
            col.append((p,-det3(m)/det3(M)))
        a=k*k-D(4)/5
        scale=(a*min(100,X[i]**2)/24).exp()
        cols.append([(p,e*scale) for p,e in col])
    left=[[sum(E[i][a]*field[j][v] for j,a in enumerate(ORD)) for v in R(7)] for i in sites]
    H=[[ZERO]*len(X) for _ in X]
    for i,x in enumerate(X):
        for j in R(i+1):
            y=X[j];u=(x+2*y)//3;v=(2*x+y)//3
            assert 3*u==x+2*y and 3*v==2*x+y
            ex=-2*C*k**3*u*v*(-k*k*(u*u+v*v)/4).exp()
            ext=star[u+7][v+7] if abs(u)<=7 and abs(v)<=7 else ZERO
            if x==y:ext+=d[abs(x)]
            H[i][j]=H[j][i]=ex+ext+tau*sum(w*E[j][a] for w,a in zip(left[i],ORD))
    assert len(cols)==18
    return [sum(w*c*H[i][j] for i,w in col for j,c in cols[t])
            for r,col in enumerate(cols) for t in R(r+1)]

def node(k,fields,blocks):
    w=(1000*k-700)/250
    ws=((1-w)**2,2*w*(1-w),w*w)
    tau=sum(c*t for c,(t,g,d) in zip(ws,blocks))
    G=[[sum(c*g[i][j] for c,(t,g,d) in zip(ws,blocks)) for j in R(15)] for i in R(15)]
    d=[sum(c*x[i] for c,(t,g,x) in zip(ws,blocks)) for i in R(32)]
    scalar=[]
    for p in R(2):
        e=2*C*k**3*sum(r*r*(-k*k*r*r/2).exp() for r in R(1,13) if r%2==p)
        e*=D(99)/100
        e-=tau*sum(b*b for t,b,v in fields)
        e-=sum(G[r+7][r+7] for r in R(-7,8) if r%2==p)
        e-=sum(d[abs(x)] for x in R(-31,32) if x%2==p)
        scalar.append(e)
    matrices=field_matrices(k,fields)
    values=scalar+sum([compressed(k,T,matrices[T],tau,G,d) for T in R(2)],[])
    return [D(floor(y*Q))/Q for y in values]

def bernstein_map():
    # Inverse of the actual Bernstein collocation matrix at the equidistant nodes.
    G=[[D(comb(N,i)*j**i*(N-j)**(N-i))/N**N for i in R(N+1)] for j in R(N+1)]
    A=[r+[ONE if j==i else ZERO for i in R(N+1)] for j,r in enumerate(G)]
    for i in R(N+1):
        p=max(R(i,N+1),key=lambda j:abs(A[j][i]))
        A[i],A[p]=A[p],A[i];c=A[i][i]
        A[i]=[a/c for a in A[i]]
        for j in R(N+1):
            if j==i:continue
            c=A[j][i]
            A[j]=[v-c*b for v,b in zip(A[j],A[i])]
    W=[r[N+1:] for r in A]
    worst=max(abs(sum(g*b for g,b in zip(G[j],col))-(j==i))
              for i,col in enumerate(zip(*W)) for j in R(N+1))
    assert worst<D('1e-70'),worst
    print('Maximum collocation inverse residual',worst,'at',getcontext().prec,'digits.',flush=True)
    return W

def pivots(row):
    # Decimal LDL* with the paper's floor and diagonal charge already applied.
    A=[[ZERO]*18 for _ in R(18)]
    q=iter(row)
    for i in R(18):
        for j in R(i+1):
            scaled=floor(next(q)*10**12)
            A[i][j]=A[j][i]=D(scaled-(10**6 if i==j else 0))
    L=[[ONE if i==j else ZERO for j in R(18)] for i in R(18)]
    for i in R(18):
        p=A[i][i]
        assert p>0,(i,p)
        for j in R(i+1,18):
            r=L[j][i]=A[j][i]/p
            for l in R(j,18):A[l][j]-=r*A[l][i]
    # An additional diagnostic on the physical scale is 1/Tr(A^{-1}).
    Linv=[[ONE if i==j else ZERO for j in R(18)] for i in R(18)]
    for i in R(18):
        for j in R(i):
            Linv[i][j]=-sum(L[i][k]*Linv[k][j] for k in R(j,i))
    trace=sum(sum(v*v for v in Linv[i])/A[i][i] for i in R(18))
    return min(A[i][i] for i in R(18))/D(10**12), ONE/(trace*10**12)

def main(path):
    fields,blocks=parse_tables(path)
    W=bernstein_map()
    for band,(a,b) in enumerate([(D('.70'),D('.95'))]):
        values=[node(a+(b-a)*j/N,fields,blocks) for j in R(N+1)]
        cols=list(zip(*values))
        lowest=[(D('Infinity'),0) for _ in R(6)]
        for i,w in enumerate(W):
            z=[D(floor(Q*sum(e*t for e,t in zip(c,w))))/Q for c in cols]
            p0,r0=pivots(z[2:173]); p1,r1=pivots(z[173:])
            for j,p in enumerate([z[0],z[1],p0,p1,r0,r1]):
                lowest[j]=min(lowest[j],(p,i))
        pmin=floor(min(p for p,_ in lowest[:2])*10**6)
        print('Interval',a,b,'122 matrices with 2196 positive pivots, minimum scalar floor',pmin)
        for desc,(p,i) in zip(('scalar even','scalar odd','LDL pivot T=0','LDL pivot T=1','reciprocal inverse trace T=0','reciprocal inverse trace T=1'),lowest):
            print(' ',desc,format(p,'.15g'),'at Bernstein index',i)
        assert pmin==263
    print('PASS, all 122 matrices and 2196 pivots.')

if __name__=='__main__':
    main(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'fermion_cylinder.tex')
