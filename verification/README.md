# Verification and mathematical audit records

## Planar bosonic physical half-gap

Run `python3 scripts/verify_all.py boson_half_gap` from the repository root. The [fresh transcript](bosonic_v0_physical_half_gap.txt) records the independent integer reconstruction and both frozen JavaScript replays, the two staircase scalar checks, and the exact crossing. The [physical proof](../bosonic_v0/physical_half_gap/planar_physical_half_gap.pdf) supplies the analytic lift and physical range restrictions.

The computational records were produced in fresh working copies during review and snapshot preparation. Original computational package files, including historical verification output, are preserved. The separate analytic-review records are indexed below.

## Computational certificates

- all_verification.txt: complete successful end-to-end run of the root `scripts/verify_all.py` wrapper during v0.2 preparation. It checks the original package manifests before running all three verifiers in temporary copies.
- environment.json: software versions and thread settings for that v0.2 run.
- release_verification.json: summary of the v0.2 run, exact bounds, current run-log hash, and byte preservation of both computational source packages.
- bosonic_v0_computational.txt/.json: retained earlier fresh component run covering all 82 local blocks, count propagation, angular checks and tail, source transcription, and final exact gap. PASS.
- fermionic_v1_10_orbitals.txt/.json: retained earlier ten-orbital component check; 140 local blocks and 19 averaged four-body blocks. PASS.
- fermionic_v1_11_orbitals.txt/.json: retained earlier eleven-orbital component check; 190 local blocks and 22 averaged four-body blocks. PASS.

The run logs document finite arithmetic checks and the scalar inputs to analytic continuation arguments. The reports provide the mathematical proofs of those continuation arguments. Runtime comparisons depend on the environment and implementation.

## New fermionic planar checks in version 0.3

- [Fermionic planar verification](analytic/fermionic_v1_planar/README.md): fresh exact arithmetic runs for the two-field and seven-field packages, with transcripts, source hashes, and explicit scope. All seven included programs completed successfully.
- [Earlier version 0.3 preparation record](v0.3_update.json): the upstream base commit, preserved source trees and manuscript files, newly added packages, and validation of the packaged update. The older certificate evidence remains unchanged.

From the repository root, `python3 scripts/verify_all.py fermion_planar` runs just these two packages in temporary checksum-checked copies. Each check uses Python's standard library; an SDP solver is not needed. The written proofs supply the operator reductions, normalization, and extension to every particle number and angular momentum. A successful finite arithmetic run alone does not prove those analytic steps.

## New compact rational fermionic manuscript: partial review

- [Limited scalar checks](compact_rational/fermionic_v1/README.md): exact reconstruction of the two scalar coefficients, the closed-form odd tail, and five occupation-test margins from the newly supplied PDF.
- [Bounded review](../fermionic_v1/compact_rational/REVIEW.md): the analytic structure, physical contact quotient, spherical transfer, and the distinction between an explicit rational certificate and a slim hand worksheet.
- [Cumulative v0.3 update record](v0.3_cumulative_update.json): preservation of the original planar proofs and earlier evidence, identity of the new PDF, and the current limited-check scope.

**The 33 short and 135 extended matrix-pivot claims have not been replayed.** The PDF's companion source and full verifier were not supplied. `scripts/verify_all.py` excludes this new manuscript; the small scalar program is separate and does not certify the full proof. The original two-field and seven-field proof packages and their successful check records remain included unchanged.

## Analytic proofs

- [Original manuscript build record](manuscript_build.json): historical source and PDF hashes, successful compilation, embedded-font check, and visual review of the original 23-page edition. Its source hash is the one identified in the spherical audit. This record has not been rewritten to describe the new disclosure edition.
- [Disclosure revision record](disclosure_update.json): original/current hashes and build checks for the four covered reading documents, exact recovery of their original sources by removing the marked cover blocks, and preservation of computational packages and historical evidence. This is an editorial-preservation check, not a new mathematical audit.
- [Spherical bosonic audit](analytic/bosonic_sphere/README.md): the source-specific review, component findings, and supplementary exact checks for the spherical argument in the current bosonic manuscript. The review covers the recoupling formulas, occupation estimates uniform in particle number, large-flux transfer and thresholds, and finite-flux completion. No unresolved mathematical gap was identified.
- [Whole-space scalar audit](analytic/whole_space/README.md): retained exact coefficients and constants from review of the completed whole-space companion note. The note supplies the full operator proof.

The analytic arguments are presented in the [bosonic manuscript](../bosonic_v0/analytic/bosonic_laughlin_gap.pdf), [fermionic reading copy](../fermionic_v1/analytic/Fermionic_V1_Human_Checkable_Proofs.pdf), and [whole-space note](../spectator_formalism/whole_space_corollary/whole_space_corollary.pdf). The exact checks corroborate their formulas and arithmetic. The mathematical proofs of the full parameter ranges appear in those texts; the optional audit scripts are not additional proof inputs. The reviews are AI-assisted mathematical audits and do not claim formal proof-assistant verification or completed external peer review.

The reviews and preparation of these records formed part of the ChatGPT (OpenAI) collaboration. [AI_ASSISTANCE.md](../AI_ASSISTANCE.md) distinguishes the research, writing, and review roles and records Astra 6.2 Ultra as the model used for the bosonic proof draft. The historical run logs retain their actual dates and scope; the disclosure revision does not present them as new runs.
