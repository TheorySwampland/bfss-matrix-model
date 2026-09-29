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


def check_regulator_bound():
    floor = 16 * math.sqrt(30) - Fraction(173, 2)
    optimum_a = (3 / 512) ** (1 / 3)
    optimum_floor = (6561 / 4096) ** (1 / 3)
    theta = 2 / 3
    limit_value = 4.5 * math.sqrt(optimum_a * theta) - 4 * optimum_a**2 / (1 - theta)
    assert abs(limit_value - optimum_floor) < 1e-13
    for mass in (1.0, 0.5, 0.1, 0.001):
        a = mass**2 / 6
        # Rationalize to avoid cancellation near zero mass.
        eta = a / (1 + math.sqrt(1 - a))
        exact_coefficient = 1.5 - 48 * (eta / mass**2)**2
        assert exact_coefficient >= floor - 1e-12
    constant = 2.25 + 113 / 4 * math.log(2) - 4.5 * math.log(3)
    for beta, mass in ((0.1, 0.01), (1.0, 0.1), (10.0, 0.5)):
        delta = mass * math.sqrt(9 / (128 * beta))
        assert 0 < delta <= 1
        frequency = mass * math.sqrt(delta / 2)
        before = 32 * beta * delta**2 / mass**2 + 8 * math.log(2) - 9 * math.log(beta * frequency)
        after = constant - 27 / 4 * math.log(beta) + 27 / 2 * math.log(1 / mass)
        assert abs(before - after) < 1e-12
    return {"uniform_vacuum_floor": floor, "asymptotic_vacuum_floor": optimum_floor}


def check_projected_wick():
    worst_error = 0.0
    for n in (2, 3, 5):
        angles = [0.0, 0.41, 1.29, 3.2, 5.1][:n]
        for q in (0.0, 0.2, 0.8, 0.99):
            k = [[(1 - q*q) / (1 - 2*q*math.cos(a - b) + q*q) for b in angles] for a in angles]
            k0 = (1 + q) / (1 - q)
            rows = [sum(row) for row in k]

            def covariance(i, j, ell, p):
                return k[i][j] * (i == p and j == ell) - k0 / n * (i == j and ell == p)

            xx_yy = sum(covariance(i, j, j, ell) * covariance(ell, p, p, i)
                        for i in range(n) for j in range(n) for ell in range(n) for p in range(n))
            xy_xy = sum(covariance(i, j, ell, p) * covariance(j, ell, p, i)
                        for i in range(n) for j in range(n) for ell in range(n) for p in range(n))
            expected_xx_yy = sum((row - k0/n)**2 for row in rows)
            expected_xy_xy = n*k0*k0 - 2*k0/n*sum(rows) + k0*k0/n
            error = max(abs(xx_yy - expected_xx_yy), abs(xy_xy - expected_xy_xy)) / max(1, abs(xx_yy), abs(xy_xy))
            worst_error = max(worst_error, error)
            assert error < 1e-9
            assert sum(row**2 for row in rows) - n*k0*k0 >= 2*n*(n*n - 1)/3 - 1e-6
    # SU(2) singlets in eight adjoint exterior algebras: constant-term Weyl integral.
    fermion_singlets_su2 = 2**8 * (math.comb(16, 8) - math.comb(16, 7))
    lower_log = 7/4 * 2 + 8 * math.log(2) - 2 * (1 - math.log(2)) - math.log(2)
    assert math.log(fermion_singlets_su2) >= lower_log
    return {"relative_wick_error": worst_error, "fermion_singlets_su2": fermion_singlets_su2}


def check_correlated_bound():
    """Check fourth moments independently by Wick contractions in color bases."""
    worst_error = 0.0
    for n in (2, 3, 4):
        basis = su_basis(n)
        d = n*n - 1
        squares = [matrix_product(a, a) for a in basis]
        actual = 0j
        for i, a in enumerate(basis):
            for j, b in enumerate(basis):
                ab = matrix_product(a, b)
                actual += 2*trace_pair(squares[i], squares[j]) + trace_pair(ab, ab)
        expected = 2*n**3 - 5*n + 3/n
        error = abs(actual - expected)
        assert error < 1e-10
        worst_error = max(worst_error, error)
        root_fourth = (n*Fraction(2*n**3 - 5*n) + 3 + 3*d*(d+2)) / (4*n*n)
        assert root_fourth == Fraction(5*d, 4)

    # The divided-difference metric inequality includes degeneracy and both signs.
    for tau in (0.0, 0.1, 0.9, 2.0):
        for a in (-3.0, -0.4, 0.0, 0.7, 4.0):
            for b in (-3.0, -0.4, 0.0, 0.7, 4.0):
                if a == b:
                    sech = 1/math.cosh(tau*a)
                    df = -tau*sech*math.tanh(tau*a)
                    dh = tau*sech**2
                else:
                    df = (1/math.cosh(tau*a) - 1/math.cosh(tau*b))/(a-b)
                    dh = (math.tanh(tau*a) - math.tanh(tau*b))/(a-b)
                assert df*df + dh*dh <= tau*dh + 1e-14
                assert tau*dh <= tau*tau + 1e-14

    tau = Fraction(2, 3)
    yukawa_lower = tau - Fraction(5, 24)*tau**3
    assert yukawa_lower == Fraction(49, 81)
    correlated_constant = Fraction(27, 4) - (1-tau/2)*yukawa_lower
    mass_coefficient = Fraction(9, 8) + tau*yukawa_lower/8
    assert correlated_constant == Fraction(6169, 972)
    assert mass_coefficient == Fraction(2285, 1944)
    improvement_at_mass_one = Fraction(27, 4) + Fraction(9, 8) - correlated_constant - mass_coefficient
    assert improvement_at_mass_one == Fraction(343, 972)
    return {
        "fourth_moment_error": worst_error,
        "correlated_ground_upper_constant": float(correlated_constant),
        "minimum_improvement_for_mass_at_most_one": float(improvement_at_mass_one),
    }


def main():
    # Gaussian quartic expectation per d is (N/4)*72*(2*N)/(4*N^2*omega^2).
    for n in range(2, 10):
        assert Fraction(n, 4) * 72 * (2 * n) / (4 * n * n) == 9
    report = {
        "scope": "Finite algebra, bound constants, and projected Wick contractions; no BFSS limit verification",
        "clifford_trace_checks": check_clifford(),
        "color_check": [check_casimir(n) for n in (2, 3, 4)],
        "coefficient": check_coefficient(),
        "regulator_bound": check_regulator_bound(),
        "projected_wick": check_projected_wick(),
        "correlated_bound": check_correlated_bound(),
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
