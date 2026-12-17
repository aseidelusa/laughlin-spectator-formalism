# A range corollary for the cylinder zero-mode proof

**Editorial research note — 17 December 2026.** Prepared with AI assistance.

The unchanged [continuation](continuation/CONTINUATION_DERIVATION.pdf) states its main theorem on $0.70\le\kappa\le0.95$. Its displayed estimates support a larger parameter cap. Combined with the existing analytic wide-cylinder appendix, this gives a uniform positive fraction of the two-particle gap at every circumference, without the archived middle-interval or quartet finite matrices. The original theorem, report, verification files and log retain their original statements and provenance.

## Result

Use the full orbital lattice $\mathbb Z$, the physical fermionic $V_1$ Hamiltonian $H=H_{N,\kappa}$ in the cylinder paper's plane unit-energy normalization, and the pair-projector Hamiltonian $\widehat H$. Let $Q_N$ project onto the complement of their **entire common zero-mode space**. Define

$$
\kappa_0=\sqrt{\log(4/3)},\qquad
\kappa_{\rm w}=\frac{\sqrt2\pi}{8},\qquad
\Lambda_F(\kappa)=8\sqrt{\frac2\pi}\,\kappa^3
\sum_{j\ge1}j^2e^{-2\kappa^2j^2}.
$$

There is an explicit finite constant $M_{3/4}$, independent of $N$, momentum and circumference, such that for **every $\kappa>0$, every finite $N\ge2$, and each total orbital momentum sector**,

$$
\widehat H\succeq M_{3/4}^{-1}Q_N,\qquad
\widehat H^2\succeq M_{3/4}^{-1}\widehat H,\qquad
H^2\succeq\frac{\Lambda_F(\kappa)}{M_{3/4}}H.
$$

A sharper physical bound is $H^2\succeq d_{\rm an}(\kappa)H$, with

$$
d_{\rm an}(\kappa)=
\begin{cases}
1/94,&0<\kappa\le\kappa_{\rm w},\\
\Lambda_F(\kappa)/M_{3/4},&\kappa>\kappa_{\rm w}.
\end{cases}
$$

On $\kappa\ge\kappa_0$, the continuation alone supplies the normalized gap and its full multiplier assertion, with cost $M_{3/4}$. The global result additionally uses the archived analytic wide-cylinder proof.

## The new constant and the parameter audit

Set $b=3/4$ in the continuation's estimates and **reevaluate the entire chain**

$$
P_*,S,D_*,Z_*,J,A_0,\eta,\delta,C_0,k,(N_i),K,B,c,C_*,G.
$$

The continuation defines $P_*$ in (2), $S,D_*,Z_*$ in (6), $J$ in Section 3, $A_0$, the recursive scales and $K$ in (7)–(8) and their intervening definitions, $B=JK$, and $c,C_*,G$ in (12), (13), and (15). Its formula (16) then gives

$$
M_{3/4}=P_*G K^2\exp(2KZ_*),
\qquad\text{all quantities evaluated at }b=3/4.
$$

This is a new constant, distinct from the original cost at $b=2/3$. For example, $P_*=102400/3087$ at the new cap. The recursive definitions are finite; no useful numerical size is claimed.

Every use of the cap has the following justification:

- The pair-norm, triple-row and generator coefficient estimates use $0<t\le b<1$. Their polynomially weighted geometric sums converge for $b<1$.
- The weighted interaction sum $J=1+48\sum_{R\ge3}R^3b^{R-2}e^{(R+1)/4}$ requires $be^{1/4}<1$.
- Ordered time integrals and evolution bounds use $b\le1$.
- The triangular inverse bound uses $e^S$ without a smallness condition on $S$. The subsequent recursion and angle estimates require only finite constants. The transport identities are algebraic, including their extension to $t=0$.

There is no additional threshold at $b=2/3$. At the new cap the required strict inequality has the exact elementary proof

$$
e^{1/4}<\sum_{n\ge0}4^{-n}=\frac43,
\qquad \frac34e^{1/4}<1.
$$

Thus the continuation applies uniformly on $0<t=e^{-\kappa^2}\le3/4$, equivalently $\kappa\ge\kappa_0$.

## Exact overlap and the global comparison

The appendix **“A wide-cylinder estimate from the planar two-field proof”** in [fermion_cylinder.tex](../cylinder/fermion_cylinder.tex) gives

$$
H^2\succeq(d_0-\varepsilon(x))H+D/100,
\qquad d_0-\varepsilon(x)>1/94
\quad\text{for }x=2\pi^2/\kappa^2\ge64,
$$

with $D\succeq0$. This is the same physical normalization and covers $0<\kappa\le\kappa_{\rm w}$. It uses the original hand-checkable planar two-field input **F-AN2** and is independent of the new cylinder finite matrices.

The overlap is exact. Taylor's formula gives

$$
e^{29/100}>
1+\frac{29}{100}+\frac{29^2}{2\cdot100^2}
+\frac{29^3}{6\cdot100^3}
=\frac{8016689}{6000000}>\frac43.
$$

Using $\pi>31/10$,

$$
\log(4/3)<\frac{29}{100}<\frac{961}{3200}<\frac{\pi^2}{32},
\qquad\kappa_0<\kappa_{\rm w}.
$$

A rational check of the stated bound on $\pi$ is $\pi=4(\arctan(1/2)+\arctan(1/3))>505/162>31/10$, using $\arctan x>x-x^3/3$. The overlapping endpoints are approximately $0.5363600213$ and $0.5553603673$.

The original cylinder paper's elementary parity estimates in Section 8 prove $L_{\min}=L_0=\Lambda_F$ for all $\kappa>0$ and $L_{\max}<1.1<2$ throughout the wide interval. Therefore the wide bound also gives

$$
H\succeq Q_N/94,\qquad H\preceq2\widehat H,
\qquad\widehat H\succeq Q_N/188.
$$

The continuation's definitions imply $P_*\ge1$, $K\ge1$, $G>512$, and hence $M_{3/4}>512>188$. The same constant consequently works in the normalized bound for every $\kappa>0$. The common-kernel comparison $H\succeq\Lambda_F\widehat H$ and the spectral theorem give the global physical bound. The direct wide estimate retains the sharper first branch of $d_{\rm an}$.

## Scope and research credit

This is a uniform positive fraction in the pair-projector normalization and relative to the exact two-particle scale. The physical scale $\Lambda_F(\kappa)$ tends to zero as $\kappa\to\infty$; the physical energy gap has no circumference-independent positive lower bound.

The original all-circumference factor **$1/100$** remains the stronger computer-assisted result, with its original certificate dependencies. The continuation assumes no archived middle-interval or quartet finite-matrix inequality. The global conclusion retains the analytic planar input used by the archived wide appendix. The finite continuation check at $t=1/2$ checks signs and transport identities; the uniform bounds and this corollary are analytic.

The research route was inspired by the **Moore–Read exact-zero-mode handoff originating in Xiang Tang's particle-loss argument**. The final cylinder proof developed a separate inward-flow, constraint-transport and angle argument. It inherits no Moore–Read gap theorem.

Sources: the unchanged [continuation source](continuation/CONTINUATION_DERIVATION.tex) and [report](continuation/CONTINUATION_REPORT.md); Section 8 and the named wide appendix of the [cylinder paper](../cylinder/fermion_cylinder.tex); and [*Fermionic V1: two human-checkable planar gap proofs*](../analytic/Fermionic_V1_Human_Checkable_Proofs.tex), Section 1 and Appendix C, indexed as **F-AN2** in [RESULTS.md](../../RESULTS.md).
