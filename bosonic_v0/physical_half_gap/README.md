# Planar bosonic physical half-gap

For the planar bosonic contact Hamiltonian with one unit per unordered-pair projector, the [proof](planar_physical_half_gap.pdf) gives $H_{N,L}^2\succeq dH_{N,L}$ for all $N\ge2$ and all angular momenta, including center-of-mass descendants. This bounds the positive spectrum above the entire physical zero-mode space.

| Proof | Exact floor | Decimal |
| --- | --- | --- |
| Single Gram witness | `7854815069/14700000000` | `0.534341161156462585...` |
| Two affine inequalities on the same physical vector | `9672673393811621593703786856741139517110727/18088151258379465809011639049600472000000000` | `0.534751907789950963953...`, rounding to `0.534751907789950964` |

The finite comparisons use the constraints obeyed on the physical extraction range. The [spherical transfer](../spherical_half_gap/README.md) now proves the same exact two-witness coefficient for all fluxes $Q\ge10^8$, uniformly in particle number, and a bound above $1/2$ for $Q\ge10^4$. Bounds on the entire auxiliary operator $G_n(1,1)$ retain the separate scope in the [result index](../../RESULTS.md).

## Replay the exact checks

From the repository root, use Python 3.10 or later with assertions enabled.

```sh
python3 scripts/verify_all.py boson_half_gap
```

The wrapper checks the package hashes and runs the independent Python reconstruction of both local matrix comparisons, the intermediate staircase refinement, and the exact rational crossing. It uses the standard library with frozen data. Optional verification using the independent JavaScript implementation, from this package directory, uses a BigInt runtime.

```sh
node gram_next/successor/eff14b.js
node gram_next/successor/effHalf12a.js
```

The [fresh transcript](../../verification/bosonic_v0_physical_half_gap.txt) records the exact outputs. The finite checks supply the inputs to the analytic argument in the proof.

## Source and contents

- [LaTeX proof](planar_physical_half_gap.tex) and matching PDF. The physical proof was extracted from the supplied 3 December 2026 memorandum, with the heat argument brought into the physical section and the extraction-domain argument made explicit. To rebuild the PDF, run `pdflatex -halt-on-error planar_physical_half_gap.tex` twice from this directory.
- `gram_next/successor/` holds the two original self-contained JavaScript verifiers with embedded integer Gram factors and their exact comparison records. The four source files retain their original bytes.
- `root/exact_physical.py` reconstructs the finite comparisons independently from the integer factors. `root/physical_two_slopes.py` verifies the exact published fraction at the rational crossing. The staircase script and accompanying note were scoped to the two physical staircase passes.
- The [physical audit](root/effective_final_audit.md) and [rounding and heat audit](root/physical_rounding.md) document exact reconstruction, analytic tails, and conditioning on the marker. The [provenance record](../../PROVENANCE.md) identifies the supplied archive.
