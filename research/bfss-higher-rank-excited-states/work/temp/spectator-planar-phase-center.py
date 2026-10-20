"""New numerical parameter sensitivity of the fixed twelve-dimensional seed.

This computes a finite-section cubic-tail mismatch, not an exact graph or
a validated enclosure.  One process and one numerical thread are used.

Run:
    uv run --with numpy --with scipy --with sympy python <this-file> [local|rectangle]
"""

import os

for thread_variable in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[thread_variable] = "1"

import importlib.util
import json
from pathlib import Path
import sys
import time

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import sympy as sp

HERE = Path(__file__).resolve().parent
WORK = HERE.parent
spec = importlib.util.spec_from_file_location(
    "fixed_model_source", WORK / "spectator-planar-attachment-model.py"
)
source = importlib.util.module_from_spec(spec)
spec.loader.exec_module(source)

mu, kap = source.mu, source.kappa
qs = source.qs
vs = sp.symbols("vA vP vz vb vr vh", real=True)
theta = sp.Symbol("theta", real=True)
state_symbols = qs + vs
parameters = (theta, mu, kap)
mass_inverse = sp.diag(1, 1, -3 * mu / 2, sp.Rational(1, 2), -mu, -mu)
force = -mass_inverse * sp.Matrix([sp.diff(source.V, q) for q in qs])
field = sp.Matrix(vs).col_join(force)
field_num = sp.lambdify((state_symbols, mu, kap), field, "numpy", cse=True)
jac_num = sp.lambdify((state_symbols, mu, kap), field.jacobian(state_symbols), "numpy", cse=True)
param_num = sp.lambdify((state_symbols, mu, kap), field.jacobian((mu, kap)), "numpy", cse=True)
energy = (
    sum(v * v / (2 * mass_inverse[i, i]) for i, v in enumerate(vs))
    + source.V
)
energy_num = sp.lambdify((state_symbols, mu, kap), energy, "numpy", cse=True)

# The same fixed decimal seed directions as the accepted diagnostic family.
bu = tuple(sp.Rational(str(x)) for x in source.FIXED_BU)
cu = tuple(sp.Rational(str(x)) for x in source.FIXED_CU)
beps, ceps = sp.Rational(1, 100), sp.Rational(1, 1000)
seed_without_z = sp.Matrix(
    [
        sp.cos(theta), sp.sin(theta), 0, beps * bu[0], ceps * cu[0], ceps * cu[1],
        -sp.sqrt(kap) * sp.sin(theta), sp.sqrt(kap) * sp.cos(theta), 0,
        beps * bu[1], ceps * cu[2], ceps * cu[3],
    ]
)
e_other = energy.subs(dict(zip(state_symbols, seed_without_z)))
c_z2 = -8 * mu * seed_without_z[3] ** 2 / 25 - 8 * seed_without_z[4] ** 2 / 35 - 8 * seed_without_z[5] ** 2 / 175
z_squared = sp.Rational(75, 8) * (
    c_z2 + sp.sqrt(c_z2**2 + sp.Rational(16, 75) * e_other)
)
seed = seed_without_z.copy()
seed[2] = sp.sqrt(z_squared)
seed_num = sp.lambdify(parameters, seed, "numpy", cse=True)
seed_jac_num = sp.lambdify(parameters, seed.jacobian(parameters), "numpy", cse=True)

# Symbolic evaluation/derivatives of the accepted quadratic radial phase
# and cubic axial tail jet, used solely as a numerical centering equation.
u = sp.Symbol("u", positive=True)
scaled_q = [u * q for q in qs]
scaled_v = [u * u * v - u * q for q, v in zip(qs, vs)]
r_star = sp.sqrt(2 / (3 * mu))
disp = scaled_q[4] - r_star
ur = (scaled_v[4] + 4 * disp) / 5
rho = (disp - scaled_v[4]) / 5
ua = (scaled_v[0] + 5 * scaled_q[0]) / 7
sig = (2 * scaled_q[0] - scaled_v[0]) / 7
p1 = 2 * scaled_q[1] + scaled_v[1]
p2 = -scaled_q[1] - scaled_v[1]


def integral(m, frequency_squared, index):
    x, v = scaled_q[index], scaled_v[index]
    w = v + sp.Rational(3, 2) * x
    return (
        (m * m + 2 * frequency_squared) * x * x + 2 * m * x * w + 2 * w * w
    ) / (m * (m * m + 4 * frequency_squared))


def ih(m):
    return integral(m, sp.Rational(3, 20), 5)


def iz(m):
    return integral(m, sp.Rational(29, 140), 2)


def ib(m):
    return integral(m, sp.Rational(11, 20), 3)


gr2 = (
    -mu * r_star * rho**2 / 5 + 18 * mu**2 * r_star * sig**2 / 55
    + 3 * mu * r_star * ih(4) / 25 + 16 * mu * r_star * iz(4) / 175
    - 12 * mu**2 * r_star * ib(4) / 25
)
ga2 = -36 * mu * r_star * rho * sig / 77
ga3_bracket = (
    -1014 * mu * rho**2 / (539 * 15)
    + (-kap / 7 + 864 * mu**2 / 385) * sig**2 / 17
    - kap / 7 * (p1**2 / 9 + p1 * p2 / 5 + p2**2 / 11)
    + 1062 * mu * ih(10) / 1925
    + 384 * mu * iz(10) / 13475
    + (-sp.Rational(4, 21) - 288 * mu**2 / 1925) * ib(10)
    + 72 * mu * (ih(4) - ih(10)) / (175 * 6)
    + 384 * mu * (iz(4) - iz(10)) / (1225 * 6)
    - 288 * mu**2 * (ib(4) - ib(10)) / (175 * 6)
)
ga3 = -sig * ga3_bracket + 24 * sp.sqrt(3) * mu * (p1 * ih(6) + p2 * ih(7)) / 35
match = sp.Matrix([ur - gr2, ua - ga2 - ga3])
match_num = sp.lambdify((u, state_symbols, mu, kap), match, "numpy", cse=True)
match_jac_num = sp.lambdify(
    (u, state_symbols, mu, kap),
    match.jacobian((u,) + state_symbols + (mu, kap)),
    "numpy", cse=True,
)
adapted = sp.Matrix([
    rho, sig, p1, p2, scaled_q[5],
    (scaled_v[5] + sp.Rational(3, 2) * scaled_q[5]) / sp.sqrt(sp.Rational(3, 20)),
    scaled_q[2],
    (scaled_v[2] + sp.Rational(3, 2) * scaled_q[2]) / sp.sqrt(sp.Rational(29, 140)),
    scaled_q[3],
    (scaled_v[3] + sp.Rational(3, 2) * scaled_q[3]) / sp.sqrt(sp.Rational(11, 20)),
])
adapted_num = sp.lambdify((u, state_symbols, mu, kap), adapted, "numpy", cse=True)
MU0, KAPPA0 = source.MU, source.KAPPA
THETA0 = 2.869537950285809
CAPS = (40.0, 80.0)
RTOL = 2e-13


def flight(angle, mu_value, kap_value):
    initial = np.asarray(seed_num(angle, mu_value, kap_value), dtype=float).ravel()
    initial_jac = np.asarray(seed_jac_num(angle, mu_value, kap_value), dtype=float)
    augmented = np.r_[initial, initial_jac.ravel()]

    def rhs(t, aug):
        state, variation = aug[:12], aug[12:].reshape(12, 3)
        f = np.asarray(field_num(state, mu_value, kap_value)).ravel()
        ds = jac_num(state, mu_value, kap_value) @ variation
        ds[:, 1:] += param_num(state, mu_value, kap_value)
        return np.r_[f, ds.ravel()]

    events = []
    for cap in CAPS:
        def event(t, aug, cap=cap):
            return np.linalg.norm(aug[:6]) - cap
        event.direction = 1
        event.terminal = cap == CAPS[-1]
        events.append(event)
    start = time.monotonic()
    sol = solve_ivp(
        rhs, (0, 90), augmented, method="DOP853",
        rtol=RTOL, atol=RTOL / 100, events=events,
    )
    rows = []
    for cap, times, states in zip(CAPS, sol.t_events, sol.y_events):
        if len(times) != 1:
            raise RuntimeError(f"Expected one cap {cap} event, got {len(times)}.")
        event_time = times[0]
        state = states[0][:12]
        fixed_time_variation = states[0][12:].reshape(12, 3)
        f = np.asarray(field_num(state, mu_value, kap_value)).ravel()
        time_gradient = -(state[:6] @ fixed_time_variation[:6]) / (state[:6] @ f[:6])
        variation = fixed_time_variation + f[:, None] * time_gradient
        parity = np.ones(12)
        if state[4] < 0:
            parity[[4, 5, 10, 11]] = -1
        state = state * parity
        variation = variation * parity[:, None]
        guess = np.sqrt(2 / (3 * mu_value)) / state[4]
        remaining = brentq(
            lambda s: float(match_num(s, state, mu_value, kap_value)[0, 0]),
            .8 * guess, 1.2 * guess, xtol=2e-15,
        )
        value = np.asarray(match_num(remaining, state, mu_value, kap_value)).ravel()
        derivative = np.asarray(match_jac_num(remaining, state, mu_value, kap_value))
        parameter_derivative = derivative[:, 1:13] @ variation
        parameter_derivative[:, 1:] += derivative[:, 13:]
        u_gradient = -parameter_derivative[0] / derivative[0, 0]
        residual_gradient = parameter_derivative[1] + derivative[1, 0] * u_gradient
        theta_gradient = -residual_gradient[1:] / residual_gradient[0]
        total_time_gradient = time_gradient + u_gradient
        branch_time_gradient = total_time_gradient[1:] + total_time_gradient[0] * theta_gradient
        rows.append({
            "cap": cap,
            "time": float(event_time),
            "remaining_time": float(remaining),
            "blowup_time_estimate": float(event_time + remaining),
            "axial_jet_residual": float(value[1]),
            "radial_quadratic_residual": float(value[0]),
            "adapted_stable_norm": float(np.linalg.norm(adapted_num(remaining, state, mu_value, kap_value))),
            "residual_gradient_theta_mu_kappa": residual_gradient.tolist(),
            "phase_center_gradient_mu_kappa": theta_gradient.tolist(),
            "time_gradient_theta_mu_kappa": total_time_gradient.tolist(),
            "branch_time_gradient_mu_kappa": branch_time_gradient.tolist(),
            "event_time_gradient_theta_mu_kappa": time_gradient.tolist(),
            "remaining_time_gradient_theta_mu_kappa": u_gradient.tolist(),
        })
    return {
        "theta": float(angle), "mu": float(mu_value), "kappa": float(kap_value),
        "initial_energy": float(energy_num(initial, mu_value, kap_value)),
        "steps": len(sol.t), "seconds": time.monotonic() - start, "rows": rows,
    }


def centered(mu_value, kap_value, angle):
    iteration = []
    for k in range(5):
        result = flight(angle, mu_value, kap_value)
        row = result["rows"][-1]
        correction = row["axial_jet_residual"] / row["residual_gradient_theta_mu_kappa"][0]
        iteration.append({
            "theta": float(angle), "residual": row["axial_jet_residual"],
            "newton_correction": correction,
        })
        print(
            f"mu={mu_value:.12g} kappa={kap_value:.12g} iteration={k} "
            f"theta={angle:.16g} correction={correction:.3g}",
            file=sys.stderr, flush=True,
        )
        if abs(correction) < 2e-13:
            result["iteration"] = iteration
            result["center_converged"] = True
            return result
        angle -= correction
    result["iteration"] = iteration
    result["center_converged"] = False
    return result


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "local"
    output = {
        "status": "unvalidated new parameter-center numerical preparation",
        "residual": "actual 12D flight; quadratic radial phase; cubic axial tail jet",
        "rtol": RTOL, "parameter_order": ["mu", "kappa"],
        "base_parameter": [MU0, KAPPA0],
        "fixed_seed": {"bu": [float(v) for v in bu], "cu": [float(v) for v in cu]},
    }
    base = centered(MU0, KAPPA0, THETA0)
    output["base"] = base
    path = HERE / f"spectator-planar-phase-center-{mode}.json"
    path.write_text(json.dumps(output, indent=2) + "\n")
    if mode == "rectangle":
        base_theta = base["theta"]
        slopes = np.array(base["rows"][-1]["phase_center_gradient_mu_kappa"])
        output["corner"] = []
        for mu_value, kap_value in (
            (.456885, .7265196), (.456885, .7266804),
            (.457115, .7265196), (.457115, .7266804),
        ):
            predictor = base_theta + slopes @ np.array([mu_value - MU0, kap_value - KAPPA0])
            result = centered(mu_value, kap_value, predictor)
            result["affine_prediction"] = float(predictor)
            result["affine_prediction_error"] = float(result["theta"] - predictor)
            output["corner"].append(result)
            path.write_text(json.dumps(output, indent=2) + "\n")
    print(f"Wrote {path}")
    print(json.dumps({
        "theta": base["theta"],
        "base_rows": base["rows"],
        "corner_count": len(output.get("corner", [])),
    }, indent=2))


if __name__ == "__main__":
    main()
