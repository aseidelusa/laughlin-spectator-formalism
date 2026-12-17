# Fermionic zero-mode cylinder verification

Prepared 17 December 2026 for v0.7-draft. This record is separate from the retained v0.6 certificate replays and the original research logs.

## Reproduce

```sh
python3 scripts/verify_all.py fermion_cylinder_zero_mode
```

The root wrapper checks the new package's SHA-256 manifest, copies it to a temporary directory, and runs `verify.py` there. The target also belongs to `cylinder` and `all`. Python's standard library suffices; assertions must be enabled.

The new wrapper runs the original `predecessor/check.py` and `continuation/check.py` and compares their standard output byte for byte against the respective supplied `check.txt` files. It also checks the exact rational inequalities printed in the coverage note. [Fresh wrapper output](wrapper.log) and [metadata](replay.json) record this preparation run.

## Scope

The continuation check uses exact rational arithmetic at `t=1/2` on orbitals `[-4,5]`. It checks the transport identity on all 627 Slater columns at particle counts 2–5 and vanishing contact residuals for all 49 evolved admissible patterns at counts 2–4. The predecessor check verifies its selected scalar bounds and Slater signs/exponents. The endpoint arithmetic confirms the printed rational comparisons used for interval overlap; the elementary Taylor/geometric-series arguments appear in the note.

These tests do not prove the infinite-dimensional uniform bounds. Those follow from the written analytic proof and the coverage corollary. The [bounded review](../../fermionic_v1/cylinder_zero_mode/REVIEW.md) states which analytic arguments were checked. No full matrix-certificate replay or new discovery run is part of this update.

The 12 original source files are preserved byte for byte. [SOURCE_RECORD.json](../../fermionic_v1/cylinder_zero_mode/SOURCE_RECORD.json) records both archive hashes and every file identity. The [update record](../v0.7_update.json) records the public base, current validation, and preservation of prior research files. Historical reports and their earlier open-problem status remain unchanged.
