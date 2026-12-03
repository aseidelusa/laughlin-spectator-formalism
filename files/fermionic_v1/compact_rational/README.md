# Compact rational fermionic estimates on the plane and sphere

**Status: partial review; full finite-certificate replay pending.**

This folder preserves the fifteen-page manuscript [Spectator estimates for the fermionic Laughlin gap](Spectator_Estimates_Plane_and_Sphere.pdf), supplied by Xiang Tang as `New_Fermionic_HandCheck(1).pdf`. The PDF is unchanged. It presents stronger bounds with explicit rational coefficient data and a transfer to sufficiently large spheres. Its companion LaTeX source and full verifier were not supplied with this snapshot.

The original [two-field and seven-field planar proofs](../analytic/README.md) are retained in full and remain the recommended starting point for readers seeking the smallest arithmetic worksheets. They are not superseded by the manuscript in this folder.

## Statements in the manuscript

The normalization is one unit per unordered-pair relative-angular-momentum-one projector. The operator $D_N$ sums products over **ordered choices of disjoint unordered pairs**. Both calculations state

$$
H_N^2\geq\gamma H_N+\frac13D_N.
$$

| Calculation | Exact planar coefficient $\gamma$ | Simple lower bound | Four-particle blocks | Largest quotient matrix | Schur pivots |
| --- | --- | --- | --- | --- | --- |
| Short | $4938467967877907/78998944088064000=0.0625130883062\ldots$ | $1/16$ | 12 | $6\times6$ | 33 |
| Extended | $23614731517051289/123695058124800000=0.190910872875985\ldots$ | $19/100$ | 24 | $12\times12$ | 135 |

On the plane, the statements cover every particle number $N\geq2$ and every angular-momentum sector. On the sphere, the manuscript proves the corresponding inequality with any $c<\gamma$ at sufficiently large flux $Q$, simultaneously for all $N\leq Q+1$. No explicit threshold $Q_c$ is supplied. The endpoint $\gamma$ is therefore a planar bound and a spherical asymptotic lower limit, not a claimed bound at every finite flux.

## Reading and checking

1. Read Theorem 1 and Sections 2–4 for the pair–spectator reduction, occupation estimates, tail bound, and physical four-particle quotient.
2. Read Section 5 for the spherical transfer. The errors are bounded relative to $H_N^{(Q)}$, uniformly in particle number; the common pair kernel is identified before transferring positivity.
3. Consult Appendix A for coefficients and Appendix B for the claimed pivot comparisons. Page 14 gives a direct one-variable description of the physical pair-contact amplitudes and an alternative matrix formula.
4. Read [REVIEW.md](REVIEW.md) for the precise scope of the review and the distinction between a compact rational certificate and arithmetic arranged for practical hand verification.

The [limited check record](../../verification/compact_rational/fermionic_v1/README.md) covers the scalar budgets and five occupation-test margins. Its [check script](../../verification/compact_rational/fermionic_v1/check_scalar_budget.py) does **not** reconstruct the four-particle matrices, check their pivots, or certify the full theorem.

The PDF names these additional files, which are **not included**:

- `Fermionic-Laughlin-hand-bound.tex`
- `verify_fermionic_hand_bound.py`

The reproduction command printed in the PDF requires that pair. The full 33- and 135-pivot worksheets, the low-channel trimer margins, and the companion small-flux matrix checks have not been independently replayed for this package.

## Method and provenance

The proof uses pair–spectator exchange channels and the physical four-particle contact quotient. It does not prove a fermionic whole-spectator-space $G_n(1,1)$ lower bound. The final proposed verification uses exact rational arithmetic without an SDP solver; numerical search was used to select the coefficients.

The PDF explicitly discloses ChatGPT assistance with mathematics, code, and writing. This particular attachment does not identify an exact model or settings, so none are inferred here. The repository [AI-assistance statement](../../AI_ASSISTANCE.md) and [provenance record](../../PROVENANCE.md) describe the broader collaboration.
