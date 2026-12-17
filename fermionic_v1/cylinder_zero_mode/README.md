# Independent analytic fermionic cylinder gap

Prepared for v0.7-draft, 17 December 2026.

**The hand-checkable positive-gap argument now covers every circumference.** For the full fermionic `V1` interaction on the infinite orbital lattice, every finite `N>=2`, and every total momentum,

$$
\widehat H_N\succeq M^{-1}Q_N,\qquad
H_N^2\succeq\frac{\Lambda_F(\kappa)}{M}H_N,\qquad \kappa>0.
$$

`Q_N` projects orthogonally to the full zero-mode space. `M=M(3/4)` is the explicit finite constant obtained by evaluating every constant in the continuation proof at `b=3/4`. It is independent of particle number and circumference but is extremely large. This is a proof of positivity independent of the earlier finite matrix gap certificates. The stronger archived coefficient `1/100` remains computer-assisted.

## Reading order

1. [Coverage note (PDF)](RANGE_COROLLARY.pdf), [LaTeX](RANGE_COROLLARY.tex), or [Markdown](RANGE_COROLLARY.md): states the all-circumference corollary, checks the enlarged transport range, and identifies the existing wide-cylinder input.
2. [Original continuation proof](continuation/CONTINUATION_DERIVATION.pdf) and [source](continuation/CONTINUATION_DERIVATION.tex): inward pair flow, exact transport of pair constraints, conjugation estimates, projection angles, and coercivity on all physical states. The supplied theorem states `0.70<=kappa<=0.95`; the separate note justifies the larger range without rewriting the original file.
3. [Original continuation report](continuation/CONTINUATION_REPORT.md) and [log](continuation/LOG.md): the successful research run and its verification record.
4. The existing [cylinder manuscript](../cylinder/fermion_cylinder.pdf), appendix “A wide-cylinder estimate from the planar two-field proof,” and the [two-field planar proof](../analytic/Fermionic_V1_Human_Checkable_Proofs.pdf), Section 1 and Appendices A/C. This supplies the independent analytic wide branch.
5. [Preceding derivation](predecessor/DERIVATION.md), [report](predecessor/REPORT.md), and [obstruction](predecessor/OBSTRUCTION.md): the route into the successful continuation. Their unresolved-status language is historical. The obstruction concerns exact finite-center inverses and remains compatible with the full-lattice result.

## Parameter coverage and normalization

The continuation works when `t=exp(-kappa^2)<=b` and `b exp(1/4)<1`. Taking `b=3/4` gives `kappa>=sqrt(log(4/3))=0.536360...`. The wide analytic appendix covers `0<kappa<=sqrt(2)*pi/8=0.555360...`, with physical coefficient strictly above `1/94`. The overlap is strict and is checked by rational inequalities in the coverage note.

On the wide branch the elementary parity estimate gives `H<=2 Hhat`, and the explicit transport constant satisfies `M>512>188`. Thus the physical bound `H>=Q/94` implies `Hhat>=Q/188>=Q/M`; the same `M` works for all circumferences. A sharper physical bound is `1/94` throughout the wide interval and `Lambda_F(kappa)/M` beyond it.

The circumference is `2*pi/kappa` with magnetic length one. `Hhat` normalizes each of the two pair-momentum parities to unit two-particle energy. The physical `H` has unit planar two-particle energy and exact cylinder two-particle gap `Lambda_F`. The physical gap need not remain bounded away from zero as the cylinder becomes arbitrarily thin: `Lambda_F(kappa)` tends to zero. No torus or particular infinite-particle representation is treated.

## Exact checks and status

From the repository root:

```sh
python3 scripts/verify_all.py fermion_cylinder_zero_mode
```

The standard-library wrapper compares both original check outputs byte for byte with their supplied transcripts and checks the rational endpoint arithmetic. The continuation checker tests the transport identity on 627 Slater columns in ten orbitals at `t=1/2`, and zero pair residuals on 49 evolved admissible patterns. These are finite corroborating checks. The written proof supplies the uniformity in all particle numbers, momenta, and parameters.

See the [bounded review note](REVIEW.md), [new verification record](../../verification/cylinder_zero_mode/README.md), and [source identities](SOURCE_RECORD.json). “Hand-checkable” describes the explicit analytic proof; it is not a claim of completed external human review or proof-assistant formalization.

## Provenance and preservation

The research direction was informed by the Moore–Read exact-zero-mode handoff, which in turn explicitly credited Xiang Tang's particle-loss argument and the earlier spectator formalism. The successful continuation developed its own inward-flow and constraint-angle proof; it does not assume a Moore–Read gap theorem. The private handoff itself is not included. See [AI_ASSISTANCE.md](../../AI_ASSISTANCE.md) and [PROVENANCE.md](../../PROVENANCE.md).

All six original continuation files and all six predecessor files are preserved byte for byte, including their reports and logs. The added coverage note and guides are identified separately. Original research documents/data follow the repository's CC BY 4.0 terms, and software follows MIT, subject to retained component notices; see [LICENSE.md](../../LICENSE.md).
