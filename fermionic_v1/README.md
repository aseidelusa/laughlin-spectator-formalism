# Fermionic V1 materials: reading guide and AI assistance

## New independent analytic cylinder proof

The [zero-mode transport package](cylinder_zero_mode/README.md) and its [coverage note](cylinder_zero_mode/RANGE_COROLLARY.pdf) prove `Hhat_N >= Q_N/M` and `H_N^2 >= (Lambda_F(kappa)/M) H_N` for every `kappa>0`, finite `N>=2`, and total momentum. Here `M=M(3/4)` is explicitly defined and independent of particle number and circumference; it is extremely large. The original proof is preserved alongside the preceding criterion and obstruction note.

The transport range begins at `sqrt(log(4/3))`, overlapping the independently analytic wide-cylinder range ending at `sqrt(2)*pi/8`. The wide branch retains the physical coefficient above `1/94`. This closes the qualitative hand-checkable cylinder argument without the archived middle-interval matrix certificates. The stronger `1/100` result below retains its computer-assisted proof.

The fermionic materials include the original two uniform planar proofs with slim hand worksheets, a compact rational plane-and-sphere manuscript under partial review, stronger planar bounds supported by exact computational certificates, and the full infinite-cylinder proof at every circumference. The new zero-mode transport package supplies an independent hand-checkable cylinder proof at every circumference, with an explicit but much smaller constant. The preceding reduction is retained as historical supplementary research. The research and documentation used substantial AI assistance, including the ChatGPT (OpenAI) collaboration, in mathematical exploration, certificate and code development, verification, exposition, and review. [AI_ASSISTANCE.md](../AI_ASSISTANCE.md) records the known roles and the limits of the model history.

## Human-checkable planar proofs

Start with the [merged reading copy](analytic/Fermionic_V1_Human_Checkable_Proofs.pdf) and [matching self-contained LaTeX source](analytic/Fermionic_V1_Human_Checkable_Proofs.tex). Section 1 and Appendix A give the two-field proof with `c > 1/94`; Section 2 and Appendix B give the seven-field proof with `c > 1/50` and retained `3 D_N/20`. Appendix C records the optional two-field `D_N/14` refinement. The [analytic package guide](analytic/README.md) links the original source/PDF pairs and exact-check programs.

The merged document is a research reading copy, not the final joint manuscript. Its finite arithmetic inputs are printed in full. The original two proof packages retain their source bytes and checksum manifests; the [new verification record](../verification/analytic/fermionic_v1_planar/README.md) describes the packaged checks and the scope of the AI-assisted review. Neither planar argument imports a spherical result or a larger SDP certificate.

## Full infinite-cylinder interaction at every circumference

The [cylinder package](cylinder/README.md) proves

$$
H^2\succeq\frac{\Lambda_F(\kappa)}{100}H,
\qquad
\widehat H^2\succeq\frac1{100}\widehat H
$$

for every $\kappa>0$ and every finite $N\ge2$ on the full orbital lattice $\mathbb Z$, also in each total momentum sector. The circumference is $2\pi/\kappa$ in units of magnetic length one. The physical interaction keeps every Gaussian hopping term and is normalized to unit planar two-particle energy; $\Lambda_F$ is its exact cylinder two-particle gap. The coefficient-one Hamiltonian $\widehat H$ uses one range projector per unordered pair, normalizing the two pair-momentum parities separately. See the [report](cylinder/REPORT.md) and [result index](../RESULTS.md#cylinder-normalization-and-scope) for the explicit formulas.

The [main proof](cylinder/fermion_cylinder.pdf) and matching [LaTeX source](cylinder/fermion_cylinder.tex) give a **computer-assisted all-circumference argument**. The finite quartet and intermediate-interval certificates accompany analytic reductions and tail estimates. The 56 supplied files are preserved, including the exact verifier, F11 wide-cylinder transfer, few-particle improvements, limitation note, coefficient data, attribution, journals, and historical logs. The [fresh verification record](../verification/cylinder/README.md) records successful main and F11 replays and states which supplemental checks remain historical.

The gap is above the entire zero-mode space on the infinite axis. This earlier theorem is stated on the infinite lattice. The new continuation specifies its finite-box coercivity separately; no particular infinite-particle representation or torus theorem is added. The stated constants do not assert a gap on the whole auxiliary spectator space.

## Supplementary reduction of the intermediate comparison

The later [reduction package](cylinder_hand_reduction/ARCHIVE_GUIDE.md) supplies two replacements for the comparison on $0.70\le\kappa\le0.95$, retaining the original quartet estimate, analytic tails, and outer regimes. Its [proof](cylinder_hand_reduction/reduction.pdf), [source](cylinder_hand_reduction/reduction.tex), and [arithmetic worksheet](cylinder_hand_reduction/worksheet.pdf) reduce the shape of the intermediate certificate. One construction still requires 122 matrices of order 18; the other requires 2,484 scalar row inequalities involving 18,078 triangular entries. **Both remain computer-assisted.**

Together with the original outer proofs, either replacement gives the weaker uniform physical bound $10^{-4}\Lambda_F(\kappa)$ and projector bound $10^{-4}$. The original $1/100$ theorem remains available. The new zero-mode transport proof independently establishes positivity throughout this interval; these earlier comparisons retain their original computational status.

All 64 supplied files, including the original README, baseline archive, positive certificates, scoped obstruction notes, and logs, are preserved. The repository adds an [archive guide](cylinder_hand_reduction/ARCHIVE_GUIDE.md). The [fresh verification record](../verification/cylinder/README.md) reports successful one-star and pair replays. The negative tests exclude specified simplification methods; they do not imply a general impossibility of a hand proof or a failure of the physical gap.

## Compact rational plane-and-sphere progress

The [new manuscript](compact_rational/Spectator_Estimates_Plane_and_Sphere.pdf) reports `H_N^2 >= gamma H_N + D_N/3` with `gamma > 1/16` in a short calculation and `gamma > 19/100` in an extended calculation. It also treats sufficiently large spheres. See the [reading guide](compact_rational/README.md) for the exact coefficients and scope.

This addition has **partial review status**. The scalar budgets and five tail margins agree with exact arithmetic; the full 33/135 pivot calculations have not been replayed, and the source/verifier named in the PDF are not yet included. Its compact matrix certificate should not be confused with the much smaller hand worksheets above. The original planar proofs remain the first reading recommendation and are preserved unchanged.

The [review note](compact_rational/REVIEW.md) explains the physical contact quotient, the spherical transfer, and the remaining verification work. The [limited-check folder](../verification/compact_rational/fermionic_v1/README.md) contains a reproducible scalar check with an explicit statement of what it does not verify.

## Computational overview

The [two-certificate memorandum](overview/Fermionic_V1_Two_Certificate_Memorandum.pdf) explains the smaller and stronger witnesses and their common framework. Its matching source and PDF now include a separate disclosure cover. The original scientific text, November date, and printed page numbering are retained. Earlier literature comparisons and suggestions for manuscript organization remain historical; [RESULTS.md](../RESULTS.md) records the scope of this snapshot.

## Preserved computational package

Use the [computational guide](computational/README.md) for the original reports, witnesses, and verifiers. The [compact-bound report](computational/fermionic_v1_compact_bound_report.pdf) is retained as supplied, with `report.tex` in the same package. This guide supplies an AI-assistance notice without editing the imported files.

All 39 original files in `computational/`, including the report, source, internal checksums, discovery records, and historical verification outputs, retain their exact bytes. A missing AI notice in an imported report or source is not a claim that it was produced without AI. Read or redistribute the historical report with this guide and the root disclosure.

The exact tools/models used for every calculation or passage are not consistently established. This guide does not infer precise versions from informal model names or assign all fermionic work to Astra 6.2 Ultra.

## Verification status

The exact certificate runs establish the specific arithmetic claims recorded in [verification/](../verification/README.md); the analytic reductions and tail/transfer estimates are part of the written proof. The review records are AI-assisted and do not establish completed independent human review or formal proof-assistant certification. [PROVENANCE.md](../PROVENANCE.md) explains the relationship among original sources, current reading editions, and historical evidence.
