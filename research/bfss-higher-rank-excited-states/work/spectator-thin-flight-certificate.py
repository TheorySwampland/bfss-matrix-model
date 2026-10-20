"""Enclose a new first-flight coefficient, without recomputing the Lamé spectrum.

Run with:
    uv run python research/bfss-higher-rank-excited-states/work/spectator-thin-flight-certificate.py

The interval arithmetic widens every binary64 arithmetic result by one adjacent
floating-point number. The polynomial ODE is advanced by Taylor order 10. Each
step first proves a Picard enclosure, then bounds the Taylor remainder on that
enclosure. No numerical solver, sampled error estimate, or old coefficient
certificate is used.
"""

from dataclasses import dataclass
from math import inf, isfinite, nextafter


def down(value):
    return nextafter(value, -inf)


def up(value):
    return nextafter(value, inf)


@dataclass(frozen=True)
class Interval:
    lo: float
    hi: float

    @staticmethod
    def point(value):
        return Interval(float(value), float(value))

    @staticmethod
    def cast(value):
        return value if isinstance(value, Interval) else Interval.point(value)

    def __add__(self, other):
        other = self.cast(other)
        return Interval(down(self.lo + other.lo), up(self.hi + other.hi))

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-self.cast(other))

    def __rsub__(self, other):
        return self.cast(other) + (-self)

    def __mul__(self, other):
        other = self.cast(other)
        product = (
            self.lo * other.lo,
            self.lo * other.hi,
            self.hi * other.lo,
            self.hi * other.hi,
        )
        assert all(isfinite(item) for item in product)
        return Interval(down(min(product)), up(max(product)))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.cast(other)
        assert other.lo > 0 or other.hi < 0
        reciprocal = Interval(down(1.0 / other.hi), up(1.0 / other.lo))
        return self * reciprocal

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        result = self.point(1)
        for _ in range(exponent):
            result = result * self
        return result

    def strictly_contains(self, other):
        return self.lo < other.lo and other.hi < self.hi

    def __str__(self):
        return f"[{self.lo:.17g}, {self.hi:.17g}]"


ZERO = Interval.point(0)
ALPHA = Interval.point(5) / 7
STEP = 1 / 64
ORDER = 10
LEFT_STEP = 149
RIGHT_STEP = 151


def vector_field(state):
    w, p, f, d = state
    return [p, -(w**3), d, -ALPHA * w * w * f]


def triple_coefficient(first, second, third, degree):
    result = ZERO
    for left in range(degree + 1):
        for middle in range(degree + 1 - left):
            right = degree - left - middle
            result = result + first[left] * second[middle] * third[right]
    return result


def jet(initial):
    coefficient = [[ZERO for _ in range(ORDER + 1)] for _ in initial]
    for component, value in enumerate(initial):
        coefficient[component][0] = value
    w, p, f, d = coefficient
    for degree in range(ORDER):
        divisor = degree + 1
        w[degree + 1] = p[degree] / divisor
        p[degree + 1] = -triple_coefficient(w, w, w, degree) / divisor
        f[degree + 1] = d[degree] / divisor
        d[degree + 1] = (
            -ALPHA * triple_coefficient(w, w, f, degree) / divisor
        )
    return coefficient


def polynomial(coefficient, argument):
    value = coefficient[ORDER - 1]
    for degree in range(ORDER - 2, -1, -1):
        value = value * argument + coefficient[degree]
    return value


def advance(initial):
    radius = Interval(-1 / 16, 1 / 16)
    box = [value + radius for value in initial]
    time = Interval(0, STEP)
    image = [
        value + time * slope
        for value, slope in zip(initial, vector_field(box), strict=True)
    ]
    assert all(
        outer.strictly_contains(inner)
        for outer, inner in zip(box, image, strict=True)
    ), "Picard enclosure failed"
    coefficient = jet(initial)
    remainder = jet(box)
    endpoint = []
    whole_step = []
    for component in range(4):
        endpoint.append(
            polynomial(coefficient[component], Interval.point(STEP))
            + remainder[component][ORDER] * Interval.point(STEP) ** ORDER
        )
        whole_step.append(
            polynomial(coefficient[component], time)
            + remainder[component][ORDER] * time**ORDER
        )
    return endpoint, whole_step


state = [Interval.point(value) for value in (1, 0, 1, 0)]
left_state = None
root_derivative = None
positive_step_count = 0
for step_index in range(RIGHT_STEP):
    state, whole_step = advance(state)
    if step_index < LEFT_STEP:
        assert whole_step[2].lo > 0, "An earlier zero was not excluded"
        positive_step_count += 1
    else:
        derivative = whole_step[3]
        root_derivative = (
            derivative
            if root_derivative is None
            else Interval(
                min(root_derivative.lo, derivative.lo),
                max(root_derivative.hi, derivative.hi),
            )
        )
    if step_index + 1 == LEFT_STEP:
        left_state = state

assert left_state is not None and root_derivative is not None
assert left_state[2].lo > 0
assert state[2].hi < 0
assert root_derivative.lo > -(Interval.point(27) / 50).lo
assert root_derivative.hi < -(Interval.point(1) / 2).hi

print("ODE: W'=P, P'=-W^3, F'=D, D'=-(5/7) W^2 F")
print("Initial data: (W,P,F,D)=(1,0,1,0)")
print(f"Taylor order: {ORDER}; step: 1/64; steps: {RIGHT_STEP}")
print(f"Successful Picard enclosures: {RIGHT_STEP}")
print(f"Strictly positive whole-step F enclosures: {positive_step_count}")
print(f"F(149/64): {left_state[2]}")
print(f"F(151/64): {state[2]}")
print(f"F' throughout [149/64,151/64]: {root_derivative}")
print("Certified first zero: 149/64 < T_turn < 151/64")
print("Certified first-zero slope: 1/2 < d_turn=-F'(T_turn) < 27/50")
