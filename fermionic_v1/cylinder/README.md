# Fermionic V1 gap on the infinite cylinder

**v0.7 update:** an [independent zero-mode transport proof](../cylinder_zero_mode/README.md) now completes hand-checkable positivity at every circumference. Its [coverage note](../cylinder_zero_mode/RANGE_COROLLARY.pdf) explains the explicit range overlap and normalization. The present package and its historical proof status are retained; the stronger `1/100` result still uses its computational certificates.

This guide locates the results and verification paths in the preserved all-circumference package. Start with [fermion_cylinder.pdf](fermion_cylinder.pdf), its [LaTeX source](fermion_cylinder.tex), and the supplied [REPORT.md](REPORT.md). The [hand-reduction supplement](../cylinder_hand_reduction/ARCHIVE_GUIDE.md) develops alternative intermediate-radius comparisons; the stronger all-radius theorem remains the one in this directory.

## Theorem and normalization

The Hamiltonian uses the full Gaussian interaction, including every hopping distance, on $\bigwedge^N\ell^2(\mathbb Z)$ for every finite $N\ge2$. The magnetic length is one and the circumference is $2\pi/\kappa$, with every $\kappa>0$ allowed. The gap is above the **entire physical zero-mode space**, whose wavefunctions have cubic vanishing at particle coincidences. The inequalities also hold in each total orbital momentum sector.

In the physical contact-derivative convention with unit planar pair energy, the orbital sum below is ordered:

$$
Q_s=\sum_{i+j=s}(i-j)e^{-\kappa^2(i-j)^2/4}c_jc_i,
\qquad
H_F=\frac{\kappa^3}{\sqrt{2\pi}}\sum_sQ_s^\dagger Q_s.
$$

Set

$$
D_s=\kappa^{3/2}(2\pi)^{-1/4}Q_s,
\qquad
L_{F,s}=\sqrt{\frac2\pi}\,\kappa^3
\sum_{r\equiv s\ (2)}r^2e^{-\kappa^2r^2/2}.
$$

The coefficient-one-per-unordered-pair projector Hamiltonian and exact two-particle physical gap are

$$
\widehat H_F=\sum_s\frac{D_s^\dagger D_s}{L_{F,s}},
\qquad
\Lambda_F(\kappa)=L_{F,0}
=8\sqrt{\frac2\pi}\,\kappa^3\sum_{j\ge1}j^2e^{-2\kappa^2j^2}.
$$

Here the even pair-momentum energy is the smaller one: $L_{F,0}<L_{F,1}$. The theorem proves

$$
H_F^2\succeq\frac{\Lambda_F(\kappa)}{100}H_F,
\qquad
\widehat H_F^2\succeq\frac1{100}\widehat H_F.
$$

Thus both $\operatorname{gap}(H_F)/\Lambda_F$ and $\operatorname{gap}(\widehat H_F)$ are at least $1/100$ at every circumference, uniformly in $N$. The physical scale tends to one as $\kappa\downarrow0$ and is asymptotic to $8\sqrt{2/\pi}\,\kappa^3e^{-2\kappa^2}$ as $\kappa\to\infty$. An elementary physical lower bound is $(1+\kappa^2)^{3/2}e^{-2\kappa^2}/100$. For the bare sum $\sum_sQ_s^\dagger Q_s$, multiply physical bounds by $\sqrt{2\pi}/\kappa^3$. See the theorem and Sections 1 and 8 of [fermion_cylinder.tex](fermion_cylinder.tex).

The theorem concerns the infinite orbital lattice. It does not establish an edge gap for a finite orbital window, a gap in a selected infinite-particle representation, or coercivity on the full auxiliary spectator space. The physical extraction constraints and joint four-particle comparison are essential parts of the argument.

## What is hand-checkable, and what uses certificates?

**The all-circumference proof is computer-assisted.** Its main finite inputs are 23 quartet pivots of order at most five, scalar comparisons, and 122 intermediate matrices of order 18. The integer data and arithmetic rules are printed in the source and supplied under [checks/](checks/). The analytic tail bounds control all omitted orbital and Fourier terms.

| Part of the main manuscript | Role |
| --- | --- |
| Sections 1–4 | Derive physical extraction, the absent moments of orders $0,1,3$, sampled fields, and the retained quartet comparison. |
| Section 5, $0<\kappa\le0.70$ | Reduce the wide-cylinder estimate to scalar bounds once the quartet comparison is supplied. |
| Section 6, $0.70\le\kappa\le0.95$ | Use one degree-60 interpolation, 122 positive Bernstein coefficient matrices, and a rigorous contour remainder to cover the continuous interval. |
| Sections 7–8 | Give a hand-oriented four-contact estimate for $e^{-\kappa^2}\le13/32$, then assemble the normalization comparisons and overlap. |
| Appendices A–C | Give an elementary thin-limit proof, a separate wide-limit hand argument from the planar two-field inequalities, and scalar row checks for the quartet. |

The separate wide-limit hand argument covers $0<\kappa\le\sqrt2\pi/8$ and gives physical gap $>1/94$. The thin argument gives both normalized gaps at least $1/30$ for $e^{-\kappa^2}\le13/32$, with stronger bounds tending to one as $\kappa\to\infty$. These end-regime arguments do not remove the intermediate finite certificate from the all-radius proof.

## Stronger bounds and related notes

| Material | Result or purpose |
| --- | --- |
| [F11 supplement](asymptotic/f11_cylinder.pdf), [source](asymptotic/f11_cylinder.tex), [guide](asymptotic/README.md) | For both **absolute** gaps, the exact frozen F11 coefficient $\gamma=0.2416561893138948096\ldots$ holds for $0<\kappa\le0.357$; the bound exceeds $6/25$ for $0<\kappa\le0.3865$. The finite F11 witness is replayed separately. |
| [Few-particle supplement](few_particles/few_particles.pdf) | All-radius normalized bounds $0.51$ for $N=3$ and $0.02$ for $N=4$, with a second determinant reconstruction. |
| [Three-particle hand proof](three_particles/threebody.pdf) | A separate all-radius normalized bound $0.27$ for exactly three fermions. |
| [Limitation note](limitation/obstruction.pdf) | An obstruction to a specified separation of trimer stars, diagonal prices, and spectator energy; it is not an impossibility theorem for other proof methods. |
| [Hand-reduction archive guide](../cylinder_hand_reduction/ARCHIVE_GUIDE.md) | Alternative, more transparent middle constructions with a weaker $10^{-4}$ fallback constant; both remain computer-assisted. |

The [calculator](examples.py) evaluates certified bounds at requested inverse radii, for example `python3 -B examples.py 0.35 4/5 1 3/2 2`. The fuller regime table and analytic interpolating lower bounds are in [REPORT.md](REPORT.md).

## Reproduction

From the repository root:

```sh
python3 scripts/verify_all.py fermion_cylinder
```

The group target is `cylinder`. The [repository cylinder verification guide](../../verification/cylinder/README.md) specifies wrapper coverage and current replay records.

For standalone use, run in this directory with Python 3.10 or newer and assertions enabled. The main verifier alone supports Python 3.9. All supplied checkers use the standard library.

```sh
sha256sum --check SHA256SUMS
python3 -B verify.py
python3 -B asymptotic/verify_asymptotic.py
```

To replay the proof checks, supplements, and the supplied independent arithmetic audits together:

```sh
python3 -B run_all.py
```

The exact checks are distinct from the high-precision diagnostic in [independent/new_audit.md](independent/new_audit.md). The supplied [verification.txt](verification.txt), [F11 transcript](asymptotic/verification.log), and other logs are historical package records. The analytic reductions, physical constraints, and infinite tails remain mathematical obligations described by the sources; arithmetic replay alone is not a complete independent review of them. Each standalone LaTeX source can be built with two passes of pdfLaTeX.

## Provenance, preservation, and licenses

This is an AI-assisted research draft dated 15 December 2026. The sources credit Alexander Seidel and Xiang Tang's spectator work, its planar two-field construction, and quartet trace. The F11 input has its own preserved [attribution](asymptotic/f11/ATTRIBUTION.md) and [MIT](asymptotic/f11/LICENSE-MIT) and [CC BY 4.0](asymptotic/f11/LICENSE-CC-BY-4.0) notices. See also the repository [provenance](../../PROVENANCE.md) and [AI-assistance](../../AI_ASSISTANCE.md) statements. No completed independent human peer review or proof-assistant certification is asserted here.

The original package files and internal [SHA256SUMS](SHA256SUMS) retain their bytes. This added guide is outside that internal manifest and is covered by the repository inventory and root checksum manifest. Project software is under [MIT](../../LICENSE-MIT); original research documents and supporting data are under [CC BY 4.0](../../LICENSE-CC-BY-4.0), subject to [LICENSE.md](../../LICENSE.md) and any component-specific notices.
