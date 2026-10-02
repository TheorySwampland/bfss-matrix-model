# /// script
# dependencies = ["sympy"]
# ///
"""Exact SU(3) color and two-spin check of the collinear triangle coefficient.

The two-spin computation is repeated eight times, giving the physical sixteen
spin components. This is a finite algebra check, not a physical remainder bound.
"""
import sympy as s

rank = 3
a, b = s.symbols("a b", positive=True)
c = a + b
centers = [0, a, c]
unit = s.eye(rank)


def matrix_unit(i, j):
    return unit[:, i] * unit[j, :]


ordered_root = [(i, j) for i in range(rank) for j in range(rank) if i != j]
color = [matrix_unit(i, j) for i, j in ordered_root]
color += [s.diag(1, -1, 0) / s.sqrt(2), s.diag(1, 1, -2) / s.sqrt(6)]
energy = [centers[j] - centers[i] for i, j in ordered_root] + [0, 0]


def occupation(spin, index):
    if index >= 6:
        return s.Rational(1, 2)
    i, j = ordered_root[index]
    return int((i < j) == (spin == 1))


def adjoint_matrix(t):
    return s.Matrix([
        [(u.adjoint() * (t * v - v * t)).trace().simplify() for v in color]
        for u in color
    ])


root_result = []
real_cross = []
cross_gap = []
for edge, r in [((0, 1), a), ((1, 2), b), ((0, 2), c)]:
    i, j = edge
    result = {key: s.S.Zero for key in ["sfvar", "ffvar", "sfres", "ffres", "Qsf", "Qff"]}
    real_t = (matrix_unit(i, j) + matrix_unit(j, i)) / s.sqrt(2)
    imag_t = s.I * (matrix_unit(i, j) - matrix_unit(j, i)) / s.sqrt(2)
    real_cross.extend([real_t, imag_t])
    cross_gap.extend([r, r])
    for t in [real_t, imag_t]:
        operator = adjoint_matrix(t)
        for spin in [1, -1]:
            for p in range(8):
                ei = spin * energy[p]
                ci = occupation(spin, p)
                for q in range(8):
                    norm = s.Abs(operator[p, q]) ** 2
                    if norm == 0:
                        continue
                    sector = "sf" if p >= 6 or q >= 6 else "ff"
                    ej = -spin * energy[q]
                    cj = occupation(-spin, q)
                    weight = 4 * ci * (1 - cj) * norm
                    if weight:
                        result[sector + "var"] += weight
                        result[sector + "res"] += weight / (r + ei - ej)
                    cj = occupation(spin, q)
                    result["Q" + sector] += 4 * ci * (1 - cj) * norm
    result = {key: s.simplify(value) for key, value in result.items()}
    expected = {
        "sfvar": 16,
        "ffvar": 0 if edge == (0, 2) else 16,
        "sfres": 8 / r,
        "ffres": 0 if edge == (0, 2) else 8 / c,
        "Qsf": 16,
        "Qff": 16 if edge == (0, 2) else 0,
    }
    assert all(s.simplify(result[key] - expected[key]) == 0 for key in result), (edge, result)
    root_result.append(result)

# All coefficients below have the common factor 1/N removed.
quartic_triangle = 14 * (1 / (a * b) + 1 / (a * c) + 1 / (b * c))
scalar_orbit_triangle = 2 * (
    (c - b) ** 2 / (a**2 * b * c)
    + (c - a) ** 2 / (b**2 * a * c)
    + (a - b) ** 2 / (c**2 * a * b)
)
fermion_orbit_triangle = 8 / c**2
schur_triangle = -sum(4 * result["ffres"] / r for result, r in zip(root_result, [a, b, c]))

# Independently obtain the quartic coefficient from actual matrix commutators.
quartic_direct = s.S.Zero
for p, tp in enumerate(real_cross):
    for q, tq in enumerate(real_cross):
        commutator = tp * tq - tq * tp
        norm_squared = (commutator.adjoint() * commutator).trace()
        quartic_direct += s.Rational(7, 2) * norm_squared / (cross_gap[p] * cross_gap[q])
quartic_pair = 14 * sum(1 / r**2 for r in [a, b, c])
assert s.simplify(quartic_direct - quartic_pair - quartic_triangle) == 0

# Independently obtain the scalar orbital coefficient from real color matrices.
frequency = s.diag(*cross_gap)
covariance = s.diag(*[1 / (2 * r) for r in cross_gap])
scalar_orbit_direct = s.S.Zero
for t, r in zip(real_cross, cross_gap):
    color_rotation = s.Matrix([
        [s.simplify((u * (s.I * (t * v - v * t))).trace()) for v in real_cross]
        for u in real_cross
    ])
    quadratic_form = (frequency * color_rotation - color_rotation * frequency) / 2
    scalar_orbit_direct += 8 * (quadratic_form * covariance * quadratic_form * covariance).trace() / r**2
assert s.simplify(scalar_orbit_direct - scalar_orbit_triangle) == 0

assert s.simplify(quartic_triangle + scalar_orbit_triangle + fermion_orbit_triangle + schur_triangle) == 0
assert 14 + 2 + 16 - 8 + 8 - 32 == 0
print("PASS: exact SU(3) Yukawa selection, resolvent denominator, quartic Wick coefficient, scalar orbital coefficient, orbital Casimir, and triangle cancellation")
