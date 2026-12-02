"""Sparse discovery of physical-range spectator inequalities; not a proof."""
import argparse,json,time,math
from pathlib import Path
import numpy as np
from scipy import sparse
import cvxpy as cp
from angular_local import beam,annih,create,pair_remove,make_blocks
from general_pair import rel_matrix,four_range
from itertools import combinations

def main():
 ap=argparse.ArgumentParser();ap.add_argument('M',type=int);ap.add_argument('P',type=int)
 ap.add_argument('--general',action='store_true');ap.add_argument('--slacks',action='store_true')
 ap.add_argument('--compressed',action='store_true')
 ap.add_argument('--whiten',action='store_true')
 ap.add_argument('--tol',type=float,default=2e-8);ap.add_argument('--reg',type=float,default=0)
 args=ap.parse_args();M=args.M;P=args.P;start=time.time();assert M>=P+1
 Wg=[[(m,p)for p in range(P+1)for m in range(M+1)if m+p==T]for T in range(M+P+1)]
 if args.general:
  Rg=[[(a,b,p)for p in range(P+1)for a in range(M+1)for b in range(a+1,M+1)if a+b+p==T]for T in range(2*M+P)]
 else:Rg=[[(ell,p)for p in range(P+1)for ell in range(M)if ell+p==T]for T in range(M+P)]
 rotations=[]
 for T,g in enumerate(Rg):
  if args.compressed and args.general and g:
   originals=[sum(1<<a for a in ss)for ss in combinations(range(M+1),4)if sum(ss)==T+1]
   lift=np.zeros((len(g),len(originals)));idx={s:i for i,s in enumerate(g)}
   for j,mask in enumerate(originals):
    for p in range(P+1):
     for rem,v in pair_remove(mask,p):
      ab=tuple(i for i in range(M+1)if rem>>i&1)
      if (*ab,p)in idx:lift[idx[*ab,p],j]+=v
   if lift.size:
    u,s,_=np.linalg.svd(lift,full_matrices=False);rotations.append(u[:,s>1e-11])
   else:rotations.append(np.zeros((len(g),0)))
  else:rotations.append(np.eye(len(g)))
 nvar=P+1;indices=[]
 for groups in [Wg,[range(U.shape[1])for U in rotations]]:
  ids=[]
  for g in groups:
   table=np.empty((len(g),len(g)),int)
   for i in range(len(g)):
    for j in range(i,len(g)):table[i,j]=table[j,i]=nvar;nvar+=1
   ids.append(table)
  indices.append(ids)
 wi,ri=indices
 x=cp.Variable(nvar);constraints=[x[:P+1]>=0];sizes=[]
 blocks=make_blocks(M,P,4)
 def linear_psd(terms,n,base=None):
  rows=[];cols=[];values=[]
  for ind,mat in terms:
   flat=mat.reshape(-1,order='F');nz=np.flatnonzero(abs(flat)>2e-13)
   rows.extend(nz);cols.extend([ind]*len(nz));values.extend(flat[nz])
  A=sparse.csc_matrix((values,(rows,cols)),shape=(n*n,nvar))
  expr=cp.reshape(A@x,(n,n),order='F')
  if base is not None:expr=expr+base
  constraints.append(expr>>0);sizes.append(n)
 for num,(label,states,Z,err) in enumerate(blocks):
  size=len(states);rank=Z.shape[1];terms=[];idx={s:i for i,s in enumerate(states)}
  for p in range(P+1):
   Zp=Z[[i for i,(mask,t)in enumerate(states)if t==p],:];terms.append((p,Zp.T@Zp))
  for T,g in enumerate(Wg):
   for i,(a,pa) in enumerate(g):
    for j in range(i,len(g)):
     b,pb=g[j];mat=np.zeros((rank,rank))
     for col,(mask,p)in enumerate(states):
      if p!=pb:continue
      mm,s=annih(mask,b)
      if not s:continue
      mm,t=create(mm,a)
      if t and (mm,pa)in idx:mat+=s*t*np.outer(Z[idx[mm,pa]],Z[col])
     if i!=j:mat=mat+mat.T
     if np.max(abs(mat),initial=0)>2e-13:terms.append((wi[T][i,j],-mat))
  for T,g in enumerate(Rg):
   Bs=[];allout=set();removed=[]
   for item in g:
    cols=[]
    for mask,p0 in states:
     if p0!=item[-1]:vs=[]
     elif args.general:
      a,b,p=item;mm,s=annih(mask,a)
      if s:
       mm,t=annih(mm,b);vs=[(mm,s*t)]if t else[]
      else:vs=[]
     else:vs=pair_remove(mask,item[0])
     cols.append(vs);allout.update(mm for mm,v in vs)
    removed.append(cols)
   oi={v:i for i,v in enumerate(sorted(allout))}
   for cols in removed:
    B=np.zeros((len(oi),rank))
    for col,vs in enumerate(cols):
     for mm,a in vs:B[oi[mm]]+=a*Z[col]
    Bs.append(B)
   if args.compressed and args.general:
    rot=rotations[T]
    Bs=list(np.einsum('ij,ikl->jkl',rot,np.array(Bs)))if Bs else[]
   for i,B in enumerate(Bs):
    for j in range(i,len(Bs)):
     mat=B.T@Bs[j]
     if i!=j:mat=mat+mat.T
     if np.max(abs(mat),initial=0)>2e-13:terms.append((ri[T][i,j],mat))
  linear_psd(terms,rank)
  if num%30==0:print('assembled',num,'/',len(blocks),'seconds',time.time()-start,flush=True)
 objective=cp.sum(x[:P+1]);slackvars=[];qduals=[]
 for q in range(M+P+1):
  if q in[0,1,3]:continue
  row=np.zeros(nvar)
  for T in range(q,M+P+1):
   v=np.array([beam(T,p,q)for m,p in Wg[T]])
   for i in range(len(v)):
    for j in range(i,len(v)):row[wi[T][i,j]]+=(2/3)*v[i]*v[j]*(1 if i==j else 2)
  target=-(3*q-1)*(-.5)**q
  if args.slacks:
   z=cp.Variable(nonneg=True);slackvars.append((q,z))
   price=1.5*3.**q/(math.comb(q,(q+1)//3)*2.**(q-(q+1)//3))
   objective+=price*z;con=row@x+z>=target
  else:con=row@x>=target
  constraints.append(con);qduals.append((q,con))
 if args.general:
  for D in range(1,len(Rg)):
   Z=four_range(D)
   if not Z.shape[1]:continue
   terms=[];base=np.outer(Z[0],Z[0])
   Us=[rotations[T].T@rel_matrix(Rg[T],D)@Z for T in range(D,len(Rg))]
   if args.whiten:
    metric=base+sum((.5*U.T@U for U in Us),start=np.zeros_like(base))
    vals,vecs=np.linalg.eigh(metric);keep=vals>1e-13*max(1,vals[-1])
    V=vecs[:,keep]/np.sqrt(vals[keep]);base=V.T@base@V;Us=[U@V for U in Us]
   for T,U in zip(range(D,len(Rg)),Us):
    for i in range(U.shape[0]):
     for j in range(i,U.shape[0]):
      mat=-.5*np.outer(U[i],U[j])
      if i!=j:mat=mat+mat.T
      if np.max(abs(mat),initial=0)>2e-13:terms.append((ri[T][i,j],mat))
   linear_psd(terms,base.shape[0],base)
 else:
  for q in range(4,M+P,2):
   row=np.zeros(nvar)
   for T in range(q,M+P):
    v=np.array([beam(T,p,q,.5)for ell,p in Rg[T]])
    for i in range(len(v)):
     for j in range(i,len(v)):row[ri[T][i,j]]+=.5*v[i]*v[j]*(1 if i==j else 2)
   constraints.append(row@x<=1)
 if args.reg:objective+=args.reg*cp.sum_squares(x[P+1:])
 prob=cp.Problem(cp.Minimize(objective),constraints)
 print('solving',nvar,'variables',len(sizes),'blocks max',max(sizes),'assembly seconds',time.time()-start,flush=True)
 prob.solve(solver='CLARABEL',tol_gap_abs=args.tol,tol_feas=args.tol,tol_gap_rel=args.tol,max_iter=150,verbose=False)
 tail=sum(1.5*(3*q-1)*2.**(-q)*3.**q/(math.comb(q,(q+1)//3)*2.**(q-(q+1)//3))for q in range(M+P+1 if(M+P)%2==0 else M+P+2,151,2))
 out=dict(M=M,P=P,general=args.general,slacks=args.slacks,status=prob.status,cost=float(prob.value),tail=tail,
  gap=float(1-prob.value-tail),seconds=time.time()-start,solve_time=prob.solver_stats.solve_time,
  variables=nvar,blocks=len(sizes),largest_block=max(sizes),local_blocks=len(blocks),local_largest=max(Z.shape[1]for _,_,Z,_ in blocks),
  h=x.value[:P+1].tolist(),W=[x.value[inds].tolist()for inds in wi],R=[(U@x.value[inds]@U.T).tolist()for U,inds in zip(rotations,ri)],
  qduals={q:float(con.dual_value)for q,con in qduals},slack_values={q:float(z.value)for q,z in slackvars})
 name='data/opt_M%d_P%d_%s%s%s%s.json'%(M,P,'general'if args.general else'contact','_slack'if args.slacks else'','_compressed'if args.compressed else'','_whiten'if args.whiten else'')
 Path(name).write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps({k:v for k,v in out.items()if k not in['W','R']},indent=2),flush=True)
if __name__=='__main__':main()
