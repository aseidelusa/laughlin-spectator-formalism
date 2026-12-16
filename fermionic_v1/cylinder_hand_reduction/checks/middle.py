"""Continuous middle interval. Point evaluations are rational enclosures.
Cauchy interpolation and the Bernstein test are described in the paper.
"""
from read_data import *

Q=10**62
R=31
ACTIVE=(2,4,5,6,7,8,9)
CONST=sq(2)/PI.sqrt()

def channels(fields):
    # Each entry gives its constant part and the polynomial before its
    # Gaussian and phase. The variable is u=sqrt(2) pi l/kappa.
    c=[ZERO]*10
    pol={}
    for t,b,v in fields:
        for (j,a),x in v.items():
            c[a]-=(x*x+2*x*b*rotation(2,t,j,a))*2/3
            for (k,d),y in v.items():
                if a>d:continue
                p=t+j-a
                q=t+k-d
                for n,C in enumerate(term(j,k,p,q)):
                    if C.lo==C.hi==0:continue
                    key=a,d,n
                    pol[key]=pol.get(key,ZERO)-2*x*y*C/3
    return c,pol

@lru_cache(None)
def term(j,k,p,q):
    arr=[ZERO]*(j+k+p+q+1)
    for i in range(min(j,k)+1):
        for r in range(min(p,q)+1):
            a=j+k-2*i
            b=p+q-2*r
            # (-i)^a i^b = i^(a+b) (-1)^a. Include the factor 3^(-b/2).
            arr[a+b]+=(-1)**a*sq(fac(j)*fac(k)*fac(p)*fac(q),3**b)/(fac(i)*fac(j-i)*fac(k-i)*fac(r)*fac(p-r)*fac(q-r))
    return arr

def correction(kappa,T,chs):
    c,pol=chs
    C=[[c[i] if i==j else ZERO for j in range(10)] for i in range(10)]
    for l in (1,2):
        u=sq(2)*PI*l/kappa
        y=(-2*u*u/3).exp()
        # 2 Re[exp(-2 pi i lT/3) i^n]
        z=l*T%3
        a=rat(2 if z==0 else -1)
        b=sq(3)*[0,1,-1][z]
        terms=[]
        for i in range(33):
            terms.append(y*[a,b,-a,-b][i%4])
            y*=u
        for (i,j,n),p in pol.items():
            C[i][j]+=terms[n]*p
            C[j][i]=C[i][j]
    return C

def hermites(x,k):
    # Polynomial part in the normalized Hermite, without pi^(-1/4).
    z=k*x/sq(3)
    p=[ONE,z]
    for a in range(1,9):
        p.append((p[-1]*z-p[-2]*sq(a))/sq(a+1))
    return p

def head(k,T,C,G,h):
    xs=[x for x in range(-R,R+1) if (x+T)%3==0]
    pivots=([-3,0,6],[-4,-1,2])[T]
    rest=[x for x in xs if x not in pivots]
    e={}
    L={}
    for x in xs:
        ex=(-k*k*x*x/12).exp()
        e[x]=[p*ex for p in hermites(x,k)]
        if x in rest:
            L[x]=[(x,ONE)]
            for p in pivots:
                j,r=(a for a in pivots if a!=p)
                pol=F(-(x-j)*(x-r)*(x+j+r),(p-j)*(p-r)*(p+j+r))
                L[x].append((p,(k*k*(p*p-x*x)/12).exp()*pol.numerator/pol.denominator))
    D={x:[sum(C[i][j]*e[x][j] for j in ACTIVE) for i in ACTIVE] for x in xs}
    A={}
    coeff=sq(3)*CONST*k/2
    gauss={}
    for i,x in enumerate(xs):
        for y in xs[:i+1]:
            u=(x+2*y)//3
            v=(2*x+y)//3
            n=u*u+v*v
            if n not in gauss:gauss[n]=-2*CONST*k**3*(-k*k*n/4).exp()
            r=gauss[n]*(u*v)
            if max(abs(u),abs(v))<=7:
                r+=G[u+7][v+7]
            if x==y:r+=h[abs(x)]
            r+=coeff*sum(z*e[y][j] for z,j in zip(D[x],ACTIVE))
            A[x,y]=A[y,x]=r
    # Compress without making any independently rounded nullspace choices.
    for x in rest:
        scale=((k*k-rat(4,5))*min(x*x,100)/24).exp()
        L[x]=[(p,a*scale)for p,a in L[x]]
    B={(x,y):sum(z*A[a,y] for a,z in L[x]) for x in rest for y in xs}
    return [sum(z*B[x,a] for a,z in L[y]).approx(Q)
            for i,x in enumerate(rest) for y in rest[:i+1]]

def budgets(k,fields,G,h,tau):
    base=sum(b*b for t,b,v in fields)
    ret=[]
    for p in (0,1):
        # A lower bound on L_p using only differences up to 12.
        raw=2*CONST*k**3*sum(((-k*k*u*u/2).exp()*(u*u)) for u in range(2-p,13,2))
        val=raw-tau*base-sum(G[i][i] for i in range(1-p,15,2))-sum((2-(i==0))*h[i] for i in range(p,R+1,2))
        ret.append((val-raw/100).approx(Q))
    return ret

def grid(k,chs,fields,nodes):
    x=(1000*k-700)/250
    wt=[(1-x)**2,2*x*(1-x),x**2]
    tau=sum(w*j for w,(j,G,h) in zip(wt,nodes))
    G=[[sum(w*Z[i][j] for w,(_,Z,h) in zip(wt,nodes)) for j in range(15)] for i in range(15)]
    h=[sum(w*v[i] for w,(_,G,v) in zip(wt,nodes)) for i in range(32)]
    def change(T):
        return [[tau*r for r in row] for row in correction(k,T,chs)]
    return [budgets(k,fields,G,h,tau)]+[head(k,T,change(T),G,h) for T in [0,1]]

@lru_cache(None)
def interpolation(n):
    numer=[]
    for j in range(n+1):
        b=[1]
        for r in range(n+1):
            if r!=j:
                b=[-r*x+(n-r)*y for x,y in zip(b+[0],[0]+b)]
        numer.append([v*comb(n,j)*(-1)**(n-j) for v in b])
    return [(row,fac(n)*comb(n,i)) for i,row in enumerate(zip(*numer))]

def check_piece(vals,n):
    minp=Q
    for i,(w,d) in enumerate(interpolation(n)):
        assert sum(w)==d and sum(map(abs,w)) < 10**45*d
        def convert(row):
            return sum(a*b for a,b in zip(w,row))//d
        p=min(map(convert,zip(*vals[0])))
        minp=min(minp,p)
        assert p>=Q*263//10**6,(i,p*10**6//Q)
        for V in vals[1:]:
            size=(isqrt(1+8*len(V[0]))-1)//2
            assert size==18 and size*(size+1)//2==len(V[0])
            its=iter(zip(*V))
            m=[[0]*size for _ in range(size)]
            for j in range(size):
                for k in range(j+1):
                    entry=convert(next(its))//(Q//10**12)
                    if j==k:entry-=10**6
                    m[j][k]=m[k][j]=entry
            try: positive(m)
            except ArithmeticError as err:raise ArithmeticError((i,size,err))
    return minp

def band(fields,nodes,n=60,pieces=1):
    lo,hi=700,950
    chs=channels(fields)
    print("Testing",lo,hi,n,pieces,flush=True)
    bound=Q
    for m in range(pieces):
        vals=[]
        for j in range(n+1):
            k=rat(lo*n*pieces+(hi-lo)*(n*m+j),1000*n*pieces)
            vals.append(grid(k,chs,fields,nodes))
        local=check_piece(list(zip(*vals)),n)
        assert local*10**6//Q==263
        bound=min(bound,local)
        print("piece",m+1,"weighted pair margin (millionths)",bound*10**6//Q,
              flush=True)
    return bound

if __name__=="__main__":
    band(*load())
