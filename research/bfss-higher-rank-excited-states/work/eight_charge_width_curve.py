"""Common-sample PARTIAL grade curve for choosing a Gaussian width.

Only norm grades 6/8 and energy grades 7/9 are included.  This is not the
complete Rayleigh quotient.  Every scalar amplitude is deterministic;
grade 7 uses positive outer Haar sampling.  Existing width-three samples
can be reused exactly when their seeds and frame counts match.
"""

import os

for _thread_option in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_thread_option] = "1"

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from functools import lru_cache
import json
import math
from pathlib import Path
import time

import numpy as np

from eight_charge_common import ChargeData, adjoint_parameter, haar_frame, positive_charges
from eight_charge_high_grade import PositiveWordPoint
from eight_charge_adjoint_high_grade import AdjointOneAnnPoint
from eight_charge_high_grade_norm import HighGradeNormPoint
from eight_charge_positive_integral import sample_point


@lru_cache(maxsize=None)
def charge_model(omega):
    coupling = omega ** -1.5
    charges = positive_charges(coupling)
    return charges, ChargeData(adjoint_parameter(charges[-1].parameter), coupling)


def evaluate_point(job):
    point_index, seed, widths, frame_count, reuse = job
    start = time.perf_counter()
    x, flag, radial = sample_point(seed)
    frames = [flag[:, :7]]
    rng = np.random.default_rng(seed + 982451653)
    frames.extend(haar_frame(rng, 7) for _ in range(frame_count - 1))
    values = []
    for omega in widths:
        if omega == 3 and reuse is not None:
            if reuse["seed"] != seed or reuse["detail"]["grade7_frames"] != frame_count:
                raise ValueError("The reused point has different sampling parameters.")
            detail = reuse["detail"]
            n6, n8 = detail["grade6_norm_exact"], detail["grade8_norm_exact"]
            e7, e9 = detail["grade7_energy_slater_mean"], detail["grade9_energy_exact"]
            amplitudes = detail["grade7_amplitudes"]
            reused = True
        else:
            charges, adjoint = charge_model(omega)
            point = PositiveWordPoint(charges, x, prefactor=1 / 16)
            exact = HighGradeNormPoint(point, adjoint)
            weight = radial["importance_weight"]
            n6, n8 = exact.norm_six() * weight, exact.norm_eight() * weight
            e9 = exact.adjoint_norm_nine() * weight / 2
            grade_seven = AdjointOneAnnPoint(point, adjoint)
            amplitude = np.array([grade_seven.amplitude(frame) for frame in frames])
            e7 = math.comb(64, 7) * np.mean(np.abs(amplitude) ** 2) * weight / 2
            amplitudes = [[float(a.real), float(a.imag)] for a in amplitude]
            reused = False
        values.append({"omega": omega, "partial_norm": float(n6 + n8),
                       "partial_scaled_numerator": float(e7 + e9),
                       "norm6": float(n6), "norm8": float(n8),
                       "energy7": float(e7), "energy9": float(e9),
                       "grade7_amplitudes": amplitudes, "reused": reused})
    return {"record": "partial_point", "point": point_index, "seed": seed,
            **radial, "value": values, "elapsed_seconds": time.perf_counter() - start}


def summarize(records, widths, bootstrap_seed=691101):
    records = sorted(records, key=lambda r: r["point"])
    norm = np.array([[v["partial_norm"] for v in r["value"]] for r in records])
    numerator = np.array([[v["partial_scaled_numerator"] for v in r["value"]] for r in records])
    width = np.array(widths)
    mean_norm = norm.mean(axis=0)
    ratio = width * numerator.mean(axis=0) / mean_norm
    influence = (width * numerator - ratio * norm) / mean_norm
    count = len(records)
    covariance = np.cov(influence, rowvar=False, ddof=1) / count
    rng = np.random.default_rng(bootstrap_seed)
    index = rng.integers(count, size=(2000, count))
    bootstrap = width * numerator[index].mean(axis=1) / norm[index].mean(axis=1)
    reference = widths.index(3.0) if 3.0 in widths else None
    result = []
    for i, omega in enumerate(widths):
        item = {"omega": omega, "partial_ratio": float(ratio[i]),
                "standard_error": float(np.sqrt(covariance[i, i])),
                "bootstrap_percentile_95": np.quantile(bootstrap[:, i], [0.025, 0.975]).tolist(),
                "partial_norm_mean": float(mean_norm[i]),
                "partial_scaled_numerator_mean": float(numerator[:, i].mean())}
        if reference is not None:
            item["difference_from_partial_width3"] = float(ratio[i] - ratio[reference])
            item["difference_standard_error"] = float(
                (influence[:, i] - influence[:, reference]).std(ddof=1) / np.sqrt(count))
        result.append(item)
    return {"record": "partial_summary", "samples": count, "curve": result,
            "paired_ratio_covariance": covariance.tolist(),
            "warning": "PARTIAL grade curve only. Norm grades 0/2/4 and energy grades 1/3/5 are absent. No complete energy, spectral bound, or family exclusion is asserted."}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=128)
    parser.add_argument("--width", nargs="+", type=float, default=[1, 2, 3, 4, 6])
    parser.add_argument("--frames", type=int, default=4)
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--seed", type=int, default=3691000)
    parser.add_argument("--reuse")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    reuse = {}
    if args.reuse:
        source = [json.loads(line) for line in Path(args.reuse).read_text().splitlines()]
        reuse = {r["seed"]: r for r in source if r["record"] == "block" and r["block"] == 3}
    jobs = [(i, args.seed + i, args.width, args.frames, reuse.get(args.seed + i))
            for i in range(args.samples)]
    records = []
    start = time.perf_counter()
    with Path(args.output).open("w") as stream:
        stream.write(json.dumps({"record": "metadata", "samples": args.samples,
                                 "widths": args.width, "seed": args.seed,
                                 "frames": args.frames, "workers": args.workers,
                                 "reused_source": args.reuse, "partial_only": True}) + "\n")
        stream.flush()
        with ProcessPoolExecutor(max_workers=args.workers) as executor:
            pending = [executor.submit(evaluate_point, job) for job in jobs]
            for future in as_completed(pending):
                record = future.result()
                records.append(record)
                stream.write(json.dumps(record) + "\n")
                stream.flush()
                if len(records) % 16 == 0:
                    print(json.dumps({"completed": len(records), "total": args.samples}), flush=True)
        summary = summarize(records, args.width)
        summary["wall_seconds"] = time.perf_counter() - start
        stream.write(json.dumps(summary) + "\n")
        print(json.dumps(summary), flush=True)


if __name__ == "__main__":
    main()
