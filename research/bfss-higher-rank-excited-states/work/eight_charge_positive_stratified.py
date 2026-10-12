"""Stratified positive full eight-charge energy integration.

Four independent sampling blocks pair norm/energy exterior grades.  The
dominant high norm grades and highest energy grade are integrated exactly
over the fermions.  Other grades use outer Haar Slater sampling with fully
deterministic amplitudes.  Completed blocks are saved immediately.
"""

import os

for _name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_name] = "1"

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
import math
from pathlib import Path
import time

import numpy as np

from eight_charge_common import haar_frame
from eight_charge_positive_integral import (
    RADIAL_SHIFT, RADIAL_PROBABILITY, sample_point, _model, evaluate_job,
)
from eight_charge_high_grade import PositiveWordPoint
from eight_charge_adjoint_high_grade import AdjointOneAnnPoint


def evaluate_block(job):
    omega, block, sample, seed, high_frames = job
    start = time.perf_counter()
    if block < 3:
        degree = 2 * block
        records = [evaluate_job((omega, sample, seed, kind, grade))
                   for kind, grade in (("norm", degree), ("energy", degree + 1))]
        norm, numerator = [record["weighted_observable"] for record in records]
        detail = {"norm_degree": degree, "energy_degree": degree + 1,
                  "amplitude_record": records}
    else:
        from eight_charge_high_grade_norm import HighGradeNormPoint

        x, flag, radial = sample_point(seed)
        charges, adjoint, _, _ = _model(omega)
        point = PositiveWordPoint(charges, x, prefactor=1 / 16)
        exact = HighGradeNormPoint(point, adjoint)
        n6, n8 = exact.norm_six(), exact.norm_eight()
        e9 = 0.5 * exact.adjoint_norm_nine()
        grade_seven = AdjointOneAnnPoint(point, adjoint)
        frames = [flag[:, :7]]
        rng = np.random.default_rng(seed + 982451653)
        frames.extend(haar_frame(rng, 7) for _ in range(high_frames - 1))
        amplitudes = np.array([grade_seven.amplitude(frame) for frame in frames])
        e7 = math.comb(64, 7) * np.mean(np.abs(amplitudes) ** 2) / 2
        weight = radial["importance_weight"]
        norm = (n6 + n8) * weight
        numerator = (e7 + e9) * weight
        detail = {**radial, "grade6_norm_exact": float(n6 * weight),
                  "grade8_norm_exact": float(n8 * weight),
                  "grade7_energy_slater_mean": float(e7 * weight),
                  "grade9_energy_exact": float(e9 * weight),
                  "grade7_frames": high_frames,
                  "grade7_amplitudes": [[float(a.real), float(a.imag)] for a in amplitudes]}
    return {"record": "block", "omega": omega, "block": block, "sample": sample,
            "seed": seed, "norm": float(norm), "energy_numerator": float(numerator),
            "elapsed_seconds": time.perf_counter() - start, "detail": detail}


def summarize(records, omega, bootstrap_seed=690899, bootstrap_count=2000):
    arrays = [np.array([[r["norm"], r["energy_numerator"]] for r in records if r["block"] == block])
              for block in range(4)]
    means = np.array([a.mean(axis=0) for a in arrays])
    norm, numerator = means.sum(axis=0)
    ratio = omega * numerator / norm
    variance = 0.0
    block_statistics = []
    for block, a in enumerate(arrays):
        influence = omega * a[:, 1] - ratio * a[:, 0]
        term = influence.var(ddof=1) / len(a)
        variance += term
        block_statistics.append({"block": block, "samples": len(a),
                                 "norm_mean": float(a[:, 0].mean()),
                                 "energy_numerator_mean": float(a[:, 1].mean()),
                                 "norm_standard_error": float(a[:, 0].std(ddof=1) / np.sqrt(len(a))),
                                 "energy_numerator_standard_error": float(a[:, 1].std(ddof=1) / np.sqrt(len(a))),
                                 "ratio_variance_contribution": float(term / norm**2),
                                 "mean_seconds": float(np.mean([r["elapsed_seconds"] for r in records if r["block"] == block]))})
    rng = np.random.default_rng(bootstrap_seed)
    bootstrap = np.zeros((bootstrap_count, 2))
    for a in arrays:
        index = rng.integers(len(a), size=(bootstrap_count, len(a)))
        bootstrap += a[index].mean(axis=1)
    bootstrap_ratio = omega * bootstrap[:, 1] / bootstrap[:, 0]
    return {"record": "summary", "omega": omega, "norm_mean": float(norm),
            "scaled_energy_numerator_mean": float(numerator), "physical_energy": float(ratio),
            "delta_method_standard_error": float(np.sqrt(variance) / norm),
            "bootstrap_percentile_95": np.quantile(bootstrap_ratio, [0.025, 0.975]).tolist(),
            "block": block_statistics,
            "warning": "Statistical finite-scale evaluation, not a rigorous variational upper bound or a bound-state certificate. Every inner amplitude is deterministic and every sampled grade is included."}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--counts", type=int, nargs=4, default=[8, 16, 128, 512])
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--high-frames", type=int, default=4)
    parser.add_argument("--omega", type=float, default=3.0)
    parser.add_argument("--seed", type=int, default=691000)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    if min(args.counts) < 2 or args.high_frames < 1:
        parser.error("Each block needs at least two samples and at least one high-grade frame.")
    jobs = [(args.omega, block, sample, args.seed + block * 1000000 + sample, args.high_frames)
            for block, count in enumerate(args.counts) for sample in range(count)]
    records = []
    metadata = {"record": "metadata", "counts": args.counts, "workers": args.workers,
                "high_frames": args.high_frames, "omega": args.omega, "seed": args.seed,
                "radial_shift": RADIAL_SHIFT.tolist(), "radial_probability": RADIAL_PROBABILITY.tolist(),
                "block": [[0, 1], [2, 3], [4, 5], [[6, 8], [7, 9]]],
                "pilot_included": False}
    start = time.perf_counter()
    with Path(args.output).open("w") as stream:
        stream.write(json.dumps(metadata) + "\n")
        stream.flush()
        with ProcessPoolExecutor(max_workers=args.workers) as executor:
            pending = [executor.submit(evaluate_block, job) for job in jobs]
            for future in as_completed(pending):
                record = future.result()
                records.append(record)
                stream.write(json.dumps(record) + "\n")
                stream.flush()
                if record["block"] < 2 or len(records) % 32 == 0:
                    print(json.dumps({"completed": len(records), "total": len(jobs),
                                      "block": record["block"], "sample": record["sample"],
                                      "norm": record["norm"], "energy_numerator": record["energy_numerator"],
                                      "elapsed_seconds": record["elapsed_seconds"]}), flush=True)
        summary = summarize(records, args.omega)
        summary["wall_seconds"] = time.perf_counter() - start
        stream.write(json.dumps(summary) + "\n")
        print(json.dumps(summary), flush=True)


if __name__ == "__main__":
    main()
