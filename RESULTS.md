# Results and their supporting files

Published research snapshot **v0.7-draft**, 17 December 2026, [DOI 10.5281/zenodo.25360643](https://doi.org/10.5281/zenodo.25360643). This version includes the independent analytic fermionic cylinder proof. The preceding [v0.6-draft](https://doi.org/10.5281/zenodo.25302360), published 16 December 2026, identifies the earlier cylinder snapshot.

The plane and sphere results use unit coefficients for unordered-pair projectors. Cylinder results distinguish the physical Hamiltonian `H` from the coefficient-one projector Hamiltonian `Hhat`; their normalization is specified below. Here the gap is the bottom of the positive spectrum. When the Hamiltonian has zero modes, this is the gap above the entire zero-mode space. On the sphere below the zero-mode flux threshold, it is the ground-state energy.

| ID | Statement | Scope | Supporting material | Verification status |
| --- | --- | --- | --- | --- |
| B-CYL | `H^2 >= (Lambda_B(kappa)/1000) H` and `Hhat^2 >= Hhat/1000` | Full bosonic V0 on the infinite orbital lattice; every kappa > 0 and finite N >= 2, including each total momentum sector; no occupation cap | [Cylinder proof and package](bosonic_v0/cylinder/README.md), Theorem 1; [fresh checks](verification/cylinder/README.md) | Hand-checkable analytic argument with all scalar data printed; optional exact arithmetic replay: PASS |
| F-CYL | `H^2 >= (Lambda_F(kappa)/100) H` and `Hhat^2 >= Hhat/100` | Full fermionic V1, with all Gaussian interaction terms, on the infinite orbital lattice; every kappa > 0 and finite N >= 2, including each total momentum sector | [Cylinder proof and package](fermionic_v1/cylinder/README.md), Theorem 1; [fresh checks](verification/cylinder/README.md) | Computer-assisted argument; main exact verifier: PASS; analytic reductions and infinite tails are part of the written proof |
| F-CYL-RED | Supplementary `H^2 >= 10^-4 Lambda_F(kappa) H` and `Hhat^2 >= 10^-4 Hhat` | Two replacements for the intermediate interval 0.70 <= kappa <= 0.95, combined with F-CYL's quartet comparison, tails, and outer regimes | [Reduction and archive guide](fermionic_v1/cylinder_hand_reduction/ARCHIVE_GUIDE.md), Theorem 1; [fresh checks](verification/cylinder/README.md) | Still computer-assisted; one-star and both pair-comparison replays: PASS; weaker than the retained F-CYL result |
| F-CYL-AN | `Hhat_N >= Q_N/M` and `H_N^2 >= (Lambda_F(kappa)/M) H_N`, with explicit finite `M=M(3/4)>0` | Full fermionic V1; every kappa > 0, finite N >= 2, and total momentum; above the complete zero-mode space | [Analytic package](fermionic_v1/cylinder_zero_mode/README.md), [coverage note](fermionic_v1/cylinder_zero_mode/RANGE_COROLLARY.pdf), and original continuation proof | Independent hand-checkable analytic proof; finite algebra/sign replay and exact endpoint arithmetic are supplementary; smaller constant than F-CYL |
| F-CYL-AN-WIDE | `H_N^2 >= c H_N + D_N/100` with `c > 1/94` | `0 < kappa <= sqrt(2)*pi/8`, all finite N >= 2 and momenta | Original cylinder appendix “A wide-cylinder estimate from the planar two-field proof”; F-AN2 | Existing hand-checkable analytic input; independent of the newer finite matrix certificates |
| B-HALF | `H^2 >= d H` with `d = 9672673393811621593703786856741139517110727/18088151258379465809011639049600472000000000 = 0.534751907789950963953...` | Physical planar bosonic V0, all N >= 2 and all angular momenta, including COM descendants | [Proof and package](bosonic_v0/physical_half_gap/README.md) | Two exact finite matrix replays and rational crossing: PASS |
| B-HALF-1 | `H^2 >= d0 H` with `d0 = 7854815069/14700000000 = 0.534341161156462585...` | Same physical planar scope | Same proof, single Gram comparison | Independent integer replay: PASS |
| B-SPH-HALF | `H^2 >= d_* H`, with the exact `d_* = d` of B-HALF | Physical spherical bosonic V0, every N >= 2 and every flux Q >= 10^8 | [Spherical proof and package](bosonic_v0/spherical_half_gap/README.md), Theorem 1.1; [fresh replay](verification/bosonic_v0_spherical_half_gap.txt) | Analytic transfer, both exact interval comparisons, and rational crossing: PASS |
| B-SPH-HALF-LOW | `H^2 >= (1387660525901/2631300000000) H + (23737948299751/19230561480000000) D`; gap coefficient `0.5273669007338577889... > 1/2` | Every N >= 2 and every spherical flux Q >= 10^4 | Same proof, first witness with enlarged heat prices | Exact interval comparison and rational coefficients: PASS |
| B-SPH-HALF-1 | `H^2 >= (10687/20000) H + D/1000`; gap coefficient `0.53435` | Every N >= 2 and every spherical flux Q >= 10^8 | Same proof, first witness at original prices | Exact interval comparison and rational coefficients: PASS |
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

The exact long rational constants for F10 and F11 are recorded in the verification JSON files. Decimal displays are not inputs to verification. In the spherical half-gap and the fermionic contact refinements, `D` or `D_N` is the nonnegative sum of products of pair projections over ordered choices of disjoint unordered pairs. Appendix C of the fermionic reading copy also proves `H_N^2 >= (8292073/774918144) H_N + D_N/14` for the two-field construction. Its arithmetic records are in [verification/analytic/fermionic_v1_planar/](verification/analytic/fermionic_v1_planar/README.md).

F-CRS, F-CRE, and F-CRSPH are reported claims from the newly supplied manuscript, with partial review status. The accompanying source and full verifier are pending. [The limited-check record](verification/compact_rational/fermionic_v1/README.md) is not a full certificate. `D_N` uses the same ordered-disjoint-pair convention as F-AN2 and F-AN7.

## Cylinder normalization and scope

For B-CYL and F-CYL the magnetic length is one, the circumference is $2\pi/\kappa$, and the one-particle orbital space is $\ell^2(\mathbb Z)$. The bounds apply on its symmetric or antisymmetric $N$-particle space for every finite $N\ge2$. All orbital separations and hopping terms are retained.

The physical interactions have unit planar two-particle energy. Using ordered sums over orbital indices, their annihilator conventions are

$$
Q_{B,s}=\sum_{i+j=s}e^{-\kappa^2(i-j)^2/4}a_i a_j,
\qquad
H_B=\frac{\kappa}{\sqrt{2\pi}}\sum_s Q_{B,s}^{\dagger}Q_{B,s},
$$

$$
Q_{F,s}=\sum_{i+j=s}(i-j)e^{-\kappa^2(i-j)^2/4}c_jc_i,
\qquad
H_F=\frac{\kappa^3}{\sqrt{2\pi}}\sum_s Q_{F,s}^{\dagger}Q_{F,s}.
$$

For bosons this is the lowest-Landau-level projection of $4\pi\sum_{i<j}\delta^{(2)}(r_i-r_j)$. The fermionic convention is the projected contact derivative specified in Section 1 of its source. Their exact two-particle gaps are

$$
\Lambda_B(\kappa)=\sqrt{\frac2\pi}\,\kappa
\sum_{m\in\mathbb Z}e^{-2\kappa^2(m+1/2)^2},
\qquad
\Lambda_F(\kappa)=8\sqrt{\frac2\pi}\,\kappa^3
\sum_{j\ge1}j^2e^{-2\kappa^2j^2}.
$$

Both tend to one in the wide-cylinder limit $\kappa\downarrow0$. They decay in the thin-cylinder limit, so the circumference-uniform constants $1/1000$ and $1/100$ bound the physical gap divided by the corresponding $\Lambda$. The Hamiltonian $\widehat H$ instead sums the orthogonal range projectors of the pair interactions, with one unit per unordered particle pair. Each parity of the pair momentum is normalized separately, and its gap bounds are absolute.

The manuscripts also give elementary physical lower bounds

$$
\operatorname{gap}H_B\ge
\frac{\sqrt{1+\kappa^2}}{1000}e^{-\kappa^2/2},
\qquad
\operatorname{gap}H_F\ge
\frac{(1+\kappa^2)^{3/2}}{100}e^{-2\kappa^2}.
$$

The bosonic proof prints all required arithmetic and treats the complete oscillator sum and all lattice tails analytically. Its standard-library checker is supplementary. The fermionic proof uses finite exact quartet comparisons and an interpolation certificate for the full closed interval $[0.70,0.95]$, together with analytic wide- and thin-cylinder estimates. The [supplied fermionic report](fermionic_v1/cylinder/REPORT.md) also describes the preserved F11 wide-cylinder transfer, few-particle improvements, and thin-limit estimates. The [fresh verification record](verification/cylinder/README.md) states which checks were replayed; the F11 transfer was replayed, while the optional few-particle and obstruction checks retain their supplied historical evidence.

F-CYL-RED retains the physical moment constraints and the joint quartet estimate. The single-star replacement still requires 122 matrices of order 18. The pair replacement reduces the intermediate positivity test to 2,484 scalar row inequalities involving 18,078 triangular entries. Both give the listed $10^{-4}$ fallback with the original outer proofs. The new F-CYL-AN result supplies a separate analytic proof of positivity across this interval; it does not replace the larger numerical constants by a manual certificate. The signed obstructions in the supplementary package apply to the specified comparison methods; they establish no general impossibility of a hand proof and no obstruction to the physical gap.

For F-CYL-AN, the original continuation is stated on `[0.70,0.95]`, while its estimates use the larger domain `t=exp(-kappa^2)<=b`. The additive coverage note takes `b=3/4` and reevaluates every constant, giving `kappa>=sqrt(log(4/3))`. The wide analytic interval ends at `sqrt(2)*pi/8`, strictly above that threshold. On the wide branch `H<=2 Hhat`, and `M>512>188`, so the physical `1/94` bound implies the same normalized `1/M` bound. Consequently the same `M` gives the listed all-circumference result. The sharper physical lower bound is `1/94` on the wide branch and `Lambda_F(kappa)/M` elsewhere. The physical gap is not bounded away from zero as the circumference tends to zero, because `Lambda_F(kappa)` tends to zero.

The all-circumference conclusions concern the positive spectrum above the entire zero-mode space on the infinite axis, also in each total orbital momentum sector. The continuation supplies finite-box coercivity for its precisely defined restricted rows as an intermediate result. No torus theorem, particular infinite-particle representation, or coercivity on the whole auxiliary spectator space is asserted.

## Spherical interpretation

For B-SPH-HALF and its two companion rows, `Q` is the integer magnetic flux and each particle has spin `Q/2`. All thresholds are independent of boson number; there is no restriction `N <= Q+1`. At Laughlin flux `Q=2(N-1)` the zero mode is unique. Hence B-SPH-HALF-LOW bounds the neutral excitation gap from `N=5001`, while B-SPH-HALF gives the exact planar coefficient from `N=50,000,001` and the same thermodynamic lower limit. These are sufficient thresholds, not claimed optimal. The endpoint is attained at the stated finite fluxes; this is stronger than a statement only for `d_*-epsilon`.

The new proof uses the two integer witnesses of the planar B-HALF package. It controls every allowed angular channel by conditional spherical heat estimates before summing over spectators, and certifies each finite comparison over a continuous reciprocal-flux interval. Appendix B supplies an alternative finite-head contraction argument giving the same endpoint for `Q >= 10^11`. This alternative shares the witnesses and the global analytic argument; it is not a separate proof of the entire theorem.

At bosonic Laughlin flux `d=2(N-1)`, the zero mode is unique, so B-SPH is a statement about the neutral excitation gap at fixed particle number and flux. The `gamma-1/1000` estimate applies on this sequence for `N >= 2^36+1`.

For B-SPH-ALL, set `D_*=10^9`, `L=(2D_*)!`, and `m=2^(2D_*)`. The displayed constant is

```text
c_* = 1 / [L^m binom(D_*,2)^(m-1)].
```

Its very small magnitude reflects the general determinant estimate used below the explicit large-flux threshold. The same manuscript gives stronger direct small-sphere statements: the first two Laughlin gaps are exactly `1` and `6/7`; at `N=7,d=12` the lower bound is `1781/4200`; and at `d=12` the bound `1331/4200` holds for every N >= 2.

## Distinctions when quoting the results

- B-CYL is presented for direct human verification. F-CYL is a computer-assisted theorem at every circumference; its exact finite checks accompany analytic reductions and tail estimates. A successful replay is not a separate review of those analytic arguments.
- F-CYL-RED is supplementary work toward simplifying the middle interval. Its weaker $10^{-4}$ bound leaves the original $1/100$ result intact, and its obstruction notes concern only explicitly defined proof methods.
- B-HALF and B-SPH-HALF concern the physical Hamiltonian on the plane and sphere respectively. They do not establish a half-gap on the entire auxiliary spectator space.
- The new spherical half-gap is computer-assisted. The earlier B-AN/B-SPH arguments retain their separate role as proofs presented for direct human verification.
- B-COMP is a physical planar bound. Its reduction uses the absent one-quantum triple channel and even parity after extracting two contacting pairs. The `0.2739...` constant is not asserted on arbitrary spectator amplitudes or on the sphere.
- B-AUX concerns the completed operator `G_n(1,1)`. The whole-space note denotes the raw Gram operator by `bar H_n`; the main manuscript calls that raw operator `G_n=BB*`. These are different objects.
- The whole-space note first proves a stronger inequality for a completion with linear-channel coefficient `a=18217478549/13510411200`. The penalty vanishes on physical extraction amplitudes, retaining B-AN. A separate comparison yields B-AUX for the original coefficient one. Its uniform margin above `I/16` is exactly `6488499859/81614303899520`.
- The proposed whole-space half-gap `G_n(1,1) >= I/2` remains open.
- Positivity of `G_n(1,0)` on the full auxiliary space for every spectator number remains open. The finite-particle analytic bounds and finite-sector numerical evidence do not give an all-n theorem, or a strictly positive bound uniform in n. Since `G_n(1,1)=G_n(1,0)+V_n`, the proved B-AUX estimate does not settle this question after the positive spectator interaction is removed.
- F-AN2 and F-AN7 are the selected human-checkable fermionic planar arguments included in this snapshot. The two-field worksheet uses matrices of order at most four and handles a five-dimensional terminal trace space by an explicit identity and Cauchy–Schwarz. The seven-field worksheet uses matrices of order at most five. These statements concern the plane; they do not add a new spherical claim.
- The original F-AN2 and F-AN7 arguments remain the preferred entry point for slim hand arithmetic. Their exact source packages and merged reading copy are retained. F-CRS/F-CRE have stronger coefficients but larger pivot calculations. They use the physical four-particle contact quotient; they do not establish a fermionic whole-space `G_n(1,1)` bound.
- F-CRSPH states sufficiently-large-flux estimates. The new manuscript's separate small-flux calculation does not supply an explicit all-flux `19/100` bound.
- F10 and F11 remain the complementary stronger computational witnesses. Earlier cusp/fusion searches and other exploratory checkpoints are outside this snapshot's core results.
- Finite-sector spectra and arithmetic diagnostics provide supplementary checks. The analytic reductions and tail estimates establish uniformity in particle number and angular momentum.

The mathematical review records describe AI-assisted audits of the written proofs and exact cross-checks. They do not claim formal proof-assistant verification or completed external peer review. The computational verification logs concern the specific certificates identified above.

The scope of AI assistance, including proof development, drafting, and literature synthesis, is described in [AI_ASSISTANCE.md](AI_ASSISTANCE.md). Version 0.3 added F-AN2, F-AN7, and their contact refinements, and recorded F-CRS/F-CRE/F-CRSPH as partially reviewed progress. Version 0.4 added the physical planar bosonic half-gap. Version 0.5 added its spherical transfer and explicit flux thresholds. Version 0.6 added B-CYL, F-CYL, and the supplementary F-CYL-RED package. Version 0.7 adds F-CYL-AN and records its existing wide-cylinder input as F-CYL-AN-WIDE. All previously indexed mathematical results and their source files are retained.
