"""Rational three-state certificate for an SU(2) determinant seed.

Run with: uv run python <this-file>
Every entry is exact. The identity Delta(P B^2 s) = (288+32p) P s fixes the last
kinetic diagonal, also obtained as an upper bound by Fischer projection.
"""

from fractions import Fraction as F
import json

from krylov_gaussian_moment import compute


def quadratic(matrix, coefficient):
    return sum(
        coefficient[i] * matrix[i][j] * coefficient[j]
        for i in range(3) for j in range(3)
    )


def certificate(width=F(3), coefficient=(F(1), -F(7, 15), F(1, 30)), determinant_power=2):
    moments = {key: F(value) for key, value in compute(determinant_power)["moment"].items()}
    m2, m4 = moments["B2"], moments["B4"]
    v0, v2, v4 = moments["V"], moments["V_B2"], moments["V_B4"]
    degree = 4 * determinant_power
    s = degree + F(27, 2)

    overlap = [
        [F(1), F(0), m2 / width],
        [F(0), m2 / width, F(0)],
        [m2 / width, F(0), m4 / width**2],
    ]
    kinetic = [
        [s * width / 2, F(0), (s - 1) * m2 / 2],
        [F(0), (s + 1) * m2 / 2, F(0)],
        [(s - 1) * m2 / 2, F(0), ((s + 2) * m4 / 2 - 2 * m2**2) / width],
    ]
    potential = [
        [v0 / width**2, F(0), v2 / width**3],
        [F(0), v2 / width**3, F(0)],
        [v2 / width**3, F(0), v4 / width**4],
    ]
    yukawa = [
        [F(0), m2 / width, F(0)],
        [m2 / width, F(0), m4 / width**2],
        [F(0), m4 / width**2, F(0)],
    ]
    form = [
        [kinetic[i][j] + potential[i][j] + yukawa[i][j] for j in range(3)]
        for i in range(3)
    ]
    norm = quadratic(overlap, coefficient)
    q = quadratic(form, coefficient)
    energy = q / norm
    assert norm > 0
    if determinant_power == 2:
        assert energy < F(19251, 500)  # 38.502, an exact rational comparison.
    return {
        "sector": [2 * determinant_power + 3, 2 * determinant_power + 3, 3, 0],
        "determinant_power": determinant_power,
        "polynomial_degree": degree,
        "basis": ["f", "B f", "B^2 f"],
        "width": str(width),
        "coefficient": [str(value) for value in coefficient],
        "norm": str(norm),
        "kinetic": str(quadratic(kinetic, coefficient)),
        "potential": str(quadratic(potential, coefficient)),
        "yukawa": str(quadratic(yukawa, coefficient)),
        "form": str(q),
        "energy_upper": str(energy),
        "energy_upper_decimal": float(energy),
        "overlap_matrix": [[str(value) for value in row] for row in overlap],
        "form_matrix": [[str(value) for value in row] for row in form],
        "compression": f"Exact; the kinetic entry T22 uses Delta(P B^2 s) = {288 + 32 * degree} P s.",
        "scope": "Rigorous channel upper bound; not a bound-state certificate.",
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
