# Analytic bosonic Laughlin gap proof

- [bosonic_laughlin_gap.pdf](bosonic_laughlin_gap.pdf): current reading copy: one disclosure cover followed by the original 23 mathematical pages.
- [bosonic_laughlin_gap.tex](bosonic_laughlin_gap.tex): the matching self-contained source.

The original source was supplied as `Bosonic-Laughlin-gap-improved-1.tex`, with SHA256 `cb3aa9a68fc24b9252db077fa9863ef9e4419ee40a2fe8191a07e2a3433da622`. The current source adds a marked disclosure cover only; removing that block restores the original bytes exactly. The PDF is compiled from the current source. Original and current hashes and build checks are recorded in [verification/disclosure_update.json](../../verification/disclosure_update.json). The original mathematical text and printed pagination are retained.

## AI assistance and status

The proof draft supplied by Xiang Tang was developed with substantial AI assistance, including proof development and writing. His tool/model is **Astra 6.2 Ultra**. ChatGPT (OpenAI) separately assisted the associated research, mathematical review, companion materials, and archive preparation. [AI_ASSISTANCE.md](../../AI_ASSISTANCE.md) describes the known division of roles and the limits of the record.

This is the current bosonic proof manuscript within a research snapshot, not the final author-edited joint paper. Its analytic form is intended for direct human checking; this does not assert discovery without AI or completion of an independent human review.

## Results and reading guide

With unit coefficient per unordered-pair contact projector, the manuscript proves a planar lower bound of `gamma=86493971/1025024000 = 0.0843823861...`, uniformly in particle number and angular momentum.

- **Sections II-III:** pair extraction, physical compatibility, positive spectator forms, coherent occupation, and the planar scalar identity.
- **Sections IV-V:** spherical recoupling and transfer of the planar bound to large flux, with estimates uniform in particle number.
- **Section VI:** direct small-sphere bounds and a common explicit positive lower bound for all particle numbers and fluxes.
- **Appendix A:** explicit thresholds, giving `1/60` at `d>=10^9` and `gamma-1/1000>1/12` at `d>=2^37`.
- **Appendix B:** the earlier level-eight construction for comparison.

At Laughlin flux `d=2(N-1)`, the zero mode is unique and the thermodynamic lower limit of the neutral excitation gap is at least `gamma`. The [result index](../../RESULTS.md) gives the full scope and conventions.

## Review and related material

The [spherical audit](../../verification/analytic/bosonic_sphere/bosonic_spherical_audit.txt) records an AI-assisted review of the spherical part of the original pre-disclosure source identified above and its dependence on the previously checked planar scalar certificate. It found no unresolved mathematical gap. Its accompanying arithmetic checks corroborate the analytic derivations.

The [whole-space companion note](../../spectator_formalism/whole_space_corollary/README.md) derives `G_n(1,1)>I/16` on the entire symmetric planar spectator space. It uses a distinct notation for the completed operator and includes the full additional argument. The [computational bosonic package](../computational/README.md) provides the stronger physical planar bound `0.2739296...` through an exact computational certificate.

## Compile

Use a standard LaTeX installation with pdfLaTeX and the packages requested in the source preamble, including the Latin Modern typewriter fonts used on the disclosure cover, `mathpazo`, `amsmath`, `amssymb`, `amsthm`, `mathtools`, `geometry`, `microtype`, `booktabs`, `array`, `xcolor`, `fancyhdr`, `titlesec`, `tikz`, `caption`, and `hyperref`.

From this directory, run:

```sh
pdflatex -interaction=nonstopmode -halt-on-error bosonic_laughlin_gap.tex
pdflatex -interaction=nonstopmode -halt-on-error bosonic_laughlin_gap.tex
```

The bibliography and graphics are contained in the source; no external bibliography, image, or data file is required. The proof does not depend on an SDP output or a numerical matrix certificate.
