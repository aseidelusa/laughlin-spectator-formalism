# Independent audit of the middle-band interpolation

The audit reads the two verbatim data blocks from the integer-data appendix of `../fermion_cylinder.tex`. It uses the Python standard library and imports none of the main verification code. The SHA-256 digest of the two blocks, joined by a newline, was `15af50b79145b9d5f7ea81c62956f6aa51023da14b1b5bb166e95c371994335b`. This version checks the single-interval proof on $[.70,.95]$.

## Reconstruction

* The parser recovers the three intermediate fields, the order-dependent emission coefficients, and the three quadratic control points for the field weight, star Gram and Pauli diagonal. It extends each star by its printed parity, forms its Gram after scaling by $10^{-5}$, and adds two units on every diagonal site through 31. The scalar test sets aside $0.01L_p$ on each parity before subtracting the three allowances.
* Signed Fourier matrices come from the coefficients of the generating function $\exp[-z^2/2+z(u+v)-uv]$. At positive Fourier argument $\sqrt2 z$, the discarded phase for entry $j,k$ is $(-i)^{j+k}$. The trimer center integral has the opposite Fourier sign. In a field of order $t$, the remaining phase of the product is $i^{2t-a-b}$, independent of the two emission orders. Pairing the two signs of each of the first two harmonics gives the real factor $2\Re(e^{-2\pi i lT/3}i^{2t-a-b})$.
* Each null-space column comes from solving the linear system for its three pivot entries by Cramer's rule using the computed Hermites of orders 0, 1 and 3. This checks the printed elimination without inserting its cardinal-polynomial formula. Multiply each column by the prescribed positive exponential.
* The audit inverts the Bernstein collocation matrix by pivoted decimal elimination. For node $j$ and column $i$ its entry is $\binom{60}{i}j^i(60-j)^{60-i}/60^{60}$. This independently checks the indexing and signs in the paper's homogenized Lagrange formula.
* The nodes and interpolated coefficients are rounded down at $10^{-62}$. After flooring each matrix entry at $10^{-12}$ and subtracting $10^{-6}I$, a separate decimal $LDL^{\mathsf T}$ decomposition checks every pivot. The audit also computes $1/\mathrm{Tr}(A^{-1})$ on these shifted matrices as a lower spectral-margin diagnostic.

## Results

All 122 matrices of order 18 passed, giving 2,196 positive pivots in total. For even parity the minimum scalar Bernstein coefficient is $0.000263287936129709$ at index 60. For odd parity the minimum is $0.000338000152489475$ at index 20. The smaller value rounds down to 263 millionths, as printed. The smallest $LDL^{\mathsf T}$ diagonal pivot after the charge was $5.00654296739698\times10^{-7}$ in the $T=1$ fiber at index zero.

The maximum residual of the Bernstein collocation inverse was less than $3.1\times10^{-112}$ at 148 digits. The smallest reciprocal inverse trace among the shifted matrices was $9.55439665130331\times10^{-8}$, also at index zero in the $T=1$ fiber. The analytic entry error is below $2\times10^{-11}$. Eighteen times its sum with the entry rounding allowance is below $3.8\times10^{-10}$, within the stated $10^{-6}$ shift even without this additional reserve.

The audit found no coefficient, sign, multiplicity, or interpolation-index discrepancy. It is a transcription and arithmetic cross-check using high precision. The proof of outward rounding, the infinite Hermite and lattice tails, and the operator-theoretic physical extraction are separate ingredients of the paper. Reproduction uses `python3 -B independent/new_audit.py fermion_cylinder.tex 148` from the parent directory. The retained transcript is `new_audit.log`.
