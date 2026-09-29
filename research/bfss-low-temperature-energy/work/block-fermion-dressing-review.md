# Block fermion dressing review

The complete [fermion dressing source](block-fermion-dressing.md), all twenty-seven numbered equations, and the relevant normalization in the [problem](../input/problem.md) were independently checked. The review also uses the complete [canonical connection comparison](two-block-canonical-connection.md) and [canonical heat comparison](two-block-canonical-heat.md).

**Verdict: passed.** The construction is equivariant on the complete internal-coordinate and fast-fermion Hilbert space. It fixes a residual-trivial reference vacuum, bounds the complete dressing derivative by \(110000d/r_0^2\), and proves \(C_{H,{\rm f}}\le17N\mathsf n_{\rm ex}\). There is no vacuum restriction in these estimates. The root reviewer and the independent gram-entropy reviewer subsequently read the complete source and independently passed the same chain.

## Spectral rotation and derivative

The perturbation norm is \(18a\), and the actual spectral gap is at least \(g=r_0-18a\). The two off-diagonal projection blocks satisfy Sylvester equations with denominator \(r_0+g\). Their norms bound the projection difference and give \(9/55\), rather than a weaker estimate with only \(g\) in the denominator.

For \(S=\operatorname{sgn}\mathsf h\) and \(S_0=\operatorname{sgn}\mathsf h_0\), the principal rotation \(U=(SS_0)^{1/2}\) is smooth, maps the negative reference band to the actual one, and has eigenangles smaller than \(1/6\). Thus the adjoint spectrum lies inside the region where the periodic inverse filter is exact. No eigenbasis or spin frame is selected.

The matrix-element formula for \(G_i=[\partial_iP,P]\) has the stated minus sign. Differentiating \(U^2=SS_0\) with the right logarithmic derivative gives

\[
(1+\operatorname{Ad}_U)(\partial_iU)U^*
=(\partial_iS)S=2G_i.
\]

Both Fourier estimates were recalculated. The nonperiodic filter satisfies
\(\|f\|_2^2=\|f'\|_2^2=8/3\), with the source's \(1/(2\pi)\) transform convention. Scaling therefore gives \(\|\widehat f_g\|_1\le\sqrt{2/3}/g\). The periodic filter has coefficient variation at most

\[
\left[\pi\coth\pi
\left(\frac32+\frac12(1+4/\pi)^2\right)\right]^{1/2}
<3.589<4.
\]

Consequently the total common-conjugation variation is at most \(4\sqrt{2/3}/g\). Every conjugation is the same for all internal derivative indices. Second quantization preserves that common-conjugation structure and commutes with the internal Clifford coefficients. This justifies its use in the Clifford contraction without estimating the distance of the many-body unitary from the identity.

## Clifford and color contraction

The exterior-Fock estimate \(C_2\le nl(n+l)/4\) follows from the occupation variance bound and the explicit \(SU(n)\) Weyl vector in the Hilbert–Schmidt normalization. For one adjoint Majorana species, the spin weights lie in the Weyl polytope with highest dominant weight bounded by \(\rho\); hence its Casimir is at most \(3\|\rho\|^2=n(n^2-1)/4\).

For a fixed spatial index the exact CAR identity is

\[
T_{\alpha I}^2
=\frac12\sum_aJ_{I,a}^2-\sum_aQ_aJ_{0,a}.
\]

The minus sign and the factor \(1/2\) are consistent with \(\{c_a,c_b\}=\delta_{ab}\). The left and right block contributions anticommute: their internal Majoranas anticommute, and their cross color currents commute because the same spatial Clifford matrix squares to one. Their squares therefore add before the spatial Cauchy–Schwarz estimate.

The constants in the source follow in sequence:

\[
\|T_{\alpha I}^{\rm total}\|^2\le65Nd,\qquad
9\cdot9\cdot65=5265,
\]

\[
\frac{32}{3}\,5265=56160,\qquad
56160\left(\frac{32}{23}\right)^2
<108711<110000.
\]

These bounds act on the entire internal and cross Clifford space. They do not use a state-dependent occupation estimate.

## Vacuum and charge

The normal-ordered residual action is
\(\det_{\mathcal W}(R_k)^{-8}\Lambda(1_{16}\otimes R_k)\).
The filled negative reference band is eight copies of \(\mathcal W\), so its determinant character cancels this prefactor exactly, including the relative central \(U(1)\). The excitation representation is therefore
\(\Lambda(8\mathcal W\oplus8\mathcal W^*)\) with trivial vacuum.

On the \(p\)-excitation sector, the two semisimple Casimirs contribute at most \((9N-2)p\). The relative central generator has charge magnitude \(\sqrt{N/h}\); the imbalance is bounded by both \(p\) and \(8h\), so its square contributes at most \(8Np\). This proves the slightly stronger intermediate bound \((17N-2)p\), and hence the displayed \(17Np\).

The dressing intertwines the combined residual action on the internal coordinate and fast fiber. It is not asserted to commute with the fiber action while the internal coordinate is held fixed. This distinction is essential for retaining the physical Gauss constraint.

## Complete internal form and scope

The introduced internal connection is the derivative of the full unitary dressing and is pure gauge. The dressing commutes with the internal Clifford coefficients, superpotential, and scalar mass. Comparing the complete supercharge squares therefore retains one half of the canonical internal Hamiltonian and pays the already established scalar derivative bound. It does not estimate an isolated signed Yukawa fraction or introduce an additional curvature term.

Smooth finite-dimensional multiplication preserves the local Dirichlet form domain; the uniform derivative estimate supplies the stated closure. Center derivatives are deliberately retained for a later unitary-connection heat argument. The global determinant-line statement is also correct: the stabilizer \(\operatorname{Spin}(8)\) acts with determinant one on the negative eight-dimensional spin space, although that rank-eight vector bundle itself need not be trivial.

The source proves a fermionic ingredient, not a physical tube heat estimate by itself. Bosonic squeezing, the center connection, residual projection, and the comparison-domain enlargement require the separate combined argument.
