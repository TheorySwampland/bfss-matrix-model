"""Working deterministic finite-g high-grade scalar amplitudes.

The eight-charge norm components of grades8 and6, and the ninth-charge
energy component of grade9, are evaluated without a sampled inner amplitude.
They are components of the full trial, not its complete norm or energy.

Run: uv run --no-project --with numpy --with scipy --with sympy python
     work/eight_charge_high_grade.py --samples 100 --output work/eight-charge-high-grade-result.json
"""

import argparse
import json
import time
from pathlib import Path

import numpy as np

from eight_charge_common import ChargeData, adjoint_parameter, haar_frame, positive_charges


class PositiveWordPoint:
    """Precompute an ordered positive-charge word at a bosonic point.

    The list is in operator order: its last charge acts first.  The common
    Gaussian is removed.  prefactor=1/16 is appropriate for the full trial.
    """

    def __init__(self, charges, x, prefactor=1.0):
        self.charges = list(charges)
        self.x = np.array(x, copy=True)
        self.prefactor = prefactor
        self.count = len(charges)
        self.u, self.v = np.array([charge.symbol(x) for charge in charges]).transpose(1, 0, 2)
        self.ju, self.jv = np.array([charge.symbol_jacobian(x) for charge in charges]).transpose(1, 0, 2, 3)
        self.dc = np.array([charge.derivative_creation for charge in charges])
        self.da = np.array([charge.derivative_annihilation for charge in charges])
        self.pair = [(j, l) for j in range(self.count) for l in range(j + 1, self.count)]
        self.keep = np.array([[t for t in range(self.count) if t not in (j, l)]
                              for j, l in self.pair], dtype=int)
        self.scalar = np.array([self.v[j] @ self.u[l] + np.sum(self.da[j] * self.ju[l])
                                for j, l in self.pair])
        self.sign = np.array([(-1) ** (l - j - 1) for j, l in self.pair])
        self.replacement = np.empty((len(self.pair), max(0, self.count - 2), 64), dtype=complex)
        for p, (j, l) in enumerate(self.pair):
            right_direction = self.da[j] @ self.u[l]
            left_direction = self.jv[j] @ self.u[l]
            for column, t in enumerate(self.keep[p]):
                self.replacement[p, column] = (
                    self.dc[t].T @ left_direction if t < j
                    else self.ju[t].T @ right_direction
                )

    def top_amplitude(self, frame):
        if frame.shape != (64, self.count):
            raise ValueError("The frame degree must equal the charge count.")
        return self.prefactor * np.linalg.det(frame.conj().T @ self.u.T)

    def one_annihilator_amplitude(self, frame):
        degree = self.count - 2
        if frame.shape != (64, degree):
            raise ValueError("The frame degree must be charge count minus two.")
        if degree == 0:
            return self.prefactor * np.sum(self.sign * self.scalar)
        projection = frame.conj().T @ self.u.T
        matrices = np.array([projection[:, keep] for keep in self.keep])
        base = np.linalg.det(matrices)
        projected_replacement = np.einsum("ar,pcr->pca", frame.conj().T, self.replacement)
        amended = np.repeat(matrices[:, None, :, :], degree, axis=1)
        for column in range(degree):
            amended[:, column, :, column] = projected_replacement[:, column, :]
        derivative_sum = np.linalg.det(amended).sum(axis=1)
        return self.prefactor * np.sum(self.sign * (self.scalar * base + derivative_sum))

    def adjoint_top_amplitude(self, adjoint_charge, frame):
        """Top exterior component of q_adjoint times this entire word.

        Only the top component of the original word can reach degree n+1,
        so this is an exact component of the full ninth-charge state.
        """
        degree = self.count + 1
        if frame.shape != (64, degree):
            raise ValueError("The frame degree must be charge count plus one.")
        u_adjoint, _ = adjoint_charge.symbol(self.x)
        columns = np.column_stack((u_adjoint, self.u.T))
        projection = frame.conj().T @ columns
        value = np.linalg.det(projection)
        derivative_left = frame.conj().T @ adjoint_charge.derivative_creation.T
        derivative_right = np.einsum("ar,imr->ima", frame.conj().T, self.ju)
        active = np.flatnonzero(np.any(adjoint_charge.derivative_creation != 0, axis=1))
        for i in range(self.count):
            matrices = np.repeat(projection[None, :, :], len(active), axis=0)
            matrices[:, :, 0] = derivative_left[:, active].T
            matrices[:, :, i + 1] = derivative_right[i, active]
            value += np.linalg.det(matrices).sum()
        return self.prefactor * value


def closure_check():
    """Compare complete four-charge grade2 against the existing exact witness."""
    import eight_charge_gaussian_closure as certificate

    x_small = [[0] * 3 for _ in range(9)]
    x_small[0][0] = x_small[2][1] = x_small[4][2] = 1
    first, second = (0, 0, 1, 0), (0, 0, 1, 1)
    _, state, _, _ = certificate.trial(x_small, 1, first, second)
    x = np.zeros((9, 8))
    x[0, 0] = x[2, 1] = x[4, 6] = 1
    charges = positive_charges(1 / np.sqrt(2))
    word = PositiveWordPoint([charges[1], charges[0], charges[6], charges[7]], x)
    color_map = [0, 1, 6]
    count = 0
    error = 0.0
    for mask, expected in state.items():
        if mask.bit_count() != 2:
            continue
        selected = [p for p in range(24) if mask & (1 << p)]
        selected = [8 * color_map[p // 8] + p % 8 for p in selected]
        frame = np.eye(64, dtype=complex)[:, selected]
        actual = word.one_annihilator_amplitude(frame)
        error = max(error, float(abs(actual - complex(expected))))
        count += 1
    assert error < 1e-10, error
    return {"kind": "four_charge_grade_two_exact_witness", "nonzero_components": count,
            "maximum_absolute_error": error, "effective_su2_coupling": 1}


def benchmark(samples=100, seed=690802):
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(9, 8)) / np.sqrt(2)
    coupling = 3 ** -1.5
    charges = positive_charges(coupling)
    start = time.perf_counter()
    point = PositiveWordPoint(charges, x, prefactor=1 / 16)
    setup = time.perf_counter() - start
    adjoint = ChargeData(adjoint_parameter(charges[-1].parameter), coupling)
    result = []
    for degree, evaluator in ((8, point.top_amplitude), (6, point.one_annihilator_amplitude),
                              (9, lambda frame: point.adjoint_top_amplitude(adjoint, frame))):
        frames = [haar_frame(rng, degree) for _ in range(samples)]
        start = time.perf_counter()
        value = np.array([evaluator(frame) for frame in frames])
        elapsed = time.perf_counter() - start
        result.append({"degree": degree, "samples": samples, "elapsed_seconds": elapsed,
                       "seconds_per_amplitude": elapsed / samples,
                       "first_amplitude": [float(value[0].real), float(value[0].imag)],
                       "finite_count": int(np.isfinite(value).sum())})
    return {"kind": "complete_finite_coupling_component_benchmark", "seed": seed,
            "coupling": coupling, "width": 3.0, "setup_seconds": setup,
            "component": result, "grade_six_determinants": len(point.pair) * (point.count - 1),
            "warning": "Only grades8/6 of the norm state and grade9 of its adjoint-charge state are computed; no full norm, energy, or binding claim."}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=100)
    parser.add_argument("--output")
    args = parser.parse_args()
    record = [closure_check(), benchmark(args.samples)]
    text = json.dumps(record, indent=2)
    print(text)
    if args.output:
        Path(args.output).write_text(text + "\n")


if __name__ == "__main__":
    main()
