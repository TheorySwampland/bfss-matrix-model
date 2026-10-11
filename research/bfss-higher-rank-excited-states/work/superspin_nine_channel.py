"""Exact positive-conjugation threshold upper certificate for superspin 9^3.

Run with: uv run python <this-file>
"""

from fractions import Fraction as F
import json

from su2_krylov_trial import certificate


if __name__ == "__main__":
    result = certificate(F(3), (F(37), F(-16), F(1)), determinant_power=3)
    assert F(result["energy_upper"]) == F(51534881, 1043076)
    assert F(result["energy_upper"]) < F(49407, 1000)
    result["channel"] = {
        "superspin": [9, 9, 9, 0],
        "relative_harmonic_degree": 6,
        "color_conjugation": "+",
        "convention": "Canonical exterior lift fixed in superspin-exterior-threshold.md",
        "inequality": "tau^W_((9,9,9,0),+) <= e2(9,9,3,0) <= 51534881/1043076",
    }
    print(json.dumps(result, indent=2))
