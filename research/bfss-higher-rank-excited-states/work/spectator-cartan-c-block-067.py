"""New batch-067 diagnostic for the actual Cartan-circle c variational block."""

import argparse
import json

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ellipj


def matrix(theta, sector, phase, mu, kappa, energy_ratio):
    eig = (
        np.array([1.0, 1.0, -2.0]) * np.cos(theta) / np.sqrt(12.0)
        + np.array([1.0, -1.0, 0.0]) * np.sin(theta) / 2.0
    )
    other = [j for j in range(3) if j != sector]
    shear = eig[sector]
    difference = eig[other[0]] - eig[other[1]]
    norm = np.diag([1.0 / np.sqrt(10.0), 1.0 / np.sqrt(6.0)])
    raw_s = np.array(
        [
            [-3.0 * shear**2 - 2.0 * difference**2, 3.0 * shear * difference],
            [3.0 * shear * difference, -difference**2],
        ]
    )
    if sector == 2:
        raw_a = np.diag([-2.0, -6.0])
    else:
        raw_a = np.array([[-14.0, 6.0], [6.0, -6.0]])
    nu = np.sqrt(6.0 * mu / (5.0 * np.sqrt(kappa))) * energy_ratio**0.25
    cn = ellipj(nu * theta + phase, 0.5)[1]
    a_squared = 15.0 * np.sqrt(kappa) / 4.0 * energy_ratio**0.5 * cn**2
    stiffness = (
        72.0 * mu**2 / kappa * norm @ raw_s @ norm
        + 8.0 * mu * a_squared / (35.0 * kappa) * norm @ raw_a @ norm
    )
    out = np.zeros((4, 4))
    out[:2, 2:] = np.eye(2)
    out[2:, :2] = stiffness
    return out


def run_sector(sector, args):
    q = np.eye(4)
    total = np.zeros(4)
    blocks = int(np.ceil(args.time / args.step))
    for index in range(blocks):
        left = index * args.step
        right = min((index + 1) * args.step, args.time)
        sol = solve_ivp(
            lambda t, y: (
                matrix(t, sector, args.phase, args.mu, args.kappa, args.energy_ratio)
                @ y.reshape(4, 4)
            ).ravel(),
            (left, right),
            q.ravel(),
            rtol=2e-10,
            atol=2e-12,
            max_step=0.08,
            method="DOP853",
        )
        q, r = np.linalg.qr(sol.y[:, -1].reshape(4, 4))
        total += np.log(np.abs(np.diag(r)))
    return {
        "sector": sector,
        "finite_time_qr_rate": (total / args.time).tolist(),
        "qr_rate_sum": float(np.sum(total) / args.time),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--time", type=float, default=400.0)
    parser.add_argument("--step", type=float, default=8.0)
    parser.add_argument("--phase", type=float, default=0.0)
    parser.add_argument("--mu", type=float, default=0.457)
    parser.add_argument("--kappa", type=float, default=0.7266)
    parser.add_argument("--energy-ratio", type=float, default=1.0)
    args = parser.parse_args()
    output = {"parameter": vars(args), "diagnostic_only": True}
    output["result"] = [run_sector(sector, args) for sector in range(3)]
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
