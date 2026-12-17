# AI assistance and research provenance

## Independent fermionic cylinder proof: v0.7 preparation

The zero-mode research was directed by Alexander Seidel through a Codex investigation. Its starting direction came from a Moore–Read handoff explicitly building on Xiang Tang's particle-loss argument and the authors' spectator framework. The first cylinder run established a sufficient insertion criterion and a physical finite-center inverse obstruction. The continuation developed a different proof mechanism within that program: inward pair flow, exact row transport from cubic coincidence zeros, conjugation estimates, and angles between transported constraint spaces. It proves coercivity directly for all physical states and does not assume a Moore–Read gap theorem.

ChatGPT (OpenAI) assisted substantially with this proof development, its exact-check program, drafting, subsequent mathematical review, and the archive integration. The supplied continuation log records one worker for that research run; later AI-assisted reviews are separate. The present update adds the explicit `b=3/4` coverage corollary, rechecks its parameter and normalization comparisons, and preserves the supplied proof and logs unchanged. No precise source model/settings are inferred from the filenames or informal model names.

The new argument is presented for direct human checking. Its optional rational checks corroborate finite algebra and signs; the written proof establishes the uniform estimates. The `1/100` fermionic cylinder constant still uses the earlier computational certificates. “Independent” here means independent of those finite matrix gap certificates, not independent discovery by human reviewers or completed external peer review. See the [package guide](fermionic_v1/cylinder_zero_mode/README.md) and [verification record](verification/cylinder_zero_mode/README.md).

## Earlier cylinder update: v0.6-draft

The bosonic and fermionic cylinder packages record AI-assisted mathematical research: adapting the spectator construction to the full infinite orbital lattice, developing sampled oscillator and lattice comparisons, proving tail estimates, finding and checking finite certificates, and drafting the proofs and research logs. The later fermionic reduction records a further search for a shorter manual treatment of the intermediate interval, with successful alternative computer-assisted comparisons and signed obstructions to particular proposed simplifications. The supplied sources do not establish a precise model-and-settings attribution for every step.

ChatGPT (OpenAI), including the Codex archive workflow, assisted in reading and comparing the supplied materials, preserving their contents, running selected exact checks, integrating their verification commands, and preparing the repository guides and metadata. Fresh replays are recorded separately in [verification/cylinder/](verification/cylinder/README.md). The original proofs, programs, coefficient data, README/report files, journals, and supplied transcripts are preserved.

The bosonic cylinder argument prints all required arithmetic and is presented for direct human verification; its exact checker is optional. The all-circumference fermionic proof and both later intermediate-interval replacements remain computer-assisted. The reduction's weaker $10^{-4}$ fallback does not supersede the original $1/100$ result. Its negative tests concern stated proof methods and do not establish a general obstruction to a hand proof.

The fresh runs verify the specified finite arithmetic. They do not replace the written analytic reductions and infinite-tail estimates, and this update does not claim a new complete proof audit, completed independent human review, or proof-assistant certification. The authors retain responsibility for the mathematical claims and their presentation.

After publication, ChatGPT assisted in checking the GitHub and Zenodo publication records and archive integrity, recording the assigned DOI and dates, and updating the root documentation and inventory. This metadata follow-up preserves the release-preparation replays and does not add a new mathematical check or proof review.

## Spherical bosonic physical half-gap update

The supplied `spherical-transfer.zip` records an AI-assisted research investigation directed toward transferring the authors' frozen planar witnesses to the sphere. The package includes its written proof, exact arithmetic programs, original replay, and timestamped research journal. It develops conditional spherical heat bounds, angular-channel estimates, and finite-flux certification using the existing v0.4-draft integer factors. The precise model and settings used to generate this package are not identified in the supplied files.

ChatGPT (OpenAI) assisted in the present mathematical review, independent arithmetic checks, comparison with the released witnesses, verification-wrapper integration, and preparation of the repository update. The original proof, programs, data, and journal are preserved unchanged. The new review and replay records identify their actual scope. These are AI-assisted mathematical review and exact computational checks; they are not a claim of completed independent human review or proof-assistant certification. See the [spherical package guide](bosonic_v0/spherical_half_gap/README.md) and [review record](verification/bosonic_v0_spherical_half_gap_review.md).

## Planar bosonic physical half-gap update

The referenced ChatGPT manuscript collaboration discussed the supplied half-gap proof and the distinction between the range of the extraction map and its closure. For this draft, Codex (OpenAI) inspected the supplied archive, curated the physical proof and frozen inputs, edited the range argument and release documentation, and reran the included exact finite comparisons and scalar checks. The source archive establishes the provenance of the selected files. The available record does not identify the model used for each original witness or derivation. The replay is computational evidence for the finite arithmetic in the written proof.

This repository is a research snapshot assembled and curated by Alexander Seidel and Xiang Tang. It records an ongoing, human-directed research project with substantial AI assistance in mathematical exploration, proof development, programming, checking, and writing. Its documents represent the current state of that work. The associated joint paper remains in preparation.

This statement identifies the roles that can be established from the available record. It does not reconstruct a complete prompt history or assign every argument, sentence, or line of code to a particular person or model. [RESULTS.md](RESULTS.md) gives the mathematical statements and their scope; [PROVENANCE.md](PROVENANCE.md) identifies the source materials and their relationships.

## Human contributions and the earlier framework

The spectator formalism and the initial finite-particle analytic results originated in Seidel and Tang's work beginning in 2015, according to the authors' account. This framework supplies the tagged-cluster formulation, the distinction between physical and auxiliary amplitudes, and the use of Gram operators and null modes to study spectral gaps.

The authors selected the research questions, supplied this earlier framework and physical context, directed the subsequent investigations, and decided which results and materials to include in the archive. The later uniform-gap developments involved substantial AI assistance. The 2015 date refers to the earlier framework and finite-particle results; it is not a claim that the uniform-gap results now included here were established then.

The authors remain responsible for the claims, citations, and presentation of the work. This responsibility does not mean that every included argument has already received a complete independent human review. The review records describe the checks actually performed.

## Tools and roles

**ChatGPT (OpenAI)** was used extensively in the Seidel-side collaboration. Its contributions included exploring mathematical formulations and candidate inequalities, developing and revising proof arguments, preparing and examining verification code, carrying out computational checks, reviewing proofs, discussing the literature, drafting and editing research documents, and organizing the archive. These roles extend beyond language correction.

Xiang Tang also supplied AI-assisted bosonic proof developments and manuscript drafts using **Astra 6.2 Ultra**, as confirmed by Alexander Seidel. This records the model used for Tang's work without assigning every argument or passage to a particular model.

Exact deployed model identifiers and settings are not consistently established across the rest of the included research history. This snapshot names ChatGPT where its use is known and records Astra 6.2 Ultra for Tang's work using the designation supplied by the authors. It does not infer additional model versions or settings from prose style or filenames.

## Component map

| Material | Role of AI assistance and supporting record |
| --- | --- |
| [Independent fermionic cylinder proof](fermionic_v1/cylinder_zero_mode/README.md) | AI-assisted zero-mode/transport proof development, finite exact checks, bounded mathematical review, and the separate all-circumference coverage corollary. Motivated by the Moore–Read handoff and Tang’s particle-loss argument; final proof mechanism and verification scope are identified separately. |
| [Bosonic infinite-cylinder proof](bosonic_v0/cylinder/README.md) | AI-assisted proof development, Gaussian and oscillator estimates, finite scalar arithmetic, and drafting. The supplied source/PDF and all arithmetic are preserved; the present update adds a reading guide and an optional exact replay. |
| [Fermionic infinite-cylinder proof](fermionic_v1/cylinder/README.md) | AI-assisted derivation, certificate development, exact verification code, supplementary investigations, and writing. The all-circumference result is computer-assisted; the present update preserves the full supplied package and records selected fresh replays. |
| [Fermionic cylinder reduction](fermionic_v1/cylinder_hand_reduction/ARCHIVE_GUIDE.md) | A further AI-assisted search for a shorter manual comparison. Two affirmative reductions remain computer-assisted, and the negative results are scoped to specified methods. Original sources, data, baseline material, logs, and README are preserved. |
| [Bosonic analytic proof manuscript](bosonic_v0/analytic/README.md) | Includes Tang-supplied AI-assisted proof development and drafting, followed by the mathematical reviews and archive preparation recorded here. The PDF and LaTeX source are provided together. Tang's model is recorded as Astra 6.2 Ultra. |
| [Whole-space spectator note](spectator_formalism/whole_space_corollary/README.md) | An additional derivation developed and reviewed in the ChatGPT collaboration, using the planar bosonic construction and the tagged-pair Gram identity. It includes the operator argument and finite scalar data. |
| [Bosonic computational package](bosonic_v0/computational/README.md) | AI-assisted rederivation and verification of a stronger planar bound. The certificate record was reconstructed from the included historical tables; the provenance document explains the relationship to the original research materials. |
| [Planar bosonic physical half-gap](bosonic_v0/physical_half_gap/README.md) | AI-assisted development and verification of the two frozen planar witnesses, followed by curation of the physical proof and exact replays. The existing v0.4 provenance is retained. |
| [Spherical bosonic physical half-gap](bosonic_v0/spherical_half_gap/README.md) | AI-assisted spherical transfer, analytic error estimates, verification-code development, and drafting. The supplied package is preserved unchanged; the present update adds mathematical review, source comparison, an integrated exact replay, and documentation. Its precise source model/settings are not recorded. |
| [Fermionic human-checkable planar proofs](fermionic_v1/analytic/README.md) | AI-assisted proof development, recovery, finite arithmetic checking, mathematical review, and preparation of the merged reading copy. Two original proof packages are preserved. ChatGPT assisted in reviewing and assembling this edition; the exact model/settings for every earlier step are not reconstructed. |
| [Compact rational fermionic progress](fermionic_v1/compact_rational/README.md) | Tang-supplied manuscript whose reproduction section acknowledges ChatGPT assistance with mathematics, verification code, and writing. The PDF is preserved as supplied. The present archive adds AI-assisted structural review and limited exact scalar checks; the full companion verifier was not supplied or replayed. A model/settings attribution for this particular draft is not inferred. |
| [Fermionic computational package](fermionic_v1/computational/README.md) and [overview](fermionic_v1/overview/Fermionic_V1_Two_Certificate_Memorandum.pdf) | Results of AI-assisted analytical and computational work, including certificate development and mathematical exposition. The archive preserves the two supplied witnesses and their exact verification procedures. |
| [Verification records](verification/README.md) | AI-assisted mathematical reviews and separately recorded computational checks. Each record has a defined scope; the records do not constitute a claim of external peer review. |
| [Background memorandum](spectator_formalism/background/README.md) and root documentation | AI-assisted synthesis, drafting, editing, and organization of the research history and results. Earlier working documents retain their historical context; the current result index governs the scope of this snapshot. |

This map describes the contributions at the component level. It is not a claim that a single tool produced every part of a component or that all exploratory work is included in the archive.

## Writing, literature, and attribution

The collection includes AI-assisted drafting and literature synthesis as well as mathematical work. The introductions and explanatory material should be read as research drafts at their current stage of author review. Polished presentation does not establish human-only composition or completion of a citation-by-citation review.

Scientific citations and tool acknowledgments serve different purposes. A reference to OpenAI's Laughlin-gap preprint credits that external research; it does not by itself acknowledge the use of ChatGPT in this project. This document supplies that tool acknowledgment. Similarly, references to Scheer and Khalaf, Gao, Shen, and the earlier physics literature identify scientific sources and context.

The available drafting record does not establish the source of every expository choice or whether a particular background paragraph was informed by another introduction. This snapshot makes no blanket claim that its exposition was composed without influence from existing literature. Specific mathematical relationships should remain attributed where they are used, including the bosonic manuscript's acknowledgment of the coherent-orbital occupation estimate appearing in Shen's candidate proof.

## Meaning of the verification statements

**Human-checkable** describes the form of the final analytic argument: its stated inequalities, identities, and finite arithmetic are presented for direct mathematical inspection. It does not mean that the argument was discovered without AI or that an independent human has already checked every step.

Both the bosonic cylinder argument and the new fermionic zero-mode transport argument have this intended hand-checkable form. The stronger all-circumference fermionic constant `1/100` and the earlier reduction package retain their computational dependencies. Those earlier worksheets and scoped obstructions are preserved as historical research; they do not describe the status of the new independent analytic proof.

The new compact rational fermionic manuscript is labeled partial review, not as another completed slim hand worksheet. Its printed inputs specify a larger finite calculation; the scalar check included here does not verify the matrix certificate.

The mathematical audit notes are AI-assisted reviews. Exact computational verification refers to the particular arithmetic certificates and implementations identified in the records. The analytic reductions and estimates establish the stated uniform ranges; finite numerical examples or successful program execution alone do not establish those mathematical reductions.

This snapshot does not claim formal proof-assistant certification of the analytic manuscript or completed independent external human review. The [verification guide](verification/README.md), [fermionic planar checks](verification/analytic/fermionic_v1_planar/README.md), [spherical review guide](verification/analytic/bosonic_sphere/README.md), and [whole-space audit guide](verification/analytic/whole_space/README.md) describe the evidence available for each component. Future revisions should record substantive corrections, additional reviews, and any newly confirmed provenance information.
