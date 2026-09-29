# Normal-fiber supersymmetric comparison

This note proves an exact nonlinear square completion and a rank-uniform heat estimate for the complete fast fiber around a fixed regular commuting BFSS configuration. It keeps the full nine-dimensional root-vector frequencies, the complete cubic and quartic interactions of the normal coordinates, and every fermion state. The operator is a frozen normal-fiber operator derived from the Hamiltonian in [the problem](../input/problem.md). A comparison with the full gauge-singlet trace still requires control of the slow geometry and collision strata.

The key extra input is the dimension-free [Gaussian commutator estimate](gaussian-fast-quartic.md). It converts the positive nonlinear square into a retained fraction of the ordinary oscillator excitation, with an error of order \((N^2-1)/\rho^2\). No scalar mass is used in this estimate.

## Frozen normal fiber

Fix \(N\ge2\), let \(d=N^2-1\), and take a commuting traceless diagonal tuple \(D=(D_1,\ldots,D_9)\). For \(a<b\), put

\[
\Delta_{ab}=(D_{I,b}-D_{I,a})_{I=1}^9,
\qquad
\omega_{ab}=|\Delta_{ab}|,
\qquad
\rho=\min_{a<b}\omega_{ab}>0.
\tag{1}
\]

The real normal space \(\mathcal S_D\) consists of off-diagonal Hermitian tuples \(Y\) with

\[
\Delta_{ab}\cdot Y_{ab}=0
\qquad\text{for every positive root }a<b.
\tag{2}
\]

It has \(16\) real coordinates per positive root, hence dimension \(n_{\rm f}=8N(N-1)\). Coordinates on \(\mathcal S_D\) are orthonormal for \(|Y|^2=\sum_I\operatorname{Tr}Y_I^2\). In particular, the norm of one complex root coordinate is \(\sqrt2\) times the norm of its raw off-diagonal matrix entries.

Use the real Hilbert space of anti-Hermitian matrix-valued two-forms, with norm \(\sum_{I<J}\|C_{IJ}\|_{\rm HS}^2\), and define

\[
(L_DY)_{IJ}=[D_I,Y_J]-[D_J,Y_I],
\qquad
Q(Y)_{IJ}=[Y_I,Y_J].
\tag{3}
\]

The scalar potential is exactly

\[
V(D+Y)=\frac N2\|L_DY+Q(Y)\|^2.
\tag{4}
\]

On the normal space, the elementary wedge identity gives

\[
L_D^*L_D=\Omega^2,
\qquad
\Omega|_{ab}=\omega_{ab}1_{16}.
\tag{5}
\]

Thus \(U=L_D\Omega^{-1}\) is an isometry from \(\mathcal S_D\) into the two-form space. Let \(P=UU^*\), and define the real quadratic vector field

\[
b(Y)=U^*Q(Y).
\tag{6}
\]

The frozen bosonic and fermionic operators are

\[
\begin{aligned}
H_{\rm B}(D)&=-\frac1{2N}\Delta_Y+V(D+Y),\\
F(D+Y)&=F_0(D)+F_1(Y),
\qquad F_1(Y)=\sum_jY_jB_j.
\end{aligned}
\tag{7}
\]

Here the \(B_j\) are self-adjoint matrices on the complete BFSS fermion space. No fast-vacuum projection, residual-torus restriction, or external charge restriction is imposed in this fiber calculation.

## Exact nonlinear square

The vector field (6) has zero Euclidean divergence:

\[
\operatorname{div}_{\mathcal S_D}b=0.
\tag{8}
\]

To see this, the off-diagonal root component of \(Q\) is a sum of products

\[
Q(Y)_{IJ,ab}=
\sum_{c\ne a,b}
\bigl(Y_{I,ac}Y_{J,cb}-Y_{J,ac}Y_{I,cb}\bigr).
\tag{9}
\]

There are no Cartan coordinates in \(Y\). Consequently the output root \(ab\) contains no input coordinate from the root pair \(ab,ba\). The map \(U^*\) acts separately within each root, so the same statement holds for \(b_{ab}\). Each derivative of a component of \(b_{ab}\) with respect to its corresponding real normal coordinate is zero. The constraint (2) only mixes spatial coordinates within that root and does not change this conclusion. The Cartan part of \(Q\) lies outside the image of \(L_D\) and contributes to the residual term below.

For an orthonormal normal coordinate \(Y_j\), define

\[
A_j=\partial_{Y_j}+N\bigl((\Omega Y)_j+b_j(Y)\bigr),
\qquad
E_{\rm B}(D)=\frac12\operatorname{Tr}\Omega
=8\sum_{a<b}\omega_{ab}.
\tag{10}
\]

Completing the square on compactly supported smooth functions gives the exact quadratic-form identity

\[
\boxed{
H_{\rm B}(D)-E_{\rm B}(D)
=\frac1{2N}\sum_jA_j^*A_j
+\frac N2\|(1-P)Q(Y)\|^2
\ge0.
}
\tag{11}
\]

Indeed, orthogonal projection of (4) gives

\[
\|L_DY+Q\|^2
=|\Omega Y+b|^2+\|(1-P)Q\|^2,
\]

while integration by parts gives

\[
\frac1{2N}\sum_jA_j^*A_j
=-\frac1{2N}\Delta_Y+\frac N2|\Omega Y+b|^2
-\frac12\operatorname{Tr}\Omega-\frac12\operatorname{div}b.
\]

Equation (8) proves (11). The identity extends to the Friedrichs form closure, and to every Dirichlet subdomain, by approximation from the compactly supported core. In particular it does not require an upper bound on \(Y\).

For \(SU(2)\), the sum in (9) is empty, so \(b=0\). Equation (11) then reduces to the transverse oscillator plus the positive residual quartic used in the [complete SU(2) argument](su2-global-heat-upper.md). At higher rank it also absorbs the root-triangle cubic interactions.

The operators \(A_j\) are nonlinear first-order operators. They are not asserted to satisfy canonical oscillator commutation relations, and (11) alone gives neither an oscillator spectral gap nor a heat-trace comparison.

## Ordinary excitation retained

Define the ordinary oscillator annihilators and excitation energy by

\[
a_j=\partial_{Y_j}+N\omega_jY_j,
\qquad
N_{\rm b}=\frac1{2N}\sum_ja_j^*a_j
=-\frac1{2N}\Delta_Y+\frac N2|\Omega Y|^2-E_{\rm B}(D).
\tag{12}
\]

Let

\[
\mathcal O_{\varepsilon,\rho}
=\{Y\in\mathcal S_D:
\max_I\|Y_I\|_{\rm op}<\varepsilon\rho\}.
\tag{13}
\]

On its Dirichlet form domain, the Gaussian commutator theorem gives, for scalar or fermion-valued functions,

\[
\frac N2\langle\|Q(Y)\|^2\rangle
\le128\varepsilon^2\langle N_{\rm b}\rangle
+\frac{18d}{\rho^2}\|\Psi\|^2.
\tag{14}
\]

Its Gaussian has covariance \((2N\Omega)^{-1}\) on the intrinsic normal space. In the ambient real root-color basis, its covariance is diagonal in color; the spatial projection onto \(\Delta_{ab}^\perp\) need not be diagonal. This suffices to make every commutator component have mean zero. The Wick estimate is

\[
\mathbb E_\mu\|Q(Y)\|^2\le\frac{18d}{N\rho^2}.
\tag{15}
\]

The [Gaussian note](gaussian-fast-quartic.md) proves (14) using spectral clipping, the Gaussian logarithmic Sobolev and transport inequalities, and the oscillator ground-state transform. In particular, its constant is independent of the normal dimension and of the ratios between the root frequencies.

Put \(K=H_{\rm B}(D)-E_{\rm B}(D)\). Since \(a=A-Nb\), the elementary squared-norm inequality and (11) imply

\[
\begin{aligned}
\langle N_{\rm b}\rangle
&\le\frac1N\sum_j\|A_j\Psi\|^2
+N\langle|b|^2\rangle\\
&\le2\langle K\rangle+N\langle\|Q\|^2\rangle.
\end{aligned}
\tag{16}
\]

Combining (14) and (16) proves the rank-uniform form comparison

\[
\boxed{
K\ge\left(\frac12-128\varepsilon^2\right)N_{\rm b}
-\frac{18d}{\rho^2}
}
\tag{17}
\]

on the cone. This is a bound by the ordinary oscillator excitation. Its proof does not replace the nonlinear operators in (11) by canonical annihilators.

## Complete fermion comparison

For each positive root, \(F_0(D)\) has sixteen complex excitation modes of frequency \(\omega_{ab}\), with minimum \(-8\omega_{ab}\). Hence

\[
F_{\rm exc}=F_0(D)+E_{\rm B}(D)\ge0,
\qquad
H_{\rm fast}^{(0)}(D)=N_{\rm b}+F_{\rm exc}\ge0.
\tag{18}
\]

The Cartan fermion multiplicity is \(256^{N-1}\). Every other fermion state remains present.

The [reviewed Casimir estimate](cluster-trace-upper.md#cross-coordinate-yukawa-estimate) gives

\[
\sum_{I,a}B_{Ia}^2\le240Nd\,1.
\]

Passing to the orthonormal real normal coordinates is an orthogonal restriction of this coefficient family. The sum of the squares of the omitted orthogonal coefficients is positive, even though the coefficients need not commute. Therefore

\[
\sum_jB_j^2\le240Nd\,1.
\tag{19}
\]

For any \(\delta>0\), completing the ordinary annihilation squares with \(C_j=B_j/\omega_j\) gives

\[
\begin{aligned}
&\delta N_{\rm b}+F_1+
\frac1{2N\delta}\sum_jC_j^2\\
&\qquad=\frac1{2N}\sum_j
\left(\sqrt\delta\,a_j+\delta^{-1/2}C_j\right)^*
\left(\sqrt\delta\,a_j+\delta^{-1/2}C_j\right)
\ge0.
\end{aligned}
\tag{20}
\]

The scalar bosonic operators commute with the fermionic matrices. Equations (1) and (19) thus imply

\[
F_1\ge-\delta N_{\rm b}
-\frac{120d}{\delta\rho^2}.
\tag{21}
\]

Choose \(\varepsilon=1/32\) and \(\delta=1/8\). The coefficient in (17) is then \(3/8\), and the remaining ordinary excitation coefficient after (21) is \(1/4\). The full frozen normal Hamiltonian satisfies

\[
\boxed{
H_{\rm B}(D)+F_0(D)+F_1(Y)
\ge\frac14N_{\rm b}+F_{\rm exc}
-\frac{978d}{\rho^2}
\ge\frac14H_{\rm fast}^{(0)}(D)
-\frac{978d}{\rho^2}.
}
\tag{22}
\]

This is an all-state Dirichlet form comparison on \(\mathcal O_{1/32,\rho}\). It retains the full scalar quartic before the comparison and controls all Yukawa couplings involving normal bosons. Its scalar cost is \(O(N^2/\rho^2)\), with no dependence on a positive mass or on the largest background amplitude.

There is an important distinction in the use of the two annihilator families. If one tries to absorb \(F_1\) directly with the nonlinear \(A_j\), the exact formula is

\[
F_1=\frac1{2N}\sum_j(A_j+A_j^*)C_j
-\sum_jb_j(Y)C_j.
\tag{23}
\]

The last quadratic fermion term has no sign and cannot be discarded. The proof above first recovers the ordinary excitation by (14)–(17), then uses the ordinary \(a_j\) in (20). It does not assume that this extra term is controlled by the positive residual in (11).

## Frozen heat consequence

Let \(H^{D,\mathrm{cone}}_{\rm fast}\) denote the Friedrichs Dirichlet realization of the left side of (22), on the normal cone with the complete fermion factor. Min–max, followed by enlarging the comparison oscillator domain to the complete normal space, gives

\[
\boxed{
\operatorname{Tr}e^{-\beta H^{D,\mathrm{cone}}_{\rm fast}}
\le
\exp\!\left(\frac{978\beta d}{\rho^2}\right)
256^{N-1}\prod_{a<b}
\coth\!\left(\frac{\beta\omega_{ab}}8\right)^{16},
\qquad\beta>0.
}
\tag{24}
\]

No operator monotonicity of the exponential is used. Each root has sixteen bosonic and sixteen fermionic excitation modes; their oscillator product gives the displayed \(\coth\) factor. This proves in particular

\[
\frac1{N^2}\log
\frac{\operatorname{Tr}e^{-\beta H^{D,\mathrm{cone}}_{\rm fast}}}
{256^{N-1}}
\le
\frac{978\beta}{\rho^2}
+8\log\coth\!\left(\frac{\beta\rho}8\right).
\tag{25}
\]

The bound is uniform in rank and in all commuting backgrounds with minimum root-vector gap at least \(\rho\). Adding a nonnegative fast scalar mass improves the upper trace bound by form ordering. The background may point in arbitrary spatial directions and may have arbitrarily large unequal root frequencies.

## Scope and verification

The exact identity (11) preserves the bosonic zero-point energy in the presence of all cubic normal interactions. The Gaussian estimate supplies the additional excitation control needed for (22), and hence a true complete-fiber heat bound. This repairs a loss that arises from bounding the cubic term by a fixed fraction of the raw oscillator potential.

These are frozen-fiber statements. A full BFSS heat estimate must still retain the slow kinetic connection and the coordinate Jacobian, construct a controlled gauge-compatible cover, and handle configurations where root-vector gaps become small or form noncommuting clusters. In particular, (24) is not a bound on the full singlet trace and does not yet prove a relative heat/count bound, a mass-removed thermal-energy upper bound, or any of the prescribed full-sequence limits.

The subsequent [physical normal-tube theorem](normal-tube-lift.md) now lifts (22) to the actual Dirichlet form on an explicitly injective regular tube. It retains the exact normal kinetic coefficient and the complete horizontal square, with total scalar cost \(986d/\rho^2\). The [horizontal Jacobian bound](horizontal-jacobian-bound.md) and [regular-tube heat theorem](regular-tube-heat.md) then control the drift and the complete local singlet heat trace. A controlled global normal cover and collision strata remain outside those local conclusions.

The nonlinear completion and rootwise divergence were independently checked. Separate calculations verified the fermion coefficient sum, the Gaussian mean-zero statement despite spatial covariance correlations, and the constant \(18\) in (15). The [complete written audit](normal-fiber-completion-review.md) then checked the closed-form identity, ordinary-excitation recovery, constants, full fermion coefficient restriction, Dirichlet min–max direction, complete root and Cartan heat factors, and the frozen-fiber scope; it passed. A separate fermion specialist confirmed every coefficient and heat multiplicity. The [Gaussian audit](gaussian-fast-quartic-review.md) checked that input and its primary-source constants independently.
