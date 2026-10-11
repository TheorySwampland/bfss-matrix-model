"""Use the positive F1 coefficient to control the full ordered-Wick word."""

import argparse
import json
import time

from eight_charge_ordered_wick import OrderedWick, complex_statistics, np, pfaffian
from eight_charge_leading_norm import LeadingNorm


def leading_word(model, kinetic, potential, omega):
    base_energy = 18 * omega + 216 / omega**2
    coefficient = np.sqrt(omega / base_energy) * kinetic.copy()
    coefficient[[0, -1]] = potential[[0, -1]] / (omega * np.sqrt(base_energy))
    skew = model.covariance(coefficient)
    return np.array([
        pfaffian(skew[np.ix_(model.norm_site, model.norm_site)]) / 256,
        pfaffian(skew) / 256,
    ])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=4096)
    parser.add_argument("--seed", type=int, default=690605)
    parser.add_argument("--omega", type=float, nargs="+", default=[3.0])
    parser.add_argument("--output", default="work/eight-charge-leading-control.npz")
    args = parser.parse_args()
    rng = np.random.default_rng(args.seed)
    model = OrderedWick(18)
    leading = LeadingNorm()
    record = []
    start = time.monotonic()
    for _ in range(args.samples):
        kinetic, potential = model.sample(rng)
        p = rng.normal(size=(9, 8))
        p *= 6 / np.linalg.norm(p)
        positive_n2 = leading.radial_factor * leading.point(p)
        row = []
        for omega in args.omega:
            base_energy = 18 * omega + 216 / omega**2
            value = model.observable(kinetic, potential, omega, control_free=True)[2:]
            noisy_n2 = leading_word(model, kinetic, potential, omega)
            positive = np.array([
                omega**5 / base_energy**8 * positive_n2,
                22.5 * omega**6 / base_energy**9 * positive_n2,
            ])
            row.append(np.r_[value, value - noisy_n2 + positive, noisy_n2, positive])
        record.append(row)
    record = np.array(record)
    metadata = []
    for position, omega in enumerate(args.omega):
        entry = {
            "samples": args.samples,
            "omega": omega,
            "field": ["even_norm", "even_energy", "leading_control_norm",
                      "leading_control_energy", "noisy_leading_norm",
                      "noisy_leading_energy", "positive_leading_norm",
                      "positive_leading_energy"],
            "normalization": "norm/base_energy^8; energy/base_energy^9; base_energy=18omega+216/omega^2",
            **complex_statistics(record[:, position, :]),
            "elapsed_seconds": time.monotonic() - start,
        }
        metadata.append(entry)
        print(json.dumps(entry), flush=True)
    np.savez_compressed(
        args.output, trial=record, omega=args.omega,
        metadata=np.array(json.dumps(metadata)),
    )


if __name__ == "__main__":
    main()
