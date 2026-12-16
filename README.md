# Spectator methods for Laughlin spectral gaps

**Latest archived release (`v0.5-draft`):** [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25131865.svg)](https://doi.org/10.5281/zenodo.25131865)

**Alexander Seidel and Xiang Tang**  
Working tree: **v0.6-draft cylinder update, unpublished** · Latest archived snapshot: **v0.5-draft**, 12 December 2026 · Manuscript in preparation

[GitHub repository](https://github.com/aseidelusa/laughlin-spectator-formalism)

This repository presents spectral-gap bounds for bosonic and fermionic Laughlin parent Hamiltonians, obtained using the **spectator formalism**. It includes uniform planar proofs for both the bosonic $V_0$ and fermionic $V_1$ pseudopotentials, presented for direct human verification, and a spherical extension of the bosonic argument. Stronger bounds use exact computational certificates. The pending cylinder update adds bounds for the full interactions on the infinite orbital lattice at every circumference and every finite particle number: a hand-checkable bosonic proof and a computer-assisted fermionic proof. A later fermionic reduction is included as supplementary work toward a shorter manual argument.

The latest archived release, v0.5-draft, extends the certified bosonic planar coefficient $0.53475190778995\ldots$ to every sphere with flux $Q\ge10^8$ and proves a bound above $1/2$ already for $Q\ge10^4$, uniformly in particle number. A compact rational fermionic manuscript records additional plane-and-sphere progress, with its partial review status stated separately. **The cylinder additions have no assigned release DOI yet; the DOI above identifies the preceding snapshot.**

The spectator formalism, including its oscillator formulation, organizes contact constraints through tagged clusters and Gram operators on auxiliary spaces. It makes the distinction between physically extracted states, the larger auxiliary spaces, and their null modes explicit. The approach grew out of finite-particle analytic work begun in 2015; the present uniform-gap results combine its later development with AI-assisted analysis and, for the stronger computational bounds, semidefinite programming. The [provenance record](PROVENANCE.md) describes the history and sources of the included materials.

**Start with the [analytic bosonic proof manuscript](bosonic_v0/analytic/bosonic_laughlin_gap.pdf) and the [fermionic reading copy](fermionic_v1/analytic/Fermionic_V1_Human_Checkable_Proofs.pdf).** The new fermionic reading copy includes an overview, two complete planar arguments, and their finite arithmetic worksheets. All definitions and arithmetic inputs for these arguments are printed in the documents; direct verification requires no SDP solver or unprinted certificate. Optional exact-check programs are supplied.

## Research status and AI assistance

This is a research snapshot of an ongoing project; the associated author-edited paper is in preparation. The collection includes substantial AI-assisted mathematical exploration and proof development, code development and verification, drafting, and literature synthesis.

**ChatGPT (OpenAI)** assisted in the collaboration with Alexander Seidel and Xiang Tang and in preparing and reviewing the research materials and archive. The earlier analytic bosonic proof developments and manuscript drafts were developed with **Astra 6.2 Ultra**. This attribution concerns those earlier materials; the precise model and settings used for each later package are not inferred from it. The cylinder proof development, computational checks, and subsequent search for a shorter fermionic argument also belong to the AI-assisted research workflow described in [AI_ASSISTANCE.md](AI_ASSISTANCE.md). The spectator framework and initial finite-particle results originate in the authors' work beginning in 2015.

The authors are responsible for the research claims, attribution, and presentation. **Human-checkable** describes the form of an argument and what is needed to verify it; it does not imply discovery without AI or completion of independent human review. The accompanying records describe the AI-assisted mathematical reviews and exact computational checks performed. They do not claim formal proof-assistant certification or completed external peer review.

See [AI_ASSISTANCE.md](AI_ASSISTANCE.md) for the division of roles and known limits of the provenance record. The four earlier reading documents retain their disclosure covers. The new fermionic reading copy carries its own status and provenance statement. The original computational packages and their historical inputs retain their exact bytes; their [bosonic](bosonic_v0/README.md) and [fermionic](fermionic_v1/README.md) reading guides provide the corresponding notices.

## Main results

The [planar bosonic physical half-gap proof](bosonic_v0/physical_half_gap/README.md) gives $H_{N,L}^2\succeq d_* H_{N,L}$ with $d_*=0.534751907789950963953\ldots>1/2$ for every $N\ge2$ and every planar angular momentum, including center-of-mass descendants. The single-witness proof gives $0.534341161156462585\ldots$. The new [spherical transfer](bosonic_v0/spherical_half_gap/README.md) establishes the same exact $d_*$ for all $Q\ge10^8$ and all $N\ge2$. Its simpler bound $0.5273669007338577889\ldots$ holds for all $Q\ge10^4$. These are physical gap bounds; the whole-space spectator estimates have the separate scope stated below.

The plane and sphere results below use one unit per unordered-pair pseudopotential projector. The cylinder section states both the physical interaction and the coefficient-one projector normalization. The gap denotes the bottom of the positive spectrum, above the full zero-mode space when zero modes are present.

| Result | Lower bound | Scope and supporting argument |
| --- | --- | --- |
| Bosonic $V_0$: analytic proof | $\gamma=86493971/1025024000=0.0843823861\ldots>1/12$ | Full plane, uniformly in particle number and angular momentum; the same constant in the spherical thermodynamic lower limit |
| Fermionic $V_1$: two-field human-checkable proof | $8292073/774918144=0.0107005792\ldots>1/94$ | Full plane; 32 entry enclosures, 18 row comparisons, and one terminal Cauchy–Schwarz comparison |
| Fermionic $V_1$: seven-field human-checkable proof | $20013628367827/995365404633600=0.0201068153\ldots>1/50$ | Full plane; 47 entry enclosures and 23 row comparisons; retains $3D_N/20$ |
| Bosonic $V_0$: physical half-gap | $0.534751907789950963953\ldots$ | Full physical plane, two exact Gram comparisons and rational crossing |
| Bosonic $V_0$: physical single-witness bound | $0.534341161156462585\ldots$ | Full physical plane, one exact Gram comparison |
| Bosonic $V_0$: spherical half-gap | $0.5273669007338577889\ldots$ | Every $N\ge2$ and $Q\ge10^4$; also retains a positive disjoint-contact term |
| Bosonic $V_0$: spherical endpoint | $0.534751907789950963953\ldots$ | Every $N\ge2$ and $Q\ge10^8$; exact transfer of the two released planar witnesses |
| Bosonic $V_0$: earlier computational certificate | $0.273929630203939\ldots$ | Physical planar Hamiltonian; analytic reduction and exact certificate |
| Fermionic $V_1$: smaller certificate | $0.20039190873632073\ldots>1/5$ | Full plane; ten active orbitals and eight tag levels |
| Fermionic $V_1$: stronger bound | $0.24165618931389482\ldots>6/25$ | Full plane; eleven active orbitals and nine tag levels |

All planar bounds hold for every particle number $N\geq2$ and all angular momentum sectors. All stated spherical flux thresholds are independent of particle number. At bosonic Laughlin flux $Q=2(N-1)$ the new half-gap applies from $N=5001$, and the full coefficient $d_*$ from $N=50{,}000{,}001$. The earlier human-checkable spherical argument also supplies a common positive lower bound for every flux and every $N\geq2$. The [result index](RESULTS.md) gives the precise statements, exact constants, spherical qualifications, and supporting files.

A separate [whole-space note](spectator_formalism/whole_space_corollary/whole_space_corollary.pdf) proves

$$
G_n(1,1)\geq\frac{5107382493579}{81614303899520}I>\frac{1}{16}I
$$

on the entire symmetric planar spectator space, uniformly in $n$. Here $G_n(1,1)$ is the completed operator defined in that note. This is an additional deduction from the analytic construction. Positivity of $G_n(1,0)$ for every $n$ remains open; the small-$n$ proofs and finite-sector numerical evidence do not establish that statement. The whole-space half-gap $G_n(1,1)\succeq I/2$ also remains open.

## Infinite cylinders at every circumference

Set the magnetic length to one and the circumference to $2\pi/\kappa$. The new results hold for every $\kappa>0$ and every finite $N\ge2$ on the full orbital lattice $\mathbb Z$, including each total orbital momentum sector. They keep all Gaussian interaction terms. The bosonic theorem imposes no single-orbital occupation cap.

| Interaction | Physical gap lower bound | Coefficient-one pair-projector gap | Proof |
| --- | --- | --- | --- |
| Bosonic $V_0$ | $\Lambda_B(\kappa)/1000$ | $1/1000$ | [Hand-checkable proof and package](bosonic_v0/cylinder/README.md); all arithmetic is printed |
| Fermionic $V_1$ | $\Lambda_F(\kappa)/100$ | $1/100$ | [Computer-assisted proof and package](fermionic_v1/cylinder/README.md); exact finite certificates and analytic tails |

Here the physical interactions have unit planar two-particle energy. Their exact cylinder two-particle gaps are

$$
\Lambda_B(\kappa)=\sqrt{\frac2\pi}\,\kappa
\sum_{m\in\mathbb Z}e^{-2\kappa^2(m+1/2)^2},
\qquad
\Lambda_F(\kappa)=8\sqrt{\frac2\pi}\,\kappa^3
\sum_{j\ge1}j^2e^{-2\kappa^2j^2}.
$$

Both scales tend to one as $\kappa\downarrow0$. The projector Hamiltonian instead assigns energy one to each interacting pair direction, rescaling the two parities of pair momentum separately. Thus the constants in the table are uniform in both particle number and circumference after accounting for the stated two-particle scales. [RESULTS.md](RESULTS.md#cylinder-normalization-and-scope) gives the physical prefactors and elementary bounds.

The later [fermionic reduction package](fermionic_v1/cylinder_hand_reduction/ARCHIVE_GUIDE.md) supplies two alternative comparisons on $0.70\le\kappa\le0.95$. Together with the original outer regimes they give the weaker uniform bounds $10^{-4}\Lambda_F(\kappa)$ and $10^{-4}$ in the two normalizations. Both comparisons remain computer-assisted; the original $1/100$ theorem remains the principal all-circumference fermionic result. The package also records obstructions to specified simplification methods and a remaining route to investigate.

These are finite-particle operator inequalities on the infinite axis, above the entire zero-mode space. Finite orbital windows with edges, a particular infinite-particle representation, and a torus gap are outside these statements. The [cylinder verification record](verification/cylinder/README.md) distinguishes fresh replays from the preserved supplied logs and describes their scope.

## New compact rational fermionic manuscript — partial review

The [plane-and-sphere manuscript](fermionic_v1/compact_rational/Spectator_Estimates_Plane_and_Sphere.pdf) reports two further inequalities `H_N^2 >= gamma H_N + D_N/3`, with planar coefficients `0.062513088306253... > 1/16` and `0.190910872875985... > 19/100`. It also gives a transfer of every strictly smaller coefficient to sufficiently large spheres, uniformly in the allowed particle number, without an explicit flux threshold.

**These new results have partial review status in this snapshot.** Both scalar budgets and five special tail margins have been checked exactly. The full matrix certificate has not been replayed: the PDF's companion LaTeX source and verifier were not supplied. The short and extended worksheets specify 33 and 135 rational pivot checks, with matrices of order at most six and twelve. The [reading guide](fermionic_v1/compact_rational/README.md), [bounded review](fermionic_v1/compact_rational/REVIEW.md), and [limited-check record](verification/compact_rational/fermionic_v1/README.md) give the precise scope.

The original two-field and seven-field proofs remain the recommended starting point for direct hand verification. Their smaller arithmetic worksheets, source/PDF pairs, and exact-check programs are retained unchanged. The stronger new manuscript is an additional research contribution; its larger pivot calculation is not classified here as an equally slim hand worksheet.

## Reading guide

1. **Analytic bosonic proof:** [proof manuscript PDF](bosonic_v0/analytic/bosonic_laughlin_gap.pdf), [matching LaTeX source](bosonic_v0/analytic/bosonic_laughlin_gap.tex), and [reading and build guide](bosonic_v0/analytic/README.md). This gives the planar and spherical bosonic results.
2. **Human-checkable fermionic planar proofs:** [merged reading copy](fermionic_v1/analytic/Fermionic_V1_Human_Checkable_Proofs.pdf), [self-contained LaTeX source](fermionic_v1/analytic/Fermionic_V1_Human_Checkable_Proofs.tex), and [package guide](fermionic_v1/analytic/README.md). Start with Section 1 and Appendix A; Section 2 and Appendix B give the stronger construction.
3. **New compact rational fermionic progress:** [plane-and-sphere PDF](fermionic_v1/compact_rational/Spectator_Estimates_Plane_and_Sphere.pdf), [reading guide](fermionic_v1/compact_rational/README.md), and [review scope](fermionic_v1/compact_rational/REVIEW.md). The stronger coefficients are accompanied by larger finite arithmetic; full certificate replay is pending.
4. **Whole-space spectator bound:** [companion note](spectator_formalism/whole_space_corollary/whole_space_corollary.pdf), [source](spectator_formalism/whole_space_corollary/whole_space_corollary.tex), and [guide](spectator_formalism/whole_space_corollary/README.md).
5. **Bosonic planar half-gap:** [proof PDF](bosonic_v0/physical_half_gap/planar_physical_half_gap.pdf), [LaTeX source](bosonic_v0/physical_half_gap/planar_physical_half_gap.tex), and [package guide](bosonic_v0/physical_half_gap/README.md). The earlier $0.2739296\ldots$ [report](bosonic_v0/computational/bosonic_v0_two_tag_gap_rederivation.pdf) and [computational package](bosonic_v0/computational/README.md) remain available.
6. **Bosonic spherical half-gap:** [proof PDF](bosonic_v0/spherical_half_gap/sphere.pdf), [LaTeX source](bosonic_v0/spherical_half_gap/sphere.tex), and [package guide](bosonic_v0/spherical_half_gap/README.md). This uses the same planar witnesses, with all-channel heat estimates and exact interval certificates for the stated flux ranges.
7. **Stronger fermionic bounds:** [two-certificate overview](fermionic_v1/overview/Fermionic_V1_Two_Certificate_Memorandum.pdf), [source report](fermionic_v1/computational/fermionic_v1_compact_bound_report.pdf), and [computational package guide](fermionic_v1/computational/README.md).
8. **Background on the formalism:** [expanded memorandum](spectator_formalism/background/Laughlin_Gap_Memorandum_Expanded.pdf). This earlier working document provides context; [RESULTS.md](RESULTS.md) records the current status of the results in this snapshot.
9. **Bosonic infinite cylinder:** [proof PDF](bosonic_v0/cylinder/cylinder.pdf), [LaTeX source](bosonic_v0/cylinder/cylinder.tex), and [package guide](bosonic_v0/cylinder/README.md). The proof covers all circumferences with printed scalar arithmetic; its checker is optional.
10. **Fermionic infinite cylinder:** [proof PDF](fermionic_v1/cylinder/fermion_cylinder.pdf), [LaTeX source](fermionic_v1/cylinder/fermion_cylinder.tex), and [package guide](fermionic_v1/cylinder/README.md). The supplied exact verifier supports the all-circumference $1/100$ result; separate supplements give wide-cylinder and few-particle improvements.
11. **Further fermionic reduction:** [reduction PDF](fermionic_v1/cylinder_hand_reduction/reduction.pdf), [LaTeX source](fermionic_v1/cylinder_hand_reduction/reduction.tex), [arithmetic worksheet](fermionic_v1/cylinder_hand_reduction/worksheet.pdf), and [archive guide](fermionic_v1/cylinder_hand_reduction/ARCHIVE_GUIDE.md). This is supplementary progress toward a short manual proof of the intermediate comparison.

## Reproduce the finite arithmetic and computational certificates

From the repository root, run:

```sh
python3 scripts/verify_all.py
```

The wrapper verifies package checksums and runs checks in temporary working copies. Its plane and sphere targets include the seven short fermionic planar checks, the three historical computational certificates, and the planar and spherical bosonic half-gap replays. Select individual groups with:

```sh
python3 scripts/verify_all.py fermion_planar
python3 scripts/verify_all.py boson_half_gap
python3 scripts/verify_all.py boson_sphere
python3 scripts/verify_all.py boson
python3 scripts/verify_all.py fermion10
python3 scripts/verify_all.py fermion11
python3 scripts/verify_all.py cylinder
```

The `cylinder` group runs `boson_cylinder`, `fermion_cylinder`, and `fermion_cylinder_reduction`; all three also run in the default `all` group. The [cylinder verification guide](verification/cylinder/README.md) records the successful fresh replays and their scope, including the supplementary fermionic reduction. Their checkers use Python's standard library. The supplied transcripts remain unchanged alongside the research files.

Use Python 3.10 or newer for the wrapper. Both fermionic planar packages and the older fermionic computational checks otherwise use only Python's standard library. The individual planar packages can also be selected as `fermion_two_field` and `fermion_seven_field`. Both bosonic half-gap targets use only the Python standard library. The historical `boson` target additionally requires NumPy, SciPy, Poppler's `pdftotext`, and a C11 compiler supporting signed `__int128`; set `CC` to select another compiler. Once these dependencies are installed, certificate verification requires neither an SDP optimizer nor network access.

The new compact rational manuscript is excluded from the completed-certificate targets above. Its separate [scalar check](verification/compact_rational/fermionic_v1/README.md) verifies only the displayed scalar budgets and five tail margins.

The [verification guide](verification/README.md) links the successful checks, exact outputs, and environment information. The [fermionic planar verification record](verification/analytic/fermionic_v1_planar/README.md) separates finite arithmetic checks from the supplied historical audit notes. The new [spherical half-gap replay](verification/bosonic_v0_spherical_half_gap.txt) records the finite-block interval checks, exact scalar closure, and independent small-spin cross-checks. The analytic reductions and tail estimates establish uniformity in particle number and angular momentum. The archive also includes AI-assisted mathematical review records and supplementary exact arithmetic checks, including the [earlier spherical analytic review](verification/analytic/bosonic_sphere/bosonic_spherical_audit.txt). Their scope is described in [PROVENANCE.md](PROVENANCE.md).

## Citation and versions

The current working tree prepares **v0.6-draft** with the cylinder additions. It has not been published or assigned a DOI. The [proposed release notes](RELEASE_NOTES_v0.6-draft.md) summarize the update. The latest archived version remains **v0.5-draft**; its DOI identifies the plane-and-sphere snapshot described below.

Version **v0.5-draft** was published on **12 December 2026** and archived by Zenodo. The associated author-edited manuscript is in preparation. Author and version metadata are provided in [CITATION.cff](CITATION.cff). Cite the specific archived release used in your work:

Seidel, Alexander, and Xiang Tang (2026). *Spectator methods for Laughlin spectral gaps: research materials*, v0.5-draft. Zenodo. [DOI 10.5281/zenodo.25131865](https://doi.org/10.5281/zenodo.25131865).

GitHub published the release at 11:07:53 on 12 December 2026 in Chicago (`2026-12-12T17:07:53Z`). The Zenodo citation date is also 12 December 2026. The archived tag identifies commit `2971a50537bcb36cfe950a28106ab37797a7ecd3`. [GitHub release](https://github.com/aseidelusa/laughlin-spectator-formalism/releases/tag/v0.5-draft)

The preceding [v0.4-draft](https://doi.org/10.5281/zenodo.24886288) contains the planar half-gap but predates the new spherical extension. Earlier snapshots are available at [v0.3-draft](https://doi.org/10.5281/zenodo.24770781) and [v0.2-draft](https://doi.org/10.5281/zenodo.24739419). The [all-versions DOI](https://doi.org/10.5281/zenodo.24739418) groups the archived versions.

The v0.5 publication follow-up recorded the publication metadata and corrected one nested README checksum after archiving. The cylinder update starts from that corrected main branch and preserves all previously released research sources and certificate data. [PROVENANCE.md](PROVENANCE.md) records the historical correction and the new imports separately.

## Licensing

- **Project software and verification scripts:** [MIT License](LICENSE-MIT).
- **Original research documents and supporting data:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE-CC-BY-4.0), including the current bosonic proof manuscript PDF and LaTeX source, notes, numerical certificate records, and verification outputs.

[LICENSE.md](LICENSE.md) defines the scope of each license and the treatment of separately licensed material. Existing third-party notices and terms remain in force. Citation metadata are provided in [CITATION.cff](CITATION.cff).

## Provenance and archive integrity

The pending cylinder update preserves all seven supplied bosonic package files, all 56 supplied fermionic package files, and all 64 files of the later fermionic reduction. Repository guides and fresh verification records are added alongside them. The reduction's original README, baseline archive, exploratory obstruction notes, and historical logs retain their supplied contents and status.

The two earlier computational source packages and the two human-checkable fermionic planar packages are preserved with their internal checksum manifests. Their original reports, discovery records, and historical inputs are documented in [PROVENANCE.md](PROVENANCE.md). The existing bosonic manuscript and its introduction are unchanged in this update. The fermionic reading copy collects the two planar proofs with their worksheets and preserves their mathematical formulas and certificate data. The historical [disclosure revision record](verification/disclosure_update.json) remains evidence for the earlier covered documents; [the earlier v0.3 preparation record](verification/v0.3_update.json) records the first planar addition. The [v0.3 cumulative update record](verification/v0.3_cumulative_update.json) records preservation of that work and the compact rational PDF, documentation, and limited checks. The [v0.4 planar half-gap guide](bosonic_v0/physical_half_gap/README.md) identifies its curated sources and exact witnesses. The [v0.5 spherical package guide](bosonic_v0/spherical_half_gap/README.md), [v0.5 preparation record](verification/v0.5_update.json), and [fresh spherical replay](verification/bosonic_v0_spherical_half_gap.txt) document the new source, preservation checks, and complete verification run.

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
