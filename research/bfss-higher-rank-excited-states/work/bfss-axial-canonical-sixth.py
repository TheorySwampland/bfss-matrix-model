"""Direct certified canonical pure-cubic sixth coefficient in the axial factor.

Run:
    uv run --with python-flint python bfss-axial-canonical-sixth.py

The newly derived coefficient is d_can = 3 - 9*mean(W^2)/mu.
This source evaluates that closed expression with Arb balls and geometric
tails; it does not rerun the earlier static-cell or dynamic-launch solver.
"""

import json

import flint
from flint import arb, ctx

ctx.prec = 224
zero = arb(0)
one = arb(1)
pi = arb.pi()
mu = arb("0.4569465810444636", "0.000000000001")

# Binomial integral series for K(1/2), with positive ratio < 1/2.
term = one
partial = zero
k_count = 160
for n in range(k_count):
    partial += term
    term *= arb(2*n+1)**2 / (8*arb(n+1)**2)
k_tail_upper = (2*term).upper()
elliptic_k = pi*(partial + arb(0, k_tail_upper))/2
omega = pi*arb(2).sqrt()/(2*elliptic_k)

# If nu=exp(-pi), W has sine coefficients
# 4*omega*nu^n/(1-nu^(2n)).
# Parseval gives mean(W^2)=8*omega^2 sum r^n/(1-r^n)^2,
# r=exp(-2*pi).
ratio = (-2*pi).exp()
mode_count = 12
series = sum((ratio**n/(1-ratio**n)**2
              for n in range(1, mode_count+1)), zero)
tail_upper = (
    ratio**(mode_count+1)
    / ((1-ratio)*(1-ratio**(mode_count+1))**2)
).upper()
mean_w_squared = 8*omega**2*(series + arb(0, tail_upper))
coefficient = 3 - 9*mean_w_squared/mu
energy_one_coefficient = arb(3).sqrt()*coefficient
poincare_upper = (arb(1)/3-mu**2)/(4*omega**2)
poincare_lower_coefficient = 3-9*poincare_upper/mu

assert mean_w_squared > 0
assert mean_w_squared < poincare_upper
assert coefficient > arb(3)/2
assert coefficient < 3
assert tail_upper < arb("1e-35")


def record(value):
    return value.str(45)


result = {
    "status": "Certified closed canonical pure-cubic sixth coefficient at zero slow momentum",
    "normalization": "Orthogonal dynamical configuration gauge; fixed fast action; zero classical charges; A=1",
    "formula": "d_can = 3 - 9*mean(W^2)/mu, W'=q^2-mu and mean(W)=0",
    "scope": "Complete y^6 coefficient of H6(Q,0); momentum-dependent H6 and quantum matrix terms are not computed",
    "python_flint_version": flint.__version__,
    "precision_bits": ctx.prec,
    "accepted_mu": record(mu),
    "K_binomial_term_count": k_count,
    "W_squared_series_term_count": mode_count,
    "K_tail_upper_before_pi_over_2": record(k_tail_upper),
    "elliptic_K": record(elliptic_k),
    "omega": record(omega),
    "geometric_ratio_exp_minus_2pi": record(ratio),
    "W_squared_series_tail_upper": record(tail_upper),
    "mean_W_squared": record(mean_w_squared),
    "d_canonical_A1": record(coefficient),
    "d_canonical_energy_one": record(energy_one_coefficient),
    "poincare_upper_for_mean_W_squared": record(poincare_upper),
    "poincare_lower_for_d_canonical": record(poincare_lower_coefficient),
    "analytic_parameter_free_bound": "3/2 < d_can < 3",
    "all_assertions_passed": True,
}
print(json.dumps(result, indent=2, sort_keys=True))
