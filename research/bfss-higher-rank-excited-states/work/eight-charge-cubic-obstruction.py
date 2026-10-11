"""Exact signed-permutation certificate for the positive-charge cubic block.

Run from the research unit:
uv run --no-project python work/eight-charge-cubic-obstruction.py

Every arithmetic operation is on Gaussian integers of magnitude below 1000.
The complex type represents these values exactly; no sampled coordinates or
floating-point tolerance is used.
"""

from collections import defaultdict
from itertools import combinations, permutations
import json


def bits(index):
    return tuple((index >> (3 - j)) & 1 for j in range(4))


def gamma(index, spinor):
    """Return the nonzero entry of gamma[index] e_spinor."""
    digit = bits(spinor)
    if index == 8:
        return spinor, (-1) ** sum(digit)
    plane = index // 2
    sign = (-1) ** sum(digit[:plane])
    if index % 2:
        sign *= 1j * (-1) ** digit[plane]
    return spinor ^ (1 << (3 - plane)), sign


def gamma_pair(i, j, spinor):
    target, phase = gamma(j, spinor)
    target, second = gamma(i, target)
    return target, phase * second


def cubic_tensor(charge):
    """Unnormalized spin symmetrization of the cyclic K K V coefficient."""
    result = defaultdict(complex)
    for shift in range(3):
        v, w, z = charge[shift:] + charge[:shift]
        for i in range(9):
            a, first = gamma(i, v)
            for j in range(9):
                if i == j:
                    continue
                b, second = gamma(j, w)
                c, third = gamma_pair(i, j, z)
                value = first * second * third
                for order in permutations((a, b, c)):
                    result[order] += value
    return {key: value for key, value in result.items() if value}


def metric(spinor):
    phase = 1
    for i in (7, 5, 3, 1):
        spinor, factor = gamma(i, spinor)
        phase *= factor
    return spinor, phase


def vector_spinor(charge):
    """r_I = sum_cyclic,J (v^t C gamma^IJ w) gamma^J z."""
    result = defaultdict(complex)
    for shift in range(3):
        v, w, z = charge[shift:] + charge[:shift]
        for i in range(9):
            for j in range(9):
                if i == j:
                    continue
                target, phase = gamma_pair(i, j, w)
                target, factor = metric(target)
                if target != v:
                    continue
                c, third = gamma(j, z)
                result[i, c] += phase * factor * third
    return {key: value for key, value in result.items() if value}


def factorized_tensor(charge):
    """Twice the cubic tensor, in its gamma-traceless vector-spinor form."""
    r = vector_spinor(charge)
    trace = defaultdict(complex)
    for (i, c), value in r.items():
        target, phase = gamma(i, c)
        trace[target] += phase * value
    assert not any(trace.values())
    result = defaultdict(complex)
    for (i, c), value in r.items():
        for b in range(16):
            a, phase = metric(b)
            a, factor = gamma(i, a)
            for order in permutations((a, b, c)):
                result[order] += phase * factor * value
    return {key: value for key, value in result.items() if value}


def creator(charge, color):
    spinor, phase = gamma(2 * color, charge)
    if sum(bits(spinor)[:3]) < 2:
        return None
    return spinor, phase


def pairing(vector, creation):
    if creation is None:
        return 0
    target, phase = metric(creation[0])
    if vector[0] != target:
        return 0
    return vector[1] * phase * creation[1]


def sign(order):
    return (-1) ** sum(
        order[i] > order[j]
        for i in range(len(order)) for j in range(i + 1, len(order))
    )


def determinant(matrix):
    return sum(
        sign(order) * matrix[0][order[0]] * matrix[1][order[1]]
        * matrix[2][order[2]]
        for order in permutations(range(3))
    )


def contracted_cubic(charge, complement):
    """Determinant contraction at X1=T1, X3=T2, X5=T3, f123=1."""
    value = 0
    for shift in range(3):
        v, w, z = charge[shift:] + charge[:shift]
        for color in permutations(range(3)):
            for i in range(9):
                for j in range(9):
                    if i == j:
                        continue
                    vector = (gamma(i, v), gamma(j, w), gamma_pair(i, j, z))
                    matrix = [
                        [pairing(vector[row], creator(c, color[row]))
                         for c in complement]
                        for row in range(3)
                    ]
                    value += sign(color) * determinant(matrix)
    return value


def real_integer(value):
    assert value.imag == 0
    assert value.real == int(value.real)
    return int(value.real)


def main():
    for charge in combinations(range(16), 3):
        tensor = cubic_tensor(charge)
        factorized = factorized_tensor(charge)
        assert factorized == {key: 2 * value for key, value in tensor.items()}

    positive = tuple(i for i in range(16) if sum(bits(i)[:3]) <= 1)
    middle = tuple(i for i in positive if sum(bits(i)[:3]) == 1)
    count_positive = sum(bool(cubic_tensor(c)) for c in combinations(positive, 3))
    count_middle = sum(bool(cubic_tensor(c)) for c in combinations(middle, 3))
    assert count_positive == 38
    assert count_middle == 20

    charge = (0b0010, 0b0011, 0b0100)
    spinor = (0b0010, 0b0010, 0b0101)
    witness = cubic_tensor(charge)[spinor]
    assert witness == -12

    total = 0
    first = None
    for selected in combinations(range(6), 3):
        remaining = tuple(i for i in range(6) if i not in selected)
        value = contracted_cubic(
            tuple(middle[i] for i in selected),
            tuple(middle[i] for i in remaining),
        )
        if first is None:
            first = value
        total += sign(selected + remaining) * value
    assert first == 18
    assert total == 288
    print(json.dumps({
        "vector_spinor_identity_basis_triples": 560,
        "vector_spinor_gamma_trace": 0,
        "nonzero_positive_triples": count_positive,
        "positive_triples": 56,
        "nonzero_middle_triples": count_middle,
        "middle_triples": 20,
        "witness_charge": [bits(i) for i in charge],
        "witness_fermion": [bits(i) for i in spinor],
        "witness_coefficient": real_integer(witness),
        "embedded_su2_first_determinant_contraction": real_integer(first),
        "embedded_su2_exterior_sum": real_integer(total),
    }, indent=2))


if __name__ == "__main__":
    main()
