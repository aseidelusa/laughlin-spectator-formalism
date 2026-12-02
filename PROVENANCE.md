# Provenance and version relationships

Version 0.2-draft. Original preparation: 1 December 2026 (America/Chicago). Release edition: `v0.2-draft`, dated 1 December 2026.

## Current analytic manuscript

The analytic manuscript was supplied as `Bosonic-Laughlin-gap-improved-1.tex`. The original source, before the disclosure cover was added, has SHA256:

```text
cb3aa9a68fc24b9252db077fa9863ef9e4419ee40a2fe8191a07e2a3433da622
```

The current source is `bosonic_v0/analytic/bosonic_laughlin_gap.tex`; the adjacent PDF is compiled from it. The disclosure revision adds a marked cover block only. Removing that block restores the original source bytes exactly. The original text, equations, references, and printed mathematical page numbering are retained. The [disclosure revision record](verification/disclosure_update.json) gives the original and current hashes, build results, and preservation checks. The original [manuscript build record](verification/manuscript_build.json) remains unchanged as historical evidence; its hashes identify the pre-disclosure edition.

The supplied source is a revised, expanded manuscript; it is not represented as the exact source of the earlier `Gap_of_gaps-13.pdf`. The older PDF and its missing-source notice from version 0.1 were removed from the analytic folder. The current folder contains one matching source/PDF pair and a build guide.

The manuscript's mathematical core is the analytic bosonic bound `0.0843823861...`, its spherical extension, and the all-flux completion. Numerical exploration suggested its scalar weights; the displayed factorization and finite coefficient data support direct analytic verification.

## Computational packages and background documents

The two computational packages retain their original contents and internal checksum manifests. The two reading memoranda now have disclosure covers; their original scientific text is retained, with the source-preservation relation recorded separately. Original input identities remain in `MANIFEST.json`; current file hashes appear in its file inventory.

- **bosonic_v0_two_tag_gap_rederivation.zip** supplies `bosonic_v0/computational/`. Its rational record is an equivalent serialization reconstructed from the printed tables in the two included input PDFs. Those PDFs, including `input/Gap_of_gaps-7.pdf`, remain necessary source material for the reconstruction. The historical `sharper.json` bytes and older outer ZIP filename were not recovered. Verification rebuilds the matrices without requiring original optimizer output or stored Gram factors.
- **fermionic_v1_compact_bound.zip** supplies `fermionic_v1/computational/`. This package contains both the ten-orbital `0.2003919...` and eleven-orbital `0.2416561...` witnesses. Discovery logs, diagnostics, and benchmarks retain their original dates and limitations.
- **Fermionic_V1_Two_Certificate_Memorandum.pdf/.tex** provide the common analytic framework and comparison of both fermionic witnesses. A disclosure cover was added to both the reading PDF and its source; the original body and printed pagination are retained. Older suggestions about manuscript organization are historical; the present collection centers on the analytic bosonic proof.
- **Laughlin_Gap_Memorandum_Expanded.pdf/.tex** provide background on the spectator framework, the physical/auxiliary distinction, and earlier research directions. This November working document is accompanied by a status guide and an added disclosure cover; its original body and printed pagination are retained. The authors' account of the framework's 2015 origins is distinct from the 2026 preparation dates of these files.

The imported reports' literature comparisons retain their original context. Preparing this snapshot did not entail a new literature survey.

## Companion derivation and audit evidence

- **Whole-space corollary:** `spectator_formalism/whole_space_corollary/` contains the completed note, matching self-contained source, and reading guide. The six mathematical pages now follow a separate disclosure cover. It supplies an additional deduction, `G_n(1,1) > I/16`, from the planar scalar construction and tagged-pair Gram identity. It includes the operator argument and full finite scalar data. This result is not explicitly stated in the main manuscript. The supporting scalar-audit record is in [verification/analytic/whole_space/](verification/analytic/whole_space/README.md).
- **Spherical audit:** `verification/analytic/bosonic_sphere/` records a dedicated AI-assisted review of the original source hash above, before the disclosure cover was added. The preservation check connects that reviewed text to the current source. Separate reviews checked recoupling and coherent occupation, the uniform-transfer argument, explicit thresholds, and finite spheres. Together with the previously reviewed planar scalar certificate, they identified no unresolved mathematical gap. Supplementary exact-check scripts and outputs accompany the analytical review notes.
- **Computational verification:** `verification/` records the canonical certificate checks. Verifiers run in separate working copies because the fermionic scripts write result JSON files. The original source packages and historical outputs are preserved.

The spherical audit is source-specific. Neither the planar whole-space note nor `fermionic_v1_uniform_search_checkpoint.zip` supplies that audit. The latter is a separate fermionic research checkpoint and is outside this archive.

## AI assistance, writing, and responsibility

The project used substantial AI assistance in mathematical exploration and proof development, programming and verification, drafting and literature synthesis, mathematical review, and archive preparation. ChatGPT (OpenAI) was used in the collaboration with Alexander Seidel. Xiang Tang supplied AI-assisted bosonic proof developments and manuscript drafts; his tool and model are **Astra 6.2 Ultra**. The available record does not identify the model responsible for each individual argument or passage. [AI_ASSISTANCE.md](AI_ASSISTANCE.md) gives the component-level account and its limits.

The spectator framework and initial finite-particle analytic results date to the authors' work beginning in 2015. The later uniform-gap results and the preparation dates of the present documents are distinct from that earlier history. The authors retain responsibility for the research claims, attribution, and presentation. The analytic proofs are presented for direct human verification; this describes their final form and does not imply that they were discovered without AI or that independent human review is complete.

The mathematical audit records are AI-assisted reviews. They state what was checked and do not claim formal proof-assistant certification or completed external peer review. Exact computational certificates establish the particular arithmetic claims identified in their records; the analytic reductions and uniform estimates require the written mathematical arguments.

Scientific source attribution is separate from acknowledgment of AI tools. The manuscript's OpenAI reference cites an external research paper; it is not the disclosure of ChatGPT use. The specific acknowledgment of Shen's occupation estimate is retained. This editorial update does not assert a source for every background passage or reconstruct the missing drafting history.

## Disclosure revision and historical evidence

This revision adds disclosure covers to four reading documents and updates their guides, root documentation, and metadata. It does not change any mathematical source text outside the marked cover blocks. The two computational packages, the previous audit notes, exact outputs, and original build and release-verification records remain unchanged. New checks are recorded in `verification/disclosure_update.json`; they concern editorial preservation and PDF builds, not a new mathematical audit.

The historical PDFs inside the computational packages remain unchanged because they are imported evidence and, in the bosonic package, include inputs used in reconstructing the certificate. Their notices are provided in the parent [bosonic guide](bosonic_v0/README.md) and [fermionic guide](fermionic_v1/README.md), together with `AI_ASSISTANCE.md`.

## Archive documentation and scope

The root README, result index, change log, citation metadata, manifest, checksums, and verification wrapper organize the research materials for review and reproduction. The original computational package files are retained unchanged.

The standalone earlier `0.012` bosonic draft, the sequence of fermionic cusp/fusion and uniform-search checkpoints, Moore-Read searches, and separate half-gap explorations are outside the core snapshot. Historical inputs required by an included verifier and the level-eight comparison within the current manuscript remain included. This selection keeps the archive focused on the results in `RESULTS.md`.

The original version 0.2-draft package was prepared before a public GitHub release, DOI, or new license had been assigned. Its preparation date is distinct from a public release date. The repository URL and release metadata are recorded in `CITATION.cff`. This is the release edition for `v0.2-draft`, with an intended publication date of 1 December 2026 (America/Chicago). Actual public availability is recorded by the GitHub release and subsequent Zenodo record; preparation of these files does not itself perform those publication steps. The Zenodo DOI will be added once assigned.

## Release metadata and integrity

The release edition incorporates the confirmed identification of Astra 6.2 Ultra for Xiang Tang's bosonic proof development and manuscript drafting. The final metadata update changes only `README.md`, `CITATION.cff`, `CHANGELOG.md`, `PROVENANCE.md`, `MANIFEST.json`, and the root `SHA256SUMS`. The mathematical manuscripts, result index, licenses, computational packages, and historical verification records retain the bytes of the preceding disclosure edition. The manifest inventory and root checksums have been regenerated for this release edition.

The internal preparation dates, source hashes, and review records remain evidence of the stages they actually describe. A later DOI addition to the live repository should retain that history and refresh the affected inventory and checksums.

## Licensing

[LICENSE.md](LICENSE.md) specifies the division of scope: project software is under the MIT License, and original research documents and supporting data are under CC BY 4.0, including the current bosonic proof manuscript PDF and LaTeX source. Existing third-party terms are preserved. The root notices cover the imported project packages without changing their files or internal checksum manifests.

The standard license texts were obtained from the SPDX license-list-data repository: [MIT](https://raw.githubusercontent.com/spdx/license-list-data/main/text/MIT.txt) and [CC BY 4.0](https://raw.githubusercontent.com/spdx/license-list-data/main/text/CC-BY-4.0.txt). The MIT copyright placeholder was filled with the project authors and year; the remaining license text and the complete CC BY 4.0 text were retained unchanged. The official terms are also available from the [Open Source Initiative](https://opensource.org/license/mit) and [Creative Commons](https://creativecommons.org/licenses/by/4.0/legalcode.en).
