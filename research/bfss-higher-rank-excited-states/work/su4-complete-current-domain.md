# SU(4) complete current domain

Date: 2026-10-16. Batch: 053. Status: a self-adjoint realization and spatial comparison for the energy-filtered generator of the actual global balanced deformation. The proof uses an exact sum over all sixteen supercharges and does not require a separate estimate of an unfiltered fast dilation. It also gives the first resolvent commutator. Dini regularity and a positive commutator on a specified spectral interval remain separate inputs. These deductions await independent review. The unit [ENTRY](../ENTRY.md) was read in full.

## Actual vector field

Let $\Phi_s$ be the fixed physical map of [SU(4) cluster-compatible deformation](su4-cluster-compatible-deformation.md), including its previously fixed complete child maps and gauge alignment. Put

$$
V(X)=\left.\partial_s\Phi_s(X)\right|_{s=0},\qquad
\rho=\langle X\rangle,\qquad
G_V=\tfrac12(V\cdot p+p\cdot V),\quad p=-i\nabla_X.
\tag{1}
$$

The established uniform map bounds and Cauchy's estimate imply

$$
V(X)=X+O(1),\qquad \|DV\|_\infty<\infty.
\tag{2}
$$

Thus the ordinary differential equation $\dot X=V(X)$ has a complete smooth flow $\varphi_t$. Its Jacobian-half-density pullback is a strongly continuous unitary group. It preserves the physical subspace because $V$ is gauge equivariant. Its generator is the closure of (1) on the physical compact smooth core. For example, flow mollification followed by cutoffs $\zeta(\rho/R)$ proves this core assertion: $|V\cdot\nabla\zeta(\rho/R)|$ is uniformly bounded and is supported in an escaping annulus. Local smooth approximation and averaging over the compact gauge group finish the graph approximation.

The flow $\varphi_t$ is used only to realize $G_V$. It is not identified with the original non-flow family $\Phi_s$. No second commutator is inferred from that identification.

On an exact $31$ plateau this generator contains the complete balanced child generator, outer center dilation, and the balanced external fast dilation. The same statement holds recursively on the other exact plateaux. This is the actual global field, rather than the center-only field used in the [first-moment theorem](su4-global-current-first-moment.md).

## Exact supercharge identity

Use a combined bosonic index $I=(i,a)$, with $a$ a color index, and the normalization of the [physical Clifford algebra](../input/openai/threshold-bound-state/sections/02-algebra.tex):

$$
\{\theta^a_\beta,\theta^b_\gamma\}
=\delta_{ab}\delta_{\beta\gamma},\qquad
c_{\alpha,I}=\sum_\beta\gamma^i_{\alpha\beta}\theta^a_\beta,
\qquad
C_\alpha(V)=\sum_I V_Ic_{\alpha,I}.
\tag{3}
$$

The kinetic part of $Q_\alpha$ is $\sum_Ic_{\alpha,I}p_I$. For fixed $\alpha$, $\{c_{\alpha,I},c_{\alpha,J}\}=\delta_{IJ}$. Define the bounded self-adjoint Clifford multiplier

$$
K_V=-\frac i2\sum_{\alpha,I,J}
[c_{\alpha,I},c_{\alpha,J}]\,\partial_I V_J.
\tag{4}
$$

Then on the physical compact smooth core,

$$
\boxed{\qquad
\sum_{\alpha=1}^{16}\{Q_\alpha,C_\alpha(V)\}
=16G_V+K_V.
\qquad}
\tag{5}
$$

Here is the full cancellation. The derivative terms in the left side are

$$
16V\cdot p-i\sum_{\alpha,I,J}
c_{\alpha,I}c_{\alpha,J}\partial_IV_J
=16G_V+K_V.
\tag{6}
$$

The potential part is a scalar CAR contraction. Its spin coefficient is a multiple of
$\operatorname{tr}((\gamma^{ij})^T\gamma^k)=0$.
This vanishes also when an index repeats, since the resulting single gamma is traceless. Thus the quadratic BFSS potential contributes exactly zero after the sum over $\alpha$, for every smooth $V$; no commutativity assumption on the matrices is involved. Finally, $C_\alpha(V)$ is gauge invariant as an operator when $V$ is equivariant, and $K_V$ has bounded norm by (2). Consequently the identity restricts to the full physical Hilbert space.

For a gradient field $DV$ is symmetric in $I,J$, so $K_V=0$. The balanced global field need not be a gradient, and (4) is retained.

## Energy-filtered operator

Write $H=H_4=Q_\alpha^2$ on the physical Hilbert space. Fix a real $F\in C_c^\infty(\mathbb R)$ and set $F_H=F(H)$ and $B_\alpha=Q_\alpha F_H$. All $B_\alpha$ are bounded self-adjoint operators. Define on $D(\rho)$

$$
\boxed{
A_F=\frac1{16}\sum_\alpha
\bigl(B_\alpha C_\alpha(V)F_H
+F_HC_\alpha(V)B_\alpha\bigr)
-\frac1{16}F_HK_VF_H.
}
\tag{7}
$$

On compact smooth physical vectors, (7) is the weak sandwich $F_HG_VF_H$. This formula gives a genuine operator before assuming that $F_H$ maps all of $D(\rho)$ into $D(G_V)$. For compact smooth input that ordinary product is also defined: smooth spectral calculus gives every finite spatial moment and local elliptic regularity, and the ordinary kinetic estimate with the linear Yukawa loss then gives the required weighted derivative.

For every Schwartz function $g$, the physical first-order charge has

$$
[Q_\alpha,\rho]\in\mathcal B,\qquad
[\rho,[Q_\alpha,\rho]]=0,
\qquad
[\rho,g(Q_\alpha)],\ [\rho,[\rho,g(Q_\alpha)]]\in\mathcal B.
\tag{8}
$$

The last assertions follow from the Fourier formula and two Duhamel integrations, first with bounded smooth weight truncations. Their integrands grow at most like $|t|$ and $t^2$. Apply (8) to $g(q)=F(q^2)$ and $g(q)=qF(q^2)$. Since $\|C_\alpha(V)u\|\le C\|\rho u\|$, (7) gives

$$
\boxed{\quad \|A_Fu\|\le C_F\|\rho u\|,
\qquad u\in D(\rho).\quad}
\tag{9}
$$

The two-sided energy sandwich is essential to this proof. Equation (9) does not assert the stronger estimate $\|G_VF_Hu\|\le C\|\rho u\|$. The sandwich is the conjugate operator needed on the plateau of $F$.

## Self-adjoint closure

Formula (7) is symmetric on $D(\rho)$. Set $N=\rho^2$. For any bounded spectral factor $D$ appearing there, (8) implies

$$
\|[D,\rho^2]u\|\le C_D\|\rho u\|,
\qquad
\|\rho Du\|\le C_D\|\rho u\|.
\tag{10}
$$

Indeed $[D,\rho^2]=[D,\rho]\rho+\rho[D,\rho]$, and its second term is controlled using the double commutator in (8). For a typical term $B C D$ of (7), $C=C_\alpha(V)$ commutes with $\rho$. Its radial commutator has the two pairings of $CB^*u$ with $[D,\rho^2]u$, and of $[B^*,\rho^2]u$ with $CDu$. Each is bounded by $C\|\rho u\|^2$. The bounded multiplication $K_V$ is handled in exactly the same manner. Therefore

$$
\|A_Fu\|\le C_F\|Nu\|,\qquad
\left|\langle A_Fu,Nu\rangle-\langle Nu,A_Fu\rangle\right|
\le C_F\langle u,Nu\rangle
\tag{11}
$$

on the physical compact smooth core. These are the Nelson comparison bounds with the self-adjoint multiplication operator $N\ge1$. They prove essential self-adjointness of (7) on that core. Its closure, still denoted $A_F$, contains the operator (7) on $D(\rho)$; the norm estimate (9) and density in the $\rho$-graph show that $D(\rho)$ is also an operator core.

The spatial comparison needed for a later limiting absorption argument is consequently

$$
\boxed{\quad
\langle A_F\rangle^s\rho^{-s}\in\mathcal B,
\qquad 0\le s\le1.
\quad}
\tag{12}
$$

The endpoint follows from (9), and the intermediate powers follow by interpolation. This establishes the required exponent range without a loss from the absolute Yukawa estimate.

## First commutator

The [global charge graph](su4-cluster-compatible-deformation.md#global-charge-graph) proves holomorphy of the actual pulled-back $Q_\alpha(s)$ as a bounded map $D(Q_\alpha)\to\mathcal H$. Differentiation at zero gives the weak operator $i[Q_\alpha,G_V]$ with a graph bound; the overall sign is fixed by the pullback convention. Its two-sided energy localization is bounded:

$$
\mathcal B_\alpha
=F_H\,i[Q_\alpha,G_V]\,F_H\in\mathcal B,
\qquad
\mathfrak c_{Q_\alpha}(A_F)[u,v]
=\langle u,\mathcal B_\alpha v\rangle.
\tag{13}
$$

This uses only the derivative at zero of that family, so it does not replace a second Lie derivative by a second parameter derivative. The form identity is first verified on weighted core approximants to (7), then extended by its bounded right side.

For nonreal $z$, $R_\alpha(z)=(Q_\alpha-z)^{-1}$ preserves $D(\rho)$ by the bounded commutator $[\rho,R_\alpha(z)]=R_\alpha(z)[Q_\alpha,\rho]R_\alpha(z)$. Hence the weak resolvent identity from (13) holds on an $A_F$-core and extends to its domain. It proves

$$
Q_\alpha\in C^1(A_F),\qquad
i[R_\alpha(z),A_F]
=-R_\alpha(z)\mathcal B_\alpha R_\alpha(z).
\tag{14}
$$

Because $\mathcal B_\alpha$ has both spectral endpoints in the fixed support of $F$, the Hamiltonian commutator is bounded as well:

$$
H\in C^1(A_F),\qquad
\mathcal B_H=i[H,A_F]
=Q_\alpha\mathcal B_\alpha+\mathcal B_\alpha Q_\alpha\in\mathcal B.
\tag{15}
$$

The same resolvent-core argument proves the Hamiltonian assertion. These are first-commutator conclusions; norm-Dini regularity is not a consequence of their boundedness alone.

## Bounded correction and point removal

Let $D=D^*\in\mathcal B$ be a specified finite sum of cut lifts of bounded child corrections, optionally sandwiched by $F_H$. Then

$$
A=A_F+D,\qquad D(A)=D(A_F),\qquad
\langle A\rangle^s\rho^{-s}\in\mathcal B\quad(0\le s\le1).
\tag{16}
$$

This applies to a bounded child time-average correction or a bounded child point correction once its boundedness has been proved at child rank. It does not require its lift to be compact in the parent space. Its first-commutator and Dini properties must still be checked for that actual lift.

If a finite physical point projection $\Pi$ has $\operatorname{Ran}\Pi\subset D(A)$, then $A\Pi$ is bounded finite rank and

$$
(1-\Pi)A(1-\Pi)
=A-\Pi A-A\Pi+\Pi A\Pi
\tag{17}
$$

is self-adjoint on $D(A)$. The inclusion in this sentence is essential. The established SU(4) first spatial moment is $\rho^{1/2}\psi\in L^2$, and by itself is not the $D(\rho)$ condition in (9). This note therefore does not infer (17) for every parent point band from that moment alone. For intervals avoiding parent point energies, no such removal is needed.

## Why the center-only field is insufficient

The final convex principal potential of the first-moment argument also defines the complete center field
$v=\nabla(q^2/2)$, $q=(5\Phi)^{1/5}$.
Its cut physical lift can be realized by a radius comparison, but on a deep $31$ plateau its product operator is exactly $a=\kappa^2a_y$, with no $H_3$ current. Therefore

$$
i[H_3+T_y,a]=2\kappa^2T_y.
\tag{18}
$$

At any positive energy carried by the complete child, take child approximate spectral vectors and outer packets of momentum tending to zero, with the outer radius much larger than the compact support chosen for each child approximant. They lie arbitrarily deep in this plateau and have the commutator in (18) tending to zero. Thus this field cannot furnish a strict positive commutator there even when the child energy lies in its continuous spectrum. A child point threshold gives the same obstruction.

The bounded-velocity choice $\nabla q$ is weaker still: its Hessian has size $O(\rho^{-1})$, and its free radial momentum direction is null by homogeneity. This is why completeness alone cannot select the desired current. The balanced physical field (1) retains the complete child generator and is compatible with bounded recursive child corrections. The domain, spatial comparison, and first commutator of that actual field are the results established here; positivity and Dini regularity remain their own calculations.
