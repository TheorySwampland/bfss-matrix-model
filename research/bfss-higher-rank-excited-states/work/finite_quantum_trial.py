"""Exact radial Rayleigh--Ritz matrices for finite-label BFSS trials.

Run with: uv run --with numpy --with scipy python <this-file>
All finite matrix elements are analytic; reported optimizers are numerical.
"""

import json
import math

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize, minimize_scalar


def coefficient(n, seed="84"):
    s = 36 + 6 * n
    v0 = (72 * n * n + 981 * n + 3024) / 14
    v1 = (72 * n * n + 1005 * n + 3192) / 14
    coupling = (72 * n + 288) if seed == "84" else (48 * n + 192)
    return s, v0, v1, coupling


def matrix(width0, width1, coefficient):
    s, v0, v1, coupling = coefficient
    a = np.asarray(width0)[:, None]
    b = np.asarray(width1)[:, None]

    def block(width, shape, potential):
        t = (width + width.T) / 2
        overlap = (np.sqrt(width * width.T) / t) ** shape
        h = overlap * (shape * width * width.T / (2 * t) + potential / t**2)
        return overlap, h

    s0, h0 = block(a, s, v0)
    s1, h1 = block(b, s + 1, v1)
    t = (a + b.T) / 2
    h01 = (np.sqrt(a * b.T) / t) ** s * np.sqrt(coupling * b.T) / t
    zero = np.zeros((len(a), len(b)))
    return np.block([[s0, zero], [zero.T, s1]]), np.block([[h0, h01], [h01.T, h1]])


def energy(width0, width1, coefficient):
    overlap, h = matrix(width0, width1, coefficient)
    value, vector = eigh(overlap)
    keep = value > 1e-12 * value[-1]
    transform = vector[:, keep] / np.sqrt(value[keep])
    return float(eigh(transform.T @ h @ transform, eigvals_only=True)[0])


def one_width(coefficient):
    result = minimize_scalar(
        lambda x: energy([math.exp(x)], [math.exp(x)], coefficient),
        bounds=(-5, 7), method="bounded", options={"xatol": 1e-13},
    )
    return math.exp(result.x), float(result.fun)


def radial_lower(coefficient):
    s, v0, v1, coupling = coefficient
    angular = ((2 * s - 2) ** 2 - 1) / 8
    potential = min(v0 / (s * (s + 1)), v1 / ((s + 1) * (s + 2)))
    eta = coupling / s
    t = (math.sqrt(eta) + math.sqrt(eta + 32 * potential * angular)) / (8 * potential)
    r = t ** (1 / 3)
    bound = angular / r**2 + potential * r**4 - math.sqrt(eta) * r
    return {"value": bound, "r": r, "angular": angular, "potential": potential, "eta": eta}


def internal_coefficient(m):
    # SU(2), two-row Gram determinant power m, highest fermion (6,0,0,0).
    return 4 * m + 13.5, 4 * m * m + 32 * m + 54, 4 * m * m + 34 * m + 62, 16 * (2 * m + 3)


def compute(n, seed="84"):
    c = coefficient(n, seed)
    width, e1 = one_width(c)
    separate = minimize(
        lambda x: energy([math.exp(x[0])], [math.exp(x[1])], c),
        [math.log(width), math.log(width)], method="Nelder-Mead",
        options={"xatol": 1e-10, "fatol": 1e-10},
    )
    radial = []
    for count in (4, 8, 12, 16):
        widths = width * np.exp(np.linspace(-0.45, 0.45, count))
        radial.append({"count_per_channel": count, "value": energy(widths, widths, c)})
    result = {
        "n": n, "seed": seed, "coefficient": c,
        "common_width": width, "common_energy": e1,
        "separate_width": np.exp(separate.x).tolist(), "separate_energy": float(separate.fun),
        "radial_ritz": radial, "radial_lower": radial_lower(c),
    }
    if seed == "84":
        for shift in (3, 4):
            internal_width, internal_energy = one_width(internal_coefficient(n + shift))
            result[f"internal_shift_{shift}"] = {"m": n + shift, "width": internal_width, "value": internal_energy}
    return result


if __name__ == "__main__":
    result = {
        "normalization": "H = -Delta/2 + V4 + B, tr(Ta Tb)=delta_ab",
        "result": [compute(n) for n in (0, 1, 2, 4, 8, 16, 32, 64)],
        "seed44_sample": [compute(n, "44") for n in (0, 3, 8)],
        "large_n_trial_coefficient": 4.5 * (24 / 7) ** (1 / 3),
        "large_n_threshold_coefficient": 3 * 2 ** (2 / 3),
        "uniform_exclusion": {
            "scale": "(n+6)^(4/3)",
            "radial_lower_coefficient": 5.5,
            "channel_upper_coefficient": (41 / 12) * 4 ** (1 / 3),
            "exact_comparison_after_cubing": [68921, 71874],
        },
    }
    print(json.dumps(result, indent=2))
