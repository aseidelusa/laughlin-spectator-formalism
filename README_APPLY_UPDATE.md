# Apply the cumulative v0.3-draft update

**Use this update instead of the earlier v0.3 download. Do not apply both.** It already includes the original fermionic proof packages, their merged reading copy and verification records, the earlier grammar fixes, and the new compact rational plane-and-sphere manuscript with its partial-review documentation.

The update is based on the current public main commit `d852ea8d7a94266a73bff382ca599c412dfba36d` and preserves Xiang's collaborative attribution edits. It contains **70 repository files: 57 additions and 13 replacements, with no deletions**. The complete prepared snapshot has 165 files. The intended version remains `v0.3-draft`, because the earlier preparation was not published.

## Upload through the GitHub browser interface

1. Extract `laughlin_spectator_v0.3-draft_cumulative_update.zip`.
2. Open its `files` directory. The contents already use the correct repository-relative paths.
3. At the root of [the repository](https://github.com/aseidelusa/laughlin-spectator-formalism), choose **Add file > Upload files**.
4. Drag **the contents of `files`** into the upload area. Upload its files and folders at the repository root; do not upload the outer container directory or the ZIP itself as repository contents.
5. Review the 70 additions/replacements and commit them together. Suggested message: **Add fermionic hand proofs and compact plane-and-sphere progress**.

The 70-file update fits below the 100-file upload limit encountered earlier. Existing directories are merged by their relative paths. No existing research file is removed. `README_APPLY_UPDATE.md`, `RELEASE_NOTES.md`, and `UPDATE_MANIFEST.json` outside `files` are delivery aids, not additional repository files.

If using a local checkout, copy the contents of `files` into its root while preserving relative paths, review the diff, and commit. `UPDATE_MANIFEST.json` records each old and new file hash and the baseline commit.

## What readers will find

| Location | Contents and status |
| --- | --- |
| `fermionic_v1/analytic/` | The original two-field and seven-field proofs, merged PDF/LaTeX reading copy, slim worksheets, code, and successful exact-check records. Recommended first reading for hand verification. |
| `fermionic_v1/compact_rational/` | The new PDF with the `1/16` and `19/100` bounds, a guide, and a bounded review. **Partial review; full matrix-certificate replay pending.** |
| `verification/compact_rational/fermionic_v1/` | Exact scalar-budget and five-tail-margin check, with its limited scope stated in both the code and the output. |
| `fermionic_v1/computational/` | The preserved `0.2003919...` and `0.2416561...` certificates and their original reports and verifiers. |
| `verification/v0.3_cumulative_update.json` | Preservation of the earlier work, the new PDF's identity, and the checks performed for this cumulative revision. |

The new PDF names `Fermionic-Laughlin-hand-bound.tex` and `verify_fermionic_hand_bound.py`; neither is supplied in this update. The manifest lists them as pending sources. Its mathematical claims are not presented as fully replayed certificates. The existing bosonic manuscript and its introduction remain unchanged.

## Optional local checks

From the repository root:

```sh
python3 scripts/refresh_inventory.py --check
python3 verification/compact_rational/fermionic_v1/check_scalar_budget.py --check-record
```

The second command checks only the documented scalar calculations. It does not reconstruct the new matrix certificate.

To rerun the original two hand-proof packages:

```sh
python3 scripts/verify_all.py fermion_planar
```

Their seven programs passed in the earlier preparation, and the source packages and transcripts are unchanged here. This cumulative revision checked byte preservation and their internal checksums instead of repeating those runs. The default `scripts/verify_all.py` also includes the older computational packages and their documented dependencies; it does not include the new manuscript's unavailable full verifier.

## Release and citation metadata

The repository update is ready to commit as a research snapshot. A release can use tag **`v0.3-draft`** and title **Fermionic hand proofs and compact plane-and-sphere progress**. The accompanying `RELEASE_NOTES.md` provides the description and includes the new manuscript's partial-review status.

The files truthfully describe a prepared snapshot. The existing DOI `10.5281/zenodo.24739419` continues to identify `v0.2-draft`; it is not reused as this version's DOI. Set publication metadata to the actual release information when publishing, and record the new version-specific DOI once Zenodo assigns it. After changing citation, status, or other repository files, refresh the inventory:

```sh
python3 scripts/refresh_inventory.py
```

That helper updates the root inventory and checksums without assigning a DOI, changing release dates, publishing anything, or rewriting original package manifests. If files are changed after this package was built, the complete snapshot ZIP should be regenerated before describing it as an exact copy of that later commit.

## Complete snapshot and checksums

`laughlin_spectator_research_snapshot_v0.3-draft_cumulative.zip` contains the full prepared research tree, excluding Git's internal history. It is a portable copy; the smaller update ZIP above is the one intended for uploading changed files. There is no need to upload both payloads to the repository. GitHub's automatically generated source archives can also serve as release downloads.

Each ZIP has a matching `.sha256` sidecar for checking that downloaded archive. The `SHA256SUMS` inside the repository checks its individual files. The packaged update was applied to a copy of the baseline in memory and shown to reproduce the complete snapshot exactly.

Preparing these files did not create a GitHub commit, push, release, or Zenodo publication.
