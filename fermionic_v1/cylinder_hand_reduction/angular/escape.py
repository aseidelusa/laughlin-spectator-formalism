"""An extra two-channel square with negative pairing in the two nonzero residues."""
from obstruction import form, support, rat, PI, K, BASE, core

X=support(1)
A=form(1)
sigma=(rat(3,2)/PI).sqrt()*K
U={}
for x in X:
    p=core.hermites(x,K)
    U[x]=(p[2]-p[6])*(-K**2*x*x/12).exp()
value=sigma*sum(A[x,y]*U[x]*U[y] for x in X for y in X)
assert -426774*BASE < value.lo*10**6 <= value.hi*10**6 < -426770*BASE
print("T=1 and T=-1, (E2-E6)^2 pairing strictly between -0.426774 and -0.426770.")
