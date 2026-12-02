# Spherical bosonic proof audit

The [audit record](bosonic_spherical_audit.txt) summarizes the mathematical review of the spherical zero-mode statement, Sections IV–VI, Appendix A, and their assembly into Theorem 1. No unresolved mathematical gap was found in that review. The spherical argument uses the previously checked planar scalar certificate.

The review concerns the original `Bosonic-Laughlin-gap-improved-1.tex`, before the disclosure cover was added. The current [bosonic_laughlin_gap.tex](../../../bosonic_v0/analytic/bosonic_laughlin_gap.tex) retains that exact scientific text with marked disclosure front matter. Removing the marked block restores the original source bytes; the [editorial-preservation record](../../disclosure_update.json) connects the two versions. Source paths in the audit notes refer to the audited pre-disclosure version; the original filename remains in the retained JSON record. The original audited SHA256 is:

```text
cb3aa9a68fc24b9252db077fa9863ef9e4419ee40a2fe8191a07e2a3433da622
```

## Mathematical review

- [Recoupling and occupation](recoupling_audit.txt): pair extraction, physical selection rule, exchange coefficients, coherent-state coefficients, and occupation bounds uniform in particle number.
- [Uniform transfer](transfer_audit.txt): truncation order, weighted error budget, spectral conclusion, and passage to Laughlin flux.
- [Explicit thresholds](threshold_audit.txt): spin–oscillator comparison, analytic tails, coherent ratios, and the flux thresholds `10^9` and `2^37`.
- [Finite spheres](finite_audit.txt): zero modes, small spheres, high occupation, integral-lattice bound, and the all-flux positive constant.

These are AI-assisted mathematical reviews, accompanied by exact arithmetic checks. The proofs of the full parameter ranges are the analytic arguments in the manuscript. The records do not claim formal proof-assistant verification or external peer review.

## Optional arithmetic cross-checks

The retained outputs are `recoupling_exact_checks.json`, `finite_checks.json`, `threshold_arithmetic.json`, and `transfer_exact_checks.json`. The first two have accompanying replay scripts. The latter two record exact calculations from the audit; separate replay scripts were not retained for those calculations.

The scripts require Python 3 and SymPy; the original runs used SymPy 1.14.0. They do not use an SDP solver or access the network. From the extracted archive root:

```sh
python3 verification/analytic/bosonic_sphere/check_recoupling.py
python3 verification/analytic/bosonic_sphere/finite_checks.py
```

Both print their results without changing the archived evidence. To retain a new result, add `--output` followed by a path that does not already exist, for example:

```sh
python3 verification/analytic/bosonic_sphere/finite_checks.py --output finite_checks_rerun.json
```

Run without Python optimization (`-O`), since the checks use assertions. The scripts reject optimized execution and existing output paths. The elapsed time in a recoupling rerun is expected to differ from the archived result.

### Packaging changes

The mathematics and parameter ranges are unchanged. During archive preparation, the fixed output path in `check_recoupling.py` and the automatic overwrite in `finite_checks.py` were replaced with stdout-only defaults and an optional new-file output argument. An execution guard prevents assertion checks from being disabled. Both scripts were replayed from a separate working directory; all exact results matched the archived evidence, and existing output paths were rejected. The original JSON evidence is unchanged. The only edits to the five audit notes replace their source-file references with `bosonic_v0/analytic/bosonic_laughlin_gap.tex`.

The later AI-disclosure revision does not edit those audit notes or exact outputs. The ChatGPT-assisted review is one part of the broader provenance described in [AI_ASSISTANCE.md](../../../AI_ASSISTANCE.md); it does not establish completed independent human checking.
