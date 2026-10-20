"""Batch 068 diagnostic: actual fixed-space flight and planar matching continuation.

No result emitted by this script is a validated enclosure or an existence proof.
Run with uv run --with sympy --with scipy python <this-file> [candidate|shoot|bracket] [rtol].
"""
import importlib.util
import json
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


model = module("attachment_model", "spectator-planar-attachment-model.py")
tail = module("attachment_tail", "spectator-planar-shear-tail.py")
CAPS = [10., 20., 40., 80., 160., 320.]
THETA = 2.869537950285809
KEYS = ("A", "P", "z", "b", "r", "h", "dA", "dP", "dz", "db", "dr", "dh")


def residual(state):
    state = np.array(state, dtype=float)
    if state[4] < 0:
        state[[4, 5, 10, 11]] *= -1
    values = dict(zip(KEYS, state))
    u0 = np.sqrt(2 / (3 * model.MU)) / state[4]
    u = brentq(
        lambda s: tail.tail_polynomial(s, values, model.MU, model.KAPPA)["radial_phase_residual"],
        .8 * u0, 1.2 * u0, xtol=1e-15,
    )
    return tail.tail_polynomial(u, values, model.MU, model.KAPPA)


def row(cap, theta, t, state, rtol, initial):
    match = residual(state)
    u = match["remaining_time"]
    kinetic = .5 * np.sum(state[6:] ** 2 / model.MASS_INV)
    potential = model.Vnum(*state[:6])
    return {
        "cap": cap,
        "theta": theta,
        "rtol": rtol,
        "time": float(t),
        "state": state.tolist(),
        "initial": initial.tolist(),
        "energy": float(kinetic + potential),
        "energy_relative_to_terms": float(abs(kinetic + potential) / (1 + abs(kinetic) + abs(potential))),
        "c_fraction": float(np.linalg.norm(state[4:6]) / np.linalg.norm(state[:6])),
        "scaled_position": (u * state[:6]).tolist(),
        "blowup_time_estimate": float(t + u),
        "tail": match,
    }


def candidate(rtol):
    initial, _, _ = model.initial(THETA, 0., .01, .001, fixed=True)
    events = []
    for cap in CAPS:
        def event(t, state, cap=cap):
            return np.linalg.norm(state[:6]) - cap
        event.direction = 1
        event.terminal = cap == CAPS[-1]
        events.append(event)
    sol = solve_ivp(
        model.rhs, (0., 180.), initial, method="DOP853",
        rtol=rtol, atol=rtol / 100, events=events,
    )
    result = []
    for cap, times, states in zip(CAPS, sol.t_events, sol.y_events):
        if len(times) != 1:
            raise RuntimeError(f"Expected one outward crossing at cap {cap}; got {len(times)}")
        result.append(row(cap, THETA, times[0], states[0], rtol, initial))
    print(json.dumps({
        "status": "unvalidated numerical diagnostic",
        "mode": "single fixed initial state, one continuous integration",
        "mu": model.MU, "kappa": model.KAPPA,
        "initial_energy": float(model.energy(initial)),
        "samples": len(sol.t), "rows": result,
    }, indent=2))


def continuation(rtol):
    theta = THETA
    rows = []
    for cap in CAPS:
        cache = {}
        def score(angle):
            if angle not in cache:
                result = model.shoot(angle, cap=cap, fixed=True, rtol=rtol)
                if not result["terminated"]:
                    raise RuntimeError(f"Flight at phase {angle} did not reach cap {cap}")
                cache[angle] = row(
                    cap, angle, result["t"], np.array(result["end"]),
                    rtol, np.array(result["initial"]),
                )
            return cache[angle]["tail"]["axial_residual"]
        step = 1e-9
        while step < .01:
            left, right = theta - step, theta + step
            if score(left) * score(right) < 0:
                break
            step *= 10
        theta = brentq(score, left, right, xtol=2e-13)
        score(theta)
        rows.append(cache[theta])
    print(json.dumps({
        "status": "unvalidated numerical diagnostic",
        "mode": "separate initial phase root for each finite exterior section",
        "mu": model.MU, "kappa": model.KAPPA, "rows": rows,
    }, indent=2))


def bracket(rtol):
    rows = []
    for theta in (THETA - 1e-8, THETA + 1e-8):
        result = model.shoot(theta, cap=CAPS[-1], fixed=True, rtol=rtol)
        if not result["terminated"]:
            raise RuntimeError(f"Flight at phase {theta} did not reach cap {CAPS[-1]}")
        rows.append(row(
            CAPS[-1], theta, result["t"], np.array(result["end"]),
            rtol, np.array(result["initial"]),
        ))
    print(json.dumps({
        "status": "unvalidated numerical diagnostic; endpoint signs do not certify an IVT",
        "mode": "two fixed phases at the largest exterior section",
        "mu": model.MU, "kappa": model.KAPPA, "rows": rows,
    }, indent=2))


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "candidate"
    rtol = float(sys.argv[2]) if len(sys.argv) > 2 else 2e-13
    if mode == "candidate":
        candidate(rtol)
    elif mode == "shoot":
        continuation(rtol)
    elif mode == "bracket":
        bracket(rtol)
    else:
        raise SystemExit("mode must be candidate, shoot, or bracket")
