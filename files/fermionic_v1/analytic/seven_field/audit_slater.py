"""Independent direct-Slater verification of the seven-field planar inequality."""
from pathlib import Path
import json, sys
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import comb, factorial as fac, lcm

DEN = 64
WEIGHT = F(49, 50)
PRIMARY = (
    (0, 49, {2: (-33, 0), 5: (-54, 13), 6: (-1, 21), 7: (-100, 52), 8: (93, 0)}),
    (2, -26, {2: (-21, 14), 5: (50, -8), 6: (53, -16), 7: (33, -13), 8: (49, -57), 9: (16, 0)}),
)
REGULATOR = (
    (2, 10, {2: 147}), (3, 11, {2: 37}),
    (6, 10, {2: 18, 4: -44, 6: 46}), (4, 12, {2: -48, 4: 189}),
)
def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0

@cache
def beam(p, m, a):
    return sum(F((-1)**i * choose(p, i) * choose(m, a-i), 2**i) for i in range(a+1))

def sources():
    """E represents normalized v divided by sqrt(j! a! (T-a)!/(2^a 3^T))."""
    for t, c, profile in PRIMARY:
        e = []
        for j in range((16-t)//2+1):
            for a, (A, B) in profile.items():
                if a <= t+j:
                    f = F(2**a * (A + B*(j-max(0, a-t))), DEN*fac(j))
                    e.append((j, a, f*beam(t, j, a)))
        yield t, F(c,DEN), WEIGHT, e
    for T, j, coeff in REGULATOR:
        weight = WEIGHT * F(fac(T)*3**T, fac(j))
        e = [(j,a,F(c,DEN*fac(a)*fac(T-a))) for a,c in coeff.items()]
        yield T-j, F(0), weight, e

def normal_order(source_rows=None):
    h, sigma, rows = F(0), {}, []
    for t, c, weight, fields in sources() if source_rows is None else source_rows:
        if c:
            h += weight*c*c*F(2**t,fac(t))
        beta = {}
        for j, a, E in fields:
            T = t+j
            v = E * F(fac(a)*fac(T-a), 3**T)
            bare = F(2**(t+a), fac(j)*fac(t))*beam(t,j,a) if c else F(0)
            gain = weight*v*F(2*fac(j),3*2**a)*(2*c*bare+E)
            sigma[a] = sigma.get(a,F(0))-gain
            for p in range(T+1):
                key = (p,T-p)
                group = beta.setdefault(j,{})
                group[key] = group.get(key,F(0))+v*beam(p,T-p,a)
        rows.append((t,weight,beta))
    return h,sigma,rows

def states(n, degree, lo=0):
    if n == 0:
        if degree == 0:
            yield ()
        return
    for j in range(lo,(degree-n*(n-1)//2)//n+1):
        for rest in states(n-1,degree-j,j+1):
            yield (j,)+rest

def null_basis(matrix,n):
    a=[list(map(F,r)) for r in matrix]
    piv=[]
    for c in range(n):
        r=len(piv)
        k=next((k for k in range(r,len(a)) if a[k][c]),None)
        if k is None:
            continue
        a[r],a[k]=a[k],a[r]
        a[r]=[v/a[r][c] for v in a[r]]
        for k in range(len(a)):
            if k!=r and a[k][c]:
                x=a[k][c]
                a[k]=[v-x*w for v,w in zip(a[k],a[r])]
        piv.append(c)
    out=[]
    for c in range(n):
        if c in piv:
            continue
        v=[F(int(i==c)) for i in range(n)]
        for i,p in enumerate(piv):
            v[p]=-a[i][c]
        den=lcm(*(x.denominator for x in v))
        out.append(tuple(int(x*den) for x in v))
    return out

def quartet_bases():
    idx={d:{a:i for i,a in enumerate(states(4,d))} for d in range(5,18)}
    vectors={}
    for d in range(6,18):
        lower=[[0]*len(idx[d]) for _ in idx[d-1]]
        for a,i in idx[d].items():
            for k,j in enumerate(a):
                if j and (not k or a[k-1]+1<j):
                    b=a[:k]+(j-1,)+a[k+1:]
                    lower[idx[d-1][b]][i]=j
        vectors[d,d]=null_basis(lower,len(idx[d]))
        for l in range(6,d):
            raised=[]
            for v in vectors[l,d-1]:
                w=[0]*len(idx[d])
                for a,i in idx[d-1].items():
                    for k,j in enumerate(a):
                        if k==3 or j+1<a[k+1]:
                            w[idx[d][a[:k]+(j+1,)+a[k+1:]]]+=v[i]
                raised.append(w)
            vectors[l,d]=raised
    return idx,vectors

def rank_psd(m):
    m=[list(row) for row in m]
    rank=0
    while m:
        k=next((i for i,r in enumerate(m) if r[i]>0),None)
        if k is None:
            assert all(v==0 for row in m for v in row)
            break
        m[0],m[k]=m[k],m[0]
        for row in m:
            row[0],row[k]=row[k],row[0]
        pivot=m[0][0]
        m=[[m[i][j]-m[i][0]*m[0][j]/pivot for j in range(1,len(m))] for i in range(1,len(m))]
        rank+=1
    return rank

def quartet_ranks(rows):
    idx,vec=quartet_bases()
    @cache
    def tagged(l,s,p,m,k):
        v=vec[l,s]
        out=[0]*len(v)
        for a,b in states(2,p+1):
            x=(a,b,m,k)
            if len(set(x))!=4:
                continue
            inv=sum(x[i]>x[j] for i,j in combinations(range(4),2))
            i=idx[s][tuple(sorted(x))]
            for e,row in enumerate(v):
                out[e]+=(-1)**inv*(b-a)*row[i]
        return out
    ranks=[]
    for l in range(6,18):
        n=len(vec[l,l])
        mat=[[F(0) for _ in range(n)] for _ in range(n)]
        def add(u,v,weight):
            for i in range(n):
                for j in range(n):
                    mat[i][j]+=weight*u[i]*v[j]
        for p in range(l-1):
            r=l-2-p
            u=[0]*n
            for m,k in states(2,r+1):
                v=tagged(l,l,p,m,k)
                u=[x+(k-m)*y for x,y in zip(u,v)]
            add(u,u,F(fac(p)*fac(r),2**(p+r)))
        for t,w,groups in rows:
            for j,gj in groups.items():
                for k,gk in groups.items():
                    s=1+t+j+k
                    if s<l:
                        continue
                    def mark(g,h):
                        out=[F(0)]*n
                        for (p,m),coef in g.items():
                            z=tagged(l,s,p,m,h)
                            out=[x+coef*y for x,y in zip(out,z)]
                        return out
                    factor=F(fac(j)*fac(k),2*4**(s-l)*fac(s-l))
                    add(mark(gj,k),mark(gk,j),w*factor)
        assert all(mat[i][j]==mat[j][i] for i in range(n) for j in range(n))
        ranks.append(rank_psd(mat))
    return ranks

def root_value(k, roots):
    value=F(-4)
    for r in roots:
        value*=F(k-r,1-r)
    return value

def extras(t,q):
    ans=0
    for j in (0,1):
        n=t+j
        if n<q:continue
        k=sum((-1)**i*2**(q-i)*comb(t,i)*comb(j,q-i) for i in range(max(0,q-j),min(t,q)+1))
        ans+=F(comb(n,t),comb(n,q))*F(2)**(t-q)*F(k*k,3**n)
    return F(2,3)*ans

def run(doc,verbose=True):
    eta=F(doc['eta']);p=list(map(F,doc['p']));b0,b2,l0,l2,g0,g1,g2,g3,y=p;T=doc['T'];roots=list(map(F,doc['roots']));r=len(roots);assert min(l0,l2,g0,g1,g2,g3,y)>0 and y<=1
    # Positive filter sign on the entire ray is a leading-coefficient check once all real roots are to the left.
    n=int(max(roots))+1
    assert all((F(2) if k==1 else 0)+F(1,2**k)*root_value(k,roots)>=0 for k in range(n+2));assert root_value(n+1,roots)>0
    P=[root_value(k,roots) for k in range(r+1)];g=[]
    while P:g.append(P[0]);P=[z-a for a,z in zip(P,P[1:])]
    B=2+2*sum(g);e=[F(4,3)*sum(gg*F(comb(j,q)*2**q,3**j) for j,gg in enumerate(g) if j>=q) for q in range(r+1)]
    src=[]
    for t,_,profile in PRIMARY:
        name=doc['profile'][str(t)][0];assert name.startswith('mod');z7,ze=map(int,name[3:].split('/'));row=[]
        for j in range(1+(16-t)//2):
            for a,(A,b) in profile.items():
                if a>t+j:continue
                A+=z7*(a==7)+ze*(a in (6,8))
                row.append((j,a,F(2**a*(A+b*(j-max(0,a-t))),64*fac(j))*beam(t,j,a)))
        src.append((t,[b0,b2][t//2],[l0,l2][t//2],row))
    for (t,c,w,row),scale in zip(list(sources())[2:],[g0,F(9,11)*g1,g3,F(100,99)*g2]):src.append((t,c,w*scale,row))
    h,sig,rows=normal_order(src);assert h==l0*b0*b0+2*l2*b2*b2
    qs=[q for q in range(max(T+1,r)+1) if q not in (0,1,3)]
    rates={q:(e[q] if q<=r else 0)+sig.get(q,0)+y*extras(T,q) for q in qs};assert min(rates.values())>=0
    # Effective budget is uniform on all shells. This verifies the stronger residual on every Slater space.
    beta=F(comb(T,T//2),2**(T+1));eta0=1-eta-y*beta;assert eta0>0
    ranks=quartet_ranks([(t,w/eta0,rw) for t,w,rw in rows])
    assert ranks==[1,0,1,1,2,1,3,2,4,3,5,4];gap=1-B-h-y;assert gap==F(doc['claim'])>F(1,50)
    if verbose:
        print('profile',doc['profile'],'T',T,'source p',doc['p'],'retention',eta,'effective quartet budget',eta0)
        print('exchange nonnegative for k=0..%s and beyond final root; price'%n,B,'scalar gap',gap,float(gap),'gap−1/50',gap-F(1,50))
        print('trimer coefficient minimum below exchange support',min(rates[q] for q in qs if q<=r),'at',min((q for q in qs if q<=r),key=rates.get),'positive high-shell packet',T+1)
        print('exact direct Slater ranks at intrinsic L=6..17',ranks,'largest',max(ranks),'uniform bound on two-hole quartet price',beta)
    return gap
if __name__=='__main__':
    p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('certificate.json')
    run(json.loads(p.read_text()))
