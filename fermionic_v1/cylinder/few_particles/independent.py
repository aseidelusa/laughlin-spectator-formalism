"""Independent single-integer determinant reconstruction, inertia, and tail proof."""
from fractions import Fraction as F
from itertools import accumulate
from math import factorial,prod

if not __debug__: raise RuntimeError('Use Python with assertions enabled')


def bareiss(A, negative_pivots=False):
    A=[row[:] for row in A]; last=1; signs=[]
    for k in range(len(A)-1):
        q=A[k][k];assert q
        signs.append(q*last<0)
        for i in range(k+1,len(A)):
            for j in range(k+1,len(A)):
                num=A[i][j]*q-A[i][k]*A[k][j]
                v,rem=divmod(num,last);assert rem==0
                A[i][j]=v
        last=q
    signs.append(A[-1][-1]*last<0)
    return sum(signs) if negative_pivots else A[-1][-1]


def raw(X,Y):
    m=(2*X+Y)//3;n=(X+2*Y)//3;r=2-X%2;s=2-Y%2
    assert 3*m==2*X+Y and 3*n==X+2*Y
    if m*n==0:return 0,0
    e,rem=divmod(m*m+n*n-r*r-s*s,4)
    assert rem==0 and e>=0 and 400*m*n%(r*s)==0
    return e,-400*m*n//(r*s)


def head(arm):
    mod=2 if arm=='other' else 0
    left= -15 if arm=='other' else 0 if arm=='even' else 1
    xs=[x for x in range(left,16)if x%3==mod]
    P=[]
    for x in xs:
        row=[]
        for y in xs:
            e,c=raw(x,y)
            ent={e:c}
            if arm!='other' and y:
                e,c=raw(x,-y);ent[e]=ent.get(e,0)+c*(1 if arm=='even' else -1)
            if x==y:
                r=2-x%2
                ent[0]=ent.get(0,0)+188
                e=2+2*r;ent[e]=ent.get(e,0)+188*(r+2)**2//r**2
            row.append(ent)
        P.append(row)
    return P


def test(arm):
    M=head(arm);n=len(M)
    A0=[[p.get(0,0)for p in row]for row in M]
    neg=bareiss(A0,True)
    # l1 bound from the Leibniz expansion, valid for every degree.
    cap=factorial(n)*prod(max(sum(map(abs,p.values()))for p in row) for row in M)
    b=1<<((2*cap).bit_length())
    A=[[sum(c*b**j for j,c in p.items())for p in row]for row in M]
    y=bareiss(A); coeff=[]
    while y:
        a=y%b
        if a>b//2:a-=b
        assert abs(a)<=cap
        coeff.append(a); y=(y-a)//b
    assert all(a==0 for a in coeff[1::2])
    s=[F(v,coeff[0])*F(4,9)**k for k,v in enumerate(coeff[::2])]
    endpoints=[]
    for _ in range(6):
        s=list(accumulate(s))
        endpoints.append(s[-1]); assert s[-1]>0
    assert min(s)>0
    print(arm,'order',n,'degree',len(coeff)-1,'det(0)',coeff[0],'negative',neg,'min sixth sum',float(min(s)),'endpoint min',float(min(endpoints)))
    return neg


def tails(res):
    B=F(2,3);S=[F(0),F(0)]
    U=[n for n in range(-50,51) if n%3==res]
    for a in U:
        if abs(a)<=15:continue
        for y in U:
            e,c=raw(a,y)
            if not c:continue
            den=F(1)
            for j in (a,y):
                r=2-j%2
                den*=1+F((r+2)**2,r*r)*B**(2+2*r)
            S[int(abs(y)<=15)]+=F(c,400)**2*B**(2*e)/den
    # Number of sites with max(|X|,|Y|)=m is 8m, and |uv|<=m^2.
    # Ratio of consecutive majorants with real exponent <= (52/51)^5 b^5.
    tail=8*51**5*B**(51**2//18-4)/(1-F(52,51)**5*B**5)
    assert tail<F(1,10**14)
    assert S[0]+tail<F(1,400) and S[1]+tail<F(1,200)
    print('residue',res,'tail squares <',[(10**8*(s+tail)).__ceil__()/10**8 for s in S])


if __name__=='__main__':
    assert test('even')+test('odd')==3
    assert test('other')==3
    tails(0);tails(2)
