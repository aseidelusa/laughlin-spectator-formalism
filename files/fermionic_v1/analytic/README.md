# Human-checkable planar fermionic V1 proofs

Start with [Fermionic_V1_Human_Checkable_Proofs.pdf](Fermionic_V1_Human_Checkable_Proofs.pdf), the combined reading copy dated 2 December 2026. Its [matching LaTeX source](Fermionic_V1_Human_Checkable_Proofs.tex) contains both complete arguments, their finite worksheets, the optional two-field refinements, and a source and review record. All formulas and finite arithmetic inputs needed for the arguments are printed in the document.

## Statements and normalization

On the antisymmetric planar Bargmann space, with monomial norm $\|z^j\|^2=j!$, define

$$
H_N=\sum_{i<j}P_{ij}^{(1)},
\qquad
D_N=\sum_{\substack{i<j,\ k<\ell\\\{i,j\}\cap\{k,\ell\}=\varnothing}}
P_{ij}^{(1)}P_{k\ell}^{(1)}.
$$

Each unordered pair contributes one unit projector onto relative degree one. In $D_N$, the choices of the two disjoint unordered pairs are **ordered**, so each exchange of the two pairs is counted; the disjoint projections commute and $D_N\ge0$.

The two-field argument proves

$$
H_N^2\ge c_{\mathrm T}H_N,
\qquad c_{\mathrm T}=\frac{8292073}{774918144}>\frac1{94}.
$$

Its optional contact refinement strengthens this to

$$
H_N^2\ge\frac{8292073}{774918144}H_N+\frac1{14}D_N.
$$

The seven-field argument proves

$$
H_N^2\ge c_{\mathrm S}H_N+\frac3{20}D_N,
\qquad c_{\mathrm S}=\frac{20013628367827}{995365404633600}>\frac1{50}.
$$

These are planar operator inequalities for every particle number $N\ge2$ and every angular-momentum sector. In each case the positive spectrum lies above the stated constant, with the gap measured above the full zero-mode space. The manuscripts supply the higher-degree arguments and the lift from four-particle kernels to arbitrary particle number.

## Recommended reading

1. Read the combined document's overview and Section 1, the two-field proof. Appendix A supplies its 32 rational entry enclosures and 18 strict row inequalities. The lower-shell matrices have order at most four. The terminal degree-15 trace is five-dimensional and is handled by a single Cauchy–Schwarz comparison; its residual form has rank four.
2. Read Section 2, the seven-field proof, followed by Appendix B. It uses 47 rational entry enclosures and 23 strict row inequalities, with matrices of order at most five. The seventh field supplies the double-vacancy contribution and its explicit double-contact cost.
3. Read Appendix C for the optional two-field calculation using blocks of order at most two and the retained $D_N/14$ estimate.
4. Read Appendix D and the [fresh verification guide](../../verification/analytic/fermionic_v1_planar/README.md) for the review scope and executable arithmetic checks.

| Preserved package | Principal documents and data | Included programs |
| --- | --- | --- |
| [two_field/](two_field/) | [Original proof](two_field/two_field_proof.pdf), [32-entry worksheet](two_field/grid128_worksheet.pdf), [addendum](two_field/two_field_addendum.pdf), their LaTeX sources, original README, historical audit and log | `worksheet.py`, `grid128_boxes.py`, `jet_bound.py`, `contact_reserve.py` |
| [seven_field/](seven_field/) | [Original proof](seven_field/seven_field_gap.pdf), matching LaTeX source, [certificate.json](seven_field/certificate.json), original README and three historical transcripts | `verify.py`, `audit_slater.py`, `audit_hermite.py` |

The seven-field JSON records the exact data printed in its manuscript. The original source directories are preserved byte for byte, including their own README files, audit material, historical output, and `SHA256SUMS` manifests. The combined reading copy is a separate editorial document.

## Reproduce the included checks

The seven programs use Python 3.9 or later and its standard library. Their assertions must remain enabled: do not use `-O` or `-OO`. The following commands assume the repository root as the initial working directory and explicitly clear `PYTHONOPTIMIZE`.

```sh
unset PYTHONOPTIMIZE
cd fermionic_v1/analytic/two_field
sha256sum --check SHA256SUMS
python3 -B -S worksheet.py
python3 -B -S grid128_boxes.py
python3 -B -S jet_bound.py
python3 -B -S contact_reserve.py
cd ../seven_field
sha256sum --check SHA256SUMS
python3 -I -B -S verify.py
python3 -I -B -S audit_slater.py
python3 -I -B -S audit_hermite.py
```

On macOS, use `shasum -a 256 --check SHA256SUMS` for either checksum command. The two-field companion programs import the adjacent `worksheet.py`, so their commands use the package directory and omit `-I`. Each seven-field program reads the adjacent `certificate.json` through its own file path and works with the isolated `-I` invocation shown above. `-B` suppresses bytecode caches and `-S` omits site-package initialization.

The repository wrapper also runs both packages from the repository root:

```sh
python3 scripts/verify_all.py fermion_planar
```

Use `fermion_two_field` or `fermion_seven_field` to select one package. The [verification record](../../verification/analytic/fermionic_v1_planar/verification.json) records fresh direct runs from the final packaged locations, with exact commands, environment, timestamps, timings, source hashes, and stdout/stderr hashes. All seven programs and both imported checksum manifests passed on 2 December 2026 in America/Chicago (3 December UTC).

## What the verification supports

The two-field runs reconstruct the scalar budget and eight trimer signs, the lower-shell matrices and 32 printed entry enclosures, the terminal linear identities and Cauchy–Schwarz slack, the alternative block calculation, and the rational contact reserve. The seven-field runs reconstruct the scalar and vacancy budgets, all 47 entry enclosures and 23 row tests, and the separate direct Slater and Hermite-coordinate finite calculations. These are exact rational checks; some programs also print decimal approximations for convenience. The analytic arguments in the manuscripts establish the full ranges of particle number and degree.

The preserved [two-field AUDIT.md](two_field/AUDIT.md) and its original README refer to a **combined continuation archive**, a direct Slater cross-check, a larger-denominator alternative, and replay commands for files in that archive. That continuation archive is not included in this directory. Those statements are retained as historical records, and those historical commands are not the replay interface for this package. The current two-field replay consists of the four programs listed above; it does not claim a fresh run of the historical Slater cross-check or the alternative source. The seven-field Slater and Hermite programs are included and were rerun successfully.

“Human-checkable” describes the form of the proof: explicit formulas, finite rational calculations, and analytic arguments that can be checked directly. It does not mean that discovery or preparation occurred without AI. The reading copy records targeted AI-assisted review of the argument's structure and key normalization identities, together with finite-arithmetic replay. These records do not claim formal proof-assistant certification, completed independent human review, or external peer review. See the root [AI-assistance disclosure](../../AI_ASSISTANCE.md) and [provenance record](../../PROVENANCE.md).

## Source and document handling

The two imported packages contain 14 and 11 files respectively, including their internal checksum manifests. Their original archives and every imported file are identified by SHA-256 in the fresh verification record. The reviewed combined PDF and LaTeX source were copied unchanged; this packaging pass checked their hashes, principal mathematical markers in the source, and the PDF header and end marker. It did not rebuild or rerender the PDF.

The standalone LaTeX source can be built with Tectonic, or with two runs of `pdflatex` to resolve cross-references. No external figures, bibliography, or data files are needed for that reading copy. The project [licensing guide](../../LICENSE.md) applies: software is MIT-licensed, and original research documents and supporting data are CC BY 4.0, subject to any existing separate notices.
