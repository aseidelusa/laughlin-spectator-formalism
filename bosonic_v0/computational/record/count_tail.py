"""All local particle counts above the tested heads, by discrete convexity."""
from fractions import Fraction as F
from record import read_record

def poisson_floor(x,d,den=10**9):
    # exp(x) first 65 terms. First omitted term and geometric tail.
    term=F(1); S=F(1); residue=[F(0) for r in range(d)];residue[0]=1
    for n in range(1,65):
        term*=F(x,n); S+=term;residue[n%d]+=term
    R=term*F(x,65)/(1-F(x,66))
    return [F((den*S_r/(S+R))//1,den)for S_r in residue]

def check(verbose=True):
    outputs=[]
    for polygon in read_record():
        d,K=polygon['d'],polygon['K']
        masses=poisson_floor(polygon['x'],d)
        m=min(masses)
        assert m>0 and 2*(K+1)*m>1
        if verbose: print(f'd={d}, K={K} lower mass billionths:',*[int(w*10**9)for w in masses])
        for j,(a,h,ell) in enumerate(zip(polygon['amin'],polygon['h'],polygon['ell'])):
            assert 0<a<=min(polygon['alpha'][j])
            table=[]
            for r,w in enumerate(masses):
                D=ell[r]
                A=a*m*(2*w-m);B=-a*w+D-h/K; C=(K-1)*D+h/K; Z=K*(K-1)*D
                def residual(k): return A*k*k+B*k+C+Z/(k-K)
                def slope(k):return A*(2*k+1)+B-Z/((k-K)*(k+1-K))
                assert A>0 and Z>=0
                k=K+1
                while slope(k)<0:k+=1
                assert (k==K+1 or slope(k-1)<0) and slope(k)>=0 and residual(k)>0
                assert residual(k)==F(k*(k-1),k-K)*D+a*(k*(2*k*m-1)*w-(k*m)**2)-F(k-1,K)*h
                table.append((k,residual(k)))
            q=min(x for k,x in table);floor=q*10**9//1
            assert floor>0
            if verbose:print(f'd={d},tag={j}, minimizing counts:',*(k for k,x in table),'min residual billionths >=',floor)
            outputs.append(([k for k,x in table],floor))
    assert outputs == [
        ([14,14,11,10,9,9,10,11],531),
        ([14,14,11,10,9,9,10,11],775),
        ([6,6,6],1013),
    ]
    return outputs
if __name__=='__main__': check()
