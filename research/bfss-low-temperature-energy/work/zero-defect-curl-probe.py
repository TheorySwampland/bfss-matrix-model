"""Reproduce the bounded curl target checks; a numerical pass is not a proof."""

from pathlib import Path
import argparse
import json
import numpy as np


def clifford(n):
    ident = np.eye(2, dtype=complex)
    x = np.array([[0, 1], [1, 0]], dtype=complex)
    y = np.array([[0, -1j], [1j, 0]], dtype=complex)
    z = np.diag([1, -1]).astype(complex)
    k = n // 2

    def kron_all(items):
        out = np.ones((1, 1), dtype=complex)
        for item in items:
            out = np.kron(out, item)
        return out

    out = []
    for j in range(k):
        out.append(kron_all([z] * j + [x] + [ident] * (k - j - 1)))
        out.append(kron_all([z] * j + [y] + [ident] * (k - j - 1)))
    if n % 2:
        out.append(kron_all([z] * k))
    return out


def trace_sqrt(a):
    vals = np.linalg.eigvalsh((a + a.conj().T) / 2)
    if vals[0] < -1e-7 * max(1, vals[-1]):
        raise ArithmeticError(vals)
    return np.sqrt(np.maximum(vals, 0)).sum()


def energies(e, ds):
    h = len(e)
    m = len(ds)
    s = e @ e + sum(d @ d for d in ds)
    col = np.concatenate(ds, axis=0)
    k = np.block([[(s if i == j else np.zeros_like(s)) - ds[j] @ ds[i]
                   for j in range(m)] for i in range(m)])
    g = np.eye(m * h) + col @ np.linalg.inv(e @ e) @ col.conj().T
    vals, vecs = np.linalg.eigh(g)
    ghalf = (vecs * np.sqrt(vals)) @ vecs.conj().T
    inactive = (8 - m) * trace_sqrt(s)
    eb = trace_sqrt(ghalf @ k @ ghalf) + inactive
    middle = trace_sqrt(k + col @ col.conj().T) + inactive
    gamma = clifford(m + 1)
    dr = sum(np.kron(a, d) for a, d in zip(gamma, [e] + ds))
    ef = (8 / len(gamma[0])) * np.abs(np.linalg.eigvalsh(dr)).sum()
    return np.array([eb, middle, ef], dtype=float)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--mode', choices=['generic', 'hierarchy'], default='generic')
    parser.add_argument('--count', type=int)
    parser.add_argument('--seed', type=int)
    parser.add_argument('--output', type=Path, help='Optional JSON result destination')
    parser.add_argument('--save-best', type=Path, help='Optional NPZ background destination')
    args = parser.parse_args()
    if args.count is None:
        args.count = 1500 if args.mode == 'generic' else 720
    if args.seed is None:
        args.seed = 20261007 if args.mode == 'generic' else 1120719
    if args.count < 1:
        parser.error('--count must be positive')
    rng = np.random.default_rng(args.seed)
    best = [float('inf'), float('inf'), float('inf')]
    where = [None, None, None]
    for it in range(args.count):
        if args.mode == 'generic':
            h = int(rng.choice([2, 3, 4]))
            m = int(rng.choice([2, 3, 4, 8]))
            e = np.diag(np.exp(rng.uniform(0, 4, h)))
            scale = np.exp(rng.uniform(-3, 4))
            metadata = dict(iteration=it, h=h, m=m)
        else:
            h = 2 if it % 3 else 3
            m = int(rng.choice([2, 3, 4, 8]))
            ratio = float(rng.choice([4, 16, 64, 256, 1024, 4096]))
            e = np.diag(np.geomspace(1, ratio, h))
            scale = np.sqrt(ratio) * np.exp(rng.uniform(-1.5, 1.5))
            metadata = dict(iteration=it, h=h, m=m, ratio=ratio, scale=float(scale))
        ds = []
        for j in range(m):
            a = rng.normal(size=(h, h)) + 1j * rng.normal(size=(h, h))
            d = scale * (a + a.conj().T) / (2 * np.sqrt(h))
            if args.mode == 'hierarchy' and it % 2:
                np.fill_diagonal(d, 0)
            ds.append(d)
        en = energies(e, ds)
        margins = [(en[0] - en[2]) / en[2],
                   (en[0] - en[1]) / en[1],
                   (en[1] - en[2]) / en[2]]
        for j, val in enumerate(margins):
            if val < best[j]:
                best[j] = float(val)
                where[j] = dict(metadata, energies=en.tolist())
                if j == 0 and args.save_best is not None:
                    np.savez(args.save_best, e=e, ds=np.array(ds), energies=en)
        if args.mode == 'generic' and it % 300 == 0:
            print(json.dumps(dict(iteration=it, best=best)), flush=True)
        if margins[0] < -1e-7:
            print('NUMERICAL_TARGET_CANDIDATE', flush=True)
            break
    if args.mode == 'generic':
        result = dict(seed=args.seed, tested=it + 1, best=best, where=where)
    else:
        result = dict(seed=args.seed, tested=it + 1, best=[best[0], where[0]])
    output = json.dumps(result, indent=2)
    if args.output is not None:
        args.output.write_text(output + '\n')
    print(output)


if __name__ == '__main__':
    main()
