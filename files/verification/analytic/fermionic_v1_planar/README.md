# Planar fermionic V1: fresh finite-arithmetic verification

All seven included arithmetic programs and both original checksum manifests passed from their final repository locations. The fresh runs were made on **2 December 2026, America/Chicago**, at **2026-12-03 00:34:38 UTC**, using Python 3.12.16. All nine checks exited with status zero and produced empty stderr. The complete structured record is [verification.json](verification.json).

## Included records

| Program | Fresh stdout | Scope |
| --- | --- | --- |
| `two_field/worksheet.py` | [two_field_worksheet.stdout.txt](two_field_worksheet.stdout.txt) | Exact scalar budget, eight trimer signs, lower-shell comparisons, terminal degree-15 identities, rank four and positive Cauchy–Schwarz slack |
| `two_field/grid128_boxes.py` | [two_field_grid128_boxes.stdout.txt](two_field_grid128_boxes.stdout.txt) | 32 rational entry enclosures and 18 strict weighted row inequalities |
| `two_field/jet_bound.py` | [two_field_jet_bound.stdout.txt](two_field_jet_bound.stdout.txt) | Optional lower-shell calculation using blocks of order at most two |
| `two_field/contact_reserve.py` | [two_field_contact_reserve.stdout.txt](two_field_contact_reserve.stdout.txt) | Rational contact-reserve calculation and printed comparison with $1/14$ |
| `seven_field/verify.py` | [seven_field_verify.stdout.txt](seven_field_verify.stdout.txt) | Scalar and double-vacancy budgets, 47 rational enclosures and 23 strict row inequalities |
| `seven_field/audit_slater.py` | [seven_field_audit_slater.stdout.txt](seven_field_audit_slater.stdout.txt) | Direct Slater contraction, intrinsic quartet ranks and double-vacancy cost |
| `seven_field/audit_hermite.py` | [seven_field_audit_hermite.stdout.txt](seven_field_audit_hermite.stdout.txt) | Separate Hermite-coordinate comparison and exact positive pivots |

The checksum logs are [two_field_sha256sum.stdout.txt](two_field_sha256sum.stdout.txt) and [seven_field_sha256sum.stdout.txt](seven_field_sha256sum.stdout.txt). A corresponding `.stderr.txt` file is retained for each check, including empty output. The JSON records each exact argument vector, working directory relative to the repository root, UTC start and finish times, elapsed time, exit status, and source/output hashes. It also records `PYTHONOPTIMIZE=0` for the subprocess environment; every Python run retained assertions. Each program was run once for this direct verification record.

## Results and interpretation

The two-field scalar replay gives

$$
h=\frac{3691}{4096},\qquad B=\frac{16682}{189189},\qquad
1-h-B=\frac{8292073}{774918144}>\frac1{94}.
$$

The terminal five-dimensional trace comparison has rank four and Cauchy–Schwarz slack $59555/4194304>0$. The optional contact calculation reports its minimum at degree 13,

$$
\frac{15519460529594516111729265871305}{211370164071128191101609471115264}>\frac1{14},
$$

which supports the manuscript's retained $D_N/14$ estimate.

The seven-field scalar replay gives

$$
c=\frac{20013628367827}{995365404633600}>\frac1{50},\qquad
\eta=\frac3{20}.
$$

The two-hole cost is $1300075/16777216$ and the remaining quartet budget is $926012559/1090519040$. The direct Slater ranks at intrinsic degrees $L=6,\ldots,17$ are $1,0,1,1,2,1,3,2,4,3,5,4$. The independent Hermite computation reports $M>2^{-21}G$ at marked degree 15 and $M>2^{-23}G$ at marked degree 16. The normalized statements and definition of ordered disjoint-pair contact are in the [analytic reading guide](../../../fermionic_v1/analytic/README.md).

These logs verify the included finite arithmetic. The operator identities, higher-degree arguments, and lift to all particle numbers and all angular-momentum sectors are supplied by the manuscripts. The [combined reading copy](../../../fermionic_v1/analytic/Fermionic_V1_Human_Checkable_Proofs.pdf) records targeted AI-assisted mathematical review; this packaging record does not constitute formal proof-assistant certification or completed external peer review.

## Integrity and historical scope

The 14 two-field and 11 seven-field source files were copied unchanged, including the original README files, checksum manifests, audit note, and historical transcripts. Both imported manifests were checked before the programs ran, and every imported file was hashed again afterward. The merged source and PDF were copied unchanged from the reviewed reading edition. Their hashes and basic source/PDF marker checks are recorded; no new PDF build or rendering was performed in this pass.

The historical two-field `AUDIT.md` describes a Slater cross-check and a larger-denominator alternative held in a combined continuation archive. That archive and its replay programs are not included here, so those historical calculations were not rerun. The four packaged two-field scripts are the current replay interface. The three seven-field programs include the separate Slater and Hermite implementations and were all rerun here. Imported historical logs retain their source identities; the files in this directory are fresh output.

For exact commands, prerequisites, and the repository wrapper, use [fermionic_v1/analytic/README.md](../../../fermionic_v1/analytic/README.md). The wrapper target is `python3 scripts/verify_all.py fermion_planar` from the repository root.
