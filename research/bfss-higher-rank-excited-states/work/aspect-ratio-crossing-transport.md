# Aspect-ratio crossing transport

Date: 2026-10-14. Status: exact parameter-jet and overlap identities for the actual decorated vertex, with a separately specified Yukawa-free model. The unit [ENTRY.md](../ENTRY.md) was reread in full. This extends [the factorized crossing channel](factorized-crossing-channel.md); no radiation or point-spectrum conclusion is asserted.

The complete [decorated vertex](decorated-yukawa-vertex.md) supplies the coefficient. The [ratio derivative calculation](aspect-ratio-vertex.md) and [Clifford rotation calculation](aspect-ratio-clifford-rotation.md) supply independent algebraic derivations; the new [bounded certificate](aspect-ratio-vertex.py) verifies the exact aspect-ratio differential identity without changing the old certificate. All fast and Cartan Clifford factors remain present.

## Parameter

Let $a,b>0$, $s=a+b$, and define

$$
r=\frac ab,\qquad
\theta=\arctan\sqrt{\frac ba},\qquad
\lambda=\frac{s^3}{2a^3b^3},\qquad
F_{\pm,\eta}=\lambda^{-1/2}K_{\pm,\eta}.
\tag{1}
$$

Here $\eta\in\mathbb R^8$ is a physical transverse bend. The source and target bases are the same common real collinear frames used in the preceding vertex calculation. For a general path,

$$
\dot\theta=\frac{a\dot b-b\dot a}{2\sqrt{ab}(a+b)}.
\tag{2}
$$

Uniform scaling changes $\lambda$ but leaves $F$ unchanged. At fixed $b$,

$$
\theta_r=-\frac1{2\sqrt r(1+r)},\qquad
\frac{\lambda_r}{\lambda}=-\frac3{r(1+r)}.
\tag{3}
$$

Along fixed-axis collinear variation, normalized root oscillator frequency derivatives change that root's occupation by $\pm2$; their occupation-diagonal Berry matrix vanishes. The fermionic polarization is constant. Consequently the derivatives below are covariant derivatives on the stated resonant cluster in the leading rootwise parallel frame. Connections to other occupations can contribute at higher order and are not set to zero on the full finite occupation band.

## Exact rotation

Let $q_A^{(1)},q_A^{(2)}$ be the eight Clifford generators on the two short-root factors, including the second factor's grading, and set

$$
G=\frac12\sum_{A=1}^8q_A^{(1)}q_A^{(2)}.
\tag{4}
$$

This is a real skew-symmetric even matrix. The actual normalized vertex obeys

$$
\boxed{\partial_\theta F_{\pm,\eta}=-G_\pm F_{\pm,\eta}.}
\tag{5}
$$

Its continuous algebraic endpoint at $\theta=0$ is
$F_{\eta}(0)x=x\widehat\otimes|\eta_B\rangle$.
This endpoint is a way of identifying the tensor, not an invocation of a physical collision approximation. Thus

$$
F_{\eta}(\theta)=e^{-\theta G}
(I_U\widehat\otimes|\eta_B\rangle).
\tag{6}
$$

Equation (5) is stronger than differentiating the Ward identity alone: the explicit four vertex blocks and their normalization fix the otherwise possible source-space connection. The integer certificate verifies (5) in both chiralities and every bend/source column.

## Connection

The collective and relative generators give
$G=-\frac12\sum_AQ_AR_A$.
The mixed one-relative-generator compression vanishes for all bends. Hence

$$
\boxed{
F_\eta^*\partial_rF_\nu=0,\qquad
K_\eta^*\partial_rK_\nu
=\frac{\lambda_r}{2}\langle\eta,\nu\rangle I.
}
\tag{7}
$$

Thus the entire eight-bend active frame has zero aspect-ratio connection, not merely its diagonal entries. This does not mean its image is constant: $\partial_rF_\nu$ is entirely normal to the active $128$ dimensional subspace of $W$.

In the $\theta$ coordinate, its normal Gram is

$$
\boxed{
(\partial_\theta F_\eta)^*(\partial_\theta F_\nu)
=2\langle\eta,\nu\rangle I+2\rho_U(\eta\wedge\nu).
}
\tag{8}
$$

Here the actual rotation generator is

$$
\rho_U(\eta\wedge\nu)=
\begin{cases}
|\eta\rangle\langle\nu|-|\nu\rangle\langle\eta|,&U_B,\\
\frac12\gamma^{\eta,\nu},&U_F.
\end{cases}
$$

In particular $(\partial_\theta F_\eta)^*\partial_\theta F_\eta=2I$ for a unit bend. In the $r$ coordinate (8) is multiplied by $\theta_r^2$, and

$$
F_\eta^*\partial_r^2F_\nu
=-\theta_r^2\bigl[2\langle\eta,\nu\rangle I+
2\rho_U(\eta\wedge\nu)\bigr].
\tag{9}
$$

The $\theta_{rr}$ term drops out by (7).

As a map on all source and bend labels, the normal derivative has squared singular values $16,9,4,1,0$, with respective multiplicities $1,8,28,56,35$. Its kernel is precisely the symmetric traceless tensor in $U_B\otimes\mathbb R^8$. This concerns the normal motion of the active subspace, not a new kernel of the crossing vertex itself.

## Finite overlap

Write $\delta=\theta-\theta_0$, $x=\cos\delta$, $y=\sin\delta$, and let $u,v$ be real bend directions. The exact cross-parameter overlap, with the final direction $v$ in the bra, is

$$
N_{\pm;v,u}(\delta)
=F_{\pm,v}(\theta)^*F_{\pm,u}(\theta_0).
$$

The explicit blocks of (6) give

$$
\boxed{
\begin{aligned}
N_{v,u}|_{U_B}
&=x^2(v\cdot u)I+y^2|u\rangle\langle v|
-x^2y^2|v\rangle\langle u|,\\
N_{v,u}|_{U_F}
&=x^3(v\cdot u)I+\frac{xy^2}{2}\gamma(u)\gamma(v).
\end{aligned}}
\tag{10}
$$

The two orientations share the bosonic expression and use their respective chiral spin blocks. In particular,

$$
N_{v,u}(\delta)
=(v\cdot u)I+
\delta^2\bigl[-(v\cdot u)I+\rho_U(u\wedge v)\bigr]
+O(\delta^4).
\tag{11}
$$

The non-scalar overlap shows why retaining only the zero active connection in (7) does not justify a constant nine-dimensional auxiliary factor along a varying-ratio path.

## Long-pair source

Take the original full decorated dark vector at $(a_0,b_0)$ and bend $u$,

$$
\psi_C^{(0)}=
\bigl((K_{+,u}(\theta_0)\widehat\otimes I)C,
-(I\widehat\otimes K_{-,u}(\theta_0))C\bigr).
$$

Transport its coefficient by the leading rootwise parallel frame. Observation with the long-pair vertex at the new ratio and bend $v$ gives exactly

$$
\boxed{
L_{P,v}(\theta)\psi_C^{(0)}
=\sqrt{\lambda(\theta)\lambda(\theta_0)}
\bigl[N_{+;v,u}(\delta)\widehat\otimes I
-I\widehat\otimes N_{-;v,u}(\delta)\bigr]C .
}
\tag{12}
$$

Every first parameter jet vanishes. For different bends, the first possible jet is second order:

$$
\left.\partial_\delta^2
L_{P,v}(\theta)\psi_C^{(0)}\right|_0
=2\lambda_0
\bigl[\rho_{U_+}(u\wedge v)\widehat\otimes I
-I\widehat\otimes\rho_{U_-}(u\wedge v)\bigr]C.
\tag{13}
$$

For nonparallel bends this is a nonzero operator, though it need not be injective. In an $r$ derivative its coefficient acquires $\theta_r^2$. Scale derivatives cancel because all lower terms in (12) cancel.

For the same unit bend, (10) is diagonal on three source sectors:

$$
\begin{aligned}
N_{u,u}(\delta)
&=f_\parallel(\delta)\Pi_{B,u}
+f_\perp(\delta)\Pi_{B,u^\perp}
+f_F(\delta)\Pi_F,\\
f_\parallel&=(7+\cos4\delta)/8,\qquad
f_\perp=(1+\cos2\delta)/2,\qquad
f_F=(7\cos\delta+\cos3\delta)/8 .
\end{aligned}
\tag{14}
$$

All three functions start as $1-\delta^2$. Their fourth derivatives are $32,8,11$. Therefore the first possibly nonzero same-bend long-pair parameter jet is fourth order:

$$
\boxed{
\left.\partial_\delta^4L_{P,u}(\theta)\psi_C^{(0)}
\right|_0
=\lambda_0
\bigl[D_+\widehat\otimes I-I\widehat\otimes D_-\bigr]C,
\quad
D=32\Pi_{B,u}+8\Pi_{B,u^\perp}+11\Pi_F .
}
\tag{15}
$$

This is nonzero on mismatched sectors. It vanishes on the matched $1$, $7$, and $8$ dimensional sectors, and (14) shows that those matched sectors cancel for every ratio, not just through a finite jet.

Equations (12)–(15) are geometric coefficient observations in a parallel frame. They are not time-evolution formulas and do not imply that the displayed jets survive a centered oscillatory passage integral.

## Protected remainder

There is an exact stronger qualification for a fixed physical bend $u$. Even allowing arbitrary common functions $a(q),b(q)$, the Yukawa-free first-vertex model retains nonzero invariant subspaces orthogonal to $P$.

The three overlap functions in (14) are the characteristic functions of the finite scalar measures

| Source sector | Scalar measure |
| --- | --- |
| $B,u$ | Weight $7/8$ at $0$, and $1/16$ at each of $\pm4$ |
| $B,u^\perp$ | Weight $1/2$ at $0$, and $1/4$ at each of $\pm2$ |
| $F$ | Weight $7/16$ at each of $\pm1$, and $1/16$ at each of $\pm3$ |

The constant cyclic subspace generated by the ratio family therefore identifies the normalized splitting vector in sector $j$ with
$x\mapsto x\otimes e^{i\theta\omega}$ in
$\operatorname{Ran}\Pi_j\otimes L^2(\mu_j)$.
Adding the long state gives scalar auxiliary dimensions $4,4,5$. The two orientations have identical scalar measures and identical scalar auxiliary operators in each matched sector. Varying $\theta(q)$ changes their common coupling vector; varying $\lambda(q)$ changes its common size. A common slow scalar differential operator preserves this constant factorization.

The antisymmetric auxiliary tensor subspace remains invariant and is orthogonal to the long-pair vector. Thus the matched coefficient space

$$
\bigoplus_{j\in\{B,u;\ B,u^\perp;\ F\}}
\operatorname{Ran}(\Pi_{j,+}\widehat\otimes\Pi_{j,-})
\widehat\otimes\mathcal F_C
\tag{16}
$$

remains $P$-invisible in this specified fixed-bend Yukawa-free model for arbitrary ratio variation. Its fast coefficient dimension is $1^2+7^2+8^2=114$.

This is a scalar-chain cancellation, not antisymmetry of the complete fast factors. It does not claim invariance after the bend direction also varies, after the actual Yukawa term is restored, or after higher-order metric and virtual coefficients are included.

## Scope

Aspect-ratio motion gives no first-order active auxiliary connection. Its normal motion nevertheless produces non-scalar finite overlaps and the actual long-pair source jets (13) and (15). Hence the entire arbitrary-coefficient, all-bend cancellation of the frozen nine-dimensional auxiliary model cannot be carried along ratio motion merely by declaring the active connection identical. Conversely, ratio motion at one fixed bend still has the protected matched-sector subspace (16).

The remaining issue is the complete covariant generator along the physical path, including bend variation, internal Yukawa transport, and contributions from omitted occupations. The local jets and the protected model just derived delimit that issue. Neither establishes the actual asymptotic escape amplitude.
