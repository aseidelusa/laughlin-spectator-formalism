"""Exact scalar arithmetic for the frame lemma and Appendix B."""
from fractions import Fraction as F
from math import factorial as fac, comb, prod

if not __debug__:
    raise SystemExit('Assertions must be enabled.')

def exp_lb(x,n):
    return sum(x**i/fac(i) for i in range(n+1))

def monic_laguerre(n,x):
    a,b=1,x-1
    for j in range(1,n):
        a,b=b,(x-2*j-1)*b-j*j*a
    return F(b,fac(n))

def choose(n,k):
    return comb(n,k) if 0<=k<=n else 0

def main():
    assert exp_lb(F(4),14)>F('54.59') and exp_lb(F(5),16)>F('148.4')
    assert F('3.1415')**2*8>70*F('1.061')**2
    for k,q,x,lam in [(14,F(5,8),70,F(1,5)),(8,F(1,2),64,F(1,8)),(14,F(3,4),64,F(1,8))]:
        assert x>=k*(q+1/q)**2 and x*(1-2*lam)**2>=4*k*q*q
    assert monic_laguerre(14,70)==F(710433345298979779,34749)
    assert monic_laguerre(8,64)==F(99804972589,45)
    assert monic_laguerre(14,64)==F(151212013221005155813,42567525)
    assert monic_laguerre(14,70)/F('148.4')**7<F('.013')
    assert monic_laguerre(8,64)/F('54.59')**8<F('.000029')
    assert monic_laguerre(14,64)/F('54.59')**8<F('.046')
    assert 2*(1+2*F('.013')/((1-F(5,8)**4)*(1-F(1,1000))))<F('2.062')
    assert F('54.59')**6>1000
    eta=2*F('.000029')/((1-F(1,4))*(1-F(1,1000)))
    assert eta<F('.00008')
    beta=[F('.015'),F('.9266'),1-F(11911,65536)]
    zeta=2*F('.046')/(1-F(1,1000))*sum(b/(1-b)*F(3,4)**(2*(14-e)) for e,b in zip((10,12,14),beta))
    assert zeta<F('.8') and (1-max(beta))*(1-zeta)>F('.01') and 1-max(beta)>F(1,14)
    roots=(0,2,4,5,7,8,13,14,22,23)
    g=[sum((-1)**(i-j)*comb(i,j)*(-4)*prod(F(j-z,1-z) for z in roots) for j in range(i+1))for i in range(11)]
    assert g[0]==0 and max(map(abs,g))<15
    eps=2/(1-F(1,1000))*(F(32)/F('54.59')**4
            + F(300*74**10,fac(10))/F('54.59')**12)
    assert eps<F(9,10**6) and F(8292073,774918144)-eps>F(1,94)
    # Original release's two arrays in the order 2,4,5,6,7,8,9.
    rows={0:{5:(-63,97,-123),6:(54,37,-84,-59),7:(287,12,-81,81,-181),8:(-78,67,-21,43,-110,142)},
          2:{3:(107,-92,-83),4:(-90,41,0,-79),5:(429,-117,-74,-122,-61),7:(-5,-38,-86,5,-32,-71,-48)}}
    for ix,(a,cap,mu) in enumerate(zip((2,4,5,6,7,8,9),('1.416','.332','.469','.205','.268','.067','.017'),(36859,3714,58,160,364,114,178))):
        S=F(0)
        for t,js in rows.items():
            for j,row in js.items():
                if ix>=len(row): continue
                K=sum((-1)**i*choose(t,i)*choose(j,a-i)*2**(a-i) for i in range(min(t,a)+1))
                U2=F(comb(t+j,t),comb(t+j,a))*F(2)**(t-a)*F(K**2,3**(t+j))
                S+=F(fac(t),2**t)*U2*F(row[ix]**2,128**2)
        assert S<F(cap) and F(2,3)*eta*S<F(mu,10**6)
    print('PASS: scalar frame <2.062 through 1.061; d0-eps>1/94 with retained D/100 through sqrt(2) pi/8.')
if __name__=='__main__': main()
