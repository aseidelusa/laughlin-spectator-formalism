# Limited review of the compact rational fermionic manuscript

**Status: partial review. The full finite certificate has not been replayed.**

This folder records the limited exact checks performed on the [supplied manuscript](../../../fermionic_v1/compact_rational/Spectator_Estimates_Plane_and_Sphere.pdf). The [reading guide](../../../fermionic_v1/compact_rational/README.md) and [review note](../../../fermionic_v1/compact_rational/REVIEW.md) distinguish the paper's claims, the structural review, and the remaining arithmetic.

## What was checked

The standard-library script checks the PDF's identity, both gap fractions from the displayed bare-field coefficients and scalar budgets, the closed-form odd-channel tail sum, the five occupation-test margins at degrees 17 through 25, and the strict comparisons with `1/16` and `19/100`. All calculations use exact rational arithmetic; decimal strings are for display only. The scalar inputs were transcribed from the PDF, rather than extracted by a table parser.

From the repository root:

```sh
python3 verification/compact_rational/fermionic_v1/check_scalar_budget.py --check-record
```

Without `--check-record`, the script prints the complete deterministic JSON record. It does not overwrite the archived output. [scalar_budget_checks.json](scalar_budget_checks.json) records the limited checks.

## What remains to be checked

The script does not reconstruct the four-particle matrices, verify the 33 short or 135 extended pivot comparisons, or check all low-degree trimer margins. It is not the full verifier named in the PDF, and a successful run does not certify either new gap theorem. The written operator reductions, infinite-degree arguments, and spherical transfer also require mathematical review.

The PDF refers to `Fermionic-Laughlin-hand-bound.tex` and `verify_fermionic_hand_bound.py`. Neither companion file was supplied for this update. Both are listed as pending source material in the root manifest.

The new manuscript is excluded from the completed-certificate targets of `scripts/verify_all.py`. That wrapper retains the previously included exact checks; its successful completion must not be read as verification of this manuscript's matrix certificate.

The manuscript and this review involved ChatGPT assistance. No completed independent human review or formal proof-assistant certification is claimed.
