from fractions import Fraction
from hashlib import sha256

I3 = (1, 0, 0, 0, 1, 0, 0, 0, 1)
Z3 = (0,) * 9
L3 = [
    (0, 0, 0, 0, 0, 1, 0, -1, 0),
    (0, 0, -1, 0, 0, 0, 1, 0, 0),
    (0, 1, 0, -1, 0, 0, 0, 0, 0),
]

def mul3(a, b):
    return tuple(
        sum(a[3*i+k] * b[3*k+j] for k in range(3))
        for i in range(3) for j in range(3)
    )

color = {}
for mask in range(1, 512):
    a = I3
    for j in range(8, -1, -1):
        if (mask >> j) & 1:
            a = mul3(a, L3[j % 3])
    size = mask.bit_count()
    sign = (-1) ** (size * (size - 1) // 2)
    color[mask] = tuple(sign * x for x in a)

previous = {0: I3}
traces = []
for order in range(1, 10):
    current = {}
    for mask in range(1, 512):
        if mask.bit_count() < order:
            continue
        total = list(Z3)
        sub = mask
        while sub:
            rest = mask ^ sub
            if rest in previous:
                inversions = sum(
                    (rest & ((1 << j) - 1)).bit_count()
                    for j in range(9) if (sub >> j) & 1
                )
                term = mul3(color[sub], previous[rest])
                sign = (-1) ** inversions
                total = [x + sign*y for x, y in zip(total, term)]
            sub = (sub - 1) & mask
        current[mask] = tuple(total)
    traces.append(sum(current[511][j] for j in (0, 4, 8)))
    previous = current

assert traces == [-1, -8, 54, 276, 360, 144, 0, 0, 0]
coefficient = sum(
    Fraction((-1)**(r+1) * value, r * 2**r)
    for r, value in enumerate(traces, 1)
)
assert coefficient == Fraction(5, 16)
assert 8 * coefficient == Fraction(5, 2)

from sympy import Matrix, eye, zeros, kronecker_product, I
from sympy.polys.matrices import DomainMatrix
from sympy.polys.domains import ZZ_I

# Replacing each Pauli Y by this real matrix contributes a factor i.
pauli_real = {
    "I": eye(2),
    "X": Matrix([[0, 1], [1, 0]]),
    "Y": Matrix([[0, -1], [1, 0]]),
    "Z": Matrix([[1, 0], [0, -1]]),
}
words = [
    "ZIII", "XIII", "YYII", "YZYI", "YXYZ",
    "YZZY", "YXIY", "YZXY", "YXYX",
]
gamma = [
    (-1)**(word.count("Y") // 2)
    * kronecker_product(*(pauli_real[x] for x in word))
    for word in words
]
assert all(g.T == g and g*g == eye(16) for g in gamma)
assert all(
    gamma[j]*gamma[k] + gamma[k]*gamma[j] == zeros(16)
    for j in range(9) for k in range(j)
)
volume = eye(16)
for g in gamma:
    volume = volume * g
assert volume == eye(16)

color_matrix = [Matrix(3, 3, entries) for entries in L3]
identity = DomainMatrix.eye((48, 48), ZZ_I).to_dense()
q_integer = identity
for j in range(9):
    a = kronecker_product(color_matrix[j % 3], gamma[j])
    factor = 4*eye(48) - a*a + 3*I*a
    factor = DomainMatrix.from_Matrix(factor).convert_to(ZZ_I).to_dense()
    q_integer = factor * q_integer
matrix = (
    identity * ZZ_I.convert(I * 4**90)
    - q_integer.pow(10)
)
determinant = ZZ_I.to_sympy(matrix.det())
real, imag = map(int, determinant.as_real_imag())
assert real < 0 and imag > 0
assert len(str(abs(real))) == len(str(abs(imag))) == 2796
assert sha256(str(real).encode()).hexdigest() == (
    "e61479853ee1e21bf798ddbaad50b0d5bd7ed24200a456e5404dc6c26736be78"
)
assert sha256(str(imag).encode()).hexdigest() == (
    "555de53312d7ccf25b8cf6a106e413872f343de7ecb44c0e17d06e49d7eae637"
)
print("Exact ninth coefficient: +(5/2)i")
print("Exact repeated-path real part of trace: strictly negative")
