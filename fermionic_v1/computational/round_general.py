"""Compress a floating general-pair witness into rational four-body matrices."""
from compact_exact import *
from exact_certificate import w2
import json,math,sys,time
from pathlib import Path

start=time.time();path=sys.argv[1]if len(sys.argv)>1 else'data/opt_M9_P7_general.json'
a=json.loads(Path(path).read_text());M=a['M'];P=a['P']
bits=42;delta=F(1,2**(int(sys.argv[2])if len(sys.argv)>2 else 18));eta=F(1,2**20)
quant=lambda x:F(round(float(x)*2**bits),2**bits)
W=[];R=[]
for mats,groups,metric,out in[(a['W'],wg(M,P),lambda t:w2(*t),W),
 (a['R'],general_groups(M,P),lambda t:F(factorial(t[0])*factorial(t[1])*factorial(t[2])*2**t[2]),R)]:
 for mat,g in zip(mats,groups):
  out.append([[quant((mat[i][j]+mat[j][i])/2*math.sqrt(float(metric(g[i])*metric(g[j]))))for j in range(len(g))]for i in range(len(g))])
h=[max(F(0),quant(x))+eta+comb(M-1,2)*delta for x in a['h']]
repairs=[]
for q in range(M+P+1):
 if q in[0,1,3]:continue
 deficit=-(3*q-1)*F(-1,2)**q-singleton(W,M,P,q)
 if deficit>0:
  g=wg(M,P)[q];i=max(range(len(g)),key=lambda i:F(comb(q,g[i][1])*2**(q-g[i][1]),3**q))
  m,p=g[i];v=deficit/(F(2,3)*F(comb(q,p)*2**(q-p),3**q))
  W[q][i][i]+=v*w2(m,p);h[p]+=v;repairs.append([q,str(v)])
for mat,g in zip(R,general_groups(M,P)):
 for i,(b,c,p)in enumerate(g):mat[i][i]-=delta*factorial(b)*factorial(c)*factorial(p)*2**p
Y=compress_general(M,P,R)
rec=dict(format='compact-physical-spectator/v1',M=M,P=P,
 QW=[[[str(v)for v in row]for row in A]for A in W],
 QY=[[[str(v)for v in row]for row in A]for A in Y],h=list(map(str,h)),
 local_margin=str(eta/2),repairs=repairs,
 discovery=path,construction=dict(bits=bits,delta=str(delta),eta=str(eta)))
out=Path('data/compact_M%d_P%d.json'%(M,P));out.write_text(json.dumps(rec,indent=2)+'\n')
print('compressed',out,'cost',float(sum(h)),'gap',float(1-sum(h)-tail(M+P)),flush=True)
for L,A in four_blocks(M,P,Y):
 ok,rank,msg=rational_psd(A);print('four',L,len(A),rank,ok,msg,flush=True)
 assert ok,(L,msg)
print('seconds',time.time()-start,flush=True)
