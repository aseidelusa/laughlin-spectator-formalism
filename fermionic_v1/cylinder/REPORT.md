# Full fermionic V1 interaction on the infinite cylinder

Research draft, 15 December 2026

## Result

Set the magnetic length to one and the circumference to $2\pi/\kappa$. Use all orbitals in $\mathbb Z$, any finite $N\ge2$, and the full Gaussian interaction, with no cutoff on hopping distance. For the physical projected contact derivative normalized to unit planar pair energy, the ordered orbital sum gives

$$
 Q_s=\sum_{i+j=s}(i-j)e^{-\kappa^2(i-j)^2/4}c_jc_i,\qquad
 H=\frac{\kappa^3}{\sqrt{2\pi}}\sum_s Q_s^\dagger Q_s .
$$

For every $\kappa>0$ an elementary bound above the entire zero-mode space is
$$
 \operatorname{gap}(H)\ \ge\
 \frac{(1+\kappa^2)^{3/2} e^{-2\kappa^2}}{100}.
$$
The more informative comparison uses the exact two-particle gap
$$
 \Lambda(\kappa)=8\sqrt{2/\pi}\,\kappa^3
          \sum_{j\ge1}j^2 e^{-2\kappa^2j^2}.
$$
Write $D_s=\kappa^{3/2}(2\pi)^{-1/4}Q_s$ and $L_s=\sqrt{2/\pi}\,\kappa^3\sum_{r\equiv s\bmod2}r^2 e^{-\kappa^2r^2/2}$. The coefficient-one projector Hamiltonian is $\widehat H=\sum_s D_s^\dagger D_s/L_s$. It assigns unit energy to each interacting two-particle direction. The physical Hamiltonian assigns $L_0$ and $L_1$ according to the parity of the sum, with $L_0=\Lambda<L_1$.

The proof gives $H^2\ge(\Lambda/100)H$ and $\widehat H^2\ge\widehat H/100$, also on every total momentum sector. For the bare sum of $Q_s^\dagger Q_s$, multiply physical gap bounds by $\sqrt{2\pi}/\kappa^3$. The common zero modes have cubic vanishing at every coincidence.

| Inverse radius | Guaranteed bounds |
| --- | --- |
| All positive $\kappa$ | Both $\operatorname{gap}(H)/\Lambda$ and $\operatorname{gap}(\widehat H)$ are at least $1/100$. |
| $0<\kappa\le0.357$ | Both absolute gaps are at least the frozen F11 coefficient $0.2416561893138948096\ldots$. |
| $0<\kappa\le0.3865$ | Both absolute gaps exceed $6/25$. |
| $0<\kappa\le\sqrt2\pi/8$ | The separate hand argument using F-AN2 gives physical gap $>1/94$, with a positive double contact retained. |
| $0<\kappa\le0.70$ | The three fields give $H^2\ge.010347H+.07D$ with $D$ the ordered disjoint double contact. |
| $0.70\le\kappa\le0.95$ | One polynomial interpolation gives $H^2\ge.01J+.00025H+.07D$, where $J=\sum_s L_sD_s^\dagger D_s$. |
| $\kappa\ge\sqrt{\log(32/13)}\simeq0.949098$ | Both normalized gaps are at least $1/30$ by scalar row estimates and four spectator contacts. |
| $x=e^{-\kappa^2}\le3/20$ | Both normalized gaps are at least $(1-42x^2)(1-9x^4)$, exceeding $1/2$ for $x\le1/10$. |

One elementary function of $x=e^{-\kappa^2}$ that lower bounds both normalized gaps is
$$
 b(x)=\frac{1+99(1-x^2)^{200}}{100}.
$$
The weighted comparison in Section 8 is useful here. From $H^2\ge dJ$, weighted Cauchy–Schwarz on the range of $H$ gives $\widehat H^2\ge d\widehat H$. This keeps the physical moment constraints intact. The argument gives $d=.0102$ through $\kappa=.95$.

A pair separated from the other particles gives $\Lambda$ in the physical spectrum and one in the projector spectrum at each $N$. The upper bound also holds at fixed momentum for $N\ge3$. Thus the normalized gaps tend to one uniformly in $N$ in the thin limit. Section 5 of the [F11 supplement](asymptotic/f11_cylinder.pdf) gives a stronger analytic lower bound for both normalized gaps. With $\gamma=0.2416561893138948096\ldots$ the certified planar coefficient, it reads
$$
 g(\kappa)=b(x)+\frac{\gamma-.01}{1+[7(x^{-1}-1)]^{80}}.
$$
It tends to $\gamma$ at large radius and one at small radius. The piecewise bounds in the table can be stronger at a specified radius.

## Evaluating the estimates

The [calculator](examples.py) uses integer interval arithmetic. For example, run `python3 -B examples.py 0.35 4/5 1 3/2 2`. It takes positive decimal or fractional values of $\kappa$. The output gives lower bounds rounded down, with a factored physical answer for $\kappa\ge4$ to keep the exponentially small scale visible.

| $\kappa$ | Physical gap at least | Projector gap at least |
|---:|---:|---:|
| 0.35 | 0.24165618 | 0.24165618 |
| 0.80 | 0.01006818 | 0.0102 |
| 1 | 0.02908071 | 0.03333333 |
| 1.5 | 0.12751739 | 0.53282967 |
| 2 | 0.01688889 | 0.98590957 |

The calculator takes account of the stronger bounds in individual regimes. Changes between proof regimes can produce jumps in the table of guarantees. The functions $b$ and $g$ above are analytic throughout.

## Proof and checks

The [main paper](fermion_cylinder.pdf) and [LaTeX source](fermion_cylinder.tex) contain the full proof and integer data. Exact physical extraction eliminates the constant, linear and cubic triple moments. Sampled Jacobi rotations retain the alternating four-particle trace. The comparison with double contact uses a scalar Laguerre recurrence. The same three emission arrays work through $\kappa=.95$. In the wide regime a rank-one bound on each Fourier factor reduces the error estimate to three scalar sums of squares. In the thin regime one can skip the oscillator calculations. A projection onto two vacant sites permits four spectator contacts to pay for the occupancy weights in the tagged-pair square. The infinitely many residual orbital contributions are charged to the pair norm by Pauli exclusion at fixed marker, uniformly in $N$.

The **all-radius proof is computer-assisted**. The certificate uses 23 four-particle pivots of order at most five, finite scalar comparisons, and 122 intermediate matrices of order 18. One degree-60 interpolation with a contour remainder covers the full interval $[.70,.95]$, including its endpoints. No numerical optimizer enters any proof. [Independent reconstruction](independent/new_audit.md) from the printed tables checked the 2,196 intermediate pivots separately at high precision. Sections 7 and 8 and Appendices A and B are designed for hand checking. Section 5 is scalar once the quartet comparisons are granted. Appendix C supplies a second exact check of those comparisons. After integer changes of basis, square roots truncated at four decimal places suffice to prove strict row dominance in all 23 rows, with truncation errors included. The wide-cylinder appendix uses the cited planar contact inequalities. The all-radius theorem is independent of those optional planar inputs.

For three and four fermions a [four-page supplement](few_particles/few_particles.pdf) improves the normalized bounds to $0.51$ and $0.02$, respectively, at every radius. It separates the fifth Hermite order at large radius. On the rest of the axis it counts the three exact null directions of the tagged exchange matrix and checks three univariate determinant signs by summation by parts. [A second verifier](few_particles/independent.py) recovers the polynomials by integer determinants in a large base. The lift to four particles retains the entire disjoint-pair term.

For exactly three fermions a separate [two-page hand proof](three_particles/threebody.pdf) gives both normalized gaps at least $0.27$ for every $\kappa>0$. It uses an explicitly summed Fourier trace and the scalar estimates of Section 7.

The [F11 supplement](asymptotic/f11_cylinder.pdf) uses a separate argument. After rescaling the sampled packets, complete them to an orthonormal family in additional vacuum modes. Compression of a normally ordered inequality then transfers the finite Fock comparison exactly. Only scalar frame and tail bounds remain, besides replaying the archived F11 witness.

The [limitation note](limitation/obstruction.pdf) proves that the specific separation into trimer star squares, diagonal orbital prices and a spectator energy budget cannot close near $\kappa=\sqrt{\log2}$, even after rescaling both pair parities freely. This explains the use of additional four-particle information. The obstruction concerns that proof method alone.

## Reproduce

Use Python 3.10 or newer for the whole package. The main verifier also runs on Python 3.9. Keep assertions enabled. All checkers use only the standard library. Run **python3 -B run_all.py** from this folder to replay all checks, including the independent arithmetic audits. The shorter individual commands are given below.

~~~sh
python3 -B verify.py
python3 -B asymptotic/verify_asymptotic.py
python3 -B limitation/obstruction_check.py
python3 -B three_particles/check.py
python3 -B few_particles/verify.py
python3 -B few_particles/independent.py
python3 -B independent/tables.py
python3 -B independent/quartet_rows.py
python3 -B independent/new_audit.py fermion_cylinder.tex 148
~~~

The first five are the proof checks for their respective results. The next three give independent exact checks. The last is a high-precision diagnostic for the largest calculation. See the [main transcript](verification.txt), [F11 transcript](asymptotic/verification.log), [obstruction replay](limitation/obstruction-replay.txt) and [research journal](JOURNAL.md). Two passes of pdfLaTeX suffice for each standalone source.

## Scope, open questions and attribution

These are finite-particle operator inequalities on the infinite orbital lattice. Finite orbital windows with edges, a particular infinite-particle representation, and a neutral gap at a specified finite-cylinder boundary are outside the claims. No conjectural estimate is used for the stated bounds. A short fully manual proof throughout the intermediate interval remains open. The thresholds are sufficient and no optimality is claimed. The research draft has undergone exact arithmetic checks and AI-assisted mathematical review. It has not undergone independent human peer review or proof-assistant formalization.

The spectator construction, planar polynomial and four-particle trace come from Alexander Seidel and Xiang Tang, [Spectator methods for Laughlin spectral gaps, v0.4-draft](https://github.com/aseidelusa/laughlin-spectator-formalism/releases/tag/v0.4-draft). The F11 checker and witness in the supplement are unchanged copies, with [attribution and license notices](asymptotic/f11/ATTRIBUTION.md). The main paper gives the orbital-convention reference and the Mehler identity citation. No external spectral gap theorem is assumed for the cylinder.
