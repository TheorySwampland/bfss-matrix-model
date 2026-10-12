# Global physical frame reduction

## Result

The physical Hamiltonian admits an exact global reduction to the range of the first-root analysis map, provided that range carries the norm of its minimal physical preimage and the core is retained as an additional component. The reduced object is a closed self-adjoint form pencil at the spectral parameter. Its zero eigenspace is exactly equivalent to the corresponding physical eigenspace below a polynomially large eliminated gap.

This construction does not assume symmetry of the local cross-chart operator from [Block frame connection](block-frame-connection.md). It does not require a sharp spectral projection of $T^*T$ to preserve the Hamiltonian form domain. Its cost is explicit: the coefficient metric and form domain retain the global range constraints, the core remains present, and the reduced form is not yet identified with a direct sum of canonical slow Hamiltonians.

The subsequent [common frame connection](common-frame-connection.md) constructs ordinary self-adjoint coefficient charges and both strong form-domain intertwiners. The [bounded compatibility comparison](compatible-form-comparison.md) then replaces the inverse range metric by an explicit Gram penalty and proves two-sided mass-scale resolvent comparison. That approximate ordinary-domain comparison complements the exact kernel correspondence here; it does not transfer embedded atoms automatically.

The new input is an estimate on **all physical form vectors**, not just eigenvectors. For the analysis map $F_R$ defined below,

$$
\boxed{
\|u\|^2-\|F_Ru\|_{\mathcal K}^2
\le a_{N,R}q_N[u]+b_{N,R}\|u\|^2,
\qquad u\in V_N=D(q_N),
}
\tag{1}
$$

where, at $R\ge C_0N^{19/2}$,

$$
\begin{aligned}
a_{N,R}&=\frac{CN^{9/2}}R,\\
b_{N,R}&=C\left(
\frac{N^{9/2}}R+\frac{N^{10}}{R^2}
+\frac{N^{57/2}}{R^3}\right).
\end{aligned}
\tag{2}
$$

The fixed prefactor $C_0$ can be chosen so that $b_{N,R}\le1/4$. No eigenstate equation, positive exterior norm, or radius moment is used in (1). The eliminated form subspace consequently has gap

$$
g_{N,R}=\frac{1-b_{N,R}}{a_{N,R}}
\ge cR/N^{9/2}.
\tag{3}
$$

This note derives (1), then proves the required quotient-form construction directly. Written 2026-10-12, twelfth batch; no separate independent review has been added.

## Physical analysis map

Choose smooth real radial multipliers $\rho_0,\rho_1$ with

$$
\rho_0^2+\rho_1^2=1,\qquad
\rho_1=0\ (r\le R),\qquad
\rho_1=1\ (r\ge2R),\qquad
|\nabla\rho_0|+|\nabla\rho_1|\le C/R.
\tag{4}
$$

A sine/cosine interpolation gives these properties. Use the complete homogeneous binary root partition $\{\chi_\alpha\}$ and exact physical slice maps $U_\alpha$ from [Ordered root partition](root-partition.md). Each selected fast line has an even equivariant isometry $J_\alpha$ and projection $P_\alpha=J_\alpha J_\alpha^*$. Choose the fixed fast gate $\zeta(t)$ to be one on $t\le1$, zero on $t\ge2$, and a cosine of a smooth transition angle. Its complementary sine gate then has the same bounded derivative.

Define

$$
(T\phi)_\alpha
=J_\alpha^*U_\alpha\zeta(t_\alpha)\chi_\alpha\phi,
\qquad
F_Ru=(\rho_0u,T\rho_1u).
\tag{5}
$$

The coefficient ambient space is

$$
\mathcal K=\mathcal H_N\oplus
\bigoplus_\alpha\mathcal H_{{\rm slow},\alpha}^{\rm phys}.
\tag{6}
$$

The first component is supported in $r\le2R$. The other components obey the ordinary physical block Gauss constraints. The range of $F_R$ has compatibility conditions; it is not asserted to be the full direct sum (6).

Contractivity of the fiber rows and the quadratic partitions give

$$
0\le F_R^*F_R\le I,\qquad
F_R^*(u_0,\eta)=\rho_0u_0+\rho_1T^*\eta.
\tag{7}
$$

For a physical $u$, write

$$
\phi_\alpha=\chi_\alpha\rho_1u,\quad
v_\alpha=U_\alpha\zeta(t_\alpha)\phi_\alpha,\quad
w_\alpha=(1-P_\alpha)v_\alpha.
\tag{8}
$$

The norm defect has the exact positive decomposition

$$
\boxed{
\|u\|^2-\|F_Ru\|_{\mathcal K}^2
=\sum_\alpha\|(1-\zeta_\alpha^2)^{1/2}\phi_\alpha\|^2
+\sum_\alpha\|w_\alpha\|^2.
}
\tag{9}
$$

There is no discarded radial core. This is why the following global coercivity can hold without a separate core gap.

## Estimate on the whole form domain

Put $M=\|u\|^2$,
$Q_0=\sum_\alpha q_N[\phi_\alpha]$, and
$Q_1=\sum_\alpha q_N[\zeta_\alpha\phi_\alpha]$.
Scalar IMS for (4), followed by the angular partition, gives

$$
Q_0\le q_N[u]+\frac{CN^4}{R^2}M.
\tag{10}
$$

Nonnegativity of the unused radial component justifies dropping it. No eigenvalue equation is involved.

The same weighted physical form estimate used in [First block line projection](block-line-projection.md) gives

$$
\begin{aligned}
\mathcal T_2
&:=\sum_\alpha\int t_\alpha^2|\phi_\alpha|^2\\
&\le CN^3\left[
\frac{Q_0}{R^2}
+\left(\frac{C_N}R+\frac1{R^4}\right)M\right],
\qquad C_N=4\sqrt{2N(N^2-1)}.
\end{aligned}
\tag{11}
$$

The first term in (9) is at most $\mathcal T_2$. The moving root frame has
$|\nabla t_\alpha|\le CN^{3/2}$. Applying IMS with the sine/cosine fast pair separately on each branch therefore gives

$$
Q_1\le Q_0+CN^3\mathcal T_2.
\tag{12}
$$

Here the derivative is supported where $1<t_\alpha<2$, whose probability is bounded by its $t_\alpha^2$ moment. The nonnegative complementary form can again be dropped.

For the second term in (9), use the all-charge curvature grouping of [Ordered block Schur form, equations (16)–(17)](block-schur.md). Take any fixed fast tube radius $h>2$. Every $v_\alpha$ is supported strictly inside that tube. Its slow support has $B\ge R/2$ and $g\ge B/(16N^{3/2})$. The full tube inequality and the selected frozen gap imply

$$
\begin{aligned}
\frac{c}{N^{9/2}}\int B\|(1-P_\alpha)v_\alpha\|_f^2
&\le q_N[\zeta_\alpha\phi_\alpha]\\
&\quad+C\int
\left(\frac{N^{24}}{B^2}+\frac{N^{11/2}}B\right)
\|v_\alpha\|_f^2.
\end{aligned}
\tag{13}
$$

Only the all-vector tube inequality is used here. There is no complement boundary condition, compact-line substitution, or Hamiltonian inverse in this step. The original selected Gaussian projection acts on the complete fast fiber.

Summing (13) and using $B\ge R/2$ gives

$$
\sum_\alpha\|w_\alpha\|^2
\le\frac{CN^{9/2}}R Q_1
+C\left(\frac{N^{57/2}}{R^3}
+\frac{N^{10}}{R^2}\right)M.
\tag{14}
$$

Combining (9), (12), and (14), the coefficient of $\mathcal T_2$ is at most
$1+CN^{15/2}/R$, which is bounded at the stipulated scale. Equations (10)–(11) now prove (1)–(2); the smaller terms
$N^{17/2}R^{-3}$, $N^7R^{-4}$, and $N^3R^{-4}$ are covered by (2).

Begin with physical compact form-core vectors. All localizations are gauge invariant, and the exact slice maps retain physical equivariance. The weighted estimates and tube inequality apply after the same branch-core approximation as in their derivations. Since $F_R$ is bounded on the physical Hilbert space, passage to a sequence converging in the Hamiltonian form norm proves (1) on all $V_N$. No global kinetic, quartic, or radius moment is introduced by that passage.

For a bounded global spectral subspace, (1) immediately gives the operator estimate

$$
\left\|(I-F_R^*F_R)^{1/2}
\mathbf1_{[0,E]}(H_N)\right\|^2
\le a_{N,R}E+b_{N,R}.
\tag{15}
$$

In particular, entire massive spectral windows have small analysis defect if $R/N^{19/2}\to\infty$. Equation (15) includes the core component of $F_R$ and does not assert exterior escape.

## Coefficient Hilbert space

For this section abbreviate $F=F_R$, $a=a_{N,R}$, $b=b_{N,R}$,
$g=(1-b)/a$, and $h=1/a$. Let

$$
\mathcal N=\ker F\subset\mathcal H_N,\qquad
\mathcal N_V=V_N\cap\mathcal N.
\tag{16}
$$

Give $\mathcal E=\operatorname{ran}F$ the norm

$$
\|\eta\|_{\mathcal E}
=\inf\{\|u\|_{\mathcal H_N}:Fu=\eta\}.
\tag{17}
$$

The infimum is attained at the unique preimage in $\mathcal N^\perp$. Thus $\mathcal E$ is the complete quotient Hilbert space $\mathcal H_N/\mathcal N$, identified with its coefficient image. The natural inclusion $\mathcal E\to\mathcal K$ is a contraction:

$$
\|\eta\|_{\mathcal K}\le\|\eta\|_{\mathcal E}.
\tag{18}
$$

If $G=FF^*$ on $\overline{\operatorname{ran}F}\subset\mathcal K$, the same norm is $\|G^{-1/2}\eta\|_{\mathcal K}$ on $\operatorname{ran}F$. No bounded inverse for $G$ is claimed. Working with (17) avoids replacing this form metric by a nonexistent uniformly bounded matrix.

Set

$$
\mathcal D=F(V_N)\subset\mathcal E.
\tag{19}
$$

This is dense in $\mathcal E$, since $V_N$ is dense in $\mathcal H_N$ and $F:\mathcal H_N\to\mathcal E$ is contractive. The invisible form subspace $\mathcal N_V$ is closed in $V_N$. Equation (1) gives

$$
q_N[k]\ge g\|k\|^2\qquad(k\in\mathcal N_V).
\tag{20}
$$

No assertion that $\mathcal N_V$ is dense in the full Hilbert kernel $\mathcal N$ is needed below. If a complementary self-adjoint operator is desired, restrict its Hilbert space to $\overline{\mathcal N_V}$; the form (20) is dense and closed there. This distinction avoids an unproved projection-domain statement.

## Variational lift

Fix $0\le\varepsilon<g$ and let
$q_\varepsilon=q_N-\varepsilon\langle\cdot,\cdot\rangle$.
For each $\eta\in\mathcal D$, there is a unique vector $Z_\varepsilon\eta\in V_N$ satisfying

$$
\boxed{
FZ_\varepsilon\eta=\eta,\qquad
q_\varepsilon[k,Z_\varepsilon\eta]=0
\quad(k\in\mathcal N_V).
}
\tag{21}
$$

To construct it, choose any $u\in V_N$ with $Fu=\eta$. On $\mathcal N_V$,
$q_\varepsilon[k]\ge(1-\varepsilon/g)q_N[k]$, so this is a complete coercive inner product. Riesz representation gives a unique $k_u\in\mathcal N_V$ with
$q_\varepsilon[k,k_u]=q_\varepsilon[k,u]$. Set $Z_\varepsilon\eta=u-k_u$. Changing the initial preimage by a vector of $\mathcal N_V$ changes $k_u$ by that same vector, proving independence and linearity.

The lift minimizes the physical energy at fixed coefficient:

$$
q_\varepsilon[Z_\varepsilon\eta]
=\min_{\substack{u\in V_N\\Fu=\eta}}q_\varepsilon[u].
\tag{22}
$$

Indeed any other preimage is $Z_\varepsilon\eta+k$, and (21) makes its form equal to
$q_\varepsilon[Z_\varepsilon\eta]+q_\varepsilon[k]$.
Define the reduced form

$$
s_\varepsilon[\xi,\eta]
=q_\varepsilon[Z_\varepsilon\xi,Z_\varepsilon\eta],
\qquad \xi,\eta\in\mathcal D.
\tag{23}
$$

## Closed form and exact kernel

The form $s_\varepsilon$ is closed and semibounded on the fixed dense domain $\mathcal D$ in $\mathcal E$. Here is the coercivity needed for that statement. Equations (1) and (18) imply

$$
A[u]:=q_N[u]+h\|Fu\|_{\mathcal E}^2
\ge g\|u\|^2.
\tag{24}
$$

Consequently

$$
\begin{aligned}
q_\varepsilon[u]+h\|Fu\|_{\mathcal E}^2
&=A[u]-\varepsilon\|u\|^2\\
&\ge(1-\varepsilon/g)A[u].
\end{aligned}
\tag{25}
$$

The left side defines a positive Hilbert norm equivalent to the physical form norm: (24) controls the physical norm, it also contains $q_N$, and its upper bound follows from
$\|Fu\|_{\mathcal E}\le\|u\|$. Its quotient by the closed subspace $\mathcal N_V$ is complete. By (22) that quotient norm is exactly

$$
\left(s_\varepsilon[\eta]+h\|\eta\|_{\mathcal E}^2\right)^{1/2}.
\tag{26}
$$

This proves closedness and $s_\varepsilon\ge-h$ in the $\mathcal E$ metric. Let $S_\varepsilon$ be the associated self-adjoint operator. It is a spectral-parameter-dependent pencil; no energy-independent local operator is substituted for it.

The kernel correspondence is exact:

$$
\boxed{
F:\ker(H_N-\varepsilon)
\longrightarrow\ker S_\varepsilon
\text{ is a bijection, with inverse }Z_\varepsilon.
}
\tag{27}
$$

For a physical eigenvector $\Psi$, its weak equation on $\mathcal N_V$ and (21) imply $\Psi=Z_\varepsilon F\Psi$. Its weak equation on $Z_\varepsilon\mathcal D$ gives $s_\varepsilon[\xi,F\Psi]=0$. Also $F\Psi\ne0$ by (20).

Conversely, if $\eta\in\ker S_\varepsilon$, every $v\in V_N$ decomposes exactly as

$$
v=Z_\varepsilon Fv+k_v,\qquad k_v\in\mathcal N_V.
\tag{28}
$$

Equations (21) and (23) then give
$q_N[v,Z_\varepsilon\eta]=\varepsilon\langle v,Z_\varepsilon\eta\rangle$ for all $v\in V_N$. The operator associated with the original closed form is $H_N$, so the lift belongs to $D(H_N)$ and is an actual eigenvector. This proves (27), not merely a relation between formal equations.

For an eigenvector and its coefficient, (1) also gives

$$
(1-b-a\varepsilon)\|\Psi\|^2
\le\|F\Psi\|_{\mathcal K}^2
\le\|F\Psi\|_{\mathcal E}^2
\le\|\Psi\|^2.
\tag{29}
$$

Thus the standard coefficient norm retains nearly all physical norm when $b+a\varepsilon$ is small. The quotient metric is still needed for the general form domain and cannot be discarded merely because (29) holds on an eigenspace.

## Source and energy derivative

The same reduction retains an arbitrary physical form-dual source. If $u\in V_N$ solves

$$
q_\varepsilon[v,u]=f[v]\qquad(v\in V_N),
\qquad f\in V_N^*,
\tag{30}
$$

then $\eta=Fu$ satisfies

$$
\boxed{s_\varepsilon[\xi,\eta]=f[Z_\varepsilon\xi]
\qquad(\xi\in\mathcal D).}
\tag{31}
$$

To see this, $u-Z_\varepsilon\eta\in\mathcal N_V$, so its pairing with the lifted test vanishes by (21). The remaining invisible component is the unique solution of
$q_\varepsilon[k,u-Z_\varepsilon\eta]=f[k]$ on $\mathcal N_V$.
The lift obeys

$$
\|Z_\varepsilon\eta\|^2
\le\frac{s_\varepsilon[\eta]+h\|\eta\|_{\mathcal E}^2}{g-\varepsilon},
\qquad
q_N[Z_\varepsilon\eta]
\le\frac{s_\varepsilon[\eta]+h\|\eta\|_{\mathcal E}^2}
{1-\varepsilon/g}.
\tag{32}
$$

Thus (31) is continuous in the reduced form norm and does not differentiate an $L^2$ source.

On each compact interval below $g$, $Z_\varepsilon$ depends analytically on $\varepsilon$ as a map from the reduced form domain to $V_N$. This follows directly from the Riesz equation in the $q_N$ inner product on $\mathcal N_V$: the operator to invert is $I-\varepsilon B$, with $B$ the bounded norm-form operator satisfying $0\le B\le1/g$. Differentiating (23), the derivatives of the lifts lie in $\mathcal N_V$ and their mixed terms vanish by (21). Hence

$$
\boxed{
\frac{d}{d\varepsilon}s_\varepsilon[\xi,\eta]
=-\langle Z_\varepsilon\xi,Z_\varepsilon\eta\rangle.
}
\tag{33}
$$

In particular $-\partial_\varepsilon s_\varepsilon[\eta]\ge\|\eta\|_{\mathcal E}^2$. This fixes the physical normalization of the pencil's energy derivative. It does not by itself locate a zero of that pencil.

## Relation to local coefficients

For an actual mass-window eigenvector, (7) gives

$$
\Psi-F_R^*F_R\Psi
=\rho_1\bigl(\rho_1\Psi-T^*T\rho_1\Psi\bigr).
\tag{34}
$$

The [weighted reconstruction theorem](block-reconstruction.md) therefore implies, at its established scale $R\gg N^{23/2}$,

$$
\left\|\sqrt r\,(\Psi-F_R^*F_R\Psi)\right\|
\le CN^{9/4}\sqrt{\nu(R)}.
\tag{35}
$$

The exact variational lift of $F_R\Psi$ is $\Psi$, while $F_R^*F_R\Psi$ is its explicit local synthesis. Equation (35) controls their physical first-moment difference on that actual eigenspace. It does not assert that $F_R^*$ is a right inverse on arbitrary coefficients; in general $F_RF_R^*=G\ne I$.

The direct local charge equation and its cross-chart $K$ remain useful for calculating $s_\varepsilon$. They are not required to prove its symmetry or the exact correspondence (27). Ordinary physical gauge constraints and the common physical range of $F_R$ are built into the latter construction, even though the selected spinor differs between branches.

The remaining task is substantive. The reduced space contains an unrestricted core component, and its range norm and domain are nonlocal. No comparison of this exact global pencil with a tractable sum of the core and canonical slow forms has been established. Neither the natural-core count nor physical internal-threshold propagation follows from (27). The result supplies a symmetric global framework and a polynomial invisible-state gap; proving that its kernel is absent in a massive window, or constructing such a kernel, remains equivalent to the original point-spectrum problem.
