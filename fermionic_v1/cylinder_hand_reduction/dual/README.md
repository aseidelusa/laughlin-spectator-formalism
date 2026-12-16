# Necessary star support on the physical slices

The two-page `support.pdf` gives the argument and tables. The domain is the
three cylinder emission arrays, freely variable real bare coefficients,
field weight between zero and one, and diagonal payment by Pauli exclusion.
All tests use actual three-particle extraction vectors. Allowing spectator
contacts to pay part of the diagonal changes the problem.

* At κ = 0.70 support radius six is impossible, even at zero target.
  With radius seven all seven nonzero absolute distances are necessary.
  Fourteen off-diagonal entries of the reflection average have forced signs.
  A single real odd star must have signs − − + + + + + on the positive
  sites, up to an overall sign.
* With no cutoff there are still forced entries at κ = 0.70 and 0.80.
  See the last table for the signed bounds.
* The file `affine.json` is the affirmative comparison sent to the main
  project as `../one/single.json`. It attains radius seven with one real
  odd star. It uses the archived bare coefficients, an affine star,
  τ = 1 − x²/40 with x = (κ − .70)/.25, and 28 nonzero quadratic
  diagonal controls on absolute indices 8 through 21, plus a uniform
  pad 1/8000 on absolute indices through 31.

## Reproduce

From this directory run

```sh
python3 -B check.py
python3 -B ../one/check.py "$PWD/affine.json"
```

The first command uses `support.json`, `odd.json`, and the four archived
files `arith.py`, `middle.py`, `read_data.py`, `data.json` available in
`../checks/`. You can pass another copy of the archived checks directory
as the first argument. The first 30 output rows give 100κ, cutoff, signed
indices i and j, sign, and the lower bound in billionths. A cutoff equal
to R in the data file means unrestricted support. The final row bounds
the indicated combination for odd stars. Compare `verification.txt`.

The second command checks the affirmative comparison with the existing
degree-60 interpolation and the physical trimer basis. Compare
`affine_check.txt`. This still requires 122 positive 18 by 18 matrices.
The support and sign results explain limitations on simplifying the star.
They impose no lower bound on the effort of checking matrix positivity
by other means.

Both commands require Python 3 with assertions enabled and only standard
library modules. No optimization is part of verification.

## Discovery files

The optional `search/` directory contains scratch work. From the
`fermion_hand/` directory first run `source env.sh`, then
`cd dual/search`. These experiments depend on the original research
checkout and its numerical Python dependencies. Run them only to resume
discovery. Their solver statuses and logs include unsuccessful attempts.

* `disc.py` constructs the dual problem. `direct.py` targets individual
  Gram entries. `create.py` and `trim.py` export rationalized witnesses.
  `oddstar.py` and `genodd.py` add the three-term test.
* `rank.py` penalizes the part of the star Gram orthogonal to its leading
  eigenvector. `gn.py` generates starting values. `single.py` linearizes
  the outer product and searches over Bernstein controls. `fast.py`
  restricts the discovery tests to a smaller set of columns.
  `reduceg.py` fixes the field weight and experiments with support masks.
  `sparse.py`, `tryaff.py`, and `discrete.py` refine the integer data.
* `logs/` holds exploratory outputs. `trials/` holds candidate files.
  Only the certificate files in the parent directory enter the claims here.
