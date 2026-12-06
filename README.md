# Spectator methods for Laughlin spectral gaps
**Archived release (`v0.3-draft`):** [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24770781.svg)](https://doi.org/10.5281/zenodo.24770781)

**Alexander Seidel and Xiang Tang**  
Prepared snapshot **0.4-draft** · 5 December 2026 (America/Chicago) · Manuscript in preparation

[GitHub repository](https://github.com/aseidelusa/laughlin-spectator-formalism)

This repository presents spectral-gap bounds for bosonic and fermionic Laughlin parent Hamiltonians, obtained using the **spectator formalism**. Its central results are uniform planar gap proofs for both the bosonic $V_0$ and fermionic $V_1$ pseudopotentials, presented for direct human verification. The bosonic proof also has a spherical extension. Stronger bosonic and fermionic bounds, supported by exact computational certificates, are included as companion results. A newer compact rational fermionic manuscript adds plane-and-sphere progress, with its partial review status recorded separately.

The spectator formalism, including its oscillator formulation, organizes contact constraints through tagged clusters and Gram operators on spaces of spectator amplitudes. It makes the distinction between the physical amplitudes, the larger auxiliary spaces, and their null modes explicit. The approach grew out of finite-particle analytic work begun in 2015; the present uniform-gap results combine its later development with AI-assisted analysis and, for the stronger computational bounds, semidefinite programming. The [provenance record](PROVENANCE.md) describes the history and sources of the included materials.

**Start with the [analytic bosonic proof manuscript](bosonic_v0/analytic/bosonic_laughlin_gap.pdf) and the [fermionic reading copy](fermionic_v1/analytic/Fermionic_V1_Human_Checkable_Proofs.pdf).** The new fermionic reading copy includes an overview, two complete planar arguments, and their finite arithmetic worksheets. All definitions and arithmetic inputs for these arguments are printed in the documents; direct verification requires no SDP solver or unprinted certificate. Optional exact-check programs are supplied.

## Research status and AI assistance

This is a research snapshot of an ongoing project; the associated author-edited paper is in preparation. The collection includes substantial AI-assisted mathematical exploration and proof development, code development and verification, drafting, and literature synthesis.

**ChatGPT (OpenAI)** assisted in the collaboration with Alexander Seidel and Xiang Tang and in preparing and reviewing the research materials and archive. We supplied the AI-assisted bosonic proof developments and manuscript drafts using **Astra 6.2 Ultra**. The model used for the draft is recorded separately from the known ChatGPT collaboration. The spectator framework and initial finite-particle results originate in the authors' work beginning in 2015.

The authors are responsible for the research claims, attribution, and presentation. **Human-checkable** describes the form of an argument and what is needed to verify it; it does not imply discovery without AI or completion of independent human review. The accompanying records describe the AI-assisted mathematical reviews and exact computational checks performed. They do not claim formal proof-assistant certification or completed external peer review.

See [AI_ASSISTANCE.md](AI_ASSISTANCE.md) for the division of roles and known limits of the provenance record. The four earlier reading documents retain their disclosure covers. The new fermionic reading copy carries its own status and provenance statement. The original computational packages and their historical inputs retain their exact bytes; their [bosonic](bosonic_v0/README.md) and [fermionic](fermionic_v1/README.md) reading guides provide the corresponding notices.

## Main results

The new [planar bosonic physical half-gap proof](bosonic_v0/physical_half_gap/README.md) gives $H_{N,L}^2\succeq d H_{N,L}$ with $d=0.534751907789950963953\ldots>1/2$ for every $N\ge2$ and every planar angular momentum, including center-of-mass descendants. The single-witness proof already gives $0.534341161156462585\ldots$. The result concerns the physical extraction range. The whole-space spectator and spherical bounds retain the scopes listed below.

The normalization is one unit per unordered-pair pseudopotential projector. The gap denotes the bottom of the positive spectrum, above the full zero-mode space when zero modes are present.

| Result | Lower bound | Scope and supporting argument |
| --- | --- | --- |
| Bosonic $V_0$: analytic proof | $\gamma=86493971/1025024000=0.0843823861\ldots>1/12$ | Full plane, uniformly in particle number and angular momentum; the same constant in the spherical thermodynamic lower limit |
| Fermionic $V_1$: two-field human-checkable proof | $8292073/774918144=0.0107005792\ldots>1/94$ | Full plane; 32 entry enclosures, 18 row comparisons, and one terminal Cauchy–Schwarz comparison |
| Fermionic $V_1$: seven-field human-checkable proof | $20013628367827/995365404633600=0.0201068153\ldots>1/50$ | Full plane; 47 entry enclosures and 23 row comparisons; retains $3D_N/20$ |
| Bosonic $V_0$: physical half-gap | $0.534751907789950963953\ldots$ | Full physical plane, two exact Gram comparisons and rational crossing |
| Bosonic $V_0$: physical single-witness bound | $0.534341161156462585\ldots$ | Full physical plane, one exact Gram comparison |
| Bosonic $V_0$: earlier computational certificate | $0.273929630203939\ldots$ | Physical planar Hamiltonian; analytic reduction and exact certificate |
| Fermionic $V_1$: smaller certificate | $0.20039190873632073\ldots>1/5$ | Full plane; ten active orbitals and eight tag levels |
| Fermionic $V_1$: stronger bound | $0.24165618931389482\ldots>6/25$ | Full plane; eleven active orbitals and nine tag levels |

All planar bounds hold for every particle number $N\geq2$ and all angular momentum sectors. The bosonic spherical analytic argument also supplies explicit large-flux estimates and a common positive lower bound for every flux and every $N\geq2$. The [result index](RESULTS.md) gives the precise statements, exact constants, spherical qualifications, and supporting files.

A separate [whole-space note](spectator_formalism/whole_space_corollary/whole_space_corollary.pdf) proves

$$
G_n(1,1)\geq\frac{5107382493579}{81614303899520}I>\frac{1}{16}I
$$

on the entire symmetric planar spectator space, uniformly in $n$. Here $G_n(1,1)$ is the completed operator defined in that note. This is an additional deduction from the analytic construction.

## New compact rational fermionic manuscript — partial review

The [plane-and-sphere manuscript](fermionic_v1/compact_rational/Spectator_Estimates_Plane_and_Sphere.pdf) reports two further inequalities `H_N^2 >= gamma H_N + D_N/3`, with planar coefficients `0.062513088306253... > 1/16` and `0.190910872875985... > 19/100`. It also gives a transfer of every strictly smaller coefficient to sufficiently large spheres, uniformly in the allowed particle number, without an explicit flux threshold.

**These new results have partial review status in this snapshot.** Both scalar budgets and five special tail margins have been checked exactly. The full matrix certificate has not been replayed: the PDF's companion LaTeX source and verifier were not supplied. The short and extended worksheets specify 33 and 135 rational pivot checks, with matrices of order at most six and twelve. The [reading guide](fermionic_v1/compact_rational/README.md), [bounded review](fermionic_v1/compact_rational/REVIEW.md), and [limited-check record](verification/compact_rational/fermionic_v1/README.md) give the precise scope.

The original two-field and seven-field proofs remain the recommended starting point for direct hand verification. Their smaller arithmetic worksheets, source/PDF pairs, and exact-check programs are retained unchanged. The stronger new manuscript is an additional research contribution; its larger pivot calculation is not classified here as an equally slim hand worksheet.

## Reading guide

1. **Analytic bosonic proof:** [proof manuscript PDF](bosonic_v0/analytic/bosonic_laughlin_gap.pdf), [matching LaTeX source](bosonic_v0/analytic/bosonic_laughlin_gap.tex), and [reading and build guide](bosonic_v0/analytic/README.md). This gives the planar and spherical bosonic results.
2. **Human-checkable fermionic planar proofs:** [merged reading copy](fermionic_v1/analytic/Fermionic_V1_Human_Checkable_Proofs.pdf), [self-contained LaTeX source](fermionic_v1/analytic/Fermionic_V1_Human_Checkable_Proofs.tex), and [package guide](fermionic_v1/analytic/README.md). Start with Section 1 and Appendix A; Section 2 and Appendix B give the stronger construction.
3. **New compact rational fermionic progress:** [plane-and-sphere PDF](fermionic_v1/compact_rational/Spectator_Estimates_Plane_and_Sphere.pdf), [reading guide](fermionic_v1/compact_rational/README.md), and [review scope](fermionic_v1/compact_rational/REVIEW.md). The stronger coefficients are accompanied by larger finite arithmetic; full certificate replay is pending.
4. **Whole-space spectator bound:** [companion note](spectator_formalism/whole_space_corollary/whole_space_corollary.pdf), [source](spectator_formalism/whole_space_corollary/whole_space_corollary.tex), and [guide](spectator_formalism/whole_space_corollary/README.md).
5. **Stronger bosonic bound:** [report](bosonic_v0/computational/bosonic_v0_two_tag_gap_rederivation.pdf) and [computational package guide](bosonic_v0/computational/README.md).
6. **Stronger fermionic bounds:** [two-certificate overview](fermionic_v1/overview/Fermionic_V1_Two_Certificate_Memorandum.pdf), [source report](fermionic_v1/computational/fermionic_v1_compact_bound_report.pdf), and [computational package guide](fermionic_v1/computational/README.md).
7. **Background on the formalism:** [expanded memorandum](spectator_formalism/background/Laughlin_Gap_Memorandum_Expanded.pdf). This earlier working document provides context; [RESULTS.md](RESULTS.md) records the current status of the results in this snapshot.

## Reproduce the finite arithmetic and computational certificates

From the repository root, run:

```sh
python3 scripts/verify_all.py
```

The wrapper verifies package checksums and runs the seven short fermionic planar checks, the three historical computational certificates, and the new bosonic physical half-gap replay in temporary working copies. Select just the new planar checks, or an individual computational certificate, with:

```sh
python3 scripts/verify_all.py fermion_planar
python3 scripts/verify_all.py boson
python3 scripts/verify_all.py fermion10
python3 scripts/verify_all.py fermion11
```

Use Python 3.10 or newer for the wrapper. Both new planar packages and the older fermionic computational checks otherwise use only Python's standard library. The individual new packages can also be selected as `fermion_two_field` and `fermion_seven_field`. The half-gap target uses only the Python standard library. The historical `boson` target additionally requires NumPy, SciPy, Poppler's `pdftotext`, and a C11 compiler supporting signed `__int128`; set `CC` to select another compiler. Once these dependencies are installed, certificate verification requires neither an SDP optimizer nor network access.

The new compact rational manuscript is excluded from the completed-certificate targets above. Its separate [scalar check](verification/compact_rational/fermionic_v1/README.md) verifies only the displayed scalar budgets and five tail margins.

The [verification guide](verification/README.md) links the successful checks, exact outputs, and environment information. The [new planar verification record](verification/analytic/fermionic_v1_planar/README.md) separates fresh finite arithmetic checks from the supplied historical audit notes. The analytic reductions and tail estimates establish uniformity in particle number and angular momentum. The archive also includes AI-assisted mathematical review records and supplementary exact arithmetic checks, including a [dedicated spherical review](verification/analytic/bosonic_sphere/bosonic_spherical_audit.txt). Their scope is described in [PROVENANCE.md](PROVENANCE.md).

## Citation and versions

Please cite the specific archived release used in your work. Author and version metadata are provided in [CITATION.cff](CITATION.cff). The associated manuscript is in preparation; its citation will be added when available.

The published release is **`v0.3-draft`**, archived at [DOI 10.5281/zenodo.24770781](https://doi.org/10.5281/zenodo.24770781). It was published on GitHub at **23:54 on 2 December 2026 (America/Chicago)**. Zenodo records the publication date as **3 December 2026**, which is the archived release date recorded in `CITATION.cff`.

The version DOI identifies [tag `v0.3-draft`](https://github.com/aseidelusa/laughlin-spectator-formalism/tree/v0.3-draft), at commit `c9c9e1f050f41d10ef787ac5c6f0c2bf7f5bbafb`. The [all-versions DOI](https://doi.org/10.5281/zenodo.24739418) groups the project's archived versions; cite the version-specific DOI when referring to these exact research materials. The preceding `v0.2-draft` release remains available at [DOI 10.5281/zenodo.24739419](https://doi.org/10.5281/zenodo.24739419).

The base of this draft includes a publication-metadata follow-up made after archiving. It records the assigned DOI and dates and refreshes the current inventory and checksums. That follow-up preserved the archived research files and verification evidence. The v0.4-draft adds the planar half-gap package. The published tag is retained; this follow-up does not constitute another research release. The word “draft” describes the research documents' maturity; the associated manuscript remains in preparation.

## Licensing

- **Project software and verification scripts:** [MIT License](LICENSE-MIT).
- **Original research documents and supporting data:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE-CC-BY-4.0), including the current bosonic proof manuscript PDF and LaTeX source, notes, numerical certificate records, and verification outputs.

[LICENSE.md](LICENSE.md) defines the scope of each license and the treatment of separately licensed material. Existing third-party notices and terms remain in force. Citation metadata are provided in [CITATION.cff](CITATION.cff).

## Provenance and archive integrity

The two computational source packages and the two newly included fermionic planar packages are preserved with their internal checksum manifests. Their original reports, discovery records, and historical inputs are documented in [PROVENANCE.md](PROVENANCE.md). The existing bosonic manuscript and its introduction are unchanged in this update. The fermionic reading copy collects the two planar proofs with their worksheets and preserves their mathematical formulas and certificate data. The historical [disclosure revision record](verification/disclosure_update.json) remains evidence for the earlier covered documents; [the earlier v0.3 preparation record](verification/v0.3_update.json) records the first planar addition. The [cumulative update record](verification/v0.3_cumulative_update.json) records preservation of that work and the new PDF, documentation, and limited checks.

See [CHANGELOG.md](CHANGELOG.md) for version changes, [MANIFEST.json](MANIFEST.json) for the file inventory and source identities, and [SHA256SUMS](SHA256SUMS) for the snapshot checksums.

To check the files against the accompanying checksum manifest, run from the repository root:

```sh
# Linux
sha256sum --check SHA256SUMS

# macOS
shasum -a 256 --check SHA256SUMS
```

Checksums describe the particular snapshot they accompany and are refreshed when a new snapshot is prepared.

After editing repository files, refresh the inventory and checksums with
`python3 scripts/refresh_inventory.py`. Use `python3 scripts/refresh_inventory.py --check`
to check consistency without changing files. This helper leaves release dates,
DOIs, and original package checksum manifests unchanged.
