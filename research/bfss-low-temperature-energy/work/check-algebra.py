"""Reproduce finite algebra checks; this does not test any BFSS limiting claim.

Run from the repository root:
    uv run --no-project python research/bfss-low-temperature-energy/work/check-algebra.py
"""

from fractions import Fraction
import json
import math


def clifford_product(left, right):
    """Euclidean Clifford monomials as bit masks, with generators in order."""
    inversions = sum(
        1
        for i in range(9)
        for j in range(9)
        if (left >> i) & 1 and (right >> j) & 1 and i > j
    )
    return (-1) ** inversions, left ^ right


def gamma_ij(i, j):
    return (0, 0) if i == j else clifford_product(1 << i, 1 << j)


def trace_product(left, right):
    # Only degrees <=4 occur: in a 16-dimensional Cl(9) representation,
    # these traces are 16 on the identity and zero on other monomials.
    sign, mask = clifford_product(left[1], right[1])
    return left[0] * right[0] * sign * (16 if mask == 0 else 0)


def check_clifford():
    checks = 0
    for i in range(9):
        for j in range(9):
            assert trace_product((1, 1 << i), (1, 1 << j)) == 16 * (i == j)
            for k in range(9):
                assert trace_product((1, 1 << k), gamma_ij(i, j)) == 0
                for ell in range(9):
                    sign, mask = gamma_ij(i, j)
                    actual = trace_product((-sign, mask), gamma_ij(k, ell))
                    expected = 16 * ((i == k and j == ell) - (i == ell and j == k))
                    assert actual == expected
                    checks += 1
    for j in range(9):
        result = {}
        for i in range(9):
            sign, mask = gamma_ij(i, j)
            product_sign, product_mask = clifford_product(1 << i, mask)
            result[product_mask] = result.get(product_mask, 0) + sign * product_sign
        assert {mask: value for mask, value in result.items() if value} == {1 << j: 8}
    return checks


def matrix_product(left, right):
    n = len(left)
    return [[sum(left[i][k] * right[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def trace_pair(left, right):
    return sum(left[i][j] * right[j][i] for i in range(len(left)) for j in range(len(left)))


def su_basis(n):
    basis = []
    for i in range(n):
        for j in range(i + 1, n):
            symmetric = [[0j] * n for _ in range(n)]
            antisymmetric = [[0j] * n for _ in range(n)]
            symmetric[i][j] = symmetric[j][i] = 1 / math.sqrt(2)
            antisymmetric[i][j] = -1j / math.sqrt(2)
            antisymmetric[j][i] = 1j / math.sqrt(2)
            basis.extend([symmetric, antisymmetric])
    for k in range(1, n):
        diagonal = [[0j] * n for _ in range(n)]
        scale = 1 / math.sqrt(k * (k + 1))
        for i in range(k):
            diagonal[i][i] = scale
        diagonal[k][k] = -k * scale
        basis.append(diagonal)
    return basis


def check_casimir(n):
    basis = su_basis(n)
    d = n * n - 1
    assert len(basis) == d
    orthogonality_error = max(abs(trace_pair(a, b) - (i == j)) for i, a in enumerate(basis) for j, b in enumerate(basis))
    structure = [[[0.0] * d for _ in range(d)] for _ in range(d)]
    for a in range(d):
        for b in range(d):
            ab = matrix_product(basis[a], basis[b])
            ba = matrix_product(basis[b], basis[a])
            commutator = [[ab[i][j] - ba[i][j] for j in range(n)] for i in range(n)]
            for c in range(d):
                value = -1j * trace_pair(commutator, basis[c])
                assert abs(value.imag) < 1e-12
                structure[a][b][c] = value.real
    casimir_error = max(
        abs(sum(structure[a][b][c] * structure[other][b][c] for b in range(d) for c in range(d)) - 2 * n * (a == other))
        for a in range(d)
        for other in range(d)
    )
    assert max(orthogonality_error, casimir_error) < 1e-11
    return {"N": n, "basis_error": orthogonality_error, "casimir_error": casimir_error}


def check_coefficient():
    target_fifth = Fraction(9, 14) ** 5 * 4 ** 13 * 15 ** 2 / 7 ** 14
    horizon_fifth = Fraction(9, 56) ** 5 * 4 ** 14 * 240 ** 2 / 7 ** 14
    literature_fifth = Fraction(2 ** 21 * 3 ** 12 * 5 ** 2, 7 ** 19)
    assert target_fifth == horizon_fifth == literature_fifth
    coefficient = (float(target_fifth) * math.pi ** 14) ** 0.2
    return {"A": coefficient, "K": 5 * coefficient / 9, "entropy_coefficient": 14 * coefficient / 9}


def main():
    # Gaussian quartic expectation per d is (N/4)*72*(2*N)/(4*N^2*omega^2).
    for n in range(2, 10):
        assert Fraction(n, 4) * 72 * (2 * n) / (4 * n * n) == 9
    report = {
        "scope": "Finite Clifford/color identities and gravity coefficient algebra only; no limit verification",
        "clifford_trace_checks": check_clifford(),
        "color_check": [check_casimir(n) for n in (2, 3, 4)],
        "coefficient": check_coefficient(),
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
