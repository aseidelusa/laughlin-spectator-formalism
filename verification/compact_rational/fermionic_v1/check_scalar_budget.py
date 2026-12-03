#!/usr/bin/env python3
"""Check only the scalar budgets and five tail margins in the supplied PDF.

This is NOT the manuscript's missing companion verifier. It does not assemble
the four-particle matrices, check their pivots, or verify the full proof.
Inputs were transcribed from the identified PDF, pages 3-4 and Appendix A.
The default prints a deterministic JSON record without modifying any files.
Use --check-record to compare with the archived limited-check record.
"""
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal, localcontext
from math import comb, factorial
import argparse
import hashlib
import json

ROOT = Path(__file__).resolve().parents[3]
PDF_REL = 'fermionic_v1/compact_rational/Spectator_Estimates_Plane_and_Sphere.pdf'
PDF_SHA256 = 'e524329ba6347707adc67c59ad539c24d7e4729ac088081f45a583c3b4ff164b'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def value(x):
    with localcontext() as ctx:
        ctx.prec = 40
        decimal = str(Decimal(x.numerator) / Decimal(x.denominator))
    return {'exact': str(x), 'decimal_for_display_only': decimal}


def bare_cost(rows, denominator):
    return sum((F(2**t * c*c, factorial(t) * denominator**2)
                for t, c in rows), F(0))


def compute():
    pdf = ROOT / PDF_REL
    digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
    require(digest == PDF_SHA256, 'The PDF differs from the reviewed input')
    filter_cost = F(5756057, 73573500)
    short_rows = [(0, 45151), (2, -28347)]
    extended_rows = [(0, 1697779), (2, 330328), (1, -8675),
                     (4, -645822), (6, 1361456)]
    short_h = bare_cost(short_rows, 65536)
    extended_h = bare_cost(extended_rows, 2097152)

    # a = 27 + 2j, so (a+1)(3a-1) = 2240 + 328j + 12j^2.
    # Sum the three geometric moments exactly at r = 1/4.
    r = F(1, 4)
    moments = (1/(1-r), r/(1-r)**2, r*(1+r)/(1-r)**3)
    infinite_tail = F(3, 2**28) * sum(
        (coefficient * moment for coefficient, moment in
         zip((2240, 328, 12), moments)), F(0))
    require(infinite_tail == F(589, 2**24), 'Odd-tail sum mismatch')
    u, v = F(23, 10000), F(51, 50000)
    tail_cost = u + v + infinite_tail
    require(tail_cost == F(175904241, 52428800000), 'Tail budget mismatch')

    short = 1 - filter_cost - short_h - F(1, 96)
    extended = 1 - extended_h - tail_cost
    require(short == F(4938467967877907, 78998944088064000),
            'Short coefficient mismatch')
    require(extended == F(23614731517051289, 123695058124800000),
            'Extended coefficient mismatch')
    require(short > F(1, 16), 'Short coefficient does not exceed 1/16')
    require(extended > F(19, 100), 'Extended coefficient does not exceed 19/100')

    margins = []
    for a, expected_floor in zip((17, 19, 21, 23, 25),
                                 (4707, 1240, 66367, 24599, 1593)):
        s_a = F(comb(17, 6) * 2**11, 3**17) if a == 17 else F(0)
        r_a = F(comb(28, a) * 2**a, 3**28)
        margin = u*s_a + v*r_a - F(3*(3*a-1), 2**(a+1))
        scaled = margin * 10**9
        floor = scaled.numerator // scaled.denominator
        require(margin > 0 and floor == expected_floor,
                'Occupation-test margin mismatch at a=' + str(a))
        margins.append({'a': a, 'margin': str(margin),
                        'floor_of_10_to_9_times_margin': floor})

    return {
        'schema_version': 1,
        'status': 'PASS_LIMITED_SCALAR_CHECKS',
        'full_certificate_status': 'NOT_REPLAYED',
        'source': {'path': PDF_REL, 'sha256': digest,
                   'bytes': pdf.stat().st_size,
                   'transcription': 'Manually transcribed scalar formulas and bare-field coefficients; not an automatic PDF-table parser'},
        'checks': {
            'short_bare_field_cost': value(short_h),
            'extended_bare_field_cost': value(extended_h),
            'filter_cost': value(filter_cost),
            'infinite_odd_tail': value(infinite_tail),
            'combined_tail_cost': value(tail_cost),
            'short_gap': value(short),
            'extended_gap': value(extended),
            'short_margin_above_1_over_16': str(short-F(1, 16)),
            'extended_margin_above_19_over_100': str(extended-F(19, 100)),
            'five_occupation_test_margins': margins,
        },
        'not_checked': [
            'Reconstruction and positivity of the four-particle matrices',
            'The 33 short and 135 extended Schur-pivot claims',
            'All low-degree trimer margins and all field-coefficient tables',
            'The companion verifier named in the PDF, which was not supplied',
            'The analytic operator identities, lifting arguments, and spherical transfer as a complete proof',
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check-record', action='store_true')
    args = parser.parse_args()
    result = compute()
    if args.check_record:
        recorded = json.loads(Path(__file__).with_name('scalar_budget_checks.json').read_text())
        require(result == recorded, 'The archived limited-check record differs')
        print('PASS: scalar budgets and five tail margins match the archived record.')
        print('The full matrix certificate has NOT been replayed by this script.')
    else:
        print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
