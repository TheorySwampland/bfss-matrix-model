"""Batch-049 diagnostic for an actual zero-charge scalar recurrent torus.

Run with:
  uv run --with numpy --with scipy python <this-file>

Inputs are the accepted pure-a, mixed a^2 b^2, and Gram quartic formulas.
This script does not rerun their certificates. The constants below are the
previously recorded numerical values, not new rigorous enclosures. DOP853
Floquet multipliers are exploratory numerical results, not interval proofs.
All five unused spatial copies have the same full 5-coordinate variational
equation. Their 3+2 splitting is exact for the stated color plane.
"""

import numpy as np
from scipy.integrate import solve_ivp


MU = 0.4569465810444636253749208669870230595347
KAPPA = 0.7266024339384262184495798192579343197042
BETA = (KAPPA - 4 / 7) / 4
K = 12 * MU**2 / 25
NU = np.sqrt(1 + BETA / K) - 1
ALPHA = np.sqrt(NU) / 2
TAU = 3 * KAPPA / 2 + 2 / 7
OMEGA_A = np.sqrt(2 * K * (1 + NU))
OMEGA_B = np.sqrt(NU) * OMEGA_A

# Trace-orthonormal real spin-two basis, with L_z E_2c = 2 E_2s.
E_0 = np.diag([1, 1, -2]) / np.sqrt(6)
E_2C = np.diag([1, -1, 0]) / np.sqrt(2)
E_2S = np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]]) / np.sqrt(2)
E_1C = np.array([[0, 0, 1], [0, 0, 0], [1, 0, 0]]) / np.sqrt(2)
E_1S = np.array([[0, 0, 0], [0, 0, 1], [0, 1, 0]]) / np.sqrt(2)
BASIS = np.array([E_0, E_2C, E_2S, E_1C, E_1S])
E = ALPHA * E_2C + np.sqrt(1 - ALPHA**2) * E_0
F = E_2S


def acceleration(theta):
    """Return d^2 Z/d theta^2 = A(theta) Z, theta = omega_b t, |B|=1."""
    b = np.cos(theta) * E + np.sin(theta) * F
    c = b @ b - np.eye(3) / 3
    bv = np.einsum("aij,ij->a", BASIS, b)
    jordan = np.array(
        [[np.trace(x @ (c @ y + y @ c)) / 2 for y in BASIS] for x in BASIS]
    )
    gram_l = -2 * np.outer(bv, bv) / 7 + 2 * np.eye(5) / 21 + TAU * jordan
    return (-2 * gram_l + 2 * K * NU * np.eye(5)) / OMEGA_B**2


def floquet(indices):
    dimension = len(indices)
    zero = np.zeros((dimension, dimension))
    identity = np.eye(dimension)

    def rhs(theta, flattened):
        a = acceleration(theta)[np.ix_(indices, indices)]
        generator = np.block([[zero, identity], [a, zero]])
        return (generator @ flattened.reshape(2 * dimension, 2 * dimension)).ravel()

    solution = solve_ivp(
        rhs,
        (0, np.pi),
        np.eye(2 * dimension).ravel(),
        method="DOP853",
        rtol=2e-12,
        atol=2e-13,
    )
    if not solution.success:
        raise RuntimeError(solution.message)
    monodromy = solution.y[:, -1].reshape(2 * dimension, 2 * dimension)
    values = np.linalg.eigvals(monodromy)
    values = values[np.argsort(-np.abs(values))]
    symplectic = np.block([[zero, identity], [-identity, zero]])
    defect = np.linalg.norm(monodromy.T @ symplectic @ monodromy - symplectic)
    return monodromy, values, defect, len(solution.t)


print("Batch 049: actual zero-energy, zero-charge recurrent torus")
print("The Floquet result below is numerical, not interval certified.")
for name, value in (
    ("mu", MU),
    ("kappa", KAPPA),
    ("beta", BETA),
    ("k=12 mu^2/25", K),
    ("nu=|a/sqrt(3mu)|^2/|B|^2", NU),
    ("alpha=sqrt(nu)/2", ALPHA),
    ("omega_a / |B|", OMEGA_A),
    ("omega_b / |B|", OMEGA_B),
    ("<F,L_z E>=omega_b/omega_a", 2 * ALPHA),
):
    print(f"{name}: {value:.15g}")

radial = 4 * K * np.array(
    [[-(3 * NU + 2), -np.sqrt(NU)], [np.sqrt(NU), -NU * (3 * NU + 4)]]
)
print("Fixed-angular-momentum radial acceleration eigenvalues:")
print(np.linalg.eigvals(radial))
print("Fixed-angular-momentum radial frequencies / |B|:")
print(np.sqrt(-np.linalg.eigvals(radial)))

for label, indices in (
    ("color span(E_0,E_2c,E_2s)", [0, 1, 2]),
    ("color span(E_1c,E_1s)", [3, 4]),
):
    monodromy, multipliers, defect, steps = floquet(indices)
    print(f"\nUnused-spatial block: {label}")
    print(f"Coefficient period: pi in theta, {np.pi / OMEGA_B:.12g} at |B|=1")
    print(f"DOP853 accepted time nodes: {steps}")
    print(f"Monodromy trace: {np.trace(monodromy):.12g}")
    print(f"Numerical symplectic defect (Frobenius): {defect:.4g}")
    for multiplier in multipliers:
        rate = np.log(abs(multiplier)) * OMEGA_B / np.pi
        print(
            f"multiplier {multiplier.real:+.12g}{multiplier.imag:+.12g}i"
            f"; real exponent / |B| {rate:+.12g}"
        )

print("\nInterpretation: 3 numerical hyperbolic pairs in each unused spatial copy.")
print("There are 5 copies, giving 15 numerical hyperbolic pairs in full scalar dynamics.")
print("The exact spatial-orbit solution B(t) has multiplier -1; its numerical")
print("double multiplier may split slightly because the monodromy is ill conditioned.")
print("A non-unit Floquet mode has zero linearized physical moment map:")
print("the SO(6) charge is the conserved Wronskian with anti-periodic B(t),")
print("and the SO(3) charge vanishes by orthogonality of the spatial copies.")
print("No quantum reducing subspace, fermion compression, or Weyl sequence is inferred.")
