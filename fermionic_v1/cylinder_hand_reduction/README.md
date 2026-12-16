# Physical fermion spectators on the infinite cylinder

**Result.** Two verified replacements for the intermediate calculation on
\(0.70\le\kappa\le0.95\) retain the joint quartet estimate and the analytic
tails from the all-circumference package. Both are computer-assisted.
The remaining difficulty is a practically short manual check.

[Main paper](reduction.pdf) · [LaTeX](reduction.tex) · [One-page arithmetic guide](worksheet.pdf) · [Verification transcript](verification.txt) · [Journal](JOURNAL.md)

For every finite \(N\ge2\), in the original physical normalization, the
larger-margin comparison on this interval gives
\[
 H^2\succeq10^{-4}J+0.0008H+0.025D,
 \qquad J=\sum_s L_sD_s^\dagger D_s,\qquad
 D=\sum_{r,s}(D_rD_s)^\dagger D_rD_s .
\]
With the original outer proofs, either replacement gives a physical gap
of at least \(10^{-4}\Lambda(\kappa)\) for all \(\kappa>0\), where
\(\Lambda=8\sqrt{2/\pi}\,\kappa^3\sum_{j\ge1}j^2 e^{-2\kappa^2j^2}\).
The coefficient-one unordered-pair projector Hamiltonian
\(\widehat H=\sum_s L_s^{-1}D_s^\dagger D_s\) has gap at least
\(10^{-4}\). The original stronger \(1/100\) result stands.

## Two ways to reduce the middle proof

| Construction | What gets shorter | Exact work still required |
|---|---|---|
| [One star](one/single.json) | One odd vector, affine in \(\kappa\), with seven positive-index coefficients. Only 28 nonzero diagonal controls plus a uniform pad. | 122 positive matrices of order 18 |
| [Compact pair test](pairs/compact.json) | One even and two odd stars per control row. Triangular columns use at most five earlier sites. Only two-coordinate squares. | 2,484 scalar row inequalities involving 18,078 triangular entries |
| [Pair test with more margin](pairs/data.json) | The same basis and sizes, with a larger final surplus. [Independent audit](pairs/audit.md). | The same number of row tests |

The compact method retains the free second and fourth moments. On the
nonzero residue it isolates them in two central columns. Equal prices on
two orbitals at distance two share a scalar payment, using at most
\(.045D\) in total. Both changes are made on the physical extraction.
No row test assumes that inverse pair weights preserve the moment constraints.

## Exact limitations

* At \(e^{-\kappa^2}=1/2\), the [original separation obstruction](baseline/obstruction.pdf)
  already excludes paying a raw trimer by arbitrary stars and site prices,
  then charging those prices to the repeated pair and all spectator energy.
  Both reductions here keep the joint fields. The [local extension](local/local.pdf)
  also excludes certain short output windows with conditioned prices.
* At \(\kappa=.70\), support radius seven is sharp for the three emissions
  with Pauli payment. The [support proof](dual/support.pdf) includes the forced signs.
  In the five-point two-coordinate method, with the original bare coefficients
  and the distance-two price, radius eight is sharp. Odd stars alone through
  eight fail even with free bare coefficients. The strict deficits hold at
  **zero** target. See Section 6 and [the signed test](blocks/odd.py).
* With unbounded star support and free bare coefficients, original-site
  three-coordinate squares, the standard four-coordinate method, and the
  four-point interpolation pair test each fail in the domains of Section 6.
  [Witnesses](blocks/cases.json) and [exact replay](blocks/separation.py).
* For the archived \(T=1\) head at \(\kappa=.70\), eliminating the first
  zero through seven central sites still leaves a negative comparison
  direction. The eighth elimination succeeds. [Schur replay](blocks/schur.py).
  The one-page sheet gives directions supported on at most four coordinates.
  This result is specific to the matrix and order. Dense Schur elimination
  is a different operation from decomposing into blocks with a common core.
* For the successful compact data a fixed scaling fails at the endpoints.
  Even positive weight ratios from a common cubic polynomial vector fail
  at nine widths on ten free coordinates of the nonzero residue. The
  successful [polynomials](pairs/weights.json) apply to the Bernstein
  coefficient indices. [Cubic replay](pairs/cubic.py).
* The [oscillator test](angular/angular.pdf) excludes a different reduction at
  \(\kappa=.92\) involving all scalar oscillator orders and four simultaneous
  positive blocks. The square of the difference of orders 2 and 6 escapes
  this particular test. Its usefulness in a positive comparison is open.

## What remains

For the compact construction the precise missing simplification is a short
uniform estimate of the three compressions in Section 7 of the paper and
the two parity budgets. Their signs have been proved. The obstacle is the
volume of arithmetic. No claim excludes another basis, another payment,
or another use of the joint fields. The one-page worksheet illustrates
specific obstructions and the final numerical deductions. It cannot replace
the full arithmetic replay.

## Reproduction

Run these commands in the directory containing this file, using Python 3.14
or a compatible Python 3 with assertions enabled. No solver, numerical library
or network access is needed.

~~~sh
sha256sum --check --quiet SHA256SUMS
python3 -B printed.py
python3 -B verify.py
~~~

The all-order oscillator obstruction is optional for the affirmative results
and is the last, longest supplemental test. To check only the affirmative
replacements and the inherited tail estimate use

~~~sh
python3 -B checks/tail_bounds.py
python3 -B one/check.py
python3 -B pairs/check.py compact.json
python3 -B pairs/check.py
~~~

The proof package includes [the source paper](baseline/fermion_cylinder.pdf)
and the unmodified [original package](baseline/fermion-cylinder-gap.zip),
with its own replay and attribution. The new verifier takes the quartet and
outer regimes from that proof. Five original checks files are copied verbatim
under `checks/`. Only the Schur diagnostic uses the old middle witness in
the estimates. Discovery scripts are separate from the proof and excluded
from the portable bundle. The new arguments use no further external
spectral results.
