# Results and their supporting files

Version 0.4-draft (prepared snapshot). Each pair projector has unit coefficient. Here the gap is the bottom of the positive spectrum. When the Hamiltonian has zero modes, this is the gap above the entire zero-mode space. On the sphere below the zero-mode flux threshold, it is the ground-state energy.

| ID | Statement | Scope | Supporting material | Verification status |
| --- | --- | --- | --- | --- |
| B-HALF | `H^2 >= d H` with `d = 9672673393811621593703786856741139517110727/18088151258379465809011639049600472000000000 = 0.534751907789950963953...` | Physical planar bosonic V0, all N >= 2 and all angular momenta, including COM descendants | [Proof and package](bosonic_v0/physical_half_gap/README.md) | Two exact finite matrix replays and rational crossing: PASS |
| B-HALF-1 | `H^2 >= d0 H` with `d0 = 7854815069/14700000000 = 0.534341161156462585...` | Same physical planar scope | Same proof, single Gram comparison | Independent integer replay: PASS |
| B-AN | `gamma = 86493971/1025024000 = 0.0843823861685... > 1/12` | Bosonic V0 on the full plane; every N >= 2 and every angular momentum | [Analytic manuscript](bosonic_v0/analytic/bosonic_laughlin_gap.pdf), Sections II-III | Complete analytic argument; AI-assisted mathematical review and explicit finite scalar arithmetic |
| B-SPH | `liminf_(d->infinity) inf_(N>=2) Delta(H_(N,d)) >= gamma`; hence the same lower limit along `d=2(N-1)` | Bosonic V0 on the round sphere | Same manuscript, Sections IV-V and Appendix A; [audit](verification/analytic/bosonic_sphere/bosonic_spherical_audit.txt) | Dedicated AI-assisted mathematical review found no unresolved gap; flux thresholds are uniform in N |
| B-SPH-EX | For every N >= 2: `Delta >= 1/60` at `d >= 10^9`; `Delta >= gamma-1/1000 > 1/12` at `d >= 2^37` | Explicit spherical large-flux estimates | Same manuscript, Appendix A | Analytic estimates and exact rational margins checked |
| B-SPH-ALL | One explicit `c_* > 0` bounds the positive spectrum for every N >= 2 and every integer d >= 0 | All spherical fluxes and particle numbers | Same manuscript, Section VI and Appendix A | Coherent high-occupation estimate, integral-lattice determinant bound, and exhaustive case split checked |
| B-AUX | `G_n(1,1) >= (5107382493579/81614303899520) I > I/16` | Entire symmetric planar spectator space, uniformly in n | [Whole-space note](spectator_formalism/whole_space_corollary/whole_space_corollary.pdf), matching source, and [audit record](verification/analytic/whole_space/README.md) | Complete analytic derivation, including the operator lift and full scalar data; AI-assisted mathematical review |
| B-COMP | `93351712607753/340787203407872 = 0.273929630203939...` | Bosonic V0 on the full plane; all N >= 2 and angular momenta | [Computational package](bosonic_v0/computational/README.md) | Analytic reduction and exact computational certificate: PASS |
| F-AN2 | `H_N^2 >= (8292073/774918144) H_N`, with `c = 0.0107005792343... > 1/94` | Fermionic V1 on the full plane; all N >= 2 and angular momenta | [Reading copy](fermionic_v1/analytic/Fermionic_V1_Human_Checkable_Proofs.pdf), Section 1 and Appendix A; [two-field package](fermionic_v1/analytic/two_field/README.md) | Complete argument presented for human checking; 32 finite entry enclosures, 18 row comparisons, and a terminal identity; four exact-check programs: PASS |
| F-AN7 | `H_N^2 >= (20013628367827/995365404633600) H_N + (3/20) D_N`, with `c = 0.0201068153209... > 1/50` | Fermionic V1 on the full plane; all N >= 2 and angular momenta | Same reading copy, Section 2 and Appendix B; [seven-field package](fermionic_v1/analytic/seven_field/README.md) | Complete argument presented for human checking; 47 entry enclosures and 23 row comparisons; three exact-check programs: PASS |
| F-CRS | Reported `H_N^2 >= (4938467967877907/78998944088064000) H_N + D_N/3`, with `gamma > 1/16` | Fermionic V1 on the full plane; all N >= 2 and angular momenta | [Compact rational manuscript](fermionic_v1/compact_rational/Spectator_Estimates_Plane_and_Sphere.pdf), short calculation; [guide](fermionic_v1/compact_rational/README.md) | **PARTIAL REVIEW:** scalar budget checked; 12 blocks, 33 pivots, largest order 6; matrix certificate not replayed |
| F-CRE | Reported `H_N^2 >= (23614731517051289/123695058124800000) H_N + D_N/3`, with `gamma > 19/100` | Fermionic V1 on the full plane; all N >= 2 and angular momenta | Same manuscript, extended calculation | **PARTIAL REVIEW:** scalar budget and five tail margins checked; 24 blocks, 135 pivots, largest order 12; matrix certificate not replayed |
| F-CRSPH | Reported `(H_N^Q)^2 >= c H_N^Q + D_N^Q/3` for every `c < gamma` from F-CRS or F-CRE | Sufficiently large spherical flux Q, uniformly for N <= Q+1; no explicit threshold | Same manuscript, Section 5; [review](fermionic_v1/compact_rational/REVIEW.md) | **PARTIAL REVIEW:** structural reading; conditional on the planar finite certificate and analytic transfer; no full replay |
| F10 | `0.20039190873632073... > 1/5` | Fermionic V1 on the full plane; all N >= 2 and angular momenta | [Computational package](fermionic_v1/computational/README.md), `data/compact_M9_P7.json` | Ten active orbitals, eight tag levels; exact computational certificate: PASS |
| F11 | `0.24165618931389482... > 6/25` | Fermionic V1 on the full plane; all N >= 2 and angular momenta | Same package, `data/compact_M10_P8.json` | Eleven active orbitals, nine tag levels; exact computational certificate: PASS |
| F-SPH | Every constant strictly below the corresponding F10 or F11 bound holds for sufficiently large flux, with threshold independent of N | Fermionic V1 on the sphere | [Two-certificate memorandum](fermionic_v1/overview/Fermionic_V1_Two_Certificate_Memorandum.pdf) and compact-bound report | Analytic transfer in the supplied reports; no explicit flux threshold is supplied for these constants |

The exact long rational constants for F10 and F11 are recorded in the verification JSON files. Decimal displays are not inputs to verification. For F-AN2 and F-AN7, `D_N` is the nonnegative sum of products of pair projections over ordered choices of disjoint unordered pairs. Appendix C of the reading copy also proves `H_N^2 >= (8292073/774918144) H_N + D_N/14` for the two-field construction. The new arithmetic records are in [verification/analytic/fermionic_v1_planar/](verification/analytic/fermionic_v1_planar/README.md).

F-CRS, F-CRE, and F-CRSPH are reported claims from the newly supplied manuscript, with partial review status. The accompanying source and full verifier are pending. [The limited-check record](verification/compact_rational/fermionic_v1/README.md) is not a full certificate. `D_N` uses the same ordered-disjoint-pair convention as F-AN2 and F-AN7.

## Spherical interpretation

At bosonic Laughlin flux `d=2(N-1)`, the zero mode is unique, so B-SPH is a statement about the neutral excitation gap at fixed particle number and flux. The `gamma-1/1000` estimate applies on this sequence for `N >= 2^36+1`.

For B-SPH-ALL, set `D_*=10^9`, `L=(2D_*)!`, and `m=2^(2D_*)`. The displayed constant is

```text
c_* = 1 / [L^m binom(D_*,2)^(m-1)].
```

Its very small magnitude reflects the general determinant estimate used below the explicit large-flux threshold. The same manuscript gives stronger direct small-sphere statements: the first two Laughlin gaps are exactly `1` and `6/7`; at `N=7,d=12` the lower bound is `1781/4200`; and at `d=12` the bound `1331/4200` holds for every N >= 2.

## Distinctions when quoting the results

- B-COMP is a physical planar bound. Its reduction uses the absent one-quantum triple channel and even parity after extracting two contacting pairs. The `0.2739...` constant is not asserted on arbitrary spectator amplitudes or on the sphere.
- B-AUX concerns the completed operator `G_n(1,1)`. The whole-space note denotes the raw Gram operator by `bar H_n`; the main manuscript calls that raw operator `G_n=BB*`. These are different objects.
- The whole-space note first proves a stronger inequality for a completion with linear-channel coefficient `a=18217478549/13510411200`. The penalty vanishes on physical extraction amplitudes, retaining B-AN. A separate comparison yields B-AUX for the original coefficient one. Its uniform margin above `I/16` is exactly `6488499859/81614303899520`.
- The proposed whole-space half-gap `G_n(1,1) >= I/2` remains open.
- F-AN2 and F-AN7 are the selected human-checkable fermionic planar arguments included in this snapshot. The two-field worksheet uses matrices of order at most four and handles a five-dimensional terminal trace space by an explicit identity and Cauchy–Schwarz. The seven-field worksheet uses matrices of order at most five. These statements concern the plane; they do not add a new spherical claim.
- The original F-AN2 and F-AN7 arguments remain the preferred entry point for slim hand arithmetic. Their exact source packages and merged reading copy are retained. F-CRS/F-CRE have stronger coefficients but larger pivot calculations. They use the physical four-particle contact quotient; they do not establish a fermionic whole-space `G_n(1,1)` bound.
- F-CRSPH states sufficiently-large-flux estimates. The new manuscript's separate small-flux calculation does not supply an explicit all-flux `19/100` bound.
- F10 and F11 remain the complementary stronger computational witnesses. Earlier cusp/fusion searches and other exploratory checkpoints are outside this snapshot's core results.
- Finite-sector spectra and arithmetic diagnostics provide supplementary checks. The analytic reductions and tail estimates establish uniformity in particle number and angular momentum.

The mathematical review records describe AI-assisted audits of the written proofs and exact cross-checks. They do not claim formal proof-assistant verification or completed external peer review. The computational verification logs concern the specific certificates identified above.

The scope of AI assistance, including proof development, drafting, and literature synthesis, is described in [AI_ASSISTANCE.md](AI_ASSISTANCE.md). Version 0.3 adds F-AN2, F-AN7, and their contact refinements, and records F-CRS/F-CRE/F-CRSPH as partially reviewed progress. All previously indexed mathematical results and their source files are retained.
