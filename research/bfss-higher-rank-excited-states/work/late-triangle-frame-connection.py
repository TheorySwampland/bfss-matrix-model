"""Batch066: off-plane oscillator/fermion frame connections at late crossing.

Public API: frame_connection(engine, center, polarization) returns the
normal-ordered quadratic polynomial A=U^dagger partial U.  The caller
passes its existing full-Cartan engine instance; importing this module
does not build or rerun a Hamiltonian.

Gauge: the positive square root Gamma^(1/2) for the bosonic Gaussian,
and the radial spin lift extending the accepted planar rotation.
Both pair and number-preserving terms are retained.
"""

from collections import defaultdict
import importlib.util
import itertools
from pathlib import Path
import time


def connection_parts(engine, center, polarization):
    """Return bosonic and fermionic parts for partial_{c_center,f_pol}.

    center is 0, 1, or 2; polarization is 1,...,7 (perpendicular to e,u).
    Cartan fermions use their fixed reference frame and contribute zero.
    """
    if center not in range(3) or polarization not in range(1, 8):
        raise ValueError("Expected center in 0..2 and polarization in 1..7.")
    bosonic = defaultdict(lambda: engine.ZERO)
    fermionic = defaultdict(lambda: engine.ZERO)
    gw = engine.gammas[polarization]
    off_generator = gw @ engine.Gamma
    number_generator = engine.gammas[0] @ gw
    for a, b in itertools.combinations(range(3), 2):
        delta = int(center == a) - int(center == b)
        if not delta:
            continue
        r = engine.radius[a, b]
        d_abs = engine.ce[b] - engine.ce[a]
        v = engine.cu[a] - engine.cu[b]

        # Gamma'_{u,w} = -v delta/r, while
        # sqrt(Gamma)_u = |d|/sqrt(r), sqrt(Gamma)_w = sqrt(r).
        relative = -v * delta / (r * d_abs)
        number = relative * (r - d_abs) / (2 * (r + d_abs))
        for i, j in ((0, polarization), (polarization, 0)):
            pair_key = (
                tuple(sorted((engine.mode(a, b, i), engine.mode(b, a, j)))), ()
            )
            annihilator_key = (
                tuple(sorted((
                    engine.mode(a, b, i, False),
                    engine.mode(b, a, j, False),
                ))), ()
            )
            bosonic[pair_key] -= relative / 2
            bosonic[annihilator_key] += relative / 2
            n_value = number if i == 0 else -number
            for c, d in ((a, b), (b, a)):
                key = (
                    tuple(sorted((
                        engine.mode(c, d, i),
                        engine.mode(c, d, j, False),
                    ))), ()
                )
                bosonic[key] += n_value

        # Omega = U_spin^T partial U_spin.  Ascending d is negative.
        alpha = -engine.ONE * delta / (2 * r)
        beta = v * delta / (2 * r * (r + d_abs))
        for mu, nu in itertools.product(range(8), repeat=2):
            # theta_ba^T Omega theta_ab in reference particle-hole modes:
            # creation coefficient -Omega_{+,-}^T, annihilation Omega_{-,+}.
            creator = -alpha * int(off_generator[nu, 8 + mu])
            annihilator = alpha * int(off_generator[8 + mu, nu])
            if creator:
                key = ((), (
                    engine.mode(a, b, mu), engine.mode(b, a, nu)
                ))
                fermionic[key] += creator
            if annihilator:
                key = ((), (
                    engine.mode(a, b, mu, False),
                    engine.mode(b, a, nu, False),
                ))
                fermionic[key] += annihilator
            # The lower block describes the ascending S_minus creator;
            # normal ordering -Omega_{--}^T equals Omega_{--}.
            for c, d, offset in ((a, b, 8), (b, a, 0)):
                value = beta * int(number_generator[offset + mu, offset + nu])
                if value:
                    key = ((), (
                        engine.mode(c, d, mu),
                        engine.mode(c, d, nu, False),
                    ))
                    fermionic[key] += value
    return engine.clean(bosonic), engine.clean(fermionic)


def frame_connection(engine, center, polarization):
    """Return all rootwise bosonic and fermionic quadratic terms."""
    bosonic, fermionic = connection_parts(engine, center, polarization)
    result = defaultdict(lambda: engine.ZERO, bosonic)
    engine.add(result, fermionic)
    return engine.clean(result)


if __name__ == "__main__":
    start = time.monotonic()
    spec = importlib.util.spec_from_file_location(
        "full_cartan_engine", Path(__file__).with_name("late-triangle-bright-column.py")
    )
    engine = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(engine)
    print("Hamiltonian ready", round(time.monotonic() - start, 3), flush=True)
    for polarization in range(1, 8):
        connections = []
        for center in range(3):
            bosonic, fermionic = connection_parts(engine, center, polarization)
            poly = frame_connection(engine, center, polarization)
            assert all(len(b) + len(f) == 2 for b, f in poly)
            connections.append(poly)
            print(
                "center/polarization", center, polarization,
                "bosonic", len(bosonic), "fermionic", len(fermionic),
                "total", len(poly), flush=True,
            )
        translation = defaultdict(lambda: engine.ZERO)
        for poly in connections:
            engine.add(translation, poly)
        assert not engine.clean(translation)
    print("All seven off-plane directions: translation sum vanishes.", flush=True)
    print("Root coefficient table per delta=+1:", flush=True)
    for a, b in itertools.combinations(range(3), 2):
        r = engine.radius[a, b]
        d_abs = engine.ce[b] - engine.ce[a]
        v = engine.cu[a] - engine.cu[b]
        relative = -v / (r * d_abs)
        number = relative * (r - d_abs) / (2 * (r + d_abs))
        print(
            "root", a, b,
            "boson M_uw", engine.output(relative),
            "boson N_uw", engine.output(number),
            "spin alpha", engine.output(-engine.ONE / (2 * r)),
            "spin beta", engine.output(v / (2 * r * (r + d_abs))),
            flush=True,
        )
    print("elapsed seconds", round(time.monotonic() - start, 3), flush=True)
