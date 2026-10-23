"""One bounded BFSS flight from a nonlinear canonically matched axial port.

Run:
    uv run --with numpy --with scipy --with mpmath python bfss-axial-port-flight.py

The exact launch is a specified energy-one representative of the accepted
normal port family. Its omitted canonical lift has Q-error O(delta^3),
P-error O(delta^4), and fast-action error O(delta^6); no constants for these
asymptotic bounds or validated ODE enclosures are supplied by this run.
"""

import json
from pathlib import Path

import mpmath as mp
import numpy as np
import scipy
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


mp.mp.dps = 70
previous = json.loads(Path(__file__).with_name("core-axial-sixth-cell.json").read_text())
previous = previous["fourier"][-1]
mu = float(previous["mu"])
kappa = float(previous["kappa"])
elliptic_k = mp.ellipk(mp.mpf("0.5"))
omega = mp.pi * mp.sqrt(2) / (2 * elliptic_k)
nome = mp.exp(-mp.pi)
u0 = mp.fsum(
    2 * mp.sqrt(2) * mp.pi / elliptic_k
    * nome**(n + mp.mpf("0.5")) / (1 + nome**(2 * n + 1))
    / ((2 * n + 1) * omega)**2
    for n in range(32)
)
alpha = float(mp.sqrt(3) * u0 / 2)
beta = 5 / np.sqrt(3)
amplitude = 3**(-0.25)
delta = 1 / 16
eta = -93 / 100
qx, qy = delta, 0.0
px = eta * delta**2
py = -np.sqrt(eta**2 + kappa / 2) * delta**2 / np.sqrt(mu)
section_s = qx + alpha * qx**2 / amplitude
section_b = 0.0
section_ps = px / (1 + 2 * alpha * qx / amplitude)
section_pb = py / (1 + beta * qx / amplitude)


def radial_energy(radius):
    return (
        3 * radius**4 + radius * section_s**3 / (2 * np.sqrt(3))
        + section_s**4 / 16 + (section_ps**2 + section_pb**2) / 2
    )


section_r = brentq(lambda radius: radial_energy(radius) - 1, 0, amplitude,
                  xtol=1e-15, rtol=1e-15)
initial = np.array([
    section_r + section_s / np.sqrt(12),
    section_b,
    section_r - 2 * section_s / np.sqrt(12),
    section_ps / np.sqrt(12),
    section_pb,
    -2 * section_ps / np.sqrt(12),
])


def field(time, state):
    del time
    a, b, c, va, vb, vc = state
    return [va, vb, vc,
            -a * (a*a + c*c - b*b / 2),
            b * (2*a*a - b*b - 4*c*c),
            -2*c * (a*a + b*b)]


def energy(state):
    a, b, c, va, vb, vc = np.asarray(state)
    return 2*va*va + vb*vb/2 + vc*vc + (a*a-b*b/2)**2 + 2*c*c*(a*a+b*b)


def radius(state):
    a, b, c = np.asarray(state)[:3]
    return np.sqrt(4*a*a+b*b+2*c*c)


def radial_velocity(state):
    a, b, c, va, vb, vc = np.asarray(state)
    return (4*a*va+b*vb+2*c*vc) / radius(state)


def valley_distance(state):
    a, b, c = np.asarray(state)[:3]
    norm_squared = 4*a*a+b*b+2*c*c
    distances_squared = np.array([
        4*a*a+b*b,
        norm_squared - (4*a+np.sqrt(2)*b)**2 / 6,
        norm_squared - (4*a-np.sqrt(2)*b)**2 / 6,
    ])
    return np.sqrt(np.maximum(distances_squared, 0))


def outward_radius_event(time, state):
    del time
    return radius(state) - 3


def inward_radius_event(time, state):
    del time
    return radius(state) - 3


def radius_extremum_event(time, state):
    del time
    a, b, c, va, vb, vc = state
    return 4*a*va+b*vb+2*c*vc


outward_radius_event.direction = 1
inward_radius_event.direction = -1
radius_extremum_event.direction = -1
time_limit = 8 / delta
solution = solve_ivp(
    field, (0, time_limit), initial, method="DOP853",
    rtol=2e-12, atol=2e-14, max_step=0.025,
    dense_output=True,
    events=[outward_radius_event, inward_radius_event, radius_extremum_event],
)
assert solution.success, solution.message
sample_times = np.linspace(0, time_limit, 12801)
samples = solution.sol(sample_times)
energies = energy(samples)
radii = radius(samples)
distances = valley_distance(samples)
nearest = distances.min(axis=0)
max_index = int(np.argmax(radii))
event_records = []
for name, times, states in zip(
    ["outward_R3", "inward_R3", "radius_maximum"],
    solution.t_events, solution.y_events,
):
    for time, state in zip(times, states):
        event_records.append({
            "event": name, "time": float(time), "state": state.tolist(),
            "radius": float(radius(state)),
            "radial_velocity": float(radial_velocity(state)),
            "valley_distance": valley_distance(state).tolist(),
            "energy_error": float(energy(state) - 1),
        })
event_records.sort(key=lambda row: row["time"])

# The ambient charge is exactly zero for this factor. Evaluate the original
# matrix formula on representative samples to retain a numerical sanity check.
t = [np.array(matrix, dtype=complex) for matrix in [
    [[0, 0, 0], [0, 0, -1j], [0, 1j, 0]],
    [[0, 0, 1j], [0, 0, 0], [-1j, 0, 0]],
    [[0, -1j, 0], [1j, 0, 0], [0, 0, 0]],
]]
c_profile = [np.diag([0.5, -0.5, 0]),
             np.array([[0, -0.5, 0], [-0.5, 0, 0], [0, 0, 0]]),
             np.zeros((3, 3))]
max_gauss = 0.0
max_spatial = 0.0
for state in samples[:, ::128].T:
    a, b, c, va, vb, vc = state
    matrices = [a*t[0]+b*c_profile[0], a*t[1]+b*c_profile[1], c*t[2]]
    velocities = [va*t[0]+vb*c_profile[0], va*t[1]+vb*c_profile[1], vc*t[2]]
    gauss = 1j * sum((x@v-v@x for x, v in zip(matrices, velocities)),
                    np.zeros((3, 3), dtype=complex))
    max_gauss = max(max_gauss, float(np.linalg.norm(gauss)))
    for i in range(3):
        for j in range(i+1, 3):
            value = np.trace(matrices[i]@velocities[j]-matrices[j]@velocities[i])
            max_spatial = max(max_spatial, float(abs(value)))

result = {
    "status": "One bounded floating-point exploratory flight; not a validated enclosure",
    "scope": "Exact energy-one representative of a specified member of the accepted axial normal source family",
    "source_direction": "eta=-93/100 in I=[-24/25,-37/40]; not identified with the distinguished batch078 direction",
    "canonical_matching": {"configuration_error": "O(delta^3)",
                           "momentum_error": "O(delta^4)",
                           "fast_action_error": "O(delta^6)",
                           "numerical_constants_available": False},
    "version": {"numpy": np.__version__, "scipy": scipy.__version__, "mpmath": mp.__version__},
    "parameter": {"mu": mu, "kappa": kappa, "A": amplitude,
                  "delta": delta, "eta": eta, "U0": mp.nstr(u0, 45),
                  "alpha": alpha, "beta": beta},
    "normal_launch": {"Q_s": qx, "Q_c": qy, "P_s": px, "P_c": py,
                      "quartic_energy": float((px*px-mu*py*py)/2+kappa*qx**4/4)},
    "section_launch": {"r": section_r, "s": section_s, "b": section_b,
                       "p_r": 0, "p_s": section_ps, "p_b": section_pb},
    "initial_state_order": ["a", "b", "c", "a_dot", "b_dot", "c_dot"],
    "initial_state": initial.tolist(),
    "integration": {"time_limit": time_limit, "rtol": 2e-12, "atol": 2e-14,
                    "max_step": 0.025, "accepted_step_count": len(solution.t)-1,
                    "function_evaluations": solution.nfev, "message": solution.message},
    "diagnostic": {"initial_energy_error": float(energy(initial)-1),
                   "maximum_sampled_absolute_energy_error": float(np.max(np.abs(energies-1))),
                   "maximum_sampled_gauss_norm": max_gauss,
                   "maximum_sampled_spatial_charge": max_spatial,
                   "maximum_sampled_radius": float(radii[max_index]),
                   "time_at_maximum_sampled_radius": float(sample_times[max_index]),
                   "valley_distance_at_maximum_radius": distances[:, max_index].tolist(),
                   "terminal_radius": float(radii[-1]),
                   "terminal_radial_velocity": float(radial_velocity(samples[:, -1])),
                   "terminal_valley_distance": distances[:, -1].tolist()},
    "terminal_state": samples[:, -1].tolist(),
    "event": event_records,
    "sample": [{"time": float(time), "state": state.tolist(), "energy": float(energy(state)),
                "radius": float(radius(state)), "nearest_valley_distance": float(valley_distance(state).min())}
               for time, state in zip(sample_times[::100], samples[:, ::100].T)],
}
print(json.dumps(result, indent=2, sort_keys=True))
