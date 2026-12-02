"""Benchmark Gao's unchanged matrix assembly with an exact LDL PSD test.
Supply a path to his verify.py and certificate.json. Only the characteristic
polynomial routine is replaced; positive ranks imply the same sign strings.
This is our benchmark modification, not Gao's distributed checker.
"""
import sys
from pathlib import Path
source=Path(sys.argv[1]);certificate=Path(sys.argv[2]);text=source.read_text()
start=text.index('def leverrier_faddeev(M):');end=text.index('\ndef four_body_block(D):',start)
replacement='''def leverrier_faddeev(M):
    A=[r[:] for r in M];n=len(A);previous=1;rank=0
    for i in range(n):
        d=A[i][i]
        if d<0:return [-1]*n
        if d==0:
            if any(A[i][j] for j in range(i+1,n)):return [-1]*n
            continue
        rank+=1
        for j in range(i+1,n):
            for k in range(j,n):
                v,rem=divmod(d*A[j][k]-A[i][j]*A[i][k],previous)
                ensure(rem==0,'fraction-free exact division')
                A[j][k]=A[k][j]=v
        previous=d
    return [1]*rank+[0]*(n-rank)

'''
sys.argv=[str(source),str(certificate)]
exec(compile(text[:start]+replacement+text[end:],str(source),'exec'),{'__name__':'__main__','__file__':str(source)})
