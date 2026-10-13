# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scipy"]
# ///
"""Reproduce the SU(3) breathing-orbit Hessian and scalar Floquet pilot."""

import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import null_space
from scipy.special import ellipj, ellipk


def comm(a, b):
    return a @ b - b @ a


def color_basis():
    basis = []
    for i in range(3):
        for j in range(i + 1, 3):
            a = np.zeros((3, 3), dtype=complex)
            a[i, j] = a[j, i] = 1 / np.sqrt(2)
            basis.append(a)
            a = np.zeros((3, 3), dtype=complex)
            a[i, j], a[j, i] = -1j / np.sqrt(2), 1j / np.sqrt(2)
            basis.append(a)
    basis.extend([np.diag([1, -1, 0]) / np.sqrt(2),
                  np.diag([1, 1, -2]) / np.sqrt(6)])
    return basis


def generators(principal=False):
    if principal:
        return [np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]]) / np.sqrt(2),
                np.array([[0, -1j, 0], [1j, 0, -1j], [0, 1j, 0]]) / np.sqrt(2),
                np.diag([1, 0, -1])]
    return [np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]]) / 2,
            np.array([[0, -1j, 0], [1j, 0, 0], [0, 0, 0]]) / 2,
            np.diag([1, -1, 0]) / 2]


def spectrum(matrix):
    eigenvalues = np.linalg.eigvalsh(matrix)
    values, counts = np.unique(np.round(eigenvalues, 9), return_counts=True)
    return [[float(v), int(c)] for v, c in zip(values, counts)]


def embedding_result(principal):
    basis = color_basis()
    ts = generators(principal)
    hessian = np.zeros((24, 24))
    divergence = np.zeros((8, 24))
    casimir = np.zeros((8, 8))
    for a, x in enumerate(basis):
        cx = sum(comm(t, comm(t, x)) for t in ts)
        casimir[:, a] = [np.trace(b @ cx).real for b in basis]
        for k in range(3):
            z = [np.zeros((3, 3), dtype=complex) for _ in range(3)]
            z[k] = x
            d = -1j * sum(comm(ts[j], z[j]) for j in range(3))
            divergence[:, 8 * k + a] = [np.trace(b @ d).real for b in basis]
            for i in range(3):
                hz = sum(comm(ts[j], comm(ts[j], z[i]))
                         + comm(ts[j], comm(z[j], ts[i]))
                         + comm(z[j], comm(ts[j], ts[i])) for j in range(3))
                hessian[8 * i:8 * (i + 1), 8 * k + a] = [
                    np.trace(b @ hz).real for b in basis]
    transverse = null_space(divergence)
    return {
        "active_full_spectrum": spectrum(hessian),
        "active_divergence_free_spectrum": spectrum(transverse.T @ hessian @ transverse),
        "perpendicular_spectrum_per_direction": spectrum(casimir),
        "divergence_rank": int(np.linalg.matrix_rank(divergence)),
        "hessian_symmetry_error": float(np.max(np.abs(hessian - hessian.T))),
    }


def scalar_result(lam, rtol):
    half_period = np.sqrt(2) * ellipk(0.5)

    def rhs(t, flat):
        q = ellipj(np.sqrt(2) * t, 0.5)[1]
        return (np.array([[0, 1], [-lam * q * q, 0]]) @ flat.reshape(2, 2)).ravel()

    solution = solve_ivp(rhs, [0, half_period], np.eye(2).ravel(),
                         method="DOP853", rtol=rtol, atol=rtol / 100)
    monodromy = solution.y[:, -1].reshape(2, 2)
    exact_trace = 2 * np.sqrt(2) * np.cos(np.pi * np.sqrt(1 + 4 * lam) / 4)
    return {
        "lambda": lam,
        "relative_tolerance": rtol,
        "success": bool(solution.success),
        "half_period_monodromy": monodromy.tolist(),
        "exact_half_period_trace": float(exact_trace),
        "trace_error": float(abs(np.trace(monodromy) - exact_trace)),
        "determinant_error": float(abs(np.linalg.det(monodromy) - 1)),
        "full_period_trace": float(np.trace(monodromy @ monodromy)),
    }


def main():
    half_period = float(np.sqrt(2) * ellipk(0.5))
    result = {
        "scope": "Numerical pilot; exact derivation is in high-energy-orbit-stability.md.",
        "amplitude": 1,
        "half_period": half_period,
        "growth_exponent": float(np.arcsinh(1) / half_period),
        "reducible_2_plus_1": embedding_result(False),
        "principal_3": embedding_result(True),
        "floquet": [scalar_result(lam, tol) for tol in (1e-9, 2e-12)
                    for lam in (-0.25, 0, 0.75, 2, 6, 12)],
    }
    path = Path(__file__).with_name("high-energy-orbit-result.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "result": str(path),
        "reducible_2_plus_1": result["reducible_2_plus_1"],
        "principal_3": result["principal_3"],
        "max_trace_error_fine": max(x["trace_error"] for x in result["floquet"]
                                    if x["relative_tolerance"] == 2e-12),
        "growth_exponent": result["growth_exponent"],
    }, indent=2))


if __name__ == "__main__":
    main()
