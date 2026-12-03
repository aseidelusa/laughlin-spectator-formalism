"""The 32-entry hand worksheet for the grid-128 proof. Place next to worksheet.py.

For the repository layout: python3 -B -S grid128_boxes.py ../fields/two_field_release
"""
from pathlib import Path
from fractions import Fraction as Q
from math import factorial
import sys
if len(sys.argv)>1:
    sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
import worksheet as P

TABLE = {
    5:(1,[4],[1]), 7:(1,[4],[4]), 8:(1,[4],[2]), 9:(1,[4,5],[3,-1,3]),
    10:(1,[5],[2]), 11:(2,[5,3,6],[4,2,0,7,-1,4]), 12:(4,[5,5],[11,-5,7]),
    13:(16,[5,4,1,8],[8,-2,-1,-2,11,0,6,18,5,14]),
    14:(1,[5,3,-1],[3,-1,0,3,0,3]),
}

def check():
    for d,(k,e,C) in TABLE.items():
        n=len(e)
        monomials = [[0]*i+[Q(-1,2)**i] for i in [0]+list(range(2,n+1))] # x=-z/2
        Y = [P.evaluations(d,poly) for poly in monomials]
        Y = [[x-z for x,z in zip(a,b)] for a,b in zip(Y,Y[1:])]+[Y[-1]]
        Y = [[x/Q(2)**p for x in row] for p,row in zip(e,Y)]
        if d==13:
            A,B,H,J=Y
            Y=[J,B,[a-Q(3,4)*b for a,b in zip(A,B)],[h+4*j for h,j in zip(H,J)]]
        M = [[a*Q(k,factorial(d)) for a in row] for row in P.matrix(d,Y)]
        B = [[round(x) for x in row] for row in M]
        assert all(abs(a-b)<=Q(1,2) for row,r in zip(M,B) for a,b in zip(row,r))
        assert C==[B[i][j] for i in range(n) for j in range(i,n)]
        w = [2,2,1,2] if d==13 else [1]*n
        r=[2*(w[i]*B[i][i]-sum(abs(B[i][j])*w[j] for j in range(n) if j!=i))-sum(w)
           for i in range(n)]
        assert min(r)>0
        print('degree',d,'upper triangle',C,'row margins',r)
    assert sum(len(c) for _,_,c in TABLE.values())==32
    print('All enclosures and strict weighted row comparisons passed.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run with assertions enabled.')
    check()
