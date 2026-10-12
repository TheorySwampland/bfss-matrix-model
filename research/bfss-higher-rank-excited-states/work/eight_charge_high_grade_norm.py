"""Exact fermion norms of finite-g grades eight, six and adjoint grade nine.

An orthonormal eight-dimensional space containing the creator columns splits
grade six into Lambda^6 S and Lambda^5 S tensor S-perp.  Grade nine splits into
Lambda^8 S tensor S-perp and Lambda^7 S tensor Lambda^2 S-perp.  Their small
orthogonal coefficient arrays give exact norms without Slater sampling.

The adjugate formula used in grade nine requires no inverse and remains valid
at singular creator matrices.  All returned norms include |point.prefactor|^2.
An energy caller must supply its own factor 1/2.  These are partial components,
not the complete trial norm or energy.

Run from the research unit:
uv run --no-project --with numpy --with scipy --with sympy python
    work/eight_charge_high_grade_norm.py --samples 10 --output <result.json>
"""

import argparse
import copy
import itertools
import json
import os
import time
from functools import cached_property
from pathlib import Path

for _thread_variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_thread_variable, "1")

import numpy as np

from eight_charge_common import ChargeData, adjoint_parameter, haar_frame, positive_charges
from eight_charge_high_grade import PositiveWordPoint


INDEX_EIGHT = np.arange(8)
KEEP_SEVEN = np.array([[j for j in range(8) if j != i] for i in range(8)])
SIX_SUBSET = np.array(list(itertools.combinations(range(8), 6)))
FIVE_SUBSET = np.array(list(itertools.combinations(range(8), 5)))
FIVE_COLUMN = np.array([[j for j in range(6) if j != i] for i in range(6)])
NINE_ROW_PAIR = np.array(list(itertools.combinations(range(9), 2)))
NINE_MINOR_ROW = np.array([[j for j in range(9) if j not in pair]
                           for pair in NINE_ROW_PAIR])


def adjugate_eight(matrix):
    """Return the polynomial adjugate of an 8x8 matrix, including at rank seven."""
    matrix = np.asarray(matrix)
    if matrix.shape != (8, 8):
        raise ValueError("The creator triangular matrix must have shape (8,8).")
    minor = matrix[KEEP_SEVEN[None, :, :, None], KEEP_SEVEN[:, None, None, :]]
    return (-1) ** (INDEX_EIGHT[:, None] + INDEX_EIGHT[None, :]) * np.linalg.det(minor)


class HighGradeNormPoint:
    """Exact complete high-grade fermion norm components at a fixed X.

    QR supplies an eight-frame Q even if the creator columns are dependent.
    The formulas depend only on an eight-dimensional space containing them;
    they therefore need no rank threshold, discarded point, or inverse.
    """

    def __init__(self, point, adjoint_charge):
        if point.count != 8:
            raise ValueError("Exactly eight positive charges are required.")
        self.point = point
        self.adjoint = adjoint_charge
        self.basis, self.triangular = np.linalg.qr(point.u.T, mode="reduced")
        self.determinant = np.linalg.det(self.triangular)
        self.prefactor_squared = abs(point.prefactor) ** 2

    @cached_property
    def grade_six_component(self):
        """Unscaled coefficients in Lambda6(S) and Lambda5(S) tensor S-perp."""
        point = self.point
        projected_w = np.einsum("ra,psr->psa", self.basis.conj(), point.replacement)
        outside_w = point.replacement - projected_w @ self.basis.T
        base = self.triangular[:, point.keep].transpose(1, 0, 2)
        vector = np.repeat(base[:, None], 7, axis=1)
        coefficient = np.repeat(point.sign[:, None], 7, axis=1).astype(complex)
        coefficient[:, 0] *= point.scalar
        for slot in range(6):
            vector[:, slot + 1, :, slot] = projected_w[:, slot]
        six_minor = np.take(vector.reshape(-1, 8, 6), SIX_SUBSET, axis=1)
        internal = coefficient.ravel() @ np.linalg.det(six_minor)

        remaining = base[:, :, FIVE_COLUMN].transpose(0, 2, 1, 3)
        five_minor = np.take(remaining, FIVE_SUBSET, axis=2)
        outside_coefficient = (np.linalg.det(five_minor)
                               * point.sign[:, None, None]
                               * (-1) ** (5 - np.arange(6))[None, :, None])
        outside = (outside_coefficient.reshape(-1, 56).T
                   @ outside_w.reshape(-1, 64))
        return internal, outside

    @cached_property
    def grade_nine_component(self):
        """Unscaled coefficients Omega8 wedge v and (-1)^a Omega7_a wedge beta_a.

        beta[a,r,s] is an antisymmetric matrix of two-form coefficients;
        its squared norm is half its squared Frobenius norm.  Forming
        det(R)*B through adj(R) avoids dividing by small singular values.
        """
        basis = self.basis
        derivative = self.adjoint.derivative_creation
        projected_d = derivative @ basis.conj()
        outside_d = derivative - projected_d @ basis.T
        weighted_b = np.einsum("imr,ia->mar", self.point.ju,
                               adjugate_eight(self.triangular), optimize=True)
        projected_b = np.einsum("ra,mbr->mba", basis.conj(), weighted_b)
        outside_b = weighted_b - projected_b @ basis.T
        u_adjoint, _ = self.adjoint.symbol(self.point.x)
        outside_u = u_adjoint - basis @ (basis.conj().T @ u_adjoint)
        vector = (self.determinant * outside_u
                  - np.einsum("ma,mar->r", projected_d, outside_b)
                  + np.einsum("maa,mr->r", projected_b, outside_d))
        beta = np.einsum("mr,mas->ars", outside_d, outside_b, optimize=True)
        beta = beta - beta.transpose(0, 2, 1)
        return vector, beta

    def norm_six(self):
        """Complete grade-six squared norm, with the input prefactor included."""
        internal, outside = self.grade_six_component
        return float(self.prefactor_squared * (np.vdot(internal, internal).real
                                               + np.vdot(outside, outside).real))

    def norm_eight(self):
        """Complete grade-eight squared norm, with the input prefactor included."""
        return float(self.prefactor_squared * abs(self.determinant) ** 2)

    def adjoint_norm_nine(self):
        """Complete adjoint grade-nine squared norm; no energy factor 1/2."""
        vector, beta = self.grade_nine_component
        return float(self.prefactor_squared * (np.vdot(vector, vector).real
                                               + 0.5 * np.vdot(beta, beta).real))

    def amplitude_six(self, frame):
        """Reconstruct a grade-six Slater amplitude for bounded verification."""
        if frame.shape != (64, 6):
            raise ValueError("A grade-six frame must have shape (64,6).")
        internal, outside = self.grade_six_component
        projection = frame.conj().T @ self.basis
        internal_minor = projection[:, SIX_SUBSET].transpose(1, 0, 2)
        outside_matrix = np.concatenate((projection[:, FIVE_SUBSET].transpose(1, 0, 2),
                                         (outside @ frame.conj())[:, :, None]), axis=2)
        return self.point.prefactor * (internal @ np.linalg.det(internal_minor)
                                       + np.linalg.det(outside_matrix).sum())

    def adjoint_amplitude_nine(self, frame):
        """Reconstruct a grade-nine Slater amplitude for bounded verification."""
        if frame.shape != (64, 9):
            raise ValueError("A grade-nine frame must have shape (64,9).")
        vector, beta = self.grade_nine_component
        projector = frame.conj().T
        projection = projector @ self.basis
        value = np.linalg.det(np.column_stack((projection, projector @ vector)))
        projected_beta = np.einsum("ir,ars,js->aij", projector, beta, projector, optimize=True)
        seven_column = projection[:, KEEP_SEVEN].transpose(1, 0, 2)
        minor = np.take(seven_column, NINE_MINOR_ROW, axis=1)
        row, column = NINE_ROW_PAIR.T
        coefficient = (projected_beta[:, row, column]
                       * (-1) ** np.arange(8)[:, None]
                       * (-1) ** (row + column + 1)[None, :])
        value += np.sum(coefficient * np.linalg.det(minor))
        return self.point.prefactor * value


def check(seed=690810):
    """Compare reconstructed amplitudes to the original exact scalar routines."""
    rng = np.random.default_rng(seed)
    coupling = 3 ** -1.5
    x = rng.normal(size=(9, 8)) / np.sqrt(2)
    charges = positive_charges(coupling)
    adjoint = ChargeData(adjoint_parameter(charges[-1].parameter), coupling)
    point = PositiveWordPoint(charges, x, prefactor=1 / 16)
    error = {"grade_six_amplitude_relative": 0.0,
             "grade_nine_amplitude_relative": 0.0,
             "basis_orthogonality": 0.0, "outside_orthogonality_relative": 0.0,
             "adjugate_identity_relative": 0.0}
    case = []
    for rank in (8, 7):
        test_point = point
        if rank == 7:
            # A synthetic singular first jet is sufficient to exercise the
            # algebraic formulas at det(U)=0 without changing the sampling law.
            test_point = copy.copy(point)
            test_point.u = point.u.copy()
            test_point.u[-1] = point.u[0] + point.u[1]
        evaluator = HighGradeNormPoint(test_point, adjoint)
        six, outside = evaluator.grade_six_component
        vector, beta = evaluator.grade_nine_component
        q = evaluator.basis
        error["basis_orthogonality"] = max(error["basis_orthogonality"],
                                           float(np.max(np.abs(q.conj().T @ q - np.eye(8)))))
        outside_error = max(np.max(np.abs(outside @ q.conj())) / max(1, np.linalg.norm(outside)),
                            np.max(np.abs(q.conj().T @ vector)) / max(1, np.linalg.norm(vector)),
                            np.max(np.abs(np.einsum("ra,brs->bas", q.conj(), beta)))
                            / max(1, np.linalg.norm(beta)))
        error["outside_orthogonality_relative"] = max(error["outside_orthogonality_relative"],
                                                       float(outside_error))
        triangular = evaluator.triangular
        adjugate = adjugate_eight(triangular)
        residual = triangular @ adjugate - evaluator.determinant * np.eye(8)
        scale = max(1, np.linalg.norm(triangular) * np.linalg.norm(adjugate))
        error["adjugate_identity_relative"] = max(error["adjugate_identity_relative"],
                                                  float(np.linalg.norm(residual) / scale))
        for _ in range(3):
            frame_six = haar_frame(rng, 6)
            reference_six = test_point.one_annihilator_amplitude(frame_six)
            frame_nine = haar_frame(rng, 9)
            reference_nine = test_point.adjoint_top_amplitude(adjoint, frame_nine)
            error["grade_six_amplitude_relative"] = max(error["grade_six_amplitude_relative"],
                float(abs(evaluator.amplitude_six(frame_six) - reference_six) / max(1, abs(reference_six))))
            error["grade_nine_amplitude_relative"] = max(error["grade_nine_amplitude_relative"],
                float(abs(evaluator.adjoint_amplitude_nine(frame_nine) - reference_nine) / max(1, abs(reference_nine))))
        case.append({"creator_rank": rank, "norm_six": evaluator.norm_six(),
                     "norm_eight": evaluator.norm_eight(),
                     "adjoint_norm_nine": evaluator.adjoint_norm_nine()})
    assert max(error.values()) < 1e-10, error
    return {"kind": "exact_high_grade_norm_amplitude_reconstruction_check",
            "seed": seed, "coupling": coupling, "maximum_error": error, "case": case}


def benchmark(samples=10, seed=690811):
    if samples < 1:
        raise ValueError("The sample count must be positive.")
    rng = np.random.default_rng(seed)
    coupling = 3 ** -1.5
    charges = positive_charges(coupling)
    adjoint = ChargeData(adjoint_parameter(charges[-1].parameter), coupling)
    point = [PositiveWordPoint(charges, rng.normal(size=(9, 8)) / np.sqrt(2), prefactor=1 / 16)
             for _ in range(samples)]
    start = time.perf_counter()
    value = []
    for item in point:
        evaluator = HighGradeNormPoint(item, adjoint)
        value.append([evaluator.norm_six(), evaluator.norm_eight(), evaluator.adjoint_norm_nine()])
    elapsed = time.perf_counter() - start
    import resource
    import sys
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    rss_bytes = rss if sys.platform == "darwin" else rss * 1024
    return {"kind": "exact_high_grade_fermion_norm_benchmark", "seed": seed,
            "coupling": coupling, "width": 3.0, "bosonic_points": samples,
            "elapsed_seconds": elapsed, "seconds_per_three_norms": elapsed / samples,
            "first_norm_six_eight_adjoint_nine": value[0],
            "finite_count": int(np.isfinite(value).sum()),
            "process_peak_rss_bytes": int(rss_bytes),
            "warning": "Exact high-grade fermion norms only; no bosonic integration or complete energy."}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=10)
    parser.add_argument("--output")
    args = parser.parse_args()
    record = [check(), benchmark(args.samples)]
    text = json.dumps(record, indent=2)
    print(text)
    if args.output:
        Path(args.output).write_text(text + "\n")


if __name__ == "__main__":
    main()
