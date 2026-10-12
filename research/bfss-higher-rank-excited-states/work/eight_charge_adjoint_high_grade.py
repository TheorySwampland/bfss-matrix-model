"""Complete finite-coupling grade seven of a top-adjoint ninth charge.

This evaluates the creator part on the complete grade-six component and the
annihilator part on grade eight.  The adjoint must have identically vanishing
annihilator derivative, as do the adjoints of the two positive top charges.
The common Gaussian is removed, with the prefactor inherited from the word.
No amplitude squared, integrated norm, or complete energy is evaluated here.

Run from the research unit:
uv run --no-project --with numpy --with scipy --with sympy python
    work/eight_charge_adjoint_high_grade.py --samples 10 --output <result.json>
"""

import argparse
import itertools
import json
import os
import time
from pathlib import Path

for _thread_variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_thread_variable, "1")

import numpy as np

from eight_charge_common import ChargeData, adjoint_parameter, haar_frame, positive_charges
from eight_charge_high_grade import PositiveWordPoint


class AdjointOneAnnPoint:
    """Exact degree n-1 of q_adjoint applied to a positive n-charge word.

    The one-annihilator component of the input is represented by
    n*(n-1)*(n-1)/2 decomposable terms.  Its analytic first jets use only
    the charge symbols, Jacobians and constant Hessians.  The derivative
    creator is contracted with two-column cofactors after Slater projection;
    it is never expanded into a sum of 72 derivative words.
    """

    def __init__(self, point, adjoint_charge):
        if point.count < 2:
            raise ValueError("At least two positive charges are required.")
        if np.any(adjoint_charge.derivative_annihilation != 0):
            raise ValueError("The adjoint charge must have zero annihilator derivative.")
        self.point = point
        self.adjoint = adjoint_charge
        self.degree = point.count - 1
        self.input_degree = point.count - 2
        self.u_adjoint, self.v_adjoint = adjoint_charge.symbol(point.x)
        k = self.input_degree
        pair_count = len(point.pair)
        self.term_count = pair_count * (k + 1)
        self.scalar_jacobian = np.empty((pair_count, 72), complex)
        self.replacement_jacobian = np.empty((pair_count, k, 72, 64), complex)
        hessian = [charge.symbol_hessian() for charge in point.charges]
        for p, (j, l) in enumerate(point.pair):
            hu_l = hessian[l][0]
            hv_j = hessian[j][1]
            self.scalar_jacobian[p] = (
                point.jv[j] @ point.u[l]
                + point.ju[l] @ point.v[j]
                + np.einsum("nr,mnr->m", point.da[j], hu_l)
            )
            # A first index m is the external derivative of the whole term;
            # n is the derivative already present in its replacement vector.
            left_jacobian = (np.einsum("nmr,r->mn", hv_j, point.u[l])
                             + point.ju[l] @ point.jv[j].T)
            right_direction = point.da[j] @ point.u[l]
            right_jacobian = point.ju[l] @ point.da[j].T
            for column, t in enumerate(point.keep[p]):
                if t < j:
                    value = left_jacobian @ point.dc[t]
                else:
                    value = (np.einsum("nmr,n->mr", hessian[t][0], right_direction)
                             + right_jacobian @ point.ju[t])
                self.replacement_jacobian[p, column] = value

        self.coefficient = np.repeat(point.sign[:, None], k + 1, axis=1).astype(complex)
        self.coefficient[:, 0] *= point.scalar
        self.coefficient = self.coefficient.reshape(self.term_count)
        self.coefficient_jacobian = np.zeros((pair_count, k + 1, 72), complex)
        self.coefficient_jacobian[:, 0] = point.sign[:, None] * self.scalar_jacobian
        self.coefficient_jacobian = self.coefficient_jacobian.reshape(self.term_count, 72)
        self.row_pair = np.array(list(itertools.combinations(range(self.degree), 2)), int)
        self.minor_row = np.array([
            [row for row in range(self.degree) if row not in (a, b)]
            for a, b in self.row_pair
        ], int)
        self.minor_column = np.array([
            [column for column in range(k) if column != slot] for slot in range(k)
        ], int)

    def _projected_term(self, frame):
        """Return the projected six-vectors and their analytic first jets."""
        if frame.shape != (64, self.degree):
            raise ValueError("The frame degree must be charge count minus one.")
        point = self.point
        k = self.input_degree
        projection = frame.conj().T
        projected_u = projection @ point.u.T
        projected_ju = np.einsum("ar,imr->ima", projection, point.ju)
        projected_w = np.einsum("ar,psr->psa", projection, point.replacement)
        projected_jw = np.einsum("ar,psmr->psma", projection, self.replacement_jacobian)
        base = projected_u[:, point.keep].transpose(1, 0, 2)
        vector = np.repeat(base[:, None], k + 1, axis=1)
        jet = np.repeat(projected_ju[point.keep][:, None], k + 1, axis=1)
        for slot in range(k):
            vector[:, slot + 1, :, slot] = projected_w[:, slot]
            jet[:, slot + 1, slot] = projected_jw[:, slot]
        return (projection, projected_u,
                vector.reshape(self.term_count, self.degree, k),
                jet.reshape(self.term_count, k, 72, self.degree))

    def _creation_without_vector_derivative(self, projection, vector):
        projected_d = projection @ self.adjoint.derivative_creation.T
        first_column = (self.coefficient[:, None] * (projection @ self.u_adjoint)[None]
                        + self.coefficient_jacobian @ projected_d.T)
        matrix = np.concatenate((first_column[:, :, None], vector), axis=2)
        return np.linalg.det(matrix).sum(), projected_d

    def _annihilation(self, projected_u):
        point = self.point
        keep = np.array([[t for t in range(point.count) if t != l]
                         for l in range(point.count)])
        determinant = np.linalg.det(projected_u[:, keep].transpose(1, 0, 2))
        coefficient = (point.u @ self.v_adjoint) * (-1) ** np.arange(point.count)
        return coefficient @ determinant

    def amplitude(self, frame):
        """Scalar Slater overlap of the complete degree n-1 output."""
        projection, projected_u, vector, jet = self._projected_term(frame)
        value, projected_d = self._creation_without_vector_derivative(projection, vector)
        k = self.input_degree
        if k:
            # K[t,s,a,b] = sum_mu projected(D_mu)[a] projected(d_mu v_s)[b].
            # These are bilinear differential coefficients, without conjugation.
            kernel = np.einsum("am,tsmb->tsab", projected_d, jet, optimize=True)
            remaining = vector[:, :, self.minor_column].transpose(0, 2, 1, 3)
            minor = np.take(remaining, self.minor_row, axis=2)
            cofactor = np.linalg.det(minor)
            a, b = self.row_pair.T
            signed_kernel = ((kernel[:, :, a, b] - kernel[:, :, b, a])
                             * (-1) ** (a + b + 1)[None, None]
                             * (-1) ** np.arange(k)[None, :, None])
            value += np.einsum("t,tsr,tsr->", self.coefficient, cofactor, signed_kernel)
        value += self._annihilation(projected_u)
        return self.point.prefactor * value

    def direct_derivative_reference(self, frame):
        """Bounded verification by direct derivative determinants, not production."""
        projection, projected_u, vector, jet = self._projected_term(frame)
        value, projected_d = self._creation_without_vector_derivative(projection, vector)
        active = np.flatnonzero(np.any(self.adjoint.derivative_creation != 0, axis=1))
        base = np.concatenate((np.zeros((self.term_count, self.degree, 1)), vector), axis=2)
        for slot in range(self.input_degree):
            matrices = np.repeat(base[:, None], len(active), axis=1)
            matrices[:, :, :, 0] = projected_d[:, active].T[None]
            matrices[:, :, :, slot + 1] = jet[:, slot, active]
            value += self.coefficient @ np.linalg.det(matrices).sum(axis=1)
        value += self._annihilation(projected_u)
        return self.point.prefactor * value


def check(seed=690808):
    """Check all analytic first jets and one full grade-seven cofactor sum."""
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(9, 8)) / np.sqrt(2)
    direction = rng.normal(size=(9, 8))
    direction /= np.linalg.norm(direction)
    coupling = 3 ** -1.5
    charges = positive_charges(coupling)
    point = PositiveWordPoint(charges, x, prefactor=1 / 16)
    adjoint = ChargeData(adjoint_parameter(charges[-1].parameter), coupling)
    evaluator = AdjointOneAnnPoint(point, adjoint)
    step = 1e-5
    plus = PositiveWordPoint(charges, x + step * direction)
    minus = PositiveWordPoint(charges, x - step * direction)
    scalar_finite = (plus.scalar - minus.scalar) / (2 * step)
    scalar_exact = evaluator.scalar_jacobian @ direction.ravel()
    replacement_finite = (plus.replacement - minus.replacement) / (2 * step)
    replacement_exact = np.einsum("m,psmr->psr", direction.ravel(), evaluator.replacement_jacobian)
    frame = haar_frame(rng, 7)
    amplitude = evaluator.amplitude(frame)
    reference = evaluator.direct_derivative_reference(frame)
    error = {
        "scalar_directional_jacobian": float(np.max(np.abs(scalar_finite - scalar_exact))),
        "replacement_directional_jacobian": float(np.max(np.abs(replacement_finite - replacement_exact))),
        "cofactor_against_direct_determinant_relative": float(abs(amplitude - reference) / max(1, abs(reference))),
        "adjoint_annihilator_derivative": float(np.max(np.abs(adjoint.derivative_annihilation))),
    }
    assert max(error.values()) < 1e-8, error
    return {"kind": "complete_grade_seven_analytic_jet_and_cofactor_check",
            "seed": seed, "coupling": coupling, "maximum_error": error,
            "amplitude": [float(amplitude.real), float(amplitude.imag)],
            "decomposable_grade_six_term_count": evaluator.term_count,
            "cofactor_determinants_per_amplitude": evaluator.term_count * 6 * 21}


def benchmark(samples=10, seed=690809):
    if samples < 1:
        raise ValueError("The sample count must be positive.")
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(9, 8)) / np.sqrt(2)
    coupling = 3 ** -1.5
    charges = positive_charges(coupling)
    start = time.perf_counter()
    point = PositiveWordPoint(charges, x, prefactor=1 / 16)
    adjoint = ChargeData(adjoint_parameter(charges[-1].parameter), coupling)
    evaluator = AdjointOneAnnPoint(point, adjoint)
    setup = time.perf_counter() - start
    frames = [haar_frame(rng, 7) for _ in range(samples)]
    start = time.perf_counter()
    amplitude = np.array([evaluator.amplitude(frame) for frame in frames])
    elapsed = time.perf_counter() - start
    import resource
    import sys
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    rss_bytes = rss if sys.platform == "darwin" else rss * 1024
    return {"kind": "complete_finite_coupling_adjoint_grade_seven_benchmark",
            "seed": seed, "coupling": coupling, "width": 3.0,
            "samples": samples, "setup_seconds": setup, "elapsed_seconds": elapsed,
            "seconds_per_amplitude": elapsed / samples,
            "finite_count": int(np.isfinite(amplitude).sum()),
            "first_amplitude": [float(amplitude[0].real), float(amplitude[0].imag)],
            "process_peak_rss_bytes": int(rss_bytes),
            "warning": "Complete grade7 only; no full norm, energy, integration, or binding claim."}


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
