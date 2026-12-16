"""Independent rational cross-check using direct Slater matrix elements.
Run with python3 -B independent.py."""
from worksheet import small, large, trimer
from fractions import Fraction as F
from itertools import combinations, product
from collections import defaultdict
if not __debug__: raise RuntimeError("Enable assertions")

def rank(rows):
    basis={}
    for row in rows:
        w=list(map(F,row))
        for k in range(len(w)):
            if w[k]==0:continue
            if k in basis:
                w=[a-w[k]*b for a,b in zip(w,basis[k])]
            else:
                basis[k]=[a/w[k] for a in w]
                break
    return len(basis)

def cross(x,R,data,weights):
    r=lambda a:1 if a%2 else 2
    def d(a,b):return F(a-b,r(a+b))*x**(((a-b)**2-r(a+b)**2)//4)
    def column(config,s):
        for ai,a in enumerate(config):
            for bi,b in enumerate(config):
                if ai>=bi or a+b!=s:continue
                yield tuple(i for i in config if i!=a and i!=b), (-1)**(ai+bi-1)*d(a,b)
    Z=range(-R,R+1)
    allrows=[]
    # Actual three-particle vectors and their raw Gram exchange by direct
    # enumeration of all triples which can contribute a cross term.
    for T in (0,1,-1):
        X=[i for i in Z if (i+T)%3==0]
        J=[(i+T)//3 for i in X]
        rows=[]
        for y in data[abs(T)]:
            f=trimer(x,abs(T),sorted([-i if T<0 else i for i in X]),y)
            rows.append([f[-i if T<0 else i] for i in X])
        E=defaultdict(F); C=[]
        for W in combinations(Z,3):
            if sum(W)!=T:continue
            a=[]
            for j in J:
                a.append(dict(column(W,T-j)).get((j,),F(0)))
            if set(W)<=set(J):C.append(a)
            for i,j in product(range(len(a)),repeat=2):
                E[X[i],X[j]]+=a[i]*a[j]
        assert rank(C+rows)==rank(C)==len(X)-3
        for i,j in zip(X,J):
            E[i,i]-=sum(d(a,b)**2 for a,b in combinations(Z,2) if a+b==T-j)
        for row in rows:
            allrows.append((X,row,E,F(1,1 if T==0 else 2)))
    # Realizability on each marked Slater through finite-bank annihilation.
    for _,J in weights:
        p=J[0]%2; m=len(J)
        sites=set((i+p)//2 for i in J)
        bank=sites|{p-i for i in sites}
        while len(bank)//2<=m:
            k=max(bank)+1
            bank.update((k,p-k))
        bank=sorted(bank)
        C=[];L=list(combinations(bank,m))
        for W in combinations(bank,m+2):
            a=dict(column(W,p))
            C.append([a.get(I,0)for I in L])
        assert rank(C)==len(L)
    # Slater mass equality before grouping by |X| or parity.
    A=defaultdict(F)
    for X,row,E,w in allrows:
        for (i,vi),(j,vj) in product(zip(X,row),repeat=2):
            A[i,j]+=w*vi*vj
    packets=list((F(w,2),tuple(sorted(s*i for i in J))) for w,J in weights for s in (-1,1))
    for i in Z:
        needed=A[i,i]-sum(w for w,J in packets if i in J)
        assert needed>=0
        packets.append((needed,(i,)))
    parity=[sum(w for w,J in packets if J[0]%2==p) for p in (0,1)]
    # Full signed star matrix, without using simultaneous reflection.
    S=defaultdict(F)
    for i in Z:S[i,i]+=parity[i%2]
    for (i,j),v in A.items():
        assert (i-j)%3==0
        S[(2*i+j)//3,(i+2*j)//3]-=v
    pivots=[]
    for k in Z:
        pivots.append(S[k,k]); assert S[k,k]>0
        for i in range(k+1,R+1):
            for j in range(k+1,R+1):
                S[i,j]-=S[i,k]*S[k,j]/S[k,k]
    # Evaluate independently at 0 and +/-1, where a_p / a_q is already
    # multiplied by the marker test weight factor a_q^2.
    def poly(t):
        a=lambda n:1 if n%2 else t
        ans=0
        for X,y,E,w in allrows:
            m={i:a(i)*v for i,v in zip(X,y)}
            ans+=w*sum(m[i]*m[j]*E[i,j] for i,j in product(X,repeat=2))
        for w,J in packets:
            p=J[0]%2
            u=8-p
            lam=sum(d(0,k)**2 for k in range(1,u) if k%2==p)+d(0,u)**2/(1-4*x**(2*u+2))
            ans+=w*a(p)**2*lam
            for i,j in combinations(J,2):
                l=(j-i)//2
                ans+=w*a(p)*a(l)*d(0,l)**2
        return ans
    z,q,h=poly(0),poly(1),poly(-1)
    coeff=[z,(q-h)/2,(q+h)/2-z]
    up=[-(-v//1) for v in coeff]
    assert up==([-76,41,-30] if R==12 else [-6673,1610,-2626])
    print(x,'direct Slater ranks passed, full pivot floor',min(pivots)//1,'coefficient ceilings',up)
if __name__=='__main__':
    cross(*small);cross(*large)
