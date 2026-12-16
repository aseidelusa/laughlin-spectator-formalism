"""One-Laguerre-polynomial frame and tail bounds for the F11 transfer."""
from fractions import Fraction as F
from math import factorial


def negexp(v):
    return 1/sum(v**j/factorial(j) for j in range(250))


def enclosure(kappa,X):
    K=26
    q=F(5,8)
    assert 2*F('3.14159')**2 >= X*kappa**2
    assert X >= K*(q+1/q)**2
    assert (1-F(2,5))**2*X >= 4*K*q*q
    # (-1)^n n! L_n(X) by its integer polynomial recurrence.
    previous,current=1,X-1
    for n in range(1,K):
        previous,current=current,(X-2*n-1)*current-n*n*previous
    assert current>0
    all_aliases=2*current/factorial(K)*negexp(X/2)/(1-negexp(3*X/5))
    four=all_aliases/(1-q**4)
    active=all_aliases*q**(2*(K-10))/(1-q*q)
    low=all_aliases*q**2
    # Pair-grid argument is half the ordinary one.
    pair=X*negexp(X/4)/(1-4*negexp(3*X/4))
    # For q>=39, sqrt(q+1)<=(q+1)/6.
    extra=F(3,2)*kappa*40**3 * F(1,2**39)/(1-F(54,100))
    assert F(41,40)**3/2<F(54,100)
    return max(four,active),low,pair,extra


def results(hcost,delta,eta,gamma):
    for kap,x0,target in [(F(357,1000),F('154.878'),gamma),
                          (F(773,2000),F('132.138'),F(6,25))]:
        defect,low,pair,extra=enclosure(kap,x0)
        physical=gamma+9*eta-defect*hcost-low*delta-pair-extra
        projector=physical/(1+pair)
        print('kappa',kap,'B-1 <',float(defect),'Pauli packet defect <',float(low),'pair defect <',float(pair),'large q extra <',float(extra))
        print('physical and normalized gap lower bounds, floor picounits:',physical*10**12//1,projector*10**12//1)
        assert projector > target


if __name__=='__main__':
    results(F('0.757164'),F('.001181'),F(1,2**21),F('.2416561893'))
