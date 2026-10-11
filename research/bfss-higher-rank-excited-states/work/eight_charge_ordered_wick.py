"""Bounded exploratory ordered-Gaussian/Pfaffian eight-charge calculation.

The stochastic representation is exact in expectation. Its complex weights
can have a severe phase problem; a noisy ratio is not an energy certificate.
Run with uv run --with numpy --with scipy python <script> [options].
"""

import os

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[variable] = "1"

import argparse
import json
import time

import numpy as np

from moment_map_probe import STRUCTURE
from yukawa_dressing_probe import gamma_matrix


def pfaffian(matrix):
    """Pivoted skew elimination, without taking a square root determinant."""
    value = np.array(matrix, dtype=complex, copy=True)
    result = 1.0 + 0.0j
    for first in range(0, value.shape[0], 2):
        second = first + 1
        pivot = second + np.argmax(np.abs(value[first, second:]))
        if value[first, pivot] == 0:
            return 0.0j
        if pivot != second:
            value[[second, pivot], :] = value[[pivot, second], :]
            value[:, [second, pivot]] = value[:, [pivot, second]]
            result = -result
        entry = value[first, second]
        result *= entry
        if second + 1 < value.shape[0]:
            left = value[first, second + 1:].copy()
            right = value[second, second + 1:].copy()
            value[second + 1:, second + 1:] += (
                np.outer(right, left) - np.outer(left, right)
            ) / entry
    return result


class OrderedWick:
    def __init__(self, site_count):
        self.site_count = site_count
        gamma = gamma_matrix()
        plane = [gamma[2 * j] @ gamma[2 * j + 1] for j in range(3)]
        complex_structure = (sum(plane) + plane[0] @ plane[1] @ plane[2]) / 2
        # Put the two h=3/2 charges rightmost. Their kinetic symbols are
        # seed annihilators for every momentum, which reduces Wick noise.
        value, vector = np.linalg.eigh(-0.5j * sum(plane))
        positive = vector[:, value > 0]
        self.fermion_covariance = (np.eye(16) + 1j * complex_structure) / 2
        assert np.linalg.norm(positive.T @ positive) < 1e-12
        assert np.linalg.norm(
            np.einsum("ab,ibc,cd->iad", self.fermion_covariance, gamma, positive[:, -2:])
        ) < 1e-12
        self.pair = [(i, j) for i in range(9) for j in range(i + 1, 9)]
        self.first = np.array([i for i, _ in self.pair])
        self.second = np.array([j for _, j in self.pair])
        pair_gamma = np.array([gamma[i] @ gamma[j] for i, j in self.pair])
        real_charge = np.eye(16)[:, 0]
        if site_count == 2:
            spinor = np.array([real_charge, real_charge], dtype=complex)
            self.norm_site = np.arange(2)
        elif site_count == 4:
            other_charge = np.eye(16)[:, 1]
            spinor = np.array(
                [real_charge, real_charge, other_charge, other_charge], dtype=complex
            )
            self.norm_site = np.arange(4)
        elif site_count == 18:
            spinor = np.concatenate(
                [positive[:, ::-1].conj().T,
                 np.array([real_charge, real_charge]),
                 positive.T]
            )
            self.norm_site = np.r_[0:8, 10:18]
        else:
            raise ValueError("Only two/four-charge checks and the eighteen-site trial are implemented.")
        self.kinetic_spinor = np.einsum("iab,sb->sia", gamma, spinor)
        self.potential_spinor = np.einsum("iab,sb->sia", pair_gamma, spinor)
        kernel = np.triu(np.ones((site_count, site_count)), 1) + np.eye(site_count) / 2
        left, singular, right = np.linalg.svd(kernel)
        self.left = left * np.sqrt(singular)
        self.right = right.T * np.sqrt(singular)
        self.factor_residual = float(np.linalg.norm(self.left @ self.right.T - kernel))
        assert self.factor_residual < 1e-12
        self.factor_row_variance = [
            (np.sum(self.left**2, axis=1)).tolist(),
            (np.sum(self.right**2, axis=1)).tolist(),
        ]

    def sample(self, rng):
        normal = (
            rng.normal(size=(self.site_count, 9, 8))
            + 1j * rng.normal(size=(self.site_count, 9, 8))
        ) / np.sqrt(2)
        annihilation = np.einsum("st,tia->sia", self.left, normal)
        creation = np.einsum("st,tia->sia", self.right, normal.conj())
        coordinate = (annihilation + creation) / np.sqrt(2)
        momentum = (annihilation - creation) / (1j * np.sqrt(2))
        # Only spatial pairs i<j are needed.
        bracket = np.einsum(
            "abc,ska,skb->skc",
            STRUCTURE,
            coordinate[:, self.first, :],
            coordinate[:, self.second, :],
            optimize=True,
        )
        kinetic = np.einsum("sia,sir->sar", momentum, self.kinetic_spinor)
        potential = -np.einsum("spa,spr->sar", bracket, self.potential_spinor)
        return kinetic, potential

    def covariance(self, coefficient):
        contraction = np.einsum(
            "iar,rs,jas->ij",
            coefficient,
            self.fermion_covariance,
            coefficient,
            optimize=True,
        )
        return np.triu(contraction, 1) - np.triu(contraction, 1).T

    def observable(self, kinetic, potential, omega, control_free=False):
        base_energy = 18 * omega + 216 / omega**2
        coefficient = (np.sqrt(omega) * kinetic + potential / omega) / np.sqrt(base_energy)
        skew = self.covariance(coefficient)
        if self.site_count in (2, 4):
            return np.array([pfaffian(skew) * base_energy**(self.site_count // 2)])
        norm = pfaffian(skew[np.ix_(self.norm_site, self.norm_site)]) / 256
        energy = pfaffian(skew) / 256
        result = [norm, energy]
        if control_free:
            negative = self.covariance(
                (np.sqrt(omega) * kinetic - potential / omega) / np.sqrt(base_energy)
            )
            free = self.covariance(np.sqrt(omega / base_energy) * kinetic)
            norm_negative = pfaffian(negative[np.ix_(self.norm_site, self.norm_site)]) / 256
            energy_negative = pfaffian(negative) / 256
            norm_free = pfaffian(free[np.ix_(self.norm_site, self.norm_site)]) / 256
            energy_free = pfaffian(free) / 256
            result += [
                (norm + norm_negative) / 2 - norm_free,
                (energy + energy_negative) / 2 - energy_free,
            ]
        return np.array(result)


def complex_statistics(value):
    mean = value.mean(axis=0)
    error_real = value.real.std(axis=0, ddof=1) / np.sqrt(len(value))
    error_imag = value.imag.std(axis=0, ddof=1) / np.sqrt(len(value))
    absolute_mean = np.abs(value).mean(axis=0)
    phase = np.divide(
        np.abs(mean), absolute_mean,
        out=np.zeros_like(absolute_mean), where=absolute_mean > 0,
    )
    return {
        "mean_real": mean.real.tolist(),
        "mean_imaginary": mean.imag.tolist(),
        "standard_error_real": error_real.tolist(),
        "standard_error_imaginary": error_imag.tolist(),
        "mean_absolute_weight": absolute_mean.tolist(),
        "phase_ratio": phase.tolist(),
        "covariance_real": np.atleast_2d(np.cov(value.real, rowvar=False)).tolist(),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=256)
    parser.add_argument("--check-samples", type=int, default=4096)
    parser.add_argument("--seed", type=int, default=690601)
    parser.add_argument("--omega", type=float, nargs="+", default=[3.0])
    parser.add_argument("--control-free", action="store_true")
    parser.add_argument("--output")
    args = parser.parse_args()
    start = time.monotonic()
    rng = np.random.default_rng(args.seed)
    record = []
    check_data = []
    for count in (2, 4):
        checker = OrderedWick(count)
        check = []
        for _ in range(args.check_samples):
            kinetic, potential = checker.sample(rng)
            check.append(checker.observable(kinetic, potential, args.omega[0]))
        check = np.array(check)
        check_data.append(check)
        omega = args.omega[0]
        expected = (
            18 * omega + 216 / omega**2 if count == 2
            else 333 * omega**2 + 7632 / omega + 52326 / omega**4
        )
        record.append({
            "kind": "two_charge_check" if count == 2 else "four_charge_check",
            "samples": args.check_samples,
            "omega": omega,
            "expected_mean": expected,
            "factor_residual": checker.factor_residual,
            **complex_statistics(check),
            "elapsed_seconds": time.monotonic() - start,
        })
        print(json.dumps(record[-1]), flush=True)
    trial_start = time.monotonic()
    model = OrderedWick(18)
    data = []
    for index in range(args.samples):
        kinetic, potential = model.sample(rng)
        data.append([
            model.observable(kinetic, potential, omega, args.control_free) for omega in args.omega
        ])
    data = np.array(data)
    for position, omega in enumerate(args.omega):
        value = data[:, position, :]
        summary = complex_statistics(value)
        base_energy = 18 * omega + 216 / omega**2
        mean = value.mean(axis=0)
        selected = 2 if args.control_free else 0
        significance = abs(mean[selected].real) / summary["standard_error_real"][selected]
        ratio = base_energy * mean[selected + 1] / mean[selected] if mean[selected] != 0 else np.nan
        field = ["norm_divided_by_base_energy_to_power_8",
                 "energy_numerator_divided_by_base_energy_to_power_9"]
        if args.control_free:
            field += ["controlled_norm_divided_by_base_energy_to_power_8",
                      "controlled_energy_numerator_divided_by_base_energy_to_power_9"]
        entry = {
            "kind": "eight_charge_trial",
            "samples": args.samples,
            "omega": omega,
            "field": field,
            "base_energy": base_energy,
            "factor_residual": model.factor_residual,
            "charge_basis": "h_eigenbasis_with_two_top_charges_rightmost",
            "factor_row_variance": model.factor_row_variance,
            **summary,
            "norm_mean_standard_errors_from_zero": float(significance),
            "ratio_is_energy_evidence": bool(mean[selected].real > 0 and significance >= 5),
            "raw_complex_ratio": [float(ratio.real), float(ratio.imag)],
            "elapsed_seconds": time.monotonic() - trial_start,
            "seconds_per_sample": (time.monotonic() - trial_start) / args.samples,
            "warning": "A norm mean compatible with zero makes the ratio uninformative.",
        }
        record.append(entry)
        print(json.dumps(entry), flush=True)
    if args.output:
        np.savez_compressed(
            args.output, check=np.array(check_data), trial=data, omega=np.array(args.omega),
            metadata=np.array(json.dumps(record)),
        )


if __name__ == "__main__":
    main()
