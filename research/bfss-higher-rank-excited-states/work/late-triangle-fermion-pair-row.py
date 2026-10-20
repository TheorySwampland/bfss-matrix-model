"""Batch065: new F13-pair/F31 harmonic detector on RC/CL and RE/EL.

The target uses the vector (7) component of Lambda^2(S_minus):
P_z = sum_{a<b} J_ab F13,a^dagger F13,b^dagger, ||P_z|| = 2.
It is P_z times T_A F31/Cartan times B31,z, divided by 4 sqrt(2).
All contractions use the complete accepted Cartan Hamiltonian engine.
"""

import importlib.util
import itertools
import time
from pathlib import Path

import numpy as np


start = time.monotonic()
spec = importlib.util.spec_from_file_location(
    "full_cartan_engine", Path(__file__).with_name("late-triangle-bright-column.py")
)
engine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(engine)
print("Hamiltonian ready", round(time.monotonic() - start, 3), flush=True)
j1 = (engine.gammas[0] @ engine.gammas[1])[8:, 8:]
j2 = (engine.gammas[0] @ engine.gammas[2])[8:, 8:]
k = (engine.gammas[1] @ engine.gammas[2])[8:, 8:]
pair = {
    (a, b): (int(j1[a, b]) - engine.I * int(j2[a, b])) / engine.SQRT2
    for a, b in itertools.combinations(range(8), 2)
    if j1[a, b] or j2[a, b]
}


def weighted(pieces, scalar):
    return np.array([scalar * value for value in pieces], dtype=object)


def long_source():
    """CL/EL: short BB annihilation; existing F31 is untouched."""
    total = np.array([engine.ZERO] * 3, dtype=object)
    for (a, b), pair_weight in pair.items():
        subtotal = np.array([engine.ZERO] * 3, dtype=object)
        for p31, p12, p23 in itertools.product((1, 2), repeat=3):
            phase = engine.ONE / (2 * engine.SQRT2)
            phase *= engine.ONE if p31 == 1 else -engine.I
            for pol in (p12, p23):
                phase *= engine.ONE if pol == 1 else engine.I
            bosons = (
                engine.mode(2, 0, p31),
                engine.mode(0, 1, p12, False),
                engine.mode(1, 2, p23, False),
            )
            fermions = (engine.mode(0, 2, a), engine.mode(0, 2, b))
            key = (tuple(sorted(bosons)), tuple(sorted(fermions)))
            subtotal += weighted(engine.quintic(key), phase * pair_weight / 2)
        total += subtotal
        print("CL pair", a, b, engine.output(subtotal), flush=True)
    return total


def short_source(which):
    """RC/RE: contract source and target Cartan tensors before lookup."""
    total = np.array([engine.ZERO] * 3, dtype=object)
    short_boson = (1, 2) if which == 0 else (0, 1)
    short_fermion = (0, 1) if which == 0 else (1, 2)
    for (a, b), pair_weight in pair.items():
        subtotal = np.array([engine.ZERO] * 3, dtype=object)
        for lam, mu in itertools.product(range(8), repeat=2):
            # sum_nu conjugate(T_lam,nu) J_mu,nu
            density = engine.ONE * int(mu == lam) - engine.I * int(k[mu, lam])
            if not density:
                continue
            for p in (1, 2):
                phase = (engine.ONE if p == 1 else engine.I) / engine.SQRT2
                bosons = (engine.mode(*short_boson, p, False),)
                fermions = (
                    engine.mode(0, 2, a),
                    engine.mode(0, 2, b),
                    engine.mode(2, 0, lam),
                    engine.mode(*short_fermion, mu, False),
                )
                key = (tuple(sorted(bosons)), tuple(sorted(fermions)))
                subtotal += weighted(
                    engine.quintic(key),
                    -pair_weight * density * phase / (16 * engine.SQRT2),
                )
        total += subtotal
        print("RC placement/pair", which, a, b, engine.output(subtotal), flush=True)
    return total


if __name__ == "__main__":
    long_pieces = long_source()
    print("normalized CL/EL pieces", engine.output(long_pieces), flush=True)
    print("normalized CL/EL total", engine.output(sum(long_pieces)), flush=True)
    first, second = short_source(0), short_source(1)
    short_pieces = first - second
    print("normalized RC/RE pieces", engine.output(short_pieces), flush=True)
    print("normalized RC/RE total", engine.output(sum(short_pieces)), flush=True)
    print("cache", engine.inner_d.cache_info(), engine.inner_o.cache_info(), flush=True)
    print("elapsed seconds", round(time.monotonic() - start, 3), flush=True)
