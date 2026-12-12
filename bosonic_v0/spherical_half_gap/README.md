# Spherical bosonic physical half-gap

This package transfers the two frozen planar witnesses from `v0.4-draft` to the round sphere. Let $Q$ count magnetic flux quanta, so each particle has spin $Q/2$, and give each unordered-pair contact projector coefficient one. The [proof](sphere.pdf), with [matching LaTeX source](sphere.tex), establishes the following inequalities for **every boson number $N\ge2$**.

| Sufficient flux | Physical operator bound |
| --- | --- |
| $Q\ge10^4$ | $H^2\succeq (1387660525901/2631300000000)H+(23737948299751/19230561480000000)D$ |
| $Q\ge10^8$, first witness alone | $H^2\succeq (10687/20000)H+D/1000$ |
| $Q\ge10^8$, both witnesses | $H^2\succeq d_*H$, with the exact $d_*$ below |

The first gap coefficient is $0.5273669007338577889\ldots>1/2$, and the single-witness coefficient in the second row is $0.53435$. The final coefficient is exactly the released planar one:

$$
d_*=
\frac{9672673393811621593703786856741139517110727}
{18088151258379465809011639049600472000000000}
=0.534751907789950963953\ldots.
$$

Here $D$ sums products of pair projectors over **ordered choices of disjoint unordered pairs**. Every threshold is independent of particle number, with no bosonic occupation cap. At Laughlin flux $Q=2(N-1)$ the zero mode is unique, so the first bound applies to the neutral excitation gap from $N=5001$ and the exact $d_*$ bound from $N=50{,}000{,}001$. In particular the thermodynamic lower limit is at least $d_*$. These are sufficient thresholds, not claimed optimal.

## What the transfer proves

The physical extraction constraints remove the forbidden three-particle defect-one channel and the odd-defect contact row after double pair extraction. Rotating the positive squares gives scalar, one-spectator, and two-spectator kernels. A conditional spherical heat comparison controls every allowed angular channel before the sums over spectators are taken. The resulting full-space occupation estimates have the explicit curvature factor $2(Q+1)/(2Q+1)$, uniformly in boson number.

A strict reserve in the first-witness estimate absorbs that curvature correction in the final two-line comparison. This is why the exact planar coefficient holds at the stated finite fluxes. Appendix B gives an alternative finite-head contraction estimate that reaches the same endpoint for $Q\ge10^{11}$ without interpolation; it shares the witnesses and the global analytic proof.

The result concerns the **physical Hamiltonian**. It does not establish a half-gap for the whole auxiliary operator $G_n(1,1)$, or positivity of $G_n(1,0)$ for every spectator number. The [result index](../../RESULTS.md) keeps these domains and open questions separate.

## Replay the checks

From the repository root, use Python 3.10 or later with assertions enabled:

```sh
python3 scripts/verify_all.py boson_sphere
```

The [fresh repository replay](../../verification/bosonic_v0_spherical_half_gap.txt) records the results. The package can also be checked directly from this directory:

```sh
python3 verify.py
```

The verifier uses only the Python standard library, with no SDP solver or network access. On a system supporting `fork`, `python3 verify.py --workers 4` parallelizes the interval calculations. The optional `python3 verify.py --core-only` verifies the alternative norm-bound route with threshold $Q\ge10^{11}$; it does not check the smaller interval-certified thresholds.

The finite checks cover the entire reciprocal-flux intervals through exact Bernstein coefficient tests and an analytic interpolation-error bound. They also check the rational scalar closure and include independent Casimir calculations for 121 physical-state tests and 48 heat eigenvalues. The written analytic arguments establish how these finite checks control all angular channels and particle numbers.

## Source, attribution, and review status

The original seventeen files from the supplied `spherical-transfer.zip` are retained byte for byte, including its [report](REPORT.md), [research journal](JOURNAL.md), [original replay](certificate/replay.txt), and [internal checksums](SHA256SUMS). This README supplies the repository integration and reading guide.

The two compressed integer-factor files reproduce the headers and every integer entry of the corresponding planar witnesses. Their source hashes, code adaptation, and licenses are recorded in [certificate/ATTRIBUTION.md](certificate/ATTRIBUTION.md). The original code and data notices are retained.

The new proof and verification programs were supplied as AI-assisted research materials. [AI_ASSISTANCE.md](../../AI_ASSISTANCE.md) records the known attribution and its limits; [PROVENANCE.md](../../PROVENANCE.md) identifies the source archive and review. Mathematical review and exact replay found no unresolved gap in the parts checked. They do not constitute completed external human peer review or formal proof-assistant verification. The separate [analytic bosonic manuscript](../analytic/README.md) remains the directly human-checkable proof with its own smaller constant.

To rebuild the supplied PDF, run `pdflatex -halt-on-error sphere.tex` twice from this directory. Its bibliography is contained in the source.
