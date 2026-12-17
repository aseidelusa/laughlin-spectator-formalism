# A physical obstruction to inverting successive cylinder constraints

All the following tests are analytic, with **three particles, total momentum zero**, and full untruncated pair rows. Fix any \(\kappa\in[.70,.95]\) and put \(a=\kappa^2\). Center radii, \(A\), \(p_m\), \(P_n\) and \(Q_n\) are as in [the derivation](DERIVATION.md).

## 1. Complete rows and actual parents

Identify the output of \(A_s\) with its coefficient along \(|-s\rangle\), and let \(\chi_s=A_s^\dagger|-s\rangle\). Write \(G=AA^*\) in this fiber. Direct contraction, or (4) of the derivation with one spectator, gives
\[
 G_{sr}=\delta_{sr}-v_{s+2r}v_{2s+r},\qquad
 \|\chi_s\|\le1,\qquad
 \rho_s=\sqrt{L_s}\exp(-3as^2/4),\qquad A^*\rho=0.                         \tag{A}
\]
The last identity is the degree-zero physical moment in Section 2 of the cylinder paper. At \(T=0\) the spectator coordinate is \(-3s\), so the Hermite Gaussian gives the stated exponent. Equivalently, on a triple of sum zero the three Gaussian factors agree and the three signed differences sum to zero.

Set \(|j\rangle_2=c_{-j}^\dagger c_j^\dagger|0\rangle\) for \(j>0\). At momentum zero the exact two-particle condition for \(g=\sum_{j>0}g_j|j\rangle_2\) is
\(\sum_{j>0} w(2j)g_j=0\). For these parents
\[
 f=A c_0^\dagger g,\qquad f_0=0,\qquad f_{\pm j}=v_j g_j,\qquad
 w(2j)/v_j=\sqrt2\,\rho_j .                                                \tag{B}
\]
In particular every even \(f\) with \(f_0=0\), \(\rho^* f=0\) and \((f_j/v_j)_{j>0}\in\ell^2\) is realized by such an insertion. These are restrictions on actual input vectors.

## 2. One fixed parent has small projection tails and huge exact multipliers

Take \(g_j=1/j\) for \(j\ge2\), choose \(g_1\) by the equation in (B), then normalize once and put \(u=c_0^\dagger g\). All \(f_j\) for \(j\ge2\) are positive.

Consider any solution of
\[
              (A^{(m)})^* y=(I-p_m)u.                                     \tag{C}
\]
Solutions exist here because each of the finitely many rows is scalar. Projection to this total momentum can only decrease the multiplier norm. In the fiber write \(I_m=\{|s|<m\}\), \(O_m=I_m^c\). Applying \(A^{(m)}\) gives \(G_{II}y=f_I\), using subscripts for restrictions. Pair this equation with \(\rho_I\). Equation (A) gives
\[
 \|y\|\,\|G_{IO}\rho_O\|\ \ge\ |\rho_I^* f_I|
 =|\rho_O^* f_O|\ \ge\ c_\kappa e^{-a m^2}\qquad (m\ge2).
\]
The last inequality keeps the two terms at \(\pm m\) in (B).

For \(s\in O_m,r\in I_m\),
\[
 (s+2r)^2+(2s+r)^2=5(r+4s/5)^2+9s^2/5 .
\]
Consequently \(|G_{rs}|\le C_\kappa s^2 e^{-9as^2/20}\). Multiplication by \(\rho_s\), summation over the tails and the norm over \(2m-1\) inside rows give
\(\|G_{IO}\rho_O\|\le C'_\kappa m^{5/2}e^{-6am^2/5}\).
For example factor out the first Gaussian and use \((m+j)^2/m^2\le(1+j)^2\), \((m+j)^2-m^2\ge j\).
This proves
\[
 \boxed{\quad \inf_{\text{(C)}}\|y\|\ \ge\
    c'_\kappa m^{-5/2}\exp(a m^2/5) .\quad}                                 \tag{D}
\]

Yet the exact projection tails of this same \(u\) are Gaussian. Here is a short check independent of the many-particle benchmark. Equation (A) makes \(G\) the identity plus a compact operator, since the Gaussian off-diagonal correction including its diagonal is Hilbert–Schmidt. Thus \(G\) has closed range and a bounded inverse on its kernel complement for this fixed fiber and \(\kappa\). Let \(z=G^+ f\). Then \(Q_3u=A^*z\). Completing the square as above with the fixed index \(s\) and summing the squared row over all \(r\) gives
\[
 \|(G-I)_{s,\cdot}\|_2\le C_\kappa(1+s^2)e^{-9as^2/20}.
\]
The shifted Gaussian sums with polynomial weights are bounded uniformly in the fractional shift. From \(z=f-(G-I)z\) and (B), \(z\) has a Gaussian tail. Approximating \(A^*z\) by its first \(2m-1\) rows gives
\[
 \|(p_m-P_3)u\|\le\|A\|\|z_{O_m}\|.
\]
In particular the exact first moment is finite, while exact finite-center representation costs diverge faster than any power. This explains the allowance for approximation in (2). It also shows that inversion and restriction to the first centers have very different effects.

**Compact raw contacts also need not terminate.** Take a parent proportional to \(w(4)|1\rangle_2-w(2)|2\rangle_2\). Its nonzero contact sequence is supported on \(\{\pm1,\pm2\}\). If all sufficiently late increments vanished, \(Q_3u\) would be a finite linear combination of rows and \(f=Gy\) for a nonzero finitely supported \(y\). For large positive \(s\), (A) expresses \((Gy)_s\), after removing \(e^{-5as^2/4}/\sqrt{L_s}\), as a sum over \(r\in\operatorname{supp}y\) of nonzero quadratic polynomials times \(e^{-2ars}\). The least \(r\) dominates, contradicting finite support. Thus infinitely many increments are nonzero on this fixed input.

## 3. The corrected band inverse can amplify by a Gaussian factor

Let \(m\) be a power of four, \(m\ge4\), and \(J_m=A_{\{m\le |s|<4m\}}\). First take a parent proportional to
\[
              w(8m)|m\rangle_2-w(2m)|4m\rangle_2 .
\]
It is exact by (B). Normalize it and denote its insertion by \(u_m\). Its raw contacts are at \(\pm m,\pm4m\) only, and \(p_m u_m=u_m\). Put \(b=f_m\ne0\) for this input, and \(v^{(m)}=(p_m-p_{4m})u_m\). Then \(A v^{(m)}\) below \(4m\) coincides with \(f\) there. Applying (A) to \(v^{(m)}\) gives
\[
 2\rho_m |b|\le 2\|v^{(m)}\|\sum_{s\ge4m}\rho_s .
\]
For \(s\ge4\), \(\rho_{s+1}/\rho_s\le\sqrt{1.1/.9}\,e^{-3(.70)^2(2s+1)/4}<1/20\). It follows that
\[
 \frac{\|(p_m-p_{4m})u_m\|}{\|J_m p_m u_m\|}
 \ \ge\ \frac{.95\,\rho_m}{\sqrt2\,\rho_{4m}}
 \ >\ .6\,\exp(45a m^2/4).                                                 \tag{E}
\]

There is also a constraint on any additive error uniform in unit parents. The same bound gives \(\|v^{(m)}\|\ge.95|f_{4m}|\), since \(\rho_m f_m=-\rho_{4m} f_{4m}\). The normalized parent has \(|g_{4m}|\ge1/\sqrt2\), by \(w(8m)/w(2m)=4e^{-15am^2}<1\). Thus \(\|v^{(m)}\|\ge m e^{-4am^2}\) by the pair normalization. With zero preceding weight, an inequality \(mD_m\le\beta(m/4)D_{m/4}+\epsilon_j\), \(m=4^j\), must allow
\[
                  \epsilon_j\ge m^3 e^{-8am^2}.
\]
Here each \(m\) is tested separately against a uniform inequality, with the same parent on both sides at that \(m\).

**The same ratio is attained or exceeded for infinitely many bands by one fixed normalized true parent.** To see this, orbital reflection sends \(\chi_s\) to \(-\chi_{-s}\). Each \(v^{(m)}\) is odd under that reflection and belongs to the finite span of \(\chi_r\) with \(|r|<4m\). Its output \(A v^{(m)}\) is even, annihilated by \(\rho^*\), and zero at \(s=0\). For any fixed \(r\), (A) gives \(G_{sr}/v_s=O_{r,\kappa}((1+s)e^{-a s^2+O_{r,\kappa}(s)})\) as \(s\to+\infty\). Hence the last summability condition in (B) holds. There is an exact parent \(\tilde g_m\) such that
\[
                       Q_3 c_0^\dagger\tilde g_m =v^{(m)} .
\]
This follows because the two vectors have identical contacts and \(v^{(m)}\perp K_3\).

Choose \(m_j=4\cdot 16^{j-1}\) for \(j\ge1\). Form one parent by normalizing
\[
             \sum_{j\ge1}\frac{2^{-j}}{1+\|\tilde g_{m_j}\|}\tilde g_{m_j}.
\]
The series converges in \(K_2(0)\) and is nonzero since the excited parts of its insertions are nonzero and mutually orthogonal. For its insertion \(u\), at every selected \(m=m_j\) the preceding band \((p_{m/4}-p_m)u\) vanishes. The current increment is a positive scalar multiple of \(v^{(m)}\). Earlier excited pieces are killed by \(p_m\), and later ones lie in \(p_{4m}\). Therefore \(J_m p_{m/4}u=J_m p_m u\) has precisely the same scalar multiplier on \(J_m v^{(m)}\). Ratio (E) holds unchanged for this fixed parent.

On this fiber \(J_m p_m\) has finite rank, and its adjoint range is \(\operatorname{ran}(p_m-p_{4m})\). The numerator is exactly the norm of the Moore–Penrose solution for the corrected source in the denominator. Thus even restricted to these physical sources, a polynomial or ordinary exponential inverse bound fails. The preceding band is identically zero on the selected scales, so pure contraction with no additive term also fails. The construction gives no lower bound preventing a **summable additive error**. The parent coefficients can be extremely small, and no conclusion about the gap follows from this obstruction alone.
