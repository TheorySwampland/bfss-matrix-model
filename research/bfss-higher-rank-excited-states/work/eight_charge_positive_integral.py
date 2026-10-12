"""Positive complete-norm/energy integration using deterministic amplitudes.

This driver samples only bosonic directions/radii and outer Haar Slater
frames.  Its inner amplitudes are deterministic.  A radial Gamma mixture
importance distribution reduces high polynomial-degree fluctuations while
retaining a positive, bounded density weight.  Low exterior grades use the
complete forest engine; high grades use their faster determinant formulas.

The default is a small allocation pilot, not a certified Rayleigh bound.
All completed amplitude records are flushed to JSONL as they arrive.
"""

import os

for _thread_variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_thread_variable] = "1"

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from functools import lru_cache
import json
import math
from pathlib import Path
import time

import numpy as np
from scipy.special import gammaln, logsumexp

from eight_charge_common import ChargeData, adjoint_parameter, haar_frame, positive_charges
from eight_charge_high_grade import PositiveWordPoint
from eight_charge_adjoint_high_grade import AdjointOneAnnPoint
from eight_charge_forest import ForestChargeEvaluator


RADIAL_SHIFT = np.array([0, 8, 16])
RADIAL_PROBABILITY = np.array([0.1, 0.3, 0.6])
NORMAL_GRADE = (0, 2, 4, 6, 8)
ENERGY_GRADE = (1, 3, 5, 7, 9)


def sample_point(seed):
    rng = np.random.default_rng(seed)
    direction = rng.normal(size=(9, 8))
    direction /= np.linalg.norm(direction)
    component = rng.choice(len(RADIAL_SHIFT), p=RADIAL_PROBABILITY)
    t = rng.gamma(36 + RADIAL_SHIFT[component])
    log_density_ratio = logsumexp(
        np.log(RADIAL_PROBABILITY) + RADIAL_SHIFT * np.log(t)
        + gammaln(36) - gammaln(36 + RADIAL_SHIFT)
    )
    weight = np.exp(-log_density_ratio)
    return direction * np.sqrt(t), haar_frame(rng, 9), {
        "radius_squared": float(t), "radial_shift": int(RADIAL_SHIFT[component]),
        "importance_weight": float(weight),
    }


@lru_cache(maxsize=2)
def _model(omega):
    coupling = omega ** -1.5
    charges = positive_charges(coupling)
    adjoint = ChargeData(adjoint_parameter(charges[-1].parameter), coupling)
    return charges, adjoint, ForestChargeEvaluator.positive(coupling), ForestChargeEvaluator.positive(coupling, adjoint=7)


@lru_cache(maxsize=2)
def _high_point(omega, seed):
    x, _, _ = sample_point(seed)
    charges, adjoint, _, _ = _model(omega)
    point = PositiveWordPoint(charges, x, prefactor=1 / 16)
    return point, adjoint


def evaluate_job(job):
    omega, point_index, seed, kind, degree = job
    x, flag, radial = sample_point(seed)
    frame = flag[:, :degree]
    charges, adjoint, norm_forest, energy_forest = _model(omega)
    start = time.perf_counter()
    statistics = {}
    if kind == "norm" and degree in (6, 8):
        point, _ = _high_point(omega, seed)
        amplitude = point.top_amplitude(frame) if degree == 8 else point.one_annihilator_amplitude(frame)
        engine = "determinant"
    elif kind == "energy" and degree in (7, 9):
        point, _ = _high_point(omega, seed)
        amplitude = (point.adjoint_top_amplitude(adjoint, frame) if degree == 9
                     else AdjointOneAnnPoint(point, adjoint).amplitude(frame))
        engine = "determinant_cofactor"
    else:
        model = norm_forest if kind == "norm" else energy_forest
        amplitude, statistics = model.amplitude(x, frame, max_seconds=180, return_statistics=True)
        engine = "complete_forest"
    elapsed = time.perf_counter() - start
    scale = math.comb(64, degree) * (0.5 if kind == "energy" else 1.0)
    observable = scale * abs(amplitude) ** 2 * radial["importance_weight"]
    return {"record": "amplitude", "point": point_index, "seed": seed,
            "omega": omega, "coupling": omega ** -1.5, "kind": kind, "degree": degree,
            **radial, "amplitude": [float(amplitude.real), float(amplitude.imag)],
            "weighted_observable": float(observable), "elapsed_seconds": elapsed,
            "engine": engine, "statistics": statistics}


def summarize(records, omega):
    point_index = sorted(set(record["point"] for record in records))
    norm = []
    numerator = []
    contribution = []
    for kind, degrees in (("norm", NORMAL_GRADE), ("energy", ENERGY_GRADE)):
        for degree in degrees:
            entries = [r for r in records if r["kind"] == kind and r["degree"] == degree]
            values = np.array([r["weighted_observable"] for r in entries])
            contribution.append({"kind": kind, "degree": degree, "samples": len(values),
                                 "mean": float(values.mean()),
                                 "standard_error": float(values.std(ddof=1) / np.sqrt(len(values))) if len(values) > 1 else None,
                                 "mean_seconds": float(np.mean([r["elapsed_seconds"] for r in entries]))})
    for point in point_index:
        entries = [r for r in records if r["point"] == point]
        if len(entries) != 10:
            raise ValueError("A complete point requires all ten exterior-grade records.")
        norm.append(sum(r["weighted_observable"] for r in entries if r["kind"] == "norm"))
        numerator.append(sum(r["weighted_observable"] for r in entries if r["kind"] == "energy"))
    norm, numerator = np.array(norm), np.array(numerator)
    ratio = omega * numerator.mean() / norm.mean()
    residual = omega * numerator - ratio * norm
    standard_error = float(residual.std(ddof=1) / np.sqrt(len(norm)) / norm.mean()) if len(norm) > 1 else None
    return {"record": "summary", "omega": omega, "points": len(norm),
            "norm_mean": float(norm.mean()), "scaled_energy_numerator_mean": float(numerator.mean()),
            "physical_ratio": float(ratio), "delta_method_standard_error": standard_error,
            "contribution": contribution,
            "warning": "Allocation pilot only. A small sample ratio and its delta-method error do not certify the Rayleigh quotient or binding."}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=4)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--omega", type=float, default=3.0)
    parser.add_argument("--seed", type=int, default=690810)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    output = Path(args.output)
    metadata = {"record": "metadata", "samples": args.samples, "workers": args.workers,
                "omega": args.omega, "seed": args.seed,
                "radial_shift": RADIAL_SHIFT.tolist(), "radial_probability": RADIAL_PROBABILITY.tolist(),
                "inner_amplitude": "deterministic complete finite coupling",
                "fermion_sampling": "one common Haar 64x9 flag per bosonic point"}
    jobs = [(args.omega, point, args.seed + point, kind, degree)
            for point in range(args.samples)
            for kind, degrees in (("energy", ENERGY_GRADE), ("norm", NORMAL_GRADE))
            for degree in degrees]
    # Expensive first jobs prevent a long tail when workers finish their queues.
    cost_order = {("energy", 1): 10, ("energy", 3): 9, ("norm", 0): 8,
                  ("norm", 2): 7, ("energy", 5): 6}
    jobs.sort(key=lambda job: cost_order.get((job[3], job[4]), 0), reverse=True)
    start = time.perf_counter()
    records = []
    with output.open("w") as stream:
        stream.write(json.dumps(metadata) + "\n")
        stream.flush()
        with ProcessPoolExecutor(max_workers=args.workers) as executor:
            pending = [executor.submit(evaluate_job, job) for job in jobs]
            for future in as_completed(pending):
                record = future.result()
                records.append(record)
                stream.write(json.dumps(record) + "\n")
                stream.flush()
                print(json.dumps({key: record[key] for key in ("point", "kind", "degree", "weighted_observable", "elapsed_seconds")}), flush=True)
        summary = summarize(records, args.omega)
        summary["wall_seconds"] = time.perf_counter() - start
        stream.write(json.dumps(summary) + "\n")
        print(json.dumps(summary), flush=True)


if __name__ == "__main__":
    main()
