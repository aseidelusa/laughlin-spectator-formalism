# Hard-core refinement of the thermal remainder

For every \(N,L\) the original physical Hamiltonian satisfies \(H^2\succeq.53475190H\). For every \(n,L\) the original full auxiliary operator satisfies \(G\succeq.48750336I\), and the original diagonal B holds with \(\beta=.436812\). The physical theorem combines the finite positive squares in \(\mathtt{eff14b.js}\) and \(\mathtt{effHalf12a.js}\) on the same allowed physical rows. The improvement comes from an analytic estimate for its thermal remainder on the full spectator contact kernel. None of the constants here require a new SDP or a new numerical Gram factor. The scripts \(\mathtt{physical\_staircase\_refinement.py}\) and \(\mathtt{physical\_two\_slopes.py}\) read the exact integer outputs and check the arithmetic using rational numbers.

## The two estimates on the remainder

For one of the elliptic Gram witnesses let \(r,t,c,\eta,\alpha,u,\beta\) be its printed rational constants. Define \(b_1=3r/(2+r)\), \(b_2=2t/(1+t)\), and
\[
R=\alpha\sum_i r^{N_{c_i}}+u\sum_{i<j}b_2^{N_{x_{ij}}}t^{N_{h_{ij}}}.
\]
Here \(x_{ij}\) is the normalized spectator difference and \(h_{ij}\) is the normalized difference between the new and old pair centers. On the witness's domain its lower comparison is \((1-c)I+(\beta-\eta)V-R\). The thermal operator \(R\) itself acts positively on the entire original auxiliary space, including its collective oscillator. Let \(P\) be its usual spectator *contact-kernel* projector, \(Q=I-P\).

The two coherent resolutions in \(\mathtt{physical\_rounding.md}\) reduce the two terms to \(3U_{b_1}/(2+r)\) and \((U_{b_2}^2-U_{b_2^2})/(1+t)\), averaged after a common displacement conditional on a coherent outcome on the old marker. Here \(U_b=\sum_i b^{N_i}\) is an ordinary spectator occupation observable. The following exact bounds hold:
\[
0\le R\le C_F I+S_F V,\qquad PRP\le C_P P,
\]
where
\[
\begin{aligned}
C_F&=\frac{3\alpha}{2(1-r)}
  +u\left[\frac{1+t}{(1-t)^2}-\frac1{(1+t)(1-b_2^2)}\right],\\
S_F&=\frac{\alpha}{2r}+\frac{3u(1+t)}{4t(1-t)},\\
C_P&=\frac{3\alpha}{(2+r)(1-b_1^2)}
 +\frac{2u b_2^2}{(1+t)(1-b_2^2)(1-b_2^4)} .
\end{aligned}
\]

For the full bound, set \(n_z=\sum_i|z\rangle\langle z|_i\). The coherent density of \(b^N\) in measure \(d^2z/\pi\) is \(f_b(z)=b^{-1}e^{-(1-b)|z|^2/b}\). The integer spectrum of \(n_z\) gives \(n_z\le1+\tfrac12n_z(n_z-1)\) and the normalized pair frame gives \(\int n_z(n_z-1)d^2z/\pi=V\). Thus \(U_b\le (1-b)^{-1}I+V/(2b)\). Jensen applied to the probability measure \((1-b)f_b(z)d^2z/\pi\) yields
\[
 U_b^2\le U_b/(1-b)+V/[b(1-b)] .
\]
For \(b=b_2\ge1/2\) the coherent density \(f_b/(1-b)-f_{b^2}\) is nonnegative. Indeed its first term has larger central value and slower exponential decay. Applying the same integer inequality with this density gives
\[
 U_b^2-U_{b^2}\le
 \left[(1-b)^{-2}-(1-b^2)^{-1}\right]I
 +\frac{3}{2b(1-b)}V.
\]
The density is bounded above by \(1/[b(1-b)]\). Substitution of \(b_1,b_2\) gives \(C_F,S_F\). This proof allows arbitrary correlations among ordinary particles and between them and the marker. Common displacements preserve \(V\); conditional norms and contact expectations integrate to the original quantities.

For the \(P\) bound, a coherently evaluated and displaced spectator contact-free polynomial is divisible by \(\Delta_n^2\). The common Weyl exponential preserves the internal zeros. In every monomial, the sum of the exponents on any \(k\) chosen labels is at least \(k(k-1)\), from the internal pair factors on those labels. Thus its ascending exponents weakly supermajorize \(0,2,\ldots,2n-2\). The functions \(\sum_i b^{a_i}\) and \(\sum_{i<j}b^{a_i+a_j}\) are coordinatewise decreasing, convex, and symmetric in the real exponent vector, so both are bounded above by their values on this staircase. Equivalently, one may use elementary transfers from a larger exponent to a smaller one plus coordinate increases. Extending the two staircase sums to infinitely many entries gives \(1/(1-b^2)\) and \(b^2/[(1-b^2)(1-b^4)]\). Both occupation operators are diagonal in the ordinary Bargmann monomial basis. The comparison consequently applies to any superposition after conditioning on the marker. This proves \(C_P\).

## Combining the two bounds without projecting a physical vector

In each finite angular sector let \(M=C_F I+S_F V\) and \(B=M^{-1/2}RM^{-1/2}\). Then \(0\le B\le I\) and \(PBP\le aP\), \(a=C_P/C_F\in(0,1)\). For \(0<\theta<(1-a)/a\), put \(w=a(1+\theta)\), \(b=(1-a)(1+1/\theta)\). We claim \(B\le wP+bQ\). Compress to the two directions \(P\psi,Q\psi\), normalized when nonzero. If \(x,y\) are the diagonal entries and \(z\) the cross entry, then \(x\le a\), \(0\le y\le1\) and \(|z|^2\le\min(xy,(1-x)(1-y))\). Since \(w<1<b\), the minimum of \((w-x)(b-y)-\min(xy,(1-x)(1-y))\) over \(y\) occurs at \(y=1-x\). The resulting \(wb-w-(b-w)x\) decreases up to \(x=a\), where it vanishes. This proves the claim, including arbitrary mixed matrix elements between \(P\) and \(Q\). This argument uses whole-domain estimates for \(R\); it does not apply either physical selection rule to a projected component.

With \(p_\theta=(1+\theta)C_P\), \(b_\theta=(1-a)(1+1/\theta)\) we get \(R\le p_\theta P+b_\theta(C_FQ+S_FV)\). Whenever \(V\ge dQ\) and \(b_\theta C_F\ge p_\theta\), the Gram comparison therefore improves to
\[
 \left(1-c-p_\theta\right)I+
 \left[\beta-\eta-b_\theta S_F-(b_\theta C_F-p_\theta)/d\right]V.
\]
Here \(d\) is a lower gap for the smaller, *physical* \(n\)-particle system. Its collective oscillator is free.

## Exact applications

| Original witness and domain | Refined generic intercept and slope | After the contact-kernel comparison |
|---|---|---|
| \(\mathtt{eff14b}\), original effective range | \(.53436205461+.00192863242v\) | \(.53470972+.00000039v\) |

Table entries are rounded downward. Each \(v\) denotes a normalized contact expectation on the indicated domain. The first pass of \(\mathtt{eff14b}\) takes the pre-existing all-\(N\) physical bound \(d=7854815069/14700000000\) and \(\theta=.537\), proving the gap \(.53470960\) already for every \(N,L\). A second pass uses this smaller-system bound and \(\theta=.5365\). Both stages are direct applications of the preceding uniform comparison.

## Two independent physical slopes

The final physical scalar is \(\mathbf{.53475190}\), using the same operator estimate applied to the two heats separately and two frozen physical comparison programs. The first, \(\mathtt{eff14b.js}\), compares the Gram to \(A+V\). The second, \(\mathtt{effHalf12a.js}\), compares to \(A+V/2\); adding \(V/2\) gives a lower bound for the same original \(G=A+V\). Both have zero explicit occupation-one or odd-contact penalty and need precisely the physical allowed-row conditions in the proof. For the second witness the spectator and marker cutoffs are 12, the ordered Gram has 207,704 entries, and the finite parameters are \(r=.91,t=.86,\eta=.499,c=.471290326,\alpha=.000011402,u=.00000723\). The exact rotation and fixed-grid proof uses the same neutral rows and error allowance. The separate direct Fock reconstruction gives residuals below \(.00001140130\) and \(.000007198259\). The first displayed residual ceiling here is for that floating cross-check; the integers in the standalone checker give the rigorous finite result.

Use \(C_P,C_F,S_F\) separately for the single and the pair heat, with the same two \(P,Q\) projectors as above. For the pair slope a small exact improvement replaces \(3/[2b(1-b)]\) by \(3/[2b(1-b)]-1/(2b^2)\) before multiplication by \(u/(1+t)\), where \(b=b_2\). Indeed the coefficient of the local ordered-pair contact after combining Jensen and the occupation inequality is \(3 f_b(z)/[2(1-b)]-f_{b^2}(z)/2\). Its maximum is at zero: its derivative in \(|z|^2\) at zero equals \((1-4b^2)/(2b^4)\le0\), and the positive term in the derivative decays faster than the negative one. For the single and pair heats take \(\theta_1=3/20,\ \theta_2=11/40\), respectively. Use only the original smaller physical gap \(d=7854815069/14700000000\) and add the two affine cost majorants.

Each of the resulting lower lines \(I_k+S_kv\) concerns the normalized expectation of the *same* \(G\) on its effective range. For \(k=0,1\), the intercepts are approximately \(0.5347816069951\), \(0.5283792205583\), and the slopes are \(-0.002310418282\), \(0.4957564693804\). The maximum of the two lines is bounded below by their intersection at \(v=0.0128544711471\ldots\). Its exact value is
\[
 \frac{9672673393811621593703786856741139517110727}
      {18088151258379465809011639049600472000000000}>.53475190 .
\]
This is a uniform compressed operator bound and consequently a physical spectral-gap bound at every particle number and degree. \(\mathtt{physical\_two\_slopes.py}\) independently rebuilds the two rational comparisons from the original two receipts.
