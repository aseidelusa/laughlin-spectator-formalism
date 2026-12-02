# Analytic bosonic Laughlin gap proof

- [bosonic_laughlin_gap.pdf](bosonic_laughlin_gap.pdf): current 23-page reading copy.
- [bosonic_laughlin_gap.tex](bosonic_laughlin_gap.tex): the matching self-contained source.

The source was supplied as `Bosonic-Laughlin-gap-improved-1.tex` and is reproduced here without content changes. Its SHA256 is `cb3aa9a68fc24b9252db077fa9863ef9e4419ee40a2fe8191a07e2a3433da622`. The PDF is compiled from this exact source.

## Results and reading guide

With unit coefficient per unordered-pair contact projector, the manuscript proves a planar lower bound of `gamma=86493971/1025024000 = 0.0843823861...`, uniformly in particle number and angular momentum.

- **Sections II-III:** pair extraction, physical compatibility, positive spectator forms, coherent occupation, and the planar scalar identity.
- **Sections IV-V:** spherical recoupling and transfer of the planar bound to large flux, with estimates uniform in particle number.
- **Section VI:** direct small-sphere bounds and a common explicit positive lower bound for all particle numbers and fluxes.
- **Appendix A:** explicit thresholds, giving `1/60` at `d>=10^9` and `gamma-1/1000>1/12` at `d>=2^37`.
- **Appendix B:** the earlier level-eight construction for comparison.

At Laughlin flux `d=2(N-1)`, the zero mode is unique and the thermodynamic lower limit of the neutral excitation gap is at least `gamma`. The [result index](../../RESULTS.md) gives the full scope and conventions.

## Review and related material

The [spherical audit](../../verification/analytic/bosonic_sphere/bosonic_spherical_audit.txt) reviews the spherical part of this exact source and its dependence on the previously checked planar scalar certificate. It found no unresolved mathematical gap. Its accompanying arithmetic checks corroborate the analytic derivations.

The [whole-space companion note](../../spectator_formalism/whole_space_corollary/README.md) derives `G_n(1,1)>I/16` on the entire symmetric planar spectator space. It uses a distinct notation for the completed operator and includes the full additional argument. The [computational bosonic package](../computational/README.md) provides the stronger physical planar bound `0.2739296...` through an exact computational certificate.

## Compile

Use a standard LaTeX installation with pdfLaTeX and the packages requested in the source preamble, including `mathpazo`, `amsmath`, `amssymb`, `amsthm`, `mathtools`, `geometry`, `microtype`, `booktabs`, `array`, `xcolor`, `fancyhdr`, `titlesec`, `tikz`, `caption`, and `hyperref`.

From this directory, run:

```sh
pdflatex -interaction=nonstopmode -halt-on-error bosonic_laughlin_gap.tex
pdflatex -interaction=nonstopmode -halt-on-error bosonic_laughlin_gap.tex
```

The bibliography and graphics are contained in the source; no external bibliography, image, or data file is required. The proof does not depend on an SDP output or a numerical matrix certificate.
