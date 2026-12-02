# Spectator methods for Laughlin spectral gaps

Research materials for Alexander Seidel and Xiang Tang.
Prepared 1 December 2026 (America/Chicago). Version: **0.2-draft**.

This archive supports a paper centered on the analytic bosonic V0 gap proof, with stronger computational bosonic and fermionic bounds as companion results. It includes the current manuscript and its matching source, a complete whole-space spectator note, mathematical audit records, and reproducible exact certificates. The normalization is one unit per unordered-pair pseudopotential projector. [RESULTS.md](RESULTS.md) records the precise scope of each bound.

## Start here

1. **Analytic bosonic proof:** [manuscript PDF](bosonic_v0/analytic/bosonic_laughlin_gap.pdf), [LaTeX source](bosonic_v0/analytic/bosonic_laughlin_gap.tex), and [reading and build guide](bosonic_v0/analytic/README.md). The planar lower bound is `86493971/1025024000 = 0.0843823861... > 1/12`. The spherical argument gives the same lower bound in the thermodynamic lower limit at Laughlin flux, explicit large-flux estimates, and a common positive bound at every flux.
2. **Whole spectator-space bound:** [six-page note](spectator_formalism/whole_space_corollary/whole_space_corollary.pdf), [source](spectator_formalism/whole_space_corollary/whole_space_corollary.tex), and [guide](spectator_formalism/whole_space_corollary/README.md). This additional deduction proves `G_n(1,1) >= (5107382493579/81614303899520) I > I/16` on the entire symmetric planar spectator space.
3. **Spherical mathematical audit:** [review record](verification/analytic/bosonic_sphere/bosonic_spherical_audit.txt) and its supporting notes. The review checked the spherical construction, recoupling and occupation estimates, uniform transfer, explicit thresholds, and finite-flux completion; no unresolved mathematical gap was identified.
4. **Stronger bosonic computational bound:** [report](bosonic_v0/computational/bosonic_v0_two_tag_gap_rederivation.pdf) and [verification instructions](bosonic_v0/computational/README.md). The exact physical planar bound is `93351712607753/340787203407872 = 0.273929630203939...`.
5. **Two fermionic computational bounds:** [overview memorandum](fermionic_v1/overview/Fermionic_V1_Two_Certificate_Memorandum.pdf), [source report](fermionic_v1/computational/fermionic_v1_compact_bound_report.pdf), and [verification instructions](fermionic_v1/computational/README.md). Ten and eleven active orbitals give `0.20039190873632073...` and `0.24165618931389482...`, respectively.
6. **Background on the formalism:** [expanded memorandum](spectator_formalism/background/Laughlin_Gap_Memorandum_Expanded.pdf). This November working document explains the framework and earlier research directions. The current result status is in RESULTS.md.

## Reproduce the computational results

Run from the root of an extracted copy:

```sh
python3 scripts/verify_all.py
```

The wrapper checks the original package checksums and runs all three certificates in temporary working copies. To select one result:

```sh
python3 scripts/verify_all.py boson
python3 scripts/verify_all.py fermion10
python3 scripts/verify_all.py fermion11
```

The fermionic checks use Python's standard library. The bosonic check requires Python 3.10 or newer, NumPy, SciPy, Poppler's `pdftotext`, and a C11 compiler supporting signed `__int128`. Set `CC` to select another compiler. Certificate verification runs without an optimizer or network access.

The [verification records](verification/README.md) give the successful checks, exact results, and environment information. The analytic manuscript and whole-space note contain proofs for direct mathematical verification; their supplementary arithmetic checks are documented separately from the computational certificates.

## Contents, provenance, and release status

The two computational source packages are preserved with their internal checksum manifests. Their discovery scripts, diagnostics, and historical comparison logs retain their original context. The two older PDFs in the bosonic computational package are inputs to reconstruction of its certificate record. The current analytic reading copy is the matching `bosonic_laughlin_gap.tex`/`.pdf` pair.

See [CHANGELOG.md](CHANGELOG.md) for the changes since version 0.1, [PROVENANCE.md](PROVENANCE.md) for source identities and audit scope, `MANIFEST.json` for the source inventory, and `SHA256SUMS` for the archive checksums.

To check every archived file, run `sha256sum --check SHA256SUMS` on Linux or `shasum -a 256 --check SHA256SUMS` on macOS from the extracted archive root.

This is a preparation snapshot for review and eventual publication. It has not been published to GitHub. `CITATION.cff` supplies the authors and version; a repository URL, release identifier, and license can be added when the authors make a public release. No new license is selected by this archive.
