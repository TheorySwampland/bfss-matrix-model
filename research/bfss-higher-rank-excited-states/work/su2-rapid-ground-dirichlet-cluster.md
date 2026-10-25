# SU(2) rapid ground Dirichlet cluster

Date: 2026-10-25. Batch: 108. The [entry](../ENTRY.md) was read fully, together with the second next step in [status](../STATUS.md). The dimension of the zero-amplitude ground space determines an actual rapidly vanishing cluster of expanding-core Dirichlet eigenvalues. The next core eigenvalue has a lower bound \(c_\epsilon L^{-11-\epsilon}\). The corresponding rapid spectral projection converges faster than every inverse power to the global zero-amplitude ground projection.

The accepted inputs are the finite ground space and shifted inverse from [zero core inversion](su2-zero-core-inversion.md), the [actual weighted zero resolvent](su2-zero-resolvent.md), and the actual amplitude and remainder from [ground force valley response](su2-ground-force-valley-response.md). This is a new quantitative consequence for the core Dirichlet operator. It neither evaluates the unknown amplitude map nor decides whether the original low-level stable exterior trace matches the core. No preceding exterior, coefficient or boundary positivity calculation is repeated. The deduction awaits independent review.

## Actual core family

Use the accepted smooth proper radius \(\varrho=r_{\mathrm{ext}}\), comparable to \(\rho=\langle B\rangle\), with bounded gradient and equal to the slow principal radius \(r\) on the complete retained-section support. Its large level sets are the smooth physical interfaces. Define

\[
\Omega_L=\{\varrho<L\},\qquad
H_{L,D}=H_2\text{ with its actual physical Dirichlet form on }\Omega_L,
\qquad
0<\lambda_1(L)\le\lambda_2(L)\le\cdots .
\tag{DC1}
\]

The full physical Clifford space and all angular components are retained. The accepted core construction gives compact resolvent and strictly positive Dirichlet eigenvalues. A Dirichlet form vector is extended by zero to the global physical form domain whenever it is paired with a global projection below.

Let

\[
G=\mathbf1_{\{0\}}(H_2),\qquad
d=\dim\operatorname{Ran}G,\qquad
\mathcal K=\ker\mathsf A\subset\operatorname{Ran}G,\qquad
k=\dim\mathcal K,\qquad
G_{\mathcal K}=\text{orthogonal projection onto }\mathcal K.
\tag{DC2}
\]

The convention \(d=0\) or \(k=0\) removes the corresponding finite cluster. No nonzero value of either dimension is presumed.

## Weighted coercivity after removing the ground space

Fix \(s>1\). The accepted zero construction, including its finite ground shift and the positive point spectrum separated from zero, gives

\[
\sup_{0<\eta\le1}
\bigl\|\rho^{-s}(H_2+G+\eta)^{-1}\rho^{-s}\bigr\|
\le C_s.
\tag{DC3}
\]

The positive resolvents in (DC3) imply the form inequality
\(\|\rho^{-s}v\|^2\le C_s(q_H[v]+\|Gv\|^2)\).
For example, factor the bounded positive weighted inverse as the square of
\((H_2+G)^{-1/2}\rho^{-s}\), and take the adjoint on the form domain. Applied to the ground-orthogonal component, this gives

\[
\boxed{
\|\rho^{-s}(1-G)u\|
\le C_s q_H[u]^{1/2},
\qquad u\in D(q_H).
}
\tag{DC4}
\]

This uses the actual global shifted inverse. It is not a positive spectral gap for \(H_2\).

In particular, if a zero-extended Dirichlet vector satisfies \(u\perp\operatorname{Ran}G\), then \(\rho\le CL\) on its support and

\[
q_H[u]\ge c_sL^{-2s}\|u\|^2.
\tag{DC5}
\]

## Uniform ground tail

The accepted amplitude expansion and complete fast reconstruction imply, uniformly on the finite ground space,

\[
J^*g=\mathsf A g\,r^{-9}\Xi+e_g,\qquad
\|r^{9/2+\delta}e_g\|\le C_\delta\|g\|,
\qquad
0<\delta<\tfrac12,\quad g\in\operatorname{Ran}G.
\tag{DC6}
\]

The complementary field has still stronger polynomial weights. Since \(\varrho=r\) on the support of \(J\), the leading tail can be integrated directly. Thus

\[
\boxed{
\|\mathbf1_{\{\varrho>L\}}g\|
\le CL^{-9/2}\|g\|,
\qquad g\in\operatorname{Ran}G.
}
\tag{DC7}
\]

This is an endpoint tail estimate. It does not assert \(\varrho^{9/2}g\in L^2\).

Every vector in \(\mathcal K\) has every polynomial moment, by the accepted zero-amplitude bootstrap. Finite dimension makes those bounds uniform:

\[
\|\mathbf1_{\{\varrho>L\}}g_0\|
\le C_ML^{-M}\|g_0\|,
\qquad
g_0\in\mathcal K,\quad M>0.
\tag{DC8}
\]

Put \(\mathcal G_1=\operatorname{Ran}G\ominus\mathcal K\). If \(\mathcal G_1\ne0\), the restriction of \(\mathsf A\) to this finite-dimensional space has a positive least singular value. The leading term in (DC6), measured on the slow annulus \(2L<r<3L\), has norm
\[
c_{\mathrm{ann}}L^{-9/2}\|\mathsf A g_1\|,
\qquad
c_{\mathrm{ann}}^2=\frac{2^{-9}-3^{-9}}9.
\]
Its remainder is \(O(L^{-9/2-\delta})\|g_1\|\). Consequently, for all sufficiently large \(L\),

\[
\boxed{
\|J^*g_1\|_{\{2L<r<3L\}}
\ge cL^{-9/2}\|g_1\|,
\qquad g_1\in\mathcal G_1.
}
\tag{DC9}
\]

This entire section of the retained tube lies outside \(\Omega_L\). If \(\mathcal G_1=0\), every subsequent occurrence of \(g_1\) is simply absent. The positive constant in (DC9) is not evaluated numerically.

## Core projection estimate

Take \(u\in D(q_{L,D})\), extended by zero, and decompose it as

\[
u=g_0+g_1+v,\qquad
g_0=G_{\mathcal K}u,\quad
g_1=(G-G_{\mathcal K})u,\quad
v=(1-G)u,\qquad
E=q_H[u].
\tag{DC10}
\]

Outside \(\Omega_L\), one has \(g_0+g_1=-v\). On the annulus in (DC9), the weighted coercivity (DC4) therefore gives
\[
\|J^*(g_0+g_1)\|_{\{2L<r<3L\}}
\le C_sL^sE^{1/2}.
\]
Combining this with (DC8)–(DC9) yields, for every fixed \(M\),

\[
\|g_1\|
\le C_sL^{s+9/2}E^{1/2}
+C_ML^{-M}\|g_0\|.
\tag{DC11}
\]

The exponent \(M\) has been renamed after multiplying the rapid tail by \(L^{9/2}\).

On \(\Omega_L\), (DC4) bounds \(\|v\|\) by \(C_sL^sE^{1/2}\). Outside \(\Omega_L\), use \(v=-g_0-g_1\), the rapid tail of \(g_0\), and (DC11). Together these give the quantitative actual-core estimate

\[
\boxed{
\|(1-G_{\mathcal K})u\|
\le C_sL^{s+9/2}q_H[u]^{1/2}
+C_ML^{-M}\|G_{\mathcal K}u\|.
}
\tag{DC12}
\]

All constants are independent of \(L\) and of the Dirichlet vector. The constant in the first term can depend on the fixed \(s\) and the actual finite-dimensional amplitude restriction. In particular, for \(u\perp\mathcal K\),

\[
\boxed{
q_H[u]\ge c_sL^{-9-2s}\|u\|^2.
}
\tag{DC13}
\]

No boundary trace or conormal of \(u\) is assumed beyond the actual Dirichlet form domain.

## Dirichlet cluster

Choose a smooth scalar cutoff \(\chi_L=\chi(\varrho/L)\), equal to one on \(\varrho\le L/2\) and zero near \(\varrho=L\). For every actual ground vector,

\[
q_H[\chi_Lg]
=\frac12\||\nabla\chi_L|g\|^2.
\tag{DC14}
\]

This is the exact charge product rule. Equation (DC7) bounds it by \(CL^{-11}\|g\|^2\), and the cutoff Gram matrix tends to the ground Gram matrix. For \(g\in\mathcal K\), (DC8) improves the same bound to every inverse power.

Min–max with these actual trial spaces gives the upper bounds below. The lower bound after the rapid cluster follows from (DC13), by choosing the restrictions of \(\mathcal K\) as the \(k\)-dimensional comparison space. Those restrictions remain linearly independent by unique continuation. The lower bound after the full ground-derived cluster follows similarly from (DC5). Thus

\[
\boxed{
\begin{aligned}
\lambda_j(L)&\le C_ML^{-M}
&&1\le j\le k,\quad\text{every }M>0,\\
\lambda_{k+1}(L)&\ge c_sL^{-9-2s}
&&s>1,\\
\lambda_d(L)&\le CL^{-11}
&&d>0,\\
\lambda_{d+1}(L)&\ge c_sL^{-2s}
&&s>1.
\end{aligned}
}
\tag{DC15}
\]

The first line is omitted when \(k=0\). If \(k=d\), the last line is the stronger bound immediately after the rapid cluster. Equivalently, each of the \(d-k\) nonrapid ground-derived eigenvalues satisfies
\[
c_\epsilon L^{-11-\epsilon}
\le\lambda_j(L)\le CL^{-11},
\qquad k<j\le d,\quad \epsilon>0.
\]
There is no endpoint lower bound \(cL^{-11}\) asserted here. Without a center spectator, the scalar amplitude has one-dimensional target, so \(d-k=\operatorname{rank}\mathsf A\le1\).

Let \(P_k(L)\) be the actual spectral projection onto the first \(k\) Dirichlet eigenvalues, and extend it by zero to the global Hilbert space. For all sufficiently large \(L\), (DC15) separates this cluster and gives the full form bound

\[
\boxed{
H_{L,D}\ge c_\epsilon L^{-11-\epsilon}
\bigl(1-P_k(L)\bigr),\qquad \epsilon>0.
}
\tag{DC16}
\]

This estimate holds on the complete physical Dirichlet form domain, not only on a selected fast band or on a boundary-mode approximation.

## Projection limit

For a unit vector in \(\operatorname{Ran}P_k(L)\), the first line of (DC15) makes its energy smaller than any prescribed power. Inserting that estimate into (DC12), with the two powers chosen as large as needed, gives
\[
\|(1-G_{\mathcal K})P_k(L)\|=O_M(L^{-M})
\quad\text{for every }M>0.
\]
The two projections have the same finite rank. Therefore

\[
\boxed{
\|P_k(L)-G_{\mathcal K}\|=O_M(L^{-M})
\quad\text{for every }M>0.
}
\tag{DC17}
\]

The comparison uses zero extension of the Dirichlet projection. The formula is trivially valid when \(k=0\).

## Consequence and limit

The actual zero-amplitude ground dimension is exactly the number of expanding-core eigenvalues that vanish faster than every inverse power. The next eigenvalue has the polynomial lower bound (DC15), and the rapid core subspace converges to the corresponding global ground subspace as in (DC17).

These estimates do not determine that dimension. In particular, they do not exclude matching of the original \(N=2\) stable exterior field. A matched field would belong to \(\mathcal K\); after normalization by its distant trace or collar norm, its interior mass may grow faster than every power. Finite ground-space dimension does not prohibit that amplification. A local collar limit with freely chosen inner data therefore cannot, by itself, supply the missing bound on the actual compact-core continuation.
