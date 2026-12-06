# Independent audit of the physical half-gap certificate

For the planar bosonic contact Hamiltonian \(H_N=\sum_{u<v}P^{(0)}_{uv}\), the frozen neutral marked-square witness gives
\[
 H_N^2\ \succeq\ a H_N,\qquad a=\frac{7854815069}{14700000000}>.534341161
\]
for every \(N\ge2\) and every homogeneous degree. The zero Hamiltonians at \(N=0,1\) satisfy the same inequality. All constants below are rational. The affine strengthening on the extraction range has positive coefficient \(2082540348/1095640000000\) on the auxiliary spectator contact.

## Derivation of the range

Write \(T=\sqrt{\binom{N}{2}}\,S_NM\), where \(M\) embeds a normalized distinguished relative vacuum and \(S_N\) is orthogonal symmetrization. Then \(TT^\dagger=H_N\) because conjugation gives the equal-weight average of all pair-contact projectors. In \(T^\dagger T\) the old marked pair has one coincidence with itself, \(2n\) single-index overlaps and \(\binom n2\) disjoint overlaps. In the former, the contraction of the old marked-triple coordinate \(c=(\sqrt2 z-w)/\sqrt3\) against its new copy is \(-1/2\), at fixed triple center. In the latter the two pair centers exchange, and the spectator-pair difference is projected to vacuum. This gives
\[
 T^\dagger T=I+2\sum_i(-1/2)^{N_{c_i}}+
 \sum_{i<j} P_{ij}(-1)^{N_{h_{ij}}}.
\]
Here \(h=((z_i+z_j)/\sqrt2-w)/\sqrt2\). The identities hold in the independent marker and spectator modes, or after removing their joint global center. The overlap count and signs also recover the vacuum eigenvalue \(\binom N2\).

For each physical symmetric polynomial, resolve the center of the triple and its two relative coordinates into homogeneous pieces. Relative degree one transforms in the standard representation of \(S_3\). It has no fixed vector. Restricting the distinguished relative coordinate to vacuum therefore kills the \(N_{c_i}=1\) piece, including any spectators and center excitations as coefficients. On a disjoint spectator contact, restricting twice gives a function symmetric under exchange of the two pair centers, and therefore even in \(h\). Consequently \(G=T^\dagger T\) on \(\operatorname{Ran}T^\dagger\). In comparing local operators, one may remove only \(m=1\) in the single kernel and only the \(N_{(z_i-z_j)/\sqrt2}=0\) row/column at odd relative shell in the pair kernel. All other entries, in particular every coupling between allowed rows, are tested. No projection by the spectator kernel \(P\) or its complement is used. On every positive eigenvector \(H_N f=\lambda f\), \(T^\dagger f\ne0\) and \(G T^\dagger f=\lambda T^\dagger f\).

## Local-to-global inequality

A factor row is a linear combination of \(\langle j|I\) and \(\langle j|d_a^\dagger d_b\) in a single angular grade, with real coefficients in \(2^{-25}\mathbb Z\), \(0\le a,b\le14\) and \(0\le j\le13\). Its squared norm is positive on every particle and oscillator number. Summing and normally ordering gives a constant marker kernel \(M\), a single-spectator kernel \(B\) and an unordered-pair kernel \(C\). A common shift \(z\mapsto z+s,\ w\mapsto w+\sqrt2s\), integrated with \(3\,d^2s/\pi\), takes these kernels to \(3\operatorname{tr}M/2,\ \operatorname{tr}_{\rm cm}B,\ 3\operatorname{tr}_{\rm cm}C/4\). The three common-mode displacements have squared amplitudes \(2,3,4\). The marker-only trace, single diagonal, and full allowed two-body blocks yield the finite inequalities
\[
  (3/2)\operatorname{tr}M\le c,\quad
  \operatorname{tr}_{\rm cm}B \le 2(-1/2)^{N_c}+\alpha r^{N_c},\quad
  (3/4)\operatorname{tr}_{\rm cm}C\le\eta P_{ij}
    + u b^{N_{(z_i-z_j)/\sqrt2}} t^{N_h},\qquad b=\frac{2t}{1+t}.
\]
Here \(c=.464938430,\alpha=.000011168,u=.00000563,\eta=.998,r=.91,t=.86\). They are used on the extraction range after the local deletions above. The resulting global lower comparison is obtained from positivity of the twirled squared norms. The pair kernel vanishes at relative degree \(>41\). The single kernel vanishes at \(m>27\). For the subsequent odd degrees the discarded negative profile is bounded by \(\alpha r^m\), since \(2/(2r)^{29}\le\alpha\) and \(2r>1\); all subsequent even degrees have a positive single profile. No statement truncates angular momentum or the spectator count.

For the ordinary translated frame \(U_b=\sum_i b^{N_i}\), use the normalized thermal density \((1-b)b^N=\int\rho_b(\xi)|\xi\rangle\langle\xi|\,d^2\xi/\pi\), where \(\rho_b=(1-b)e^{-(1-b)|\xi|^2/b}/b\). Coherent-projector integration gives \(\int n_\xi(n_\xi-1)\,d^2\xi/\pi=V\) since the coherent orbital repeated twice is a pair-relative vacuum and its center displaces by \(\sqrt2\xi\). The nonnegative operator variance for the normalized thermal mixture yields \(U_b^2\le U_b/(1-b)+V/[b(1-b)]\). Solving the resulting scalar quadratic gives \(\langle U_b\rangle\le1/(1-b)+v/b\), \(v=\langle V\rangle\). Resolve the old marker coherently. The single heat \(r^{N_c}\) then has ordinary upper symbol \(3b_1^{N_i}/(2+r)\), with \(b_1=3r/(2+r)\). The displayed elliptic pair heat has upper symbol \(2b^{N_i+N_j}/(1+t)\). Both formulas follow by matching their coherent diagonals under Gaussian convolution, with ordinary origin shifted by the marker amplitude divided by \(\sqrt2\). On summation, the single cost is at most \(3/[2(1-r)]+v/r\); the pair cost is at most \((1+t)/(1-t)^2+(1+t)v/[t(1-t)]\). Conditional \(v\) averages back to the full contact expectation, since \(V\) commutes with the marker measurement. Substitution gives the exact intercept
\[
 1-c-\frac{3\alpha}{2(1-r)}-\frac{(1+t)u}{(1-t)^2}
\]
and slope \(1-\eta-\alpha/r-(1+t)u/[t(1-t)]\). This derivation uses no smaller-particle gap and no numerical lower bound on a nonzero eigenvalue.

## Second finite arithmetic path

Run the standalone Python 3 standard-library checker with the same two data declarations as the JavaScript witness, for example \(\texttt{python3 root/exact_physical.py gram_next/successor/eff14b.js}\). It never executes or imports the JavaScript verifier. For each integer Gram factor it evaluates the square on normalized zero-, one- and two-spectator occupation vectors. These raw kernels have entries in \(2^{-50}\mathbb Z[\sqrt2]\). Subtracting the lower-body lifts leaves the unique pair kernel, because a neutral density row produces at most a two-body term. All two-body matrix entries use unordered normalized pairs. The oscillator change of basis is obtained directly from the coefficients of the normalized three-mode polynomial
\((z_i-z_j)^d(z_i+z_j-\sqrt2 w)^{q-d}(z_i+z_j+\sqrt2w)^{L-q}\).
The independent single-mode check expands \((\sqrt2z-w)^q(z+\sqrt2w)^{L-q}\). Each raw entry and each direct rotation is enclosed to one unit on a \(2^{-92}\) grid using integer square roots. If \(H\) denotes the rounded raw matrix in *grid units* and \(m\) its dimension, an entry of each congruence sum has error at most \(m^2+\lceil2\sum_{ij}|H_{ij}|/2^{92}\rceil+1\) grid units. This follows by first replacing the raw matrix between exact rotation coefficients (entries of modulus at most one), then replacing either rotation between the rounded entries. The final unit covers the division in this shell. The check accumulates this allowance over the common-center partial trace and subtracts the row-count multiple before fraction-free positive-pivot tests. All comparisons and the two reported coefficients are rational. In the saved replay the largest errors were 2092 and 103841 grid units for the one- and two-body entries. The separate floating Fock diagnostic corroborates the integer checks. The unconstrained auxiliary half-gap and the historical allocation do not follow from this certificate.

## Shared independent replay of the strengthened physical theorem

The same standard-library raw-Fock checker separately verifies the original \(A+V\) and \(A+V/2\) comparisons at windows \((14,13)\) and \((12,12)\). In the second case it reconstructs 207704 ordered neutral entries, the marker trace \(1061251467925713/2251799813685248\), and a maximum two-body entry error of \(58102\,2^{-92}\). Its raw heat prices \(r=.91,\ t=.86,\ \eta=.499,\ c=.471290326,\ \alpha=.000011402,\ u=.00000723\) give the baseline affine intercept \(38795764339/73500000000\) and contact slope \(4895597/5590000000\) at coefficient \(1/2\). For both witnesses the checker validates every input comparison price used in the refined trace calculation and its consistency with the raw output. In the final step the two strengthened lower comparisons price the same \(A+V\). Their intersection establishes
\[
 H_N^2\succeq
 \frac{9672673393811621593703786856741139517110727}
      {18088151258379465809011639049600472000000000}H_N .
\]
The fraction exceeds .53475190. The underlying uniform thermal and hard-core estimates are derived in root/physical_staircase_refinement.md. Run the two commands below from the successor root.

    python3 root/exact_physical.py gram_next/successor/eff14b.js gram_next/successor/effHalf12a.js
    python3 root/physical_two_slopes.py

