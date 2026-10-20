"""Batch065: new 21 x 21 fermionic detector on RC/RE.

For i=3,...,7 put K_i=J_z J_i.  The normalized target is
sum_i sum_{a<b} (K_i)_ab (gamma_u K_i)_lambda,nu
F13,a^dagger F13,b^dagger F31,lambda^dagger B31,z^dagger c_nu
divided by 4 sqrt(10).

We compute sqrt(5) times its normalized coefficient, keeping all
arithmetic inside the accepted QQ(i,sqrt(2),sqrt(3)) coefficient field.
Only this new row is evaluated; no earlier main certificate is run.
"""

import importlib.util
import itertools
import time
from pathlib import Path

import numpy as np
import sympy as sp


start = time.monotonic()
spec = importlib.util.spec_from_file_location(
    "full_cartan_engine", Path(__file__).with_name("late-triangle-bright-column.py")
)
engine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(engine)
print("Hamiltonian ready", round(time.monotonic() - start, 3), flush=True)
j1 = (engine.gammas[0] @ engine.gammas[1])[8:, 8:]
j2 = (engine.gammas[0] @ engine.gammas[2])[8:, 8:]
plane = (engine.gammas[1] @ engine.gammas[2])[8:, 8:]


def scaled_placement(which):
    """Return sqrt(5) times the normalized t4 contraction."""
    total = np.array([engine.ZERO] * 3, dtype=object)
    short_boson = (1, 2) if which == 0 else (0, 1)
    short_fermion = (0, 1) if which == 0 else (1, 2)
    for vector in range(3, 8):
        ji = (engine.gammas[0] @ engine.gammas[vector])[8:, 8:]
        ki_real, ki_imag = j1 @ ji, j2 @ ji
        density_imag = plane @ ji
        subtotal = np.array([engine.ZERO] * 3, dtype=object)
        for a, b in itertools.combinations(range(8), 2):
            pair_weight = (
                int(ki_real[a, b]) - engine.I * int(ki_imag[a, b])
            ) / engine.SQRT2
            if not pair_weight:
                continue
            for lam, mu in itertools.product(range(8), repeat=2):
                density = (
                    engine.ONE * int(ji[mu, lam])
                    - engine.I * int(density_imag[mu, lam])
                )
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
                    weight = -pair_weight * density * phase / (16 * engine.SQRT2)
                    subtotal += np.array(
                        [weight * value for value in engine.quintic(key)],
                        dtype=object,
                    )
        total += subtotal
        print("scaled placement/vector", which, vector, engine.output(subtotal), flush=True)
    return total


if __name__ == "__main__":
    first, second = scaled_placement(0), scaled_placement(1)
    pieces = first - second
    print("sqrt5 times normalized RC/RE pieces", engine.output(pieces), flush=True)
    print("sqrt5 times normalized RC/RE total", engine.output(sum(pieces)), flush=True)
    unscaled = [sp.simplify(engine.output(value) / sp.sqrt(5)) for value in pieces]
    print("normalized RC/RE pieces", unscaled, flush=True)
    print("normalized RC/RE total", sp.simplify(sum(unscaled)), flush=True)
    print("cache", engine.inner_d.cache_info(), engine.inner_o.cache_info(), flush=True)
    print("elapsed seconds", round(time.monotonic() - start, 3), flush=True)
