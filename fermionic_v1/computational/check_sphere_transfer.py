"""Finite-flux diagnostics for the analytic contact-allowance transfer lemma.
This is not a uniform certificate or an explicit flux-threshold proof.
"""
import numpy as np,json,math,time
from scipy.linalg import eigh
from itertools import combinations
from pathlib import Path
from compact_exact import slaters,highest,occ,remove_pair,annih
from angular_local import create
from verify_compact import read

def w(m,Q):
 return math.factorial(m)/math.prod(1-r/Q for r in range(m))
def v(p,Q):
 return 2**p*math.factorial(p)/math.prod(1-s/(2*Q)for s in range(2,p+2))
def forms(states,Q):
 rows={};double={};L=sum(occ(states[0]))
 for j,mask in enumerate(states):
  for a,b in combinations(occ(mask),2):
   rem,s=remove_pair(mask,a,b);p=a+b-1;c,d=occ(rem);ell=c+d-1
   row=rows.setdefault((rem,p),np.zeros(len(states)));row[j]+=s*(a-b)/2**p
   row=double.setdefault((p,ell),np.zeros(len(states)));row[j]+=s*(a-b)*(c-d)/2**(p+ell)
 H=np.zeros((len(states),len(states)));F4=H.copy()
 for (rem,p),r in rows.items():H+=math.prod(w(m,Q)for m in occ(rem))*v(p,Q)*np.outer(r,r)
 for (p,ell),r in double.items():F4+=v(p,Q)*v(ell,Q)*np.outer(r,r)
 return H,F4
def raise_q(states,Z,Q):
 L=sum(occ(states[0]));nex=slaters(4,L+1);idx={m:i for i,m in enumerate(nex)};out=np.zeros((len(nex),Z.shape[1]))
 for mask,r in zip(states,Z):
  for a in occ(mask):
   rem,s=annih(mask,a);rem,t=create(rem,a+1)
   if t:out[idx[rem]]+=s*t*(1-a/Q)/2*r
 return nex,out
def epsilon(Q,M,P,Y):
 records=[];worst=0
 for L in range(6,len(Y)+1):
  states,Zr=highest(L)
  if not Zr or not Zr[0]:continue
  Z=np.array(Zr,float);H,F4=forms(states,Q);H=Z.T@H@Z;A=Z.T@F4@Z
  metric=np.sqrt([math.prod(w(m,Q)for m in occ(s))for s in states])
  _,R=np.linalg.qr(metric[:,None]*Z);C=np.linalg.inv(R)
  pref=(2*Q-1)/(4*Q-2*L+1);factor=1.
  for T in range(L,len(Y)+1):
   if Y[T-1]:
    idx={s:i for i,s in enumerate(states)};U=Z[[idx[s]for s in slaters(4,T,M)]]
    A-=pref/factor*(U.T@np.array(Y[T-1],float)@U)
   if T<len(Y):
    states,Z=raise_q(states,Z,Q);k=T-L+1;factor*=k*(1-(2*L+k-1)/(4*Q))
  H=C.T@H@C;A=C.T@A@C;H=(H+H.T)/2;A=(A+A.T)/2
  vals,vecs=eigh(H);keep=vals>1e-7;B=vecs[:,keep]/np.sqrt(vals[keep])
  low=float(eigh(B.T@A@B,eigvals_only=True)[0])if np.any(keep)else 0
  eps=max(0,-low);worst=max(worst,eps);records.append(dict(L=L,epsilon=eps))
 return dict(Q=Q,epsilon=worst,Q_times_epsilon=Q*worst,blocks=records)

start=time.time();a,M,P,W,Y,h=read('data/compact_M10_P8.json')
data=[epsilon(Q,M,P,Y)for Q in[1000,10000,100000]]
out=dict(kind='floating diagnostics only',data=data,seconds=time.time()-start)
Path('data/sphere_transfer_diagnostics.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({**out,'data':[{k:v for k,v in r.items()if k!='blocks'}for r in data]},indent=2))
