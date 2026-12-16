"""Exact endpoint Schur tests on the archived data."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'checks'))
import middle as m
from arith import *
f,nodes=m.load()
T=1
k=rat(7,10)
chs=m.channels(f)
tau,G,d=nodes[0]
C=[[tau*v for v in row]for row in m.correction(k,T,chs)]
u=iter(m.head(k,T,C,G,d))
X=[x for x in range(-31,32) if (x+1)%3==0 and x not in (-4,-1,2)]
a={}
for i,x in enumerate(X):
    for y in X[:i+1]:
        t=next(u)
        a[x,y]=a[y,x]=Ball(t*(BASE//m.Q),(t+2)*(BASE//m.Q))
def absolute(z):return Ball(max(0,z.lo,-z.hi),max(-z.lo,z.hi))
def comparison(A):
    return [[v if i==j else -absolute(v)for j,v in enumerate(row)] for i,row in enumerate(A)]
def eliminate(A):
    assert A[0][0].lo>0
    return [[v-row[0]*A[0][j]/A[0][0] for j,v in enumerate(row)if j]for row in A[1:]]
def pd(A):
    for i in range(len(A)):
        if A[0][0].hi<0:return False
        A=eliminate(A)
    return True
X.sort(key=abs)
A=[[a[x,y] for y in X]for x in X]
for h in range(9):
    result=pd(comparison(A))
    print(h,X[:h],result)
    assert result==(h==8)
    A=eliminate(A)

# Explicit negative directions of the comparison matrices, with at most
# four nonzero entries, in the original order after central elimination.
dirs=[
 ([-7,-10,-13],[1,2,2]),
 ([-7,8,-10],[1,1,1]),
 ([8,14,-16],[1,2,2]),
 ([-10,11,-16],[1,1,1]),
 ([11,-16,17,20],[1]*4),
 ([14,-16,-19,20],[1,1,2,2]),
 ([14,-16,-19,20],[1]*4),
 ([-16,-19,20],[1,1,1])]
S=[[a[x,y] for y in X]for x in X]
for h,(sites,v) in enumerate(dirs):
    I=[X[h:].index(i) for i in sites]
    diag=sum(S[i][i]*x*x for i,x in zip(I,v))
    off=sum(absolute(S[i][j])*x*y for i,x in zip(I,v)for j,y in zip(I,v)if i!=j)
    up=-(-diag).floor(10**6)
    low=off.floor(10**6)
    assert up<low
    print('short',h,'diag ceiling',up,'offdiagonal floor',low)
    S=eliminate(S)
