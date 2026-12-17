# Bounded mathematical review and coverage audit

Prepared 17 December 2026. This is an AI-assisted review record, separate from the original research worker's own checks and from external human review.

## Reviewed logical chain

The manuscript collaboration reviewed the continuation's exact row transport, the one-dimensional conjugation estimate, the cut comparison, and the projection-angle recursion. The review checked that the triple identity lifts to all physical particle sectors, that the locality argument controls conjugation without a uniform global norm estimate on `W`, and that the finite-box-to-full-lattice distance comparison uses kernel inclusion in the correct direction. No unresolved substantive gap was identified in that review. This record describes the review performed; it does not assert formal proof-assistant verification or completed independent human refereeing.

The current repository preparation re-read the parameter-dependent estimates and compared the continuation's pair normalization with the archived cylinder manuscript. It verified the additive range corollary and its overlap with the independently analytic wide-cylinder appendix. It did not rerun a new discovery search or all historical certificate calculations.

## Parameter change

The supplied continuation chooses `b=2/3`. Its estimates use `0<b<1`, elapsed time at most one, and convergence of the weighted locality series under `b exp(1/4)<1`. The choice `b=3/4` satisfies all of these assumptions. Every constant must be evaluated at the new cap: `P_*`, `S`, `D_*`, `Z_*`, `J`, `A_0`, the scale recursion, `K`, `B`, `c`, `C_*`, `G`, and finally `M`. The original numerical value of `M(2/3)` is not reused.

The original final sentence saying the sole parameter restriction was `t<=2/3` is retained as part of the unchanged source. The separate coverage note states and justifies its extension. The finite rational checker is fixed at `t=1/2`; it does not establish the parameter extension.

## Independent wide-cylinder input

The archived cylinder appendix “A wide-cylinder estimate from the planar two-field proof” explicitly avoids the newer finite matrices and uses the original hand-checkable two-field planar argument. It proves a physical coefficient above `1/94` through `kappa=sqrt(2)*pi/8`. The overlap with `sqrt(log(4/3))` is certified by the printed scalar inequalities. The elementary parity estimates also give `L_max<2` in the wide range, which converts this branch to the same normalized `1/M` bound.

The stronger `1/100` all-circumference theorem and the earlier `10^-4` reductions retain their original computational dependencies. The new proof supplies an independent positive constant, not a manual replay of those larger certificates.

## Finite verification

Both original exact checkers are preserved and have reproducible expected outputs. The new wrapper performs byte-for-byte output comparisons and exact rational endpoint checks. The [verification record](../../verification/cylinder_zero_mode/README.md) reports the fresh executions and source preservation. No finite-box sample or numerical fit is used as a substitute for an analytic all-particle theorem.
