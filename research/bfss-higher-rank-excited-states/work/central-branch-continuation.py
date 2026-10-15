"""Focused continuation of the BFSS breathing outgoing manifold.

Run with: uv run --with numpy --with scipy python <this-file>
The printed values are floating-point diagnostics, not interval enclosures.
"""

import json

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root_scalar
from scipy.special import ellipk, gamma


DELTA = 0.08
PERIOD = 2 * np.sqrt(2) * ellipk(0.5)
SLOPE = 2 / np.sqrt(21)
TOLERANCE = 2e-13


def rhs(time, state):
    x, velocity, d, speed = state
    return velocity, -2 * x**3 - 4 * x * d**2, speed, -6 * x**2 * d


def energy(state):
    x, velocity, d, speed = state
    return 3 * velocity**2 + 2 * speed**2 + 3 * x**4 + 12 * x**2 * d**2


def seed(b):
    d = SLOPE * b**2
    speed = -2 * b
    x = np.sqrt(-2 * d**2 + np.sqrt(4 * d**4 + 1 - 2 * speed**2 / 3))
    return x, 0, d, speed


def downward_crossing(time, state):
    return state[0]


downward_crossing.direction = -1


def nth_state(b, number):
    solution = solve_ivp(
        rhs, (0, 1.15 * number * PERIOD), seed(b), method="DOP853",
        rtol=TOLERANCE, atol=TOLERANCE / 100, max_step=0.10,
        events=downward_crossing,
    )
    if len(solution.t_events[0]) < number:
        raise RuntimeError("The requested local crossing was not reached.")
    return solution.t_events[0][number - 1], solution.y_events[0][number - 1]


def manifold_point(number):
    def mismatch(shift):
        b = 1 / (SLOPE * PERIOD * (number - 0.75) + shift)
        return nth_state(b, number)[1][2] + DELTA

    low, high = 1 / DELTA - 5, 1 / DELTA + 5
    for _ in range(11):
        if mismatch(low) * mismatch(high) < 0:
            break
        low -= 5
        high += 5
    else:
        raise RuntimeError("No local shooting bracket was found.")
    root = root_scalar(mismatch, bracket=(low, high), xtol=5e-11, rtol=5e-14)
    b = 1 / (SLOPE * PERIOD * (number - 0.75) + root.root)
    time, state = nth_state(b, number)
    return {
        "number": number, "seed_b": b, "seed_energy": energy(seed(b)),
        "time": time, "state": state.tolist(), "energy": energy(state),
    }


def outer_section(time, state):
    return state[2]**2 - 1


outer_section.direction = 1


def turning_section(time, state):
    return state[3]


def central_section(time, state):
    return state[2]


def first_excursion(row):
    speed = row["state"][3]
    initial = 0, -np.sqrt(1 - 2 * speed**2 / 3), -DELTA, speed
    solution = solve_ivp(
        rhs, (0, 120), initial, method="DOP853",
        rtol=TOLERANCE, atol=TOLERANCE / 100, max_step=0.04,
        events=(outer_section, turning_section, central_section),
        dense_output=True,
    )
    entry_time, entry_state = solution.t_events[0][0], solution.y_events[0][0]
    turn_index = next(i for i, time in enumerate(solution.t_events[1]) if time > entry_time)
    turn_time, turn_state = solution.t_events[1][turn_index], solution.y_events[1][turn_index]
    return_index = next(i for i, time in enumerate(solution.t_events[2]) if time > turn_time)
    return_time, return_state = solution.t_events[2][return_index], solution.y_events[2][return_index]
    sample = solution.sol(np.linspace(0, return_time, 10001))
    x, velocity, _, _ = return_state
    momentum = 6 * velocity
    coefficient = 12 / np.pi * gamma(0.75)**2 * (3 / 8)**0.25
    action = coefficient * x**2 - x * momentum + momentum**2 / (2 * coefficient)
    return {
        "number": row["number"], "entry_time": entry_time,
        "entry_state": entry_state.tolist(), "turn_time": turn_time,
        "turn_state": turn_state.tolist(), "return_time": return_time,
        "return_state": return_state.tolist(), "return_action": action,
        "return_inverse_square": 4 * np.sqrt(2) * np.sqrt(3) / action**2,
        "max_energy_drift_before_return": float(np.max(np.abs(energy(sample) - 3))),
    }


if __name__ == "__main__":
    for number in (8, 16, 32, 64, 128):
        row = manifold_point(number)
        print(json.dumps({"manifold": row}), flush=True)
        if number >= 32:
            print(json.dumps({"excursion": first_excursion(row)}), flush=True)
