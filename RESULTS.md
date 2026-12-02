# Results and their supporting files

Version 0.2-draft. Each pair projector has unit coefficient. Here the gap is the bottom of the positive spectrum. When the Hamiltonian has zero modes, this is the gap above the entire zero-mode space. On the sphere below the zero-mode flux threshold, it is the ground-state energy.

| ID | Statement | Scope | Supporting material | Verification status |
| --- | --- | --- | --- | --- |
| B-AN | `gamma = 86493971/1025024000 = 0.0843823861685... > 1/12` | Bosonic V0 on the full plane; every N >= 2 and every angular momentum | [Analytic manuscript](bosonic_v0/analytic/bosonic_laughlin_gap.pdf), Sections II-III | Complete analytic argument; AI-assisted mathematical review and explicit finite scalar arithmetic |
| B-SPH | `liminf_(d->infinity) inf_(N>=2) Delta(H_(N,d)) >= gamma`; hence the same lower limit along `d=2(N-1)` | Bosonic V0 on the round sphere | Same manuscript, Sections IV-V and Appendix A; [audit](verification/analytic/bosonic_sphere/bosonic_spherical_audit.txt) | Dedicated AI-assisted mathematical review found no unresolved gap; flux thresholds are uniform in N |
| B-SPH-EX | For every N >= 2: `Delta >= 1/60` at `d >= 10^9`; `Delta >= gamma-1/1000 > 1/12` at `d >= 2^37` | Explicit spherical large-flux estimates | Same manuscript, Appendix A | Analytic estimates and exact rational margins checked |
| B-SPH-ALL | One explicit `c_* > 0` bounds the positive spectrum for every N >= 2 and every integer d >= 0 | All spherical fluxes and particle numbers | Same manuscript, Section VI and Appendix A | Coherent high-occupation estimate, integral-lattice determinant bound, and exhaustive case split checked |
| B-AUX | `G_n(1,1) >= (5107382493579/81614303899520) I > I/16` | Entire symmetric planar spectator space, uniformly in n | [Whole-space note](spectator_formalism/whole_space_corollary/whole_space_corollary.pdf), matching source, and [audit record](verification/analytic/whole_space/README.md) | Complete analytic derivation, including the operator lift and full scalar data; AI-assisted mathematical review |
| B-COMP | `93351712607753/340787203407872 = 0.273929630203939...` | Bosonic V0 on the full plane; all N >= 2 and angular momenta | [Computational package](bosonic_v0/computational/README.md) | Analytic reduction and exact computational certificate: PASS |
| F10 | `0.20039190873632073... > 1/5` | Fermionic V1 on the full plane; all N >= 2 and angular momenta | [Computational package](fermionic_v1/computational/README.md), `data/compact_M9_P7.json` | Ten active orbitals, eight tag levels; exact computational certificate: PASS |
| F11 | `0.24165618931389482... > 6/25` | Fermionic V1 on the full plane; all N >= 2 and angular momenta | Same package, `data/compact_M10_P8.json` | Eleven active orbitals, nine tag levels; exact computational certificate: PASS |
| F-SPH | Every constant strictly below the corresponding F10 or F11 bound holds for sufficiently large flux, with threshold independent of N | Fermionic V1 on the sphere | [Two-certificate memorandum](fermionic_v1/overview/Fermionic_V1_Two_Certificate_Memorandum.pdf) and compact-bound report | Analytic transfer in the supplied reports; no explicit flux threshold is supplied for these constants |

The exact long rational constants for F10 and F11 are recorded in the verification JSON files. Decimal displays are not inputs to verification.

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
- F10 and F11 are the complementary computational witnesses included in this archive. The separate fermionic human-readability searches are outside this snapshot's core results.
- Finite-sector spectra and arithmetic diagnostics provide supplementary checks. The analytic reductions and tail estimates establish uniformity in particle number and angular momentum.

The mathematical review records describe AI-assisted audits of the written proofs and exact cross-checks. They do not claim formal proof-assistant verification or completed external peer review. The computational verification logs concern the specific certificates identified above.

The scope of AI assistance, including proof development, drafting, and literature synthesis, is described in [AI_ASSISTANCE.md](AI_ASSISTANCE.md). The disclosure revision changes the presentation and provenance documentation; the constants and mathematical statements in this index are unchanged.
