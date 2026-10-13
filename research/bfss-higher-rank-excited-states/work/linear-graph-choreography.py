# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""A floating-point classical graph-model pilot, not a BFSS eigenvalue solver.

Run: uv run <this file> > linear-graph-choreography-result.json
Newtonian seed: Chenciner--Montgomery, arXiv:math/0011268, Figure 1.
Continuation uses V_alpha=sum(r**alpha/alpha), with log(r) at alpha=0.
Only alpha=1 is the occupied-triangle graph potential used in this unit.
"""
import json
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import null_space
from scipy.optimize import least_squares

PAIRS = [(0, 1), (0, 2), (1, 2)]

def initial(z):
    a, b, _ = z
    return np.array([[-1., 0.], [1., 0.], [0., 0.], [a, b], [a, b], [-2*a, -2*b]]).ravel()

def rhs(_, y, alpha):
    x, v = y[:6].reshape(3, 2), y[6:].reshape(3, 2)
    acc = np.zeros((3, 2))
    for i, j in PAIRS:
        d = x[j]-x[i]
        f = np.dot(d, d)**((alpha-2)/2)*d
        acc[i] += f
        acc[j] -= f
    return np.r_[v.ravel(), acc.ravel()]

def solve(z, alpha, rtol=3e-11, dense=False):
    return solve_ivp(rhs, (0, z[2]), initial(z), args=(alpha,), method="DOP853", rtol=rtol, atol=rtol*.02, dense_output=dense)

e = np.array([.97000436, -.24308753])
v = np.array([.466203685, .43236573])
z = np.array([v@e, v@np.array([-e[1], e[0]]), 6.32591398/3])
y = solve(z, -1).y[:, -1].reshape(2, 3, 2)
y0 = initial(z).reshape(2, 3, 2)
perms = [[1, 2, 0], [2, 0, 1]]
perm = min(perms, key=lambda p: np.linalg.norm(y-y0[:, p]))
rows = []
for alpha in np.linspace(-1, 1, 21):
    def residual(z):
        return (solve(z, alpha).y[:, -1].reshape(2, 3, 2)-initial(z).reshape(2, 3, 2)[:, perm]).ravel()
    fit = least_squares(residual, z, bounds=([.05, .05, .1], [3, 3, 8]), xtol=3e-12, ftol=3e-12, gtol=3e-12, max_nfev=60, diff_step=1e-5)
    z = fit.x
    row = dict(alpha=float(alpha), z=z.tolist(), residual=float(np.linalg.norm(fit.fun)), success=bool(fit.success), nfev=fit.nfev)
    rows.append(row)
    print(json.dumps(row), file=sys.stderr, flush=True)
    if row['residual'] > 1e-6:
        break

# Refine the endpoint at the stricter tolerance, then propagate the same orbit
# and its variational equation at both tolerances. No interval enclosure.
def final_residual(z):
    return (solve(z, 1, rtol=2e-13).y[:, -1].reshape(2, 3, 2)-initial(z).reshape(2, 3, 2)[:, perm]).ravel()

fit = least_squares(final_residual, z, xtol=2e-14, ftol=2e-14, gtol=2e-14,
                    max_nfev=30, diff_step=1e-5)
z = fit.x
period = 3*z[2]
# Orthonormal Jacobi columns remove the center of mass exactly.
u = np.array([[1/np.sqrt(2), 1/np.sqrt(6)], [-1/np.sqrt(2), 1/np.sqrt(6)], [0., -2/np.sqrt(6)]])
basis = np.kron(u, np.eye(2))
y0 = initial(z)
w0 = np.r_[basis.T@y0[:6], basis.T@y0[6:]]
j = np.block([[np.zeros((4, 4)), np.eye(4)], [-np.eye(4), np.zeros((4, 4))]])
rotation = np.kron(np.eye(2), np.array([[0., -1.], [1., 0.]]))
tangent = np.r_[rotation@w0[:4], rotation@w0[4:]]
moment_gradient = -j@tangent
# Linear angular-momentum constraint and rotation tangent removed by an
# orthogonal representative of the quotient. The resulting form is omega_red.
reduction = null_space(np.vstack([moment_gradient, tangent]))
omega_red = reduction.T@j@reduction

def variational_rhs(_, state):
    w, mon = state[:8], state[8:].reshape(8, 8)
    x, vel = (basis@w[:4]).reshape(3, 2), (basis@w[4:]).reshape(3, 2)
    acceleration = np.zeros((3, 2))
    linear = np.zeros((6, 6))
    for i, k in PAIRS:
        d = x[k]-x[i]
        r = np.linalg.norm(d)
        f = d/r
        acceleration[i] += f
        acceleration[k] -= f
        block = np.eye(2)/r-np.outer(d, d)/r**3
        si, sk = slice(2*i, 2*i+2), slice(2*k, 2*k+2)
        linear[si, si] -= block
        linear[sk, sk] -= block
        linear[si, sk] += block
        linear[sk, si] += block
    a = np.block([[np.zeros((4, 4)), np.eye(4)], [basis.T@linear@basis, np.zeros((4, 4))]])
    return np.r_[w[4:], basis.T@acceleration.ravel(), (a@mon).ravel()]

flow = variational_rhs(0., np.r_[w0, np.eye(8).ravel()])[:8]
energy_gradient = -j@flow
section = null_space(np.vstack([moment_gradient, energy_gradient, tangent, flow]))
omega_section = section.T@j@section

runs = []
for tolerance in [2e-11, 2e-13]:
    sol = solve_ivp(variational_rhs, (0, period), np.r_[w0, np.eye(8).ravel()],
                    method="DOP853", rtol=tolerance, atol=tolerance*.02,
                    dense_output=True)
    sample = sol.sol(np.linspace(0, period, 6001))[:8]
    x = (basis@sample[:4]).reshape(3, 2, -1)
    velocity = (basis@sample[4:]).reshape(3, 2, -1)
    distances = np.array([np.linalg.norm(x[i]-x[k], axis=0) for i, k in PAIRS])
    energy = .5*np.sum(velocity**2, axis=(0, 1))+np.sum(distances, axis=0)
    angular = np.sum(x[:, 0]*velocity[:, 1]-x[:, 1]*velocity[:, 0], axis=0)
    mon = sol.y[8:, -1].reshape(8, 8)
    red = reduction.T@mon@reduction
    poincare = section.T@mon@section
    eig = np.linalg.eigvals(red)
    eig = sorted(eig, key=lambda value:(float(np.angle(value)), float(abs(value))))
    transverse_eig = sorted(np.linalg.eigvals(poincare), key=lambda value: float(np.angle(value)))
    # d(distance)/dt is bounded by 2 sqrt(2 E_max). This gives a mesh-to-curve
    # bound if the numerical curve were exact; integration error is not enclosed.
    mesh_bound = 2*np.sqrt(2*np.max(energy))*period/(2*6000)
    runs.append(dict(rtol=tolerance, success=bool(sol.success), nfev=sol.nfev,
        return_residual=float(np.linalg.norm(sol.y[:8, -1]-w0)),
        sampled_min_pair_distance=float(np.min(distances)),
        mesh_distance_loss_bound=float(mesh_bound),
        sampled_max_energy_drift=float(np.max(abs(energy-energy[0]))),
        sampled_max_angular_momentum=float(np.max(abs(angular))),
        full_symplectic_defect=float(np.linalg.norm(mon.T@j@mon-j)),
        reduced_symplectic_defect=float(np.linalg.norm(red.T@omega_red@red-omega_red)),
        moment_constraint_defect=float(np.linalg.norm(moment_gradient@mon-moment_gradient)),
        reduced_multiplier=[[float(e.real), float(e.imag)] for e in eig],
        reduced_max_multiplier_modulus=float(max(abs(e) for e in eig)),
        transverse_multiplier=[[float(e.real), float(e.imag)] for e in transverse_eig],
        transverse_modulus_error=float(max(abs(abs(e)-1) for e in transverse_eig)),
        transverse_symplectic_defect=float(np.linalg.norm(poincare.T@omega_section@poincare-omega_section))))

print(json.dumps(dict(scope="Floating-point classical occupied-triangle model; no rigorous orbit or BFSS spectral conclusion",
    source="https://arxiv.org/abs/math/0011268", alpha_target=1.,
    cyclic_permutation=perm, continuation=rows, final_fit_success=bool(fit.success),
    final_third_period_residual=float(np.linalg.norm(fit.fun)),
    initial_parameter=z.tolist(), period=float(period),
    energy=float(.5*np.sum(y0[6:]**2)+4), reduced_dimension=6, transverse_dimension=4,
    run=runs), indent=2))
