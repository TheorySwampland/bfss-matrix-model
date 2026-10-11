"""Exact arithmetic for the radial SU(3) superspin moment note."""

from fractions import Fraction as F
import json


def main():
    omega = F(3)
    color_dimension = 8
    casimir = 312
    kinetic_casimir = 18 + casimir * (1 - F(10, 9 * color_dimension))
    potential_casimir = 18 + casimir * (1 - F(4, 9 * color_dimension))
    variance_numerator = F(36 * 2016 + 2 * 252 * 576, 4 * 16)
    potential_square = F(216**2) + variance_numerator
    kinetic = 18 * omega
    potential = 216 / omega**2
    energy = kinetic + potential
    superspin_moment = kinetic_casimir * kinetic + potential_casimir * potential
    h_squared = 333 * omega**2 + F(7632) / omega + potential_square / omega**4
    assert kinetic_casimir == F(860, 3)
    assert potential_casimir == F(938, 3)
    assert variance_numerator == 5670 and potential_square == 52326
    assert (energy, superspin_moment, h_squared) == (78, 22984, 6187)
    result = {
        "width": str(omega),
        "kinetic_casimir": str(kinetic_casimir),
        "potential_casimir": str(potential_casimir),
        "potential_variance_coefficient": str(variance_numerator),
        "potential_square_coefficient": str(potential_square),
        "energy": str(energy),
        "h_superspin_casimir": str(superspin_moment),
        "h_squared": str(h_squared),
        "charge_image_energy": str(h_squared / energy),
        "scope": "Exact scalar contractions conditional on the analytic identities in the note; no binding claim.",
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
