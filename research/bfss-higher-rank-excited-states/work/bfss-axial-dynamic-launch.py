"""New slow-acceleration contribution to the BFSS turning-section launch.

Run:
    uv run --with python-flint python bfss-axial-dynamic-launch.py

This computes a new Green response, not a second BFSS trajectory. Arb balls,
explicit Fourier tails, a spectral gap, and a residual Sobolev bound enclose
the displayed coefficients. No bound for the remaining nonlinear canonical
map is inferred from a certified coefficient.
"""

import json

from flint import arb, arb_mat, ctx

ctx.prec = 224
one = arb(1)
zero = arb(0)
pi = arb.pi()
sqrt2 = arb(2).sqrt()
sqrt3 = arb(3).sqrt()

# Reuse the accepted coefficient enclosure; do not rerun its certificate.
mu = arb("0.4569465810444636", "0.000000000001")
kappa = arb("0.7266024339384262", "0.000000000001")
k_average = arb(2) * (kappa - arb(1) / 4) / 3

# K(1/2) = pi/2 sum_n [binomial(2n,n)/4^n]^2 2^-n.
# Successive positive terms have ratio < 1/2. The omitted tail is bounded
# by twice the first omitted term. This is a new constants enclosure for
# the new Green problem, not a repeat of the preceding Fourier output.
k_term = one
k_sum = zero
for n in range(160):
    k_sum += k_term
    k_term *= arb(2*n + 1)**2 / (8 * arb(n + 1)**2)
elliptic_k = pi * (k_sum + arb(0, (2*k_term).upper())) / 2
omega = pi * sqrt2 / (2 * elliptic_k)
nome = (-pi).exp()
q_prefactor = 2 * sqrt2 * pi / elliptic_k
d_prefactor = 2 * pi*pi / (elliptic_k*elliptic_k)
q_count = 28
d_count = 28
solve_count = 12


def add(left, right, factor=one):
    result = dict(left)
    for index, value in right.items():
        result[index] = result.get(index, zero) + factor * value
    return result


def multiply(left, right):
    result = {}
    for i, a in left.items():
        for j, b in right.items():
            result[i+j] = result.get(i+j, zero) + a*b
    return result


def q_coefficient(index):
    n = (abs(index) - 1) // 2
    return q_prefactor * nome**n * nome.sqrt() / (2 * (1 + nome**(2*n+1)))


def d_coefficient(index):
    if index == 0:
        return mu
    if index % 2:
        return zero
    n = abs(index) // 2
    return d_prefactor * n * nome**n / (1 - nome**(2*n))


q = {sign*(2*n+1): q_coefficient(2*n+1)
     for n in range(q_count) for sign in [-1, 1]}
d = {2*n: d_coefficient(2*n) for n in range(-d_count, d_count+1)}
u = {index: value / (index*omega)**2 for index, value in q.items()}
source_coefficient = 1/mu - mu
source = {index: (source_coefficient - (index*omega)**2)*value
          for index, value in q.items()}
# q' W has the real Laurent coefficient sum_(n+m=l) (n/m) q_n d_m.
for n, qn in q.items():
    for m, dm in d.items():
        if m:
            source[n+m] = source.get(n+m, zero) + 2*arb(n)*qn*dm/m

tail_base = q_prefactor * nome**q_count * nome.sqrt()
odd_start = 2*q_count + 1
tail_q = tail_base/(1-nome)
tail_q_prime = tail_base*omega * (
    odd_start/(1-nome) + 2*nome/(1-nome)**2
)
tail_q_second = tail_base*omega**2 * (
    odd_start**2/(1-nome)
    + 4*odd_start*nome/(1-nome)**2
    + 4*nome*(1+nome)/(1-nome)**3
)
start = d_count + 1
w_bound = d_prefactor/omega * nome/((1-nome)*(1-nome**2))
tail_w = d_prefactor/omega * nome**start / (
    (1-nome)*(1-nome**(2*start))
)
tail_d = 2*d_prefactor*nome**start / (1-nome**(2*start)) * (
    start/(1-nome) + nome/(1-nome)**2
)
tail_source = (
    source_coefficient.abs_upper()*tail_q + tail_q_second
    + 2*(tail_q_prime*w_bound + (1+tail_q_prime)*tail_w)
)

matrix = arb_mat(solve_count+1, solve_count+1)
rhs = arb_mat(solve_count+1, 1)
for i in range(solve_count):
    ki = 2*i+1
    rhs[i, 0] = sqrt2*source.get(ki, zero)
    for j in range(solve_count):
        kj = 2*j+1
        matrix[i, j] = (
            ((ki*omega)**2 if i == j else zero)
            - 2*(d_coefficient(ki-kj)+d_coefficient(ki+kj))
        )
    matrix[i, solve_count] = sqrt2*q_coefficient(ki)
    matrix[solve_count, i] = sqrt2*q_coefficient(ki)
solution = matrix.solve(rhs)
# Freeze exact dyadic midpoints as a finite test polynomial. The Galerkin
# solve is only a guide; the full residual below certifies its error.
vector = [solution[i, 0].mid() for i in range(solve_count)]
trial = {sign*(2*i+1): value/sqrt2
         for i, value in enumerate(vector) for sign in [-1, 1]}
second = {index: -(index*omega)**2*value for index, value in trial.items()}
residual = add(add(source, second), multiply(d, trial), arb(2))
finite_residual_norm = sum(
    (value.abs_upper()**2 for value in residual.values()), zero
).sqrt()
trial_norm = sum((value*value for value in vector), zero).sqrt()
residual_bound = (
    finite_residual_norm + tail_source + 2*tail_d*trial_norm
).upper()
projection = sum(
    (sqrt2*q_coefficient(2*i+1)*value for i, value in enumerate(vector)), zero
) / mu
projected_value_at_zero = sqrt2*sum(vector, zero) - projection

# On even half-antiperiodic functions perpendicular to q:
# gap >= 9*omega^2-2 >= 7. If Je=R, then
# ||e'||_2 <= ||R||_2 sqrt(1/7+2/49), and
# |e(0)| <= pi/(2*omega) ||e'||_2.
gap = arb(7)
point_error = (
    pi/(2*omega)*residual_bound*(1/gap+2/gap**2).sqrt()
).upper()
psi0 = projected_value_at_zero + arb(0, point_error)

# A second new launch coefficient: shear's orthogonal cubic cell.
qu = multiply(q, u)
poisson_f_at_zero = sum(
    (value/(index*omega)**2 for index, value in qu.items() if index), zero
)
tail_u = tail_q/(odd_start*omega)**2
u0 = sum(u.values(), zero) + arb(0, tail_u.upper())
u_bound = sum((value.abs_upper() for value in u.values()), zero) + tail_u
product_error = tail_q*u_bound + (1+tail_q)*tail_u
poisson_error = (2*pi*pi/(3*omega**2)*product_error).upper()
sigma = arb(3)/2*(poisson_f_at_zero + arb(0, poisson_error))
alpha = sqrt3*u0/2
beta = 5/sqrt3
rho_static = arb(5)/2*(u0-k_average/mu)
rho_dynamic = rho_static - 18*mu*psi0

delta = arb(1)/16
eta = -arb(93)/100
amplitude = arb(3).root(4)**-1
normal_ps = eta*delta**2
normal_pc = -(eta*eta+kappa/2).sqrt()*delta**2/mu.sqrt()
shear_position_shift = sigma*delta**3/amplitude**2
shear_momentum_shift = -3*sigma*delta**2*normal_ps/amplitude**2
cubic_momentum_shift = -rho_dynamic*delta**2*normal_pc/amplitude**2
dynamic_momentum_part = 18*mu*psi0*delta**2*normal_pc/amplitude**2

assert psi0.is_finite()
assert point_error < arb("1e-10")
assert residual_bound < arb("1e-9")
assert sigma.is_finite()


def record(value):
    return value.str(45)


result = {
    "status": "Arb residual/Fourier-tail enclosure of new launch coefficients; no nonlinear-map remainder bound",
    "precision_bits": ctx.prec,
    "accepted_mu": record(mu),
    "accepted_kappa": record(kappa),
    "q_cosine_count": q_count,
    "q_squared_cosine_count": d_count,
    "galerkin_cosine_count": solve_count,
    "elliptic_K": record(elliptic_k),
    "omega": record(omega),
    "new_source": "C=(1/mu-mu)q-2k=q''+(1/mu-mu)q+2q'W",
    "trial_dyadic_midpoint": [record(value) for value in vector],
    "trial_projection": record(projection),
    "finite_residual_L2_bound": record(finite_residual_norm),
    "source_tail_Linfty_bound": record(tail_source),
    "q_squared_tail_Linfty_bound": record(tail_d),
    "full_residual_L2_upper": record(residual_bound),
    "point_error_upper": record(point_error),
    "psi0": record(psi0),
    "U0": record(u0),
    "alpha": record(alpha),
    "sigma": record(sigma),
    "rho_static": record(rho_static),
    "rho_dynamic": record(rho_dynamic),
    "rho_dynamic_correction": record(-18*mu*psi0),
    "p_s_x2_coefficient": record(4*alpha**2-3*sigma),
    "p_c_x2_coefficient": record(beta**2-rho_dynamic),
    "delta_1_over_16_leading_shift": {
        "configuration_s": record(shear_position_shift),
        "momentum_s": record(shear_momentum_shift),
        "momentum_c": record(cubic_momentum_shift),
        "momentum_c_dynamic_part": record(dynamic_momentum_part),
    },
    "scope": "Coefficient enclosures do not enclose the omitted higher canonical launch or certify a return neighborhood",
    "all_assertions_passed": True,
}
print(json.dumps(result, indent=2, sort_keys=True))
