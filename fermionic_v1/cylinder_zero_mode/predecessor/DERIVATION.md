# A single-scale criterion on exact cylinder parents

Use the order-one pair projector convention. Write \(H_*= \widehat H_n=A^*A\) on \(\mathcal H_n=\bigwedge^n\ell^2(\mathbb Z)\), \(A\psi=(A_s\psi)_s\). Keep \(H\) for the physical Hamiltonian. All center rows contain their full orbital sums. The parameter interval is \(I=[.70,.95]\). No estimate for the archived middle comparison will be used.

## 1. Statement

For a positive integer \(m\) set
\[
 S_m=\{s:|s|<m\},\qquad A^{(m)}=(A_s)_{s\in S_m},\qquad
 H_m=(A^{(m)})^*A^{(m)},\qquad
 p_m=\mathbf1_{\{0\}}(H_m).
\]
Here \(m\) counts center radii, not particles. Let \(p_m(t)=t(H_m+t)^{-1}\) for \(t>0\). This is a positive contraction. Only \(p_m=p_m(0+)\) is the exact kernel projection. Let \(P_n\) project onto \(K_n=\ker A\) and \(Q_n=I-P_n\).

**Single-scale test.** Choose just one integer \(R\ge32\), put \(d=R^{-2}\) and \(m=256R\). Suppose that for every \(n\ge3\), \(\kappa\in I\) and \(g\in K_{n-1}\), with \(u=c_0^\dagger g\),
\[
 \boxed{\quad
 \langle u,(p_m(2d)-p_m(d))u\rangle
 = \left\langle u,\frac{d H_m}{(H_m+d)(H_m+2d)}u\right\rangle
 \ \le\ \frac{\|g\|^2}{800R}.\quad}                                      \tag{1}
\]
Then \(H_*\succeq d Q_n\) on the whole interval for every \(n\ge2\). The wide-side anchor needed in the proof is Section 5 and the elementary pair-scale bound in Section 8 of the supplied cylinder paper. Conversely, a uniform positive middle gap implies (1) for every sufficiently large \(R\). Thus existence of a working scale is equivalent to the qualitative middle gap. **The proof here does not establish (1) independently for a particular scale.**

There is a second sufficient test using the true projection. With the same quantifiers, it suffices to prove
\[
 \inf_y\left(\|(I-p_m)u-(A^{(m)})^*y\|^2+2d\|y\|^2\right)
 \ \le\ \frac{\|g\|^2}{800R}.                                               \tag{2}
\]
Here \(y\in\bigoplus_{s\in S_m}\mathcal H_{n-2}\). Completing the square gives the left side
\(\langle u,(p_m(2d)-p_m)u\rangle\), which dominates (1). The converse with sufficiently large scale also holds for (2). Accuracy and multiplier cost are traded against each other. Exact equality in the approximation term can be prohibitively expensive even on one true parent, as shown in [the three-particle test](OBSTRUCTION.md).

The constants are deliberately loose. No local gap of a finite set of centers is assumed. The proof handles all momenta at once. Translation by \(i\) moves the center of a pair by \(2i\) and identifies a test at orbital \(i\) with (1).

## 2. Physical inputs and loss

Write \(w(r)=(2/\pi)^{1/4}\kappa^{3/2} r e^{-\kappa^2 r^2/4}\), \(L_p=\sum_{r\equiv p\ (2)} w(r)^2\) and \(v_r=\sqrt{2/L_r}\,w(r)\), so \(A_s=\frac12\sum_{a+b=s}v_{a-b} c_b c_a\).
The two ordered contractions in the commutator with \(c_i^\dagger\) give
\[
 [A_s,c_i^\dagger]=v_{2i-s}c_{s-i}.
\]
For \(g\in K_{n-1}\), write \(u_i=c_i^\dagger g\) and \(F_i=A u_i\). Then \((F_i)_s=v_{2i-s}c_{s-i}g\) and at \(i=0\),
\(D_s u_0=-\sqrt2\, w(s)c_sg\).
For \(n=2\), \(g=|j\rangle\), the sole possible output has \(s=j\) and equals \(-v_j|{\rm vac}\rangle\), including zero at \(j=0\). Summing the squared amplitudes of an individual pair row over unordered pairs gives one. Thus the normalized two-body gap is one.

Pair annihilators commute with each \(c_j\). Consequently every entry of \(F_i\) is a zero mode descended from the same parent, and \(D_r D_s u_i=0\). Also \(\|F_i\|^2\le4\|g\|^2\) and its squared tail for \(|s-2i|\ge l\) is at most \(\|g\|^2\sum_{|r|\ge l}v_r^2\). These are parent-relative bounds. We never normalize \(u_i\), or impose these identities on \(p_m u_i\) or on an arbitrary extracted state.

Define \(C(g_i)=\sum_i c_i^\dagger g_i\) on the Hilbert direct sum of copies of \(K_{n-1}\). Then \((C^*\psi)_i=P_{n-1} c_i\psi\), \(\|C\|\le\sqrt n\), \(Z_n=\|C^*Q_n\|^2\). Pair removal commutes with \(c_i\), hence
\[
 \sum_i\|c_i\psi\|^2=n\|\psi\|^2,\qquad
 \sum_i\langle c_i\psi,\widehat H_{n-1}c_i\psi\rangle
 =(n-2)\langle\psi,H_*\psi\rangle.
\]
This gives \(\Delta_n\ge(n-Z_n)\Delta_{n-1}/(n-2)\) for normalized gaps whenever the bound is useful. A constant capture ceiling above two alone does not close that recurrence. For comparison, if \(\|C^*\psi\|^2\le a\|\psi\|^2+b\langle H_*\rangle_\psi\) on \(Q_n\), with \(a<2\), \(b\) finite uniformly, the bound \(Q_n\preceq c_n H_*\) propagates with \(c_n=((n-2)c_{n-1}+b)/(n-a)\), hence \(c_n\le\max(1,b/(2-a))\).

We need only a spectral version. If the preceding count has gap at least \(d\), **any** unit approximate eigenvectors of \(H_*\) at \(d>0\) must satisfy
\[
 \liminf\|C^*\psi\|^2\ge 2.                                                  \tag{3}
\]
Indeed \(d(n-\|C^*\psi\|^2)\le(n-2)\langle\psi,H_*\psi\rangle\). This covers continuous spectrum. We will contradict (3) without a bound on all of \(Z_n\).

## 3. Positive propagation on the marked pair

On \(\ell^2(\mathbb Z)\otimes\mathcal H_{n-2}\) define
\[
 (\partial f)_{rs}=A_r f_s-A_s f_r\quad(r<s),\qquad
 T=AA^*+\partial^*\partial .
\]
Take the second term zero if there are fewer than two spectators. These operators are bounded for each count by the unordered-pair bound on \(\widehat H\). Since the \(A_s\) commute, \(\partial A=0\). Expansion gives
\[
 T\ge0,\qquad TA=AH_*,\qquad
 T_{sr}=\delta_{sr}\widehat H_{n-2}+[A_s,A_r^\dagger],\qquad
 [A_s,A_r^\dagger]=\delta_{sr}I-
 \sum_j v_{2j-s}v_{2j-r}\,c_{r-j}^\dagger c_{s-j}.                            \tag{4}
\]
In particular \(T\) agrees with the physical Gram operator on extracted vectors. On all auxiliary vectors we use only positivity, never a gap. The extra square cancels all nonlocal disjoint-pair hopping. This makes localization in the **pair center** independent of spectator count.

Here are two elementary uniform estimates, with \(X_i(s)=s-2i\),
\[
 \frac12\sup_s\sum_{r\ne s}(s-r)^2\|T_{sr}\|\le B=1024,\qquad
 \|X_i^2F_i\|\le \nu\|g\|,\quad \nu=80.                                    \tag{5}
\]
Indeed the Section 8 Poisson estimate gives \(.9<L_p<1.1\). Thus
\(|v_r|\le(4/3)|r|e^{-3r^2/25}\) and \(\sum v_r^2=4\).
For \(|r|\ge7\), the sum of \(r^2|v_r|\) is below four by the first-term bound \((8/3)7^3 e^{-147/25}\) and ratio \((8/7)^3 e^{-9/5}\).
Cauchy on \(1\le|r|\le6\) gives \(\|v\|_1<7.1\), \(\|r^2v\|_1<140\), \(\|r^2v\|_2\le72+4\). In (4) sum over \(a=2j-s,b=2j-r\), dropping the parity restriction. Evenness of \(|v|\) gives
\(\frac12\sum_{a,b}(a-b)^2|v_av_b|=\|v\|_1\|r^2v\|_1\).
This proves (5).

For orientation, if a gap \(\delta\) is given, then \(Z_n=\|Q_n C\|^2\le\|A C\|^2/\delta\le\|v\|_1^2/\delta\). Indeed the matrix of block norms of \(AC\) is dominated by \((|v_{2i-s}|)_{s,i}\), whose row and column sums are at most \(\|v\|_1\). This easy implication is not used to bound any spectrum.

For any bounded real center multiplier \(\chi\) of Lipschitz constant \(l\),
\[
 \left|\langle\chi h,T\chi h\rangle-\operatorname{Re}\langle\chi^2h,Th\rangle\right|
 \le B l^2\|h\|^2 .                                                         \tag{6}
\]
Symmetrize the sum, obtaining the factor \(-(\chi_s-\chi_r)^2/2\), then apply (5). This bound is insensitive to the large diagonal term.

## 4. From finitely many centers to a full resolvent estimate

Fix one normalized parent and \(i=0\). Put \(F=Au\), \(h=(T+d)^{-1}F=A(H_*+d)^{-1}u\) and \(b=\|h\|^2\). For \(t>0\) put
\[
 G(t)=\langle u,H_*(H_*+t)^{-1}u\rangle
     =\langle F,(T+t)^{-1}F\rangle,\qquad
 G_m(t)=\langle u,H_m(H_m+t)^{-1}u\rangle .
\]
The identity in the middle follows from (4). Positivity and \(H_m\le H_*\) give \(G_m(t)\le G(t)\). The scalar resolvent identity gives \(G(d)-G(2d)\ge db/2\).

The key localization estimate is
\[
 0\le G(d)-G_m(d)\le (4B b+8\nu\sqrt b)/m^2.                                  \tag{7}
\]
In fact \(G_m(d)\) is the supremum of
\(2\operatorname{Re}\langle F,y\rangle-\|A^* y\|^2-d\|y\|^2\) over rows supported in \(S_m\), extended by zero. Choose \(y=\chi h\) where \(\chi_s=\min(1,2(1-|s|/m)_+)\). Since \(AA^*\le T\), the loss is at most
\(\langle (1-\chi)h,(T+d)(1-\chi)h\rangle\).
Use (6) for \(1-\chi\) and \((T+d)h=F\). The remaining source term has absolute value at most \(\|h\|\|(1-\chi)^2F\|\le4\nu\sqrt b/m^2\), using the support outside \(|s|<m/2\). We have rounded this estimate up in (7). This argument never replaces a kernel by a kernel of truncated orbitals.

From \(m=256R\), \(\sqrt b\le (1+b)/2\), (1), and (7),
\[
 \frac{db}{2}
 \le G_m(d)-G_m(2d)+G(d)-G_m(d)
 \le\frac{1}{800R}+d\left(\frac{7b}{100}+\frac{1}{200}\right).
\]
It follows for \(R\ge32\) that
\[
                         b\le R/256.                                        \tag{8}
\]

Conversely suppose the normalized gap is uniformly at least \(\delta>0\). Then \(G(0)-G(t)\le t/\delta\) for a unit parent, where \(G(0)=\|Q_nu\|^2\), and \(\|(T+t)^{-1}F\|^2\le1/\delta\). Estimate (7) holds for arbitrary \(m,t>0\) in place of \(m,d\), with that resolvent norm. Thus
\[
 G_m(0)-G_m(2d)
 \le G(0)-G(2d)+G(2d)-G_m(2d)
 \le 2d/\delta+(4B/\delta+8\nu/\sqrt\delta)/m^2 .
\]
This implies (2) at sufficiently large \(R\). The converse explains the scale of the criterion and is not used in the forward proof.

## 5. Coherent sums of insertions at different sites

For a finitely supported tuple of possibly different parents \(g_i\), put \(u_i=c_i^\dagger g_i\), \(F_i=A u_i\), \(h_i=(T+d)^{-1}F_i\). Test the equation for \(h_i\) with \(X_i^2 h_i\) using (6), first clipping \(X_i\) to a bounded interval and then passing to the limit. Positivity gives
\[
 d\|X_i h_i\|^2\le B\|h_i\|^2+\nu\|h_i\|\|g_i\| .
\]
Thus, with \(W_i(s)=1+d(s-2i)^2/B\), translation of (8) gives
\[
 \sum_s W_i(s)\|(h_i)_s\|^2
 \le \left[(2+5/128)R/256+5/128\right]\|g_i\|^2 .
\]
For every \(s\), \(\sum_i W_i(s)^{-1}\le1+\pi\sqrt{B/d}/2\le52R\), by integration of the level sets of the decreasing profile on a lattice of spacing two. Cauchy at each marker and summation yield
\[
 \|A(H_*+d)^{-1} C\|^2
 \le 52R\left[(2+5/128)R/256+5/128\right].                                   \tag{9}
\]
This is the interference estimate. No common-parent condition across different \(i\)'s was used.

On any sequence of unit approximate eigenvectors at \(d\),
\(\psi=2(H_*+d)^{-1}A^* A\psi+o(1)\) and \(\|A\psi\|^2\to d\).
At fixed \(n\) the error remains \(o(1)\) under \(C^*\). Equation (9) now gives
\[
 \limsup \|C^*\psi\|^2
 \le 208\left[(2+5/128)/256+5/(128R)\right]<2 .
\]
Together with (3) this excludes \(d\) from the spectrum whenever the preceding count has gap at least \(d\).

## 6. Why excluding a single energy suffices

A positive branch could in principle leave zero below \(d\). For the cylinder, the projection onto the full zero space is norm-continuous in \(\kappa>0\) at each fixed \(n\). The following proof includes the required Hilbert-space estimate.

Represent a state by its alternating Slater coefficients \(a_k\) on integer tuples, normalized so the sum of \(|a_k|^2\) over strictly increasing tuples is its norm squared. Form
\[
 f(z)=\sum_{k\in\mathbb Z^n} a_k e^{-\kappa^2|k|^2/2} z^k
\]
on \((\mathbb C^\times)^n\). Gaussian decay gives normal convergence with derivatives on compact subsets. The contact conditions are exactly vanishing of \((z_i\partial_i-z_j\partial_j)f\) at \(z_i=z_j\). Indeed at sum \(s\), the pair Gaussian separates as \(e^{-\kappa^2 s^2/4}e^{-\kappa^2(k_i-k_j)^2/4}\). Alternation then gives order at least three along every diagonal. Equivalently \(f/\Delta^2\) is holomorphic and alternating, with \(\Delta=\prod_{i<j}(z_j-z_i)\). Divisibility holds also at intersections by dividing one diagonal at a time and extending the remaining vanishing from its dense smooth part.

Set \(\rho=(0,1,\ldots,n-1)\), \(r(x)=x+2\rho\) for strictly increasing \(x\). Define \(U_\kappa\) on a fresh copy of the increasing-tuple coefficient space by sending its \(x\)-th basis vector to the state with Laurent function
\[
 e^{-\kappa^2|r(x)|^2/2}\Delta^2\det(z_i^{x_j}) .
\]
For an increasing output \(y\), the polynomial coefficient is multiplied by
\(\exp[-\kappa^2(|r(x)|^2-|y|^2)/2]\).
Indeed \(y\) is a sum of permutations of \(x,\rho,\rho\), so \(|y|^2\le |r(x)|^2\) by rearrangement. Sorting also gives \(x_j\le y_j\le x_j+2(n-1)\). Thus the matrix has bounded row and column counts and bounded polynomial coefficients at fixed \(n\). The exponential factors are uniformly Lipschitz on compact positive \(\kappa\)-intervals since \(t e^{-a t}\) is bounded for \(t\ge0,a>0\). Consequently \(U_\kappa\) is bounded and norm-continuous, with range in \(K_n\).

For its inverse, divide on \(0<|z_1|<\cdots<|z_n|\), using
\[
 \Delta^{-2}=z^{-2\rho}\prod_{i<j}\sum_{l\ge0}(l+1)(z_i/z_j)^l .
\]
The increasing \(x\) coefficient of \(f/\Delta^2\), multiplied by \(e^{\kappa^2|r|^2/2}\), is
\[
 (La)_x=\sum_{(l_{ij})\ge0}\prod_{i<j}(l_{ij}+1)\,
 e^{-\kappa^2(r\cdot\gamma+|\gamma|^2/2)} a_{r+\gamma},
 \qquad \gamma=\sum_{i<j}l_{ij}(e_j-e_i),\quad r=r(x).
\]
Here \(r\cdot\gamma\ge3\sum l_{ij}\). For each fixed array the map \(x\mapsto r+\gamma\) is injective into all tuples, whose squared coefficient sum is \(n!\|a\|^2\). Minkowski therefore gives
\[
 \|L\|\le\sqrt{n!}\,(1-e^{-3\kappa^2})^{-n(n-1)} .
\]
This recovers every input of \(U_\kappa\) by density. On \(K_n\), uniqueness of the Laurent expansion of the holomorphic quotient on the full polyannular domain, together with alternation, gives \(U_\kappa La=a\). Thus \(P_n=U_\kappa(U_\kappa^*U_\kappa)^{-1}U_\kappa^*\) is norm-continuous. No estimate uniform in \(n\) is inferred from the displayed inverse bound.

At fixed \(n\), \(H_*\) is norm-continuous by continuity of the two normalized pair vectors (one for each parity) and the finite sum over pairs. Hence \(\inf\sigma(H_*+P_n)\) is continuous. At \(\kappa=.70\) the archived wide proof gives \(H^2\succeq .010347 H\) and \(H\le1.1H_*\) with the same kernel, so this infimum exceeds \(d\). Starting with \(n=2\), exclusion of \(d<1\) by Sections 2–5 prevents the infimum from crossing it, proving the uniform gap by induction. All statements respect total momentum.

Finally \(H\ge L_{\min}\widehat H\) and \(L_{\min}=L_0=\Lambda_F(\kappa)\) on this interval by the parity estimate. The gain would therefore be \(d\Lambda_F\) in physical units. The archived outer regimes already exceed \(d\) in their respective normalized units. Their use, including the inherited wide quartet comparison, is separate from (1).

### A shorter, qualitative formulation on the full lattice

The following condition is also equivalent to a uniform gap on the interval. For every exact parent \(g\), at just the orbital 0, find a full marker vector \(y\) such that
\[
         A^*y=Q_n c_0^\dagger g,\qquad
         \|y\|^2\le M\|g\|^2                                                   \tag{10}
\]
with one finite \(M\) independent of count and \(\kappa\). There is no prescribed decay of \(y\) and no joint estimate over centers in (10). Indeed
\(h=A(H_*+d)^{-1}A^*y\), where the operator on \(y\) is a contraction by polar decomposition. For **every real** \(R\ge R_0=\max(32,256 M)\) this gives (8) directly. Section 5 requires no integrality of \(R\). Inductively assume the preceding gap is at least \(R_0^{-2}\). For each \(d\in(0,R_0^{-2}]\), set \(R=d^{-1/2}\). Equations (3) and (9) exclude this \(d\), proving the gap at count \(n\). This version needs neither continuation nor the wide-side anchor in the middle. Conversely a gap \(\delta>0\) gives \(y=A(H_*)^+u\) of squared norm at most \(\|g\|^2/\delta\).
One can also use a direct bound (8) at just one \(R\), with no exact inverse. These versions explain why the singular behavior of the **finite-center** exact inverse in the companion note is worth distinguishing from the needed bound.

## 7. How this bears on the exact-projection proposal

The full center projections decrease strongly to \(P_n\) because their common range is exactly \(\ker A\). Put \(E_j=p_j-p_{j+1}\) with \(p_0=I\). For one fixed \(u\),
\[
 \sum_{m\ge1}\|(p_m-P_n)u\|^2=\sum_{j\ge1}j\|E_j u\|^2 .
\]
The converse argument following (7), taking \(t\downarrow0\), shows that a uniform gap would give a uniform first moment via an \(O(m^{-2})\) tail. This direction does not prove a gap. For an earlier radius \(l\le m\), the left side of (2) is bounded above by
\[
 \|(p_l-p_m)u\|^2+
 \inf_{y\ {\rm on}\ S_l}\left(\|(I-p_l)u-(A^{(l)})^*y\|^2+2d\|y\|^2\right).
\]
The split is orthogonal, and all terms use the same \(g\). A first-moment bound would address the first term. A quantitative control of the cost of approximating the early correction is still needed in this argument. Neither a first-moment implication by itself nor sufficiency of bounded \(Z_n\) alone is asserted.

### Optional safe local formulation of (1)

The soft test admits norm-controlled orbital cutoffs. Keep both indices of a row in \([-b,b]\), with \(b>m\), leaving normalization unchanged. Write \(\widetilde H_m\) for the resulting sum of squares. The row error is at most
\(\eta=\frac12\sum_{|r|>2b-m}|v_r|\) by the triangle inequality and CAR. Both full and cut row norms are at most \(\|v\|_1/2\), so
\(\|H_m-\widetilde H_m\|\le e=(2m-1)\|v\|_1\eta\) uniformly in count.
For \(f_d(x)=2d/(x+2d)-d/(x+d)\), the resolvent identity bounds the error in \(f_d\) by \(3e/(2d)\).

A sufficient local inequality on the full Fock space of the window is
\[
 c_0 f_d(\widetilde H_m)c_0^\dagger
 \ \preceq\ aI+b_0\widetilde H_m,\qquad b_0\ge0,\qquad
 a+3e/(2d)+b_0(2m-1)\eta^2\le1/(800R).
\]
Indeed it lifts as an even operator, and the expectation of the last Hamiltonian in a true parent is at most \((2m-1)\eta^2\|g\|^2\). This is only a sufficient option. It could be very large and has not been tested. The cutoff argument applies to softened resolvents. It gives no norm approximation of the exact kernel projections.
