# /// script
# dependencies = ["sympy"]
# ///
"""New transverse-traceless pair transfer for stationary P004 observation.

This three-polarization extraction computes only the two new O(7) tensor
entries a and b. Their sum is the zz -> zz row, where z is a unit null
out-of-plane polarization. It does not run the preceding mixed-pair
certificate. See stationary-higher-pair-transfer.md.
"""

import argparse
import json

import sympy as sp


ROOTS = ((0, 1), (1, 0), (0, 2), (2, 0), (1, 2), (2, 1))
POLARIZATIONS = ("y", "f", "g")


def commutator(left, right):
    return left * right - right * left


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", choices=("12", "23"), default="12")
    arguments = parser.parse_args()
    source_plus = (0, 1) if arguments.source == "12" else (1, 2)
    source_minus = source_plus[::-1]
    internal_plus = (1, 2) if arguments.source == "12" else (0, 1)
    internal_minus = internal_plus[::-1]
    creator = {
        (a, b, polarization): sp.Symbol(f"C{a + 1}{b + 1}{polarization}")
        for a, b in ROOTS
        for polarization in POLARIZATIONS
    }
    annihilator = {
        (a, b, polarization): sp.Symbol(f"A{a + 1}{b + 1}{polarization}")
        for a, b in ROOTS
        for polarization in POLARIZATIONS
    }
    center_e = sp.diag(-sp.Rational(1, 2), 0, sp.Rational(1, 2))
    center_y = sp.diag(0, sp.sqrt(3) / 2, 0)
    coordinate = {}
    momentum = {}
    for polarization in POLARIZATIONS:
        coordinate[polarization] = sp.zeros(3)
        momentum[polarization] = sp.zeros(3)
        for a, b in ROOTS:
            scale = 2 if polarization == "y" and {a, b} != {0, 2} else 1
            coordinate[polarization][a, b] = (
                scale
                * (creator[a, b, polarization] + annihilator[b, a, polarization])
                / sp.sqrt(2)
            )
            momentum[polarization][a, b] = (
                sp.I
                * (creator[a, b, polarization] - annihilator[b, a, polarization])
                / (scale * sp.sqrt(2))
            )

    orbital_commutator = sum(
        (
            commutator(coordinate[polarization], momentum[polarization])
            for polarization in POLARIZATIONS
        ),
        sp.zeros(3),
    )
    longitudinal_linear = sp.zeros(3)
    longitudinal_orbital = sp.zeros(3)
    for a, b in ROOTS:
        separation_e = center_e[a, a] - center_e[b, b]
        separation_y = center_y[a, a] - center_y[b, b]
        longitudinal_linear[a, b] = (
            -separation_y * momentum["y"][a, b] / separation_e
        )
        longitudinal_orbital[a, b] = (
            -orbital_commutator[a, b] / separation_e
        )

    expressions = {
        "V3": -sum(sp.trace(commutator(center_y, coordinate[p]) * commutator(coordinate["y"], coordinate[p])) for p in ("f", "g")),
        "K3": sp.trace(longitudinal_linear * longitudinal_orbital),
        "V4": -sum(sp.trace(commutator(coordinate[p], coordinate[q]) ** 2) for p,q in (("y","f"),("y","g"),("f","g"))) / 2,
        "K4": sp.trace(longitudinal_orbital**2) / 2,
    }
    variables = tuple(creator.values()) + tuple(annihilator.values())
    polynomials = {
        name: sp.Poly(sp.expand(expression), *variables)
        for name, expression in expressions.items()
    }

    def coefficient(name, monomial):
        return sp.simplify(polynomials[name].coeff_monomial(monomial))

    def cubic(monomial):
        potential = coefficient("V3", monomial)
        kinetic = coefficient("K3", monomial)
        return {"V3": potential, "K3": kinetic, "C3": potential + kinetic}

    result = {
        "edge_length": "1",
        "source_root": arguments.source,
        "target_root": "13",
        "initial_energy": "2",
        "entry": {},
    }
    for name, outgoing_plus, outgoing_minus in (
        ("a", "f", "g"),
        ("b", "g", "f"),
    ):
        transition = (
            annihilator[*source_plus, "f"]
            * annihilator[*source_minus, "g"]
            * creator[0, 2, outgoing_plus]
            * creator[2, 0, outgoing_minus]
        )
        potential = coefficient("V4", transition)
        kinetic = coefficient("K4", transition)
        virtual = sp.S.Zero
        intermediate = []
        for internal in POLARIZATIONS:
            first_plus = cubic(
                annihilator[*source_plus, "f"]
                * creator[0, 2, outgoing_plus]
                * creator[*internal_minus, internal]
            )
            last_plus = cubic(
                annihilator[*source_minus, "g"]
                * annihilator[*internal_minus, internal]
                * creator[2, 0, outgoing_minus]
            )
            first_minus = cubic(
                annihilator[*source_minus, "g"]
                * creator[2, 0, outgoing_minus]
                * creator[*internal_plus, internal]
            )
            last_minus = cubic(
                annihilator[*source_plus, "f"]
                * annihilator[*internal_plus, internal]
                * creator[0, 2, outgoing_plus]
            )
            for orientation, first, last in (
                ("plus", first_plus, last_plus),
                ("minus", first_minus, last_minus),
            ):
                product = sp.simplify(first["C3"] * last["C3"])
                if product != 0:
                    virtual -= product  # Q(H_f - 2)^(-1)Q = 1 here.
                    intermediate.append(
                        {
                            "orientation": orientation,
                            "internal_polarization": internal,
                            "energy": "3",
                            "from_source": first,
                            "to_target": last,
                            "product": product,
                        }
                    )
        result["entry"][name] = {
            "V4": potential,
            "K4": kinetic,
            "intermediate": intermediate,
            "virtual": sp.simplify(virtual),
            "total": sp.simplify(potential + kinetic + virtual),
        }
    eigenvalue = sp.simplify(result["entry"]["a"]["total"] + result["entry"]["b"]["total"])
    assert eigenvalue == -2
    result["symmetric_traceless_scalar"] = eigenvalue
    print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    main()
