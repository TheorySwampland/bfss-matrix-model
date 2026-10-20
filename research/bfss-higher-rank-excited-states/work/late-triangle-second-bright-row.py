"""Batch065: new second harmonic detector row on the RC/RE source.

Only matrix entries appearing in the physical spinor-Cartan contraction
are requested from the accepted complete-Cartan Hamiltonian engine.
The previous bright-column certificate is not invoked.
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


def coefficient(which, output_spin, input_spin):
    """Polynomial coefficient of B13,z^2 F31 on Fshort Bshort,z.

    Sum each sorted bosonic monomial exactly once.  The factor 2 from
    pairing with the two identical output z bosons is restored later.
    """
    values = np.array([engine.ZERO] * 3, dtype=object)
    short_boson = (1, 2) if which == 0 else (0, 1)
    short_fermion = (0, 1) if which == 0 else (1, 2)
    for p, q in itertools.combinations_with_replacement((1, 2), 2):
        for r in (1, 2):
            phase = engine.ONE / (2 * engine.SQRT2)
            for pol in (p, q):
                phase *= engine.ONE if pol == 1 else -engine.I
            phase *= engine.ONE if r == 1 else engine.I
            bosons = (
                engine.mode(0, 2, p),
                engine.mode(0, 2, q),
                engine.mode(*short_boson, r, False),
            )
            fermions = (
                engine.mode(2, 0, output_spin),
                engine.mode(*short_fermion, input_spin, False),
            )
            key = (tuple(sorted(bosons)), tuple(sorted(fermions)))
            values += np.array(
                [phase * value for value in engine.quintic(key)], dtype=object
            )
    return values


if __name__ == "__main__":
    j1 = (engine.gammas[0] @ engine.gammas[1])[8:, 8:]
    j2 = (engine.gammas[0] @ engine.gammas[2])[8:, 8:]
    contractions = []
    for which in range(2):
        total = np.array([engine.ZERO] * 3, dtype=object)
        for lam, mu in itertools.product(range(8), repeat=2):
            source = (
                int(j1[mu, lam]) + engine.I * int(j2[mu, lam])
            ) / engine.SQRT2
            if not source:
                continue
            pieces = coefficient(which, lam, mu)
            weighted = np.array([source * value for value in pieces], dtype=object)
            total += weighted
            print(
                "entry", which, lam, mu,
                "pieces", engine.output(pieces),
                "weighted", engine.output(weighted), flush=True,
            )
        contractions.append(total)
        print("placement trace", which, engine.output(total), flush=True)
    difference = contractions[0] - contractions[1]
    normalized = np.array([-value / 8 for value in difference], dtype=object)
    print("difference trace pieces", engine.output(difference), flush=True)
    print("normalized RC row pieces", engine.output(normalized), flush=True)
    print("normalized RC row total", engine.output(sum(normalized)), flush=True)
    print("normalized RE row total", engine.output(-sum(normalized)), flush=True)
    print("cache", engine.inner_d.cache_info(), engine.inner_o.cache_info(), flush=True)
    print("elapsed seconds", round(time.monotonic() - start, 3), flush=True)
