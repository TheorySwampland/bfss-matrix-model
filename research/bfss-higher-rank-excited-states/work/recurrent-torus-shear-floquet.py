"""Batch-053 diagnostic of the NEW actual shear spectator equation only.

Run with uv run --with numpy --with scipy python <this-file>.
Accepted numerical constants are inputs, not recomputed enclosures.
The output is a numerical diagnostic, not a validated Floquet theorem.
"""

import numpy as np
from scipy.integrate import solve_ivp


MU = 0.4569465810444636253749208669870230595347
KAPPA = 0.7266024339384262184495798192579343197042
BETA = (KAPPA - 4 / 7) / 4
K = 12 * MU**2 / 25
NU = np.sqrt(1 + BETA / K) - 1
ALPHA = np.sqrt(NU) / 2
OMEGA_B = np.sqrt(2 * K * NU * (1 + NU))
E0 = np.diag([1, 1, -2]) / np.sqrt(6)
E2C = np.diag([1, -1, 0]) / np.sqrt(2)
E2S = np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]]) / np.sqrt(2)
E1C = np.array([[0, 0, 1], [0, 0, 0], [1, 0, 0]]) / np.sqrt(2)
E1S = np.array([[0, 0, 0], [0, 0, 1], [0, 1, 0]]) / np.sqrt(2)
BASIS = np.array([E0, E2C, E2S, E1C, E1S])
E = ALPHA * E2C + np.sqrt(1 - ALPHA**2) * E0
F = E2S


def hessian(theta):
    """Mass-one shear Hessian A_s at |B|=1; s''(t)=-A_s s(t)."""
    b = np.cos(theta) * E + np.sin(theta) * F
    b2 = b @ b
    coordinates = np.einsum("aij,ij->a", BASIS, b)
    jordan = np.array([[np.trace(x @ (b2 @ y + y @ b2)) / 2
                        for y in BASIS] for x in BASIS])
    return ((2 - KAPPA / 2) * np.eye(5)
            + (3 * KAPPA - 4) * jordan
            + KAPPA * np.outer(coordinates, coordinates))


def floquet(indices):
    dimension = len(indices)
    zero, identity = np.zeros((dimension, dimension)), np.eye(dimension)

    def rhs(theta, flattened):
        a = -hessian(theta)[np.ix_(indices, indices)] / OMEGA_B**2
        generator = np.block([[zero, identity], [a, zero]])
        return (generator @ flattened.reshape(2 * dimension, 2 * dimension)).ravel()

    solution = solve_ivp(rhs, (0, np.pi), np.eye(2 * dimension).ravel(),
                         method="DOP853", rtol=2e-12, atol=2e-13)
    if not solution.success:
        raise RuntimeError(solution.message)
    monodromy = solution.y[:, -1].reshape(2 * dimension, 2 * dimension)
    eigenvalues = np.linalg.eigvals(monodromy)
    j = np.block([[zero, identity], [-identity, zero]])
    defect = np.linalg.norm(monodromy.T @ j @ monodromy - j)
    return monodromy, eigenvalues, defect, len(solution.t)


np.set_printoptions(precision=12, suppress=True)
constant = (hessian(0) + hessian(np.pi / 2)) / 2
cosine = (hessian(0) - hessian(np.pi / 2)) / 2
sine = hessian(np.pi / 4) - constant
print("Batch 053: actual shear spectator variational equation")
print("Numerical diagnostic only; no rigorous multiplier enclosure.")
print(f"mu = {MU:.15g}; kappa = {KAPPA:.15g}; nu = {NU:.15g}")
print(f"omega_b / sigma = {OMEGA_B:.15g}")
print("A_s(theta) / sigma^2 = A0 + Ac cos(2theta) + As sin(2theta)")
for name, matrix in [("A0", constant), ("Ac", cosine), ("As", sine)]:
    print(name)
    print(matrix)
print("Exact instantaneous bound: kappa sigma^2 I <= A_s(theta).")
for label, indices in [("even: E0,E2c,E2s", [0, 1, 2]),
                       ("odd: E1c,E1s", [3, 4])]:
    matrix, values, defect, nodes = floquet(indices)
    print(f"\nBlock {label}; coefficient period pi in theta")
    print(f"DOP853 accepted nodes: {nodes}; symplectic defect: {defect:.4g}")
    print(f"Monodromy trace: {np.trace(matrix):.12g}")
    print(f"det(monodromy-I): {np.linalg.det(matrix-np.eye(len(matrix))):.12g}")
    for value in sorted(values, key=lambda z: (-abs(z), z.real, z.imag)):
        rate = np.log(abs(value)) * OMEGA_B / np.pi
        print(f"multiplier {value.real:+.12g}{value.imag:+.12g}i"
              f"; real exponent / sigma {rate:+.12g}")
print("\nAll shear phase variables satisfy the linearized physical moment constraint:")
print("the base has s=p_s=0 and the compact group acts block diagonally.")
print("No full c-spectator stability or quantum approximate vector is inferred.")
