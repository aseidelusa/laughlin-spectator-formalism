# Two-field plane certificate with source denominator 128

The frozen common-denominator source proves $H_N^2\ge(8292073/774918144)H_N$, with unit pair relative-one cost, for arbitrary fermion number and angular momentum in planar Bargmann space. The coefficient exceeds $1/94$. A second, larger-denominator source gives $70021659923/6348129435648>1/91$. All arithmetic below on the first source has been cross-checked by direct Slater contraction; its exact agreement includes every quartet matrix entry.

## Normal ordering and positive exchange terms

Write $D_t$ for removal of a normalized relative-one pair at center occupation $t$, $T_{a,k}$ for the pair followed by a spectator with trimer relative occupation $a$ and total center $k$, and $J_a=\sum_k T_{a,k}^*T_{a,k}$. Let $U_M(p,j;a)$ denote the normalized oscillator rotation, with polynomial numerator $K_M=[z^a](1-z)^p(1+Mz)^j$. For charge $t=0,2$ define
\[
 Q_t=b_tD_t+\sum_j d_j^*F_j,\quad F_j=\sum_a v_{ja}T_{a,t+j-a},
 \quad b_t=c_t\sqrt{2^t/t!},\quad v_{ja}=p_{tja}\sqrt{t!/2^t}\,U_2(t,j;a).
\]
There are 36 nonzero $p_{tja}$ on two sets of four orbital labels, and both fields have a bare component. A contribution $d_hd_j^*$ equals $\delta_{hj}-d_j^*d_h$. Consequently the four-particle term in $Q^*Q$ is $-\sum_{jh}(d_hF_j)^*(d_jF_h)$, while the trimer component has one norm square and two mixed terms. Simultaneous magnetic-translation averaging $2\int d^2z/\pi$ gives $2/k$ times intrinsic center trace in body order $k$. Applied to these fields it yields
\[
 S=hH-\sum_a\sigma_a J_a+R,\quad h=c_0^2+2c_2^2,\quad
 \sigma_a=-\frac23\sum_{t,j}U_2(t,j;a)^2
       [\tfrac{t!}{2^t}p_{tja}^2+2c_t p_{tja}].
\]
The term $R$ retains the negative four-body exchange sign. The comparison uses $D-R$, where $D=\sum_{p,r}(D_rD_p)^*D_rD_p$. On four alternating particles removal of one marked pair incurs a factor $\sqrt6$. The next spectator contraction contributes $\sqrt2$, canceled after squaring by $2/4$ in the quartet average. This gives the same factor six for both quartet contributions. In the Slater basis the explicit polarized congruence is $TMT^\mathsf{T}=8\,12^d M_{\rm orbital}$ in both the total and the double-contact forms, at all eleven physical degrees $5,7,\ldots,16$.

For $\mathcal R=(0,2,4,5,7,8,13,14,22,23)$ set $G(k)=-4\prod_{r\in\mathcal R}(k-r)/(1-r)$. At $k=1$, $G(1)=-4$ and $2+G(1)/2=0$. At every other nonnegative integer $k$, $k(k-2)$ and the four adjacent-root products are nonnegative; the prefactor is positive. Hence every coefficient of $\sum_k [2\mathbf1_{k=1}+2^{-k}G(k)]X_k$ is nonnegative. To check the filter, the direct CAR route multiplies the root factors in ordinary monomials and changes to falling factorials. The Jacobi route uses $g_i=\Delta^iG(0)$ and $e_a=(4/3)\sum_i g_i\binom ia2^a/3^i$. Both yield $B=2+2\sum_i g_i=16682/189189$. The numbers $\lfloor10^6(e_a+\sigma_a)\rfloor$ at $a=2,4,5,6,7,8,9,10$ are
\[
 36859,\ 3714,\ 58,\ 160,\ 364,\ 114,\ 178,\ 9239.
\]
Their minimum is $73853555/1271059485696$ at $a=5$. Higher coefficients vanish. The other channels $a=0,1,3$ vanish because the intrinsic alternating trimer degrees $a+1$ are unavailable. The bare $h=3691/4096$. Substituting the CAR expansion and the positive exchange sum in $H^2$ leaves exactly $(1-h-B)H+S+\sum t_k X_k+\sum_a(e_a+\sigma_a)J_a+(D-R)$. The bounded all-particle lift follows by summing the nonnegative four-body kernel over all four-sets.

## The 32-entry lower-shell worksheet

Use the monomial differences $1-x^2,x^2-x^3,\ldots,x^{m-1}-x^m,x^m$ in the marked polynomial representation ($x=-z/2$ in the older nodal coordinates). For $m<2$, use just 1. Write $M$ for the residual quartet matrix in this basis. Scale direction $i$ by $2^{-e_i}$, divide the form by $d!$ and multiply by $k$. In degree 13 only, replace the scaled directions $A_1,\ldots,A_4$ by $A_4,A_2,A_1-3A_2/4,A_3+4A_4$. The integer upper triangle $C$ lies within $1/2$ entrywise of the resulting matrix. All rows use unit weights except at degree 13, where $w=(2,2,1,2)$.

| $d$ | $k$ | $e$ | $C$ upper triangle by rows | Twice the row-dominance excess after interval errors |
|---|---:|---|---|---|
| 5 | 1 | 4 | 1 | 1 |
| 7 | 1 | 4 | 4 | 7 |
| 8 | 1 | 4 | 2 | 3 |
| 9 | 1 | 4,5 | 3,−1,3 | 2,2 |
| 10 | 1 | 5 | 2 | 3 |
| 11 | 2 | 5,3,6 | 4,2,0,7,−1,4 | 1,5,3 |
| 12 | 4 | 5,5 | 11,−5,7 | 10,2 |
| 13 | 16 | 5,4,1,8 | 8,−2,−1,−2,11,0,6,18,5,14 | 7,5,5,7 |
| 14 | 1 | 5,3,−1 | 3,−1,0,3,0,3 | 1,1,3 |

The last column equals $2(w_i C_{ii}-\sum_{j\ne i}w_j|C_{ij}|)-\sum_j w_j$. Positive entries establish strict positive definiteness by weighted diagonal dominance. This is 18 row inequalities on nine sectors. All interval checks use explicit polynomial coefficients and factorials at degree at most 16.

## Single subtraction on the five-dimensional top space

Let $B(y)$ be the double-contact linear functional, $L^t_{jk}=\sum_a y_a p_{tja}K_2(t,j;a)K_3(t+j-a,k;15-a)$ and
\[
 P_1=L^0_{78}+L^0_{87},\quad P_2=L^0_{88}/4,\quad P_3=2L^2_{77},
 \qquad N=L^0_{78}-L^0_{87}.
\]
Dividing the marked form by $w_0=1/(2\,3^{15}4^{15}7!8!)$ gives $W|B|^2+\sum_i|P_i|^2-|N|^2$, where $W=2^{30}/429$. There is exactly one unordered off-diagonal pair, as the charge-two support omits $j=6$. The source identity
\[
 N=(7P_1+3P_2+P_3)/8+400B
\]
holds on each of the five marked monomial differences. To reproduce it, the two only required coefficients of $(1-z)^p(1+3z)^j$ are the leading $(-1)^p3^j$ and next $(-1)^p3^j(j/3-p)$. Weighted Cauchy–Schwarz gives strict contraction on the four channel values, with slack
\[
 1-59/64-400^2(429/2^{30})=59555/4194304.
\]
Thus the nullspace of the marked form consists precisely of their common kernel. The four rows $(B,P_1,P_2,P_3)$ on the difference basis reduce modulo 17 to
\[
 \begin{pmatrix}0&0&0&0&2\\3&10&12&7&2\\8&4&13&1&11\\13&9&0&9&7\end{pmatrix}.
\]
Its minor on columns $1,2,3,5$ has determinant $4\bmod17$, proving rank exactly four. The primitive joint kernel vector in this basis is $(7435520,-11673840,-41706954,28218159,0)$. No determinant or rank calculation is required to establish nonnegativity. At $d=16$ only the two squared norms at maximal emitted orbitals survive; for $d>16$ the eight emissions make no contribution and the double contact is already positive. The kernel at degree 15 is essential when describing the result as semidefinite.

## Reader workload and replay

The six-field certificate gives a larger gap $>1/72$, 11 scalar checks and 47 rational entry enclosures, with a size-five last matrix. Its two primary fields have affine parameters, and four single-orbital fields carry a regulator. The two-field proof removes these four fields, has eight scalar signs, 32 enclosures no larger than 18 in magnitude, and five linear identities at degree 15 followed by one scalar comparison. The largest matrix used in an inequality has size four. The intrinsic top trace still has dimension five. The new input has 36 individual emission numerators and two bare numerators, all over 128. Its gain in last-shell structure comes with this larger explicit primary-coefficient table.

```
python3 -B -S verify_two_fields.py ../fields/one_skew/grid_128.json
python3 -B -S verify_boxes.py ../fields/one_skew/grid_128.json
```

The scripts import the adjacent paper's independent standard-library Jacobi and orbital kernels. Supplying the larger rational source to both replays verifies the $1/91$ alternative with the exact box adjustments printed in its separate log.
