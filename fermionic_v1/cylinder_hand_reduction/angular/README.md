# Limitation of scalar oscillator reductions

[Proof](angular.pdf) · [LaTeX](angular.tex) · [Witness](witness.json) · [Replay](verification.log)

At \(\kappa=23/25\), keep the existing three emission arrays. Give all three fields an arbitrary common nonnegative weight \(\tau\) and free bare amplitudes. Allow arbitrary star Gram matrices and the ordinary diagonal Pauli payment. Even with zero gap reserved, on the physical trimer space the remainder cannot be written as a sum of a nonnegative orbital diagonal, nonnegative single Hermite squares of any orders and positive blocks on \(\{2,4\},\{5,7,8\},\{7,8,9\},\{5,9\}\). All four blocks can participate. This is an exact limitation on the proposed simplification. Other positive decompositions remain possible. The all-circumference theorem is unaffected.

The signed test on \(|X|\le22\) gives a short quantitative decision rule. Let \(\eta_0,\eta_1\) be extra parity budgets and let \(M\) be the entrywise absolute sum inside that window of any additional trimer remainder across the three residues. Then
\[
 0.7171950857\,\eta_0+0.2828049143\,\eta_1+M>(384+40\tau)10^{-6}.
\]
A tail adjustment outside that window alone cannot close this argument. The bound applies to either the exact aliases or the five retained harmonics.

## Replay

From this directory run the following command with standard Python 3.10+ and assertions enabled.

~~~sh
python3 -B obstruction.py
~~~

The script reads the supplied cylinder package at ../../fermion_cylinder. Pass a different path to that package as the first argument if necessary. The only dependencies are that package's checks/arith.py, checks/read_data.py, checks/data.json and checks/middle.py, plus this directory's asymptote.py, finite.py and witness.json. The solver used during discovery has no role in verification. The obstruction is computer-assisted. Its proof uses no external spectral result.

## Research log on 15 December 2026 UTC

- 19:20–19:24. Read the original exchange, field, star and omitted alias formulas. Investigated writing the corrected physical trimer as scalar oscillator squares. Optimizing the stars directly suggested searching for a signed linear functional on the moment subspace.
- 19:24–19:29. Found candidate witnesses after allowing variable bare amplitudes. Checking only low orders led to false candidates at higher orders. Added cutting planes for the oscillatory and near-nodal high Hermite samples, with separate even and odd phases.
- 19:29–19:34. Verified the first obstruction on \(|X|\le17\), including all Hermite orders, unrestricted stars, all three fields and three mixed blocks. Checked that all vectors in the compressed subspace arise from finite three-fermion states.
- 19:34–19:41. Searched for a stronger test allowing the coupled low channels \(2,4\). Enlarged the support to \(|X|\le22\) and improved the error bound on high orders by retaining the third correction to the oscillator equation. Verified this version with several pairwise couplings.
- 19:41–19:43. Found and checked the combined functional. The initial derivative of the odd comparison solution includes the small correction \(1/(4\nu^3)\). The exact low-order test reaches order 590001, overlapping the uniform high-order estimate at frequency 1080. Compiled the proof and compared its parameters to the replay.

The search/ directory contains optional exploratory code and earlier candidates. It is unnecessary for the proof or its replay. The file search/combine.py records the numerical search for the final combined witness. A floating-point attempt allowing a complete four-dimensional block on \(\{5,7,8,9\}\) failed. This provides no obstruction or certificate for that larger construction.

A small additional check in escape.py shows why the signed test permits some simple changes of basis. On either nonzero residue the square of the difference between orders 2 and 6 has pairing strictly between −0.426774 and −0.426770. Its inclusion in a successful decomposition is still open. The two full runs gave identical arithmetic outputs, and the extra check passed at 19:44 UTC.
