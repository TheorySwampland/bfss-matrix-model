"""Batch065: previously uncomputed long-fermion spectator column.

Import the accepted full-Cartan Hamiltonian engine without invoking its
earlier main certificate.  Extract only new degree-five contractions.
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


def long_spectator_coefficient():
    """B13,u B13,z B31,z creators acting on B12,z B23,z.

    F31 and the Cartan spinor are unchanged spectators.  Creation-side
    projection uses conjugated z and annihilation-side projection uses z.
    """
    values = np.array([engine.ZERO] * 3, dtype=object)
    for p13, p31, p12, p23 in itertools.product((1, 2), repeat=4):
        phase = engine.ONE / 4
        for pol in (p13, p31):
            phase *= engine.ONE if pol == 1 else -engine.I
        for pol in (p12, p23):
            phase *= engine.ONE if pol == 1 else engine.I
        bosons = (
            engine.mode(0, 2, 0),
            engine.mode(0, 2, p13),
            engine.mode(2, 0, p31),
            engine.mode(0, 1, p12, False),
            engine.mode(1, 2, p23, False),
        )
        key = (tuple(sorted(bosons)), ())
        piece = np.array(engine.quintic(key), dtype=object)
        weighted = np.array([phase * value for value in piece], dtype=object)
        values += weighted
        print(
            "monomial", (p13, p31, p12, p23),
            engine.output(weighted), flush=True,
        )
    return values


if __name__ == "__main__":
    print(
        "monomials",
        {"H1": len(engine.H1), "D": len(engine.D),
         "O": len(engine.O), "H2": len(engine.H2)},
        flush=True,
    )
    values = long_spectator_coefficient()
    print("long-spectator pieces", engine.output(values), flush=True)
    print("long-spectator total", engine.output(sum(values)), flush=True)
    print("cache", engine.inner_d.cache_info(), engine.inner_o.cache_info(), flush=True)
    print("elapsed seconds", round(time.monotonic() - start, 3), flush=True)
