# Large-radius transfer of the F11 gap

**Proved.** For both the standard full fermionic V1 cylinder Hamiltonian and the coefficient-one-per-pair projector Hamiltonian, uniformly in all finite particle numbers, the gap is at least the exact F11 constant on 0 < κ ≤ 0.357. It exceeds 6/25 on 0 < κ ≤ 0.3865. The circumference is 2π/κ in magnetic-length units. The supplied theorem covers the infinite orbital lattice. Both endpoints are sufficient thresholds.

The manuscript is `f11_cylinder.tex` with reading copy `f11_cylinder.pdf`. Its only prior finite mathematical input is F11 from the frozen v0.4-draft repository. The four files under `f11/` are byte-for-byte copies of its minimum independent verification set. The cylinder comparison uses exact normal-order vacuum compression, a finite sampled quartet, and a scalar Pauli estimate that remains uniform in the number of spectators.

Run `python3 verify_asymptotic.py` with Python 3.10 or newer and assertions enabled. The frozen checker needs `int.bit_count`. The script verifies the release witness hash, replays every frozen positivity and kernel check in a temporary working directory, and checks the new two-interval arithmetic. The verifier uses only the standard library. The rational arithmetic is independent of the main cylinder verifier. `verification.log` records the actual replay. `frame.py` implements the 26-step Laguerre recurrence used in the proof.

The exact rational in the checker begins $0.2416561893138948096\ldots$. The original verifier also prints a binary floating-point approximation, displayed as 0.24165618931389482. All inequalities compare the rational directly.

## Checkpoints, 15 December 2026 UTC

- 15:32:40. Opened the release F11 report, exact source and quartet comparisons, witness, and verifier.
- 15:34:10. Established the finite local comparison through near-identity Gram transport, the exact intrinsic moment comparison, and a particle-number independent Pauli tail. Replayed the frozen witness from copied files.
- 15:39:38. Replaced finite inverse bounds by exact vacuum compression of a contracted packet family. This preserved the singleton coefficient and allowed the quartic frame defect to be paid directly by the double contact.
- 15:42:54. Completed the one-Laguerre-polynomial frame estimate on both widths. Built the six-page account and replayed the exact endpoint tests.

No optimality of the inverse-radius cutoffs is claimed.
