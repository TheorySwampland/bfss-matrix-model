"""Check only the new clock-untwist and old-source budget identities.

Run: uv run --with sympy python bfss-old-source-clock-bridge.py
No trajectory or accepted coefficient is evaluated.
"""

import json
import sympy as s


theta, action, action0, energy, tau = s.symbols("theta I I0 E tau", real=True)
h0 = s.Function("h0")
ef = h0(action)-h0(action0)
omega = s.diff(h0(action), action)
generator = tau*ef
augmented = h0(action)+energy


def bracket(f, g):
    return s.expand(
        s.diff(f, theta)*s.diff(g, action)-s.diff(f, action)*s.diff(g, theta)
        +s.diff(f, energy)*s.diff(g, tau)-s.diff(f, tau)*s.diff(g, energy)
    )


assert bracket(theta, generator) == tau*omega
assert bracket(action, generator) == 0
assert bracket(energy, generator) == ef
assert bracket(tau, generator) == 0
assert bracket(theta+omega*tau, augmented) == 0
assert s.simplify(augmented-(h0(action0)+energy+ef)) == 0
assert ef.subs(action, action0) == 0

# In the remaining-clock convention L4=-h D_tau-B, D_tau=-i d_tau.
h, fast_energy, matrix_symbol = s.symbols("h Ef B", real=True, nonzero=True)
f = s.Function("f")(tau)
unitary = s.exp(s.I*tau*fast_energy/h)
lproduct = lambda g: fast_energy*g+s.I*h*s.diff(g, tau)-matrix_symbol*g
lquartic = lambda g: s.I*h*s.diff(g, tau)-matrix_symbol*g
assert s.simplify(lproduct(unitary*f)-unitary*lquartic(f)) == 0
assert unitary.subs(fast_energy, 0) == 1

delta, amplitude, clock_coefficient, frequency = s.symbols(
    "delta Lambda tfrak omega", positive=True)
angle_shift = frequency*clock_coefficient/(delta*amplitude)
assert s.diff(angle_shift, amplitude) == (
    -frequency*clock_coefficient/(delta*amplitude**2))

remainder = delta**6+h*delta**2+h**2
comparison = s.expand(remainder/(h*delta))
assert comparison == delta**5/h+delta+h/delta
bulk_source = remainder/s.sqrt(delta)
endpoint_current = h*s.sqrt(delta)
assert s.simplify(bulk_source/endpoint_current-comparison) == 0
fifth_sum = 1/(1-s.Rational(1,9)**5)
first_sum = 1/(1-s.Rational(1,9))
assert first_sum == s.Rational(9,8)
assert fifth_sum < first_sum

result = {
    "status": "New same-source clock/product and comparison-budget identities checked",
    "all_assertions_passed": True,
    "sympy_version": s.__version__,
    "canonical_generator": "tau*(h0(I)-h0(I0))",
    "new_fast_angle": "theta+omega(I)*tau",
    "new_slow_energy": "H4_new=H4_old+h0(I)-h0(I0)",
    "unitary": "exp(i*tau*Efhat/h)",
    "product_identity": "U* (Efhat-h*D_tau-B_h) U=-h*D_tau-B_h",
    "old_fast_kernel": "U=I on D_theta a=0",
    "relative_slow_displacement": "O(abs(Ef)/delta^4)",
    "relative_amplitude_fast_angle_derivative": str(s.diff(angle_shift, amplitude)),
    "one_annulus_comparison_ratio": str(comparison),
    "geometric_fifth_power_constant": str(fifth_sum),
    "geometric_first_power_constant": str(first_sum),
    "chain_comparison_ratio": "C*(Delta^5/h+Delta+h/delta_start)",
    "unchanged_sufficient_window": "Delta=o(h^(1/5)); h/delta_start -> 0",
    "scope": "Exact averaged product identity and actual transferred-source budget; no homogeneous fixed-distance BFSS bridge",
    "no_trajectory_or_old_coefficient_evaluation": True,
}
print(json.dumps(result, indent=2, sort_keys=True))
