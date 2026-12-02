# Compact spectator certificates competitive with Gao

Normalization: coefficient one per unordered-pair fermionic V1 projector.

## Exact results

| Active orbitals | Tag levels | Certified planar / asymptotic spherical constant | Exact verification |
|---|---|---|---|
| 10 | 8 | 0.20039190873632073... | about 2.7 seconds |
| 11 | 9 | 0.24165618931389482... | about 7.8 seconds |

For each constant gamma, the planar inequality is H >= gamma (I-P_kernel),
uniformly in particle number and angular momentum. On the sphere, every
strictly smaller constant holds for all sufficiently large fluxes, with a
threshold independent of particle number. In particular the new spherical
bound is 0.24 for all sufficiently large spheres.

The flux threshold for the new bound is existential. The old explicit
1/16 bound at Q >= 16384 is not being replaced by a 0.24 claim at that flux.

The report proves a uniform contact-allowance lemma that transfers the finite
certificate to the sphere without a new list of polynomial-matrix checks.
Its input is finite-dimensional continuity and the exact V1 zero-mode ideal,
not an unknown many-particle gap or an assumption about essential spectrum.

## Verify (Python standard library only)

    python3 verify_compact.py
    python3 verify_compact.py data/compact_M9_P7.json

The default checks data/compact_M10_P8.json. It independently reconstructs:

- all scalar exchange-channel inequalities;
- the exact source-kernel compatibility of the four-body matrices;
- 190 strict local Fock-space comparisons, maximum size 32;
- 22 translation-averaged four-body comparisons, maximum size 16;
- the exact infinite-tail budget.

No floating nullspaces, optimizer, Gao certificate, or external numerical
library enters verification. `--rational` selects a second exact Gaussian
congruence implementation; both elimination methods passed.

The exact fractions in data/verified_M10_P8.json are authoritative; displayed
decimal values are rounded.

## Optional diagnostics and discovery

NumPy, SciPy, CVXPY and Clarabel are needed for discovery. The checks use
NumPy/SciPy (and CVXPY through a discovery-module import).

    OPENBLAS_NUM_THREADS=1 python3 check_normalized.py
    OPENBLAS_NUM_THREADS=1 python3 check_sphere_transfer.py

The second command illustrates small finite-flux four-body errors. It does
not certify a flux threshold.

The eleven-orbital exact witness was made from the following discovery run:

    OPENBLAS_NUM_THREADS=1 python3 optimize_family.py 10 8 --general --compressed --tol 2e-9
    python3 round_general.py data/opt_M10_P8_general_compressed.json 16
    python3 verify_compact.py

The ten-orbital witness used:

    OPENBLAS_NUM_THREADS=1 python3 optimize_family.py 9 7 --general --compressed --whiten --tol 2e-10
    python3 round_general.py data/opt_M9_P7_general_compressed_whiten.json 20
    python3 verify_compact.py data/compact_M9_P7.json

Floating searches returned optimal_inaccurate; they are only discovery data.
The exact checker is decisive. Regenerating a floating search may require
different repair margins and need not reproduce the same integers.

## Efficiency comparison

Gao's published main certificate gives 0.2190037845..., with a refined pricing
variant near 0.219017. The eleven-orbital bound exceeds both. On this runtime:

- supplied Gao verifier: 49.8 seconds;
- the same Gao matrix assembly with our exact integer LDL test: 42.6 seconds;
- our eleven-orbital certificate: 7.8 seconds.

The new witness is 256,858 bytes versus Gao's 688,915 bytes. It uses fewer
active orbitals and smaller scalar cutoffs, but it has MORE matrix blocks and
a slightly larger maximum matrix (32 versus 27). Thus no advantage in every
possible complexity measure is claimed. Times are implementation-dependent.

Gao's data are not required or included. To reproduce the comparison after
obtaining his ancillary files, run:

    python3 /path/to/gao/verify.py /path/to/gao/certificate.json
    python3 benchmark_gao_ldl.py /path/to/gao/verify.py /path/to/gao/certificate.json

The latter changes only the PSD test, and preserves the claimed sign-string
checks. Recorded hashes and results are in data/gao_comparison.json.

## Proof and code organization

- report.tex / fermionic_v1_compact_bound_report.pdf: mathematical proof.
- compact_exact.py: rational four-body compression, COM highest vectors,
  local matrices, and averaged four-body matrices.
- verify_compact.py: standalone exact proof checks.
- exact_certificate.py: prior rational pair/exchange/tail utilities.
- optimize_family.py: sparse discovery and physical four-particle compression.
- angular_local.py, general_pair.py: earlier normalized discovery utilities.
- round_general.py: rational rounding, explicit repairs, four-body compression.
- data/compact_M*.json: final rational witnesses.
- data/verified_*.json: exact outcomes and timings.
- data/normalization_checks.json: independent normalized-Fock cross-checks.

The main mechanism is a general signed spectator-pair counterterm, compressed
to its four-particle effect. It is compared after averaging on the full
physical four-particle space. Positivity of the local seed is checked on the
entire finite active-orbital Fock space, and then lifts to arbitrary N.
