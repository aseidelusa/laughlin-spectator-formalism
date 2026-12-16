"""All four-fermion comparisons. The Gram basis uses unnormalized monomials."""
from read_data import *
import itertools

def times(*ps):
    v=[1]
    for a in ps:
        r=[0]*(len(v)+len(a)-1)
        for i,x in enumerate(v):
            for j,y in enumerate(a):
                r[i+j]+=x*y
        v=r
    return v

def basis(d):
    eps=(d-5)%2
    m=(d-5-3*eps)//2
    assert m>=0
    rows=[]
    for i in [0]+list(range(2,m+1)):
        poly=times(*([[-2,1]]*(1+2*eps)+[[0,4,1]]*(2+i)+[[1,1]]*eps+[[2,0,1]]*(m-i)))
        assert len(poly)==d+1
        row=[x*sq(2**a*fac(a)*fac(d-a),fac(d)) for a,x in enumerate(poly)]
        rows.append(row)
    return list(zip(*rows))

def quartet(d,fields):
    basis_rows=basis(d)
    n=len(basis_rows[0])
    def amplitude(j,k,t,v):
        out=[ZERO]*n
        for a in range(2,min(d,t+j)+1):
            z=v.get((j,a),ZERO)*rotation(3,t+j-a,k,d-a)
            for i,r in enumerate(basis_rows[a]):
                out[i]+=z*r
        return out

    contact=[sum((choose(d-1,a-1)-2*choose(d-1,a))*sq(2**a*fac(a)*fac(d-a),2*3**d*fac(d-1))*z
                 for a,z in enumerate(row)) for row in zip(*basis_rows)]
    A=[[x*y*9/20 for y in contact] for x in contact]
    for t,b,v in fields:
        J=sorted(set(j for j,a in v))
        for j,k in itertools.product(J,repeat=2):
            if t+j+k<d:continue
            a1=amplitude(j,k,t,v)
            a2=amplitude(k,j,t,v)
            for i,x in enumerate(a1):
                for l,y in enumerate(a2):
                    A[i][l]+=x*y
    return A,basis_rows

def check(fields):
    pivots=[]
    for d in [5]+list(range(7,16)):
        A,Y=quartet(d,fields)
        n=len(A)
        # Test a slightly stronger form by subtracting the trace norm times 1/40000.
        Z=[[x-sum(y[i]*y[j] for y in Y)/40000 for j,x in enumerate(row)]
           for i,row in enumerate(A)]
        G=10**25
        m=[[a.approx(G) for a in row] for row in Z]
        for i in range(n):
            m[i][i]-=2*n
        positive(m)
        pivots.append(n)
    return sum(pivots)

if __name__=="__main__":
    print(check(load()[0]),"positive quartet pivots")
