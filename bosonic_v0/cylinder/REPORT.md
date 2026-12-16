# Bosonic contact gap on the infinite cylinder

**Result.** For every inverse radius $\kappa>0$ and every finite $N\ge2$, the projected bosonic contact Hamiltonian has a gap above the full zero-mode space. One elementary hand-checkable bound is

$$
\operatorname{gap} H_{N,\kappa}
\ \ge\ \frac{\sqrt{1+\kappa^2}}{1000} e^{-\kappa^2/2}.
$$

There is also a bound in terms of the exact two-particle gap,

$$
\operatorname{gap} H_{N,\kappa}\ \ge\ \frac{\Lambda(\kappa)}{1000},
\qquad
\Lambda(\kappa)=\sqrt{\frac2\pi}\,\kappa\sum_{m\in\mathbb Z}e^{-2\kappa^2(m+1/2)^2}.
$$

The function $\Lambda$ tends to one at large radius. At small radius it is asymptotic to $\sqrt{8/\pi}\,\kappa e^{-\kappa^2/2}$. Since equality with $\Lambda$ holds for the gap at $N=2$, the radius dependence of the uniform lower bound is sharp up to a constant factor.

## Which Hamiltonian?

The magnetic length is one, the circumference is $2\pi/\kappa$ and the orbital lattice is all of $\mathbb Z$. The physical convention used here projects $4\pi\delta^{(2)}$ per unordered pair, so that the planar two-particle energy is one. In annihilator notation the ordered sum over indices gives

$$
Q_s=\sum_{i+j=s}e^{-\kappa^2(i-j)^2/4}a_i a_j,\qquad
H=\frac{\kappa}{\sqrt{2\pi}}\sum_s Q_s^\dagger Q_s.
$$

If using the bare sum $\sum_s Q_s^\dagger Q_s$, multiply the physical gap estimates by $\sqrt{2\pi}/\kappa$.

With **one orthogonal projector per unordered pair**, the two parity-dependent eigenvalues are both rescaled to one. For this Hamiltonian the proof gives

$$
\widehat H^2\succeq \tfrac1{1000}\widehat H
$$

independently of both $\kappa$ and $N$. The results hold in each total momentum sector. There is no cap on a single-orbital occupation.

## How to check the proof

Read [the 12-page manuscript](cylinder.pdf) or [the single LaTeX source](cylinder.tex).

1. Section 2 samples the continuous oscillator exchange kernel on each integer triple-momentum lattice. The sampled rank-one forms are positive. Their first moment annihilates every physical extraction by three-particle symmetry.
2. For $\kappa^2\le1.456$, Section 3 uses one degree-six polynomial. The sole negative residual multiplies the absent first moment. A Poisson sum accounts for all Hermite levels and both marker parities. This gives $H^2\succeq (11/10000)H+(3/4)D$, where $D$ sums ordered disjoint contacts. The available coefficient of $H$ tends to $19/245$ as $\kappa\downarrow0$.
3. For $e^{-\kappa^2}\le7/30$, Section 4 rescales the pair insertions to obtain a monomial constraint. Coherent occupation inequalities control the sum over spectators by the repeated and disjoint contacts. Reflection, scalar row bounds and one four-by-four weighted row test cover every triple residue class, with analytic Gaussian tails. In the physical normalization this gives a gap of at least $\sqrt{8/\pi}\,\kappa e^{-\kappa^2/2}/100$.
4. Section 5 checks overlap and compares the three Hamiltonians on their common kernel complement.

All certificate data are printed. For a second check, run the following in this directory with Python 3.8 or newer and a standard LaTeX installation.

~~~sh
python3 -I -B verify.py
pdflatex -interaction=nonstopmode -halt-on-error cylinder.tex
pdflatex -interaction=nonstopmode -halt-on-error cylinder.tex
~~~

[The checker](verify.py) uses rational arithmetic and the Python standard library. It recomputes the polynomial expansions, scalar estimates, occupation constants, residue comparisons and overlap. [Recorded output](verification.txt) and the [research log](JOURNAL.md) accompany it. The analytic reductions are proved in the manuscript. No computation is required to accept the proof.

## Scope and provenance

The argument is complete for the stated physical infinite-cylinder problem. It uses no conjectural spectral input. It gives no conclusion for finite orbital cuts, for a particular infinite-particle representation or for a gap on the entire auxiliary spectator space. This is an AI-assisted research draft. The mathematical audit and exact arithmetic replay do not constitute external peer review or formal verification.

The approach builds on the [supplied Seidel–Tang spectator work](https://github.com/aseidelusa/laughlin-spectator-formalism/releases/tag/v0.4-draft), including its attribution to the coherent-occupation observation in the note curated by Xin Shen. The manuscript cites [Warzel and Young](https://doi.org/10.1007/s00023-022-01210-z) for the orbital convention and [NIST DLMF](https://dlmf.nist.gov/18.18.E28) for Mehler's formula. No spectral conclusion for a truncated interaction is needed.
