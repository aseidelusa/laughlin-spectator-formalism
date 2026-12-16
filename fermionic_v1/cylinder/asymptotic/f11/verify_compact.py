"""Independent standard-library certificate verifier: no SDP dependencies."""
from compact_exact import *
from pathlib import Path
import json,sys,time

def require(test,message):
 if not test:raise ArithmeticError(message)
def read(path):
 a=json.loads(Path(path).read_text());M=a['M'];P=a['P']
 W=[[[F(v)for v in r]for r in A]for A in a['QW']]
 Y=[[[F(v)for v in r]for r in A]for A in a['QY']]
 return a,M,P,W,Y,list(map(F,a['h']))
def verify(path,rational=False):
 start=time.time();a,M,P,W,Y,h=read(path);margin=F(a['local_margin'])
 psd=rational_psd if rational else fraction_free_psd
 require(M>=P+1 and margin>0,'invalid support or margin')
 require(len(W)==M+P+1 and len(Y)==2*M+P,'wrong block counts')
 require(all(v>=margin for v in h),'tag positivity')
 for q in range(M+P+1):
  if q not in[0,1,3]:require(singleton(W,M,P,q)+(3*q-1)*F(-1,2)**q>=0,('singleton',q))
 # Kernel compatibility makes the construction physical at finite flux.
 # It is checked directly from the compressed data, without the discovery R.
 compatible=0
 for T,A in enumerate(Y):
  if not A:continue
  states=slaters(4,T+1,M);require(len(A)==len(states),('four size',T))
  G=source_identity_forms(states,P);Z=kernel(G)
  for row in A:
   for j in range(len(Z[0])if Z else 0):require(sum(row[i]*Z[i][j]for i in range(len(row)))==0,('source kernel',T))
  compatible+=1
 print('Scalar inequalities and four-body source kernels PASS',flush=True)
 blocks=zero_blocks=largest=total=0;local_ranks=0
 for k in range(M):
  for D in range(M*(M+1)//2+1):
   A=local_matrix(M,P,k,D,W,Y,[v-margin for v in h])
   if not A:continue
   if not any(v for row in A for v in row):zero_blocks+=1;continue
   blocks+=1;largest=max(largest,len(A));total+=len(A)
   ok,rank,msg=psd(A);require(ok,('local',k,D,msg));local_ranks+=rank
 print('Strict local comparison PASS:',blocks,'nonzero blocks, max',largest,flush=True)
 four_count=four_largest=four_total=0;four_ranks=0
 for L,A in four_blocks(M,P,Y):
  ok,rank,msg=psd(A);require(ok,('averaged four-body',L,msg))
  four_count+=1;four_largest=max(four_largest,len(A));four_total+=len(A);four_ranks+=rank
 print('Averaged four-body comparison PASS:',four_count,'blocks, max',four_largest,flush=True)
 gamma=1-sum(h)-tail(M+P);require(gamma>0,'nonpositive final budget')
 out=dict(status='PASS',certificate=path,elimination='rational'if rational else'fraction-free integer',M=M,P=P,active_orbitals=M+1,tag_levels=P+1,
  nonzero_local_blocks=blocks,identically_zero_local_blocks=zero_blocks,local_maximum_size=largest,
  local_total_dimension=total,local_total_rank=local_ranks,four_blocks=four_count,four_maximum_size=four_largest,
  four_total_dimension=four_total,four_total_rank=four_ranks,source_kernel_blocks=compatible,
  local_margin=str(margin),h_cost=str(sum(h)),h_cost_decimal=float(sum(h)),tail=str(tail(M+P)),tail_decimal=float(tail(M+P)),
  gamma=str(gamma),gamma_decimal=float(gamma),certificate_bytes=Path(path).stat().st_size,seconds=time.time()-start)
 Path('data/verified_M%d_P%d.json'%(M,P)).write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps({k:v for k,v in out.items()if k not in['gamma','tail','h_cost']},indent=2))
 return out
if __name__=='__main__':verify(next((x for x in sys.argv[1:]if not x.startswith('--')),'data/compact_M10_P8.json'),'--rational' in sys.argv)
