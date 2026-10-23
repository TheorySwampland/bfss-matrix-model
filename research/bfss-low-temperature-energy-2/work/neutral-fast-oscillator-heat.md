# Neutral fast oscillator heat

The exact linear fast supercharge in a separated block chart admits an ordinary heat bound covering every oscillator level, with constants depending on the transverse rank defect rather than an additive fast zero-point energy. The estimate remains valid for noncommuting internal blocks that are small in operator norm relative to the pair separations, in a chart with a uniform separating-axis cone.

The key step is to complete the square on the full fast space by subtracting a fixed central gauge generator. This subtraction is zero on the required neutral sector. The completed quadratic Hamiltonian has a unique even neutral ground state; the commuting odd supercharge forces its energy to remain exactly zero. Thus perturbation of the linear coefficients changes excitation frequencies without introducing an extensive zero-point correction.

The [entry](../ENTRY.md) was read in full, and the style-markdown skill was applied. The actual fast operator, its exact spectral slice, and its scalar-center square are those of the accepted [threshold manuscript, Section 4](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), especially its equations labelled fast:E-coordinate, fast:one-plane-square, and fast:neutral-square. The estimate below extends that operator's ordinary heat control; it does not repeat the threshold-state argument. The new deduction has not undergone independent review.

## Dimension and normalization

Let the block sizes be \(n_1,\ldots,n_k\), with \(\sum_i n_i=N\), and define

\[
\Delta=N^2-\sum_i n_i^2
=2\sum_{i<j}n_in_j,
\qquad
D_f=8\Delta=16\sum_{i<j}n_in_j.
\tag{1}
\]

There are \(D_f\) real transverse fast bosonic coordinates and \(2D_f\) real fast Majoranas. The latter satisfy
\(\{\theta_a,\theta_b\}=\delta_{ab}\).
Their irreducible ordinary Clifford trace has dimension \(2^{D_f}\).

For a block pair \(i<j\), put

\[
\lambda_{ij}=c_i-c_j\in\mathbb R^9,
\qquad r_{ij}=|\lambda_{ij}|>0,
\qquad d_{ij}=16n_in_j.
\tag{2}
\]

The standard scalar-center oscillator on this pair has \(d_{ij}\) bosonic modes and \(d_{ij}\) fermionic modes, all of frequency \(r_{ij}\). In the physical BFSS normalization, the change of normal coordinates \(t=\sqrt N\,z\) converts \(p_z^2/(2N)+Nr_{ij}^2z^2/2\) to \((p_t^2+r_{ij}^2t^2)/2\). Hence the frequency in the heat formulas below is \(r_{ij}\), with no additional factor of \(N\) or two.

## Exact scalar-center trace

The scalar-center square on the central-torus-neutral space is the standard positive supersymmetric oscillator:

\[
E_v(c)^2\big|_{\mathrm{neutral}}
=
\left[
\sum_{i<j}\frac12(p_{ij}^2+r_{ij}^2q_{ij}^2)
-\frac i2\theta_f^{\mathsf T}
\bigl(\operatorname{ad}(c_\mu)|_{\mathfrak n}
\otimes\gamma^\mu\bigr)\theta_f
\right]_{\mathrm{neutral}}.
\tag{3}
\]

Each real color plane contributes sixteen bosonic modes, with ground energy \(8r_{ij}\), and sixteen fermionic modes, with unique ground energy \(-8r_{ij}\). Therefore the full, unprojected trace of the operator inside brackets is exactly

\[
\boxed{
Z_{\mathrm{full}}(\beta,c)
=\prod_{i<j}
\coth\!\left(\frac{\beta r_{ij}}2\right)^{16n_in_j}.
}
\tag{4}
\]

This is an ordinary trace. The bosonic and fermionic zero-point energies cancel before any heat estimate is made.

There is also an exact neutral projection formula. Let
\(\mathbb T=U(1)^k/U(1)_{\mathrm{diag}}\) be the effective block-center torus, with normalized Haar measure, and set
\(z_{ij}=e^{i(\vartheta_i-\vartheta_j)}\),
\(q_{ij}=e^{-\beta r_{ij}}\).
There are \(8n_in_j\) bosonic creation modes of each charge \(z_{ij}^{\pm1}\), and the same number of fermionic excitations of each charge relative to the balanced ground. Consequently,

\[
\boxed{
Z_{\mathrm{neutral}}(\beta,c)
=\int_{\mathbb T}
\prod_{i<j}
\left[
\frac{(1+q_{ij}z_{ij})(1+q_{ij}z_{ij}^{-1})}
{(1-q_{ij}z_{ij})(1-q_{ij}z_{ij}^{-1})}
\right]^{8n_in_j}\,d\vartheta.
}
\tag{5}
\]

Neutrality is imposed for the whole central torus, not separately on each individual root plane. In particular,

\[
1\le Z_{\mathrm{neutral}}(\beta,c)
\le Z_{\mathrm{full}}(\beta,c).
\tag{6}
\]

The lower bound is the unique balanced neutral ground state. Further gauge restrictions can only reduce an ordinary heat trace; no such extra restriction is needed for the upper bound.

## Regular cone and internal block perturbation

Choose one spatial unit vector \(e\), and suppose the scalar centers obey the cone condition

\[
|\lambda_{ij}\cdot e|\ge\sigma r_{ij},
\qquad 0<\sigma\le1,
\qquad i<j.
\tag{7}
\]

Write \(b_\mu=c_\mu+B_\mu\), with \(B_\mu\) block diagonal and traceless inside each block. No commutation among the \(B_\mu\) is assumed. On the complex pair space
\(\operatorname{Hom}(\mathbb C^{n_j},\mathbb C^{n_i})\), the adjoint coefficient is represented by

\[
D_{\mu,ij}
=\lambda_{\mu,ij}I+
L_{B_{\mu,i}}-R_{B_{\mu,j}}
=\lambda_{\mu,ij}I+\delta D_{\mu,ij}.
\tag{8}
\]

Assume

\[
\|\delta D_{\mu,ij}\|\le\varepsilon r_{ij}
\qquad\text{for all }\mu,i,j.
\tag{9}
\]

For example, it suffices that
\(\|B_{\mu,i}\|_{\mathrm{op}}+\|B_{\mu,j}\|_{\mathrm{op}}
\le\varepsilon r_{ij}\).
This is an operator-norm condition with no factor involving \(n_i n_j\).

For \(\varepsilon\le\sigma/2\),

\[
\|D_{e,ij}^{-1}\|\le\frac2{\sigma r_{ij}},
\]

and the kinetic coefficient in the exact slice satisfies

\[
\boxed{
\left\|
D_{e,ij}^{-1}D_{\mu,ij}
-\frac{\lambda_{\mu,ij}}{\lambda_{e,ij}}I
\right\|
\le4\varepsilon\sigma^{-2}.
}
\tag{10}
\]

Indeed, multiply
\(\delta D_{\mu,ij}
-(\lambda_{\mu,ij}/\lambda_{e,ij})\delta D_{e,ij}\)
by \(D_{e,ij}^{-1}\). The opposite multiplication order, or its transpose in the coordinate formula, has the same bound.

The potential coefficients in the linear fast operator change by at most \(C\varepsilon r_{ij}\). This follows directly from
\([b_\mu,t_\nu]+[t_\mu,b_\nu]\): there are only nine spatial indices, and the Clifford matrices and unit spinor \(v\) have fixed operator norm. Thus this constant is independent of block sizes.

Use the fixed coordinate change from the \(e\)-slice to the slice perpendicular to the reference vector \(\lambda_{ij}\). Its configuration matrix \(L_{ij}\) has singular values in \([\sigma,1]\). Canonical covariance gives \(p_e=L_{ij}^{\mathsf T}p_\perp\) and \(q_e=L_{ij}^{-1}q_\perp\). The coordinate change is implemented unitarily, including its positive density factor, and produces no extra determinant in a heat trace.

After the canonical frequency rescaling \(Q=\sqrt{r_{ij}}q_\perp\), \(P=p_\perp/\sqrt{r_{ij}}\), write the pair supercharge as

\[
E_{v,ij}(b)=
\sqrt{r_{ij}}\,\theta_{ij}^{\mathsf T}C_{ij}(b)\,\Xi_{ij},
\qquad
\Xi_{ij}=(P,Q).
\tag{11}
\]

The reference coefficient has \(\|C_{ij}(c)\|\le\sqrt2\): its momentum and position parts are isometries into the fast Clifford space. Equation (10), the potential estimate, and the coordinate bounds therefore give

\[
\boxed{
\|C_{ij}(b)-C_{ij}(c)\|
\le C\varepsilon\sigma^{-2}.
}
\tag{12}
\]

All constants here are universal numerical constants from the fixed spatial and spin dimensions. The pair spaces can have arbitrarily large dimension. No ratio between the largest and smallest frequencies of different pairs is required.

## Central completion

Let

\[
a_\mu(v)=v^{\mathsf T}\gamma^\mu v,
\qquad
z_c=\sum_\mu a_\mu(v)c_\mu,
\tag{13}
\]

and let \(G(z_c)\) be the full fast orbital-plus-fermion generator for this fixed central color. The scalar-center square in the accepted source has the form

\[
E_v(c)^2
=H_{\mathrm{susy}}(c)+G(z_c)
\tag{14}
\]

on the full fast space. The generator is exactly zero on the central-torus-neutral sector. Define the completed operator at nearby blocks by

\[
\widetilde H_b=E_v(b)^2-G(z_c).
\tag{15}
\]

The subtraction uses the fixed reference center \(c\). The exact coefficient formula is equivariant under the central torus for every block-diagonal \(b\), so \(E_v(b)\) commutes with this torus and with \(G(z_c)\).

These real linear Dirac operators are considered on the fast Schwartz core. Finite Hermite–Clifford vectors are analytic for them: each application changes the bosonic number by at most one and has coefficients bounded by a constant times the square root of that number. Their symmetric closures are therefore self-adjoint. The quadratic completed operators have the corresponding oscillator core, and the neutral projection preserves it. Thus equality of the completed operator with \(E_v(b)^2\) on the neutral core extends to their self-adjoint realizations there.

Each pair supercharge uses only its own bosonic coordinates and fast Majoranas. Distinct pair summands anticommute, and their squares add. Consequently \(\widetilde H_b\) is a sum of independent pair quadratic operators. For any real coefficient matrix \(C\), the Clifford relation and canonical commutator give

\[
\bigl(\theta^{\mathsf T}C\Xi\bigr)^2
=\frac12\Xi^{\mathsf T}C^{\mathsf T}C\Xi
+\frac i2\theta^{\mathsf T}(C\mathbb J C^{\mathsf T})\theta,
\tag{16}
\]

where \([\Xi_\mu,\Xi_\nu]=i\mathbb J_{\mu\nu}\).
The quadratic bosonic term is in Weyl ordering. Thus each completed pair operator is a scalar bosonic quadratic Hamiltonian plus a constant fermionic quadratic Hamiltonian, even when its internal blocks do not commute.

In the rescaled coordinates of (11), the reference completed bosonic matrix is \(I\), and the reference fermionic skew matrix has all singular values equal to one. Since the fixed gauge subtraction has no \(b\)-variation, (12) and (16) imply that both completed matrices change by operator norm at most

\[
\theta=C\varepsilon\sigma^{-2}.
\tag{17}
\]

Choose the universal constant in this definition large enough to cover both matrices. If \(\theta\le1/2\), the bosonic quadratic form stays positive, and the fermionic matrix stays nonsingular, throughout \(b(u)=c+uB\), \(0\le u\le1\).

For clarity, the corresponding bosonic frequencies satisfy the same multiplicative estimate without a dimension factor. If \(G_b\) and \(G_c\) are positive bosonic matrices with
\((1-\theta)G_c\preceq G_b\preceq(1+\theta)G_c\), put
\(L_b=G_b^{1/2}\mathbb JG_b^{1/2}\) and
\(T=G_b^{1/2}G_c^{-1/2}\).
Then \(L_b=TL_cT^{\mathsf T}\), and the singular-value inequalities bound each frequency between \(1-\theta\) and \(1+\theta\) times its reference value. The fermionic statement is the ordinary singular-value perturbation bound. Hence every pair bosonic frequency \(\omega_{ij,\ell}\) and fermionic frequency \(\nu_{ij,\ell}\) obeys

\[
\boxed{
(1-\theta)r_{ij}
\le\omega_{ij,\ell},\nu_{ij,\ell}
\le(1+\theta)r_{ij},
\qquad 1\le\ell\le d_{ij}.
}
\tag{18}
\]

## Exact preservation of zero energy

A positive bosonic quadratic Hamiltonian has a unique Gaussian ground state. A nonsingular fermionic quadratic Hamiltonian has a unique Fock ground state. Thus each completed pair operator, and their full sum \(\widetilde H_b\), has a unique product ground line.

This ground line varies continuously along \(b(u)=c+uB\). Its fermion parity cannot change without a fermionic frequency crossing zero. Its central-torus character is likewise constant, because it is a character of a one-dimensional invariant eigenspace and the ground line remains isolated. At \(u=0\), the balanced ground is even and neutral. It therefore remains even and neutral for every \(u\).

The formal identity
\([E_v(b),\widetilde H_b]=0\)
holds on Schwartz vectors, because the only subtraction in (15) is a commuting central generator. The quadratic ground state is Schwartz. Applying the odd operator \(E_v(b)\) to it produces a ground eigenvector of opposite fermion parity. Uniqueness forces this vector to vanish. Neutrality then gives

\[
\boxed{
E_v(b)\Omega_b=0,
\qquad
\widetilde H_b\Omega_b=0.
}
\tag{19}
\]

This pins the full completed ground energy to zero exactly. It does not require a norm-small rotation of the many-mode ground projection or a neighborhood shrinking with \(D_f\). In particular,
\(\sum\omega_{ij,\ell}=\sum\nu_{ij,\ell}\)
for the completed product ground; equality of individual bosonic and fermionic frequencies is not asserted.

## All-level heat estimate

Canonical diagonalization of the positive bosonic quadratic form and orthogonal diagonalization of the fermion matrix give the complete ordinary trace

\[
\boxed{
\operatorname{Tr}_{\mathrm{full}}e^{-\beta\widetilde H_b}
=
\prod_{i<j}\prod_{\ell=1}^{d_{ij}}
\frac{1+e^{-\beta\nu_{ij,\ell}}}
{1-e^{-\beta\omega_{ij,\ell}}}.
}
\tag{20}
\]

There is no zero-point prefactor because of (19). On the neutral sector, \(\widetilde H_b=E_v(b)^2\). Projection and (18) therefore prove

\[
\boxed{
1\le
\operatorname{Tr}_{\mathrm{neutral}}e^{-\beta E_v(b)^2}
\le
\prod_{i<j}
\coth\!\left(
\frac{\beta(1-\theta)r_{ij}}2
\right)^{16n_in_j},
\qquad \theta=C\varepsilon\sigma^{-2}\le\frac12.
}
\tag{21}
\]

This includes every low and high oscillator level. In particular, with
\(g=(1-\theta)\min_{i<j}r_{ij}\),

\[
\begin{aligned}
\log\operatorname{Tr}_{\mathrm{neutral}}e^{-\beta E_v(b)^2}
&\le D_f\log\coth(\beta g/2)\\
&\le\frac{2D_f e^{-\beta g}}{1-e^{-2\beta g}}.
\end{aligned}
\tag{22}
\]

If \(\beta g\ge b_0>0\), this gives

\[
\boxed{
\operatorname{Tr}_{\mathrm{neutral}}e^{-\beta E_v(b)^2}
\le \exp\!\left[C_{b_0}
\left(N^2-\sum_i n_i^2\right)\right].
}
\tag{23}
\]

The full completed excitation energies also admit a multiplicative comparison with the scalar-center oscillator by matching their bosonic and fermionic occupation labels. A neutral excitation-by-excitation comparison would additionally require matching the torus weights of those labels; it is not needed for (21) and is not asserted here.

## Scope of the reduction

The result applies to the exact frozen-parameter linear fast operator \(E_v(b)\) from the physical slice, including its noncommuting internal block coefficients. It keeps the neutral projection and the exact cancellation of the full ground energy. Its neighborhood is controlled by the relative operator-norm condition (9) and the separating-axis cone (7), with constants independent of the block dimensions.

It does not estimate the heat trace of the entire angular operator \(A_\alpha^2\). The full slice charge also contains the slow derivative and the remainder terms recorded in the accepted source, including quadratic normal multipliers, normal-coordinate times slow-derivative terms, spin terms, and density corrections. Their effect on an ordinary trace across varying slow parameters is not removed by (21). Moreover, a uniform cone parameter \(\sigma\) has not been supplied for all cluster charts or singular commuting strata. The all-strata angular heat problem therefore remains a separate transfer and covering problem.
