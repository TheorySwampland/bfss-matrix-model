# /// script
# dependencies = ["numpy"]
# ///
"""Check the new quadratic-slice fermion identity on fixed small examples.

Run with: uv run core-quadratic-band-check.py
The recorded output came from the original derivation run; this archived copy
has not been run again. Numerical agreement is not a proof of the band theorem.
"""

import itertools
import numpy as np

eye = np.eye(2)
x = np.array([[0., 1.], [1., 0.]])
z = np.diag([1., -1.])
j = np.array([[0., 1.], [-1., 0.]])
candidate = []
for factors in itertools.product([eye, x, z, j], repeat=3):
    a = np.kron(np.kron(factors[0], factors[1]), factors[2])
    if np.allclose(a.T, -a):
        candidate.append(a)

def clique(chosen, indices):
    if len(chosen) == 7:
        return chosen
    for pos, k in enumerate(indices):
        rest = [l for l in indices[pos+1:]
                if np.allclose(candidate[k] @ candidate[l]
                               + candidate[l] @ candidate[k], 0)]
        if len(chosen) + 1 + len(rest) < 7:
            continue
        found = clique(chosen + [k], rest)
        if found is not None:
            return found
    return None

idx = clique([], list(range(len(candidate))))
e8 = np.eye(8)
o8 = np.zeros((8, 8))
gamma = [np.block([[o8, candidate[k]], [-candidate[k], o8]]) for k in idx]
gamma += [np.block([[o8, e8], [e8, o8]]), np.block([[e8, o8], [o8, -e8]])]
assert max(np.linalg.norm(a @ b + b @ a - (2*np.eye(16) if i == k else 0))
           for i, a in enumerate(gamma) for k, b in enumerate(gamma)) < 1e-12

def real(a):
    return np.block([[a.real, -a.imag], [a.imag, a.real]])

def run(eps):
    rng = np.random.default_rng(31)
    aa = []
    bb = []
    for i in range(9):
        raw = rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2))
        ai = eps*(raw+raw.conj().T)/2
        if i == 8:
            ai += np.diag([1., 1.3])
        aa.append(ai)
        bb.append(np.array([[0.03*rng.normal()]]))
    delta = [a-b[0, 0]*np.eye(2) for a, b in zip(aa, bb)]
    plus = [a+b[0, 0]*np.eye(2) for a, b in zip(aa, bb)]
    kk = [real(-1j*d) for d in delta]
    lr = np.hstack([real(l) for l in plus])
    vr = np.vstack([-k for k in kk])
    _, _, vh = np.linalg.svd(lr, full_matrices=True)
    frame = vh[4:].T
    lift = (np.eye(36)-lr.T @ np.linalg.inv((lr@vr).T) @ vr.T) @ frame
    ef = [frame[4*i:4*i+4] for i in range(9)]
    lf = [lift[4*i:4*i+4] for i in range(9)]
    pairs = [(i, k) for i in range(9) for k in range(i+1, 9)]
    curl = [kk[i] @ ef[k]-kk[k] @ ef[i] for i, k in pairs]
    f_direct = np.zeros((64, 64))
    for beta in range(16):
        am = sum(np.kron(g[:, beta:beta+1], l) for g, l in zip(gamma, lf))
        bm = -sum(np.kron((gamma[i]@gamma[k])[:, beta:beta+1], c)
                  for (i, k), c in zip(pairs, curl))
        f_direct += (am @ bm.T-bm @ am.T)/16
    dc = sum(np.kron(g, d) for g, d in zip(gamma, delta))
    lam = sum(np.kron(g, l) for g, l in zip(gamma, plus))
    tt = sum(l @ d for l, d in zip(plus, delta))
    cc = sum(np.kron(gamma[i]@gamma[k], delta[i]@delta[k]-delta[k]@delta[i])
             for i, k in pairs)
    ti = np.kron(np.eye(16), np.linalg.inv(tt))
    deff = dc-(lam @ ti @ cc+cc @ ti @ lam)/16
    f_formula = np.block([[real(-1j*deff[2*i:2*i+2, 2*k:2*k+2])
                           for k in range(16)] for i in range(16)])
    gmat = lift.T @ lift
    hmat = sum(c.T @ c for c in curl)
    ge, gu = np.linalg.eigh(gmat)
    gs = (gu*np.sqrt(ge)) @ gu.T
    frequencies = np.sqrt(np.linalg.eigvalsh(gs @ hmat @ gs))
    ev = np.linalg.eigvalsh(deff)
    print({"eps": eps, "formula_error": float(np.linalg.norm(f_direct-f_formula)),
           "min_boson": float(frequencies.min()), "min_fermion": float(abs(ev).min()),
           "signature": int(np.count_nonzero(ev>0)-np.count_nonzero(ev<0)),
           "ground_energy": float((frequencies.sum()-abs(ev).sum())/2)})

run(0)
run(0.0001)
run(0.01)
