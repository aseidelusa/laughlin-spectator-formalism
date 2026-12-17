# Changes between research snapshots

## Publication follow-up for v0.7-draft

- Recorded version DOI [10.5281/zenodo.25360643](https://doi.org/10.5281/zenodo.25360643), publication date 17 December 2026, and release commit `1515efecee24ed342d11167340f3c84114f300c9`.
- Verified the downloaded Zenodo ZIP against its advertised MD5 checksum and the published tag: all 373 repository files match byte for byte, and the archived root SHA-256 manifest passes.
- Updated citation and published-status metadata, release notes, provenance, the current branch inventory, and checksums. This documentation follow-up preserves the release tag and research files; it does not rerun mathematical certificates.

## 0.7-draft - published 17 December 2026

Published on GitHub and Zenodo on 17 December 2026. [DOI 10.5281/zenodo.25360643](https://doi.org/10.5281/zenodo.25360643).

- Added an independent hand-checkable fermionic cylinder proof based on inward pair flow, transport of exact annihilation constraints, conjugation estimates, and angles between constraint spaces. The proof gives a uniform norm cost on the full physical Hilbert space, including every finite particle number and total momentum.
- Preserved all six files from each of the successful continuation and its preceding criterion/obstruction package. The earlier unresolved status remains historical; the continuation supplies the missing independent estimate.
- Added a separate coverage note taking the transport cap from `b=2/3` to `b=3/4`, with all constants reevaluated. Its threshold `sqrt(log(4/3))` overlaps the existing analytic wide-cylinder range through `sqrt(2)*pi/8`. The same finite constant `M=M(3/4)` gives `Hhat >= Q/M` and `H^2 >= (Lambda_F(kappa)/M) H` at every circumference. The wide physical bound remains above `1/94`.
- The new constant is extremely small. The stronger all-circumference `1/100` fermionic result remains computer-assisted; the earlier bosonic and fermionic numerical bounds are retained.
- Credited the motivating Moore–Read exact-zero-mode handoff, which grew from Xiang Tang's particle-loss argument, while identifying the inward-flow and projection-angle construction as subsequent proof development. The private handoff itself is not imported.
- Added the optional `fermion_cylinder_zero_mode` replay target to `cylinder` and `all`, source-preservation records, a bounded review note, and current release metadata. The new checker tests finite algebra/sign identities and exact overlap arithmetic; it does not machine-prove the uniform estimates.
- Prepared from public main `2446a8dcd4999275042e037da0dba544d9c69d03`, including the v0.6 publication metadata. The subsequent v0.7 publication is recorded above. The v0.6 DOI continues to identify its original archived tag.

## Publication follow-up for v0.6-draft

- Recorded the assigned version DOI [10.5281/zenodo.25302360](https://doi.org/10.5281/zenodo.25302360), publication date 16 December 2026, and release commit `2f48d5772e9becb0ebdbe65e80d6fefe2ddab121` in the default-branch metadata.
- Verified the downloaded Zenodo ZIP against its advertised checksum and the release tag: all 348 repository files match byte for byte. The root inventory, root checksums, and all nine nested checksum manifests pass.
- Updated current release descriptions, citation metadata, provenance, the root manifest, and checksums. The publication record describes the archived release separately from this documentation follow-up.
- Preserved the released tag, research files, and historical preparation and verification records. This follow-up covers publication metadata and archive integrity; no certificate arithmetic was rerun.

## 0.6-draft — published 16 December 2026

Published on GitHub and Zenodo on 16 December 2026. [DOI 10.5281/zenodo.25302360](https://doi.org/10.5281/zenodo.25302360). The preceding archived release is [v0.5-draft](https://doi.org/10.5281/zenodo.25131865).

- Added the full bosonic V0 and fermionic V1 interactions on the infinite orbital lattice, for every inverse radius `kappa > 0` and every finite `N >= 2`. The physical gaps are at least `Lambda_B(kappa)/1000` and `Lambda_F(kappa)/100`, respectively, where each `Lambda` is the exact two-particle gap in the planar unit-energy normalization. The corresponding coefficient-one unordered-pair projector gaps are at least `1/1000` and `1/100`.
- Preserved the seven-file bosonic package under `bosonic_v0/cylinder/` and the 56-file fermionic package under `fermionic_v1/cylinder/`, including source/PDF pairs, exact-check programs, reports, supplied logs, journals, and internal checksums. The bosonic argument prints all arithmetic for direct human verification. The all-circumference fermionic proof is computer-assisted; its original wide-cylinder, few-particle, and limitation supplements are retained.
- Preserved the 64-file later fermionic reduction under `fermionic_v1/cylinder_hand_reduction/`. It provides two alternative intermediate-interval comparisons and a weaker `10^-4` uniform fallback with the original outer proofs. Both replacements remain computer-assisted. The original `1/100` theorem remains the principal result, and the signed obstructions concern only their specified proof methods.
- Added package guides and a separate [fresh verification record](verification/cylinder/README.md). The selected exact replays passed: the optional bosonic arithmetic, the main fermionic certificate and F11 transfer, and the one-star and both pair reductions with the inherited tail estimate. Optional obstruction and few-particle logs remain historical evidence. These checks do not constitute a new independent review of all analytic arguments.
- Added `boson_cylinder`, `fermion_cylinder`, and `fermion_cylinder_reduction` verification targets, the combined `cylinder` group, and inclusion in the default `all` group. Updated result summaries, normalization and scope statements, AI disclosure, provenance, prepublication metadata, inventory, and checksums.
- Started from public main `785a0d23b8afc1647f2395a469e9e530339219bf`, including the v0.5 publication metadata and documentation-checksum correction. Preserved the previously released research files, archived tags, and historical verification records. The archived v0.5 DOI predates the cylinder additions.

## Publication follow-up for v0.5-draft

- Recorded the assigned DOI, publication date, release commit, and verified Zenodo archive identity in the default-branch metadata. The 202 archived files match the prepared research snapshot.
- Corrected the single stale README digest in `bosonic_v0/physical_half_gap/SHA256SUMS`, then refreshed the root inventory and checksums. The archived v0.5 copy retains this documentation-checksum mismatch; its root manifest is consistent, and its mathematical sources and certificate data are unaffected.
- Preserved the released tag, research files, and historical verification records. No certificate arithmetic was rerun for this follow-up.

## 0.5-draft — published 12 December 2026

Published on GitHub and Zenodo on 12 December 2026. [DOI 10.5281/zenodo.25131865](https://doi.org/10.5281/zenodo.25131865). The preceding archived release is [v0.4-draft](https://doi.org/10.5281/zenodo.24886288).

- Added the bosonic spherical physical half-gap package, preserving all 17 supplied files: PDF/LaTeX proof, exact verifier, both frozen planar witnesses, original replay and journal, attribution, license texts, and checksums.
- Recorded the uniform bound `0.527366900733857...` for `Q >= 10000`, retaining a positive disjoint-contact term, and the exact planar coefficient `0.534751907789950963953...` for `Q >= 100000000`. Both thresholds are independent of boson number. The first witness alone also yields `0.53435 H + 0.001 D` at the latter threshold.
- Added a repository reading guide, an AI-assisted mathematical review record, and a fresh exact replay through the `boson_sphere` verification target. The interval certificates cover all fluxes above the stated thresholds; an alternative finite-head contraction argument reaches the endpoint at `Q >= 10^11`.
- Confirmed that the two compressed sphere datasets reproduce every integer factor in the released planar JavaScript witnesses. No new SDP witness is introduced.
- Retained the earlier human-checkable proofs, planar certificates, and historical verification records. The compact rational fermionic manuscript remains marked partial review.
- Clarified that positivity of `G_n(1,0)` for arbitrary spectator number remains unproved, and that the physical half-gap does not establish a whole-auxiliary-space half-gap for `G_n(1,1)`.
- Updated reading guides, result index, AI disclosure, provenance, citation metadata, inventory, and checksums. The update starts from current public main, including the post-v0.4 metadata edits.

## Publication metadata for v0.4-draft

Recorded the assigned Zenodo version DOI and citation date, the published tag and its commit, and the release time on GitHub. Refreshed the branch inventory and checksums. [DOI 10.5281/zenodo.24886288](https://doi.org/10.5281/zenodo.24886288)

## 0.4-draft — prepared 5 December 2026 (America/Chicago)

- Added the uniform planar bosonic physical half-gap proof, with exact lower bounds of `0.534341161156462585...` from one Gram witness and `0.534751907789950963953...` from two.
- Included the two frozen integer witnesses, independent exact matrix verification, and the rational scalar checks. The earlier physical, whole-space, spherical, and fermionic results and their verification records remain available.
- Refreshed the result index, provenance, citation metadata, inventory and checksums for this prepared snapshot.

## Publication metadata for v0.3-draft

- Recorded version DOI [10.5281/zenodo.24770781](https://doi.org/10.5281/zenodo.24770781) and all-versions DOI [10.5281/zenodo.24739418](https://doi.org/10.5281/zenodo.24739418).
- Recorded the published GitHub tag `v0.3-draft` at commit `c9c9e1f050f41d10ef787ac5c6f0c2bf7f5bbafb`. Publication was at `2026-12-03T05:54:14Z`, or 23:54 on 2 December in America/Chicago. The CFF citation date follows Zenodo's publication date, `2026-12-03`.
- Checked the downloaded Zenodo ZIP against its advertised checksum, the GitHub tag, and the prepared cumulative snapshot. All 165 file contents match, the internal checksums pass, and the accidental upload wrapper is absent.
- Updated only README, citation metadata, provenance, this change log, the manifest, and root checksums. The research files, verification records, and archived release tag are retained. The refreshed inventory describes the current branch after this publication-metadata follow-up, rather than claiming byte identity for its six updated root files with the archived ZIP.

This is a documentation follow-up to the published release; it is not a new research version or a new DOI deposit.

## 0.3-draft — cumulative preparation, 2 December 2026 (America/Chicago)

This cumulative package includes the earlier unapplied v0.3 preparation. There is no intervening public v0.3 release.

- Added the supplied 15-page compact rational fermionic plane-and-sphere PDF, preserving its exact bytes, with a reading guide and bounded review. It reports coefficients `0.062513088306253... > 1/16` and `0.190910872875985... > 19/100`, retaining `D_N/3`.
- Marked that manuscript **partial review** throughout the guides, result index, and manifest. The scalar budgets and five tail margins were checked exactly; the 33/135 pivot calculations were not replayed. Its named LaTeX source and verifier are pending.
- Added a small reproducible scalar-budget check and exact output, explicitly separate from the completed-certificate wrapper.
- Retained the original two-field and seven-field proofs as the recommended path for slim hand arithmetic. Their mathematical documents, worksheets, code, and prior check records retain their exact bytes.

- Added two complete human-checkable planar fermionic V1 proofs: the two-field bound `8292073/774918144 > 1/94`, with an optional retained `D_N/14`, and the seven-field bound `20013628367827/995365404633600 > 1/50`, with retained `3 D_N/20`.
- Added a self-contained merged LaTeX reading copy and its 13-page PDF, with an overview, both arguments, finite worksheets, and verification/provenance notes.
- Preserved both original planar proof packages, their source/PDF pairs, exact-check programs, and internal checksum manifests. Added fresh finite arithmetic transcripts and a source-preservation record.
- Extended the common verification wrapper with `fermion_two_field`, `fermion_seven_field`, and the combined `fermion_planar` target. The existing computational jobs are retained.
- Updated the reading guides, result index, AI-assistance component map, citation metadata, provenance, inventory, and root checksums. Preserved Xiang's collaborative attribution edits and repaired the two dangling possessives in the bosonic guides.
- Added `scripts/refresh_inventory.py` to regenerate the root inventory and checksums after later documentation or citation changes, with a read-only `--check` mode.
- Retained the existing bosonic manuscript, including its introduction, and both older computational packages byte for byte. Earlier verification evidence remains historical; it is not relabeled as a new run.
- Recorded the assigned DOI for the preceding `v0.2-draft` release and separated it from this prepared version. This update does not itself publish a GitHub release or assign a DOI to `v0.3-draft`.

## Post-release documentation on main — 2 December 2026

- Added the public DOI `10.5281/zenodo.24739419` to the README and citation file for `v0.2-draft`.
- Incorporated Xiang's collaborative attribution and disclosure wording changes. The current update is based on commit `d852ea8d7a94266a73bff382ca599c412dfba36d`, which includes those edits.
- Those documentation changes did not alter the existing release tag or mathematical source packages. Version 0.3 refreshes the root inventory and checksums to incorporate them.

## 0.2-draft — release edition dated 1 December 2026

- Consolidated the analytic manuscripts, computational packages, AI disclosures, and material-specific licensing for the first public research snapshot, identified by GitHub tag `v0.2-draft`.
- Added `AI_ASSISTANCE.md`, explicitly acknowledging ChatGPT (OpenAI) and substantive AI roles in mathematics, code, verification, drafting, literature synthesis, and archive preparation. The model used for the bosonic draft is recorded as Astra 6.2 Ultra.
- Added a visible summary to the README and fuller provenance information, separating the authors' 2015 framework from the later AI-assisted uniform-gap developments.
- Added disclosure-only covers to the main bosonic manuscript, whole-space note, fermionic overview, and background memorandum. The original scientific text and printed page numbering are retained; the PDFs now have one additional cover page each.
- Updated the associated reading and verification guides, added parent guides for the bosonic and fermionic materials, and clarified that the mathematical review records are AI-assisted.
- Added a new editorial-preservation and build record, while retaining the original source-specific audit/build evidence and all 57 files in the two computational packages unchanged.
- Updated the descriptive citation metadata, source/current-version relationships, inventory, and root checksums. Human authorship and the material-specific licensing are unchanged. Release metadata specifies 1 December 2026 (America/Chicago); the Zenodo DOI will be recorded once assigned. Preparing this edition does not itself publish a GitHub release.

## Earlier preparation — licensing and documentation

- Reworked the root README as a research overview, with a compact results table, a reading guide, and citation guidance.
- Added `LICENSE.md`, `LICENSE-MIT`, and `LICENSE-CC-BY-4.0`, defining MIT terms for project software and CC BY 4.0 terms for original research documents and supporting data, including the current proof manuscript PDF and source.
- Added the repository URL to the README and `CITATION.cff`. Kept the optional CFF license field unset because a license list would describe alternative licenses, rather than the division by material in this archive.
- Described the original preparation status in historical terms, so it remains distinct from any later public release.
- Updated the source inventory and root checksums for these documentation changes. At this earlier licensing/documentation step, the mathematical manuscripts, computational packages, and verification records retained their original contents. The separate disclosure revision above adds only front matter to four reading documents.

## 0.2-draft — original preparation, 1 December 2026

- Replaced the standalone `Gap_of_gaps-13.pdf` with the current self-contained manuscript source and a PDF compiled from it, under the stable names `bosonic_v0/analytic/bosonic_laughlin_gap.tex` and `.pdf`.
- Removed the superseded missing-source notice and added a reading and compilation guide.
- Included the completed six-page whole-space note with matching source. The note proves the strict bound `G_n(1,1) > I/16`, with an explicit uniform margin, and explains the raw Gram/completed-operator notation.
- Added the dedicated spherical audit, component review notes, and supplementary exact checks. The audit covers the large-flux transfer uniformly in particle number, explicit thresholds, small spheres, and the common all-flux bound.
- Updated the result index to distinguish the asymptotic spherical constant, explicit finite-flux estimates, and all-flux positivity.
- Updated provenance, citation version, source inventory, and archive checksums.
- Retained the two original computational packages and their three certificates unchanged: bosonic `0.2739296...`, fermionic `0.2003919...`, and fermionic `0.2416561...`.
- Re-ran all three computational verifiers successfully from the rebuilt archive and checked both source packages against their original ZIPs. The updated verification records distinguish this run from the retained earlier component records.
- Made the optional spherical arithmetic scripts portable and checked their output against the retained evidence. They print results by default and preserve archived evidence files.

## 0.1-draft — original preparation, 1 December 2026

Initial curated preparation snapshot: the improved bosonic analytic PDF, a preliminary whole-space note, the reconstructed bosonic computational package, both compact fermionic certificates, background memoranda, exact verification records, and a common verification wrapper.

The two original preparation entries above describe assembly stages and do not denote public GitHub releases. The release edition is identified separately at the beginning of this change log.
