"""One low-jet/complement bound for all nine nonautomatic shells; every inverse has size ≤2."""
from worksheet import *

def inv(M):
    if len(M)==1:
        return [[1/M[0][0]]]
    assert len(M)==2 and M[0][1]==M[1][0]
    a,b=M[0];_,c=M[1];det=a*c-b*b
    return [[c/det,-b/det],[-b/det,a/det]]

def multiply(A,B):
    return [[sum(x*y for x,y in zip(r,c))for c in zip(*B)]for r in A]

def part(d,reserve=F(0)):
    m=(d-5-3*((d-5)%2))//2
    ys=[evaluations(d,h)for h in lower_basis(m)];M=matrix(d,ys)
    cc=[contact(y)for y in ys]
    for i in range(len(ys)):
        for j in range(len(ys)):M[i][j]-=reserve*F(cc[i]*cc[j],2*3**d*fac(d-1))
    vals=[M[i][i]/sum(F(y_a**2,2**a*fac(a)*fac(d-a))for a,y_a in enumerate(y))for i,y in enumerate(ys)]
    if len(M)==1:return vals,[],0
    # First two columns carry value / second derivative for m>=3.
    k=1 if len(M)==2 else 2
    A=[r[:k]for r in M[:k]];B=[r[k:]for r in M[k:]];Z=[r[k:]for r in M[:k]]
    rz=[U[0][1]**2/(U[0][0]*U[1][1])for U in (A,B)if len(U)==2]
    T=multiply(multiply(inv(A),Z),multiply(inv(B),list(map(list,zip(*Z)))))
    t=sum(row[i]for i,row in enumerate(T))
    return vals,rz,t

def lowjet(g=F(0)):
    total=0
    for d in TABLE:
        vv,r,t=part(d,g);assert min(vv)>F(1,2**17)
        bud=sum(x*x for x in r)+t*t
        total+=bud
        print(d,'ceil(1000 r²),ceil(1000 t²)',[*(-((-1000*x*x)//1)for x in r)],-((-1000*t*t)//1),'budget',float(bud))
    print('aggregate',float(total),'numerator and denominator digits',len(str(total.numerator)),len(str(total.denominator)))
    assert total < F(3,4)
    return total
if __name__=='__main__':lowjet()
