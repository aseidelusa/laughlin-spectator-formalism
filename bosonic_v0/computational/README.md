# Bosonic planar V₀ gap from a two-level tag

**Result.** For the full symmetric planar Bargmann space and every \(N\ge2\), take a unit relative-vacuum projection for each unordered pair. The reconstructed certificate gives
\[
H_N\ge \frac{93351712607753}{340787203407872}(I-P_{\ker H_N}).
\]
The certified lower bound is \(0.273929630203939\ldots\). The estimate includes all angular momenta and center-of-mass excitations.

## Reproduce

In a fresh directory unpack the ZIP, enter `bosonic_v0_two_tag_gap_rederivation`, then run

    python verify.py

Requirements are Python 3.10 or later, NumPy, SciPy, a C11 compiler supporting signed `__int128`, and Poppler `pdftotext` on the executable search path. Set `CC` to the compiler executable if desired. The run used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, GCC 14.2.0 and Poppler 25.03.0 on Linux. The command sets the BLAS thread count to one, builds the C helper in a temporary directory, and runs with assertions on. It requires no network, optimizer, archived factors or original JSON. `SHA256SUMS` records the bytes of the packaged files. Run `sha256sum -c SHA256SUMS` in the same directory to check them.

Open `bosonic_v0_two_tag_gap_rederivation.pdf` for the derivation. The editable source of the same name with suffix `.tex` is self-contained. Recompile with `pdflatex -halt-on-error bosonic_v0_two_tag_gap_rederivation.tex` in a conventional LaTeX installation with amsmath, amssymb, booktabs and geometry.

## What was recovered

* `input/uniform_two_tag_contact_gap.pdf`, section 8, names the historical `sharper.json` witness and states the exact physical bound. Section 6 also describes the sharpened offsets.
* `input/Gap_of_gaps-7.pdf`, Appendix A and Eq. (5.2), prints the coefficients needed to reproduce the physical result. Its replication instructions give SHA-256 `e9b171fea65a78beaddb47e4fa77d5fdec3280c4773ca83557d77481b250d109` for the historical sharper input.
* `record/sharper_reconstructed.json` is a **new, equivalent rational record**. Its SHA-256 is `74e884169ee265fdd896af53b63f896b9b2646b9ddf0c36a211f0da216ff7462`. The older JSON's bytes and original outer ZIP filename could not be recovered. The executable uses the indexed rational data in `record/record.py`. The verifier parses the companion PDF and compares the local input, the serialized record and the present report's printed tables.

## Which check establishes what

| Component | Work performed | Scope |
|---|---|---|
| `analytic/check_spectator.py` | Symbolic marked exchange identities on 119 monomial-orbit cases and rational budget cross-check | Regression at \(N=2,3,4\) and degrees 0 to 8. The general extraction and symmetrization argument is in the report. |
| `heads/check_heads.py`, `heads/gram_residual.c` | Rebuild the Hermitian matrix from each cyclic occupation sector and certify a lower bound by an integer Gram residual with a proven rounding allowance | All 66 octagon blocks, up to 1610 dimensions, and 16 triangle blocks, up to seven. Also tests the source's thresholds for the continuation to higher counts. |
| `record/count_tail.py` | Uses discrete convexity and checks a minimizing integer count for each residue and tag | Independent extension to every larger active count through 19 rational scalar minima. |
| `angle/angular.py` | Exact/outward-bounded Poisson moment calculations for \(q=0,\ldots,88\), geometric tail from \(q=89\), and the final rational ledger | All relative occupancies. The one-quantum triple and odd double-pair terms vanish on physical extractions. |
| `direct_price.py` | Independent direct sum of the tag-diagonal and mixed terms for the binding even price at \(q=4\) | The interference subtracts 0.1339109507651757… from the tag-diagonal price, with a rigorous enclosure. |

Saved `heads/local_ledger.json` and `angle/angular_checks.json` are run outputs. `verify.py` recomputes the signs before comparing outputs. A different BLAS can produce a different proposed integer Gram factor. Its lower bound must still pass the exact threshold. The argument uses floating point only to propose these factors. It uses integer residuals, rational inequalities, and interval arithmetic for acceptance.

The gap follows on every physical particle sector from the marked extraction identity, the local comparison for every active count, averaging, and the two heat estimates. The finite small-\(N\) examples are additional checks. The original auxiliary and first-moment estimates have a different scope.
