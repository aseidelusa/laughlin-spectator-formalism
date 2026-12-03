"""Optimal coefficient of D in the quartic comparison, following the proved worksheet."""
from worksheet import *
def solve(A,b):
    m=[list(map(F,row))+[F(v)]for row,v in zip(A,b)];n=len(b)
    for i in range(n):
        p=m[i][i];assert p>0
        m[i]=[x/p for x in m[i]]
        for j in range(i+1,n):m[j]=[u-m[j][i]*v for u,v in zip(m[j],m[i])]
    v=[F(0)]*n
    for i in reversed(range(n)):v[i]=m[i][-1]-sum(m[i][j]*v[j]for j in range(i+1,n))
    assert all(sum(x*y for x,y in zip(row,v))==b[j]for j,row in enumerate(A))
    return v
def theorem():
    results={}
    for d in [5,7,9,11,13]:
        m=(d-5)//2;idx=[0,*range(2,m+1)]
        ys=[evaluations(d,[0]*j+[1])for j in idx];M=matrix(d,ys);c=[contact(y)for y in ys];v=solve(M,c)
        form=sum(x*y for x,y in zip(v,c));alpha=F(2*3**d*fac(d-1),form)
        results[d]=alpha
        print(d,'max gamma',alpha,float(alpha))
        if d==13:
            den=lcm(*(z.denominator for z in v));ns=[int(z*den)for z in v];g=gcd(*ns)
            print('Extremizer in 1,z2,z3,z4:',[z//g for z in ns])
    gain=F(2**30,429);results[15]=1-F(400**2)/(gain*F(5,64))
    results['tail']=F(1)
    assert min(results,key=results.get)==13
    print('d15 maximum',results[15],float(results[15]))
    print('best dyadic reciprocal',min(results.values()),'>1/14',min(results.values())>F(1,14))
if __name__=='__main__':
    theorem()
