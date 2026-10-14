# Characteristic normal profile

Date: 2026-10-14. Batch: 038. Status: a proved obstruction for every fixed compact support, an exact characteristic transport bound, and an explicit construction for a special degenerate quartic illustrating the required escape mechanism. The special construction is not a construction for the actual equivariant normal operator. The unit [ENTRY](../ENTRY.md) was reread fully. The kinetic signature and mode representation in [averaged cubic core](averaged-cubic-core.md) are accepted inputs.

## Result

Consider the complete polynomial expression specified for this task,

$$
K=\frac12D_y^{\mathsf T}G D_y+V_4(y)I+F_1(y),
\qquad D_y=-i\nabla_y,
\tag{1}
$$

on smooth compactly supported sections with a finite-dimensional Hermitian fiber. Here $G$ is real symmetric and invertible with signature $(35,10)$, $V_4$ is a real homogeneous quartic, and $F_1$ is Hermitian and linear. The accepted diagonal entries of $G$ are $1$ in five directions, $-\mu$ in seven, $-3\mu/2$ in three, and $1/2$ in thirty. A constant Hermitian fiber term can be added without changing the argument.

For every fixed $R<\infty$ there is a constant $c_R>0$ such that

$$
\boxed{\quad
\|(K-\lambda)u\|\ge c_R\|u\|,
\qquad \lambda\in\mathbb R,\quad
u\in C_c^\infty(\mathbb R^{45};\mathscr W),\quad
\operatorname{supp}u\subset\overline B_R.
\quad}
\tag{2}
$$

The constant is not evaluated here. The result is uniform in the real energy and includes arbitrary phases, interference between opposite kinetic signs, and all finite fiber components. It therefore holds on the actual equivariant subspace as well. It uses the differential expression on compact supports, with no self-adjoint extension.

Thus a compact-profile sequence with residual tending to zero cannot keep its effective $y$ support inside one fixed ball. This is stronger than an obstruction to a particular null plane wave. It does not prove that all mass escapes every compact set, and it does not exclude support radii tending to infinity under the slow physical rescaling.

## Positive commutator

The usual radial dilation produces the indefinite kinetic form. Instead use

$$
A=\frac12\bigl(y\cdot GD_y+D_y^{\mathsf T}Gy\bigr)
=y\cdot GD_y-\frac i2\operatorname{tr}G.
\tag{3}
$$

This operator is symmetric on compactly supported smooth sections. Direct use of $[D_j,y_k]=-i\delta_{jk}$ gives

$$
i[K,A]=D_y^{\mathsf T}G^2D_y-B(y),
\qquad
B(y)=(Gy)\cdot\nabla V_4(y)I+F_1(Gy).
\tag{4}
$$

The first term has a positive expectation even though $G$ is indefinite. Let $\|u\|=1$, $\operatorname{supp}u\subset\overline B_R$, and set

$$
\delta=\|(K-\lambda)u\|,\qquad M=\|GD_yu\|.
\tag{5}
$$

Define finite coefficient bounds

$$
C_4=\sup_{|\omega|=1}|(G\omega)\cdot\nabla V_4(\omega)|,
\qquad
C_1=\sup_{|\omega|=1}\|F_1(G\omega)\|,
\qquad C_R=C_4R^4+C_1R.
\tag{6}
$$

Since $\|Au\|\le RM+|\operatorname{tr}G|/2$, the exact commutator identity and Cauchy–Schwarz imply

$$
\boxed{\qquad
M^2\le C_R+2\delta\left(RM+\frac12|\operatorname{tr}G|\right).
\qquad}
\tag{7}
$$

In particular,

$$
M\le R\delta+
\sqrt{R^2\delta^2+C_R+\delta|\operatorname{tr}G|}.
\tag{8}
$$

Fixed support and bounded residual therefore force a bounded full derivative norm. Opposite kinetic signs can cancel in $Ku$, but they cannot cancel the $G^2$ term in (4). No bounded-momentum assumption is being imposed.

For a genuinely high-frequency packet with $M\to\infty$ in a fixed ball, (7) instead gives a diverging residual:

$$
\delta\ge
\frac{M^2-C_R}{2RM+|\operatorname{tr}G|}
\quad\text{when }M^2>C_R.
\tag{9}
$$

The estimate also constrains growing supports. If $M\asymp k$ and $\delta\to0$, supports with $R=o(k^{1/2})$ are impossible when the quartic coefficient bound is fixed. This necessary condition is not sufficient for a packet construction.

## Compactness and uniqueness

Here is the proof of (2). Suppose instead that unit $u_j$ supported in $\overline B_R$ have residuals $\delta_j\to0$ at real centers $\lambda_j$. By (8), $M_j$ is bounded. Since $G$ is invertible, $u_j$ is bounded in $H^1(\mathbb R^{45};\mathscr W)$.

The centers are automatically bounded as well. The Rayleigh identity gives

$$
|\lambda_j|
\le\frac12\|G^{-1}\|M_j^2
+\sup_{|y|\le R}\|V_4(y)I+F_1(y)\|+\delta_j.
\tag{10}
$$

After a subsequence, $\lambda_j\to\lambda$. Rellich compactness on a ball containing $\overline B_R$ gives strong $L^2$ convergence $u_j\to u$, with $\|u\|=1$ and $\operatorname{supp}u\subset\overline B_R$. Testing against smooth compact sections shows

$$
(K-\lambda)u=0
\quad\text{as a distribution on }\mathbb R^{45}.
\tag{11}
$$

There is no nonzero compactly supported distributional solution of (11). Choose a constant covector $\nu$ with $\nu^{\mathsf T}G\nu\ne0$, for example a kinetic eigenvector. If $u\ne0$, its compact support has a point $y_0$ maximizing $\nu\cdot y$. The supporting plane through $y_0$ is noncharacteristic, since the principal matrix at its normal is

$$
\frac12\nu^{\mathsf T}G\nu\,I_{\mathscr W},
\tag{12}
$$

which is invertible. All coefficients are analytic polynomials. The distributional Holmgren uniqueness theorem therefore says that vanishing on the exterior side of this plane implies vanishing near $y_0$, contradicting $y_0\in\operatorname{supp}u$.

The analytic support theorem and its distributional formulation are stated in Hörmander's primary paper [*Remarks on Holmgren's uniqueness theorem*, Introduction, equations (1.2)–(1.4)](https://www.numdam.org/item/10.5802/aif.1371.pdf). The finite matrix application here is the scalar-principal system version: after choosing the plane as a coordinate surface, the coefficient of the second normal derivative is the invertible scalar matrix (12). The analytic Cauchy construction for the adjoint and the duality uniqueness argument work for this finite system using the componentwise pairing; analytic lower-order matrix coefficients do not change the noncharacteristic condition. Equivalently, analytic microlocal inversion starts with the scalar inverse of (12), and the support-conormal argument applies to the finite vector of distributions.

This contradiction proves the uniform positive constant in (2). The result does not use ellipticity of the full operator. The positive commutator supplies the compactness which ellipticity would otherwise supply.

The same fixed-support conclusion remains true if analytic formally symmetric first-order matrix terms are present: their commutator with (3) is first order, so its expectation on a fixed ball is bounded by $C_R(M+1)$ and can be absorbed into a fraction of $M^2$ plus a constant. The principal matrix (12) is unchanged. Formula (7) as displayed refers to the simpler complete expression (1).

## Characteristic transport

Let $\xi\ne0$ satisfy $\xi^{\mathsf T}G\xi=0$. Choose a second null covector $\eta$ with $\xi^{\mathsf T}G\eta=1$, and complete to linear coordinates

$$
s=\xi\cdot y,\qquad t=\eta\cdot y,\qquad z\in\mathbb R^{43}.
\tag{13}
$$

Then the kinetic expression is

$$
K_2=D_sD_t+\frac12D_z^{\mathsf T}H D_z,
\tag{14}
$$

where $H$ has signature $(34,9)$. A constant Jacobian is included in the unitary coordinate change. In these coordinates,

$$
e^{-iks}(K-\lambda)e^{iks}a
=kD_ta+(K-\lambda)a.
\tag{15}
$$

The vanishing of the $k^2$ coefficient does not remove the transport term. If the support of $a$ is contained in a $t$ interval of length $L$, the exact commutator $i[K,t]=D_s$ gives

$$
\|(K-\lambda)e^{iks}a\|
\ge\frac{|k+\langle a,D_sa\rangle|}{L},
\qquad \|a\|=1.
\tag{16}
$$

To derive (16), center $t$ at the interval midpoint, use $\|tu\|\le L/2$, and pair the commutator against $u=e^{iks}a$. All multiplication terms, including the matrix fermion term, commute with $t$ exactly.

If $|\langle a,D_sa\rangle|=o(k)$, then residual tending to zero requires $L/k\to\infty$. In particular this applies to a real scalar envelope times a fixed fiber vector. An arbitrary compensating phase can invalidate that mean-momentum condition, but it cannot evade (7) while the full support remains bounded.

## Anisotropic cutoff calculation

The following explicit calculation shows a genuine escape mechanism and how restrictive its coefficient conditions are. Suppose, only for this example, that in (13)

$$
V_4(s,t,z)=s^3(a_0s+b_0t+c_0\cdot z),
\tag{17}
$$

and write the linear matrix as

$$
F_1=sF_s+tF_t+\sum_jz_jF_j.
\tag{18}
$$

Assume there is a unit fiber vector $w$ with $F_tw=F_jw=0$ for every $j$. No condition on $F_sw$ is needed. Take fixed real normalized smooth compact bumps $\chi,\theta,\psi$, and put

$$
u_L(s,t,z)
=(\varepsilon L W^{43})^{-1/2}
e^{i(ks+\lambda t/k)}
\chi(s/\varepsilon)\theta(t/L)\psi(z/W)w.
\tag{19}
$$

The constant $\lambda$ in the phase cancels the carrier energy because $D_sD_t$ of the carrier equals $\lambda$ times the carrier. Direct differentiation and multiplication give

$$
\begin{aligned}
\|(K-\lambda)u_L\|\le C\bigg(&
\frac{k}{L}+\frac{|\lambda|}{k\varepsilon}
+\frac1{\varepsilon L}+\frac1{W^2}\\
&+\varepsilon^3(\varepsilon+L+W)+\varepsilon
\bigg).
\end{aligned}
\tag{20}
$$

The four derivative terms respectively control the fast transport cutoff, the energy-phase derivative against the narrow $s$ cutoff, the mixed null-pair cutoff, and the complete transverse kinetic operator. The last two terms control the quartic and the remaining fermion matrix. Indefinite transverse kinetic terms are included in the $W^{-2}$ norm estimate; they are not discarded.

The concrete choice

$$
k=L^{3/4},\qquad \varepsilon=L^{-1/2},\qquad W=L^{1/2}
\tag{21}
$$

gives

$$
\|u_L\|=1,\qquad
\|(K-\lambda)u_L\|=O(L^{-1/4})\longrightarrow0.
\tag{22}
$$

All vectors are smooth and compactly supported. The longitudinal support grows like $L$, the conjugate null direction shrinks like $L^{-1/2}$, and the other directions grow like $L^{1/2}$. This works because there is no $D_s^2$ term: shrinking the $s$ cutoff costs $1/(\varepsilon L)$ rather than $1/\varepsilon^2$. The quartic must vanish strongly enough in precisely that narrow direction, and the large linear matrix terms must annihilate the chosen fiber vector.

For example, an uncanceled $s^2t^2$ quartic term has size $\varepsilon^2L^2$. Requiring that size to tend to zero forces $\varepsilon L\to0$, directly contradicting the mixed-cutoff requirement $1/(\varepsilon L)\to0$. More generally, a nonzero $s^mt^{4-m}$ term with $m\le2$ blocks this direct termwise estimate. This is not a no-go theorem for profiles with an additional phase solving a nontrivial eikonal or transverse equation; such a phase would need its own complete residual calculation.

## Equivariance

The obstruction (2) applies without any equivariance assumption and hence survives restriction to the physical normal-section space. Moreover, the accepted compact stabilizer acts orthogonally and preserves $G$, so (3) itself is invariant and its commutator argument can be conducted inside that space.

A single almost-monochromatic plane carrier has an additional covariance problem. If $u(Ry)=\rho(R)u(y)$ with unitary fiber action, its mean momentum $m=\langle u,D_yu\rangle$ is fixed by every $R$. The accepted normal representation

$$
V_2\oplus V_3\oplus V_1\oplus(V_2\otimes\mathbb R^6)
\tag{23}
$$

contains no stabilizer-fixed vector. Thus $m=0$. A carrier $e^{ik\xi\cdot y}a_k$ with $\|D_ya_k\|=o(k)$ cannot satisfy this covariance, since then $m=k\xi+o(k)$. An equivariant high-frequency construction must combine a momentum orbit or otherwise include compensating high-frequency structure. Inequality (7) controls such combinations too.

The special construction (17)–(22) has not imposed this covariance. In fact its nonzero scalar quartic cannot be globally invariant under the actual connected stabilizer: invariance would make the polynomial divisible by the cube of every rotated linear form $s$. There are infinitely many nonproportional such forms because (23) has no invariant line. A nonzero quartic has only finitely many linear factors. Hence a globally invariant quartic satisfying (17) would have to vanish identically. The known negative quartic restriction excludes that possibility for the actual operator.

Consequently (22) illustrates a real characteristic mechanism but does not furnish the desired physical sequence. Projecting it to a type and normalizing without a norm estimate would not repair this gap. A route for the actual nonzero equivariant quartic would require more structured transverse dynamics or a different escaping channel, with all matrix and cutoff terms controlled.

## Consequence

The full normal operator admits no sequence improving the effective residual to zero while retaining one fixed effective compact support, even if the profile is allowed to oscillate arbitrarily and the energy center is selected freely. The slow-diagonal transfer in [quartic minimal domain](quartic-minimal-domain.md#slow-diagonal) remains relevant only if an actual effective sequence with growing support is constructed. The indefinite kinetic signature alone does not provide it.
