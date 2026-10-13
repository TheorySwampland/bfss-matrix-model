"""Exact contact-source overlap certificate in the four-hole exterior space.

Run with uv run --no-project python work/actual_double_short_overlap.py.
The only coefficient field is Q(sqrt(3)); common powers of i and sqrt(2)
are extracted analytically. No numerical package or full Fock matrix is used.
"""


def multiply(left, right):
    """Multiply integer pairs representing a + b sqrt(3)."""
    a, b = left
    c, d = right
    return a * c + 3 * b * d, a * d + b * c


def add(left, right):
    return left[0] + right[0], left[1] + right[1]


def negate(value):
    return -value[0], -value[1]


def accumulate(state, mask, value):
    state[mask] = add(state.get(mask, (0, 0)), value)


def discard_zero(state):
    return {mask: value for mask, value in state.items() if value != (0, 0)}


def pair(family):
    """Unnormalized symplectic pair at the supplied family vector.

    A normalized local scalar is pair({j: 1}) / sqrt(2). Modes are ordered
    by family, then by the four flavor indices.
    """
    result = {}
    for first, second in ((0, 1), (2, 3)):
        for left, x in family.items():
            for right, y in family.items():
                p = 4 * left + first
                q = 4 * right + second
                sign = 1 if p < q else -1
                accumulate(result, (1 << p) | (1 << q), (sign * x * y, 0))
    return discard_zero(result)


def wedge(left, right):
    result = {}
    for first, a in left.items():
        for second, b in right.items():
            if first & second:
                continue
            value = multiply(a, b)
            inversion = sum(
                (second & ((1 << p) - 1)).bit_count()
                for p in range(32)
                if first >> p & 1
            )
            if inversion % 2:
                value = negate(value)
            accumulate(result, first | second, value)
    return discard_zero(result)


def act(edge, state):
    """Apply sum c_ij (a_i^* a_j - a_j^* a_i), equally in four flavors."""
    result = {}
    for mask, amplitude in state.items():
        for first, second, coefficient in edge:
            for flavor in range(4):
                p = 4 * first + flavor
                q = 4 * second + flavor
                for target, source, value in (
                    (p, q, coefficient),
                    (q, p, negate(coefficient)),
                ):
                    if not mask >> source & 1 or mask >> target & 1:
                        continue
                    intermediate = mask ^ (1 << source)
                    sign_count = (
                        (mask & ((1 << source) - 1)).bit_count()
                        + (intermediate & ((1 << target) - 1)).bit_count()
                    )
                    output = multiply(amplitude, value)
                    if sign_count % 2:
                        output = negate(output)
                    accumulate(result, intermediate | (1 << target), output)
    return discard_zero(result)


def dot(left, right):
    result = (0, 0)
    for mask, value in left.items():
        result = add(result, multiply(value, right.get(mask, (0, 0))))
    return result


def main():
    one, minus, root, minus_root = (1, 0), (-1, 0), (0, 1), (0, -1)
    plus = [(0, 4, one), (1, 4, one), (0, 5, root), (1, 5, minus_root)]
    negative = [(2, 6, one), (3, 6, one), (2, 7, root), (3, 7, minus_root)]
    collinear = plus + [(i, j, negate(c)) for i, j, c in negative]
    bend = [
        (0, 6, one), (1, 6, minus), (0, 7, root), (1, 7, root),
        (2, 4, one), (3, 4, minus), (2, 5, root), (3, 5, root),
    ]
    operator = {"A": collinear, "B": bend}

    # K = K_integer / 8, beta = -i beta_integer / 8,
    # w = target_integer / (2 sqrt(2)), A,B = i R_A,R_B / sqrt(2).
    k_integer = wedge(pair({0: -1, 1: 1}), pair({2: -1, 3: 1}))
    beta_integer = act(plus + negative, k_integer)
    target_integer = wedge(pair({2: 1}), pair({3: 1}))
    for mask, value in wedge(pair({0: 1}), pair({1: 1})).items():
        accumulate(target_integer, mask, negate(value))
    target_integer = discard_zero(target_integer)

    assert dot(k_integer, k_integer) == (64, 0)
    assert dot(beta_integer, beta_integer) == (1536, 0)
    assert dot(target_integer, target_integer) == (8, 0)
    assert all(mask.bit_count() == 4 for mask in beta_integer)
    print("Exact norms: ||K||^2 = 1, ||beta||^2 = 24, ||w||^2 = 1.")

    for letter in "AB":
        numerator = dot(target_integer, act(operator[letter], beta_integer))
        assert numerator == (0, 0)
        print(f"First moment {letter}: numerator {numerator}, denominator 32.")

    expected = {"AAA": 0, "AAB": 0, "ABA": 0, "ABB": 18,
                "BAA": 0, "BAB": -18, "BBA": -54, "BBB": 0}
    for word, value in expected.items():
        state = beta_integer
        for letter in reversed(word):
            state = act(operator[letter], state)
        numerator = negate(dot(target_integer, state))
        assert numerator == (64 * value, 0)
        print(f"Cubic moment {word}: numerator {numerator}, denominator 64.")


if __name__ == "__main__":
    main()
