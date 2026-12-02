"""Certify the two finite polygon heads and all larger-active-count tests.

Python arbitrary integers create the symmetric matrix T in a fixed dyadic
mesh. LAPACK proposes Y. A separately compiled, bounded signed-128-bit C
kernel computes an exact lower bound for 2^50 T - Y Y^t. No numerical
eigensolver or factorization status is accepted as a positivity proof.
"""
import argparse
import ctypes
import json
import math
import os
import subprocess
import tempfile
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import scipy.linalg

HERE = Path(__file__).resolve().parent
D, S, FACT = 1 << 41, 1 << 38, 1 << 44


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def round_ratio(n, d):
    return (2*n+d)//(2*d)


@cache
def probabilities(d, x):
    """Enclose normalized Poisson residue masses in a common dyadic mesh."""
    terms=[F(1)]
    for i in range(1,181): terms.append(terms[-1]*x/i)
    total=sum(terms)
    tail=terms[-1]*x/(181-x)
    residue=[sum(terms[r::d]) for r in range(d)]
    grid=2**116
    return tuple((F(floor(grid*v/(total+tail)),grid),
                  F(ceil(grid*(v+tail)/total),grid)) for v in residue)


@cache
def pair_root(d,x,i,j,pop):
    w=probabilities(d,x)
    lower=pop*w[i][0]*w[j][0]; upper=pop*w[i][1]*w[j][1]
    a=math.isqrt(floor(D*D*lower))
    assert (a+2)**2>=D*D*upper
    return a*(2 if i!=j else 1)


def boson_configs(d,k):
    """Each combination represents a normalized occupation state."""
    byres=[[]for r in range(d)]
    for occ in combinations_with_replacement(range(d),k):
        n=tuple(occ.count(i) for i in range(d))
        byres[sum(occ)%d].append(n)
    return byres


def count_tail(record):
    d=record['d']; x=record['x']; K=record['K']; J=len(record['h'])
    p=probabilities(d,x); m=min(z[0] for z in p); start=record['R0']+1
    assert 0<m<=1 and start>K
    margins=[]
    for tag in range(J):
        amin=record['amin'][tag]; h=record['h'][tag]
        assert 0<=amin<=min(record['alpha'][tag])
        for k in range(K+1,start):
            multiplier=2*k*m-1
            for r in range(d):
                wr=p[r][0 if multiplier>=0 else 1]
                value=F(k*(k-1),k-K)*record['ell'][tag][r]
                value+=amin*(k*multiplier*wr-(k*m)**2)-F(k-1,K)*h
                assert value>=0,(d,tag,k,r)
                margins.append(value)
        assert start*m>1
        value=amin*start*m*(start*m-1)-F(start-1,K)*h
        assert value>=0
        margins.append(value)
    return min(margins)


class LocalTest:
    def __init__(self,r):
        self.r=r
        self.d=r['d']; self.J=len(r['h']);self.x=r['x'];self.K=r['K']
        assert all(v>=0 for v in r['h']+sum(r['ell'],[])+sum(r['alpha'],[])+sum(r['theta'],[]))
        numbers=(r['h']+r['o']+sum(r['W'],[])+sum(r['alpha'],[])+sum(r['theta'],[])+sum(r['ell'],[]))
        self.den=math.lcm(*(v.denominator for v in numbers))
        integer=lambda v:int(v*self.den)
        self.h=list(map(integer,r['h'])); self.o=list(map(integer,r['o']))
        self.W=[[integer(v)for v in row]for row in r['W']]
        self.ell=[[integer(v)for v in row]for row in r['ell']]
        self.mul={}
        for i in range(self.J):
            for j in range(self.J):
                for t in range(self.d):
                    coeff=(r['alpha'][i][(t-i)%self.d] if i==j else 0)
                    coeff+=r['theta'][0][t]+(-1)**(i+j)*r['theta'][1][t]
                    self.mul[i,j,t]=integer(coeff)
        self.gamma=F(1495,10**7) if self.d==8 else F(495,10**9)
        self.target=F(149,10**6) if self.d==8 else F(49,10**8)
        self.exact_size=(self.den*D*D)//S
        assert self.exact_size*S==self.den*D*D

    def assemble(self,states,k):
        d,J=self.d,self.J; ncol=len(states)
        loc={state:i for i,state in enumerate(states)}
        assert len(loc)==ncol
        # Map each (residual occupation, removed total including tag)
        # to the inputs which can reach it, accumulating the contact Gram.
        outputs=defaultdict(list)
        # Store only the lower triangle. All entries have denominator den D^2.
        lower=defaultdict(int)
        for c,(j,n) in enumerate(states):
            diag=self.h[j]-sum(n[i]*(self.W[j][i]+(self.ell[j][i] if k==self.K else 0))
                                for i in range(d))
            lower[c,c]=diag*D*D
            if J==2 and j==0:
                for i in range(d):
                    if n[i]==0:continue
                    v=list(n);h=(i-1)%d;v[i]-=1;v[h]+=1
                    idx=loc[1,tuple(v)]
                    assert idx>c
                    lower[idx,c]-=self.o[i]*D*math.isqrt(n[i]*(n[h]+1)*D*D)
            for i in range(d):
                if not n[i]:continue
                for l in range(i,d):
                    pop=n[i]*(n[l]-(i==l))
                    if pop<=0:continue
                    v=list(n);v[i]-=1;v[l]-=1
                    t=(i+l+j)%d
                    outputs[tuple(v),t].append((c,j,pair_root(d,self.x,i,l,pop)))
        for (_,t),out in outputs.items():
            for ix,(r,j,v) in enumerate(out):
                for c,l,w in out[:ix+1]:
                    assert r>=c
                    lower[r,c]+=v*w*self.mul[j,l,t]
        mat=np.zeros((ncol,ncol),dtype=np.int64)
        for (i,j),v in lower.items():
            val=round_ratio(v,self.exact_size)
            assert abs(val)<2**52
            mat[i,j]=mat[j,i]=val
        return mat

    def error(self,k,ncol):
        r=self.r
        e=F(4*self.d,D)
        return ((2*k*e+e**2)*sum(map(sum,r['alpha']))
                +(8*k*e+4*e**2)*sum(map(sum,r['theta']))
                +sum(map(abs,r['o']))/D+F(ncol,2*S))

    def run(self,gram):
        kledger=[];allbounds=[]
        for k in range(self.K+1):
            bs=boson_configs(self.d,k)
            states_per_block=[[ (j,n) for j in range(self.J)
                                 for n in bs[(s-j)%self.d]] for s in range(self.d)]
            assert sum(map(len,states_per_block))==self.J*math.comb(k+self.d-1,k)
            ks=[]
            for residue,states in enumerate(states_per_block):
                if not states:continue
                T=self.assemble(states,k)
                M=T.astype(np.float64)/S
                M.flat[::1+len(states)]-=float(self.gamma)
                # This candidate need not be the exact Cholesky factor!
                Y=scipy.linalg.cholesky(M,lower=True,overwrite_a=True,check_finite=False)
                Y=np.ascontiguousarray(np.rint(Y*FACT).astype(np.int64))
                out=np.zeros(3,dtype=np.uint64)
                assert gram(T,Y,len(states),out)==0
                g=((int(out[1])<<63)+int(out[2]))*(-1 if out[0] else 1)
                lb=F(g,FACT**2)-self.error(k,len(states))
                if lb<=self.target:raise ArithmeticError((self.d,k,residue,str(lb)))
                ks.append(dict(residue=residue,dim=len(states),bound=str(lb)))
                allbounds.append(lb)
            kledger.append(dict(k=k,blocks=ks))
            print(f"d={self.d} k={k}: {len(ks)} blocks, maximum dimension {max(x['dim'] for x in ks)}, "
                  f"certified floor(10^12 g)={min(floor(10**12*F(x['bound'])) for x in ks)}",flush=True)
        return dict(d=self.d,blocks=kledger,minimum=str(min(allbounds)),
                    count_tail=str(count_tail(self.r)))


def run_both(records,outfile):
    if not __debug__:raise RuntimeError("Assertions must be enabled")
    with tempfile.TemporaryDirectory() as tmp:
        so=Path(tmp)/'gram_residual.so'
        subprocess.run([os.environ.get('CC','cc'),'-O3','-std=c11','-fPIC','-shared',
                        str(HERE/'gram_residual.c'),'-o',str(so)],check=True)
        lib=ctypes.CDLL(str(so))
        gram=lib.gram_lower
        matrix=np.ctypeslib.ndpointer(dtype='int64',ndim=2,flags='C_CONTIGUOUS')
        output=np.ctypeslib.ndpointer(dtype='uint64',ndim=1,flags='C_CONTIGUOUS')
        gram.argtypes=[matrix,matrix,ctypes.c_int,output]
        gram.restype=ctypes.c_int
        res=[LocalTest(r).run(gram)for r in records]
    if outfile:
        Path(outfile).write_text(json.dumps(res,indent=2)+'\n')
    return res

if __name__=='__main__':
    import sys
    sys.path.insert(0,str(HERE.parent/'record'))
    from record import read_record
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output',type=Path)
    args=ap.parse_args()
    run_both(read_record(),args.output)
