# Whole-space bound for the bosonic spectator operator

This companion note proves, for every number of bosonic spectators and on the entire symmetric planar spectator space,

\[
G_n(1,1)\ge
\frac{5107382493579}{81614303899520}I+
\frac{4303025817363891}{5969503370936320}V
>\frac1{16}I.
\]

Here `V` is the spectator contact interaction. The uniform margin above `I/16` is exactly `6488499859/81614303899520`.

## Files

- [whole_space_corollary.pdf](whole_space_corollary.pdf): six-page reading copy.
- [whole_space_corollary.tex](whole_space_corollary.tex): matching, self-contained LaTeX source.

The intended location of these files and this README is `spectator_formalism/whole_space_corollary/` in the research archive.

## Relation to the manuscript

The scalar weights are those of Lemma 7 in Section III.C of the [current analytic manuscript](../../bosonic_v0/analytic/bosonic_laughlin_gap.pdf), *The bosonic Laughlin gap on the plane and the sphere: A spectator approach to the contact Hamiltonian*.

The note supplies the whole-space extension and the comparison with the original completion. It includes the positive partial-symmetrizer forms, the coherent occupation estimate, the complete Newton and residual coefficient table, the raw Gram identity, and the physical restriction. The whole-space corollary is an additional deduction, not a statement already printed in that manuscript.

The main manuscript denotes the raw Gram operator by `G_n = BB*`. This note calls it `bar H_n` and reserves `G_n(lambda,1)` for the completed family. The distinction matters: the raw Gram operator has reconstruction nullvectors, while the completed operator has the strictly positive bound above.

On the physical extraction space, the auxiliary penalties vanish and the original physical gap `86493971/1025024000 = 0.0843823861... > 1/12` is retained. The proposed whole-space half-gap remains open. The separate computational `0.2739296...` bound concerns the physical planar Hamiltonian.

## Verification and compilation

Verification of the note is analytic. The displayed finite rational coefficients can be checked from the factored polynomial; no SDP, matrix certificate, or verification program is a proof input.

Compile with a standard LaTeX installation providing `geometry`, `amsmath`, `amssymb`, `amsthm`, `booktabs`, and `hyperref`:

```sh
pdflatex -interaction=nonstopmode -halt-on-error whole_space_corollary.tex
pdflatex -interaction=nonstopmode -halt-on-error whole_space_corollary.tex
```

No external bibliography, image, or data file is needed to build the note. After adding the folder to the research archive, regenerate the archive's root `SHA256SUMS`.
