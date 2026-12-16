# v0.6-draft: Laughlin gaps on the infinite cylinder

**Status:** published 16 December 2026.
[DOI 10.5281/zenodo.25302360](https://doi.org/10.5281/zenodo.25302360).
These notes describe the cylinder update following `v0.5-draft`.

## New results

This update adds complete research packages for the full bosonic `V0`
and fermionic `V1` interactions on the infinite cylinder. Both results
hold for every inverse radius `kappa > 0`, every finite particle number
`N >= 2`, and each total momentum sector, on the complete orbital
lattice of integers. The magnetic length is one and the circumference
is `2*pi/kappa`.

| Result | Physical gap | Coefficient-one pair-projector gap | Proof status |
| --- | --- | --- | --- |
| Bosonic `V0` | At least `Lambda_B(kappa)/1000` | At least `1/1000` | Hand-checkable analytic proof, with optional exact checker |
| Fermionic `V1` | At least `Lambda_F(kappa)/100` | At least `1/100` | Computer-assisted proof for all circumferences |

Here `Lambda_B` and `Lambda_F` are the corresponding exact minimum
two-particle energies. Thus the physical bounds retain the natural
circumference-dependent energy scale. The normalizations, explicit
Gaussian sums, and elementary lower bounds are in the
[result index](RESULTS.md) and the
[bosonic](bosonic_v0/cylinder/README.md) and
[fermionic](fermionic_v1/cylinder/README.md) guides.

The fermionic package also transfers the frozen exact F11 coefficient
`0.2416561893138948096...` to `0 < kappa <= 0.357`, and proves a bound
above `6/25` through `kappa = 0.3865`. Its thin-cylinder estimates tend
to the exact normalized two-particle scale. Few-particle refinements
and specific obstructions to simpler proof methods are retained as
supplements.

## Later fermionic reduction work

The separate [reduction package](fermionic_v1/cylinder_hand_reduction/ARCHIVE_GUIDE.md)
preserves the later effort toward a short manual proof in the interval
`0.70 <= kappa <= 0.95`. It provides a one-star replacement and pair-row
comparisons with explicit finite data. They remain computer-assisted.
The resulting all-radius fallback is `Lambda_F/10000` in the physical
normalization and `1/10000` for the pair-projector Hamiltonian. This
supplement does not replace or weaken the original `1/100` theorem.

## Reproducibility and preservation

All 127 supplied files across the three packages are preserved byte
for byte, including source/PDF pairs, certificate data, historical
transcripts, research journals, nested checksum manifests, and
attribution notices. Repository reading guides and fresh verification
records are added separately.

Run the new group from the repository root:

```sh
python3 scripts/verify_all.py cylinder
```

It checks the original package manifests and runs the selected verifiers
in temporary copies. The bosonic arithmetic, complete base fermionic
certificate, F11 transfer, and affirmative reduction checks all passed
both directly and through this wrapper. See the
[verification record](verification/cylinder/README.md) for exact scope
and logs. Optional obstruction and diagnostic programs retain their
historical evidence; this update does not present them as newly rerun.

The earlier planar and spherical research materials are unchanged.
The new statements concern finite particle sectors on the infinite
orbital lattice; finite edges, torus geometry, and a specified
infinite-particle representation are separate questions. No full
auxiliary-space coercivity theorem is claimed for these cylinder
packages.

## Publication metadata

The update was prepared from public main commit
`785a0d23b8afc1647f2395a469e9e530339219bf`. GitHub published
[`v0.6-draft`](https://github.com/aseidelusa/laughlin-spectator-formalism/releases/tag/v0.6-draft)
at `2026-12-16T17:55:05Z` from commit
`2f48d5772e9becb0ebdbe65e80d6fefe2ddab121`. Zenodo records the
publication date as 16 December 2026 and assigns the version DOI
[10.5281/zenodo.25302360](https://doi.org/10.5281/zenodo.25302360).
The preceding archive is [v0.5-draft](https://doi.org/10.5281/zenodo.25131865).
The [all-versions DOI](https://doi.org/10.5281/zenodo.24739418) groups
the published snapshots.

The subsequent publication metadata update records this DOI and date
on the default branch and refreshes its inventory and checksums. The
archived tag, research sources, certificate data, and historical replay
records retain their released contents; no certificate arithmetic was
rerun for that follow-up.
