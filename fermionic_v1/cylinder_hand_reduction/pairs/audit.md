# Audit of the two-coordinate comparison

I reviewed the five-point basis, the simultaneous occupation charges, and the arithmetic in the degree 68 comparison against the all-circumference paper. The replay returned scalar margins 840 and 845 in millionths and strict row surpluses 4996737, 18767715 and 1377025 in trillionths. These figures refer to the data file whose SHA-256 begins with `ba8c324629e85280`. The inherited files for arithmetic, field data, decoding, the middle formulas and tail verification were byte-identical to the originals at the time of review.

## Physical columns

Strip the common Gaussian by multiplying row \(X\) by \(e^{-\kappa^2 X^2/12}\) and normalizing the leading coordinate \(x\) to one. The obligations are the three vanishing moments of orders \(0,1,3\). Order by increasing absolute value. For the self-reflecting fiber use nonnegative indices on the even part and positive indices on the odd part. Each column has a fresh leading row and modifies at most the first five earlier rows, then reflects if appropriate.

* Even columns reproduce the constant by Lagrange interpolation. The coefficient at zero is doubled because every positive index has a reflected partner. The odd moments vanish by symmetry.
* The first odd column at \(3,6,9\), before stripping the Gaussian, is
  \((5e^{-6\kappa^2},-4e^{-15\kappa^2/4},1)\), extended by oddness. The two stripped moments are \(15-24+9=0\) and \(135-864+729=0\). For later columns ordinary interpolation reproduces \(1,p^2\) on at least three previous nodes. The multiplier \(x/p\) turns these into the required first and third moments.
* In residue \(-1\bmod 3\) the first pivots are \(-1,2,-4\). For each pivot \(p\) the two other pivots \(i,j\) give the cubic \((z-i)(z-j)(z+i+j)\) with no quadratic term. Normalizing at \(p\) gives the required cardinal polynomial because the pivot sum is \(-3\). With four or five nodes ordinary interpolation suffices.

The columns are triangular and give respectively \(10,8,18\) independent moment vectors. They span the finite physical moment spaces. The tail lemma needs just positivity there, so its original pivot substitution remains valid outside the cutoff. As a separate check, the integer extraction incidence matrices on \(|X|\le31\) had rank 18 in each residue after removal of nonzero Gaussian row and column factors. I also solved the cardinal systems by rational elimination and compared all 36 Gaussian-stripped columns with the program.

## Charging two occupied sites

Fix one marker \(s\). The signed offset edge \(\sigma m,\sigma(m+4)\), \(\sigma=\pm1\), gives two orbitals \(i<j\) with \(j-i=2\), and pair sum \(r=s+\sigma(m+2)\). Use \(A=c_j c_i\), \(P=(1-n_i)(1-n_j)\). Up to orientation the even pair annihilator at \(r\) is \(\sqrt{a_0}\,q\), where
\[
q=A+B,\quad B=\sum_{u\ge2}u x^{u^2-1}c_{r/2+u}c_{r/2-u},
\qquad a_0=8\sqrt{2/\pi}\,\kappa^3e^{-2\kappa^2}.
\]
Since \(PA=A\) and \(PB=BP\), one has \(\|A v\|\le\|qv\|+\rho\|Pv\|\), with \(\rho=2x^3+3x^8/(1-2x^7)\) by successive ratios. Weighted Cauchy gives
\[
 n_i+n_j-I=A^*A-P\ \preceq\ q^*q/(1-\rho^2).
\]
Indeed \((y+\rho z)^2\le y^2/(1-\rho^2)+z^2\). This bound works on each physical marker component for any spectator number.

Throughout the interval \(x<.613\) and \(\rho<.54\). The minimum of \(a_0\) is at an endpoint by differentiation. Use \(\sqrt{2/\pi}>.797\), \(e^{-.98}>.375\), \(e^{-1.805}>.164\) to obtain \(a_0>.8\). The exponential bounds follow from the degree 6 alternating Taylor upper bound at \(.49\) and degree 11 lower bounds at \(.98,1.805\).

Each edge weight is at most \(1/40\), preserved by convex mixing. Its scalar price is once per sign. Its additional contact cost is at most \(1/[40\cdot.8(1-.54^2)]<.045\) of the corresponding even pair contact. All the sums \(r\) are distinct at fixed \(s\), including both signs. Sharing endpoints therefore causes no overcount of contacts. Repeating on the extracted \(f_s=D_s\Psi\) and summing costs at most \(.045D\) of the available \(.07D\). The scalar padding for each signed offset is charged separately. I checked every edge, induced diagonal, parity price and signed star Gram by rational reconstruction.

## Continuity and finite arithmetic

On the original complex disk \(|z-.825|\le.44\) the column exponential ratios have modulus at most one because \(\Re z^2>0\) and \(|p|\le|x|\). Each coefficient has at most five rational factors of modulus at most 16. The largest prior absolute index is 15, spacing is at least 3, and the exceptional cubic uses \(x=5\). An upper bound for a column's absolute sum is \(2+10\cdot16^5\). Inserting this in the original Fourier and Mehler estimate gives
\[
 (2+10\cdot16^5)^2
 (21\cdot5100\cdot4\cdot6^{16}+2\cdot1.265^3\cdot31^2+84)
 <2\cdot10^{32}.
\]
The degree 68 interpolation error per entry is then bounded by
\[
 2\cdot10^{32}\,\frac{.44}{.44-.125}\frac{68!}{4}
 \left(\frac{.25}{68\cdot.421}\right)^{69}<1.6\cdot10^{-14}.
\]
I checked all Bernstein conversion rows against all monomials of degrees 0 through 68, using \(\sum_j W_{ij}j^m=68^m\binom im/\binom{68}m\). The absolute row sum is bounded by \(2^{68}68^{68}/68!<10^{49}\). Two grid units of \(10^{-62}\) at each node, one such unit after conversion, and the final floor at \(10^{-12}\) give total rounding and interpolation error below \(1.3\cdot10^{-12}\) per entry.

An integer row score strictly above \(10^6\) with the off-diagonal quotient floored implies the unfloored score is strictly above \(10^6\). Congruence by the positive diagonal of row weights makes the integer matrix minus \(10^6 I\) strictly diagonally dominant with positive diagonal. Returning to physical units leaves a \(10^{-6}\) margin before the entrywise errors, whose norm cost is at most 18 times the single-entry bound. This step is applied separately at each Bernstein coefficient, so different weights are permitted. Convexity now gives positivity everywhere on the interval.

With the original trimer tail allowance \(10^{-5}\), a conservative intermediate consequence in the paper's normalization is
\[
 H^2\succeq .0001 J+.0008 H+.025D .
\]
Here \(J\) is the repeated-pair term and \(D\) is the ordered double contact. The arithmetic replay is a finite computer-assisted test. The analytic reductions do not make the entire degree 68 worksheet short enough for an ordinary manual check.
