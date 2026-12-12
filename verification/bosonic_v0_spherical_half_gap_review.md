# Review of the spherical bosonic physical half-gap

Review date: 12 December 2026 (America/Chicago). This is a record of AI-assisted mathematical review and exact arithmetic checks. It is not a formal proof-assistant certificate or a completed independent human review.

## Reviewed source

- Supplied archive: `spherical-transfer.zip`, SHA-256 `5d8d11eb86cb08d0dd1bde8b8708dc4e3c57770ea6c94184e2244b627690cb4c`.
- [LaTeX proof](../bosonic_v0/spherical_half_gap/sphere.tex), SHA-256 `13cf6fe28107a6242370e2f8f254b5e49ea9b5a716b22207f5ba7d196005a871`.
- [Fourteen-page PDF](../bosonic_v0/spherical_half_gap/sphere.pdf), SHA-256 `6191685af5cd7fc9bb9fa65b87fe201c57f7a88e4d03a36496673ad67d8bb6a7`.
- The original proof, code, datasets, and journal remain unchanged. The repository-level [fresh replay](bosonic_v0_spherical_half_gap.txt) and [run metadata](bosonic_v0_spherical_half_gap.json) are separate from the supplied `certificate/replay.txt`.

## Mathematical checks

Separate reviews examined the full argument, the angular and occupation estimates, and the finite-certificate implementation. No substantive gap was identified in the parts reviewed.

1. **Physical extraction and normalization.** The identities `B*B = H` and `B* V B = D` agree with the ordered-disjoint-pair convention. The shared-pair exchange has its required factor two. Exact Bose symmetry excludes triple defect one and the contact row at odd four-particle defect; the other multiplicity rows are retained.
2. **Uniformity in particle number.** The rotated positive square has only scalar, one-spectator, and two-spectator normal kernels. Local errors are absorbed into conditional heat operators before summing labels. The occupation estimates hold for arbitrary boson number and introduce no fermionic occupation cap.
3. **All angular channels.** The conditional spherical heat is compared to the planar heat by a monotone likelihood-ratio argument. The spherical weights are normalized probabilities, and the comparison holds on every allowed angular row, including defects growing with flux. Together with `p_(Q,q) <= 2^(-q)`, this controls all omitted exchange channels.
4. **Coherent occupation and spectator zero modes.** The positive coherent density and factorial moment give the explicit curvature factor `2(Q+1)/(2Q+1)`. The variance estimate is valid for noncommuting occupations. Squared-Vandermonde subset-degree inequalities and the staircase majorization estimate give the stated compression to the spectator contact kernel.
5. **Exact endpoint.** The first-witness intercept is `1406066874301/2631300000000 = 0.5343620546121689...`. The chosen floor `0.53435` exceeds the older `7854815069/14700000000` used in the affine comparison. Independent exact rational calculations verified that this reserve absorbs the finite-flux increase in contact prices and that the two lines intersect at the published exact `d_*`. Applying the first-witness theorem to the smaller spectator system is noncircular because that estimate has already been proved at every particle number and the same flux.
6. **Finite-flux intervals.** The implementation reconstructs fixed-point enclosures at reciprocal-flux nodes, forms Bernstein coefficients, and subtracts both arithmetic and analytic Cauchy-remainder allowances. Exact positivity of the coefficient matrices covers the entire interval, rather than only sampled fluxes. The separate direct contraction argument supplies an alternative finite-head proof at `Q >= 10^11`.

## Computational evidence

The recorded full replay checks both frozen witnesses, the strict finite margins, the direct contraction thresholds, the degree-50 interval proof at `Q >= 10000`, both degree-12 interval proofs at `Q >= 100000000`, and the exact rational closing inequalities. Its independent Casimir checks cover 121 physical states and 48 heat eigenvalues. The finite examples corroborate the analytic identities; uniformity follows from the written proof.

The compressed JSON headers and every integer factor were compared with the original JavaScript datasets in tagged v0.4-draft and found identical. The supplied package's 16 checksum entries also passed. The new integrated wrapper replay is recorded separately for this repository update.

## Scope

The supported claims are the three inequalities of Theorem 1.1, uniformly for all `N >= 2` at their stated flux thresholds. Along `Q = 2(N-1)` the kernel is the unique bosonic Laughlin state, yielding the stated neutral excitation bounds.

This is a computer-assisted physical gap proof. It does not make the half-gap a direct hand-arithmetic theorem, establish the whole-space auxiliary half-gap, or prove positivity of `G_n(1,0)` for every spectator number. The earlier human-checkable bosonic spherical proof remains separately documented.
