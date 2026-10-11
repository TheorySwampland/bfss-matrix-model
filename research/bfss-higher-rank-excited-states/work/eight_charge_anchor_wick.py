"""Bounded real-anchor control-variate pilot for the full eight-charge word."""

import argparse
import json
import time

from eight_charge_ordered_wick import OrderedWick, complex_statistics, np
from moment_map_probe import STRUCTURE


def coefficients(model, coordinate, momentum):
    bracket = np.einsum(
        "abc,ska,skb->skc", STRUCTURE,
        coordinate[:, model.first, :], coordinate[:, model.second, :],
        optimize=True,
    )
    kinetic = np.einsum("sia,sir->sar", momentum, model.kinetic_spinor)
    potential = -np.einsum("spa,spr->sar", bracket, model.potential_spinor)
    return kinetic, potential


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=512)
    parser.add_argument("--seed", type=int, default=690604)
    parser.add_argument("--omega", type=float, default=3.0)
    parser.add_argument("--amplitude", type=float, nargs="+", default=[0.5, 1.0, 1.5])
    parser.add_argument("--output", default="work/eight-charge-anchor-pilot.npz")
    args = parser.parse_args()
    model = OrderedWick(18)
    sign = np.sign(np.arange(18)[:, None] - np.arange(18)[None, :])
    rng = np.random.default_rng(args.seed)
    record = []
    start = time.monotonic()
    for _ in range(args.samples):
        x = rng.normal(size=(9, 8)) / np.sqrt(2)
        p = rng.normal(size=(9, 8)) / np.sqrt(2)
        z = (rng.normal(size=(18, 9, 8)) + 1j * rng.normal(size=(18, 9, 8))) / np.sqrt(2)
        anchor_x = np.broadcast_to(x, (18, 9, 8))
        zero = np.zeros((18, 9, 8), dtype=complex)
        _, anchor_potential = coefficients(model, anchor_x, zero)
        anchor_value = model.observable(np.zeros_like(anchor_potential), anchor_potential, args.omega)
        assert abs(anchor_value[0].imag) < 1e-10 * max(1, abs(anchor_value[0]))
        assert anchor_value[0].real > -1e-12
        row = []
        for amplitude in args.amplitude:
            coordinate = x + amplitude * z
            momentum = p + 0.5j / amplitude * np.einsum("ji,ikl->jkl", sign, z.conj())
            kinetic, potential = coefficients(model, coordinate, momentum)
            value = model.observable(kinetic, potential, args.omega, control_free=True)
            all_potential = model.observable(np.zeros_like(potential), potential, args.omega)
            # The conditional expectation of all_potential equals anchor_value.
            controlled = value[2:] - all_potential + anchor_value
            row.append(np.r_[value[:2], value[2:], controlled, all_potential - anchor_value])
        record.append(row)
    record = np.array(record)
    metadata = []
    for position, amplitude in enumerate(args.amplitude):
        entry = {
            "samples": args.samples,
            "omega": args.omega,
            "amplitude": amplitude,
            "field": ["raw_norm", "raw_energy", "even_norm", "even_energy",
                      "anchor_norm", "anchor_energy", "potential_zero_mean_norm",
                      "potential_zero_mean_energy"],
            "normalization": "norm/base_energy^8; energy/base_energy^9; base_energy=18omega+216/omega^2",
            **complex_statistics(record[:, position, :]),
            "elapsed_seconds": time.monotonic() - start,
        }
        metadata.append(entry)
        print(json.dumps(entry), flush=True)
    np.savez_compressed(
        args.output, trial=record, amplitude=args.amplitude, omega=args.omega,
        metadata=np.array(json.dumps(metadata)),
    )


if __name__ == "__main__":
    main()
