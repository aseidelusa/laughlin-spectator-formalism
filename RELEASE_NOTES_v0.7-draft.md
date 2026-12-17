# v0.7-draft: independent hand-checkable Laughlin cylinder proof

Published 17 December 2026 as [v0.7-draft](https://github.com/aseidelusa/laughlin-spectator-formalism/releases/tag/v0.7-draft), [DOI 10.5281/zenodo.25360643](https://doi.org/10.5281/zenodo.25360643). The preceding archived release is [v0.6-draft](https://doi.org/10.5281/zenodo.25302360).

## Main addition

The fermionic Laughlin cylinder now has an independent analytic proof of a positive gap at every circumference, for the full interaction on the infinite orbital lattice, every finite `N>=2`, and every total momentum. Together with the previously archived bosonic proof, both statistics have all-circumference arguments presented for direct human checking.

For one explicit finite constant `M=M(3/4)`, the new result is

$$
\widehat H_N\succeq M^{-1}Q_N,\qquad
H_N^2\succeq\frac{\Lambda_F(\kappa)}{M}H_N,\qquad \kappa>0.
$$

Here `Q_N` removes the complete zero-mode space. `M` is independent of particle number, momentum, and circumference, but is extremely large. The physical normalization is unchanged: `Lambda_F` is the exact cylinder two-particle gap in planar unit-energy units. The stronger existing `1/100` coefficient remains computer-assisted.

## Proof and parameter coverage

The new construction transports the exclusion constraints by inward pair flow, derives an exact marked-row identity from cubic coincidence zeros, controls the conjugated operators locally, and uses projection-angle estimates to establish coercivity on all physical states. The original continuation theorem is preserved as supplied.

A separate coverage note takes the cap `b=3/4`, reevaluates all constants, and extends the transport estimate to `kappa>=sqrt(log(4/3))=0.536360...`. This overlaps the existing analytic wide-cylinder bound through `kappa=sqrt(2)*pi/8=0.555360...`. The wide physical coefficient remains above `1/94`; a short normalization comparison gives the same `1/M` projector bound across both ranges.

Start with [the package guide](fermionic_v1/cylinder_zero_mode/README.md) and [coverage note](fermionic_v1/cylinder_zero_mode/RANGE_COROLLARY.pdf), followed by the [original proof](fermionic_v1/cylinder_zero_mode/continuation/CONTINUATION_DERIVATION.pdf).

## Sources and verification

- Preserves all 12 files from the successful continuation and its predecessor, including proof source/PDF, criterion and obstruction notes, exact checkers, expected outputs, and research logs.
- Credits the motivating Moore-Read exact-zero-mode handoff and its origin in Xiang Tang's particle-loss argument, while identifying the subsequent flow and angle proof as new development within that program.
- Adds `python3 scripts/verify_all.py fermion_cylinder_zero_mode`, also included in `cylinder` and `all`. The finite checks compare exact outputs and verify the rational endpoint arithmetic; the written arguments establish uniformity.
- Retains all earlier research sources, stronger numerical bounds, source-specific status notices, published tags, and DOIs. The new theorem does not establish a torus gap or a particular infinite-particle representation.

The research and review used substantial AI assistance. "Hand-checkable" describes the form of the argument, not completed external human review or formal proof-assistant certification. See [the disclosure](AI_ASSISTANCE.md), [provenance](PROVENANCE.md), and [verification record](verification/cylinder_zero_mode/README.md).
