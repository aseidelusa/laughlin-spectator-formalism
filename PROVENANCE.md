# Provenance and version relationships

Version 0.2-draft, prepared 1 December 2026 (America/Chicago).

## Current analytic manuscript

`Bosonic-Laughlin-gap-improved-1.tex` is included without content changes under the stable name `bosonic_v0/analytic/bosonic_laughlin_gap.tex`. Its SHA256 is:

```text
cb3aa9a68fc24b9252db077fa9863ef9e4419ee40a2fe8191a07e2a3433da622
```

The adjacent `bosonic_laughlin_gap.pdf` is compiled from that source. This source is a revised, expanded manuscript; it is not represented as the exact source of the earlier `Gap_of_gaps-13.pdf`. The older PDF and its missing-source notice from version 0.1 have been removed from the analytic folder. The new folder contains one matching source/PDF pair and a build guide.

The manuscript's mathematical core is the analytic bosonic bound `0.0843823861...`, its spherical extension, and the all-flux completion. Numerical exploration suggested its scalar weights; the displayed factorization and finite coefficient data support direct analytic verification.

## Computational packages and background documents

These imported components retain their original contents and internal checksum manifests where supplied. Their source identities are recorded in `MANIFEST.json`.

- **bosonic_v0_two_tag_gap_rederivation.zip** supplies `bosonic_v0/computational/`. Its rational record is an equivalent serialization reconstructed from the printed tables in the two included input PDFs. Those PDFs, including `input/Gap_of_gaps-7.pdf`, remain necessary source material for the reconstruction. The historical `sharper.json` bytes and older outer ZIP filename were not recovered. Verification rebuilds the matrices without requiring original optimizer output or stored Gram factors.
- **fermionic_v1_compact_bound.zip** supplies `fermionic_v1/computational/`. This package contains both the ten-orbital `0.2003919...` and eleven-orbital `0.2416561...` witnesses. Discovery logs, diagnostics, and benchmarks retain their original dates and limitations.
- **Fermionic_V1_Two_Certificate_Memorandum.pdf/.tex** provide the common analytic framework and comparison of both fermionic witnesses. Older suggestions about manuscript organization are historical; the present collection centers on the analytic bosonic proof.
- **Laughlin_Gap_Memorandum_Expanded.pdf/.tex** provide background on the spectator framework, the physical/auxiliary distinction, and earlier research directions. This November working document is accompanied by a status guide. The authors' account of the framework's 2015 origins is distinct from the 2026 preparation dates of these files.

The imported reports' literature comparisons retain their original context. Preparing this snapshot did not entail a new literature survey.

## Companion derivation and audit evidence

- **Whole-space corollary:** `spectator_formalism/whole_space_corollary/` contains the completed six-page note, matching self-contained source, and reading guide. It supplies an additional deduction, `G_n(1,1) > I/16`, from the planar scalar construction and tagged-pair Gram identity. It includes the operator argument and full finite scalar data. This result is not explicitly stated in the main manuscript. The supporting scalar-audit record is in [verification/analytic/whole_space/](verification/analytic/whole_space/README.md).
- **Spherical audit:** `verification/analytic/bosonic_sphere/` records a dedicated review of the exact source hash above. Separate reviews checked recoupling and coherent occupation, the uniform-transfer argument, explicit thresholds, and finite spheres. Together with the previously reviewed planar scalar certificate, they identified no unresolved mathematical gap. Supplementary exact-check scripts and outputs accompany the analytical review notes.
- **Computational verification:** `verification/` records the canonical certificate checks. Verifiers run in separate working copies because the fermionic scripts write result JSON files. The original source packages and historical outputs are preserved.

The spherical audit is source-specific. Neither the planar whole-space note nor `fermionic_v1_uniform_search_checkpoint.zip` supplies that audit. The latter is a separate fermionic research checkpoint and is outside this archive.

Archive assembly and the mathematical reviews used AI assistance. The review records state what was checked; they do not claim formal proof-assistant certification or completed external peer review.

## Archive documentation and scope

The root README, result index, change log, citation metadata, manifest, checksums, and verification wrapper organize the research materials for review and reproduction. The original computational package files are retained unchanged.

The standalone earlier `0.012` bosonic draft, the sequence of fermionic cusp/fusion and uniform-search checkpoints, Moore-Read searches, and separate half-gap explorations are outside the core snapshot. Historical inputs required by an included verifier and the level-eight comparison within the current manuscript remain included. This selection keeps the archive focused on the results in `RESULTS.md`.

The original version 0.2-draft package was prepared before a public GitHub release, DOI, or new license had been assigned. Its preparation date is distinct from a public release date. The repository URL is now recorded in `CITATION.cff`; the public release date and DOI remain to be added when available.

## Licensing

[LICENSE.md](LICENSE.md) specifies the division of scope: project software is under the MIT License, and original research documents and supporting data are under CC BY 4.0, including the current bosonic proof manuscript PDF and LaTeX source. Existing third-party terms are preserved. The root notices cover the imported project packages without changing their files or internal checksum manifests.

The standard license texts were obtained from the SPDX license-list-data repository: [MIT](https://raw.githubusercontent.com/spdx/license-list-data/main/text/MIT.txt) and [CC BY 4.0](https://raw.githubusercontent.com/spdx/license-list-data/main/text/CC-BY-4.0.txt). The MIT copyright placeholder was filled with the project authors and year; the remaining license text and the complete CC BY 4.0 text were retained unchanged. The official terms are also available from the [Open Source Initiative](https://opensource.org/license/mit) and [Creative Commons](https://creativecommons.org/licenses/by/4.0/legalcode.en).
