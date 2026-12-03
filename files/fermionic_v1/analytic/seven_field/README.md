# A planar fermionic V₁ gap with retained double contact

`seven_field_gap.pdf` contains the self-contained proof of

\[
H_N^2\ge \frac{20013628367827}{995365404633600}H_N+\frac3{20}D_N
\qquad\left(\frac{20013628367827}{995365404633600}>\frac1{50}\right)
\]

for the planar Bargmann Hamiltonian normalized by a unit projector onto relative degree one for each unordered pair. Here \(D_N\) is the sum of the products over ordered choices of disjoint unordered pairs. The bound holds at every particle number and total degree. The seventh field fills orbitals 0 and 1 after extracting a degree-25 pair center. It supplements the six affine emission profiles from the recovered planar construction. Its positive orbital contribution through degree 26 and the uniform cost in double contact are both calculated in the manuscript.

## Exact replay

Python 3.9 or later with its standard library suffices. Unpack the archive and run these commands from this directory. The checks use Python assertions, so run with optimization disabled as in the commands below.

```sh
python3 -I -B -S verify.py
python3 -I -B -S audit_slater.py
python3 -I -B -S audit_hermite.py
```

| File | Contents |
| --- | --- |
| `seven_field_gap.tex` | Complete manuscript source, including the field tables, 47 integer enclosures and all coordinate changes |
| `certificate.json` | Exact scalar parameters, filter roots, and the ten frozen integer worksheet rows |
| `verify.py` | Direct rational reconstruction of all trimer coefficients, the double-contact budget, every entry enclosure and the 23 row surpluses |
| `audit_slater.py` | Independent verification by direct contraction of increasing four-fermion orbital determinants in intrinsic and center-descendant bases |
| `audit_hermite.py` | Independent verification in raw Hermite monomials, with the physical exchange and channel constraints imposed before elimination |
| `worksheet-transcript.txt`, `slater-transcript.txt`, `hermite-transcript.txt` | Exact results of the three included programs |
| `SHA256SUMS` | SHA-256 digests of the files listed in the archive, excluding the digest file itself |

The JSON array `p` gives the two bare amplitudes before the mass factors, the two primary weights, four regulator parameters \((g_0,g_1,g_2,g_3)\), and the vacancy weight. The four actual squared regulator weights in manuscript order are \((49/50)(g_0,(9/11)g_1,g_3,(100/99)g_2)\). Each `worksheet` row gives degree, initial dyadic exponents, integer basis change, final diagonal scales, common integer multiplier, upper triangular entries in row-major order, and doubled row surpluses. The manuscript and all verification data are included in this archive.
