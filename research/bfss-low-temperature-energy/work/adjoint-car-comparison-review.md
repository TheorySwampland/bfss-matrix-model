# Adjoint CAR comparison review

The complete [adjoint CAR source](adjoint-car-comparison.md), all fourteen equations, and the normalization in the [problem](../input/problem.md) were independently checked. The complete entry and the multiplicity convention in the [Gauss heat theorem](two-block-gauss-heat.md) were read.

**Verdict: passed.** The map from the actual singlet space into sixteen copies of the adjoint multiplicity space is isometric and has exact compressed Hamiltonian \(H_0-F/(4d_n)\). It proves

\[
Z_{\rm adj}(u)\ge\frac1{16}e^{-18uM}Z_0(u)
\]

on the stated bounded-amplitude domain. This is the lower direction. It does not provide the charged-to-singlet upper bound.

## Isometry and representation dimension

The adjoint representation is real and self-dual. For a singlet vector, covariance of the Majoranas makes \(\sum_a e_a\otimes\psi_\alpha^a\phi\) an invariant tensor. Its squared norm is

\[
\sum_a\|\psi_\alpha^a\phi\|^2=\frac{d_n}{2}\|\phi\|^2.
\]

Summing sixteen spin indices and dividing by \(8d_n\) proves the exact isometry. The invariant line in \(V_{\rm adj}\otimes V_{\rm adj}\) is normalized inside the tensor-product Hilbert space. Consequently the target trace is sixteen times the adjoint multiplicity trace, not sixteen times the full isotypic trace. There is no hidden factor \(d_n\).

## Clifford compression

For \(D=16d_n\) Majoranas normalized by \(\psi_p^2=1/2\), the monomial calculation gives

\[
\sum_p\psi_p(\psi_r\psi_s)\psi_p
=\left(\frac{D-2}{2}-1\right)\psi_r\psi_s
=\left(\frac D2-2\right)\psi_r\psi_s
\qquad(r\ne s).
\]

The Yukawa operator is a homogeneous Clifford quadratic with no scalar part. Its coefficients can depend on the internal coordinate without affecting this identity. The kinetic, quartic, and scalar mass terms commute with the constant fermion matrices. Thus summing \(\psi_pH\psi_p\) gives \(8d_nH-2F\), proving the exact compression and preserving the ambient coefficient \(1/(2N)\).

The pointwise root calculation gives \(\|F_I\|=8\sum_{a<b}|\lambda_a-\lambda_b|\). Equivalently, the quadratic-Majorana formula has factor \(1/4\) times the trace norm on the full real one-particle space; every positive color root contributes \(32|\lambda_a-\lambda_b|\) to that trace norm. Summing nine directions yields \(\|F\|\le72Md_n\), and division by \(4d_n\) gives the rank-independent allowance \(18M\).

## Form and spectral direction

Constant Majorana multiplication preserves the Dirichlet Sobolev domain. All potentials are bounded on the amplitude domain, so the compact-core identity extends to the Dirichlet forms. The image of the isometry need not reduce the target operator.

An \(E\)-spectral subspace of the singlet operator maps isometrically to a target subspace whose Rayleigh quotients are at most \(E+18M\). Min–max therefore gives

\[
\mathcal N_0(E)\le16\,\mathcal N_{\rm adj}(E+18M).
\]

The target's ordered eigenvalues are bounded above by the singlet eigenvalues plus the allowance. Their Boltzmann weights consequently give the stated lower bound for \(Z_{\rm adj}\). The source keeps this direction explicit.

The amplitude condition makes the coordinate domain bounded, so all Dirichlet heat traces are finite even at zero mass. Neither parity invariance nor an internal singlet restriction on the target is used.

## Reverse-frame obstruction

The Gram matrix of the sixteen reverse contractions is exactly \(\sum_\alpha\psi_\alpha^a\psi_\alpha^b\). Only its diagonal is the scalar eight. Its off-diagonal Clifford terms cannot be omitted. The dimension comparison proves a nonzero pointwise kernel when \(d_n>16\).

The stronger representation obstruction also passes for every \(n\ge2\). Choose a highest weight in the finite fermion representation maximizing its pairing with the Weyl vector. Tensoring it with the highest-root vector in the adjoint produces the Cartan-product type with highest weight increased by the highest root. That new type cannot occur in the original fermion space, so every constant equivariant contraction into any number of copies of that space kills it.

The common kernel is invariant under the gauge group and has trivial central action. Generic nine-tuples have only the center as simultaneous stabilizer, and every nonempty open domain intersects that regular set. A local gauge slice therefore realizes the kernel as a nonzero associated bundle on actual configurations. Compactly supported slice sections extend equivariantly along the compact orbit and then by zero to the Dirichlet core. This verifies the claimed obstruction on smooth physical charged sections.

No low-energy estimate is assigned to those kernel sections. The obstruction concerns the specified constant-fermion contraction family and leaves coordinate-dependent or derivative constructions open.

## Scope and check

The result is an exact actual BFSS compression and a bounded-domain adjoint lower comparison. It complements, but does not invert, the separate [bounded charged-to-singlet upper comparison](bounded-charge-singlet.md). It does not establish a global thermal comparison or the prescribed ordered limits.

Equation order, multiplicity factors, local links, delimiters, whitespace, and raw control bytes were checked.
