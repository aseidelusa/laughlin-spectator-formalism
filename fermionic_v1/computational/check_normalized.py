"""Independent normalized-Fock checks. Floating diagnostics, not certificates."""
import json,time,math
import numpy as np
from scipy.linalg import null_space
from compact_exact import slaters,occ,local_matrix,highest,four_blocks,F,factmask
from verify_compact import read
from angular_local import pair_remove,annih,create
from itertools import combinations
from pathlib import Path

def remove(mask,seq):
 sign=1
 for m in seq:
  mask,s=annih(mask,m)
  if not s:return None,0
  sign*=s
 return mask,sign
def pairmat(states,p):
 target=sorted({rem for mask in states for rem,v in pair_remove(mask,p)})
 idx={m:i for i,m in enumerate(target)};B=np.zeros((len(target),len(states)))
 for j,mask in enumerate(states):
  for rem,v in pair_remove(mask,p):B[idx[rem],j]+=v
 return target,B
def raise_matrix(states,nextstates):
 idx={s:i for i,s in enumerate(nextstates)};A=np.zeros((len(nextstates),len(states)))
 for j,mask in enumerate(states):
  for m in occ(mask):
   rem,s=annih(mask,m);rem,t=create(rem,m+1)
   if t:A[idx[rem],j]+=s*t*math.sqrt(m+1)/2
 return A
def double_contact(states):
 L=sum(occ(states[0]));B=np.zeros((L-1,len(states)))
 for j,mask in enumerate(states):
  for p in range(L-1):
   for rem,v in pair_remove(mask,p):
    for zero,w in pair_remove(rem,L-2-p):
     if zero==0:B[p,j]+=v*w
 return B.T@B

start=time.time();a,M,P,W,Y,h=read('data/compact_M10_P8.json')
Wf=[]
for T,A in enumerate(W):
 g=[(m,p)for p in range(P+1)for m in range(M+1)if m+p==T]
 sig=np.sqrt([math.factorial(m)*math.factorial(p)*2**p for m,p in g])
 Wf.append(np.array(A,float)/sig[:,None]/sig[None,:])
Yf=[]
for T,A in enumerate(Y):
 st=slaters(4,T+1,M);sig=np.sqrt([float(factmask(s))for s in st])
 Yf.append(np.array(A,float)/sig[:,None]/sig[None,:]if len(st)and A else np.zeros((0,0)))
errors=[]
for N,L in[(2,5),(3,9),(4,13),(4,20),(5,20),(6,25),(7,34),(8,40)]:
 st=slaters(N,L,M);A=np.zeros((len(st),len(st)))
 for p in range(P+1):
  _,D=pairmat(st,p);A+=float(h[p])*(D.T@D)
 for T,WW in enumerate(Wf):
  g=[(m,p)for p in range(P+1)for m in range(M+1)if m+p==T];out={};cs=[]
  for m,p in g:
   rows=[]
   for col,mask in enumerate(st):
    for rem,v in pair_remove(mask,p):
     rem,s=annih(rem,m)
     if s:rows.append((rem,col,s*v));out.setdefault(rem,len(out))
   cs.append(rows)
  Bs=[]
  for rows in cs:
   B=np.zeros((len(out),len(st)))
   for rem,j,v in rows:B[out[rem],j]+=v
   Bs.append(B)
  for i,B in enumerate(Bs):
   for j,C in enumerate(Bs):A-=WW[i,j]*(B.T@C)
 for T,YY in enumerate(Yf):
  if not YY.size:continue
  quads=slaters(4,T+1,M);out={};rows=[]
  for quad in quads:
   r=[]
   for j,mask in enumerate(st):
    if mask&quad==quad:
     rem,s=remove(mask,occ(quad));r.append((rem,j,s));out.setdefault(rem,len(out))
   rows.append(r)
  Bs=[]
  for rr in rows:
   B=np.zeros((len(out),len(st)))
   for rem,j,s in rr:B[out[rem],j]=s
   Bs.append(B)
  for i,B in enumerate(Bs):
   for j,C in enumerate(Bs):A+=YY[i,j]*(B.T@C)
 raw=np.array(local_matrix(M,P,N-2,L-1,W,Y,h),float)
 sig=np.sqrt([float(factmask(s))for s in st]);ref=raw/sig[:,None]/sig[None,:]
 errors.append(dict(N=N,L=L,relative_error=float(np.linalg.norm(A-ref)/max(1,np.linalg.norm(ref)))))
fourdict=dict(four_blocks(M,P,Y));fourerrors=[]
for L in[6,10,14,18,20,22,26,28]:
 st=slaters(4,L);prev=slaters(4,L-1)
 B=raise_matrix(prev,st).T if prev else np.zeros((0,len(st)))
 Z=null_space(B);initial=Z.copy();A=Z.T@double_contact(st)@Z
 for T in range(L,len(Y)+1):
  active=slaters(4,T,M);idx={s:i for i,s in enumerate(st)};U=Z[[idx[s]for s in active]]
  if Yf[T-1].size:A-=.5*(U.T@Yf[T-1]@U)
  if T<len(Y):
   nex=slaters(4,T+1);Z=raise_matrix(st,nex)@Z/math.sqrt(T-L+1);st=nex
 st0,Zraw=highest(L);sig=np.sqrt([float(factmask(s))for s in st0])
 basis=np.array(Zraw,float)*sig[:,None];coords=np.linalg.lstsq(basis,initial,rcond=None)[0]
 ref=coords.T@np.array(fourdict[L],float)@coords
 fourerrors.append(dict(L=L,relative_error=float(np.linalg.norm(A-ref)/max(1,np.linalg.norm(ref)))))
assert max(e['relative_error']for e in errors)<1e-10
assert max(e['relative_error']for e in fourerrors)<1e-9
out=dict(status='PASS',local=errors,four=fourerrors,seconds=time.time()-start)
Path('data/normalization_checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
