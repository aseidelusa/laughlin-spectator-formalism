# Cylinder verification records

**v0.7 addition:** the current `cylinder` group also includes `fermion_cylinder_zero_mode`. Its new replay and analytic scope are documented [separately](../cylinder_zero_mode/README.md). The three-target transcripts below remain the historical v0.6 preparation records; they are not relabeled as four-target runs.

Prepared on 16 December 2026 for the pending `v0.6-draft` update.

**All selected direct checks and the complete cylinder wrapper run passed.**
These are fresh executions of the supplied programs with Python 3.12.16,
assertions enabled, and standard-library integer, rational, and outward
interval arithmetic. The original research packages and their historical
transcripts are preserved separately.

## Reproduce

From the repository root, run:

```sh
python3 scripts/verify_all.py cylinder
```

The v0.6 wrapper verified each supplied `SHA256SUMS`, copied each package
to a temporary directory, and ran the following three targets. The current
command also runs the new zero-mode target linked above:

| Target | Included programs | Scope |
| --- | --- | --- |
| `boson_cylinder` | `verify.py` | Optional arithmetic replay of the printed bosonic hand proof |
| `fermion_cylinder` | `verify.py`; `asymptotic/verify_asymptotic.py` | All-radius base certificate and frozen F11 witness/transfer |
| `fermion_cylinder_reduction` | `printed.py`; `checks/tail_bounds.py`; `one/check.py`; `pairs/check.py compact.json`; `pairs/check.py` | Printed input consistency, tails, one-star replacement, and both pair-row certificates |

Each target may also be passed individually. All three are included in
`python3 scripts/verify_all.py all`. Python 3.10 or newer is sufficient for
the cylinder group, including the frozen F11 checker. No optimizer, CAS,
or third-party Python package is needed to replay these arithmetic checks.

The [integration transcript](wrapper.log) and [run metadata](wrapper.json)
record a successful 53.876-second run on the preparation environment.
Timing is descriptive, not a performance requirement. The separate
[direct-run records](replays.json) retain commands, timestamps, exit
statuses, and output hashes. Interpreter labels and package locations in
that JSON are normalized for repository use; the copied fermionic logs
retain their original command headers and working paths.

## Checks performed

| Direct replay | Result | Output |
| --- | --- | --- |
| Bosonic arithmetic | Polynomial residual, parity sums, wide bound, overlap, occupation constants, reflection rows, four weighted rows, and Gaussian tails passed | [Transcript](logs/boson_arithmetic.log) |
| Fermionic base proof | All 23 quartet pivots, outer-regime comparisons, 122 intermediate Bernstein matrices of order 18, and both scalar budgets passed | [Transcript](logs/base_proof.log) |
| Fermionic F11 transfer | Frozen exact witness, scalar frame/tail estimates, and transfer thresholds passed | [Transcript](logs/f11_transfer.log) |
| Reduction printed inputs | Printed one-star, compact, and cubic tables match the supplied integer data | [Transcript](logs/hand_printed_tables.log) |
| Reduction tails | All five cutoff estimates passed | [Transcript](logs/hand_tail_bounds.log) |
| One-star reduction | 122 positive matrices; parity-budget floors 178 and 510 millionths | [Transcript](logs/hand_one_star.log) |
| Compact pair reduction | 2,484 row inequalities; parity-budget floors 141 and 197 millionths | [Transcript](logs/hand_pairs_compact.log) |
| Larger-margin pair reduction | 2,484 row inequalities; parity-budget floors 840 and 845 millionths | [Transcript](logs/hand_pairs_larger_margin.log) |

The base intermediate weighted-pair margin is 263 millionths before the
stated analytic error deduction. Each pair reduction processes 18,078
triangular entries. The compact row margins are 1,086,693, 1,505,164, and
1,052,678 trillionths; the larger-margin row margins are 4,996,737,
18,767,715, and 1,377,025 trillionths. These exact computations reserve the
stated error allowances; they are not positivity tests at selected
floating-point sample radii alone.

The F11 replay checks 190 nonzero local blocks of maximum order 32,
22 averaged four-body blocks of maximum order 16, and 23 source-kernel
blocks. It reproduces the frozen rational coefficient, displayed as
`0.24165618931389482`, and passes the supplied transfer comparisons for
the exact coefficient through `kappa = 0.357` and for `6/25` through
`kappa = 0.3865`.

## Mathematical scope

The [bosonic guide](../../bosonic_v0/cylinder/README.md),
[fermionic guide](../../fermionic_v1/cylinder/README.md), and
[reduction guide](../../fermionic_v1/cylinder_hand_reduction/ARCHIVE_GUIDE.md)
state the Hamiltonians, normalizations, parameter ranges, and reading order.
The main results are finite-particle operator inequalities on the full
infinite orbital lattice. Their extension from the finite certificates
to all parameters and all particle numbers uses the analytic arguments
in the accompanying manuscripts.

This preparation replay is **not a new independent review of those
analytic reductions**. It verifies the supplied arithmetic, printed
inputs where explicitly tested, and archive preservation. The bosonic
proof presents its arithmetic for direct human checking. The fermionic
all-radius proof and both later intermediate-regime replacements retain
a computer-assisted status. Exact replay does not turn the larger
finite calculations into short manual proofs.

The additional few-particle, obstruction, exploratory, and independent
diagnostic studies remain included with their original transcripts.
They were not freshly replayed in this selected update. In particular,
`printed.py` checks the cubic table transcription but this run does not
replay the corresponding obstruction theorem. The package-wide
`run_all.py` and hand-package `verify.py` offer the broader original
selections. Earlier planar and spherical check logs retain their own
dates; those unchanged packages were not rerun here.

## Preservation

All 7 bosonic, 56 fermionic, and 64 reduction-package files were imported
byte for byte. Their original nested manifests, research sources, PDFs,
certificate data, historical logs, and third-party attribution notices
are unchanged. Added guides are covered by the root inventory and do
not alter the supplied nested manifests. The reduction package retains
its historical baseline ZIP for standalone reproducibility.

[The update record](../v0.6_update.json) identifies the public base
commit, source archive hashes, file preservation, and the validation
scope. The root `MANIFEST.json` and `SHA256SUMS` cover the current
prepared tree. The existing published tags and their DOIs are unchanged.
