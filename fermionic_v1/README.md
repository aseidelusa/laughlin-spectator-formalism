# Fermionic V1 materials: reading guide and AI assistance

The fermionic materials include the original two uniform planar proofs with slim hand worksheets, a newer compact rational plane-and-sphere manuscript under partial review, and the stronger bounds supported by exact computational certificates. The research and documentation used substantial AI assistance, including the ChatGPT (OpenAI) collaboration, in mathematical exploration, certificate and code development, verification, exposition, and review. [AI_ASSISTANCE.md](../AI_ASSISTANCE.md) records the known roles and the limits of the model history.

## Human-checkable planar proofs

Start with the [merged reading copy](analytic/Fermionic_V1_Human_Checkable_Proofs.pdf) and [matching self-contained LaTeX source](analytic/Fermionic_V1_Human_Checkable_Proofs.tex). Section 1 and Appendix A give the two-field proof with `c > 1/94`; Section 2 and Appendix B give the seven-field proof with `c > 1/50` and retained `3 D_N/20`. Appendix C records the optional two-field `D_N/14` refinement. The [analytic package guide](analytic/README.md) links the original source/PDF pairs and exact-check programs.

The merged document is a research reading copy, not the final joint manuscript. Its finite arithmetic inputs are printed in full. The original two proof packages retain their source bytes and checksum manifests; the [new verification record](../verification/analytic/fermionic_v1_planar/README.md) describes the packaged checks and the scope of the AI-assisted review. Neither planar argument imports a spherical result or a larger SDP certificate.

## Compact rational plane-and-sphere progress

The [new manuscript](compact_rational/Spectator_Estimates_Plane_and_Sphere.pdf) reports `H_N^2 >= gamma H_N + D_N/3` with `gamma > 1/16` in a short calculation and `gamma > 19/100` in an extended calculation. It also treats sufficiently large spheres. See the [reading guide](compact_rational/README.md) for the exact coefficients and scope.

This addition has **partial review status**. The scalar budgets and five tail margins agree with exact arithmetic; the full 33/135 pivot calculations have not been replayed, and the source/verifier named in the PDF are not yet included. Its compact matrix certificate should not be confused with the much smaller hand worksheets above. The original planar proofs remain the first reading recommendation and are preserved unchanged.

The [review note](compact_rational/REVIEW.md) explains the physical contact quotient, the spherical transfer, and the remaining verification work. The [limited-check folder](../verification/compact_rational/fermionic_v1/README.md) contains a reproducible scalar check with an explicit statement of what it does not verify.

## Computational overview

The [two-certificate memorandum](overview/Fermionic_V1_Two_Certificate_Memorandum.pdf) explains the smaller and stronger witnesses and their common framework. Its matching source and PDF now include a separate disclosure cover. The original scientific text, November date, and printed page numbering are retained. Earlier literature comparisons and suggestions for manuscript organization remain historical; [RESULTS.md](../RESULTS.md) records the scope of this snapshot.

## Preserved computational package

Use the [computational guide](computational/README.md) for the original reports, witnesses, and verifiers. The [compact-bound report](computational/fermionic_v1_compact_bound_report.pdf) is retained as supplied, with `report.tex` in the same package. This guide supplies an AI-assistance notice without editing the imported files.

All 39 original files in `computational/`, including the report, source, internal checksums, discovery records, and historical verification outputs, retain their exact bytes. A missing AI notice in an imported report or source is not a claim that it was produced without AI. Read or redistribute the historical report with this guide and the root disclosure.

The exact tools/models used for every calculation or passage are not consistently established. This guide does not infer precise versions from informal model names or assign all fermionic work to Astra 6.2 Ultra.

## Verification status

The exact certificate runs establish the specific arithmetic claims recorded in [verification/](../verification/README.md); the analytic reductions and tail/transfer estimates are part of the written proof. The review records are AI-assisted and do not establish completed independent human review or formal proof-assistant certification. [PROVENANCE.md](../PROVENANCE.md) explains the relationship among original sources, current reading editions, and historical evidence.
