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

- [whole_space_corollary.pdf](whole_space_corollary.pdf): one disclosure cover followed by the original six mathematical pages.
- [whole_space_corollary.tex](whole_space_corollary.tex): matching, self-contained LaTeX source.

The intended location of these files and this README is `spectator_formalism/whole_space_corollary/` in the research archive.

## AI assistance and editorial provenance

This note was developed and reviewed in the ChatGPT (OpenAI) collaboration, with substantial AI assistance in the additional derivation and its drafting. The bosonic construction on which it builds came from Xiang Tang's AI-assisted proof draft; his model is recorded as Astra 6.2 Ultra in [AI_ASSISTANCE.md](../../AI_ASSISTANCE.md). Human-checkable refers to the written verification method, not to discovery without AI or completed independent human review.

Only a marked disclosure cover has been added to the original source. Removing that block restores the original bytes. The [editorial-preservation record](../../verification/disclosure_update.json) gives the source/PDF hashes and build checks. The original text and printed page numbers are retained; the earlier scalar-audit evidence remains unchanged.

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
