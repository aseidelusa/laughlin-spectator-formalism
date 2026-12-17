# Verification and mathematical audit records

## Independent cylinder proof prepared for version 0.7

The [zero-mode verification record](cylinder_zero_mode/README.md) covers the two original finite rational checkers, exact output comparisons, the rational endpoint arithmetic, preservation of both research packages, and the additive coverage note. Run `python3 scripts/verify_all.py fermion_cylinder_zero_mode` for this selection. It is also included in `cylinder` and `all`.

These new finite checks are separate from the analytic uniform estimates and from the historical computational certificate replays listed below. The v0.6 transcripts retain their original scope and dates.

## Cylinder update prepared for version 0.6

The [cylinder verification record](cylinder/README.md) documents fresh
exact arithmetic runs for the bosonic hand proof, the full fermionic
all-circumference certificate and F11 transfer, and the affirmative
checks in the later fermionic reduction package. All selected direct
runs and the checksum-checked wrapper group passed. Run
`python3 scripts/verify_all.py cylinder` to reproduce that selection.
The original package logs are retained unchanged; the new run does
not claim a new independent review of every analytic reduction or
replay of optional obstruction and diagnostic studies.

## Spherical bosonic physical half-gap in version 0.5

Run `python3 scripts/verify_all.py boson_sphere` from the repository root. The wrapper checks the supplied package's SHA-256 manifest and runs its complete verifier in a temporary copy. This target is also included in the default `all` run. It uses only Python's standard library and runs serially by default; the package's standalone verifier additionally supports `--workers 4` on systems with the `fork` multiprocessing method.

The [fresh wrapper transcript](bosonic_v0_spherical_half_gap.txt) and [machine-readable record](bosonic_v0_spherical_half_gap.json) document the replay during preparation of this update. They are separate from the [original supplied replay](../bosonic_v0/spherical_half_gap/certificate/replay.txt), which is retained unchanged.

The complete replay checks both frozen planar Gram witnesses, their reconstructed normal kernels and strict comparison margins, the direct contraction estimates, the exact spherical scalar budget and crossing, and the reciprocal-flux interval certificates. These cover the first witness at enlarged heat prices for every `Q >= 10000`, and both witnesses at their original prices for every `Q >= 100000000`. The interval checks use an analytic interpolation-remainder bound and exact positivity checks of all Bernstein coefficient matrices. They are not an inference from sampled fluxes alone. The same replay includes independent Casimir calculations for extraction and physical-selection identities on 121 states and for 48 conditional-heat eigenvalues.

The [spherical proof](../bosonic_v0/spherical_half_gap/sphere.pdf), with its [matching source](../bosonic_v0/spherical_half_gap/sphere.tex), supplies the analytic extraction identities, all-angular-channel heat comparison, arbitrary-occupation estimates, and extension to every bosonic particle number. The accompanying review found no unresolved gap in these arguments or in the finite-certificate implementation. This is an AI-assisted mathematical review together with exact arithmetic confirmation; it does not claim proof-assistant certification or completed external human review.

This package supports the stronger **computer-assisted** spherical bounds, including the coefficient `0.534751907789950963953...` at `Q >= 100000000`. The earlier [human-checkable bosonic spherical argument](analytic/bosonic_sphere/README.md) and its smaller constant remain separate results with their own evidence.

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
