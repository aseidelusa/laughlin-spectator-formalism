# Bounded review of the plane-and-sphere fermionic manuscript

Prepared for the cumulative `v0.3-draft` snapshot, 2 December 2026 (America/Chicago).

**Classification: AI-assisted structural review with limited exact arithmetic checks. Full certificate replay is pending.** This record does not claim formal proof-assistant certification, completed independent human review, or external peer review.

## Source identity

- Supplied filename: `New_Fermionic_HandCheck(1).pdf`.
- Archived copy: [Spectator_Estimates_Plane_and_Sphere.pdf](Spectator_Estimates_Plane_and_Sphere.pdf).
- Title: *Spectator estimates for the fermionic Laughlin gap: Two rational lower bounds on the plane and sphere*.
- Length: 15 pages; size: 237,747 bytes.
- SHA-256: `e524329ba6347707adc67c59ad539c24d7e4729ac088081f45a583c3b4ff164b`.

The archived PDF preserves the supplied bytes. Its title, claims, wording, references, and AI disclosure have not been edited by this packaging step.

## Exact arithmetic checked

The two scalar budgets reconstructed from the displayed bare-field coefficients give

$$
\gamma_{\rm short}=\frac{4938467967877907}{78998944088064000},
\qquad
\gamma_{\rm ext}=\frac{23614731517051289}{123695058124800000}.
$$

For the extended calculation, the displayed tail budget is

$$
\tau=\frac{23}{10000}+\frac{51}{50000}+\frac{589}{2^{24}}
=\frac{175904241}{52428800000}.
$$

The five occupation-test comparisons in Section 3.1 reproduce the printed integer parts

$$
4707,\quad1240,\quad66367,\quad24599,\quad1593
$$

for the odd channels $a=17,19,21,23,25$. These checks support the stated scalar bookkeeping and these five margins. They do not establish the remaining matrix positivity claims. The [limited verification record](../../verification/compact_rational/fermionic_v1/README.md) gives the packaged check and its scope.

## Analytic structure reviewed

**Pair–spectator reduction.** The manuscript writes the Hamiltonian in pair-removal form, resolves three-particle exchange into relative oscillator channels, and uses antisymmetry to remove the forbidden channels. The short calculation combines positive exchange squares; the extended calculation uses two occupation estimates to pay for several unfavorable channels simultaneously. The infinite remaining odd tail is estimated explicitly.

**Physical four-particle quotient.** Section 4 restricts the finite forms to directions detected by pair removal. Every relevant term annihilates the common pair kernel in both arguments, so checking a complementary space is sufficient; the complement need not be orthogonal. The intrinsic polynomial description and the common zero-mode ideal provide the stated dimensions. At the largest extended degree, the intrinsic dimension is nineteen and the contact rank is twelve. Page 14 supplies a one-variable alternative whose allowed polynomial span omits the linear term. This is a constraint on physical spectator amplitudes, not positivity on an arbitrary spectator space.

**Sphere.** Section 5 controls coefficient errors by $o(1)H_N^{(Q)}$, uniformly in $N$. It combines finite-degree convergence with a summable tail estimate. At each fixed relevant deficit, it identifies the exact common pair kernel and transfers strict planar positivity on a fixed complement. The argument treats higher deficits by the support of the local fields. This organization addresses the two main transfer issues: particle-number-independent errors and stability in the presence of null modes.

The structural review found no obvious obstruction in these steps. It is conditional on the finite positivity claims and the recoupling identities used by the manuscript; it is not a substitute for checking them. The spherical statement has an unspecified sufficiently-large-flux threshold. The extra small-flux calculation in Section 6 does not provide a numerical threshold for the full result.

## Arithmetic not replayed

Section 4.3 and Appendix B report binary exponents $s$ for successive Schur pivots:

$$
2^s p(G_d)\leq p(M_d)<2^{s+1}p(G_d).
$$

The Gram pivots are positive because the retained columns are independent. If all displayed comparisons hold, the Schur-complement argument proves the required positivity. The short table contains 33 pivots in twelve blocks; the extended table contains 135 in twenty-four blocks.

This review did not reconstruct these matrices or replay their eliminations. It also did not recompute the complete low-channel trimer margin lists, reproduce the alternative one-variable matrix checks, or run the six small-flux spherical matrix calculations. The PDF describes a verifier that performs these tasks, but the named verifier and its matching LaTeX input were not supplied.

The PDF prints coefficient data and reconstruction formulas, which make the proposed finite calculation explicit. The exponent tables report the results that those calculations should produce. They do not themselves display small arithmetic enclosures or elimination factors sufficient to make every comparison immediately inspectable. Even the first extended one-dimensional ratio has numerator and denominator of roughly fifty digits.

Accordingly, this package is described as a **compact rational proof manuscript under partial review**, rather than an independently replayed certificate or an unqualified practical hand proof. Verification without an SDP solver and comfortable verification by hand are separate properties. The original [two-field and seven-field packages](../analytic/README.md), with their 32- and 47-entry worksheets, are preserved as complementary reading paths.

## Next completion step

Obtain the exact source and verifier named on page 14, bind them to this PDF or a documented revision, and replay the stated checks before upgrading the verification status. Any later simplification of the finite arithmetic should be recorded as a separate revision. No further coefficient search or proof optimization was performed for this repository update.
