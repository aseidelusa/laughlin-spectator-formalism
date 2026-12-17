# Reading guide: reductions of the fermionic cylinder comparison

**v0.7 update:** an [independent zero-mode transport proof](../cylinder_zero_mode/README.md) now completes hand-checkable positivity at every circumference. Its [coverage note](../cylinder_zero_mode/RANGE_COROLLARY.pdf) explains the explicit range overlap and normalization. The present package and its historical proof status are retained; the stronger `1/100` result still uses its computational certificates.

This directory is a **supplement to the [all-circumference fermionic cylinder package](../cylinder/README.md)**. It offers two alternative constructions for the middle interval $0.70\le\kappa\le0.95$, together with precise obstructions to several proposed simplifications. The original [README.md](README.md), [reduction.pdf](reduction.pdf), [reduction.tex](reduction.tex), and all supplied certificate files are preserved. This archive guide is an addition.

**The supplement does not strengthen the base gap theorem.** It spends some of the available margin to simplify the intermediate construction, retaining a fallback factor $10^{-4}$. The base package's stronger all-radius factor $1/100$ remains available. Both replacement middle proofs are computer-assisted; a short manual proof over the whole middle interval is still the stated goal.

## Physical scope and normalization

The setting is $\bigwedge^N\ell^2(\mathbb Z)$, every finite $N\ge2$, magnetic length one, and circumference $2\pi/\kappa$. The full interaction and infinite orbital lattice are retained. In the physical convention with unit planar pair energy, set

$$
w(r)=\left(\frac2\pi\right)^{1/4}\kappa^{3/2}r e^{-\kappa^2r^2/4},
\qquad
D_s=\frac1{\sqrt2}\sum_{i+j=s}w(i-j)c_jc_i,
$$

where the orbital sum is ordered. Then

$$
L_s=\sum_{r\equiv s\ (2)}w(r)^2,
\qquad H=\sum_sD_s^\dagger D_s,
\qquad \widehat H=\sum_s\frac{D_s^\dagger D_s}{L_s}.
$$

Thus $\widehat H$ has one orthogonal range projector per unordered pair. The exact two-particle physical gap is

$$
\Lambda_F(\kappa)=L_0
=8\sqrt{\frac2\pi}\,\kappa^3\sum_{j\ge1}j^2e^{-2\kappa^2j^2}.
$$

Let $J=\sum_sL_sD_s^\dagger D_s$ and $D=\sum_{r,s}(D_rD_s)^\dagger(D_rD_s)$, the ordered disjoint-pair term. On the closed middle interval, the larger-margin two-coordinate construction gives

$$
H^2\succeq10^{-4}J+0.0008H+0.025D,
$$

and the single-star construction gives $H^2\succeq10^{-4}J+0.00016H+0.07D$. Either replacement, **together with the inherited outer-regime proofs**, gives

$$
H^2\succeq10^{-4}\Lambda_F(\kappa)H,
\qquad \widehat H^2\succeq10^{-4}\widehat H
\qquad(\kappa>0).
$$

These are gaps above the full physical zero-mode space, also respecting total orbital momentum. The physical moment constraints remain in force. Neither a finite-edge gap nor coercivity on the entire auxiliary spectator space is claimed. The finite heads in the certificates are accompanied by analytic infinite-tail estimates; they are not orbital truncations of the Hamiltonian. See Sections 1–2 of [reduction.tex](reduction.tex).

## How the reductions fit together

The new constructions inherit the sampled field identities, joint quartet estimate, analytic tail lemma, and outer intervals from the supplied baseline proof. They replace its middle positivity witness. The [baseline/](baseline/) directory preserves that dependency snapshot, including [the original ZIP](baseline/fermion-cylinder-gap.zip); the accompanying main package is under [../cylinder/](../cylinder/README.md).

| Construction | What becomes simpler | Finite arithmetic that remains |
| --- | --- | --- |
| Section 3, [one/single.json](one/single.json) | One odd star, affine in $\kappa$, on seven positive differences; 28 nonzero diagonal controls plus a uniform pad. | 122 matrices of order 18, with the continuous-interval interpolation and tail bounds. |
| Section 4, [pairs/compact.json](pairs/compact.json) | One even and two odd stars per control row; a triangular basis using at most five earlier sites; two-coordinate squares and shared distance-two occupation prices. | 2,484 scalar row inequalities involving 18,078 triangular entries. |
| [pairs/data.json](pairs/data.json) | The same basis and test sizes, with a larger final margin. | The same row tests; the supplied [audit](pairs/audit.md) explains their analytic and arithmetic dependencies. |

The two-coordinate method keeps the free second and fourth moments and uses at most $0.045D$ to pay the paired occupation prices. The normalization comparison uses weighted Cauchy–Schwarz on the range of the physical Hamiltonian; it does not assume that inverse pair weights preserve physical moment constraints. Section 5 specifies the interpolation and error accounting.

The [one-page worksheet](worksheet.pdf) and [printed-table checker](printed.py) help the reader track the construction. They do not replace its full finite arithmetic. Section 7 identifies the remaining task: short uniform estimates for the three compressed comparisons and the two parity budgets.

## What the obstruction results do and do not say

The negative results concern explicitly specified proof classes. For example, the original [separated-price obstruction](baseline/obstruction.pdf) concerns trimer stars paid by diagonal prices and spectator energy at $e^{-\kappa^2}=1/2$. The [support note](dual/support.pdf) concerns the fixed emissions and payment rule at $\kappa=0.70$; Section 6 treats particular small-block, Schur-order, and weight constructions. The [angular note](angular/angular.pdf) tests a specified oscillator reduction at $\kappa=0.92$.

These results neither rule out a general hand proof nor exclude different bases, occupation payments, or uses of the joint fields. Their witnesses and checkers are useful constraints on further simplification. The [original README](README.md) provides a more detailed map of the individual statements.

## Reproduction

From the repository root:

```sh
python3 scripts/verify_all.py fermion_cylinder_reduction
```

The group target is `cylinder`. Consult the [repository cylinder verification guide](../../verification/cylinder/README.md) for wrapper coverage and current run status; the supplied [verification.txt](verification.txt) is the original package transcript.

For standalone use, run in this directory with assertions enabled. The original package specifies Python 3.14 or a compatible Python 3 and uses only the standard library. No optimizer or network access is needed for replay.

```sh
sha256sum --check SHA256SUMS
python3 -B printed.py
python3 -B verify.py
```

The full verifier includes the supplemental obstruction tests, including the longer all-order oscillator test. For the affirmative replacements and inherited tail check alone:

```sh
python3 -B checks/tail_bounds.py
python3 -B one/check.py
python3 -B pairs/check.py compact.json
python3 -B pairs/check.py
```

These new checks rely on the inherited quartet and outer proofs; they do not replay all of the baseline package. Use the [base package's verification instructions](../cylinder/README.md#reproduction) as well when following the complete dependency chain. Arithmetic replays and historical audit notes do not constitute a complete independent mathematical review or proof-assistant certification.

## Provenance, preservation, and licenses

The preserved research package is dated 15 December 2026 and records its development in [JOURNAL.md](JOURNAL.md). Five inherited check files are supplied unchanged; the original README and baseline snapshot describe their provenance. The repository [provenance](../../PROVENANCE.md) and [AI-assistance](../../AI_ASSISTANCE.md) statements supply the broader context and review limits.

The original [SHA256SUMS](SHA256SUMS) covers the imported files, including the original README, and excludes this added `ARCHIVE_GUIDE.md`. The repository inventory and root checksum manifest cover the new guide. Project software is under [MIT](../../LICENSE-MIT), and original research documents and supporting data are under [CC BY 4.0](../../LICENSE-CC-BY-4.0), subject to the [license scope](../../LICENSE.md) and all preserved component-specific notices.
