# Spherical bosonic contact gap

## Established results

Let $Q$ count flux quanta, so each boson has spin $Q/2$. Give each unordered-pair projector onto maximal pair spin coefficient one. The following estimates hold for **every $N\ge2$**.

| Sufficient flux | Physical operator bound |
|---|---|
| $Q\ge10{,}000$ | $H^2\succeq (1387660525901/2631300000000)H+(23737948299751/19230561480000000)D$ |
| $Q\ge100{,}000{,}000$, first witness alone | $H^2\succeq0.53435H+0.001D$ |
| $Q\ge100{,}000{,}000$, both witnesses | $H^2\succeq d_* H$, where $d_*=0.534751907789950963953\ldots$ |

Here $D$ sums products over **ordered choices of disjoint unordered pairs**. The first coefficient of $H$ is $0.5273669007338577889\ldots>1/2$. The last row attains the exact planar coefficient

$$d_* = \frac{9672673393811621593703786856741139517110727}{18088151258379465809011639049600472000000000}.$$

Both requested epsilon statements follow. The first square alone exceeds the original single-witness coefficient $7854815069/14700000000$.

At Laughlin flux $Q=2(N-1)$, the kernel is the unique spin-zero Laughlin state. The first row applies to the neutral excitation gap starting at $N=5{,}001$, and the last row starting at $N=50{,}000{,}001$. In particular the neutral gap has lower limit at least $d_*$.

## Why the bounds are uniform

The proof uses the two integer squares in Seidel and Tang’s frozen v0.4-draft release. The local comparisons use two exact consequences of spherical pair extraction. The one-spectator channel at defect one is absent, and the two-spectator contact row vanishes at odd total defect. The comparisons retain every other bosonic multiplicity entry. Rotating the square gives an exact scalar, one-spectator, and unordered-pair expansion on every particle sector. [Frozen release](https://github.com/aseidelusa/laughlin-spectator-formalism/releases/tag/v0.4-draft)

A comparison of two probability distributions proves that the spherical conditional heat is at least its planar value on **every allowed angular row**. The omitted channels are therefore controlled before summing over particles. On the full auxiliary space, the heat sums are bounded by a scalar plus a multiple of the spectator contact. The finite-flux correction to that contact price is the explicit factor $2(Q+1)/(2Q+1)$. The stronger first-witness bound supplies enough reserve to retain the exact crossed coefficient. The physical half-gap uses the extraction range throughout.

## Verification and remaining questions

The analytic proof and exact finite computations establish all three rows. The flux interval proofs reconstruct the Gram kernels and enclose each matrix over a continuous interval in reciprocal flux. Exact Bernstein coefficient tests cover the points between interpolation nodes. A separate perturbative calculation using the same witnesses obtains the endpoint for $Q\ge10^{11}$ without interpolation. Independent small-spin calculations check 121 physical states and 48 conditional heat eigenvalues.

The optimal flux thresholds and the actual value of the thermodynamic excitation gap remain open. The paper and standard-library checks constitute a computer-assisted mathematical proof. External peer review and proof-assistant formalization remain outstanding.

## Files and reproduction

- [Proof PDF](sphere.pdf) and [self-contained LaTeX source](sphere.tex).
- [Standalone verifier](verify.py), [exact factors and attribution](certificate/ATTRIBUTION.md), and [complete replay](certificate/replay.txt).
- [Timestamped research journal](JOURNAL.md) and [package checksums](SHA256SUMS).

From the extracted package, run `python3 verify.py`. The recorded replay uses Python 3.9.25 with `python3 verify.py --workers 4`. The default is serial and needs no optional dependencies. The faster `--core-only` run verifies the independent perturbative result. Build the paper by running `pdflatex -halt-on-error sphere.tex` twice.

Seidel and Tang’s v0.4-draft is the source of the integer factors, the planar comparison and crossing, and the earlier spherical extraction. The paper derives the spherical heat density, angular domination, curvature estimates, and transfer of the physical certificate. It uses standard spin representation theory as in A. R. Edmonds, *Angular Momentum in Quantum Mechanics*, and gives the interpolation error bound from Cauchy’s formula. The positivity tests use Sylvester’s criterion and Bareiss’s fraction-free elimination. The original data and adapted verification code retain their license notices. [Bareiss (1968)](https://doi.org/10.1090/S0025-5718-1968-0226829-0)
