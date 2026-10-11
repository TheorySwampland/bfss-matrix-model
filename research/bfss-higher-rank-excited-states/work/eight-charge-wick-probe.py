"""Bounded exploratory Wick estimator for local eight-charge Gaussian trials.

The auxiliary complex Gaussian average implements differential symbol products.
Each fermion contraction is a Pfaffian of order at most 18. This is an unbiased
estimator for the integrated numerator and denominator, not a certified energy.
Run from the unit root: uv run --with numpy python work/eight-charge-wick-probe.py
"""

import os
for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[variable] = "1"

import argparse
import itertools
import json
import time

import numpy as np

from moment_map_probe import STRUCTURE
from yukawa_dressing_probe import gamma_matrix


def pfaffian(matrix):
    """Small complex antisymmetric Pfaffian with simultaneous pivoting."""
    a = np.array(matrix, dtype=complex, copy=True)
    answer = 1.0 + 0j
    for start in range(0, len(a), 2):
        pivot = start + 1 + np.argmax(abs(a[start, start + 1:]))
        if a[start, pivot] == 0:
            return 0j
        if pivot != start + 1:
            a[[start + 1, pivot], :] = a[[pivot, start + 1], :]
            a[:, [start + 1, pivot]] = a[:, [pivot, start + 1]]
            answer = -answer
        entry = a[start, start + 1]
        answer *= entry
        if start + 2 < len(a):
            r = a[start, start + 2:].copy()
            s = a[start + 1, start + 2:].copy()
            a[start + 2:, start + 2:] += (np.outer(s, r) - np.outer(r, s)) / entry
    return answer


def small_identity_check():
    """Exact Gaussian quadrature checks three noncommuting toy charges."""
    rng = np.random.default_rng(690610)
    lowering = np.array([[0, 1], [0, 0]], dtype=complex)
    z = np.diag([1, -1])
    creators = [np.kron(lowering.T, np.eye(2)), np.kron(z, lowering.T)]
    theta = np.array([piece for creator in creators
                      for piece in ((creator + creator.conj().T) / np.sqrt(2),
                                    1j * (creator - creator.conj().T) / np.sqrt(2))])
    vacuum = np.array([1, 0, 0, 0], dtype=complex)
    a = rng.normal(size=(3, 4)) + 1j * rng.normal(size=(3, 4))
    b = rng.normal(size=(3, 3, 4)) + 1j * rng.normal(size=(3, 3, 4))
    a_matrix = np.einsum('ia,amn->imn', a, theta)
    b_matrix = np.einsum('ipa,amn->ipmn', b, theta)
    state = vacuum[None, :]
    for index in reversed(range(3)):
        result = np.zeros((len(state) + 2, 4), dtype=complex)
        for power, value in enumerate(state):
            for bp in range(3):
                result[power + bp] += b_matrix[index, bp] @ value
            if power:
                result[power - 1] += power * a_matrix[index] @ value
        state = result
    x = 0.31
    exact = np.polynomial.polynomial.polyval(x, state)
    nodes, weights = np.polynomial.hermite.hermgauss(4)
    weights = weights / np.sqrt(np.pi)
    sampled = np.zeros(4, dtype=complex)
    rho = 1.3
    for indices in itertools.product(range(4), repeat=4):
        w = np.array([nodes[indices[0]] + 1j * nodes[indices[1]],
                      nodes[indices[2]] + 1j * nodes[indices[3]]])
        p = np.r_[rho * w, 0j]
        shift = np.r_[0j, np.cumsum(w.conj()) / rho]
        vectors = np.array([a[i] * p[i]
                            + sum(b[i, j] * (x + shift[i])**j for j in range(3))
                            for i in range(3)])
        value = vacuum.copy()
        for vector in reversed(vectors):
            value = np.einsum('a,amn,n->m', vector, theta, value)
        sampled += np.prod(weights[list(indices)]) * value
    relative = np.linalg.norm(sampled - exact) / np.linalg.norm(exact)
    assert relative < 1e-12, relative
    left = rng.normal(size=(3, 4)) + 1j * rng.normal(size=(3, 4))
    right = rng.normal(size=(3, 4)) + 1j * rng.normal(size=(3, 4))
    ordered = np.concatenate([left[::-1].conj(), right])
    covariance = np.einsum('m,amn,bnp,p->ab', vacuum.conj(), theta, theta, vacuum)
    contraction = ordered @ covariance @ ordered.T
    upper = np.triu(contraction, 1)
    wick = pfaffian(upper - upper.T)
    states = []
    for vectors in (left, right):
        value = vacuum.copy()
        for vector in reversed(vectors):
            value = np.einsum('a,amn,n->m', vector, theta, value)
        states.append(value)
    explicit = np.vdot(*states)
    assert abs(wick - explicit) < 1e-10 * max(1, abs(explicit))
    return {"symbol_relative_error": float(relative),
            "pfaffian_relative_error": float(abs(wick - explicit) / max(1, abs(explicit)))}


class WickTrial:
    def __init__(self):
        gamma = gamma_matrix()
        planes = [gamma[2 * j] @ gamma[2 * j + 1] for j in range(3)]
        structure = (sum(planes) + planes[0] @ planes[1] @ planes[2]) / 2
        eigenvalue, eigenvector = np.linalg.eigh(1j * structure)
        self.u = eigenvector[:, eigenvalue < 0]
        assert np.linalg.norm(self.u.T @ self.u) < 1e-12
        self.pairs = list(itertools.combinations(range(9), 2))
        self.gamma = gamma
        v = np.column_stack([np.eye(16)[:, 0], self.u])
        self.kinetic = np.einsum('Iab,bi->iIa', gamma, v)
        self.potential = np.array([[gamma[i] @ gamma[j] @ v[:, label]
                                   for i, j in self.pairs] for label in range(9)])

    def symbols(self, y, g, rho, rng, energy=False):
        count = 9 if energy else 8
        begin = 0 if energy else 1
        w = (rng.normal(size=(count - 1, 9, 8))
             + 1j * rng.normal(size=(count - 1, 9, 8))) / np.sqrt(2)
        momentum = np.concatenate([rho * w, np.zeros((1, 9, 8), dtype=complex)])
        shift = np.concatenate([np.zeros((1, 9, 8), dtype=complex),
                                np.cumsum(w.conj(), axis=0) / rho])
        position = y[None, :, :] + shift
        coefficient = 1j * np.einsum('iIa,iIc->ica', self.kinetic[begin:],
                                     position - momentum)
        bracket = np.einsum('abc,kIa,kJb->kIJc', STRUCTURE, position, position,
                            optimize=True)
        selected = np.array([bracket[:, i, j] for i, j in self.pairs]).transpose(1, 0, 2)
        coefficient -= g * np.einsum('ipa,ipc->ica', self.potential[begin:], selected)
        return coefficient

    def overlap(self, left, right):
        ordered = np.concatenate([left[::-1].conj(), right])
        annihilation = (ordered @ self.u.conj()).reshape(len(ordered), -1)
        creation = (ordered @ self.u).reshape(len(ordered), -1)
        upper = np.triu(annihilation @ creation.T, 1)
        return pfaffian(upper - upper.T)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--samples', type=int, default=64)
    parser.add_argument('--seed', type=int, default=690611)
    parser.add_argument('--g', type=float, default=0.1)
    parser.add_argument('--rho', type=float, nargs='+', default=[0.7, 1.4, 2.8])
    args = parser.parse_args()
    print(json.dumps({"kind": "identity_check", **small_identity_check()}), flush=True)
    model = WickTrial()
    rng = np.random.default_rng(args.seed)
    start = time.monotonic()
    for rho in args.rho:
        record = []
        for sample in range(args.samples):
            y = rng.normal(size=(9, 8)) / np.sqrt(2)
            values = []
            for energy in (False, True):
                left = model.symbols(y, args.g, rho, rng, energy)
                right = model.symbols(y, args.g, rho, rng, energy)
                values.append(model.overlap(left, right))
            record.append(values)
        record = np.asarray(record)
        mean = record.mean(axis=0)
        sd = record.real.std(axis=0, ddof=1)
        se = sd / np.sqrt(args.samples)
        print(json.dumps({"kind": "variance_probe", "samples": args.samples,
                          "g": args.g, "rho": rho,
                          "field": ["norm", "one_real_charge_norm"],
                          "mean_real": mean.real.tolist(), "mean_imag": mean.imag.tolist(),
                          "standard_error_real": se.tolist(),
                          "signal_to_error": (abs(mean.real) / se).tolist(),
                          "elapsed_seconds": time.monotonic() - start}), flush=True)


if __name__ == '__main__':
    main()
