"""Exact raw-coordinate four-particle compression and verification utilities."""
from fractions import Fraction as F
from math import factorial,comb,lcm
from functools import lru_cache
from itertools import combinations
from exact_certificate import annih,remove_pair,outer_add,factmask,rational_psd,block_matrix,wg,rg,tail,singleton

@lru_cache(None)
def slaters(k,L,M=None):
 if k==0:return (0,)if L==0 else ()
 M=L if M is None else min(M,L)
 return tuple(sorted(sum(1<<m for m in occ)for occ in combinations(range(M+1),k)if sum(occ)==L))
def occ(mask):return tuple(i for i in range(mask.bit_length())if mask>>i&1)
def remove_subset(mask,sub):
 s=1
 for a in occ(sub):mask,t=annih(mask,a);s*=t
 return mask,s
def create(mask,a):
 if mask>>a&1:return None,0
 return mask|(1<<a),(-1)**((mask&((1<<a)-1)).bit_count())
def zero(n,m=None):return [[F(0)for _ in range(n if m is None else m)]for _ in range(n)]
def fraction_free_psd(matrix):
 denominator=1
 for row in matrix:
  for v in row:denominator=lcm(denominator,v.denominator)
 A=[[int(v*denominator)for v in row]for row in matrix];n=len(A);previous=1;rank=0
 if any(A[i][j]!=A[j][i]for i in range(n)for j in range(i)):return False,0,'nonsymmetric'
 for i in range(n):
  d=A[i][i]
  if d<0:return False,rank,'negative pivot '+str(i)
  if d==0:
   if any(A[i][j]for j in range(i+1,n)):return False,rank,'nonzero zero-pivot row'
   continue
  rank+=1
  for j in range(i+1,n):
   for k in range(j,n):
    v,rem=divmod(d*A[j][k]-A[i][j]*A[i][k],previous)
    if rem:raise ArithmeticError('nonintegral fraction-free elimination')
    A[j][k]=A[k][j]=v
  previous=d
 return True,rank,''
def kernel(A):
 A=[r[:]for r in A];m=len(A);n=len(A[0])if m else 0;row=0;piv=[]
 for col in range(n):
  p=next((i for i in range(row,m)if A[i][col]),None)
  if p is None:continue
  A[row],A[p]=A[p],A[row];d=A[row][col];A[row]=[x/d for x in A[row]]
  for i in range(m):
   if i!=row and A[i][col]:
    d=A[i][col];A[i]=[a-d*b for a,b in zip(A[i],A[row])]
  piv.append(col);row+=1
  if row==m:break
 free=[c for c in range(n)if c not in piv];out=zero(n,len(free))
 for j,c in enumerate(free):
  out[c][j]=F(1)
  for i,p in enumerate(piv):out[p][j]=-A[i][c]
 return out
@lru_cache(None)
def highest(L):
 states=slaters(4,L);prev=slaters(4,L-1);idx={s:i for i,s in enumerate(prev)}
 if not states:return (),[]
 if not prev:return states,[[F(int(i==j))for j in range(len(states))]for i in range(len(states))]
 A=zero(len(prev),len(states))
 for j,mask in enumerate(states):
  for a in occ(mask):
   if not a:continue
   mm,s=annih(mask,a);mm,t=create(mm,a-1)
   if t:A[idx[mm]][j]+=F(s*t*a,2)
 return states,kernel(A)
def raise_com(states,Z):
 if not Z or not Z[0]:return (),[]
 L=sum(occ(states[0]));outstates=slaters(4,L+1);idx={s:i for i,s in enumerate(outstates)}
 out=zero(len(outstates),len(Z[0]))
 for mask,row in zip(states,Z):
  for a in occ(mask):
   mm,s=annih(mask,a);mm,t=create(mm,a+1)
   if t:
    v=out[idx[mm]]
    for j,c in enumerate(row):v[j]+=F(s*t,2)*c
 return outstates,out
def congruence(A,Z):
 if not Z or not Z[0]:return []
 d=len(Z[0]);out=zero(d)
 AZ=[[sum(A[i][j]*Z[j][b]for j in range(len(A)))for b in range(d)]for i in range(len(A))]
 for a in range(d):
  for b in range(d):out[a][b]=sum(Z[i][a]*AZ[i][b]for i in range(len(A)))
 return out
def full_pair_forms(states):
 # Map four particles to two normalized V1 tags, in raw tag coordinates.
 rows={};L=sum(occ(states[0]))
 for col,mask in enumerate(states):
  oo=occ(mask)
  for a,b in combinations(oo,2):
   rem,s=remove_pair(mask,a,b);c,d=occ(rem);p=a+b-1;l=c+d-1
   row=rows.setdefault((p,l),{})
   row[col]=row.get(col,F(0))+F(s*(a-b)*(c-d),2**(p+l))
 A=zero(len(states))
 for (p,l),v in rows.items():outer_add(A,v,v,2**(p+l)*factorial(p)*factorial(l))
 return A
def source_identity_forms(states,P):
 # Sum of retained tagged-pair amplitudes, with two other active spectators.
 rows={}
 for col,mask in enumerate(states):
  for a,b in combinations(occ(mask),2):
   p=a+b-1
   if p>P:continue
   rem,s=remove_pair(mask,a,b)
   rows.setdefault((rem,p),{})[col]=F(s*(a-b),2**p)
 A=zero(len(states))
 for (rem,p),v in rows.items():outer_add(A,v,v,factmask(rem)*2**p*factorial(p))
 return A
def general_groups(M,P):
 return [[(a,b,p)for p in range(P+1)for a in range(M+1)for b in range(a+1,M+1)if a+b+p==T]for T in range(2*M+P)]
def compress_general(M,P,QR):
 Ys=[]
 for T,g in enumerate(general_groups(M,P)):
  states=slaters(4,T+1,M);idx={t:i for i,t in enumerate(g)};L=zero(len(g),len(states))
  for j,mask in enumerate(states):
   for a,b in combinations(occ(mask),2):
    p=a+b-1
    if p>P:continue
    rem,s=remove_pair(mask,a,b);c,d=occ(rem)
    L[idx[c,d,p]][j]+=F(s*(a-b),2**p)
  Ys.append(congruence(QR[T],L)if g and states else [])
 return Ys
def local_matrix(M,P,k,D,W,Y,h):
 emptyR=[zero(len(g))for g in rg(M,P)]
 A=block_matrix(M,P,k,D,W,emptyR,h)
 states=slaters(k+2,D+1,M);rows={}
 if not states:return []
 if not A:A=zero(len(states))
 for col,mask in enumerate(states):
  for subocc in combinations(occ(mask),4):
   T=sum(subocc)-1
   if not 0<=T<len(Y)or not Y[T]:continue
   sub=sum(1<<m for m in subocc);rem,s=remove_subset(mask,sub)
   rows.setdefault((T,rem),{}).setdefault(sub,{})[col]=F(s)
 for (T,rem),vs in rows.items():
  idx={s:i for i,s in enumerate(slaters(4,T+1,M))};fac=factmask(rem)
  for a,v in vs.items():
   for b,w in vs.items():outer_add(A,v,w,fac*Y[T][idx[a]][idx[b]])
 return A
def four_blocks(M,P,Y,strict=F(0)):
 # Twirl of a raw four-body seed has total mass factor 1/2.
 for L in range(6,len(Y)+1):
  states,Z=highest(L)
  if not Z or not Z[0]:continue
  A=congruence(full_pair_forms(states),Z)
  for T in range(L,len(Y)+1):
   if Y[T-1]:
    idx={s:i for i,s in enumerate(states)};active=slaters(4,T,M)
    U=[Z[idx[s]]for s in active]
    YY=Y[T-1]
    if strict:
     G=source_identity_forms(active,P)
     YY=[[a+strict*b for a,b in zip(ar,br)]for ar,br in zip(YY,G)]
    B=congruence(YY,U);fac=F(1,2*factorial(T-L))
    for i in range(len(A)):
     for j in range(len(A)):A[i][j]-=fac*B[i][j]
   if T<len(Y):states,Z=raise_com(states,Z)
  yield L,A
