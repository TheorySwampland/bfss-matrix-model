"""Extract the new CAPD certificate and check its stated strict inequalities.

Run: uv run --with sympy python bfss-axial-corrected-aperture.py
This reads an existing new-family certificate. It does not integrate an ODE or
recompute any accepted coefficient.
"""

from decimal import Decimal, getcontext
import hashlib
import json
from pathlib import Path
import re

import sympy as sp


getcontext().prec = 100
here = Path(__file__).parent
source = here / "bfss-axial-corrected-aperture.cpp"
certificate = here / "bfss-axial-corrected-aperture.txt"
rows = dict(line.split("=", 1) for line in certificate.read_text().splitlines()
            if "=" in line)


def interval(key):
    matched = re.fullmatch(r"\[([^,]+),([^\]]+)\]", rows[key])
    assert matched, (key, rows[key])
    return tuple(Decimal(value) for value in matched.groups())


def ball(text):
    matched = re.fullmatch(r"\[([^ ]+) \+/- ([^\]]+)\]", text)
    assert matched, text
    midpoint, radius = map(Decimal, matched.groups())
    return midpoint - radius, midpoint + radius


accepted = json.loads((here / "bfss-axial-dynamic-launch.json").read_text())
for current, previous in [("mu", "accepted_mu"), ("kappa", "accepted_kappa"),
                          ("alpha", "alpha"), ("sigma", "sigma"),
                          ("rho", "rho_dynamic")]:
    enclosing = interval(current)
    enclosed = ball(accepted[previous])
    assert enclosing[0] <= enclosed[0] <= enclosed[1] <= enclosing[1], current

assert rows["completed"] == "1"
assert rows["steps"] == "867"
assert interval("outward_before_radius")[1] < 3
assert interval("outward_after_radius")[0] > 3
assert interval("outward_flux")[0] > Decimal("2.28689881860")
assert interval("inward_before_radius")[0] > 3
assert interval("inward_after_radius")[1] < 3
assert interval("inward_flux")[1] < Decimal("-2.77211561320")
assert interval("full_time_radius_enclosure")[1] < Decimal("4.837116")
assert interval("inward_time")[1] < 60
assert interval("outward_flux")[0] / 3 > Decimal("0.7622")
assert interval("inward_flux")[1] / 3 < Decimal("-0.9240")

outward_table = {
    "outward_time": ("50.9174218749", "50.9682031251"),
    "outward_before_radius": ("2.97197787583", "2.97201078171"),
    "outward_after_radius": ("3.01209626117", "3.01213068581"),
    "outward_flux": ("2.28689881860", "2.44077589912"),
    "inward_time": ("59.3881249999", "59.4877343751"),
    "inward_before_radius": ("3.04162011695", "3.04806294235"),
    "inward_after_radius": ("2.94560714482", "2.95274987750"),
    "inward_flux": ("-2.98165167850", "-2.77211561320"),
    "radial_root": ("0.7598201678950532", "0.7598201678954858"),
}
for key, limits in outward_table.items():
    computed = interval(key)
    stated = tuple(map(Decimal, limits))
    assert stated[0] <= computed[0] <= computed[1] <= stated[1], key

# The newly fixed finite map is exactly canonical on the physical section.
x, y, ps, pc, A, alpha, beta, gamma, sigma, rho = sp.symbols(
    "x y ps pc A alpha beta gamma sigma rho", nonzero=True)
f = sp.Matrix([x+(alpha*x*x-gamma*y*y)/A+sigma*x**3/A**2,
               (1+beta*x/A+rho*x*x/A**2)*y])
jacobian = f.jacobian([x, y]).subs(y, 0)
assert jacobian[0, 1] == jacobian[1, 0] == 0
assert sp.simplify(jacobian[0, 0]-(1+2*alpha*x/A+3*sigma*x*x/A**2)) == 0
assert sp.simplify(jacobian[1, 1]-(1+beta*x/A+rho*x*x/A**2)) == 0

# A fifth-order canonical coordinate freedom leaves H4 and H6 unchanged.
c, eps, mu, kappa = sp.symbols("c eps mu kappa")
xt = x+c*x**5/A**4
pst = ps/(1+5*c*x**4/A**4)
assert sp.simplify(sp.det(sp.Matrix([xt, pst]).jacobian([x, ps]))-1) == 0
h4 = lambda a, b, p, q: (p*p-mu*q*q)/2+kappa*a**4/4-9*mu*a*a*b*b+3*b**4/4
change = h4(xt, y, pst, pc)-h4(x, y, ps, pc)
weighted = change.subs({x: eps*x, y: eps*y, ps: eps**2*ps, pc: eps**2*pc},
                      simultaneous=True)
assert sp.series(weighted, eps, 0, 8).removeO().expand() == 0
leading = sp.expand(sp.series(weighted, eps, 0, 9).removeO()).coeff(eps, 8)
expected = c*(-5*x**4*ps**2+kappa*x**8-18*mu*x**6*y**2)/A**4
assert sp.simplify(leading-expected) == 0

# Elementary strict bound used by the full-matrix extension:
# e^900 < 10^391, hence e^(15*60)*10^-400 < 10^-9.
assert Decimal(900) < 391*Decimal("2.3025")
assert Decimal("2.3025").exp() < 10

result = {
    "status": "Validated new finite family; certificate extraction passed",
    "all_assertions_passed": True,
    "capd_commit": "37057e5899bccaa6cd5701057b7e6ea5e232ef8b",
    "precision_bits": 192,
    "order": 22,
    "step_count": 867,
    "step_control": "adaptive; TimeMap overrides the pre-call .01 solver maximum",
    "section": "p_r=0,H=1; canonical physical ds,db,dps,dpb aperture",
    "aperture_halfwidth": "1e-10",
    "coefficient_uncertainty_included": True,
    "outward_table": outward_table,
    "full_time_radius_upper": "4.837116",
    "full_matrix_initial_weighted_radius": "1e-400",
    "full_matrix_weight_lambda": 15,
    "full_matrix_time_weighted_radius_upper": "1e-9 through the certified time",
    "undetermined_fifth_jet_example_shift": "3/1048576 at c=1,delta=1/16,A^4=1/3",
    "scope": "Return of the specified physical canonical aperture, not containment of an unspecified averaged source",
    "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
    "certificate_sha256": hashlib.sha256(certificate.read_bytes()).hexdigest(),
    "sympy_version": sp.__version__,
}
print(json.dumps(result, indent=2, sort_keys=True))
