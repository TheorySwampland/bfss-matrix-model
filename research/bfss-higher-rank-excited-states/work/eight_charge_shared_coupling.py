"""Reuse exact quadratic charge jets across couplings at one bosonic point.

The charge symbols and first jets are affine in g.  The one-annihilator
scalar/replacement coefficients and their first jets have degree at most two.
Three deterministic evaluations at g=-1,0,+1 recover only these small-degree
input polynomials.  Complete scalar amplitudes are still evaluated directly
at every requested coupling: no amplitude interpolation or inner Monte Carlo
is performed.  The same outer Slater frames may be reused across widths.

Run from the research unit:
uv run --no-project --with numpy --with scipy --with sympy python
    work/eight_charge_shared_coupling.py --frames 2 --output <result.json>
"""

import argparse
import copy
import json
import os
import time
from functools import lru_cache
from pathlib import Path

for _thread_variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_thread_variable, "1")

import numpy as np

from eight_charge_common import ChargeData, adjoint_parameter, haar_frame, positive_charges
from eight_charge_high_grade import PositiveWordPoint
from eight_charge_adjoint_high_grade import AdjointOneAnnPoint
from eight_charge_high_grade_norm import HighGradeNormPoint


@lru_cache(maxsize=3)
def _coefficient_model(coupling):
    charges = positive_charges(coupling)
    adjoint = ChargeData(adjoint_parameter(charges[-1].parameter), coupling)
    return charges, adjoint


def _quadratic_coefficient(minus, zero, plus):
    """Exact degree-two coefficient extraction, subject to floating-point roundoff."""
    return np.array([zero, (plus - minus) / 2, (plus + minus) / 2 - zero])


def _evaluate_quadratic(coefficient, coupling):
    return coefficient[0] + coupling * (coefficient[1] + coupling * coefficient[2])


class SharedCouplingPoint:
    """Build complete high-grade evaluators for many g at fixed dimensionless X.

    ``at_coupling(g)`` returns ``(word, adjoint_grade_seven)``.  The latter's
    ``adjoint`` attribute is the ordinary ChargeData object accepted by
    HighGradeNormPoint.  Returned points are independent shallow containers
    around newly evaluated arrays; none mutates a previous width's arrays.
    """

    _word_field = ("u", "v", "ju", "jv", "scalar", "replacement")
    _adjoint_field = ("scalar_jacobian", "replacement_jacobian", "u_adjoint", "v_adjoint")

    def __init__(self, x, prefactor=1 / 16):
        source = []
        for coupling in (-1.0, 0.0, 1.0):
            charges, adjoint = _coefficient_model(coupling)
            point = PositiveWordPoint(charges, x, prefactor=prefactor)
            source.append((point, AdjointOneAnnPoint(point, adjoint)))
        self.word_template, self.adjoint_template = source[1]
        self.word_coefficient = {
            name: _quadratic_coefficient(*(getattr(item[0], name) for item in source))
            for name in self._word_field
        }
        self.adjoint_coefficient = {
            name: _quadratic_coefficient(*(getattr(item[1], name) for item in source))
            for name in self._adjoint_field
        }

    def at_coupling(self, coupling):
        coupling = float(coupling)
        point = copy.copy(self.word_template)
        point.charges = [ChargeData(charge.parameter, coupling)
                         for charge in self.word_template.charges]
        for name, coefficient in self.word_coefficient.items():
            setattr(point, name, _evaluate_quadratic(coefficient, coupling))
        evaluator = copy.copy(self.adjoint_template)
        evaluator.point = point
        evaluator.adjoint = ChargeData(self.adjoint_template.adjoint.parameter, coupling)
        for name, coefficient in self.adjoint_coefficient.items():
            setattr(evaluator, name, _evaluate_quadratic(coefficient, coupling))
        k = evaluator.input_degree
        evaluator.coefficient = np.repeat(point.sign[:, None], k + 1, axis=1).astype(complex)
        evaluator.coefficient[:, 0] *= point.scalar
        evaluator.coefficient = evaluator.coefficient.reshape(evaluator.term_count)
        evaluator.coefficient_jacobian = np.zeros((len(point.pair), k + 1, 72), complex)
        evaluator.coefficient_jacobian[:, 0] = point.sign[:, None] * evaluator.scalar_jacobian
        evaluator.coefficient_jacobian = evaluator.coefficient_jacobian.reshape(evaluator.term_count, 72)
        return point, evaluator

    def evaluate(self, couplings, frames):
        """Return exact norms and deterministic G7 amplitudes at each coupling.

        Norm column order is F6, F8, G9.  No energy factor 1/2, Gaussian
        importance weight, exterior dimension factor, or width factor is
        applied.  Those remain the outer integration driver's responsibility.
        """
        norm, amplitude = [], []
        for coupling in couplings:
            point, adjoint = self.at_coupling(coupling)
            exact = HighGradeNormPoint(point, adjoint.adjoint)
            norm.append([exact.norm_six(), exact.norm_eight(), exact.adjoint_norm_nine()])
            amplitude.append([adjoint.amplitude(frame) for frame in frames])
        return np.asarray(norm), np.asarray(amplitude)


def check_and_benchmark(frame_count=2, seed=691111):
    if frame_count < 1:
        raise ValueError("At least one Slater frame is required.")
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(9, 8)) / np.sqrt(2)
    frames = [haar_frame(rng, 7) for _ in range(frame_count)]
    widths = np.array([2.5, 3.0, 3.5, 4.0, 4.5])
    couplings = widths ** -1.5
    # Separate the one-time charge Hessian cache from per-X timings, as in a
    # production process that keeps its charge models between bosonic points.
    start = time.perf_counter()
    for coupling in (-1.0, 0.0, 1.0):
        charges, _ = _coefficient_model(coupling)
        for charge in charges:
            charge.symbol_hessian()
    cache_setup = time.perf_counter() - start
    start = time.perf_counter()
    shared = SharedCouplingPoint(x)
    shared_setup = time.perf_counter() - start
    start = time.perf_counter()
    norm, amplitude = shared.evaluate(couplings, frames)
    shared_evaluation = time.perf_counter() - start

    direct_norm, direct_amplitude = [], []
    direct_setup = direct_evaluation = 0.0
    for coupling in couplings:
        charges = positive_charges(coupling)
        adjoint = ChargeData(adjoint_parameter(charges[-1].parameter), coupling)
        for charge in charges:
            charge.symbol_hessian()
        start = time.perf_counter()
        point = PositiveWordPoint(charges, x, prefactor=1 / 16)
        evaluator = AdjointOneAnnPoint(point, adjoint)
        direct_setup += time.perf_counter() - start
        start = time.perf_counter()
        exact = HighGradeNormPoint(point, adjoint)
        direct_norm.append([exact.norm_six(), exact.norm_eight(), exact.adjoint_norm_nine()])
        direct_amplitude.append([evaluator.amplitude(frame) for frame in frames])
        direct_evaluation += time.perf_counter() - start
    direct_norm = np.asarray(direct_norm)
    direct_amplitude = np.asarray(direct_amplitude)
    error = {
        "norm_relative": float(np.max(np.abs(norm - direct_norm) / np.maximum(1, np.abs(direct_norm)))),
        "amplitude_relative": float(np.max(np.abs(amplitude - direct_amplitude)
                                            / np.maximum(1, np.abs(direct_amplitude)))),
    }
    assert max(error.values()) < 1e-10, error
    import resource
    import sys
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    rss_bytes = rss if sys.platform == "darwin" else rss * 1024
    shared_total = shared_setup + shared_evaluation
    direct_total = direct_setup + direct_evaluation
    return {"kind": "bounded_shared_quadratic_jet_width_comparison", "seed": seed,
            "widths": widths.tolist(), "frames_per_width": frame_count,
            "maximum_error": error, "source_hessian_cache_setup_seconds": cache_setup,
            "shared_setup_seconds": shared_setup, "shared_evaluation_seconds": shared_evaluation,
            "shared_total_seconds": shared_total, "direct_setup_seconds": direct_setup,
            "direct_evaluation_seconds": direct_evaluation, "direct_total_seconds": direct_total,
            "speedup": direct_total / shared_total, "process_peak_rss_bytes": int(rss_bytes),
            "first_norm_six_eight_adjoint_nine": norm[0].tolist(),
            "first_amplitude": [float(amplitude[0, 0].real), float(amplitude[0, 0].imag)],
            "warning": "Only exact norms F6/F8/G9 and deterministic G7 scalar amplitudes; no complete energy or integrated width curve."}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--frames", type=int, default=2)
    parser.add_argument("--output")
    args = parser.parse_args()
    record = check_and_benchmark(args.frames)
    text = json.dumps(record, indent=2)
    print(text)
    if args.output:
        Path(args.output).write_text(text + "\n")


if __name__ == "__main__":
    main()
