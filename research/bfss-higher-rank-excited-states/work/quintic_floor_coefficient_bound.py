"""Enclose the new quintic-floor profile using the frozen 399-term identity.

Run: uv run python quintic_floor_coefficient_bound.py
This performs rational coefficient sums only; it does not repeat the symbolic
derivation of the degree-four compatible-current polynomial.
"""

import hashlib
import json
from fractions import Fraction as F
from pathlib import Path

work = Path(__file__).resolve().parent
source = work / "degree-four-compatible-polynomial.json"
raw = source.read_bytes()
data = json.loads(raw)
assert len(data["terms"]) == 399

ramp = F(0)
flat = F(0)
radial = F(0)
for monomial, coefficient in data["terms"]:
    it, ih, iv, ix, iy, iz, iu = monomial
    absolute = abs(F(coefficient)) / 4
    if iv + ix + iy + iz:
        ramp += absolute * 4**ix * 19**iy * 99**iz
        flat += absolute * 14**ix * 426**iy * 21954**iz
    else:
        assert it >= 2
        radial += absolute

delta = F(1, 10**4)
B = F(1, 10**6)
assert ramp * delta**2 < 2
ramp_loss = radial * delta**2
flat_loss = 42140 * B + radial * delta**2 + 4 * flat * B * delta**2
incompatible_loss = 4 * 10**8 * (
    F(1, 10**10) + F(1, 10**18) + B * F(1, 10**18)
)
dilution_loss = F(135, 2) * F(1, 10**18)
loss = max(ramp_loss, flat_loss) + incompatible_loss + dilution_loss
assert loss < F(1, 4)
assert F(45, 4) - loss > 11

output = {
    "source": source.name,
    "source_sha256": hashlib.sha256(raw).hexdigest(),
    "term_count": 399,
    "ramp_sigma_coefficient": str(ramp),
    "flat_nu_coefficient": str(flat),
    "radial_t2_coefficient": str(radial),
    "parameters": {
        "log_length": 8,
        "delta": "10^-4",
        "beta": "10^16 exp(16)",
        "eta": "10^-11 exp(-8)",
        "beta_eta_squared": "10^-6",
    },
    "ramp_absorption_cost": str(ramp * delta**2),
    "compatible_ramp_loss": str(ramp_loss),
    "compatible_flat_loss": str(flat_loss),
    "incompatible_loss": str(incompatible_loss),
    "compatible_weight_dilution_loss": str(dilution_loss),
    "total_loss": str(loss),
    "strict_lower_bound": str(F(45, 4) - loss),
    "certified_margin": 11,
}
destination = work / "quintic-floor-coefficient-bound.json"
destination.write_text(json.dumps(output, indent=2) + "\n")
print(f"ramp coefficient = {ramp}; flat coefficient = {flat}")
print(f"total loss = {loss} < 1/4; c4 >= 11")
