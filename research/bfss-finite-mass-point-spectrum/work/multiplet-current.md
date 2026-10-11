# Current of a positive multiplet

## Result

For the simultaneous sixteen-supercharge equation, two natural current contractions can be evaluated exactly in BFSS. The scalar trace of each supercharge current vanishes pointwise in a parity-homogeneous multiplet basis. The Clifford-weighted sum of those currents is the ordinary Schrödinger probability current plus an antisymmetric derivative term, which has zero flux through every closed surface. The contracted supercharge virial identity is exactly the usual BFSS virial identity.

These calculations identify why these particular uses of all sixteen charges provide no extra positive Rellich term. They do not exclude a different estimate using further dynamical information. The complete local multiplet equation and its finite-order compatibility are developed in [Multiplet equation](multiplet-equation.md).

## Convention

Let \(j=(I,A)\) run over the \(D=9(N^2-1)\) real bosonic coordinates. Write the canonical real BFSS charges as

$$
Q_\alpha=-iA_{\alpha j}\partial_j+B_\alpha(x),
\qquad
A_{\alpha,(I,A)}=\sum_\beta\Gamma^I_{\alpha\beta}\psi_\beta^A.
\tag{1}
$$

The matrices \(A_{\alpha j}\) are constant and Hermitian. Each \(B_\alpha\) is a Hermitian quadratic multiplier, linear in the physical fermions and with a rank-two spatial gamma matrix. Both terms are odd under physical fermion parity. On gauge invariants, \(Q_\alpha^2=h_N\).

Let \(\Phi(x)\) be a matrix with 256 columns in the physical fermion space and suppose

$$
Q_\alpha\Phi=\sqrt E\,\Phi\gamma_\alpha,
\qquad
\{\gamma_\alpha,\gamma_\beta\}=2\delta_{\alpha\beta},
\qquad E>0.
\tag{2}
$$

The \(\gamma_\alpha\) act on the column index and are Hermitian; they are distinct from the 16-dimensional spatial matrices \(\Gamma^I\). Set

$$
\rho=\Phi^*\Phi,
\qquad w=\operatorname{tr}_{256}\rho.
\tag{3}
$$

All local identities below hold on smooth local solutions and hence distributionally whenever local elliptic regularity permits the indicated products. For global eigenvectors the closed charge domains and local regularity are supplied by the accepted [charge-domain lemma](../input/openai/threshold-bound-state/sections/02-algebra.tex), `lem:domains`. The current calculations do not require a finite global radius moment.

## Matrix current and parity

Define

$$
J_{\alpha j}=\Phi^*A_{\alpha j}\Phi.
\tag{4}
$$

Equation (2) and its adjoint give the exact sign convention

$$
\boxed{
\partial_jJ_{\alpha j}
=i\sqrt E\,(\rho\gamma_\alpha-\gamma_\alpha\rho).
}
\tag{5}
$$

The potential terms cancel because \(B_\alpha\) is Hermitian. Thus \(\partial_j\operatorname{tr}J_{\alpha j}=0\), but for a complete parity-homogeneous multiplet this scalar current is even simpler:

$$
\boxed{\operatorname{tr}J_{\alpha j}=0\quad\text{pointwise}.}
\tag{6}
$$

Indeed one can choose the columns \(\phi_s\) to have definite physical fermion parity. Every \(A_{\alpha j}\) reverses it, so \(\langle\phi_s(x),A_{\alpha j}\phi_s(x)\rangle=0\) pointwise, for every column separately. Such a basis exists because physical parity anticommutes with the sixteen charges. On an irreducible Clifford factor it agrees, up to the parity of the multiplicity factor, with the product of the sixteen right gamma matrices.

The off-diagonal matrix current need not vanish. Equation (5) does not force the local Gram matrix \(\rho(x)\) to be a scalar matrix. Its spatial integral is scalar when the columns form a normalized irreducible multiplet, which is a different assertion.

## Clifford-weighted current

A natural even contraction is

$$
K_j=\sum_{\alpha=1}^{16}
\operatorname{tr}\bigl(\gamma_\alpha J_{\alpha j}\bigr).
\tag{7}
$$

Each term has zero divergence by (5) and cyclicity of the column trace. Define the ordinary probability current and an antisymmetric tensor by

$$
j_j^{\mathrm{Sch}}=\operatorname{Im}\operatorname{tr}(\Phi^*\partial_j\Phi),
\qquad
C_{\ell j}=\frac12\sum_\alpha[A_{\alpha\ell},A_{\alpha j}],
\qquad
M_{\ell j}=\operatorname{tr}(\Phi^*iC_{\ell j}\Phi).
\tag{8}
$$

Here \(C_{\ell j}\) is constant and anti-Hermitian, while \(M_{\ell j}\) is real and antisymmetric in \(\ell,j\). Then

$$
\boxed{
\sqrt E\,K_j
=8j_j^{\mathrm{Sch}}+\frac12\partial_\ell M_{\ell j}.
}
\tag{9}
$$

Two BFSS identities prove the formula. First, the constant charge symbol obeys

$$
\{A_{\alpha\ell},A_{\alpha j}\}=\delta_{\ell j}\mathbf1,
\qquad
\sum_\alpha A_{\alpha\ell}A_{\alpha j}
=8\delta_{\ell j}\mathbf1+C_{\ell j}.
\tag{10}
$$

Second, the sum of potential anticommutators vanishes:

$$
\sum_\alpha\{B_\alpha(x),A_{\alpha j}\}=0.
\tag{11}
$$

For (11), the fermionic CAR reduce the anticommutator to a scalar color-coordinate coefficient times the spinor contraction between the rank-one kinetic gamma matrix and the rank-two potential gamma matrix. The spinor sum is \(\operatorname{Tr}_{16}(\Gamma^I\Gamma^{KL})=0\). Thus (11) is an exact massless BFSS cancellation, rather than an assumption that the interaction is small.

Now use (2) to write

$$
\sqrt E\,K_j
=\operatorname{Re}\sum_\alpha
\operatorname{tr}\bigl((Q_\alpha\Phi)^*A_{\alpha j}\Phi\bigr).
\tag{12}
$$

The symmetric kinetic part in (10) gives \(8j_j^{\mathrm{Sch}}\). The antisymmetric part gives

$$
\operatorname{Re}\operatorname{tr}
\bigl((\partial_\ell\Phi)^*iC_{\ell j}\Phi\bigr)
=\frac12\partial_\ell M_{\ell j},
$$

because \(iC_{\ell j}\) is constant Hermitian. The potential contribution is half the expectation of (11), hence zero. This proves (9).

For a smooth closed surface \(\Sigma\) bounding a regular domain, antisymmetry yields

$$
\boxed{
\int_\Sigma K\cdot n
=\frac8{\sqrt E}\int_\Sigma j^{\mathrm{Sch}}\cdot n.
}
\tag{13}
$$

The extra term has zero flux since \(\partial_j\partial_\ell M_{\ell j}=0\). The same conclusion holds with smooth compactly supported gradient multipliers, whose symmetric Hessian annihilates \(M\). Thus this sixteen-charge contraction changes neither the total outward probability flux nor its sign. An outgoing-wave or radiation uniqueness argument would require additional information.

## Virial contraction

On a common core, every admissible multiplier or first-order generator \(A\) satisfies the operator identity

$$
\boxed{
\sum_\alpha\{Q_\alpha,i[Q_\alpha,A]\}
=16i[h_N,A].
}
\tag{14}
$$

It is the algebraic identity \(\{Q,[Q,A]\}=[Q^2,A]\) summed over charges. For the symmetric dilation generator \(D_x=(x\cdot p+p\cdot x)/2\), write \(Q_\alpha=T_\alpha+B_\alpha\). Homogeneity gives

$$
i[Q_\alpha,D_x]=T_\alpha-2B_\alpha.
$$

The actual BFSS spinor sums are

$$
\sum_\alpha T_\alpha^2=16K,
\qquad
\sum_\alpha B_\alpha^2=16V,
\qquad
\sum_\alpha\{T_\alpha,B_\alpha\}=16F,
\tag{15}
$$

where \(K=-\Delta/2\), \(V\) is the quartic potential, and \(F\) is the linear Yukawa multiplier. Consequently (14) is precisely

$$
\sum_\alpha\{Q_\alpha,T_\alpha-2B_\alpha\}
=16(2K-4V-F).
\tag{16}
$$

The local version with a cut-off dilation has exactly the corresponding ordinary Hamiltonian commutator, including its cutoff terms. Removing the cutoff still needs the usual domain or tail control; the supercharge rewriting does not remove that requirement. It adds no positive term to the virial expression already considered in [Virial radius bound](virial-radius.md).

## Bochner identity and the fast cancellation

Since every column solves \(h_N\phi_s=E\phi_s\), the scalar density satisfies

$$
\boxed{
\Delta w
=2\|\nabla\Phi\|_{\mathrm{HS}}^2
 +4(V-E)w+4\operatorname{tr}(\Phi^*F\Phi).
}
\tag{17}
$$

Multiplet averaging does not make the last term vanish or become positive. The actual BFSS normal oscillator at a separated scalar-block channel shows the relevant cancellation explicitly. For one real two-dimensional root plane at separation \(r\), the accepted [fast-line calculation](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), `lem:fast-line`, has sixteen real transverse bosonic coordinates. Their oscillator ground energy is \(+8r\). The fast fermion ground vector \(\eta_r\) has Yukawa energy \(-8r\), and this fast ground line is killed by every fast real supercharge.

Tensor it with a complete set of 256 slow relative polarizations. For the frozen channel matrix

$$
\Phi_{\mathrm{ch}}(z,y)
=e^{ik\cdot z}\Omega_r(y)\eta_r\otimes U(k/|k|),
\qquad |k|^2=2E,
$$

the polarization matrix \(U\) is the explicit Clifford intertwiner of [the radiation note](radiative-susy.md). The Yukawa trace is still

$$
\operatorname{tr}(\Phi_{\mathrm{ch}}^*F_{\mathrm{fast}}\Phi_{\mathrm{ch}})
=-8r\,w_{\mathrm{ch}}.
\tag{18}
$$

There is no cancellation of this term among the 256 columns. Instead it cancels the positive transverse oscillator zero-point energy. With \(\Omega_r(y)\propto e^{-r|y|^2/2}\), (17) for this frozen BFSS channel becomes

$$
\Delta_yw_{\mathrm{ch}}
=(4r^2|y|^2-32r)w_{\mathrm{ch}}.
\tag{19}
$$

The slow plane-wave gradient cancels the displayed energy term in (17). At the transverse center the remaining Laplacian is negative even after the complete multiplet trace. This is an exact statement about the BFSS leading channel oscillator, not a proposed exact full-operator eigenvector: the nonleading interactions and changing-center derivatives remain. It establishes the concrete reason that a positivity argument cannot simply discard the Yukawa term on the ground that all superpartners have been included.

## Scope

Equations (6), (9), and (16) exhaust the specific trace-current, Clifford-weighted flux, and contracted virial attempts analyzed here. Equation (18) identifies their actual BFSS channel cancellation. A stronger Rellich estimate would have to use additional control of the reduced channel amplitudes, angular components, or nonleading interactions. None is supplied by these current contractions alone. The deductions have not received a separate independent review.
