# Exact zero modes and the middle cylinder interval

**Verdict — promising structural gain, with a physical obstruction.** A single-scale test on insertions into true grounds would bypass the three compressed trimer comparisons and the two parity budgets. I proved the implication, including control of coherent insertions with different parents. I did **not** prove the new test independently of the known gap. The archived computer-assisted proof remains necessary for the established all-width result.

## What would suffice

Use the archived normalized rows \(A_s\) on the full cylinder. Let \(H_m=\sum_{|s|<m}A_s^\dagger A_s\) include **all orbital pairs** at these centers. Find one integer \(R\ge32\). Put \(m=256R\) and \(d=R^{-2}\). The missing estimate is
\[
 \boxed{\left\langle c_0^\dagger g,
 \frac{dH_m}{(H_m+d)(H_m+2d)}\,c_0^\dagger g\right\rangle
 \le \frac{\|g\|^2}{800R}}
\]
for all finite \(N\ge3\), \(0.70\le\kappa\le0.95\) and every \(g\in K_{N-1,\kappa}\), with all momenta allowed. The insertion is unnormalized. One working scale implies \(\operatorname{gap}\widehat H\ge d\) and \(\operatorname{gap}H\ge d\Lambda_F(\kappa)\) there. Conversely a uniform gap would give this estimate at all sufficiently large scales. The constants are loose. A direct computation even at \(R=32\) would entail 16,383 complete center rows, so the gain is in the form of the estimate, not a small finite calculation.

There is a shorter equivalent qualitative target on the full lattice. For just one insertion site require
\[
 Q_Nc_0^\dagger g=\sum_{s\in\mathbb Z}A_s^\dagger y_s,\qquad
 \sum_s\|y_s\|^2\le M\|g\|^2
\]
with \(M<\infty\) uniform. No prescribed multiplier decay or coherent-parent assumption is necessary. This criterion alone gives a normalized gap of at least \(\max(32,256M)^{-2}\).

**Why this is enough.** An approximate eigenstate at a possible first loss of the inductive gap must have exact-child capture at least two in the limit. I added the square of \(A_r f_s-A_s f_r\) to the marked Gram operator. It vanishes on physical extractions and cancels all disjoint-pair hopping in the auxiliary extension. A second-moment bound in \(s-2i\) then controls interference for arbitrary families \(c_i^\dagger g_i\). The test above forces limiting capture at most \(3913/2048<2\). For the single-scale version, a bounded Laurent-series division argument at fixed count gives continuity of the complete kernel projection. This prevents eigenvalues emerging from zero below the forbidden energy. See [the derivation](DERIVATION.md), especially Sections 4–6.

## What fails

The [three-particle obstruction](OBSTRUCTION.md) uses actual parents at total momentum zero and complete rows.

* A single normalized parent has finite first projection moment, yet the minimum norm of an **exact finite-center** multiplier for \((I-p_m)c_0^\dagger g\) grows at least as \(c_\kappa m^{-5/2}e^{\kappa^2m^2/5}\). This is why the distinction between the full inverse and finite approximate inverses matters.
* For a second fixed parent, on infinitely many bands \([m,4m)\) in absolute center label, the preceding increment vanishes but the ratio of the current increment norm to the corrected band residual norm exceeds \(0.6 e^{45\kappa^2m^2/4}\). The first selected band already gives a factor above \(10^{38}\). The absolute increments can be small. These results leave room for a signed argument with a summable additive error.

I did not establish that bounded \(Z_N\) or the exact first moment alone suffices. The loss recurrence by itself can still lose a power of \(N\).

**Best next task.** Construct an approximate multiplier for \((I-p_m)c_0^\dagger g\) that discards the expensive near-null components, targeting the squared residual plus \(2d\) times squared multiplier norm in (2) of the derivation. This one variational estimate suffices without following every successive correction.

## Dependencies and checks

I used the supplied prompt and private handoff as the problem source, the [pinned v0.6 guide](https://github.com/aseidelusa/laughlin-spectator-formalism/blob/2f48d5772e9becb0ebdbe65e80d6fefe2ddab121/fermionic_v1/cylinder_hand_reduction/ARCHIVE_GUIDE.md), the local reduction §§1–2 and 7, and the [base cylinder paper](https://github.com/aseidelusa/laughlin-spectator-formalism/blob/2f48d5772e9becb0ebdbe65e80d6fefe2ddab121/fermionic_v1/cylinder/fermion_cylinder.tex). The new middle implication uses the elementary pair-scale estimate in §8 and, for continuation, the wide endpoint from §5 including its quartet input. It does not use the middle quartet, trimer tail or matrix certificates. The all-width extension still uses the outer proofs of §§5, 7–8. The marked-tail estimate here is independent of §6.1.

The obstruction and constants are analytic. No numerical extrapolation, optimization, broad search or full certificate replay was used. The small standard-library [check](check.py) verifies rational scalar bounds and selected Slater signs and exponents. It does not machine-prove the operator argument. [Output](check.txt) and [research log](LOG.md) are included.

**Time and replay.** UTC on 16 December 2026. Start 21:21:35, research cutoff 22:11:35, delivery deadline 22:21:35. Research finished at 21:43:49. Packaging at 21:44:12 after 22 min 37 s. I finished early after resolving the single-scale implication and the physical inverse obstruction. The independent estimate is a separate open problem.

I used unzip -l and unzip -p to inspect both source files, cmp to verify the duplicate prompt, curl for the pinned archive guide, and selective local source reads. Reproduce the small checks in this directory with

~~~sh
python3 -B check.py | cmp - check.txt
~~~

The same check passed under Python 3.14. The package contains only this investigation's files.
