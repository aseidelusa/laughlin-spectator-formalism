# Provenance and version relationships

## Archived v0.7-draft: independent fermionic cylinder proof

Prepared on **17 December 2026 (America/Chicago)** from public main commit `2446a8dcd4999275042e037da0dba544d9c69d03`, including the v0.6 publication follow-up. GitHub published **v0.7-draft** at `2026-12-17T22:45:51Z` (17 December 2026, 16:45:51 in Chicago), from tag commit `1515efecee24ed342d11167340f3c84114f300c9`. Zenodo assigns the publication date **2026-12-17** and [DOI 10.5281/zenodo.25360643](https://doi.org/10.5281/zenodo.25360643). The preceding [v0.6-draft archive](https://doi.org/10.5281/zenodo.25302360) predates the independent fermionic cylinder proof.

The [new package](fermionic_v1/cylinder_zero_mode/README.md) preserves all six files from `fermion-zero-mode-continuation.zip` under `continuation/` and all six files from `fermion-zero-mode.zip` under `predecessor/`. Their archive hashes and individual file identities are in [SOURCE_RECORD.json](fermionic_v1/cylinder_zero_mode/SOURCE_RECORD.json). Original reports, logs, proof source/PDF, checker programs, and expected outputs remain byte-for-byte copies. The predecessor's open-problem language records its status before the successful continuation.

The motivating Moore–Read handoff explicitly credited Xiang Tang's particle-loss argument and earlier spectator-formalism developments. It directed attention to exact zero modes, insertion/removal, and controlled multipliers. The first cylinder investigation adapted that direction; the successful continuation subsequently developed inward pair flow, exact constraint transport, and estimates on projection angles. This is substantial research influence, not a claim that the final proof is an application of a proved Moore–Read gap theorem. The private handoff is described for attribution and is not republished here.

The additive [coverage note](fermionic_v1/cylinder_zero_mode/RANGE_COROLLARY.pdf), with matching source and Markdown text, makes an editorial corollary explicit. The original theorem states `[0.70,0.95]` and chooses `b=2/3`; every estimate remains valid with `b=3/4`, with all constants reevaluated. This overlaps the existing hand-checkable wide-cylinder appendix and yields the all-circumference positive bound. The note preserves the stronger, separately computer-assisted `1/100` result and does not claim a torus theorem.

The [new verification record](verification/cylinder_zero_mode/README.md) and [update record](verification/v0.7_update.json) distinguish the finite replay, parameter-range checks, source preservation, and mathematical review. Older certificate transcripts retain their original dates and are not relabeled as fresh runs. The author-edited joint manuscript remains in preparation.

### Publication follow-up

The downloaded Zenodo ZIP passes its advertised MD5 check, and all **373 repository files** match the published tag byte for byte after removing the ZIP's top-level directory. The archived root SHA-256 manifest passes. The ZIP has SHA-256 `8efeb9ea42a3caac72ca5f3a85694d9a5d29d4eaa1486a1048886e1eb6231941`.

This documentation follow-up starts from the published tag commit `1515efecee24ed342d11167340f3c84114f300c9`. It records the assigned DOI, release date, and archive identity, updates the current citation and release-status wording, and refreshes the branch inventory and checksums. The source metadata and archive checks are recorded in `MANIFEST.json` under `publication_record`.

The archived tag and deposited files retain their published contents. All research files and historical preparation and verification records are preserved. The root inventory describes the branch after this documentation follow-up. No mathematical certificates are rerun.

## Archived v0.6-draft: full infinite-cylinder interactions

The cylinder update was prepared on **16 December 2026 (America/Chicago)** from public main commit [`785a0d23b8afc1647f2395a469e9e530339219bf`](https://github.com/aseidelusa/laughlin-spectator-formalism/tree/785a0d23b8afc1647f2395a469e9e530339219bf), which includes the v0.5 publication metadata and the corrected nested README checksum described below. GitHub published **v0.6-draft** at `2026-12-16T17:55:05Z` (16 December 2026, 11:55:05 in Chicago), from tag commit `2f48d5772e9becb0ebdbe65e80d6fefe2ddab121`. Zenodo assigns the publication date **2026-12-16** and [DOI 10.5281/zenodo.25302360](https://doi.org/10.5281/zenodo.25302360). The preceding [v0.5-draft archive](https://doi.org/10.5281/zenodo.25131865) predates the cylinder additions.

Three supplied packages were imported without changing their contents:

| Supplied material | Repository location | Preserved contents |
| --- | --- | --- |
| `cylinder-gap.zip` | [bosonic_v0/cylinder/](bosonic_v0/cylinder/README.md) | All seven files: `cylinder.tex`, matching PDF, `REPORT.md`, `verify.py`, supplied verification transcript, research journal, and checksum manifest |
| `fermion-cylinder-gap.zip` | [fermionic_v1/cylinder/](fermionic_v1/cylinder/README.md) | All 56 files: main proof/source, exact data and verifiers, reports and logs, F11 wide-cylinder supplement, few-particle supplements, limitation note, attribution and license notices, and checksums |
| `fermion-hand.zip` | [fermionic_v1/cylinder_hand_reduction/](fermionic_v1/cylinder_hand_reduction/ARCHIVE_GUIDE.md) | All 64 files: reduction/source, arithmetic worksheet, original README, affirmative comparison data and checkers, scoped obstruction notes, journal, supplied logs, checksums, and its baseline proof/archive |

The repository adds a README alongside each cylinder proof package and an `ARCHIVE_GUIDE.md` alongside the reduction's preserved README. Source identities and file hashes are recorded in the root inventory. The original package manifests and historical outputs retain their supplied contents.

The bosonic theorem is a hand-checkable bound for the full lowest-Landau-level contact interaction. It gives `H^2 >= Lambda_B(kappa) H/1000` and `Hhat^2 >= Hhat/1000`. The fermionic theorem gives `H^2 >= Lambda_F(kappa) H/100` and `Hhat^2 >= Hhat/100` and is computer-assisted. Both apply at every `kappa > 0` and every finite `N >= 2` on the entire orbital lattice, also in each total momentum sector. The physical interactions have unit planar two-particle energy; `Lambda_B` and `Lambda_F` are their exact cylinder two-particle gaps. `Hhat` uses one orthogonal range projector per unordered pair, normalizing the two pair-momentum parities separately. [RESULTS.md](RESULTS.md#cylinder-normalization-and-scope) gives the prefactors, formulas, and scope.

The later reduction addresses the closed intermediate interval `0.70 <= kappa <= 0.95`. It preserves the physical moment constraints and imports the quartet comparison, analytic tails, and outer regimes from the original proof. Its one-star and pair constructions provide alternative middle certificates; each yields a weaker `10^-4` uniform bound when combined with the original outer regimes. Both remain computer-assisted, and the original `1/100` theorem remains available. The signed tests in the local, dual, block, and angular notes exclude specified comparison methods, rather than establishing any general impossibility of a short hand proof.

The [release-preparation verification record](verification/cylinder/README.md) is separate from every supplied log. Selected replays passed for the bosonic arithmetic, the main fermionic certificate and F11 supplement, and the one-star and both pair reductions with the inherited tail estimate. The integrated `cylinder` wrapper group also passed. The optional obstruction and few-particle calculations retain their supplied historical records; they were not newly replayed during release preparation.

These are exact arithmetic checks of the identified certificates and preservation checks of the imported sources. The analytic reductions and infinite-tail bounds remain part of the written arguments. This archive preparation does not constitute a new complete analytic proof audit, completed independent human review, or proof-assistant formalization. The source packages describe AI-assisted research, and [AI_ASSISTANCE.md](AI_ASSISTANCE.md) records the known roles without assigning an unsupported model history.

Previously released research documents, coefficient data, and programs are retained. The new result index and guides distinguish the full cylinder theorems, the supplementary reduction, and the earlier partially reviewed plane-and-sphere manuscript. The v0.5 and earlier publication records below retain their historical dates and scope.

### Publication follow-up

The downloaded Zenodo ZIP passes its advertised MD5 check, and all **348 repository files** match the published tag byte for byte after removing the ZIP's top-level directory. The root SHA-256 manifest, file inventory, and all nine nested checksum manifests pass. The ZIP has SHA-256 `8f38bb81c6e1bb00b8b399fc0ef11431ae1f68a1e8ed4a595bed4aeca07c7eb5`.

The publication metadata follow-up starts from the published tag commit [`2f48d5772e9becb0ebdbe65e80d6fefe2ddab121`](https://github.com/aseidelusa/laughlin-spectator-formalism/tree/2f48d5772e9becb0ebdbe65e80d6fefe2ddab121). It records the assigned DOI, release dates, and archive identity in the current branch and replaces the prepublication notices in the root documentation. The v0.6 source URLs, timestamps, and archive checks are retained in `MANIFEST.json` under `archived_v0_6_metadata.publication_record`.

The archived `v0.6-draft` tag and its Zenodo ZIP remain unchanged. The root inventory and checksums describe the branch after this documentation follow-up. All research documents, programs, coefficient data, and historical preparation and replay records retain their released contents. This follow-up verifies publication metadata and archive integrity; it does not rerun mathematical certificates or extend the scope of the release-preparation checks.

## Archived v0.5-draft: spherical bosonic physical half-gap

This update was prepared on **12 December 2026 (America/Chicago)** from public main commit [`931699422a8353b8db6a5856e1172f9a0885dc94`](https://github.com/aseidelusa/laughlin-spectator-formalism/tree/931699422a8353b8db6a5856e1172f9a0885dc94). This base includes the publication metadata added after the archived v0.4-draft tag. GitHub published v0.5-draft at `2026-12-12T17:07:53Z` (12 December 2026, 11:07:53 in Chicago), from tag commit `2971a50537bcb36cfe950a28106ab37797a7ecd3`. Zenodo assigns the publication date **2026-12-12** and [DOI 10.5281/zenodo.25131865](https://doi.org/10.5281/zenodo.25131865). The preceding release remains archived as [v0.4-draft](https://doi.org/10.5281/zenodo.24886288).

The source is the supplied `spherical-transfer.zip` (730,642 bytes; SHA-256 `5d8d11eb86cb08d0dd1bde8b8708dc4e3c57770ea6c94184e2244b627690cb4c`). Its 17 files are imported byte for byte under [bosonic_v0/spherical_half_gap/](bosonic_v0/spherical_half_gap/README.md), including the fourteen-page PDF, matching LaTeX source, verifier, compressed integer factors, original replay, research journal, attribution, license notices, and internal checksum manifest. The repository adds a reading guide alongside those files. The input manifest covers the original 16 files other than itself; the root inventory also covers the new guide and repository-level records.

The supplied proof transfers the released planar witnesses to the sphere. With unit unordered-pair projectors, it proves `H^2 >= 0.527366900733857... H + 0.001234386646715... D` for every `Q >= 10000`, and `H^2 >= d_* H` with the exact planar coefficient `d_* = 0.534751907789950963953...` for every `Q >= 100000000`, uniformly for all `N >= 2`. Here `D` counts ordered choices of disjoint unordered pairs. The first witness alone gives `H^2 >= 0.53435 H + 0.001 D` at the latter threshold. At Laughlin flux `Q=2(N-1)`, the respective sufficient particle thresholds are `N >= 5001` and `N >= 50000001`.

The two compressed witness datasets were checked against the JavaScript factors in the frozen v0.4-draft package: their headers and every integer factor agree. The new work supplies the spherical heat comparison, occupation estimates, finite-flux error control, and transfer of the physical certificate. It introduces no newly optimized SDP witness. The [fresh wrapper replay](verification/bosonic_v0_spherical_half_gap.txt) is separate from the preserved input replay. The [review note](verification/bosonic_v0_spherical_half_gap_review.md) describes the AI-assisted analytical audit and its limits. The [update record](verification/v0.5_update.json) records preservation of the supplied package and existing research files.

The source package does not identify its precise AI model or settings. This update records the known AI-assisted development and review without assigning an unconfirmed model. The proof is a computer-assisted spherical result; the earlier bosonic argument intended for direct human verification remains a separate component. Positivity of the bare `G_n(1,0)` for arbitrary spectator number remains open in the documented research. The physical half-gap does not assert a half-gap for the full auxiliary `G_n(1,1)`.


### Publication and archive integrity

The Zenodo archive was downloaded and its advertised MD5 verified. All **202 repository files** match the prepared v0.5 snapshot byte for byte after removing the ZIP's top-level wrapper. The root SHA-256 manifest and file inventory pass. The archived ZIP has SHA-256 `cad08c94316b6a7fabffa618453b639032490aeccbb3a2fe8cfb3d63f0b66c53`. The source URLs, timestamps, archive identity, and checks are recorded in `MANIFEST.json` under `archived_v0_5_metadata.publication_record`.

A deeper check found one documentation-only inconsistency in the archived package: `bosonic_v0/physical_half_gap/SHA256SUMS` retains the earlier hash for its README, which had been edited to link the new spherical result. Every other entry in that manifest, and all five other nested package manifests, passes. Consequently, the archived root wrapper's default `all` run and `boson_half_gap` target stop at the planar package's README precheck; the independent `boson_sphere` target is unaffected. This follow-up corrects that one digest; it changes neither the README itself nor any proof, program, or certificate. The root manifest and checksums are then refreshed.

The follow-up also records the assigned DOI and dates in the root metadata and result index. The archived `v0.5-draft` tag and Zenodo ZIP are preserved. The historical preparation and replay records describe the tagged research snapshot and retain their original contents and scope. No mathematical certificate was rerun for this metadata and checksum correction.

## Archived v0.4-draft

GitHub published v0.4-draft at `2026-12-06T05:30:36Z` (5 December 2026, 23:30:36 in Chicago). The Zenodo record names Alexander Seidel and Xiang Tang, gives the citation date as 6 December 2026, and links to the GitHub tag at commit `afc33c6c4d227f8c2449b8162c6236e098516cda`. [DOI 10.5281/zenodo.24886288](https://doi.org/10.5281/zenodo.24886288)

The tagged GitHub tree passed its inventory and checksum check across all 180 files. Zenodo's reported archive size and checksum are recorded in `MANIFEST.json` as catalog metadata. Verification covered the public records, the tag, and the GitHub tree. This follow-up supplies citation metadata for the default branch.

### Preparation

The base is public main commit `b052e4c283b24bbffbeb87e14c1fda838ea21214`. The new physical package is selected from the archive supplied for this update, `bosonic_two_inequality_sdp.zip` (11,092,142 bytes, SHA-256 `2a4d57b5e0470cb452efc5aa93badca1390b7a6d8c32655c90581ad6de5f386b`). All 915 entries in the source archive's internal checksum file passed. The manifest records the identity of the supplied ZIP under its supplied filename.

The [physical proof](bosonic_v0/physical_half_gap/planar_physical_half_gap.pdf) is an edited extract of the physical and thermal arguments in the supplied 3 December 2026 memorandum. It makes the extraction-range closure argument explicit. The [package guide](bosonic_v0/physical_half_gap/README.md) records the curated files and modifications. The two Gram programs and frozen outputs retain their original bytes. The discarded Shen-following run is excluded. The broader memorandum and its exploratory runs are outside this package.

The [fresh verification record](verification/bosonic_v0_physical_half_gap.txt) covers both finite comparisons, the intermediate staircase checks and the exact rational crossing. In that release, the whole-space and spherical entries referred to the earlier human-checkable proofs; the current [result index](RESULTS.md) also includes the new v0.5 spherical half-gap.

## Archived v0.3-draft

Version **0.3-draft** was prepared on 2 December 2026 (America/Chicago) and published at **23:54:14 that evening**, corresponding to `2026-12-03T05:54:14Z`. Zenodo records the publication date as **2026-12-03** and assigns [DOI 10.5281/zenodo.24770781](https://doi.org/10.5281/zenodo.24770781). The release tag identifies commit `c9c9e1f050f41d10ef787ac5c6f0c2bf7f5bbafb`.

The cumulative preparation was based on public main commit `d852ea8d7a94266a73bff382ca599c412dfba36d`, including Xiang's documentation edits. The preceding `v0.2-draft` release remains archived at [DOI 10.5281/zenodo.24739419](https://doi.org/10.5281/zenodo.24739419). Both releases belong to the version group [10.5281/zenodo.24739418](https://doi.org/10.5281/zenodo.24739418).

The Zenodo ZIP was downloaded and checked against its advertised MD5 and the GitHub tag. Its 165 file contents match the prepared cumulative snapshot exactly, and its internal checksums pass. The extra upload wrapper is absent. Source URLs, the published tag, archive identity, and the scope of this check are recorded in the `archived_v0_3_metadata.publication_record` field of `MANIFEST.json`.

The v0.3-draft base branch added publication metadata after that archived release. Only six root documentation/integrity files changed: `README.md`, `CITATION.cff`, `CHANGELOG.md`, `PROVENANCE.md`, `MANIFEST.json`, and `SHA256SUMS`. All research documents, coefficient data, programs, and verification evidence remain as archived. The refreshed root inventory covers this current tree; the version DOI continues to identify the preserved `v0.3-draft` tag.

## Existing bosonic analytic manuscript

The analytic manuscript was supplied as `Bosonic-Laughlin-gap-improved-1.tex`. The original source, before the disclosure cover was added, has SHA256:

```text
cb3aa9a68fc24b9252db077fa9863ef9e4419ee40a2fe8191a07e2a3433da622
```

The current source is `bosonic_v0/analytic/bosonic_laughlin_gap.tex`; the adjacent PDF is compiled from it. The disclosure revision adds a marked cover block only. Removing that block restores the original source bytes exactly. The original text, equations, references, and printed mathematical page numbering are retained. The [disclosure revision record](verification/disclosure_update.json) gives the original and current hashes, build results, and preservation checks. The original [manuscript build record](verification/manuscript_build.json) remains unchanged as historical evidence; its hashes identify the pre-disclosure edition.

The supplied source is a revised, expanded manuscript; it is not represented as the exact source of the earlier `Gap_of_gaps-13.pdf`. The older PDF and its missing-source notice from version 0.1 were removed from the analytic folder. The current folder contains one matching source/PDF pair and a build guide.

The manuscript's mathematical core is the analytic bosonic bound `0.0843823861...`, its spherical extension, and the all-flux completion. Numerical exploration suggested its scalar weights; the displayed factorization and finite coefficient data support direct analytic verification.

## New human-checkable fermionic planar proofs

The supplied `outputs.zip` contains `V1_two_field_proof.zip` and `V1_seven_field_proof.zip`. Their source identities are recorded in `MANIFEST.json`. The current archive preserves the complete contents of the two planar packages in `fermionic_v1/analytic/two_field/` and `fermionic_v1/analytic/seven_field/`, including the original PDF/LaTeX pairs, exact-check programs, historical transcripts, and internal checksum manifests.

The two-field proof gives `H_N^2 >= (8292073/774918144) H_N`, with coefficient greater than `1/94`; its supplement retains `D_N/14`. The seven-field proof gives `H_N^2 >= (20013628367827/995365404633600) H_N + (3/20) D_N`, with coefficient greater than `1/50`. Both use unit unordered-pair relative-one projectors and apply on the full antisymmetric planar Bargmann space, uniformly in particle number and total angular momentum. `D_N` counts ordered choices of disjoint unordered pairs.

The merged `Fermionic_V1_Human_Checkable_Proofs.tex/.pdf` is an AI-assisted research reading copy assembled from these sources. It collects their worksheets into appendices, gives distinct equation prefixes, and adds a reading guide and a source/review record. Mathematical formulas and certificate data are preserved. Two worksheet clarifications state the dimension-one basis and the substitution `x=-z/2` before the displayed coefficient formula. This reading copy is self-contained and does not depend on an external figure, bibliography database, or certificate file to compile.

The supplied two-field `AUDIT.md` records a historical independent Slater cross-check whose broader continuation-archive layout is not included here. Its old command paths are retained as provenance, not presented as current reproduction instructions. The selected two-field package includes the four short checks needed for its printed worksheet and refinements. The seven-field package includes its direct check and its two alternative-coordinate audits. Fresh runs and exact source hashes are in [verification/analytic/fermionic_v1_planar/](verification/analytic/fermionic_v1_planar/README.md).

The targeted AI-assisted review checked the argument's structure and normalization identities and replayed the finite arithmetic. It does not constitute formal proof-assistant certification or completed external peer review. This update makes no new spherical claim from these planar packages. Other fermionic results and exploratory checkpoints in the recovery archive are outside this curated addition.

## Compact rational fermionic plane-and-sphere manuscript

The additional source was supplied by Xiang Tang as `New_Fermionic_HandCheck(1).pdf`. Its 237,747 bytes are preserved unchanged under the stable repository name `fermionic_v1/compact_rational/Spectator_Estimates_Plane_and_Sphere.pdf`. Its SHA-256 is:

```text
e524329ba6347707adc67c59ad539c24d7e4729ac088081f45a583c3b4ff164b
```

The PDF reports two rational bounds with `H_N^2 >= gamma H_N + D_N/3`, on the full plane and, for every strictly smaller scalar coefficient, on sufficiently large spheres uniformly in the allowed particle number. The exact planar coefficients exceed `1/16` and `19/100`. It specifies finite positivity calculations with 33 and 135 pivots, with maximum matrix orders six and twelve.

This contribution has **partial review status** in this snapshot. The AI-assisted review examined the analytic organization, physical contact quotient, tail estimates, and uniform spherical transfer. Exact rational calculations reproduced both scalar budgets and the five special occupation-test margins. The full matrix reconstruction, pivot comparisons, and companion verifier were not replayed. The [review note](fermionic_v1/compact_rational/REVIEW.md) and [limited-check record](verification/compact_rational/fermionic_v1/README.md) state this scope.

The manuscript names `Fermionic-Laughlin-hand-bound.tex` and `verify_fermionic_hand_bound.py` as companion files. Neither was supplied for this update, and neither is reconstructed or represented as present. They are listed as pending original sources in `MANIFEST.json`. The new scalar check is a separately prepared, much more limited program, not a replacement for that verifier.

The PDF itself acknowledges ChatGPT assistance. Its inclusion does not establish a precise model/settings history for this particular draft. The prior confirmation of Astra 6.2 Ultra for Tang's work is retained in the project disclosure without extrapolating it to every later file.

The original two-field and seven-field packages and the merged reading copy remain unchanged and are retained for their much slimmer hand worksheets. The new contribution uses positivity on physical four-particle contact amplitudes; it does not establish an arbitrary-spectator fermionic `G_n(1,1)` inequality.

## Computational packages and background documents

The two computational packages retain their original contents and internal checksum manifests. The two reading memoranda now have disclosure covers; their original scientific text is retained, with the source-preservation relation recorded separately. Original input identities remain in `MANIFEST.json`; current file hashes appear in its file inventory.

- **bosonic_v0_two_tag_gap_rederivation.zip** supplies `bosonic_v0/computational/`. Its rational record is an equivalent serialization reconstructed from the printed tables in the two included input PDFs. Those PDFs, including `input/Gap_of_gaps-7.pdf`, remain necessary source material for the reconstruction. The historical `sharper.json` bytes and older outer ZIP filename were not recovered. Verification rebuilds the matrices without requiring original optimizer output or stored Gram factors.
- **fermionic_v1_compact_bound.zip** supplies `fermionic_v1/computational/`. This package contains both the ten-orbital `0.2003919...` and eleven-orbital `0.2416561...` witnesses. Discovery logs, diagnostics, and benchmarks retain their original dates and limitations.
- **Fermionic_V1_Two_Certificate_Memorandum.pdf/.tex** provide the common analytic framework and comparison of both fermionic witnesses. A disclosure cover was added to both the reading PDF and its source; the original body and printed pagination are retained. Older suggestions about manuscript organization are historical; the current collection includes both bosonic and fermionic human-checkable planar proofs.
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

Scientific source attribution is separate from acknowledgment of AI tools. The manuscript's OpenAI reference cites an external research paper; it is not the disclosure of ChatGPT use. The specific acknowledgment of Shen's occupation estimate is retained. Neither the earlier disclosure revision nor the present update asserts a source for every background passage or reconstructs the missing drafting history.

## Earlier disclosure revision and historical evidence

The version 0.2 disclosure revision added disclosure covers to four reading documents and updated their guides, root documentation, and metadata. It did not change any mathematical source text outside the marked cover blocks. The two computational packages, the previous audit notes, exact outputs, and original build and release-verification records remained unchanged. Those checks are recorded in `verification/disclosure_update.json`; they concern editorial preservation and PDF builds, not a new mathematical audit.

The historical PDFs inside the computational packages remain unchanged because they are imported evidence and, in the bosonic package, include inputs used in reconstructing the certificate. Their notices are provided in the parent [bosonic guide](bosonic_v0/README.md) and [fermionic guide](fermionic_v1/README.md), together with `AI_ASSISTANCE.md`.

## Archive documentation and scope

The root README, result index, change log, citation metadata, manifest, checksums, and verification wrapper organize the research materials for review and reproduction. The original computational package files are retained unchanged.

The standalone earlier `0.012` bosonic draft, the sequence of fermionic cusp/fusion and uniform-search checkpoints, Moore-Read searches, and separate half-gap explorations are outside the core snapshot. Historical inputs required by an included verifier and the level-eight comparison within the current manuscript remain included. This selection keeps the archive focused on the results in `RESULTS.md`.

The original version 0.2-draft package was prepared on 1 December 2026 before public archival publication. Its later DOI is `10.5281/zenodo.24739419`. The historical planned publication date is retained in the change log; the GitHub release and Zenodo record establish actual public availability. That DOI identifies the preceding release and is not assigned to the new version.

## Version 0.3 metadata and integrity

This cumulative update includes the earlier unapplied preparation: the two selected human-checkable fermionic planar packages and their merged reading copy, the refreshed result index and guides, and the dangling-possessive fixes in the bosonic guides. It additionally preserves the new compact rational plane-and-sphere PDF and adds its partial-review documentation and limited scalar checks. Xiang's collaborative attribution edits are preserved. The existing bosonic manuscript, including its introduction, and the two older computational source packages retain their exact bytes. Historical mathematical reviews, run logs, and disclosure/build records retain their dates and scope.

The earlier preparation compared the source trees against the upstream base and supplied planar packages and ran the short exact checks from packaged copies. Its record remains `verification/v0.3_update.json`, with detailed transcripts in `verification/analytic/fermionic_v1_planar/`. The cumulative revision preserves those records and source files, checks the new scalar budget, and records its current preservation checks in `verification/v0.3_cumulative_update.json`. It does not relabel prior computational runs as fresh runs. The file inventory and root checksums are regenerated after all content changes.

The v0.3-draft publication follow-up recorded that release’s DOI and dates on the branch after archiving. The current citation file includes v0.3-draft and v0.2-draft as previous references.

## Licensing

[LICENSE.md](LICENSE.md) specifies the division of scope: project software is under the MIT License, and original research documents and supporting data are under CC BY 4.0, including the current bosonic proof manuscript PDF and LaTeX source. Existing third-party terms are preserved. The root notices cover the imported project packages without changing their files or internal checksum manifests.

The standard license texts were obtained from the SPDX license-list-data repository: [MIT](https://raw.githubusercontent.com/spdx/license-list-data/main/text/MIT.txt) and [CC BY 4.0](https://raw.githubusercontent.com/spdx/license-list-data/main/text/CC-BY-4.0.txt). The MIT copyright placeholder was filled with the project authors and year; the remaining license text and the complete CC BY 4.0 text were retained unchanged. The official terms are also available from the [Open Source Initiative](https://opensource.org/license/mit) and [Creative Commons](https://creativecommons.org/licenses/by/4.0/legalcode.en).
