"""Full axial canonical Q^2 P^2 coefficient at weight six.

Run:
    uv run --with sympy --with mpmath --with python-flint python bfss-axial-sixth-momentum.py

New work only: exact jet/symplectic algebra and arithmetic combinations of
archived coefficient records. No earlier Green solver or trajectory is run.
"""

import json
from pathlib import Path

import flint
import mpmath as mp
import sympy as sp
from flint import arb, ctx

q, r, u, u1, v, w, g = sp.symbols("q r U U1 V W g", real=True)
x, y, ps, pc, eps = sp.symbols("x y Ps Pc eps", real=True)
mu, kap, k0, u2, bmean, ell, jaux = sp.symbols("mu kappa k0 U2 B ell J", nonzero=True)
a = 1/(2*sp.sqrt(3))
b = 5/sp.sqrt(3)
mass = sp.diag(6, 1, 1)
kinetic0 = sp.diag(1, -mu)
f = sp.Matrix([[0, 0], [1, 0], [0, q]])
momentum_column = sp.Matrix([[0, 0], [0, 0], [0, g]])
w2 = sp.Matrix([-q*y**2/12, 3*a*u*x**2-b*q*y**2/2, b*x*y])
a1 = w2.jacobian([x, y])
b1 = sp.Matrix([
    [0, y*(r+2*q*w)/12],
    [-12*a*v*x, -b*g*y],
    [0, -b*w*x],
])
derivatives = {q: r, r: -2*q**3, u: u1, u1: -q, v: u,
               w: q**2-mu, g: q**3-r*w+mu*q}


def dt(expr):
    return sp.expand(sum(sp.diff(expr, var)*derivative
                         for var, derivative in derivatives.items()))


def matrix_dt(matrix):
    return matrix.applyfunc(dt)


def reduce_fast(expr):
    expr = sp.expand(expr.subs(g, -r-q*w))
    return sp.rem(sp.Poly(expr, r), sp.Poly(r*r-1+q**4, r)).as_expr().expand()


R, S, C = sp.symbols("R S C", real=True)
potential = (3*R**4+R*S**3/(2*sp.sqrt(3))+S**4/16
             +R**2*C**2-b*R*S*C**2+sp.Rational(7,12)*S**2*C**2+C**4/4)
hessian = sp.hessian(potential, [R, S, C])
hessian_series = hessian.subs({
    R: q+eps**2*w2[0],
    S: eps*x+eps**2*w2[1],
    C: eps*q*y+eps**2*w2[2],
}).applyfunc(sp.expand)
h0 = hessian_series.applyfunc(lambda z: z.coeff(eps, 0))
h1 = hessian_series.applyfunc(lambda z: z.coeff(eps, 1))
h2 = hessian_series.applyfunc(lambda z: z.coeff(eps, 2))
jacobi_b1 = -mass*matrix_dt(matrix_dt(b1))-h0*b1
first_cell_residual = jacobi_b1-h1*momentum_column-2*mass*matrix_dt(a1)*kinetic0
assert all(reduce_fast(z) == 0 for z in first_cell_residual)

# Pointwise first-order canonical normalization; this also checks the
# radial action/phase momentum column, which cannot be discarded.
omega1 = (
    f.T*mass*matrix_dt(b1)+a1.T*mass*matrix_dt(momentum_column)
    -matrix_dt(f).T*mass*b1-matrix_dt(a1).T*mass*momentum_column
    +(f.T*mass*a1+a1.T*mass*f)*kinetic0
)
assert all(reduce_fast(z) == 0 for z in omega1)

g2 = sp.Rational(1,3)+mu**2+mu*bmean
cu = (1/mu+mu)*k0+2*jaux
rho_pair = sp.Rational(5,2)*cu-18*mu*(g2-ell)
chi_pair = 3*mu*bmean-(1-3*mu**2)/2+3*bmean/mu
moments = {
    sp.Integer(1): 1, q*q: mu, q*u: k0, u*u: u2,
    u1*v: -u2, u1*g: jaux, v*r: -k0,
    r*r: sp.Rational(2,3), q*r*w: -sp.Rational(1,6)+mu**2/2,
    r*g: -(1+mu**2)/2,
    q*w*g: sp.Rational(1,6)-mu**2/2-mu*bmean,
    g*g: g2,
    q*u*g*g: -sp.Rational(1,3)+mu**2/2+mu*bmean/2-mu**2*k0-2*mu*jaux,
    q*q*r*g: -mu/3,
    q**3*w*g: (-bmean+mu**3)/3,
    q*q*g*g: (mu+bmean-mu**3)/3,
    q*q*v*g: -jaux/2-mu*k0,
}
fast_variables = [q, r, u, u1, v, w, g]


def average(expr):
    total = 0
    for powers, coefficient in sp.Poly(sp.expand(expr), *fast_variables).terms():
        monomial = sp.prod(z**power for z, power in zip(fast_variables, powers))
        if monomial not in moments:
            raise AssertionError(("unlisted moment", monomial))
        total += coefficient*moments[monomial]
    return sp.expand(total)


norm2 = (a1.T*mass*a1).applyfunc(average)
cross2 = (matrix_dt(a1).T*mass*b1).applyfunc(average)
hrow = (g*(h1*b1+h2*momentum_column)[2, :]).applyfunc(average)
e2 = sp.Matrix([
    [0, rho_pair*x*y],
    [0, rho_pair*x*x/2+3*chi_pair*y*y/2],
])
slow_potential = kap*x**4/4-9*mu*x*x*y*y+3*y**4/4
slow_hessian = sp.hessian(slow_potential, [x, y])
ynorm = sp.diag(0, g2)
metric2 = sp.zeros(2)
for column in range(2):
    metric2[0, column] = (
        2*(cross2+e2)[0, column]
        -(norm2*kinetic0)[0, column]-(slow_hessian*ynorm)[0, column]
    )
    metric2[1, column] = (
        hrow[column]+2*kinetic0[column, column]*e2[column, 1]
        -2*mu*(cross2+e2)[1, column]
        +mu*(norm2*kinetic0)[1, column]
        +mu*(slow_hessian*ynorm)[1, column]
        -kinetic0[column, column]*slow_hessian[1, column]*g2
    )
metric2 = metric2.applyfunc(sp.simplify)
expected_metric = sp.Matrix([
    [9*u2*x*x-sp.Rational(25,3)*y*y,
     (5*k0/mu+sp.Rational(25,3)*mu+36*mu*ell)*x*y],
    [(5*k0/mu+sp.Rational(25,3)*mu+36*mu*ell)*x*y,
     (sp.Rational(29,6)-5*k0-18*mu**2-18*mu*bmean-36*mu**2*ell)*x*x
     +(sp.Rational(53,2)*mu-9*bmean)*y*y],
])
assert all(sp.simplify(z) == 0 for z in metric2-expected_metric)
assert metric2 == metric2.T
coefficients = {
    "x2_Ps2": sp.Rational(9,2)*u2,
    "y2_Ps2": -sp.Rational(25,6),
    "x2_Pc2": sp.Rational(29,12)-5*k0/2-9*mu**2-9*mu*bmean-18*mu**2*ell,
    "y2_Pc2": sp.Rational(53,4)*mu-sp.Rational(9,2)*bmean,
    "xy_PsPc": 5*k0/mu+sp.Rational(25,3)*mu+36*mu*ell,
}

# Reuse recorded values only for an explicitly uncertified decimal guide.
root = Path(__file__).parent
old = json.loads((root/"core-axial-sixth-cell.json").read_text())["fourier"][-1]
canonical = json.loads((root/"bfss-axial-canonical-sixth.json").read_text())
launch = json.loads((root/"bfss-axial-dynamic-launch.json").read_text())
mp.mp.dps = 60
m = mp.mpf(old["mu"])
kk = mp.mpf(old["k"])
uu = mp.mpf(old["mean_U2"])
bb = mp.mpf(old["green_gg"])
hh = mp.mpf(old["green_hh"])
ll = mp.mpf(2)/3-2*bb/m-9*hh
guide = {
    "x2_Ps2": mp.mpf(9)*uu/2,
    "y2_Ps2": -mp.mpf(25)/6,
    "x2_Pc2": mp.mpf(29)/12-5*kk/2-9*m*m-9*m*bb-18*m*m*ll,
    "y2_Pc2": 53*m/4-9*bb/2,
    "xy_PsPc": 5*kk/m+25*m/3+36*m*ll,
}
eta = -mp.mpf(93)/100
guide_port = (
    mp.mpf(old["coefficient_x6"])+guide["x2_Ps2"]*eta**2
    +guide["x2_Pc2"]*(eta**2+mp.mpf(old["kappa"])/2)/m
)

# New coarse rigorous coefficient bounds from already accepted enclosures,
# Cauchy/Poincare, and the known even-antiperiodic Jacobi gap.
ctx.prec = 224
ma = arb("0.4569465810444636", "0.000000000001")
ka = arb("0.7266024339384262", "0.000000000001")
k0a = arb(2)*(ka-arb(1)/4)/3
ba = arb(canonical["mean_W_squared"])
wa = arb(canonical["omega"])
u0a = arb(launch["U0"])


def hull(lower, upper):
    lo, hi = lower.lower(), upper.upper()
    return arb((lo+hi)/2, ((hi-lo)/2).upper())


u2a = hull(k0a*k0a/ma, ma/wa**4)
h_norm_squared = 3*ma/5-1/(9*ma)
h_green_upper = (h_norm_squared/(9*wa*wa-2)).upper()
h_green = arb(h_green_upper/2, h_green_upper/2)
la = arb(2)/3-2*ba/ma-9*h_green
bounds = {
    "x2_Ps2": 9*u2a/2,
    "y2_Ps2": -arb(25)/6,
    "x2_Pc2": arb(29)/12-5*k0a/2-9*ma*ma-9*ma*ba-18*ma*ma*la,
    "y2_Pc2": 53*ma/4-9*ba/2,
    "xy_PsPc": 5*k0a/ma+25*ma/3+36*ma*la,
}
a_lower = -ma/288+9*u2a.lower()/32
f_upper = (u2a.upper()-k0a*k0a)/(4*wa*wa)
a_upper = -ma/288+9*f_upper/8+3*u0a*u2a.upper()/16+9*u2a.upper()/32
a_cell_bound = hull(a_lower, a_upper)
etaa = -arb(93)/100
port_bound = (
    a_cell_bound+bounds["x2_Ps2"]*etaa**2
    +bounds["x2_Pc2"]*(etaa**2+ka/2)/ma
)
assert bounds["x2_Ps2"] > 0
assert bounds["y2_Ps2"] < 0
assert bounds["x2_Pc2"] < 0
assert bounds["y2_Pc2"] > 0
assert bounds["xy_PsPc"] > 0
assert port_bound < 0

result = {
    "scope": "Complete axial canonical weight-six momentum polynomial, orthogonal dynamic gauge, fixed fast action, A=1",
    "symbolic_version": sp.__version__,
    "python_flint_version": flint.__version__,
    "arb_precision_bits": ctx.prec,
    "exact_coefficient": {name: str(value) for name, value in coefficients.items()},
    "ell_definition": "ell=mean(g^2)-mean(C*Jb_dagger*C)=2/3-2*B/mu-9*mean(h*Jb_dagger*h)",
    "new_exact_checks": [
        "Quadratic momentum column solves physical Jacobi/homological equation",
        "Pointwise first-order symplectic normalization including radial action/phase column",
        "Second-order averaged symplectic projection gives all five coefficients",
        "Effective kinetic matrix is symmetric",
    ],
    "decimal_guide_status": "Arithmetic combinations of archived uncertified values; no old solver rerun",
    "decimal_guide": {name: mp.nstr(value, 30) for name, value in guide.items()},
    "decimal_guide_port_eta_minus_93_over_100": mp.nstr(guide_port, 30),
    "coarse_rigorous_bound": {name: value.str(35) for name, value in bounds.items()},
    "bound_input": {
        "mean_U2": u2a.str(35),
        "h_Green": h_green.str(35),
        "ell": la.str(35),
        "static_pure_shear_a": a_cell_bound.str(35),
    },
    "coarse_rigorous_port_eta_minus_93_over_100": port_bound.str(35),
    "port_definition": "a_cell+(9/2 mean(U^2))*eta^2+B_xx*(eta^2+kappa/2)/mu; multiply by A^-2 delta^6",
    "all_assertions_passed": True,
}
print(json.dumps(result, indent=2, sort_keys=True))
