"""Local angular-orbital comparisons compressed by exact physical identities.

Floating discovery only. Active orbitals 0..M, tag levels 0..P. Only
constraints of total degree <= P are used, so no discarded tag component
enters them. All active particle counts and passive factors are covered.
"""
import itertools,math,json,sys,time
from functools import lru_cache
import numpy as np
from scipy.linalg import null_space
import cvxpy as cp

def choose(n,k):return math.comb(n,k) if 0<=k<=n else 0
@lru_cache(None)
def beam(T,p,q,eta=2/3):
    # a=sqrt(eta)c+sqrt(1-eta)h; b=-sqrt(1-eta)c+sqrt(eta)h.
    m=T-p
    v=sum(choose(m,k)*choose(p,q-k)*(-1)**(q-k)*
          eta**((p-q+2*k)/2)*(1-eta)**((m+q-2*k)/2)
          for k in range(max(0,q-p),min(m,q)+1))
    return v*math.sqrt(math.factorial(q)*math.factorial(T-q)/math.factorial(m)/math.factorial(p))
def annih(mask,a):
    if not mask>>a&1:return None,0
    return mask^(1<<a),(-1)**((mask&((1<<a)-1)).bit_count())
def create(mask,a):
    if mask>>a&1:return None,0
    return mask^(1<<a),(-1)**((mask&((1<<a)-1)).bit_count())
def pair_terms(ell):
    T=ell+1
    return [(a,T-a,(2*a-T)*math.sqrt(math.comb(T,a)/(T*2**ell))) for a in range((T+1)//2)]
def pair_remove(mask,ell):
    out=[]
    for a,b,v in pair_terms(ell):
        m,s=annih(mask,a)
        if not s:continue
        m,t=annih(m,b)
        if t:out.append((m,v*s*t))
    return out

def kernel(states,M,P,level=2):
    # Every row is one coefficient of a physical annihilation identity.
    rows={}
    for col,(mask,p) in enumerate(states):
        for T in range(p,P+1):
            m=T-p
            if m<=M:
                out,sign=annih(mask,m)
                if sign:
                    for q in [0,1,3]:
                        if q<=T:
                            key=('one',T,q,out)
                            if key not in rows:rows[key]=np.zeros(len(states))
                            rows[key][col]+=sign*beam(T,p,q)
            if level>=2 and T-p<M:
                for out,a in pair_remove(mask,T-p):
                    for q in range(T+1):
                        if q%2==0 and q>=4:continue
                        key=('two',T,q,out)
                        if key not in rows:rows[key]=np.zeros(len(states))
                        rows[key][col]+=a*beam(T,p,q,.5)
    if not rows or not level:return np.eye(len(states)),0.
    A=np.array(list(rows.values()));Z=null_space(A,rcond=1e-10)
    return Z,float(np.linalg.norm(A@Z))

def make_blocks(M,P,physical=2):
    labels={}
    for mask in range(1<<(M+1)):
        k=mask.bit_count();L=sum(m for m in range(M+1) if mask>>m&1)
        occ=[m for m in range(M+1) if mask>>m&1]
        defect=max([j*(j+3)//2-sum(occ[:j]) for j in range(1,k+1)]+[0])
        for p in range(P+1):
            if physical==3 and p<defect:continue
            labels.setdefault((k,L+p),[]).append((mask,p))
    out=[]
    for label,states in labels.items():
        if physical>=4:
            k,D=label
            originals=[mask for mask in range(1<<(M+1)) if mask.bit_count()==k+2
                       and sum(m for m in range(M+1) if mask>>m&1)==D+1]
            idx={s:i for i,s in enumerate(states)}
            lift=np.zeros((len(states),len(originals)))
            for col,mask in enumerate(originals):
                for p in range(P+1):
                    for mm,a in pair_remove(mask,p):
                        if (mm,p) in idx:lift[idx[mm,p],col]+=a
            if not len(originals):continue
            u,s,v=np.linalg.svd(lift,full_matrices=False)
            Z=u[:,s>1e-10*max(s[0],1)]
            err=float(np.linalg.norm(lift-Z@(Z.T@lift)))
        else:Z,err=kernel(states,M,P,physical)
        if Z.shape[1]:out.append((label,states,Z,err))
    return out

def solve(M=7,P=3,physical=2,pair_psd=True):
    start=time.time();assert M>=P+1
    wg=[[(m,p) for p in range(P+1) for m in range(M+1) if m+p==T] for T in range(M+P+1)]
    rg=[[(ell,p) for p in range(P+1) for ell in range(M) if ell+p==T] for T in range(M+P)]
    W=[cp.Variable((len(g),len(g)),symmetric=True) for g in wg]
    R=[cp.Variable((len(g),len(g)),PSD=True) if pair_psd else cp.Variable((len(g),len(g)),symmetric=True) for g in rg]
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
            removed=[];allout=set()
            for ell,p in g:
                cols=[]
                for mask,p0 in states:
                    v=pair_remove(mask,ell) if p0==p else []
                    cols.append(v);allout.update(mm for mm,a in v)
                removed.append(cols)
            oi={v:i for i,v in enumerate(sorted(allout))};Bs=[]
            for cols in removed:
                B=np.zeros((len(oi),size))
                for col,vs in enumerate(cols):
                    for mm,a in vs:B[oi[mm],col]+=a
                Bs.append(B@Z)
            for i,B in enumerate(Bs):
                for j,D in enumerate(Bs):
                    mat=B.T@D
                    if np.max(np.abs(mat),initial=0)>1e-12:expr+=R[T][i,j]*mat
        cons.append(expr>>0)
    for q in range(M+P+1):
        if q in [0,1,3]:continue
        s=0
        for T in range(q,M+P+1):
            v=np.array([beam(T,p,q) for m,p in wg[T]])
            s+=cp.sum(cp.multiply(np.outer(v,v),W[T]))*2/3
        target=-(3*q-1)*(-.5)**q
        cons.append(s>=target)
    for q in range(4,M+P,2):
        s=0
        for T in range(q,M+P):
            v=np.array([beam(T,p,q,.5) for ell,p in rg[T]])
            s+=cp.sum(cp.multiply(np.outer(v,v),R[T]))/2
        cons.append(s<=1)
    prob=cp.Problem(cp.Minimize(cp.sum(h)),cons)
    prob.solve(solver='CLARABEL',tol_gap_abs=1e-7,tol_feas=1e-7,tol_gap_rel=1e-7,max_iter=150)
    tail=sum(1.5*(3*q-1)*2.**(-q)*3.**q/(math.comb(q,(q+1)//3)*2.**(q-(q+1)//3))
             for q in range(M+P+1 if (M+P)%2==0 else M+P+2,151,2))
    res=dict(M=M,P=P,physical=physical,pair_psd=pair_psd,active_orbitals=M+1,tag_levels=P+1,
      full_dimension=(1<<(M+1))*(P+1),block_count=len(blocks),
      max_full_block=max(len(st) for lab,st,Z,e in blocks),
      max_compressed_block=max(Z.shape[1] for lab,st,Z,e in blocks),
      total_compressed_dimension=sum(Z.shape[1] for lab,st,Z,e in blocks),
      kernel_residual=max(e for lab,st,Z,e in blocks),
      variables=sum(len(g)*(len(g)+1)//2 for g in wg+rg)+P+1,
      status=prob.status,seconds=time.time()-start,tail=tail)
    if h.value is not None:
        res.update(cost=float(prob.value),numerical_gap=float(1-prob.value-tail),
                   h=h.value.tolist(),W=[np.zeros(v.shape).tolist() if v.value is None else v.value.tolist() for v in W],
                   R=[np.zeros(v.shape).tolist() if v.value is None else v.value.tolist() for v in R])
    return res

if __name__=='__main__':
    M=int(sys.argv[1]) if len(sys.argv)>1 else 7
    P=int(sys.argv[2]) if len(sys.argv)>2 else 3
    level=int(sys.argv[3]) if len(sys.argv)>3 else 2
    pair_psd='--indefinite-pair' not in sys.argv
    r=solve(M,P,level,pair_psd)
    with open('data/angular_M%d_P%d_ph%d%s.json'%(M,P,level,'' if pair_psd else '_signed'),'w') as f:json.dump(r,f,indent=2)
    print(json.dumps({k:v for k,v in r.items() if k not in ['W','R']},indent=2))
