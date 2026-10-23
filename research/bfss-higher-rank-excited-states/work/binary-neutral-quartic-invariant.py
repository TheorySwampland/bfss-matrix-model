"""Exact Spin(8) x SU(2) invariant count in the full neutral Clifford grade."""

from collections import Counter
from itertools import permutations, product
from math import comb
from pathlib import Path
import json


def permutation_sign(p):
    inversions = sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))
    return (-1) ** inversions


def add_weight(a, b):
    return tuple(x + y for x, y in zip(a, b))


zero = (0, 0, 0, 0, 0)
# Twice the Spin(8) weights: both real half-spinors together have all 16 signs.
# SU(2) weights use the fundamental unit, so the child adjoint has -2, 0, 2.
weights = []
for spin in product((-1, 1), repeat=4):
    for color_weight in (-2, 0, 2):
        weights.append((spin + (color_weight,), 0))
    weights.append((spin + (0,), 1))
assert len(weights) == 64

# Count the exterior character, separately by total grade and center degree.
characters = {(0, 0): Counter({zero: 1})}
for weight, center_degree in weights:
    for degree in range(4, 0, -1):
        for center in range(degree, -1, -1):
            previous = characters.get((degree - 1, center - center_degree), {})
            if not previous:
                continue
            target = characters.setdefault((degree, center), Counter())
            target.update({add_weight(w, weight): n for w, n in previous.items()})

# Weyl numerator: shifts rho - w rho. D4 rho is (3,2,1,0);
# spin coordinates above are doubled. The SU(2) rho is 1.
rho = (6, 4, 2, 0)
weyl = []
for perm in permutations(range(4)):
    for signs in product((-1, 1), repeat=4):
        if signs[0] * signs[1] * signs[2] * signs[3] != 1:
            continue
        wrho = tuple(signs[i] * rho[perm[i]] for i in range(4))
        shift = tuple(rho[i] - wrho[i] for i in range(4))
        sign = permutation_sign(perm)
        weyl.extend([(shift + (0,), sign), (shift + (2,), -sign)])
assert len(weyl) == 384
assert len({shift for shift, _ in weyl}) == 384

def invariant_multiplicity(character):
    return sum(sign * character.get(shift, 0) for shift, sign in weyl)


dimension = {}
invariant = {}
center_split = {}
for degree in range(5):
    parts = [characters.get((degree, center), {}) for center in range(degree + 1)]
    dimension[degree] = sum(sum(p.values()) for p in parts)
    assert dimension[degree] == comb(64, degree)
    center_split[degree] = [invariant_multiplicity(p) for p in parts]
    assert all(n >= 0 for n in center_split[degree])
    invariant[degree] = sum(center_split[degree])

# Independent dimension-only convolution for the 48 child and 16 center modes.
for degree in range(5):
    for center in range(degree + 1):
        actual = sum(characters.get((degree, center), {}).values())
        assert actual == comb(16, center) * comb(48, degree - center)

result = {
    "representation": "(8s + 8c) tensor (3 + 1)",
    "method": "exact exterior weight character and D4 x A1 Weyl numerator",
    "weyl_order": len(weyl),
    "exterior_dimension": dimension,
    "invariant_multiplicity": invariant,
    "invariant_by_center_degree": center_split,
    "scope": "Spin(8) x SU(2) invariant neutral grades only; no physical coefficient",
    "checks": "all exact dimension and nonnegative multiplicity checks passed",
}
output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
