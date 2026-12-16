"""Two scalar tests exclude fixed row weights in the even compact block."""
from check import *
fields,_=m.load()
chs=m.channels(fields)
rows=controls(json.loads((root/'compact.json').read_text()))
for K,i,lb in ((70,1,34),(95,2,641)):
    V=sample(rat(K,100),fields,chs,rows)[1]
    x=V[i*(i+1)//2+i]
    y=V[4]
    assert x>0
    ab=max(y,-y-2)
    assert ab*100>lb*(x+2)
    print('kappa times 100',K,'diagonal ceiling, absolute off-diagonal floor, in millionths',
          -(-(x+2)//10**56),ab//10**56)
