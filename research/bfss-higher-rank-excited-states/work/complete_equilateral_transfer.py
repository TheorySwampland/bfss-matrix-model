"""New integer contraction for complete-equilateral-transfer.md, equation (17).

Run from the repository root with:
uv run --no-project python research/bfss-higher-rank-excited-states/work/complete_equilateral_transfer.py

The imported contact certificate guards its main function. Its existing tests
are not run here; this certificate evaluates only the new fermionic target.
"""

from actual_double_short_overlap import (
    accumulate,
    act,
    discard_zero,
    dot,
    multiply,
    negate,
    pair,
    wedge,
)


def combine(*terms):
    result = {}
    for scale, state in terms:
        for mask, value in state.items():
            accumulate(result, mask, multiply(scale, value))
    return discard_zero(result)


def cross(first, second):
    return combine(
        ((1, 0), pair({first: 1, second: 1})),
        ((-1, 0), pair({first: 1})),
        ((-1, 0), pair({second: 1})),
    )


def main():
    one, minus = (1, 0), (-1, 0)
    root, minus_root = (0, 1), (0, -1)
    plus = [(0, 4, one), (1, 4, one), (0, 5, root), (1, 5, minus_root)]
    negative = [(2, 6, one), (3, 6, one), (2, 7, root), (3, 7, minus_root)]
    collinear = plus + [(i, j, negate(c)) for i, j, c in negative]
    bend = [
        (0, 6, one), (1, 6, minus), (0, 7, root), (1, 7, root),
        (2, 4, one), (3, 4, minus), (2, 5, root), (3, 5, root),
    ]
    split_integer = wedge(pair({0: -1, 1: 1}), pair({2: -1, 3: 1}))
    beta_integer = act(plus + negative, split_integer)
    d_integer = combine(
        (one, wedge(pair({2: 1}), pair({3: 1}))),
        (minus, wedge(pair({0: 1}), pair({1: 1}))),
    )
    e_integer = combine(
        (
            minus,
            wedge(
                combine((one, pair({2: 1})), (one, pair({0: 1}))),
                cross(1, 3),
            ),
        ),
        (
            one,
            wedge(
                cross(0, 2),
                combine((one, pair({3: 1})), (one, pair({1: 1}))),
            ),
        ),
    )

    result = {
        "e_integer_norm_squared": dot(e_integer, e_integer),
        "d_integer_e_integer": dot(d_integer, e_integer),
        "A_moment_numerator": dot(e_integer, act(collinear, beta_integer)),
        "B_moment_numerator": dot(e_integer, act(bend, beta_integer)),
    }
    assert result == {
        "e_integer_norm_squared": (32, 0),
        "d_integer_e_integer": (0, 0),
        "A_moment_numerator": (0, 0),
        "B_moment_numerator": (-288, 0),
    }
    for name, value in result.items():
        print(f"{name}: {value}")
    print("Physical moments at a = 1: <e,A beta> = 0; <e,B beta> = -9/2.")
    print("Moment denominator: 64. All coefficients of sqrt(3) vanish.")


if __name__ == "__main__":
    main()
