# SU(4) Born term and outer current

Date: 2026-10-20. Batch: 064. Status: a negative-current test for a narrow ratio transition, and an arbitrary-strength sufficient theorem for an outer-radially-repulsive operator-valued potential. Neither statement supplies the remaining full-child interface inverse. The unit [entry](../ENTRY.md) was read in full. These deductions await independent review.

## Narrow ratio test

The complete-child low block in [interface fast factorization](su4-interface-fast-factorization.md), equation (31), is
\[
L=H_3+T_y+Uv_\theta U^*,\qquad T_y=-\tfrac12\Delta_y.
\]
First suppose that the normalized isometry \(U\) is independent of the outer coordinate \(y\), and that its retained center coordinate is \(x\in\mathbb R^9\). This is an explicit hypothesis of the following test. Put
\[
\beta=|x|,\quad r=|y|,\quad t=\beta/r,\quad
\theta=f(t),\quad
F(t)=\tfrac12(1+t^2)f'(t)^2.
\]
Then the common-center Born coefficient is
\[
v_\theta=r^{-2}F(t),\qquad
-r\partial_rv_\theta=r^{-2}\{2F(t)+tF'(t)\}.
\tag{1}
\]
The outer dilation \(A_y=-i(y\cdot\nabla_y+9/2)\) commutes with the entire child Hamiltonian. Therefore, on the common localized form core,
\[
[L,iA_y]=2T_y+U r^{-2}\{2F+tF'\}U^*.
\tag{2}
\]
If \(f'\) is nonzero and compactly supported in a positive ratio interval, then \(t^2F(t)\) vanishes at both endpoints and is positive somewhere. Since
\[
2F+tF'=t^{-1}(t^2F)',
\]
the potential contribution in (2) is necessarily negative somewhere. Positivity of \(v_\theta\) does not give positivity of this outer current.

There is a quantitative negative test for sufficiently narrow transitions. Choose a fixed smooth increasing cutoff \(\Phi\), constant outside a bounded interval, with a closed subinterval on which \(\Phi'\Phi''<-c<0\). For \(t_0>0\), set
\[
f_\eta(t)=\Phi((t-t_0)/\eta).
\]
On the corresponding subinterval,
\[
2F_\eta+tF_\eta'
=\eta^{-2}(1+2t^2)\Phi'^2
+\eta^{-3}t(1+t^2)\Phi'\Phi''
\le-c_1\eta^{-3}+C_1\eta^{-2}.
\tag{3}
\]
Take a normalized smooth retained packet supported where \(r\) stays in a fixed annulus and \((t-t_0)/\eta\) stays in that subinterval. Radial widths proportional to \(\eta\) suffice in both center variables. Its outer kinetic form is at most \(C_2\eta^{-2}\); all normalization and measure constants are uniform for small \(\eta\). Equations (2)–(3) consequently give a strictly negative current form for sufficiently small \(\eta\). Applying \(U\) preserves this calculation because \(U^*U=1\) and \(U\) commutes with outer derivatives.

Simultaneous dilation of \(x,y\) by a factor \(R\) multiplies both terms of this current test by \(R^{-2}\). Thus the negative test persists on arbitrarily distant comparable annuli whenever the stated isometric section realization is available there. A comparison error of order \(R^{-5/2}\) cannot repair this principal sign on the same normalized packets. This statement concerns the current form; no spectral localization or actual child-continuum embedding is inferred from dilation alone.

If the physical section depends on \(y\), equation (2) instead contains
\[
- (y\cdot\nabla_yU)v_\theta U^*
-Uv_\theta(y\cdot\nabla_yU^*).
\tag{4}
\]
Commutation with outer scalar multipliers alone does not remove (4). Applying the test to such a realization requires those terms to be retained or an outer-independent identification to be justified. Likewise, a cutoff using the raw child radius must not silently be replaced by the common-center coefficient in (1).

This obstructs the unmodified outer radial current, not a limiting absorption principle. Joint dilation of the free centers would control a homogeneous Born term. Extending its inner component to the full interacting \(H_3\) requires a separate child-current estimate; the complete-product resolvent alone does not provide it.

## Arbitrary-strength repulsive theorem

Let \(\mathscr K\) be any child Hilbert space, \(h\ge0\) self-adjoint on it, and \(W(\omega)\) a bounded measurable positive operator-valued multiplier on \(\mathbb S^8\). No commutation between \(h\) and \(W\) is assumed. For \(a>0\), define
\[
\mathcal L=h+T_y+\frac{W(\omega_y)}{a^2+r^2}.
\tag{5}
\]
Then
\[
\sup_{\lambda\in\mathbb R,\ \mu>0}
\|r^{-1}(\mathcal L-\lambda\mp i\mu)^{-1}r^{-1}\|<\infty.
\tag{6}
\]
The sandwich is initially defined on data supported away from \(r=0\), and then extended. The entire child spectrum is retained, and no smallness of \(W\) is required. This theorem asserts the uniform nonreal resolvent bound; a stronger selected-boundary topology is not added here.

Here are the weak-current hypotheses and their verification. The accepted local module is [exterior Dirichlet current](exterior-dirichlet-current.md), especially its domain and endpoint-source argument. Its abstract input is the \(c_1=0\) case of [Richard, Theorem 1](https://www.math.nagoya-u.ac.jp/~richard/papers/Improvements.pdf): operator-domain invariance, \(C^1\) regularity of the Hamiltonian, a strictly positive first commutator, and \(C^1\) regularity of that commutator between its completed form space and dual.

The perturbation in (5) is bounded, so
\[
D(\mathcal L)=D(h+T_y).
\]
Outer dilation preserves this domain and commutes with \(h\). Its bounded-potential conjugate is differentiable in operator norm. Direct calculation gives
\[
S=[\mathcal L,iA_y]
=2T_y+\frac{2r^2}{(a^2+r^2)^2}W\ge2T_y,
\qquad 0<S\le2\mathcal L.
\tag{7}
\]
For the potential part of \([S,iA_y]\), the ratio to its coefficient in \(S\) is
\[
-2+\frac{4r^2}{a^2+r^2}\in[-2,2].
\]
The kinetic part is \(4T_y\). Hence
\[
-2S\le[S,iA_y]\le2S.
\tag{8}
\]
The explicit dilation formula, or integration of (8), gives a strongly continuous group on the completion \(\mathscr G\) in the \(S^{1/2}\) norm and on \(\mathscr G^*\). The same formula proves \(S\in C^1(A_y;\mathscr G,\mathscr G^*)\). Thus the abstract regularity assumptions hold without a child commutator.

The critical weight needs an additional source embedding. Nine-dimensional Hardy and (7) give
\[
\|r^{-1}u\|\le\tfrac27\|u\|_{\mathscr G},\qquad
\|r^{-1}A_yu\|\le\tfrac{16}7\|u\|_{\mathscr G}.
\tag{9}
\]
By duality and closure of the generator, multiplication by \(r^{-1}\) maps \(L^2\) into
\[
D(A_y,\mathscr G^*)\subset
\mathscr E=(D(A_y,\mathscr G^*),\mathscr G^*)_{1/2,1}.
\]
The weak-current resolvent form estimate on \(\mathscr E\), followed by polarization, proves (6). Hardy positivity alone would not justify this last step.

## Actual scope

The theorem isolates outer radial repulsiveness as a sufficient mechanism; noncommutation with the complete child is not itself an obstruction. The narrow ratio Born term has the opposite derivative sign on part of its transition, as (1)–(3) show. It therefore does not satisfy this theorem merely because it is positive. The actual full-child Birman reduction, source metric, whole-support section extension, and any additional child current remain separate inputs.
