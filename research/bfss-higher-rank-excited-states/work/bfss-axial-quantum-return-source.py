"""New source-placement arithmetic using the accepted batch089 certificate.

Run: uv run --with python-flint python bfss-axial-quantum-return-source.py
No trajectory, launch coefficient, or previous certificate check is rerun.
"""

from decimal import Decimal, getcontext
import hashlib
import json
from pathlib import Path
import re

import flint
from flint import arb, ctx


ctx.prec = 224
getcontext().prec = 110
here = Path(__file__).parent
record = here / "bfss-axial-corrected-aperture.txt"
rows = dict(line.split("=", 1) for line in record.read_text().splitlines()
            if "=" in line)


def endpoint_pair(key):
    match = re.fullmatch(r"\[([^,]+),([^\]]+)\]", rows[key])
    assert match, key
    return tuple(Decimal(v) for v in match.groups())


def arange(lo, hi):
    lo, hi = Decimal(lo), Decimal(hi)
    return arb(str((lo+hi)/2), str((hi-lo)/2))


rlo, rhi = endpoint_pair("radial_root")
slo, shi = endpoint_pair("s0")
pad = Decimal("1e-10")
slo -= pad
shi += pad
radial = arange(rlo, rhi)
shear = arange(slo, shi)
radius2 = 6*radial**2+shear**2+arb("0", "1e-20")

# The exact family relation R²=6r²+s²+b² gives a better lower bound
# than forgetting the correlations in its containing (a,b,c) product box.
lower_r = arb("0.7598201678950532")
lower_s = arb("0.06551422642686792")
assert Decimal("0.7598201678950532") < rlo
assert Decimal("0.06551422642686792") < slo
radius2_lower = 6*lower_r**2+lower_s**2
breathing_radius2 = 2*arb(3).sqrt()
squared_gap = radius2_lower-breathing_radius2
radius_gap = radius2_lower.sqrt()-breathing_radius2.sqrt()
assert radius2_lower > arb("3.4682522391047")
assert radius_gap > arb("0.0011147001248")
assert radius2.sqrt() < arb("1.863")
old_graph_radius2 = (breathing_radius2.sqrt()+arb(1)/2000)**2
assert old_graph_radius2 < arb("3.466")

# Only the new source-section quantities are extracted from the old record.
pslo, pshi = endpoint_pair("ps0")
pblo, pbhi = endpoint_pair("pb0")
ps = arange(pslo-pad, pshi+pad)
pb = arange(pblo-pad, pbhi+pad)
momentum_norm = (ps**2+pb**2).sqrt()
assert momentum_norm < arb("0.0062")
kinetic_upper = arb("0.0062")**2/2
crossing_upper = 6*kinetic_upper-4*arb("0.999")
assert crossing_upper < arb("-3.99")

# Neighboring-energy placement in the N15 norm.
quarter_derivative = arb(1)/4*arb("0.99")**(-arb(3)/4)
half_derivative = arb(1)/2/arb("0.99").sqrt()
assert quarter_derivative < arb("0.26")
assert half_derivative < arb("0.51")
energy_shift_factor = 15*arb("0.26")*arb("1.863")+arb("0.51")*arb("0.0062")
assert energy_shift_factor < 8

# A new backward entrance collar, derived analytically without integration.
tau = arb(1)/1000
energy_upper = arb("1.001")
speed_upper = (2*energy_upper).sqrt()
radius_collar_upper = arb("1.863")+tau*speed_upper
assert radius_collar_upper < arb("1.865")
force_upper = 2*speed_upper*arb("1.865")
assert force_upper < arb("5.3")
momentum_collar_upper = arb("0.0062")+tau*force_upper
assert momentum_collar_upper < arb("0.0116")
radius2_variation = 2*arb("1.865")*arb("0.0116")*tau
collar_radius2_lower = radius2_lower-radius2_variation
collar_radius2_upper = radius2+radius2_variation
assert collar_radius2_lower > arb("3.4681")
assert collar_radius2_upper < arb("3.4684")

# The already accepted event endpoint margins leave room for a new collar.
return_before_margin = (arb("3.041620")-3)/speed_upper
return_after_margin = (3-arb("2.952750"))/speed_upper
assert return_before_margin > arb("0.02")
assert return_after_margin > arb("0.02")
assert tau*speed_upper < arb("0.01")

result = {
    "status": "New physical source placement and invariant separation enclosed",
    "all_assertions_passed": True,
    "precision_bits": 224,
    "python_flint_version": flint.__version__,
    "accepted_certificate_sha256": hashlib.sha256(record.read_bytes()).hexdigest(),
    "launch_radius_squared_lower_evaluation": str(radius2_lower),
    "breathing_radius_squared_maximum": str(breathing_radius2),
    "squared_radius_gap_lower": str(squared_gap),
    "radius_gap_lower": str(radius_gap),
    "old_graph_radius_squared_under_distance_1_over_2000": str(old_graph_radius2),
    "launch_momentum_norm": str(momentum_norm),
    "invariant_source_crossing_upper": str(crossing_upper),
    "energy_shift_N15_factor_upper": str(energy_shift_factor),
    "entrance_collar_width": "1e-3",
    "entrance_collar_radius_squared_lower": str(collar_radius2_lower),
    "entrance_collar_radius_squared_upper": str(collar_radius2_upper),
    "return_time_margin_before_lower": str(return_before_margin),
    "return_time_margin_after_lower": str(return_after_margin),
    "source_phase_padding": "1e-402",
    "source_placement_error_squared": "C_orbit*h^(-29/2)*exp(-rho^2/(3600*h))",
    "energy_placement_condition": "8*Z*h^(4/3)<rho/4",
    "source_placement_condition": "rho^2/(3600*h)>=(2*N+29/2)*log(1/h)+log(C_orbit)",
    "scope": "A new same-sector admitted source; the original controlled shrinking source is separated and is not continued",
}
print(json.dumps(result, indent=2, sort_keys=True))
