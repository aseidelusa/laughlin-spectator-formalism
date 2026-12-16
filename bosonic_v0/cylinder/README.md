# Bosonic V0 gap on the infinite cylinder

This is the repository reading guide to the preserved cylinder package. Start with [cylinder.pdf](cylinder.pdf) and its [LaTeX source](cylinder.tex); the supplied [REPORT.md](REPORT.md) gives a fuller overview, and [JOURNAL.md](JOURNAL.md) records the development.

## Theorem and normalization

The theorem concerns the **full** lowest-Landau-level contact interaction on an infinite cylinder, with magnetic length one, circumference $2\pi/\kappa$, all orbitals $j\in\mathbb Z$, every $\kappa>0$, and every finite $N\ge2$. The physical Hilbert space is $\operatorname{Sym}^N\ell^2(\mathbb Z)$, with no cap on orbital occupations. The gap is measured above the entire zero-mode space, also within each total orbital momentum sector.

The physical convention projects $4\pi\delta^{(2)}$ per unordered particle pair and gives unit planar two-particle energy. With **ordered** orbital indices in the annihilator sum,

$$
Q_s=\sum_{i+j=s}e^{-\kappa^2(i-j)^2/4}a_i a_j,
\qquad
H_B=\frac{\kappa}{\sqrt{2\pi}}\sum_s Q_s^\dagger Q_s.
$$

The nonzero pair energy at pair sum $s$ is

$$
L_{B,s}=\sqrt{\frac2\pi}\,\kappa
\sum_{r\equiv s\ (2)}e^{-\kappa^2r^2/2}.
$$

It depends only on the parity of $s$. The exact two-particle gap is the odd-parity value,

$$
\Lambda_B(\kappa)=L_{B,1}
=\sqrt{\frac2\pi}\,\kappa
\sum_{m\in\mathbb Z}e^{-2\kappa^2(m+1/2)^2}.
$$

Giving each interacting pair direction unit energy instead produces one orthogonal range projector per unordered pair:

$$
\widehat H_B=\frac{\kappa}{\sqrt{2\pi}}
\sum_s\frac{Q_s^\dagger Q_s}{L_{B,s}}.
$$

The main theorem proves

$$
H_B^2\succeq\frac{\Lambda_B(\kappa)}{1000}H_B,
\qquad
\widehat H_B^2\succeq\frac1{1000}\widehat H_B.
$$

Thus the physical gap is at least $\Lambda_B(\kappa)/1000$, while the projector gap is at least $1/1000$, uniformly in $N$ and circumference. The physical scale tends to one as $\kappa\downarrow0$ and to $\sqrt{8/\pi}\,\kappa e^{-\kappa^2/2}$ asymptotically as $\kappa\to\infty$. An elementary physical lower bound is $\sqrt{1+\kappa^2}\,e^{-\kappa^2/2}/1000$. For the bare operator $\sum_sQ_s^\dagger Q_s$, multiply physical gap bounds by $\sqrt{2\pi}/\kappa$. These statements and the common-kernel identification are in the theorem and Section 1 of [cylinder.tex](cylinder.tex).

The proof uses compatibility identities satisfied by physically extracted states. It makes no coercivity claim on the entire auxiliary spectator space. Finite orbital windows with edges and a chosen infinite-particle representation are outside the theorem's scope.

## Reading the proof

| Part of the manuscript | Role |
| --- | --- |
| Sections 1–2 | Fix both normalizations; derive exact sampled exchange and occupation identities, including the absent first physical moment. |
| Section 3, $\kappa^2\le1.456$ | Use a degree-six polynomial and analytic Poisson bounds to control the full oscillator sum. |
| Section 4, $e^{-\kappa^2}\le7/30$ | Rescale the pair insertion, use occupation estimates, and check scalar rows and one four-by-four comparison with analytic Gaussian tails. |
| Section 5 | Establish overlap of the two regimes and transfer their estimates on the common zero-mode complement. |

**The argument is presented for direct hand checking.** Its coefficient tables, scalar estimates, and tail bounds are printed in the manuscript. The exact-arithmetic script is an optional replay of this arithmetic; acceptance of the proof requires no unprinted witness or optimizer. Sampled finite comparisons do not truncate the interaction or the orbital lattice.

## Reproduction

From the repository root, the wrapper target is:

```sh
python3 scripts/verify_all.py boson_cylinder
```

The group target `cylinder` includes the related cylinder packages. See the [repository cylinder verification guide](../../verification/cylinder/README.md) for its coverage and current replay records.

For a standalone replay, use Python 3.8 or newer with assertions enabled, and run in this directory:

```sh
sha256sum --check SHA256SUMS
python3 -I -B verify.py
```

The checker uses only the Python standard library. The supplied [verification.txt](verification.txt) is the package's original transcript. To rebuild its reading copy with a suitable LaTeX installation, run `pdflatex -interaction=nonstopmode -halt-on-error cylinder.tex` twice.

## Provenance, preservation, and licenses

This is an AI-assisted research draft dated 15 December 2026. The source credits the Seidel–Tang spectator construction and the coherent-occupation observation attributed to the note curated by Xin Shen; its references and [REPORT.md](REPORT.md) give the source details. The repository's [provenance record](../../PROVENANCE.md) and [AI-assistance statement](../../AI_ASSISTANCE.md) provide the wider context. Arithmetic replay and the supplied review records do not constitute a complete independent mathematical review or proof-assistant certification.

The imported sources, PDF, report, journal, checker, and transcript retain their original bytes. Their original [SHA256SUMS](SHA256SUMS) excludes this added reading guide; the repository inventory and root checksum manifest cover the guide. Project code is under [MIT](../../LICENSE-MIT), and original research documents and supporting data are under [CC BY 4.0](../../LICENSE-CC-BY-4.0), subject to the [license scope and separate notices](../../LICENSE.md).
