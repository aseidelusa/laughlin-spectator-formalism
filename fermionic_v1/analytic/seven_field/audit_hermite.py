"""Hermite-coordinate verification of the retained double-vacancy certificate.

Standalone and exact. The tuple of parameters is read from the manifest. No imports
from the Slater implementation or its normal-ordered sources are used.
"""
from fractions import Fraction as Q
from math import comb, factorial as f, prod
from functools import lru_cache
from pathlib import Path
import sys,json

def C(n,i):return comb(n,i)if 0<=i<=n else 0
@lru_cache(None)
def K(m,p,j,a):
    return sum((-1)**i*comb(p,i)*C(j,a-i)*m**(a-i) for i in range(min(p,a)+1)) if min(p,j,a)>=0 and a<=p+j else 0

def U2(p,j,a):
    if not 0<=a<=p+j:return Q(0)
    return Q(C(p+j,p),C(p+j,a))*Q(2)**(p-a)*K(2,p,j,a)**2/3**(p+j)

def null(A,n):
    V=[list(map(Q,r)) for r in A];ps=[]
    for k in range(n):
        l=len(ps);z=next((i for i in range(l,len(V)) if V[i][k]),None)
        if z is None:continue
        V[z],V[l]=V[l],V[z];di=V[l][k];V[l]=[x/di for x in V[l]]
        for i,row in enumerate(V):
            if i!=l and row[k]:V[i]=[v-row[k]*w for v,w in zip(row,V[l])]
        ps.append(k)
    out=[]
    for z in range(n):
        if z in ps:continue
        v=[Q(j==z) for j in range(n)]
        for i,k in enumerate(ps):v[k]=-V[i][z]
        out.append(v)
    return out

def shell(d):
    # Coordinates u=sqrt(2)b/k; exchange sends (sqrt(2)b,k) to
    # ((sqrt(2)b+4k)/3,(2sqrt(2)b-k)/3). Impose Pauli and even contact.
    X=[[3**d*(i==a)+sum(C(a,h)*4**(a-h)*C(d-a,i-h)*2**(i-h)*(-1)**(d-a-i+h)for h in range(max(0,a-d+i),min(a,i)+1))for a in range(d+1)]for i in range(d+1)]
    X.extend([[int(a==c)for a in range(d+1)] for c in (0,1,3) if c<=d]);N=[2**a*f(a)*f(d-a)for a in range(d+1)];w=[C(d-1,a-1)-2*C(d-1,a)for a in range(d+1)]
    if d%2==0:X.append([n*x for n,x in zip(N,w)])
    cols=[[u*n for u,n in zip(v,N)]for v in null(X,d+1)];c=[sum(x*y for x,y in zip(w,col))for col in cols]
    G=[[sum(y*z/Q(n) for y,z,n in zip(u,v,N))for v in cols]for u in cols]
    return cols,c,G

def pd(M):
    while M:
        q=M[0][0]
        if q<=0:return False
        M=[[M[i][j]-M[i][0]*M[0][j]/q for j in range(1,len(M))]for i in range(1,len(M))]
    return True

def dif(p):
    vals=[]
    while p:vals.append(p[0]);p=[b-a for a,b in zip(p,p[1:])]
    return vals

def main(path):
    dct=json.loads(Path(path).read_text());c0,c2,l0,l2,g0,g1,g2,g3,y=map(Q,dct['p']);eta=Q(dct['eta']);roots=list(map(Q,dct['roots']));T=dct['T']; assert T==25 and dct['profile']=={'0':['mod0/0'],'2':['mod0/0']}
    prim=[(0,c0,l0,{2:(-33,0),5:(-54,13),6:(-1,21),7:(-100,52),8:(93,0)}),(2,c2,l2,{2:(-21,14),5:(50,-8),6:(53,-16),7:(33,-13),8:(49,-57),9:(16,0)})]
    regulators=[(2,10,{2:147},g0),(3,11,{2:37},Q(9,11)*g1),(6,10,{2:18,4:-44,6:46},g3),(4,12,{2:-48,4:189},Q(100,99)*g2)]
    sig={};fields=[];h=0
    for t,c,weight,profile in prim:
        assert weight>0;h+=weight*Q(2**t,f(t))*c*c;rows={}
        for j in range((16-t)//2+1):
            row={}
            for a,(u,v) in profile.items():
                if a>t+j:continue
                p=Q(u+v*(j-max(0,a-t)),64);row[a]=p*K(2,t,j,a)
                sig[a]=sig.get(a,0)-Q(2,3)*weight*U2(t,j,a)*(Q(f(t),2**t)*p*p+2*c*p)
            rows[j]=row
        fields.append((t,weight,rows))
    for total,j,entries,scale in regulators:
        weight=Q(49,50)*scale*Q(3**total*f(total),f(j));assert weight>0;row={a:Q(v*f(j),64*f(a)*f(total-a))for a,v in entries.items()};fields.append((total-j,weight,{j:row}))
        for a,v in row.items():sig[a]=sig.get(a,0)-Q(2,3)*weight*v*v*Q(f(a)*f(total-a),f(j)*2**a*3**total)
    def P(k):return -4*prod((k-r)/(1-r)for r in roots)
    assert all(2*(k==1)+P(k)*Q(1,2**k)>=0 for k in range(39));assert -4/prod(1-r for r in roots)>0 and max(roots)<39
    B=2+2*sum(dif([P(k) for k in range(len(roots)+1)]));gap=1-B-h-y;assert gap>Q(1,50) and eta==Q(3,20)
    def exchange(q):
        v=[P(k)*Q((-1)**q,2**q)*sum((-3)**i*C(k,i)*C(q,i)for i in range(q+1)) for k in range(len(roots)+q+1)]
        return Q(4,3)*sum(x*Q(1,3**j) for j,x in enumerate(dif(v)))
    margins=[]
    for q in range(T+2):
        if q in (0,1,3):continue
        e=exchange(q); assert (q<=len(roots) or e==0)
        margins.append((q,e+sig.get(q,0)+Q(2,3)*y*(U2(T,0,q)+U2(T,1,q))))
    assert min(v for q,v in margins)>0
    # For q>T+1 both local sources and binomial transform of P vanish.
    beta=max(Q(C(T,a),2**(T+1)) for a in range(0,T+1,2));eta0=1-eta-y*beta;assert eta0>0
    print('h, exchange cost, paid vacancy, gap:',h,B,y,gap);print('beta, remaining quartet budget:',beta,eta0);print('worst q<=15:',min((z,q)for q,z in margins if q<=15))
    data=[]
    for d in range(5,17):
        cols,w,G=shell(d);n=len(cols);M=[[eta0*u*v/Q(2*3**d*f(d-1))for v in w]for u in w]
        for t,weight,rows in fields:
            for j,ja in rows.items():
                for k,ka in rows.items():
                    v=t+j+k
                    if v<d:continue
                    def amplitudes(j,k,A):return [sum(col[a]*r*K(3,t+j-a,k,d-a) for a,r in A.items() if a<=d)for col in cols]
                    u=amplitudes(j,k,ja);v0=amplitudes(k,j,ka);c=weight*Q(f(v-d),3**d*4**v*f(j)*f(k))
                    for i in range(n):
                        for l in range(n):M[i][l]+=c*u[i]*v0[l]
        assert all(M[i][j]==M[j][i] for i in range(n)for j in range(n));z=next((i for i in range(34)if pd([[m-Q(1,2**i)*u for m,u in zip(rr,gg)]for rr,gg in zip(M,G)])),None)
        assert z is not None;data.append((d,n,z));
    print('d, Jacobi rank, power z with M>2^-z G:',data);print('Every nonempty shell passes on the marked Jacobi trace space.')
if __name__=='__main__':main(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('certificate.json'))
