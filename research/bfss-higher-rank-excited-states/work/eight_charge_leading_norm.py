"""Positive, bounded Monte Carlo anchor for the eight-charge leading norm.

Computes N_02 divided by the norm squared of the scalar unit Gaussian.
A real O(8) color average replaces |W|^2 by det(ZZ*)/7; the radial moment
is integrated exactly. Statistical error is exploratory, not a certificate.
"""

import os
for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[variable] = "1"

import argparse
import importlib.util
import json
import math
from pathlib import Path
import time

import numpy as np


def load_sibling(filename, name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(filename))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


complex_check = load_sibling("eight-charge-complex-check.py", "complex_charge_check")
wick_probe = load_sibling("eight-charge-wick-probe.py", "eight_charge_wick_probe")


class LeadingNorm:
    def __init__(self):
        gamma = complex_check.gamma_matrix()
        weights, frame = complex_check.weight_frame(gamma)
        positive = [i for i, bits in enumerate(weights) if sum(bits[:3]) <= 1]
        middle = [i for i, bits in enumerate(weights) if sum(bits[:3]) == 1]
        self.u = frame[:, positive]
        self.linear = np.einsum('Iab,bj->jIa', gamma, frame[:, middle])
        self.radial_factor = math.prod(range(36, 45)) / 36**9

    def free_norm(self, momentum):
        vectors = np.einsum('jIa,Ic->jca', self.linear, momentum)
        ordered = np.concatenate([vectors[::-1].conj(), vectors])
        annihilation = (ordered @ self.u.conj()).reshape(12, 64)
        creation = (ordered @ self.u).reshape(12, 64)
        upper = np.triu(annihilation @ creation.T, 1)
        norm = wick_probe.pfaffian(upper - upper.T)
        assert abs(norm.imag) <= 1e-10 * max(1, abs(norm.real)), norm
        assert norm.real >= -1e-10, norm
        return max(0, norm.real)

    def point(self, momentum):
        z = momentum[:6:2] + 1j * momentum[1:6:2]
        determinant = np.linalg.det(z @ z.conj().T)
        assert abs(determinant.imag) < 1e-10 * max(1, abs(determinant.real))
        conditional_w2 = max(0, determinant.real) / 7
        return 9 / 256 * conditional_w2 * self.free_norm(momentum)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--samples', type=int, default=1024)
    parser.add_argument('--seed', type=int, default=691021)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    rng = np.random.default_rng(args.seed)
    model = LeadingNorm()
    start = time.monotonic()
    records = []
    for _ in range(args.samples):
        momentum = rng.normal(size=(9, 8))
        momentum *= 6 / np.linalg.norm(momentum)
        records.append(model.radial_factor * model.point(momentum))
    records = np.asarray(records)
    mean = float(records.mean())
    se = float(records.std(ddof=1) / np.sqrt(args.samples))
    result = {"samples": args.samples, "seed": args.seed,
              "normalization": "N_02 / ||exp(-|Y|^2/2) s||^2",
              "n2": mean, "n2_standard_error": se,
              "n2_normal_approximation_interval_95": [mean - 1.96 * se, mean + 1.96 * se],
              "kinetic_ratio_exact": 22.5, "kinetic_coefficient": 22.5 * mean,
              "kinetic_coefficient_standard_error": 22.5 * se,
              "radial_factor": model.radial_factor,
              "sample_minimum": float(records.min()), "sample_maximum": float(records.max()),
              "coefficient_of_variation": float(records.std(ddof=1) / mean),
              "elapsed_seconds": time.monotonic() - start,
              "status": "exploratory positive Monte Carlo; no binding estimate"}
    if args.output:
        np.savez(args.output, leading_norm=records, metadata=json.dumps(result))
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
