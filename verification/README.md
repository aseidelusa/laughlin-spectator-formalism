# Verification and mathematical audit records

The computational records were produced in fresh working copies during review and snapshot preparation. Original computational package files, including historical verification output, are preserved. The separate analytic-review records are indexed below.

## Computational certificates

- all_verification.txt: complete successful end-to-end run of the root `scripts/verify_all.py` wrapper during v0.2 preparation. It checks the original package manifests before running all three verifiers in temporary copies.
- environment.json: software versions and thread settings for that v0.2 run.
- release_verification.json: summary of the v0.2 run, exact bounds, current run-log hash, and byte preservation of both computational source packages.
- bosonic_v0_computational.txt/.json: retained earlier fresh component run covering all 82 local blocks, count propagation, angular checks and tail, source transcription, and final exact gap. PASS.
- fermionic_v1_10_orbitals.txt/.json: retained earlier ten-orbital component check; 140 local blocks and 19 averaged four-body blocks. PASS.
- fermionic_v1_11_orbitals.txt/.json: retained earlier eleven-orbital component check; 190 local blocks and 22 averaged four-body blocks. PASS.

The run logs document finite arithmetic checks and the scalar inputs to analytic continuation arguments. The reports provide the mathematical proofs of those continuation arguments. Runtime comparisons depend on the environment and implementation.

## Analytic proofs

- [Manuscript build record](manuscript_build.json): source and PDF hashes, successful compilation, embedded-font check, and visual review of all 23 pages. The source is unchanged from the version identified in the spherical audit.
- [Spherical bosonic audit](analytic/bosonic_sphere/README.md): the source-specific review, component findings, and supplementary exact checks for the spherical argument in the current bosonic manuscript. The review covers the recoupling formulas, occupation estimates uniform in particle number, large-flux transfer and thresholds, and finite-flux completion. No unresolved mathematical gap was identified.
- [Whole-space scalar audit](analytic/whole_space/README.md): retained exact coefficients and constants from review of the completed whole-space companion note. The note supplies the full operator proof.

The analytic arguments are presented in the [bosonic manuscript](../bosonic_v0/analytic/bosonic_laughlin_gap.pdf) and [whole-space note](../spectator_formalism/whole_space_corollary/whole_space_corollary.pdf). The exact checks corroborate their formulas and arithmetic. The mathematical proofs of the full parameter ranges appear in those texts; the optional audit scripts are not additional proof inputs. The reviews are AI-assisted mathematical audits and do not claim formal proof-assistant verification or completed external peer review.
