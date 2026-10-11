"""Bounded real-gamma check of the two-top-charge superpotential reduction.

Run from the unit root:
uv run --with numpy==2.5.4 --with scipy==1.18.1 python work/eight-charge-complex-check.py

This checks algebraic identities numerically; it does not evaluate an energy.
"""

import itertools
import json

import numpy as np

from moment_map_probe import STRUCTURE
from yukawa_dressing_probe import gamma_matrix


def kron_list(factor):
    value = np.ones((1, 1), complex)
    for item in factor:
        value = np.kron(value, item)
    return value


def weight_frame(gamma):
    """Hermitian-orthonormal frame with its bilinear phase fixed to JW C."""
    identity = np.eye(16)
    projector = identity.astype(complex)
    for plane in range(4):
        projector = projector @ (
            identity - 1j * gamma[2 * plane] @ gamma[2 * plane + 1]
        ) / 2
    index = int(np.argmax(np.linalg.norm(projector, axis=0)))
    highest = projector[:, index]
    highest /= np.linalg.norm(highest)
    weight = list(itertools.product((0, 1), repeat=4))
    frame = []
    for bits in weight:
        vector = highest.copy()
        for plane in reversed(range(4)):
            if bits[plane]:
                vector = gamma[2 * plane] @ vector
        frame.append(vector)
    frame = np.column_stack(frame)

    identity2 = np.eye(2)
    sign = np.diag([1, -1])
    y = np.array([[0, -1j], [1j, 0]])
    charge_metric = identity.astype(complex)
    for plane in range(4):
        even = kron_list([sign] * plane + [y] + [identity2] * (3 - plane))
        charge_metric = charge_metric @ even
    phase = (frame.T @ frame)[0, 15] / charge_metric[0, 15]
    frame *= np.sqrt(np.conj(phase))
    assert np.linalg.norm(frame.conj().T @ frame - identity) < 1e-12
    assert np.linalg.norm(frame.T @ frame - charge_metric) < 1e-12
    return weight, frame


def main():
    gamma = gamma_matrix()
    weight, frame = weight_frame(gamma)
    positive = [i for i, bits in enumerate(weight) if sum(bits[:3]) <= 1]
    top = [weight.index((0, 0, 0, t)) for t in (0, 1)]
    middle = [i for i in positive if i not in top]
    annihilator = frame[:, positive]
    covariance = annihilator.conj() @ annihilator.T
    creator_projector = annihilator.conj() @ annihilator.T
    assert np.linalg.norm(annihilator.T @ annihilator) < 1e-12

    free_top_creator_error = max(
        np.linalg.norm(annihilator.T @ gamma[i] @ frame[:, t])
        for i in range(9) for t in top
    )
    rng = np.random.default_rng(681329)
    error = {
        "top_free_creation": free_top_creator_error,
        "top_potential_creation": 0.0,
        "kinetic_potential_scalar_plus_3W": 0.0,
        "potential_potential_scalar": 0.0,
    }
    ratio = []
    for _ in range(8):
        x = rng.normal(size=(9, 8))
        bracket = np.einsum("abc,ia,jb->ijc", STRUCTURE, x, x)
        z = x[:6:2] + 1j * x[1:6:2]
        complex_bracket = np.einsum("abc,ia,jb->ijc", STRUCTURE, z, z)
        superpotential = np.dot(z[0], complex_bracket[1, 2])
        potential = []
        for t in range(2):
            vector = np.zeros((8, 16), complex)
            for i in range(9):
                for j in range(i + 1, 9):
                    vector -= bracket[i, j, :, None] * (
                        gamma[i] @ gamma[j] @ frame[:, top[t]]
                    )[None, :]
            expected = np.zeros_like(vector)
            for i in range(3):
                for j in range(i + 1, 3):
                    bits = [0, 0, 0, t]
                    bits[i] = bits[j] = 1
                    expected -= complex_bracket[i, j, :, None] * (
                        frame[:, weight.index(tuple(bits))]
                    )[None, :]
            error["top_potential_creation"] = max(
                error["top_potential_creation"],
                float(np.linalg.norm(vector @ creator_projector.T - expected)),
            )
            potential.append(vector)
        mixed = sum(
            x[i, a] * (gamma[i] @ frame[:, top[0]]).T
            @ covariance @ potential[1][a]
            for i in range(9) for a in range(8)
        )
        scalar = sum(
            potential[0][a].T @ covariance @ potential[1][a]
            for a in range(8)
        )
        ratio.append(mixed / superpotential)
        error["kinetic_potential_scalar_plus_3W"] = max(
            error["kinetic_potential_scalar_plus_3W"],
            float(abs(mixed + 3 * superpotential)),
        )
        error["potential_potential_scalar"] = max(
            error["potential_potential_scalar"], float(abs(scalar))
        )

    # Coordinate witness only; the six free columns do not use structure constants.
    witness = np.zeros((9, 8))
    witness[0, 0] = witness[2, 1] = witness[4, 2] = 1
    column = []
    for t in middle:
        spinor = sum(witness[i, :, None] * (gamma[i] @ frame[:, t])[None, :]
                     for i in range(9))
        column.append((spinor @ annihilator).ravel())
    matrix = np.column_stack(column)
    gram = matrix.conj().T @ matrix
    assert np.linalg.norm(gram - 2 * np.eye(6)) < 1e-12
    assert max(error.values()) < 1e-10
    print(json.dumps({
        "charge_frame_hermitian_norm": 1,
        "charge_bilinear_self_pairing": 0,
        "charge_adjoint_pairing": 1,
        "gaussian_top_pair_scalar_coefficient": "-3 i omega g W",
        "maximum_absolute_identity_error": error,
        "mixed_over_W": [[float(v.real), float(v.imag)] for v in ratio],
        "middle_creation_witness_gram_diagonal": np.diag(gram).real.tolist(),
        "middle_creation_witness_gram_determinant": float(np.linalg.det(gram).real),
    }, indent=2))


if __name__ == "__main__":
    main()
