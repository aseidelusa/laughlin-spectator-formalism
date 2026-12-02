"""Physical-range local comparison with unrestricted spectator-pair channels.

The pair kernel is constrained only after twirling and compressing to the
four-particle physical range. No positivity of that kernel is assumed.
Floating-point discovery. See report for the uniform lifting theorem.
"""
import itertools,math,json,sys,time
import numpy as np
import cvxpy as cp
from angular_local import beam,annih,create,pair_remove,make_blocks

def rel_matrix(states,D):
    # states=(a<b,p), total degree T; columns r odd, g-degree D-r,
    # overall COM degree T-D. All modes are canonical.
    cols=list(range(1,D+1,2));U=np.zeros((len(states),len(cols)))
    for i,(a,b,p) in enumerate(states):
        T=a+b+p
        for j,r in enumerate(cols):
            if r>a+b or D>T:continue
            U[i,j]=math.sqrt(2)*beam(a+b,b,r,.5)*beam(T-r,p,D-r,.5)
    return U

def four_range(D):
    states=[(a,b,D-a-b) for a in range(D+1) for b in range(a+1,D-a+1)]
    idx={s:i for i,s in enumerate(states)}
    originals=[t for t in itertools.combinations(range(D+2),4) if sum(t)==D+1]
    L=np.zeros((len(states),len(originals)))
    for j,t in enumerate(originals):
        mask=sum(1<<m for m in t)
        for p in range(D+1):
            for rem,v in pair_remove(mask,p):
                ab=tuple(m for m in t if rem>>m&1)
                if len(ab)==2 and (*ab,p) in idx:L[idx[*ab,p],j]+=v
    R=rel_matrix(states,D).T@L
    if not R.size:return np.zeros((len(range(1,D+1,2)),0))
    u,s,v=np.linalg.svd(R,full_matrices=False)
    return u[:,s>1e-10*max(1,s[0])]

def solve(M=5,P=3,physical=4):
    start=time.time();assert M>=P+1
    wg=[[(m,p) for p in range(P+1) for m in range(M+1) if m+p==T] for T in range(M+P+1)]
    rg=[[(a,b,p) for p in range(P+1) for a in range(M+1) for b in range(a+1,M+1) if a+b+p==T]
        for T in range(2*M+P)]
    W=[cp.Variable((len(g),len(g)),symmetric=True) for g in wg]
    R=[cp.Variable((len(g),len(g)),symmetric=True) if g else None for g in rg]
    h=cp.Variable(P+1,nonneg=True);cons=[];blocks=make_blocks(M,P,physical)
    for label,states,Z,err in blocks:
        idx={v:i for i,v in enumerate(states)};size=len(states)
        expr=Z.T@cp.diag(cp.hstack([h[p] for mask,p in states]))@Z
        for T,g in enumerate(wg):
            for i,(a,pa) in enumerate(g):
                for j,(b,pb) in enumerate(g):
                    mat=np.zeros((size,size))
                    for col,(mask,p) in enumerate(states):
                        if p!=pb:continue
                        m,s=annih(mask,b)
                        if not s:continue
                        m,t=create(m,a)
                        if t and (m,pa) in idx:mat[idx[m,pa],col]=s*t
                    mat=Z.T@mat@Z
                    if np.max(np.abs(mat),initial=0)>1e-12:expr-=W[T][i,j]*mat
        for T,g in enumerate(rg):
            if not g:continue
            removed=[];allout=set()
            for a,b,p in g:
                cols=[]
                for mask,p0 in states:
                    if p0!=p:cols.append([]);continue
                    mm,s=annih(mask,a)
                    if not s:cols.append([]);continue
                    mm,t=annih(mm,b)
                    vs=[(mm,s*t)] if t else [];cols.append(vs);allout.update(m for m,v in vs)
                removed.append(cols)
            oi={v:i for i,v in enumerate(sorted(allout))};Bs=[]
            for cols in removed:
                B=np.zeros((len(oi),size))
                for col,vs in enumerate(cols):
                    for mm,a in vs:B[oi[mm],col]+=a
                Bs.append(B@Z)
            for i,B in enumerate(Bs):
                for j,V in enumerate(Bs):
                    mat=B.T@V
                    if np.max(np.abs(mat),initial=0)>1e-12:expr+=R[T][i,j]*mat
        cons.append(expr>>0)
    for q in range(M+P+1):
        if q in [0,1,3]:continue
        s=0
        for T in range(q,M+P+1):
            v=np.array([beam(T,p,q) for m,p in wg[T]])
            s+=cp.sum(cp.multiply(np.outer(v,v),W[T]))*2/3
        cons.append(s>=-(3*q-1)*(-.5)**q)
    four=[]
    for D in range(1,len(rg)):
        Z=four_range(D)
        if not Z.shape[1]:continue
        expr=np.outer(Z[0,:],Z[0,:])
        for T in range(D,len(rg)):
            if not rg[T]:continue
            U=rel_matrix(rg[T],D)@Z
            if np.max(np.abs(U),initial=0)>1e-12:expr=expr-.5*(U.T@R[T]@U)
        cons.append(expr>>0);four.append((D,Z.shape[1]))
    prob=cp.Problem(cp.Minimize(cp.sum(h)),cons)
    prob.solve(solver='CLARABEL',tol_gap_abs=1e-7,tol_feas=1e-7,tol_gap_rel=1e-7,max_iter=150)
    tail=sum(1.5*(3*q-1)*2.**(-q)*3.**q/(math.comb(q,(q+1)//3)*2.**(q-(q+1)//3))
             for q in range(M+P+1 if (M+P)%2==0 else M+P+2,151,2))
    res=dict(M=M,P=P,physical=physical,active_orbitals=M+1,tag_levels=P+1,
      full_dimension=(1<<(M+1))*(P+1),block_count=len(blocks),
      max_full_block=max(len(st) for lab,st,Z,e in blocks),
      max_compressed_block=max(Z.shape[1] for lab,st,Z,e in blocks),
      total_compressed_dimension=sum(Z.shape[1] for lab,st,Z,e in blocks),
      kernel_residual=max(e for lab,st,Z,e in blocks),four_blocks=four,
      variables=sum(len(g)*(len(g)+1)//2 for g in wg+rg)+P+1,
      status=prob.status,seconds=time.time()-start,tail=tail)
    if h.value is not None:
        res.update(cost=float(prob.value),numerical_gap=float(1-prob.value-tail),h=h.value.tolist(),
                   W=[np.zeros(v.shape).tolist() if v.value is None else v.value.tolist() for v in W],
                   R=[None if v is None else np.zeros(v.shape).tolist() if v.value is None else v.value.tolist() for v in R])
    return res

if __name__=='__main__':
    M=int(sys.argv[1]) if len(sys.argv)>1 else 5
    P=int(sys.argv[2]) if len(sys.argv)>2 else 3
    ph=int(sys.argv[3]) if len(sys.argv)>3 else 4
    r=solve(M,P,ph)
    with open('data/general_M%d_P%d_ph%d.json'%(M,P,ph),'w') as f:json.dump(r,f,indent=2)
    print(json.dumps({k:v for k,v in r.items() if k not in ['W','R']},indent=2))
