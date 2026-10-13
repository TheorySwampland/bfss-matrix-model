# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scipy"]
# ///
"""Constrained rotating-frame SU(3) flow at fixed full SO(9) momentum."""

import json
from pathlib import Path
import runpy

import numpy as np
from scipy.linalg import null_space, orth


helper = runpy.run_path(str(Path(__file__).with_name("high-energy-orbit-probe.py")))
comm = helper["comm"]
color_basis = helper["color_basis"]
generators = helper["generators"]


def rank(matrix):
    return int(np.linalg.matrix_rank(matrix, tol=1e-8))


def analyze(radii, principal=True):
    basis = color_basis()
    ts = generators(principal)
    radii = np.asarray(radii, dtype=float)
    omega = np.sqrt(np.sum(radii ** 2) - radii ** 2)
    xs = np.zeros((9, 3, 3), dtype=complex)
    ps = np.zeros_like(xs)
    rotation = np.zeros((9, 9))
    for i in range(3):
        xs[2 * i] = radii[i] * ts[i]
        ps[2 * i + 1] = omega[i] * xs[2 * i]
        rotation[2 * i + 1, 2 * i] = omega[i]
        rotation[2 * i, 2 * i + 1] = -omega[i]

    def coordinates(matrices):
        return np.array([[np.trace(b @ x).real for b in basis] for x in matrices])

    x, p = coordinates(xs), coordinates(ps)
    hessian = np.zeros((72, 72))
    gauss = np.zeros((8, 144))
    angular = np.zeros((36, 144))
    spatial_generators = []
    for i in range(9):
        for j in range(i + 1, 9):
            eta = np.zeros((9, 9))
            eta[i, j], eta[j, i] = 1, -1
            spatial_generators.append(eta)

    for column in range(144):
        dx, dp = np.zeros_like(xs), np.zeros_like(ps)
        if column < 72:
            dx[column // 8] = basis[column % 8]
            hz = np.zeros_like(xs)
            for i in range(9):
                for j in range(9):
                    hz[i] += (comm(xs[j], comm(xs[j], dx[i]))
                              + comm(xs[j], comm(dx[j], xs[i]))
                              + comm(dx[j], comm(xs[j], xs[i])))
            hessian[:, column] = coordinates(hz).ravel()
        else:
            dp[(column - 72) // 8] = basis[column % 8]
        dg = -1j * sum((comm(dx[i], ps[i]) + comm(xs[i], dp[i])) for i in range(9))
        gauss[:, column] = [np.trace(b @ dg).real for b in basis]
        xc, pc = coordinates(dx), coordinates(dp)
        dl = xc @ p.T + x @ pc.T - pc @ x.T - p @ xc.T
        angular[:, column] = [dl[i, j] for i in range(9) for j in range(i + 1, 9)]

    w = np.kron(rotation, np.eye(8))
    flow = np.block([[-w, np.eye(72)], [-hessian, -w]])
    constraints = np.vstack([gauss, angular])
    mu = x @ p.T - p @ x.T
    stabilizer_coeff = null_space(np.column_stack([
        (eta @ mu - mu @ eta).ravel() for eta in spatial_generators]), rcond=1e-10)
    orbit_columns = []
    for t in basis:
        orbit_columns.append(np.concatenate([
            coordinates([1j * comm(t, q) for q in xs]).ravel(),
            coordinates([1j * comm(t, q) for q in ps]).ravel()]))
    for coeff in stabilizer_coeff.T:
        eta = sum(c * e for c, e in zip(coeff, spatial_generators))
        orbit_columns.append(np.concatenate([(eta @ x).ravel(), (eta @ p).ravel()]))
    orbit = np.column_stack(orbit_columns)
    quotient_basis = null_space(np.vstack([constraints, orbit.T]), rcond=1e-10)
    reduced = quotient_basis.T @ flow @ quotient_basis
    spectrum = np.linalg.eigvals(reduced)
    unstable = sorted([complex(z) for z in spectrum if z.real > 1e-6],
                      key=lambda z: (z.real, z.imag))
    oscillatory = spectrum[(np.abs(spectrum.real) < 1e-6) & (spectrum.imag > 1e-6)]
    values, counts = np.unique(np.round(oscillatory.imag ** 2, 7), return_counts=True)
    gauge_basis = orth(orbit, rcond=1e-10)
    residual = flow @ quotient_basis - quotient_basis @ reduced
    quotient_error = residual - gauge_basis @ (gauge_basis.T @ residual)
    return {
        "embedding": "principal" if principal else "2+1",
        "radii": radii.tolist(),
        "omega": omega.tolist(),
        "moment_plane_entries": [float(mu[2 * i, 2 * i + 1]) for i in range(3)],
        "gauss_rank": rank(gauss),
        "combined_constraint_rank": rank(constraints),
        "moment_stabilizer_dimension": int(stabilizer_coeff.shape[1]),
        "orbit_rank": rank(orbit),
        "linear_slice_phase_dimension": int(reduced.shape[0]),
        "kernel_dimension": int(reduced.shape[0] - rank(reduced)),
        "squared_kernel_dimension": int(reduced.shape[0] - rank(reduced @ reduced)),
        "positive_real_eigenvalues": [[z.real, z.imag] for z in unstable],
        "pure_imaginary_squared_frequency_multiplicity": [[float(v), int(c)] for v, c in zip(values, counts)],
        "constraint_preservation_error": float(np.max(np.abs(constraints @ flow @ quotient_basis))),
        "quotient_representative_error": float(np.max(np.abs(quotient_error))),
        "constraint_orbit_error": float(np.max(np.abs(constraints @ orbit))),
        "hessian_symmetry_error": float(np.max(np.abs(hessian - hessian.T))),
    }


def main():
    cases = [(True, [1, 1, 1]), (False, [1, 1, 1]), (True, [1, 1, 0.99]),
             (True, [1, 1, 1.001]), (True, [1, 1, 1.01]),
             (True, [1, 1, 1.1]), (True, [0.99, 1, 1.01]),
             (False, [0.99, 1, 1.01])]
    result = {"scope": "Floating-point constrained linear-flow pilot; no nonlinear or quantum conclusion.",
              "case": [analyze(r, principal) for principal, r in cases]}
    path = Path(__file__).with_name("rotating-orbit-result.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    for case in result["case"]:
        print(json.dumps(case))


if __name__ == "__main__":
    main()
