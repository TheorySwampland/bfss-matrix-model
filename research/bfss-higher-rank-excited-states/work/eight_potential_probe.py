"""Positive sphere estimator for the all-potential eight-charge coefficient.

This computes F8 only, not the full eight-charge trial energy.
Run from the unit root with:
uv run --with numpy==2.5.4 --with scipy==1.18.1 python work/eight_potential_probe.py
"""

import os

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[name] = "1"

import argparse
import json
import math
from pathlib import Path
import sys
import time

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "work"))
from yukawa_dressing_probe import gamma_matrix
from moment_map_probe import STRUCTURE


def antisymmetric_upper(matrix):
    upper = np.triu(matrix, 1)
    return upper - np.swapaxes(upper, -1, -2)


def pfaffian(matrix):
    a = matrix.copy()
    out = 1 + 0j
    for k in range(0, len(a) - 1, 2):
        pivot = k + 1 + np.argmax(abs(a[k, k + 1:]))
        if abs(a[k, pivot]) < 1e-300:
            return 0j
        if pivot != k + 1:
            a[[k + 1, pivot]] = a[[pivot, k + 1]]
            a[:, [k + 1, pivot]] = a[:, [pivot, k + 1]]
            out = -out
        value = a[k, k + 1]
        out *= value
        if k + 2 < len(a):
            u = a[k, k + 2:].copy()
            v = a[k + 1, k + 2:].copy()
            a[k + 2:, k + 2:] += (np.outer(v, u) - np.outer(u, v)) / value
    return out


class PotentialEight:
    def __init__(self):
        gamma = gamma_matrix()
        plane = [gamma[2 * j] @ gamma[2 * j + 1] for j in range(3)]
        complex_structure = (sum(plane) + plane[0] @ plane[1] @ plane[2]) / 2
        value, vector = np.linalg.eigh(1j * complex_structure)
        self.v = vector[:, value < 0]
        self.u = np.kron(np.eye(8), self.v)
        self.pair = [(i, j) for i in range(9) for j in range(i + 1, 9)]
        self.spin = np.array([gamma[i] @ gamma[j] @ self.v for i, j in self.pair])
        assert np.linalg.norm(self.u.T @ self.u) < 1e-12

    def coefficient(self, y, derivative=False):
        bracket = np.einsum("abc,ia,jb->ijc", STRUCTURE, y, y, optimize=True)
        b = np.array([bracket[i, j] for i, j in self.pair])
        w = -np.einsum("pc,pai->ica", b, self.spin, optimize=True).reshape(8, 128)
        potential = float(np.sum(b * b) / 2)
        if not derivative:
            return w, potential
        db = np.zeros((72, 36, 8))
        for p, (i, j) in enumerate(self.pair):
            db[8 * i:8 * (i + 1), p] = np.einsum("abc,b->ac", STRUCTURE, y[j])
            db[8 * j:8 * (j + 1), p] = np.einsum("abc,a->bc", STRUCTURE, y[i])
        dw = -np.einsum("kpc,pai->kica", db, self.spin, optimize=True).reshape(72, 8, 128)
        return w, potential, dw

    def kernel(self, w_left, w_right):
        word = np.concatenate((w_left[::-1].conj(), w_right))
        p, q = word @ self.u.conj(), word @ self.u
        a = antisymmetric_upper(p @ q.T)
        return pfaffian(a) / 256

    def frame_norm(self, w):
        frame = self.u.conj().copy()
        norm = 1.0 / 256
        for word in w[::-1]:
            b = frame.conj().T @ word
            f = float(np.vdot(b, b).real)
            if f <= 1e-300:
                return 0.0, frame
            norm *= f
            direction = b / math.sqrt(f)
            alpha = -direction[0] / abs(direction[0]) if abs(direction[0]) else -1.0
            householder = direction.copy()
            householder[0] -= alpha
            frame -= 2 * np.outer(frame @ householder, householder.conj()) / np.vdot(householder, householder)
            frame[:, 0] = frame[:, 0].conj()
        return norm, frame

    def anchor(self, y):
        """Return the positive full F8 norm and V4 at a real configuration."""
        w, potential = self.coefficient(y)
        norm, _ = self.frame_norm(w)
        return norm, potential

    def point(self, y, gradient=True):
        result = self.coefficient(y, derivative=gradient)
        w, potential = result[:2]
        scale = math.sqrt(2 * potential)
        w = w / scale
        norm_scaled, frame = self.frame_norm(w)
        probability = norm_scaled * 256
        norm = probability * potential**8
        top_gram = (w @ self.u).conj() @ (w @ self.u).T
        top = float(np.linalg.det(top_gram).real) * potential**8
        row = {"norm": norm, "potential": potential, "probability": probability,
               "top_fraction": top / norm if norm else 0.0}
        if not gradient:
            return row
        dw = result[2] / scale
        word = np.concatenate((w[::-1].conj(), w))
        dleft = np.concatenate((dw[:, ::-1].conj(), np.zeros_like(dw)), axis=1)
        dright = np.concatenate((np.zeros_like(dw), dw), axis=1)
        p, q = word @ self.u.conj(), word @ self.u
        lp, lq = dleft @ self.u.conj(), dleft @ self.u
        rp, rq = dright @ self.u.conj(), dright @ self.u
        a = antisymmetric_upper(p @ q.T)
        ax = antisymmetric_upper(lp @ q.T + p @ np.swapaxes(lq, -1, -2))
        ay = antisymmetric_upper(rp @ q.T + p @ np.swapaxes(rq, -1, -2))
        axy = antisymmetric_upper(lp @ np.swapaxes(rq, -1, -2)
                                  + rp @ np.swapaxes(lq, -1, -2))
        inverse = np.linalg.inv(a)
        px, py = inverse @ ax, inverse @ ay
        term = .5 * np.trace(inverse @ axy, axis1=1, axis2=2)
        term -= .5 * np.einsum("kij,kji->k", py, px)
        term += .25 * np.trace(px, axis1=1, axis2=2) * np.trace(py, axis1=1, axis2=2)
        gradient_ratio = term.sum()
        row.update({"gradient_ratio": float(gradient_ratio.real),
                    "gradient_imaginary": float(gradient_ratio.imag),
                    "pfaffian_ratio": float((pfaffian(a) / 256 / norm_scaled).real),
                    "isotropy_error": float(np.linalg.norm(w @ w.T)),
                    "canonical_error": float(np.linalg.norm(w.conj() @ w.T - np.eye(8))),
                    "condition": float(np.linalg.cond(a))})
        return row


def summarize(rows, bootstrap=None):
    if bootstrap is not None:
        rows = [rows[j] for j in bootstrap]
    n = np.array([row["norm"] for row in rows])
    v = np.array([row["potential"] for row in rows])
    derivative = np.array([row["gradient_ratio"] for row in rows])
    radial = math.prod(range(36, 52)) / 6**32
    norm = n.mean() * radial
    potential = 52 * 53 / 6**4 * np.dot(n, v) / n.sum()
    kinetic = 10 + 6 / 17 * np.dot(n, derivative) / n.sum()
    scale = (2 * potential / kinetic)**(1 / 3)
    energy = scale * kinetic + potential / scale**2
    return np.array([norm, kinetic, potential, scale, energy, n.sum()**2 / np.dot(n, n),
                     np.dot(n, [row["top_fraction"] for row in rows]) / n.sum()])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=8)
    parser.add_argument("--seed", type=int, default=690608)
    parser.add_argument("--bootstrap", type=int, default=200)
    args = parser.parse_args()
    start = time.monotonic()
    model = PotentialEight()
    rng = np.random.default_rng(args.seed)
    rows = []
    for sample in range(args.samples):
        y = rng.normal(size=(9, 8))
        y *= 6 / np.linalg.norm(y)
        row = model.point(y)
        rows.append(row)
        print(json.dumps({"kind": "sample", "sample": sample, **row}), flush=True)
    replica = [summarize(rows, rng.integers(0, len(rows), len(rows))) for _ in range(args.bootstrap)]
    print(json.dumps({"kind": "summary", "samples": len(rows), "seed": args.seed,
                      "scope": "F8 coefficient only; energy field is the isolated F8 polynomial-Gaussian trial, not the full eight-charge trial",
                      "field": ["gaussian_norm_coefficient", "kinetic_ratio", "potential_ratio", "isolated_F8_omega", "isolated_F8_energy", "sphere_ess", "eight_creation_fraction"],
                      "value": summarize(rows).tolist(),
                      "bootstrap_sd": np.std(replica, axis=0, ddof=1).tolist(),
                      "elapsed_seconds": time.monotonic() - start}), flush=True)


if __name__ == "__main__":
    main()
