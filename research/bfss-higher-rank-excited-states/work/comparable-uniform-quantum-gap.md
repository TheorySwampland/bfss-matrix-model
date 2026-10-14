# Comparable uniform quantum gap

Date: 2026-10-14. Batch: 044. The unit [ENTRY](../ENTRY.md) was reread fully. This is a new uniform-family argument. Inputs are the [orientation-independent growing block](comparable-orientation-instability.md), the exact [orbit transfer](comparable-orbit-transfer.md), and the [logarithmic commutator](comparable-quadratic-log-bound.md). The conclusion below retains an explicit injective-orbit-tube support condition; finite-isotropy enhancement prevents silently replacing it by a uniform tube radius.

## Result and domain

Let $\Omega$ be a compact family of comparable critical profiles with

$$
0<t_-\le t\le t_+<\infty,\qquad
0<\xi_-\le\gamma^2/t\le\xi_+<\infty,
$$

arbitrary relative color orientation, and arbitrary common compact-group rotation. The complete scalar Hessian at $\omega\in\Omega$ is $H_\omega$, and the kinetic matrix $G$ remains the actual constant matrix of signature $(35,10)$.

The spectral input needed here is

$$
\inf_{\omega\in\Omega}
\max\{\operatorname{Re}\zeta:\zeta\in
\operatorname{spec}\begin{pmatrix}0&G\\-H_\omega&0\end{pmatrix}\}>0.
\tag{1}
$$

The [orientation instability argument](comparable-orientation-instability.md) supplies (1) from the common direction of the two three-dimensional color-moment images in the five-dimensional color space. This note does not require a continuous choice of that intersection direction.

For each $\omega$, let $O_\omega=T_\omega(K_0\omega)$, $N_\omega=O_\omega^\perp$, and $H_\omega^{\rm iso}=\operatorname{Stab}_{K_0}(\omega)$. The orbit dimension is always fifteen and $\dim N_\omega=30$. Choose an actual injective normal-tube radius $\rho_\omega>0$ for this orbit. If a normalized physical profile $\phi\in C_c^\infty(N_\omega)$ obeys the full inherited isotropy conditions and

$$
\operatorname{supp}\phi\subset\{|z|<\rho_\omega R^{3/2}\},
\tag{2}
$$

the exact orbit isometry $U_{R,\omega}$ from the preceding transfer construction applies.

There are constants $c,C>0$, uniform in $\omega\in\Omega$, such that for all sufficiently large $R$ and every real $\lambda$,

$$
\boxed{\quad
\|(K-\lambda)U_{R,\omega}\phi\|
\ge
\frac{\left[cR-C\left(R^{-1/2}M_2+R^{-2}M_3+R^{-7/2}M_4\right)\right]_+}
{C\log(e+C M_1^2)}.
\quad}
\tag{3}
$$

Here $M_j$ is the $L^2$ sum of canonical-word norms through degree $j$, in any of the uniformly bounded local orthonormal frames on $N_\omega$. In particular, if $M_j\le C_0M^j$ through degree four and $1\le M\le\varepsilon R^{3/4}$, with sufficiently small fixed $\varepsilon$, then

$$
\|(K-\lambda)U_{R,\omega}\phi\|\ge c\frac R{\log R}.
\tag{4}
$$

Both (3) and (4) require (2). Their constants do not deteriorate at a Hessian-kernel change, a degeneracy of the compressed kinetic metric, or a collision of growing eigenvalues. The allowable injective radius can nevertheless shrink when the finite isotropy changes.

## Smooth quotient family

The orbit-tangent map has constant rank fifteen on $\Omega$. Its Euclidean orthogonal projection, and hence the normal spaces $N_\omega$, form a smooth bundle in local parameter charts. A finite cover gives orthonormal frames with uniform coefficient bounds. This uses the Euclidean orbit metric; it does not invert the indefinite kinetic compression.

In these frames the reduced quadratic is

$$
Q_\omega=\frac12D^{\mathsf T}G_{N,\omega}D
+\frac12z^{\mathsf T}H_{N,\omega}z+F(\omega),
\qquad
G_{N,\omega}=P_{N_\omega}G|_{N_\omega}.
\tag{5}
$$

The matrix $G_{N,\omega}$ may be singular. The real quadratic Hamiltonian and its linear symplectic flow remain well-defined in that case. Since $H_\omega$ annihilates $O_\omega$, the block identity

$$
GH_\omega=
\begin{pmatrix}
0&G_{ON,\omega}H_{N,\omega}\\
0&G_{N,\omega}H_{N,\omega}
\end{pmatrix}
\tag{6}
$$

shows that every nonzero growing mode survives in the reduced Hamiltonian matrix. Thus (1) also holds for

$$
\mathcal A_\omega=
\begin{pmatrix}0&G_{N,\omega}\\-H_{N,\omega}&0\end{pmatrix}.
$$

No inverse of $G_{N,\omega}$ or of the full normal Hessian enters the argument. In particular the aligned metric degeneracy at $\xi=\mu/3$ and the relative-orientation Hessian crossing are allowed.

## Local growing cluster

Fix $\omega_0$. By (1), choose a nonempty spectral cluster of $\mathcal A_{\omega_0}$ in the open right half-plane, together with its complex conjugate, with a contour separated from the remaining spectrum and from the imaginary axis. Include every eigenvalue involved in a collision within this cluster. The reflected cluster in the left half-plane supplies its Hamiltonian partner.

On a sufficiently small parameter neighborhood, the two Riesz projections are smooth and have constant rank. Their real ranges $E_+$ and $E_-$ are isotropic: the Hamiltonian pairing between generalized eigenspaces vanishes unless their eigenvalues sum to zero. Their mutual pairing is nondegenerate. Thus $E_+\oplus E_-$ is symplectic, and its symplectic complement contains all remaining modes, including any changing zero eigenspace.

Projecting a fixed basis and choosing its symplectic dual gives a smooth local symplectic frame. In the resulting canonical variables the scalar quadratic splits exactly as

$$
Q_{\omega,\mathrm{sc}}
=\frac12\left[(B_\omega x)\cdot D_x+D_x\cdot(B_\omega x)\right]
+Q_{\omega,\mathrm{rest}},
\tag{7}
$$

where the first summand acts on the growing cluster, the two summands commute, and all eigenvalues of $B_\omega$ have positive real part bounded away from zero on a smaller neighborhood. Diagonalizability of $B_\omega$ is unnecessary.

The Lyapunov matrix

$$
P_\omega=\int_0^\infty e^{-B_\omega^{\mathsf T}t}e^{-B_\omega t}\,dt
$$

is positive definite and satisfies

$$
B_\omega^{\mathsf T}P_\omega+P_\omega B_\omega=I.
\tag{8}
$$

It depends smoothly on $B_\omega$, since the corresponding Sylvester operator is invertible. On the compact closure of the chosen neighborhood, both $P_\omega$ and its inverse are bounded. The canonical transformation $x'=P_\omega^{1/2}x$, $p'=P_\omega^{-1/2}p$ changes the first block to a matrix $\widetilde B_\omega$ with

$$
\operatorname{sym}\widetilde B_\omega
=\frac12P_\omega^{-1}\ge b_0I
\tag{9}
$$

for a uniform $b_0>0$. This treats real, complex, and defective growing clusters with the same construction.

A finite parameter cover supplies uniform bounds for the local symplectic maps, their inverses, and the constants in (9). There is no need for a global eigenframe or a fixed global cluster dimension.

## Uniform logarithmic commutator

In the variables of (9), put

$$
A_\omega=\log(1+|x|^2)-\log(1+|D_x|^2).
$$

The rest quadratic and the full finite matrix $F(\omega)$ commute with this multiplier. Exact quadratic commutation gives

$$
i[Q_\omega,A_\omega]
\ge2b_0\left(
\frac{|x|^2}{1+|x|^2}
+\frac{|D_x|^2}{1+|D_x|^2}\right).
\tag{10}
$$

The bounded uncertainty estimate is dimension-independent once at least one growing coordinate is present. For an explicit coarse constant, take the position and momentum projections onto $[-1/2,1/2]$ in one coordinate. Their product has norm at most $(2\pi)^{-1/2}$. Splitting a unit vector with these two projections and bounding each exterior mass by five times the corresponding term in (10) gives

$$
\frac{|x|^2}{1+|x|^2}
+\frac{|D_x|^2}{1+|D_x|^2}
\ge c_{\rm unc}I,
\qquad
c_{\rm unc}=\frac{(1-(2\pi)^{-1/2})^2}{10}>0.
\tag{11}
$$

The argument is Hilbert-valued, so the remaining coordinates and complete Clifford fiber are retained. Equations (10)–(11) give a positive commutator uniformly on the finite cover.

Pulling back by the bounded local metaplectic transformations preserves uniform canonical-word estimates. The logarithmic norm and polynomial commutator bounds from the preceding note therefore become

$$
\|A_\omega\phi\|\le C\log(e+C M_1^2),\qquad
\|[P_m,A_\omega]\phi\|\le C_m M_{m-1},
\tag{12}
$$

uniformly for bounded polynomial coefficients of degree $m$.

Finally average $A_\omega$ over the actual compact isotropy $H_\omega^{\rm iso}$ and the inherited finite isotropy extension. At the fixed center $Q_\omega$ commutes with these actions, so the lower bound survives. All isotropy groups are subgroups of the same compact group acting through fixed finite representations; their averaging bounds are uniform even when their discrete parts change. Smooth dependence of this averaged multiplier across an isotropy jump is not required for the pointwise-in-$\omega$ estimate (3).

## Uniform transferred remainder

The local Euclidean orbit frames have a uniform lower bound because their rank is constant on the compact parameter family. The local immersion, density, and coefficient functions in the exact gradient-form transfer therefore have uniform bounds on a fixed sufficiently small relative normal ball. These local bounds do not assert global injectivity of that ball.

For profiles satisfying the actual injectivity condition (2), the exact isometry and operator identity give

$$
U_{R,\omega}^{-1}KU_{R,\omega}
=RQ_\omega+R^{-1/2}E_{3,\omega}+R^{-2}E_{4,R,\omega}.
\tag{13}
$$

The cubic polynomial coefficients are uniformly bounded. The curved quartic remainder has a finite uniform factorization into polynomials of degree at most four times smooth functions of $z/R^{3/2}$. One can extend the local coefficient functions on the uniform immersion ball, retaining symmetry, without extending the physical section beyond its injective support.

The smooth-factor Fourier lemma then gives

$$
\|[E_{3,\omega},A_\omega]\phi\|\le C M_2,\qquad
\|[E_{4,R,\omega},A_\omega]\phi\|
\le C(M_3+R^{-3/2}M_4).
\tag{14}
$$

Pairing (13) with the averaged multiplier, using (10)–(12), proves (3). The main positive term is $cR$; the cubic error is at most $C R^{-1/2}M_2$. Hence $M\le\varepsilon R^{3/4}$ with sufficiently small $\varepsilon$ absorbs it. The remaining errors are smaller, yielding (4).

## Injectivity boundary

Constant orbit dimension does not imply a uniform tubular reach when finite isotropy enhances. The perpendicular tripod has a finite color normalizer, while its intersection with the stabilizer of the relatively rotated tetrahedral tensor changes with the relative orientation.

At an enhanced orientation, choose a nontrivial finite element $h$ fixing the complete center. At a nearby generic relative orientation $\omega_\theta$, the two points $\omega_\theta$ and $h\omega_\theta$ are distinct points of the same compact orbit, with separation $O(|\theta|)$. Their perpendicular components can be identical after the compensating spatial action. The local slice at the enhanced orbit represents them as distinct nearby orbit sheets. Thus their sheet separation, and the available injective normal radius, can tend to zero although the local differential frame remains uniformly nondegenerate.

Accordingly (3) is uniform for profiles that satisfy (2), but it does not by itself allow an arbitrary moving center $\omega_R$ and a full configuration radius $\varepsilon R^{1/4}$. A sufficient hard-support condition at that scale is

$$
C\varepsilon R^{-3/4}<\rho_{\omega_R}
$$

in relative unit-radius coordinates. Phase-space moment bounds alone do not imply it. No uniform single-orbit tube radius, multicenter construction, or gluing through an enhanced-isotropy slice is established here.

The resulting advance is uniform quantum control across the spectral degeneracies under an explicit physical chart condition. The remaining geometric issue is global transfer across collapsing finite orbit sheets; it is separate from the existence or uniformity of the growing quadratic block.
