# Frozen-fiber cone review

The complete [frozen-fiber obstruction](normal-fiber-cone-obstruction.md), [normal-fiber comparison](normal-fiber-completion.md), [entry](../ENTRY.md), and [problem](../input/problem.md) were read. All seventeen source equations pass this independent audit. The result is a compact-core form counterexample on a fixed frozen fiber, not a negative-energy state of the physical singlet Hamiltonian.

## Exact configuration

The three background root vectors have length two. Direct rootwise scalar products verify \(Y^*\in\mathcal S_D\). The identities

\[
X_2^*=((X_1^*)^2-6\,1)/\sqrt3,
\qquad \det(\lambda1-X_1^*)=\lambda(\lambda-3)(\lambda+3)
\]

give the three joint eigenvalues stated in the source and joint gaps all equal to six. Consequently the complete BFSS fermion minimum at \(RX^*\) is \(-8R(6+6+6)=-144R\). The diagonal parts of \(X_i^*\) are precisely \(D_i\), and \(\operatorname{Tr}(D_iX_j^*)=2\delta_{ij}\). These statements were independently checked by exact symbolic matrix multiplication.

## Restricted Hessian

The old and new two-dimensional Cartan bases have overlap \(1_2/3\). Hence the compression of the new Cartan projection to the old six-dimensional off-diagonal space has eigenvalues eight ninths twice and zero four times. Since the full new-root Hessian equals thirty-six times the complement of the new Cartan projection, each spatial component from three through nine contributes squared frequencies four twice and thirty-six four times.

Independent substitution of the normalized real and imaginary planar root generators gives

\[
G_{\rm real}=16\,1_3-4\mathbf1\mathbf1^{\mathsf T},
\qquad G_{\rm imag}=12vv^{\mathsf T},\quad v=(1,-1,1)^{\mathsf T}.
\]

Their characteristic polynomials are \((z-4)(z-16)^2\) and \(z^2(z-36)\), respectively. Exact symbolic calculation reproduces both matrices. The total forty-eight frequencies are therefore six twenty-nine times, four twice, two fifteen times, and zero twice. Their bosonic zero point at scale \(R\) is exactly \(106R\).

## Complete trial and domain

At ambient rank three the kinetic mass is three. Gaussians of precision \(3R\nu\) give the exact positive-mode oscillator ground energies. The two zero modes of precision three add kinetic energy one half in total. Their inclusion is necessary; no nonexistent spectral gap is assigned to them.

Around \(RY^*\), the full commutator potential is exactly \(\tfrac32\|RL_*z+Q(z)\|^2\). Centered Gaussian parity kills its cubic cross term, and also kills the linear Yukawa fluctuation in a fixed full-fermion ground state. Every fluctuation covariance eigenvalue is at most one sixth for \(R\ge1\), so the Gaussian fourth moment is at most \(48\cdot50/36=200/3\). The elementary estimate \(\|Q(z)\|^2\le2|z|^4\) then bounds the entire remaining quartic energy by two hundred.

All terms of the frozen expression are therefore included in

\[
106R+\tfrac12-144R+200=-38R+\tfrac{401}{2}.
\]

For every fixed \(R\), normalized smooth compact cutoffs converge in the kinetic norm and in all polynomial multiplication expectations. Choosing a cutoff error below one half proves the asserted compact-core bound \(-38R+201\). No global semiboundedness or trace-class realization of the unrestricted frozen operator is needed for this argument.

The comparison scale is \(d/\rho^2=8/(2R)^2=2/R^2\). The linear negative upper bound thus excludes every proposed all-amplitude fixed-fiber lower bound by a nonnegative operator minus a constant times that scale. It is compatible with the exact bosonic lower bound \(H_B(RD)\ge48R\). The failure occurs because the fermions see a second commuting configuration while the bosonic kinetic space remains frozen at the first one.

The source correctly leaves adaptive re-centering, the physical angular and slow geometry, and a global gauge atlas open. In particular it supplies no negative-energy, Gibbs-weight, or thermodynamic conclusion for BFSS. No mathematical correction was needed, and no canonical file was modified by this audit.
