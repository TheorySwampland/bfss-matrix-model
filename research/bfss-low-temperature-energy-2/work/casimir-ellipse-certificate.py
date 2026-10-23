#!/usr/bin/env python3
"""Certify the ellipse trace bound using exact rational arithmetic.

Reproduce from the repository root with:
    uv run --no-project python research/bfss-low-temperature-energy-2/work/casimir-ellipse-certificate.py

The ellipse has semiaxes r=3/4 and h=1/20, with boundary
z(phi)=c*exp(i*phi)+d*exp(-i*phi), c=(r+h)/2, d=(r-h)/2.
For positive k of the same parity as n, set
    p[n,k] = binom(n, (n+k)/2) c**((n+k)/2) d**((n-k)/2),
    q[n,k] = p[n,-k].
The Dirichlet integral divided by pi is
    2 sum_k k*p[n,k]*(p[n,k]+q[n,k])  for Re(z**n),
    2 sum_k k*p[n,k]*(p[n,k]-q[n,k])  for Im(z**n).
The trace T sums 4/n times these quantities, using Re for odd n>=3
and Im for even n>=2. The tangent-centering constraint removes the
potentially positive n=1 contribution in the analytic proof.

The tail after N is bounded by
    4*(r*r+r*h+h*h) * (r*r)**N
      * (N+1-N*r*r) / (1-r*r)**2.
This follows from Dir(f_n)/pi <= n*n*r**(2*n-2)*(r*r+r*h+h*h).

All assertions and recorded bounds use fractions, with no floating-point
comparison. The script writes its sibling .json file and prints that JSON.
The analytic argument is in casimir-positive-source-uniqueness.md.
"""

from fractions import Fraction
from math import comb
from pathlib import Path
import json


def rational_record(value: Fraction) -> dict[str, str]:
    """Keep arbitrarily large integers exact for every JSON reader."""
    return {
        "numerator": str(value.numerator),
        "denominator": str(value.denominator),
    }


def main() -> None:
    r = Fraction(3, 4)
    h = Fraction(1, 20)
    c = (r + h) / 2
    d = (r - h) / 2
    cutoff = 20
    assert c == Fraction(2, 5)
    assert d == Fraction(7, 20)

    finite_sum = Fraction(0)
    term_records = []
    for n in range(2, cutoff + 1):
        is_odd = n % 2 == 1
        coefficient_sum = Fraction(0)
        for k in range(1 if is_odd else 2, n + 1, 2):
            j = (n + k) // 2
            binomial = comb(n, j)
            p = binomial * c**j * d ** (n - j)
            q = binomial * c ** (n - j) * d**j
            coefficient_sum += k * p * (p + q if is_odd else p - q)
        term = Fraction(8, n) * coefficient_sum
        assert term >= 0
        finite_sum += term
        term_records.append(
            {
                "n": n,
                "polynomial_component": "real" if is_odd else "imaginary",
                "trace_term": rational_record(term),
            }
        )

    s = r * r
    tail_bound = (
        4
        * (r * r + r * h + h * h)
        * s**cutoff
        * (cutoff + 1 - cutoff * s)
        / (1 - s) ** 2
    )
    total_upper_bound = finite_sum + tail_bound

    checks = []
    for name, value, bound in (
        ("finite_sum", finite_sum, Fraction(303494, 10**6)),
        ("tail_bound", tail_bound, Fraction(1235, 10**6)),
        ("total_upper_bound", total_upper_bound, Fraction(61, 200)),
    ):
        assert value < bound, f"Exact strict bound failed: {name}"
        checks.append(
            {
                "quantity": name,
                "relation": "strictly_less_than",
                "bound": rational_record(bound),
                "positive_margin": rational_record(bound - value),
                "passed": True,
            }
        )

    result = {
        "certificate": "casimir_ellipse_trace",
        "arithmetic": "Python standard-library fractions.Fraction; exact rational comparisons",
        "parameter": {
            "r": rational_record(r),
            "h": rational_record(h),
            "c": rational_record(c),
            "d": rational_record(d),
            "cutoff": cutoff,
        },
        "finite_sum": rational_record(finite_sum),
        "tail_bound": rational_record(tail_bound),
        "total_upper_bound": rational_record(total_upper_bound),
        "strict_check": checks,
        "term": term_records,
    }
    output = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    Path(__file__).with_suffix(".json").write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
