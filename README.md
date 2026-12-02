# Spectator methods for Laughlin spectral gaps
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24739419.svg)](https://doi.org/10.5281/zenodo.24739419)

**Alexander Seidel and Xiang Tang**  
Research snapshot **0.2-draft** · Manuscript in preparation

[GitHub repository](https://github.com/aseidelusa/laughlin-spectator-formalism)

This repository presents spectral-gap bounds for bosonic and fermionic Laughlin parent Hamiltonians, obtained using the **spectator formalism**. Its central result is an analytic proof of a uniform gap for the bosonic $V_0$ pseudopotential on the plane, together with a spherical extension. The proof is presented for direct human verification. Stronger bosonic and fermionic bounds, supported by exact computational certificates, are included as companion results.

The spectator formalism organizes contact constraints through tagged clusters and Gram operators on spaces of spectator amplitudes. It makes the distinction between the physical amplitudes, the larger auxiliary spaces, and their null modes explicit. The approach grew out of finite-particle analytic work begun in 2015; the present uniform-gap results combine its later development with AI-assisted analysis and, for the stronger computational bounds, semidefinite programming. The [provenance record](PROVENANCE.md) describes the history and sources of the included materials.

**Start with the [analytic bosonic proof manuscript](bosonic_v0/analytic/bosonic_laughlin_gap.pdf).** The planar proof uses explicit analytic inequalities and finite rational arithmetic; checking it does not require an SDP solver or a computer-assisted positivity certificate.

## Research status and AI assistance

This is a research snapshot of an ongoing project; the associated author-edited paper is in preparation. The collection includes substantial AI-assisted mathematical exploration and proof development, code development and verification, drafting, and literature synthesis.

**ChatGPT (OpenAI)** assisted in the collaboration with Alexander Seidel and Xiang Tang and in preparing and reviewing the research materials and archive. We supplied the AI-assisted bosonic proof developments and manuscript drafts using **Astra 6.2 Ultra**. The model used for the draft is recorded separately from the known ChatGPT collaboration. The spectator framework and initial finite-particle results originate in the authors' work beginning in 2015.

The authors are responsible for the research claims, attribution, and presentation. **Human-checkable** describes the form of an argument and what is needed to verify it; it does not imply discovery without AI or completion of independent human review. The accompanying records describe the AI-assisted mathematical reviews and exact computational checks performed. They do not claim formal proof-assistant certification or completed external peer review.

See [AI_ASSISTANCE.md](AI_ASSISTANCE.md) for the division of roles and known limits of the provenance record. The four principal reading documents carry their own disclosure covers. The original computational packages and their historical inputs retain their exact bytes; their [bosonic](bosonic_v0/README.md) and [fermionic](fermionic_v1/README.md) reading guides provide the corresponding notices.

## Main results

The normalization is one unit per unordered-pair pseudopotential projector. The gap denotes the bottom of the positive spectrum, above the full zero-mode space when zero modes are present.

| Result | Lower bound | Scope and supporting argument |
| --- | --- | --- |
| Bosonic $V_0$: analytic proof | $\gamma=86493971/1025024000=0.0843823861\ldots>1/12$ | Full plane, uniformly in particle number and angular momentum; the same constant in the spherical thermodynamic lower limit |
| Bosonic $V_0$: computational certificate | $0.273929630203939\ldots$ | Physical planar Hamiltonian; analytic reduction and exact certificate |
| Fermionic $V_1$: smaller certificate | $0.20039190873632073\ldots>1/5$ | Full plane; ten active orbitals and eight tag levels |
| Fermionic $V_1$: stronger bound | $0.24165618931389482\ldots>6/25$ | Full plane; eleven active orbitals and nine tag levels |

All planar bounds hold for every particle number $N\geq2$ and all angular momentum sectors. The spherical analytic argument also supplies explicit large-flux estimates and a common positive lower bound for every flux and every $N\geq2$. The [result index](RESULTS.md) gives the precise statements, exact constants, spherical qualifications, and supporting files.

A separate [whole-space note](spectator_formalism/whole_space_corollary/whole_space_corollary.pdf) proves

$$
G_n(1,1)\geq\frac{5107382493579}{81614303899520}I>\frac{1}{16}I
$$

on the entire symmetric planar spectator space, uniformly in $n$. Here $G_n(1,1)$ is the completed operator defined in that note. This is an additional deduction from the analytic construction.

## Reading guide

1. **Analytic bosonic proof:** [proof manuscript PDF](bosonic_v0/analytic/bosonic_laughlin_gap.pdf), [matching LaTeX source](bosonic_v0/analytic/bosonic_laughlin_gap.tex), and [reading and build guide](bosonic_v0/analytic/README.md). This is the main mathematical account of the planar and spherical results.
2. **Whole-space spectator bound:** [companion note](spectator_formalism/whole_space_corollary/whole_space_corollary.pdf), [source](spectator_formalism/whole_space_corollary/whole_space_corollary.tex), and [guide](spectator_formalism/whole_space_corollary/README.md).
3. **Stronger bosonic bound:** [report](bosonic_v0/computational/bosonic_v0_two_tag_gap_rederivation.pdf) and [computational package guide](bosonic_v0/computational/README.md).
4. **Fermionic bounds:** [two-certificate overview](fermionic_v1/overview/Fermionic_V1_Two_Certificate_Memorandum.pdf), [source report](fermionic_v1/computational/fermionic_v1_compact_bound_report.pdf), and [computational package guide](fermionic_v1/computational/README.md).
5. **Background on the formalism:** [expanded memorandum](spectator_formalism/background/Laughlin_Gap_Memorandum_Expanded.pdf). This earlier working document provides context; [RESULTS.md](RESULTS.md) records the current status of the results in this snapshot.

## Reproduce the computational certificates

From the repository root, run:

```sh
python3 scripts/verify_all.py
```

The wrapper checks the original package checksums and runs all three certificates in temporary working copies. Individual checks can be selected with:

```sh
python3 scripts/verify_all.py boson
python3 scripts/verify_all.py fermion10
python3 scripts/verify_all.py fermion11
```

Use Python 3.10 or newer. The fermionic checks otherwise use only Python's standard library. The bosonic check additionally requires NumPy, SciPy, Poppler's `pdftotext`, and a C11 compiler supporting signed `__int128`; set `CC` to select another compiler. Once these dependencies are installed, certificate verification requires neither an SDP optimizer nor network access.

The [verification guide](verification/README.md) links the successful certificate checks, exact outputs, and environment information. The analytic reductions and tail estimates establish uniformity in particle number and angular momentum. The archive also includes AI-assisted mathematical review records and supplementary exact arithmetic checks, including a [dedicated spherical review](verification/analytic/bosonic_sphere/bosonic_spherical_audit.txt). Their scope is described in [PROVENANCE.md](PROVENANCE.md).

## Citation and versions

Please cite the specific archived release used in your work. Author and version metadata are provided in [CITATION.cff](CITATION.cff). The associated manuscript is in preparation; its citation will be added when available.

This is the release edition for **`v0.2-draft`**, dated **1 December 2026**. The version-specific Zenodo DOI will be added after archival publication. Subsequent releases will record later developments, while earlier releases preserve the materials supporting the results at that stage. The word “draft” describes the research documents' maturity; the associated manuscript remains in preparation.

## Licensing

- **Project software and verification scripts:** [MIT License](LICENSE-MIT).
- **Original research documents and supporting data:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE-CC-BY-4.0), including the current bosonic proof manuscript PDF and LaTeX source, notes, numerical certificate records, and verification outputs.

[LICENSE.md](LICENSE.md) defines the scope of each license and the treatment of separately licensed material. Existing third-party notices and terms remain in force. Citation metadata are provided in [CITATION.cff](CITATION.cff).

## Provenance and archive integrity

The two computational source packages are preserved with their internal checksum manifests. Their original reports, discovery records, and historical inputs are documented in [PROVENANCE.md](PROVENANCE.md). The current analytic manuscript is the matching PDF and LaTeX pair linked above. Its new disclosure cover preserves the original mathematical text and printed page numbering. The [disclosure revision record](verification/disclosure_update.json) connects the original audited sources to the current editions.

See [CHANGELOG.md](CHANGELOG.md) for version changes, [MANIFEST.json](MANIFEST.json) for the file inventory and source identities, and [SHA256SUMS](SHA256SUMS) for the snapshot checksums.

To check the files against the accompanying checksum manifest, run from the repository root:

```sh
# Linux
sha256sum --check SHA256SUMS

# macOS
shasum -a 256 --check SHA256SUMS
```

Checksums describe the particular snapshot they accompany and are refreshed when a new snapshot is prepared.
