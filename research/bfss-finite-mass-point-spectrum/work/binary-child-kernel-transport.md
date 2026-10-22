# Transport of the complete child kernel

## Result

The anisotropic child dilation used in the actual binary channel has no hidden connection within the child zero-mode space. This remains true when that space has several vectors. With the radial physical child cutoff, its only frame connection is a radial Gram-normalization term that is flat and smaller than the known channel errors.

Let $\mathcal Z=\ker H_n$, $n\ge2$, in the full physical child Hilbert space and let $P$ be its orthogonal projection. The rank-one child has no coordinates and all transport statements below are trivial. The accepted [singlet and parity proposition](../input/openai/threshold-bound-state/sections/02-algebra.tex), `prop:singlet-parity`, applies to every vector of $\mathcal Z$, without a uniqueness assumption. The fixed-rank exterior estimate gives uniform moments on its unit sphere, as made explicit in [the full-kernel observation note](binary-full-kernel-observation.md).

For a real $9\times9$ matrix $M$, write

$$
A_M=-i\left(\sum_a(MU^a)\cdot\nabla_{U^a}
                 +\frac{d}{2}\operatorname{tr}M\right),
\qquad d=n^2-1.
\tag{1}
$$

For symmetric $M$, this is the quadratic dilation generator already used in [the threshold primitive](binary-quadratic-threshold-primitive.md). For antisymmetric $M$, it is an orbital rotation generator, with the sign determined by (1). For every real radial smooth compact cutoff $\chi(|U|)$,

$$
\boxed{
P A_M P=0,
\qquad
P\chi A_M\chi P=0.
}
\tag{2}
$$

Both equations are identities of matrix elements on the complete physical kernel. They do not assert that $A_M$ kills its vectors. In fact the symmetric dilation source is nonzero by the static Gram identity in the threshold note.

Put $\kappa=\sqrt{n/(n+1)}$, $c=C/\kappa$, $r=|c|$, and

$$
B(\omega)=\frac12(I+\omega\omega^{\mathsf T}),
\qquad
\mathcal U_C=e^{i r^{-3}A_{B(\omega)}},
\qquad \omega=c/r.
\tag{3}
$$

The uncut kernel embedding $\mathcal J_C=\mathcal U_CP$ then has exactly zero connection:

$$
\boxed{\mathcal J_C^*\partial_{C_i}\mathcal J_C=0.}
\tag{4}
$$

For the cutoff kernel embedding, choose $L(C)=\delta_n r$, write $\chi_L=\chi(|U|/L)$, and define

$$
G(C)=P\chi_L^2P|_{\mathcal Z},
\qquad
\mathcal V_C=\mathcal U_C\chi_LP\,G(C)^{-1/2}.
\tag{5}
$$

For sufficiently large fixed $r$, $G$ is positive and $\mathcal V_C$ is an isometry on $\mathcal Z$. Its connection is radial and obeys, for every fixed $2<s<5/2$,

$$
\boxed{
\mathcal V_C^*d\mathcal V_C=\mathcal A_r(r)\,dr,
\qquad
\|\mathcal A_r(r)\|\le C_{n,s}r^{-1-4s}.
}
\tag{6}
$$

It can therefore be removed by a unitary change of child-kernel frame tending to the identity as $I+O_{n,s}(r^{-4s})$. This change preserves the channel amplitude operator at infinity. It does not remove the separate fast-vacuum connection, the child-cutoff energy, or the actual inner-boundary source.

## Domain and uncut identity

For symmetric $B$, the actual identity $H_n(f_B\Omega)=-iA_B\Omega$ from the threshold note gives

$$
\langle\Phi,A_B\Omega\rangle=0,
\qquad \Phi,\Omega\in\mathcal Z.
\tag{7}
$$

Its domain is already closed: $f_B\Omega\in D(H_n^3)$ and $A_B\Omega\in D(H_n^2)$. For antisymmetric $M$, singlet invariance gives $L_{ij}\Omega=-J^F_{ij}\Omega$ distributionally. The fermionic generator is bounded at each fixed rank, so the orbital rotation also has its closed-domain meaning on $\mathcal Z$. Its kernel matrix elements vanish because a spatial two-form has no invariant vector between Spin(9) singlets. This proves the first part of (2).

All these maps are bounded from the fixed-rank kernel with its $L^2$ norm into the child Hilbert space. One may use the uniform moment and graph bounds directly, or the finite-dimensionality established in the full-kernel observation note. No bound uniform in $n$ is inferred.

## Exact radial-current identity

The cutoff version of (7) is stronger than a small-tail approximation. Its trace part uses a conserved mixed current, not a pointwise assertion that the zero-mode current is zero.

For $\Phi,\Omega\in\mathcal Z$, local elliptic regularity and the Hermitian multiplication potential give

$$
\nabla_U\cdot
\left(\Phi^\dagger\nabla_U\Omega
       -(\nabla_U\Phi)^\dagger\Omega\right)=0.
\tag{8}
$$

Integrating over a ball in the full canonical child coordinate space yields

$$
\int_{|U|=t}
\left(\Phi^\dagger\partial_t\Omega
       -(\partial_t\Phi)^\dagger\Omega\right)dS=0
\qquad(t>0).
\tag{9}
$$

There is no inner boundary: both vectors are regular at the origin. No asymptotic boundary value is used. Put $D=9d$ and $h(t)=\int_{S^{D-1}}\Phi(t\nu)^\dagger\Omega(t\nu)\,d\nu$. Equation (9) identifies the integrated derivative in either slot with $h'(t)/2$. Hence

$$
\begin{aligned}
\langle\Phi,\chi A_I\chi\Omega\rangle
&=-\frac{i}{2}\int_0^\infty
 \partial_t\left(t^D\chi(t)^2h(t)\right)\,dt\\
&=0.
\end{aligned}
\tag{10}
$$

For symmetric traceless $B$, the operator-valued expression $P\chi A_B\chi P$ transforms in the $44$, while both kernel arguments and $\chi$ are invariant; it is therefore zero. The antisymmetric part transforms in the $36$ and vanishes for the same reason. Together with (10), this proves the cutoff identity in (2) for every real $M$.

Equation (9) is an integrated mixed radial Wronskian identity. It does not claim that the full vector-valued ground-state current vanishes at each configuration.

## Dilation and Gram connection

For any smooth real invertible spatial matrix $g(C)$ with positive determinant, its coordinate unitary is

$$
(\mathcal U_gf)(U)=\det(g)^{d/2}f(gU).
\tag{11}
$$

A direct first derivative gives

$$
\mathcal U_g^*d\mathcal U_g=iA_M,
\qquad M=(dg)g^{-1}.
\tag{12}
$$

The matrix $M$ need not be symmetric, which is why the rotation part of (2) is required. Formula (12) only uses one coordinate-generator domain. It does not require $A_B^2\Omega\in L^2$. Apply it to $g=e^{r^{-3}B(\omega)}$ and compress with $P$; the first identity in (2) proves (4) exactly, including angular derivatives of $B$.

With the cutoff, its second identity instead gives

$$
P\chi_L\mathcal U_C^*d\mathcal U_C\chi_LP=0.
\tag{13}
$$

Thus differentiation of (5) leaves only

$$
\boxed{
\mathcal V_C^*d\mathcal V_C
=\frac12G^{-1/2}(dG)G^{-1/2}
 +G^{1/2}d(G^{-1/2}).
}
\tag{14}
$$

This expression is anti-Hermitian, as follows also by differentiating $\mathcal V_C^*\mathcal V_C=I$. It need not vanish: the compressed cutoff matrices $G(r)$ and $G'(r)$ are not assumed to commute.

The fixed-rank uniform moment bound gives

$$
\|G-I\|\le C_{n,s}r^{-2s},
\qquad
\left\|\frac{dG}{dr}\right\|
\le C_{n,s}r^{-1-2s}.
\tag{15}
$$

Indeed $1-\chi_L^2$ is supported in the child tail, while $\partial_r\chi_L$ is $O(r^{-1})$ on that same tail. Analytic functional calculus for $G$ near $I$ shows that the terms linear in $dG$ cancel in (14), leaving

$$
\|\mathcal V_C^*d\mathcal V_C\|
\le C\|G-I\|\,\|dG\|.
\tag{16}
$$

Since $G$ depends only on $r$, (15)–(16) prove (6). Its curvature is zero: both the exterior derivative and the wedge square of this radial one-form vanish. Solve $O'(r)=-\mathcal A_r(r)O(r)$ with $O(\infty)=I$. Integrability of (6) gives a unitary $O(r)$ satisfying

$$
\|O(r)-I\|\le C_{n,s}r^{-4s},
\qquad
(\mathcal V_CO(r))^*d(\mathcal V_CO(r))=0.
\tag{17}
$$

This is a change of frame within the same physical child bundle, so its fiber projection and the observation operator do not change. The identity limit in (17) fixes its amplitude pairing at infinity as well.

## Geometric form and cutoff cost

The zero connection does not say that the child frame is constant. Its derivatives lie orthogonally to the transported kernel. For the uncut frame, define the positive kernel operators

$$
\mathsf G_0=(A_I|_{\mathcal Z})^*A_I|_{\mathcal Z},
\qquad
\mathsf G_2=\frac1{44}\sum_{a=1}^{44}
(A_{T_a}|_{\mathcal Z})^*A_{T_a}|_{\mathcal Z},
\tag{18}
$$

where $T_a$ is an orthonormal basis of real symmetric traceless matrices. These are Gram forms of first derivatives; no second dilation domain is being asserted. Rotational invariance implies

$$
(A_B|_{\mathcal Z})^*A_C|_{\mathcal Z}
=\operatorname{tr}(B_0C_0)\mathsf G_2
 +\frac{\operatorname{tr}B\operatorname{tr}C}{81}\mathsf G_0
\tag{19}
$$

for symmetric $B,C$, where $B_0=B-(\operatorname{tr}B)I/9$. Consequently the derivative metric of (3) has the fixed-rank expansion

$$
\boxed{
\sum_i(\partial_{C_i}\mathcal J_C)^*
             (\partial_{C_i}\mathcal J_C)
=\kappa^{-2}r^{-8}
 \left(6\mathsf G_2+\frac{25}{9}\mathsf G_0\right)
 +O_n(r^{-11}).
}
\tag{20}
$$

To obtain the coefficient, the radial derivative is $-3r^{-4}A_{B(\omega)}$. For each unit tangent vector $\eta$, the leading angular derivative is $r^{-4}A_{(\eta\omega^{\mathsf T}+\omega\eta^{\mathsf T})/2}$. The identities $\operatorname{tr}B=5$, $\operatorname{tr}B_0^2=2/9$, and $\operatorname{tr}[(\eta\omega^{\mathsf T}+\omega\eta^{\mathsf T})/2]^2=1/2$ give (20) after summing eight tangent directions. The remainder follows from the matrix logarithmic derivative in (12); its next coefficient is $O(r^{-7})$, and every coordinate generator is bounded on the fixed-rank kernel.

For the explicitly defined child family $H^{\mathrm{dil}}(C)=\mathcal U_CH_n\mathcal U_C^*$, form compression of $H^{\mathrm{dil}}(C)-\Delta_C/2$ to $\mathcal J_C$ is therefore the free center kinetic form plus one half of (20). This statement is about that child family, not the full parent effective Hamiltonian. It neither replaces the higher actual Schur coefficients nor discards the off-diagonal derivative response.

The physical child cutoff has its own positive cost. On the Gram-normalized cutoff space it is exactly

$$
\begin{aligned}
\mathcal V_C^*H^{\mathrm{dil}}(C)\mathcal V_C
&=\frac12G^{-1/2}
 P|\nabla_U\chi_L|^2P\,G^{-1/2},\\
\left\|\mathcal V_C^*H^{\mathrm{dil}}(C)\mathcal V_C\right\|
&\le C_{n,s}r^{-2-2s}.
\end{aligned}
\tag{21}
$$

The first line is the exact zero-mode multiplier identity, polarized on the full kernel. The center derivative of the cutoff has the same squared-norm upper bound. With only $s<5/2$, (21) does not give an $r^{-8}$ bound on the complete cutoff geometric form. Flatness of its connection removes no positive cutoff energy. This is one reason the clean uncut metric (20) cannot be substituted for the entire actual expanding-support remainder.

## Exact angular constraint

The accepted singlet proposition also constrains the full physical channel at each exterior radius, not only its leading asymptotic. Let $E(C)$ be the complete Gram-normalized physical embedding from the full-kernel observation note, including its actual fast reference and density conjugation. Its equivariance and the singlet property of both physical kernels imply

$$
\boxed{
E(t\omega)^*\widetilde\Psi
=\bigl(\mathsf U_N(t)\Psi\bigr)\otimes Y_*(\omega),
\qquad t=|C|,
}
\tag{22}
$$

for a radial operator $\mathsf U_N(t):\ker H_N\to\ker H_n$. Indeed the scalar orbital harmonics on $S^8$ are symmetric traceless tensor representations. Of the relative module $44\oplus84\oplus128$, only the $44$ matches one of those orbital types, namely degree two, and it matches with multiplicity one. Thus the unique invariant angular function is the same unit $Y_*$ already classified in [the quadrupole-kernel note](binary-quadrupole-kernel.md). The full child multiplicity remains in $\mathsf U_N(t)$.

Using the already established $D_\alpha(t^{-9}Y_*)=0$, put $k_\alpha(\omega)=-i(M_\alpha\cdot\omega)Y_*(\omega)$. Its squared sphere norm is $1/2$. The actual radial coefficient consequently satisfies

$$
\begin{aligned}
D_\alpha\bigl(E^*\widetilde\Psi\bigr)(t\omega)
&=\bigl(\mathsf G_N(t)\Psi\bigr)\otimes k_\alpha(\omega),\\
\mathsf G_N(t)&=\mathsf U_N'(t)+\frac9t\mathsf U_N(t),\\
\sum_{\alpha=1}^{16}
\|D_\alpha(E^*\widetilde\Psi)(t\,\cdot)\|_{L^2(S^8)}^2
&=8\|\mathsf G_N(t)\Psi\|^2.
\end{aligned}
\tag{23}
$$

The identities hold locally in the distributional sense, and in the ordinary derivative sense whenever the local projected regularity is used. They do not say that $\mathsf G_N$ vanishes: the complete parent equation supplies its coupling and boundary forcing. In particular,

$$
\frac{d}{dt}\left(t^{18}\mathsf U_N(t)^*\mathsf U_N(t)\right)
=t^{18}\left(\mathsf G_N(t)^*\mathsf U_N(t)
              +\mathsf U_N(t)^*\mathsf G_N(t)\right)
\tag{24}
$$

has no definite sign. Thus exact singlet symmetry reduces the remaining channel problem to a radial matrix forcing problem; it does not turn the positive square in (23) into a monotonicity or a lower bound for the amplitude operator. No pointwise convergence of $t^9\mathsf U_N(t)$ is inferred from its known strong annular limit.

## Consequence for amplitude closure

The full child-kernel pairing and observation operator do not conceal a persistent connection caused by the anisotropic child dilation. Its uncut connection vanishes exactly; its normalized radial-cutoff connection is flat and removable by a frame change tending to identity much faster than the leading channel precision.

The actual fast-vacuum identification and its higher Schur coefficients remain separate. In addition, the cutoff energy (21) and the [actual inner-boundary source](binary-inner-boundary-source.md) are not removed by (2). These terms can contribute to the forced channel equation even when the amplitude operator has a kernel. No sign or coercivity for that forcing is supplied by the positive derivative metric.

The distinction from a cutoff of the full parent is essential. For the actual physical tube cutoff $\chi_{\mathrm{tube}}=\chi(|U|/(\delta r))$, the original charge symbol gives

$$
\|\mathbf1_{\mathcal A_R}[Q_{N,\alpha},\chi_{\mathrm{tube}}]\Psi_N\|^2
=\frac12\int_{\mathcal A_R}|\nabla_{\mathrm{native}}\chi_{\mathrm{tube}}|^2
                  |\Psi_N|^2
\le C_NR^{-2}m_{\mathrm{side},R}
\tag{25}
$$

on a separated shell of radius $R$. Here $m_{\mathrm{side},R}$ is the actual parent mass on the active child collar $|U|\asymp\delta R$, with the fixed physical tube margins retained. Equation (21) gains $R^{-2s}$ because its vector is a child zero-mode column. Equation (25) has no such factor for a general actual parent state. Flatness of the child frame supplies neither that collar observation nor a cancellation of its projected source. The boundary note records the stronger side-mass estimate that would be needed to use the existing amplitude source budget on the full child equation.

All statements are at a fixed rank and retain every child zero vector. The result neither proves that the amplitude operator is nonzero or injective nor bounds its smallest positive singular value uniformly in rank. It does not produce an exact positive-energy eigenstate.

## Provenance

The unit entry was reread in full. The forum is closed and no partner or other research unit is used. The Markdown style skill remains in use. The published one-test-derivative and strong-asymptotic results are inputs, not re-audited. The new derivation uses the accepted all-zero-mode singlet proposition, the actual quadratic commutator, the mixed radial-current identity, and the full-kernel Gram normalization. Equation tags, display delimiters, local links, control characters and whitespace were checked; the coefficients $6$ and $25/9$ in (20) were checked with exact rational arithmetic through `uv`. Only this new note is owned here; no old note, shared metadata or commit is changed. The new identities remain pending independent review.
