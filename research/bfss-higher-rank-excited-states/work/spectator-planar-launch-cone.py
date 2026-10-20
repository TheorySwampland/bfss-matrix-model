"""Evaluate the accepted finite Q array at the new launch parameter box."""

import json
from pathlib import Path

from flint import arb, ctx


ctx.prec = 128
work = Path(__file__).parent
data = json.loads(
    (work / "spectator-cartan-cone-certificate.json").read_text(), parse_float=str
)
theta = arb("2.869537950285809", "0.00000001")
kappa = arb("0.7266024339384262", "0.000000000001")
q11, q22, q12 = arb(0), arb(0), arb(data["b0"])
for (m, n), (aa, bb, cc) in zip(data["modes"], data["coefficient"]):
    phase = 2 * m * theta  # The spin angle is exactly zero.
    q11 += arb(aa) * phase.sin()
    q22 += arb(cc) * phase.sin()
    q12 += arb(bb) * phase.cos()
x = arb("0.8490199947299744")
y = arb("0.5283607182112562") / kappa.sqrt()
value = q11 * x * x + 2 * q12 * x * y + q22 * y * y
rayleigh = value / (x * x + y * y)
assert value > arb("5.331")
assert rayleigh > arb("4.824")
result = {
    "description": "A new launch-box evaluation of the accepted finite Q array.",
    "precision_bits": 128,
    "theta": str(theta),
    "kappa": str(kappa),
    "spin_angle": "0",
    "seed_quadratic": str(value),
    "seed_rayleigh": str(rayleigh),
    "rigorous_lower_quadratic": "5.331",
    "rigorous_lower_rayleigh": "4.824",
    "scope": (
        "Positive reference cone at the specified launch. This does not "
        "revalidate the previous cone certificate or verify the separate "
        "sufficient c-width condition for its nonlinear outgoing map."
    ),
}
print(json.dumps(result, indent=2))
