# Unbounded radius adjoint heat comparison

The operator-norm cap can be removed from the [unitary word heat comparison](unitary-word-adjoint-heat23.md). The remaining Dirichlet domain requires only a positive lower bound on the collective color inertia. At fixed positive mass and inertia bound, its adjoint multiplicity heat trace is bounded by the original full same-rank singlet trace with logarithmic cost \(O(N^{3/2}\log N)\), uniformly on compact positive inverse-temperature intervals.

The proof uses a radial partition and a countable auxiliary label space with a confining diagonal Hamiltonian. The label energy pays for the growing word multiplicity, and the original scalar mass pays for the radial growth of both this energy and the frame derivative. No localization or moment assumption about the actual adjoint Gibbs state is needed. The small-inertia complement remains uncontrolled; this is not an unrestricted charged-to-singlet comparison or a proof of a limit in the [problem](../input/problem.md).

Lacia derived this construction at the root while the separate higher-charge and two-block extensions were being examined. The local word construction, all its constants, and its full-fermion covariance are reused from the cited source, whose complete review is linked there. The ambient confinement bound is in the [operator audit](../work/operator-audit.md#confinement-estimate), and the original full-singlet energy bound is [interacting rank control, equation (4)](../work/interacting-rank-control.md#gibbs-moment).

## Statement

Let \(d=N^2-1\), \(r_X^2=\sum_{I=1}^9\operatorname{Tr}X_I^2\), and fix \(m,g>0\). On complex traceless matrices set

\[
\mathcal I_X=\sum_{I=1}^9\operatorname{ad}_{X_I}^2,
\qquad
\Omega_g=\{X:\mathcal I_X>gI\}.
\tag{1}
\]

Let \(H_{\mathrm{adj}}^{\Omega_g}\) be the original componentwise Hamiltonian with Dirichlet boundary condition on
\([L^2(\Omega_g)\otimes\mathcal F_N\otimes\mathcal M_N^0]^{SU(N)}\), retaining the complete physical fermion space. Its heat trace is the adjoint multiplicity trace, without an extra factor \(d\). Write \(Z_s(\beta)\) for the full prescribed singlet heat trace at the same rank and mass. For every \(I=[\beta_-,\beta_+]\Subset(0,\infty)\), there are finite constants \(C_{m,g,I}\) and \(N_{m,g,I}\) such that

\[
\boxed{
\sup_{\beta\in I}
\log\frac{Z_{\mathrm{adj}}^{\Omega_g}(\beta)}{Z_s(\beta)}
\le C_{m,g,I}N^{3/2}\log N,
\qquad N\ge N_{m,g,I}.
}
\tag{2}
\]

An empty source domain is covered by \(\log0=-\infty\). There is no upper bound on \(r_X\) or on any matrix operator norm in (1).

## Radial partition

Set \(a_N=N+g\), \(\ell_N=\log(4N^4)\), and

\[
u(X)=\log_2(1+r_X^2/a_N),
\qquad
R_j^2=4\,2^j a_N,
\qquad j=0,1,2,\ldots.
\tag{3}
\]

Choose a fixed nonnegative \(f\in C_c^\infty((-1,1))\) that is strictly positive on \([-3/4,3/4]\), and put
\(\chi_j(X)=f(u(X)-j)/[\sum_{k\ge0}f(u(X)-k)^2]^{1/2}\). The denominator is bounded below on \(u\ge0\); the sum is locally finite, with at most two nonzero summands. There is a universal finite \(c_f\), depending only on this fixed choice of \(f\), such that

\[
\sum_j\chi_j^2=1,
\qquad
\sum_j|\nabla\chi_j|^2\le\frac{c_f}{a_N},
\qquad
\operatorname{supp}\chi_j\subset\{r_X^2<R_j^2/2\},
\qquad
\chi_j(X)\ne0\ \Longrightarrow\ R_j^2\le8(a_N+r_X^2).
\tag{4}
\]

Indeed, \(|\nabla u|^2=4r_X^2/[(\log2)^2(a_N+r_X^2)^2]\le1/[a_N(\log2)^2]\). The support inequalities follow from \(|u-j|<1\); compact support of \(f\) gives a strict margin even on the closed support. All partition functions are gauge invariant and smooth at the origin because they are smooth functions of \(r_X^2\).

For each \(j\), use the preceding word frame with the fixed parameters

\[
\delta_j=\frac{\sin^2(1)}{36}\frac g{R_j^2},
\quad
L_j=1+\left\lceil\delta_j^{-1}\ell_N\right\rceil,
\quad
K_j=19^{L_j},
\quad
b_0=1+\frac{36}{\sin^2(1)}.
\tag{5}
\]

Here \(0<\delta_j<1\) and \(L_j\le b_0R_j^2\ell_N/g\). The frame \(W_j\) is smooth on \(\Omega_g\cap\{\max_I\|X_I\|_{\mathrm{op}}<R_j\}\), is an isometry on the external matrix fiber, and satisfies

\[
\sum_\alpha\|(\partial_\alpha W_j)\zeta\|^2
\le\frac{8NL_j^2}{R_j^2}\|\zeta\|^2
\le\frac{8b_0^2}{g^2}NR_j^2\ell_N^2\|\zeta\|^2.
\tag{6}
\]

The coordinate index \(\alpha\) ranges over all \(9d\) original orthonormal real coordinates. Each shell's parameters are constants under differentiation. The estimate remains valid after tensoring with the entire fermion fiber. By (4), multiplication by \(\chi_j\) permits smooth extension by zero outside the operator-norm cap, within \(\Omega_g\). Extension across the inertia boundary is instead justified below for \(\chi_jW_j\Psi\) by the compact core and Dirichlet form domain.

## Countable isometry

Let \(\mathcal A=\bigoplus_{j\ge0}\mathbb C^{K_j}\), and define

\[
(V\Psi)_j=\chi_jW_j\Psi,
\qquad
V^*V=I,
\qquad
V:\mathcal H_{\mathrm{adj}}^{\Omega_g}\longrightarrow
\mathcal H_s^{\mathrm{full}}\otimes\mathcal A.
\tag{7}
\]

Every scalar word component is a physical full singlet, by the covariance already proved for \(W_j\). The functions are extended by zero from \(\Omega_g\) into the full configuration space. The isometry acts only on position and the external adjoint fiber. It therefore preserves exactly the quartic potential, the original scalar mass potential, and the complete signed Yukawa quadratic form.

For a fixed fiber vector \(\zeta\), the mixed derivative term between \(\partial\chi_j\) and \(\partial W_j\) has zero real part: \(W_j^*\partial W_j\) is skew Hermitian. Equations (4) and (6) consequently give

\[
\begin{aligned}
\sum_\alpha\|(\partial_\alpha V)\zeta\|^2
&=\sum_j|\nabla\chi_j|^2\|\zeta\|^2
+\sum_{j,\alpha}\chi_j^2\|(\partial_\alpha W_j)\zeta\|^2\\
&\le\left[\frac{c_f}{a_N}
+\frac{64b_0^2}{g^2}N(a_N+r_X^2)\ell_N^2\right]\|\zeta\|^2.
\end{aligned}
\tag{8}
\]

Thus for every \(\varepsilon>0\), the original kinetic normalization \(1/(2N)\) gives

\[
q_T[V\Psi]
\le(1+\varepsilon)q_T[\Psi]
+c_g(1+\varepsilon^{-1})\ell_N^2
\int_{\Omega_g}(a_N+r_X^2)|\Psi(X)|^2\,dX,
\tag{9}
\]

with a finite constant \(c_g\) independent of rank. For example, the coefficient \(32b_0^2/g^2\) from (8), augmented by \(c_f\), suffices for \(N\ge2\). No source Gibbs moment has been inserted in (9).

## Auxiliary energy

Define a nonnegative diagonal operator \(A\) on \(\mathcal A\), equal on its \(j\)-th block to

\[
\alpha_j=\frac2{\beta_-}
\left[\log K_j+2\log(j+1)\right].
\qquad
\operatorname{Tr}_{\mathcal A}e^{-\theta A}
\le\sum_{j\ge0}\frac1{(j+1)^2}<2,
\quad\theta\ge\beta_-/2.
\tag{10}
\]

The eigenvalue multiplicity \(K_j\), however large, is exactly included here. Also \(\log(j+1)\le2^j=R_j^2/(4a_N)\), so (4)–(5) imply

\[
\sum_j\alpha_j\chi_j(X)^2
\le c_{g,I}(a_N+r_X^2)\ell_N.
\tag{11}
\]

Only the auxiliary label Hamiltonian depends on the inverse-temperature interval. The physical Hamiltonian, mass, coupling, and singlet projection are unchanged.

Let \(\mathbb H=H_s^{\mathrm{full}}\otimes I+I\otimes A\). Exact preservation of the multiplication terms, (9), and (11) give

\[
q_{\mathbb H}[V\Psi]
\le q_{H_{\mathrm{adj}}^{\Omega_g}}[\Psi]
+\varepsilon q_T[\Psi]
+b_N(\varepsilon)
\int_{\Omega_g}(a_N+r_X^2)|\Psi(X)|^2\,dX,
\]

\[
b_N(\varepsilon)
=c_g(1+\varepsilon^{-1})\ell_N^2+c_{g,I}\ell_N.
\tag{12}
\]

The established ambient confinement estimate, which also holds after adding the external adjoint factor and restricting the Dirichlet form, is

\[
H_{\mathrm{adj}}^{\Omega_g}+B_N
\ge T+\frac{Nm^2}{4}r_X^2,
\qquad B_N=\frac{32d}{m^2}.
\tag{13}
\]

Consequently, setting

\[
\eta_N=\varepsilon+\frac{4b_N(\varepsilon)}{Nm^2},
\qquad
c_N=b_N(\varepsilon)a_N+\eta_NB_N,
\]

\[
\boxed{
q_{\mathbb H}[V\Psi]
\le(1+\eta_N)q_{H_{\mathrm{adj}}^{\Omega_g}}[\Psi]
+c_N\|\Psi\|^2.
}
\tag{14}
\]

Both positive quantities on the right side of (13) are retained; their separate coefficients in (12) are dominated by \(\eta_N\). In particular, no scalar mass change is made to the target physical trace.

## Domain and heat comparison

First prove (7)–(14) on the invariant compact smooth core inside \(\Omega_g\). Only finitely many shells occur for each such vector, and each target component is a compact smooth physical singlet. The source Friedrichs form norm controls \(T\) and \(r_X^2\) by (13). It also controls the positive quartic potential after the same pointwise Yukawa estimate, so the original signed multiplication forms are well defined on this domain. The target form is closed and bounded below. Applying (14) to differences of core approximants proves that \(V\) extends to an isometry of the entire source Hilbert space that maps its form domain continuously into that of \(\mathbb H\), with (14) unchanged. This argument does not assume regularity of \(\partial\Omega_g\), and does not sum unrelated boundary extensions.

At each fixed rank the source has compact resolvent: (13), zero extension, and local Rellich compactness control both escape to spatial infinity and local compactness. Its heat trace is finite by the ambient oscillator majorant and finite external dimension. The full singlet Hamiltonian also has compact resolvent and finite heat trace. Since \(\alpha_j\to\infty\) with finite block multiplicities, the target has compact resolvent; (10) proves its required heat summability.

For \(0<\eta_N\le1\), put \(\theta=\beta/(1+\eta_N)\). Min–max applied to (14) gives \(\lambda_k(\mathbb H)\le(1+\eta_N)\lambda_k(H_{\mathrm{adj}}^{\Omega_g})+c_N\). Summation, with (10), proves

\[
Z_{\mathrm{adj}}^{\Omega_g}(\beta)
\le e^{\theta c_N}\operatorname{Tr}e^{-\theta\mathbb H}
\le 2e^{\theta c_N}Z_s(\theta),
\qquad\beta\in I.
\tag{15}
\]

This uses a form isometry and indexed eigenvalues, rather than exponentiating an operator inequality. The source trace is precisely the multiplicity trace specified above.

The established full-singlet energy bound supplies
\(\mathcal E_{m,I}=\sup_{N\ge2,\,v\in[\beta_-/2,\beta_+]}N^{-2}\langle H_{N,m}\rangle_{s,v}<\infty\). Integrating \(-\partial_v\log Z_s(v)=\langle H_{N,m}\rangle_{s,v}\) from \(\theta\) to \(\beta\) turns (15) into

\[
\log\frac{Z_{\mathrm{adj}}^{\Omega_g}(\beta)}{Z_s(\beta)}
\le\log2+\frac{\beta}{1+\eta_N}
\left[c_N+\eta_N\mathcal E_{m,I}N^2\right].
\tag{16}
\]

Finally choose \(\varepsilon=\ell_N/\sqrt N\). For fixed \(m,g,I\), as \(N\to\infty\),

\[
b_N(\varepsilon)=O_{g,I}(\sqrt N\log N),
\qquad
\eta_N=O_{m,g,I}(N^{-1/2}\log N),
\qquad
c_N=O_{m,g,I}(N^{3/2}\log N).
\tag{17}
\]

In particular \(\eta_N\le1\) for all sufficiently large ranks, which is the only threshold needed in (15). Equations (16)–(17) prove (2), uniformly for \(\beta\in I\).

## Scope

The source is now unbounded in radius and in matrix operator norm. Its adjoint heat contribution has a genuine same-temperature upper comparison with the original full singlet partition function, with an \(o(N^2)\) logarithmic cost at fixed positive mass and inertia bound. The argument does not presume that the physical Gibbs state has typical bounded operator norm, nor does it require an adjoint Gibbs energy estimate.

The condition \(\mathcal I_X>gI\) and the associated Dirichlet boundary remain. There is no estimate here for the complementary small-inertia region, no gluing across that boundary, no general higher-representation statement, and no bound uniform as \(m\downarrow0\). The full prescribed rank, mass-removal, and low-temperature conclusions remain open.
