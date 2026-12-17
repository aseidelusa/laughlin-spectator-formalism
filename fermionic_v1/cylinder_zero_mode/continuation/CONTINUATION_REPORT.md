# Fermionic Laughlin cylinder continuation

**Verdict — independent hand-checkable closure.**

For every finite \(N\ge 2\), every total momentum and every \(0.70\le\kappa\le0.95\), the seven-page [proof](CONTINUATION_DERIVATION.pdf) gives
\[
 \widehat H_N\succeq M^{-1} Q_N,\qquad
 H_N^2\succeq (L_{\min}/M) H_N.
\]
The positive constant is explicit in (16). It is extremely small as a gap bound. This proof removes the dependence of **positivity** on the archived middle-interval matrices. The stronger archived constants still have their original dependencies. The normalization and outer-interval inputs are unchanged.

## The requested estimate

For \(g\in K_{N-1}\) and \(u=c_0^\dagger g\), take the representing vector of
\(A\psi\mapsto\langle Q_N u,\psi\rangle\) in the closure of the physical extraction range. Then
\[
 A^\dagger y=Q_Nc_0^\dagger g,\qquad \|y\|^2\le M\|g\|^2 .
\]
The residual is zero. The proof establishes the norm bound first for the functional by an independent estimate on all physical states. It never divides by the insertion norm. This closes route C directly, with no need for a first-crossing argument. The result concerns complete rows on the full lattice. The preceding finite-center inverse obstruction remains valid.

## How to check the proof

1. In §2 set \(t=e^{-\kappa^2}\) and use shortest-pair units. A pair moves inward by \(l\) with generator coefficient \(-6l\,t^{l(R-l)-1}\) at initial separation \(R\). The cubic zero cancels the derivative defect on exact triples. A triangular choice of triple rows turns this into an identity on arbitrary physical states. Its marked coefficients have uniformly bounded absolute row and column sums.
2. In §3 the important count is four support sites per move. Long moves have exponential tails. The counting proof on page 4 controls the full conjugation without a uniform norm bound on the many-particle evolution. Page 5 uses this both for the marked contact comparison and for changing the evolution across a spatial cut.
3. In §§4–5 isolate the two orbitals shared at a split. The resulting angle bound improves under overlap by (14). Averaging overlapping splits costs a convergent product. Embedding a finite box by zero sends every box ground to a full ground, giving the needed direction of the distance inequality. No approximation of exact projections is involved.

## Verification and sources

The proof is analytic. The standalone standard-library check verifies exact rational identities at \(t=1/2\) on orbitals \([-4,5]\). It checks the marked identity on all 627 Slater columns at counts 2–5 and zero residuals on the 49 evolved admissible patterns at counts 2–4. This is a finite sign and transport check. The uniform conclusions come from the proof. There is no fitted or sampled spectral bound.

~~~sh
python3 -B check.py | cmp - check.txt
pdflatex -halt-on-error CONTINUATION_DERIVATION.tex
pdflatex -halt-on-error CONTINUATION_DERIVATION.tex
~~~

Inputs were the preceding fermion-zero-mode package and the local cylinder normalization, corresponding to the supplied v0.6-draft source at commit 2f48d5772e9becb0ebdbe65e80d6fefe2ddab121. The inverse-square calculation in (5) is of Calogero–Sutherland type and is derived in place. No external gap or propagation theorem, solver, certificate replay, additional worker or publication was used. Verification was by the same worker, without outside review.

**Timing.** UTC, 16–17 December 2026. Conservative start 23:21:46 using the attachment timestamp, first recoverable clock check 23:23:05, research cutoff 00:11:46, hard deadline 00:21:46. Packaged at 23:45:52 after 24 min 6 s of budget time. Finished early after the independent proof and verification. See [log](LOG.md).
