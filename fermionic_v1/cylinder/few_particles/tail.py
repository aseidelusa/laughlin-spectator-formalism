"""Exact Frobenius bounds for every three-fermion cylinder exchange fiber."""
from fractions import Fraction as F
from itertools import product

B = F(2, 3)


def numerator(m):
    d = 2 - m % 2
    return F(m * m, d * d) * B ** ((m * m - d * d) // 2)


def weight(m):
    d = 2 - m % 2
    return numerator(m) / (1 + (1 + F(2, d)) ** 2 * B ** (2 + 2 * d))


def bounds(cut):
    # A common majorant for both parity tails beyond |a| = cut.
    ratio = 2 * B ** (2 * cut + 4)
    assert (F(cut + 3, cut + 1)) ** 2 < 2 and ratio < 1
    tail = 2 * (numerator(cut + 1) + numerator(cut + 2)) / (1 - ratio)
    total = 2 * sum(weight(m) for m in range(1, cut + 1)) + tail
    error = 2 * total * tail
    finite = [[F(0), F(0)] for _ in range(3)]
    for a, c in product(range(-cut, cut + 1), repeat=2):
        if a == 0 or c == 0:
            continue
        X, Y = 2 * a - c, 2 * c - a
        if abs(Y) > 15:
            assert (X - Y) % 3 == 0 and max(abs(a), abs(c)) >= 6
            finite[X % 3][int(abs(X) > 15)] += weight(a) * weight(c)
    assert finite[1] == finite[2]
    return error, finite


def check(cut, error_ceiling, finite_ceilings, total_ceilings):
    error, finite = bounds(cut)
    assert 10**6 * error < error_ceiling
    for residue, row in enumerate(finite):
        for block in (0, 1):
            assert row[block] * 10**6 < finite_ceilings[bool(residue)][block]
            assert (row[block] + error) * 10**6 < total_ceilings[block]
    print('cut', cut, 'cross and tail squared norms below',
          *(str(F(n, 10**6)) for n in total_ceilings))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    check(8, 124, [(637, 226), (4144, 1607)], (4267, 1731))
    check(10, 1, [(640, 226), (4150, 1609)], (4150, 1609))
