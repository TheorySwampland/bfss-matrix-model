# Binary response force domain

Date: 2026-10-25. Batch: 103. The [entry](../ENTRY.md) was reread fully. The actual regularized ground response has weighted domains for the force multiplier and its positive square root. A spatially truncated response then lies in the full multiplier domain and solves the same linear channel equation to the established regularization accuracy. No unweighted multiplier domain for the untruncated response is asserted.

The inputs are the [ground force domain](binary-ground-force-domain.md), the [threshold response](binary-ground-threshold-response.md), and the actual polynomial Hamiltonian and [force multiplier](binary-force-yukawa-bound.md). No preceding contraction or resolvent computation is repeated. Every norm below is an operator norm from the finite ground space to the complete physical child space, including the center Clifford spectator.

## Statement

Retain the notation

\[
H=-\tfrac12\Delta+U+V\ge0,\qquad
G=\mathbf1_{\{0\}}(H),\quad P=1-G,\quad
\rho=\langle B\rangle,
\]

\[
F=\nabla U,\qquad W=\nabla V,\qquad
\mathcal M=\tfrac14(|F|^2+F\cdot W),\qquad
S=P\mathcal MG,\qquad X_\kappa=(H+\kappa)^{-1}S.
\tag{RFD1}
\]

Let \(0<\kappa<\kappa_0\le1\). The accepted source and threshold estimates are

\[
\|\rho^sS\|<\infty\quad(0\le s<3/2),\qquad
\|X_\kappa\|\le C_\nu\kappa^{-(1-\nu)/2}
\quad(0<\nu<1/2).
\tag{RFD2}
\]

For every fixed \(0<\delta<1/2\), the following weighted multiplier expressions, defined pointwise before taking the weighted norm, belong to \(L^2\):

\[
\boxed{
\begin{aligned}
\|\rho^{-\delta}\mathcal M_+^{1/2}X_\kappa\|
&\le C_\delta\kappa^{-1},\\
\|\rho^{-3/2-\delta}\mathcal M X_\kappa\|
&\le C_\delta\kappa^{-1}.
\end{aligned}
}
\tag{RFD3}
\]

Here \(\mathcal M_+(B)\) is the positive part of its finite Hermitian matrix. The same conclusions with any larger negative weight follow by domination. The constants may diverge as \(\delta\downarrow0\).

## Source-specific spatial propagation

A positive-weight resolvent bound of size \(\kappa^{-1}\) is not assumed. For any physical \(u\in D(H)\) satisfying \((H+\kappa)u=f\), with \(\rho^sf\in L^2\), positivity and scalar IMS give the two-term estimate

\[
\boxed{
\|\rho^su\|
\le C_s\left(
\kappa^{-1}\|\rho^sf\|
+\kappa^{-s/2}\|u\|
\right),\qquad s>0.
}
\tag{RFD4}
\]

To prove it without assuming the left side finite, choose \(L=c_s\kappa^{-1/2}\), a smooth radial \(\chi\) vanishing below one and equal to one above two, and bounded weights

\[
w_N(B)=\chi(\rho/L)\bigl(\rho^{-s}+N^{-s}\bigr)^{-1}.
\tag{RFD5}
\]

They preserve the physical charge form domain. Their derivatives satisfy

\[
|\nabla w_N|^2
\le C_sL^{-2}w_N^2
+C_sL^{2s-2}\mathbf1_{\{L\le\rho\le2L\}},
\tag{RFD6}
\]

uniformly in \(N\). Scalar IMS and \(H\ge0\) imply

\[
\kappa\|w_Nu\|^2
\le\|w_Nu\|\,\|\rho^sf\|
+\tfrac12\|\nabla w_Nu\|^2.
\tag{RFD7}
\]

Choose \(c_s\) to absorb the first term on the right of (RFD6). The resulting quadratic inequality gives

\[
\|w_Nu\|
\le C_s\left(
\kappa^{-1}\|\rho^sf\|
+\kappa^{-1/2}L^{s-1}\|u\|
\right).
\]

Monotone convergence in \(N\), followed by the bound \(\rho^s\le(2L)^s\) in the omitted inner region, proves (RFD4). This use of IMS can equivalently be justified in the closed charge form: the bounded scalar multipliers have bounded first derivatives, and their commutators with each charge are bounded. It does not split the nonnegative Hamiltonian into separately nonnegative boson and Yukawa operators.

Apply (RFD4) to \(u=X_\kappa\), \(f=S\). For each \(s<3/2\), choose an accepted exponent \(\nu\) with \(\max\{0,s-1\}<\nu<1/2\). Then \((s+1-\nu)/2<1\), so (RFD2) proves

\[
\boxed{\|\rho^sX_\kappa\|\le C_s\kappa^{-1},
\qquad 0\le s<3/2.}
\tag{RFD8}
\]

This conclusion uses the actual source and threshold estimate. It is not a same-weight bound for the full resolvent on arbitrary data.

## Actual polynomial graph estimate

The actual coefficients satisfy

\[
\|V(B)\|\le C\rho,\qquad
\Delta U=32|B|^2.
\tag{RFD9}
\]

Ordinary weighted IMS, initially with a compact outer cutoff, gives for \(0\le t<1\)

\[
\begin{split}
\tfrac12\|\nabla(wX_\kappa)\|^2
+\|\sqrt U\,wX_\kappa\|^2
+\kappa\|wX_\kappa\|^2
={}&\operatorname{Re}\langle wX_\kappa,wS\rangle
-\langle wX_\kappa,VwX_\kappa\rangle\\
&+\tfrac12\|\nabla wX_\kappa\|^2,
\end{split}
\tag{RFD10}
\]

where \(w=\rho^t\) times that cutoff. The right side is bounded by a constant times

\[
\|\rho^tX_\kappa\|\,\|\rho^tS\|
+\|\rho^{t+1/2}X_\kappa\|^2
+\|\rho^{t-1}X_\kappa\|^2.
\]

The cutoff derivative has the same bound. Since \(t+1/2<3/2\), (RFD8) and Fatou's lemma yield

\[
\boxed{
\|\rho^t\nabla X_\kappa\|
+\|\rho^t\sqrt U\,X_\kappa\|
\le C_t\kappa^{-1},\qquad 0\le t<1.
}
\tag{RFD11}
\]

For a compactly supported smooth Clifford field \(v\), put \(A=-\Delta/2+U\). Integration by parts gives the exact identity

\[
\|Av\|^2
=\tfrac14\|\Delta v\|^2+\|Uv\|^2
+\int U|\nabla v|^2
-\tfrac12\int(\Delta U)|v|^2.
\tag{RFD12}
\]

Using (RFD9) and \(A=H-V\) proves the actual graph estimate

\[
\|Uv\|+\|\Delta v\|
\le C\bigl(\|Hv\|+\|\rho v\|\bigr).
\tag{RFD13}
\]

Take \(v=\rho^tX_\kappa\), \(0\le t<1/2\). Its distributional Hamiltonian is

\[
Hv=\rho^t(S-\kappa X_\kappa)
-\nabla\rho^t\cdot\nabla X_\kappa
-\tfrac12(\Delta\rho^t)X_\kappa.
\tag{RFD14}
\]

It has norm \(O(\kappa^{-1})\) by (RFD8)--(RFD11), and so does \(\rho v\), because \(t+1<3/2\). To apply (RFD13), multiply \(v\) by an outer radial cutoff. Local elliptic regularity gives the required local second derivatives. The new Hamiltonian commutator tends to zero in \(L^2\), since \(v,\nabla v\in L^2\). The other right-side norms stay bounded. Removing the cutoff proves

\[
\boxed{
\|\rho^tUX_\kappa\|+\|\Delta(\rho^tX_\kappa)\|
\le C_t\kappa^{-1},\qquad 0\le t<1/2.
}
\tag{RFD15}
\]

Thus no identification of an unproved maximal Hamiltonian domain is needed in this graph argument.

## Force comparison

Write \(C=\sum_iB_iB_i^{\mathsf T}\) and \(\tau=\operatorname{Tr}C=|B|^2\). The actual potential gives

\[
U=\tfrac12\bigl(\tau^2-\operatorname{Tr}C^2\bigr),
\qquad F_i=2(\tau I-C)B_i.
\]

Since \(0\le C\le\tau I\),

\[
|F|^2=4\operatorname{Tr}\bigl(C(\tau I-C)^2\bigr)
\le4\tau\operatorname{Tr}\bigl(C(\tau I-C)\bigr)
=8\tau U\le8\rho^2U.
\tag{RFD16}
\]

The finite Clifford bound for \(W\) consequently implies

\[
\|\mathcal M(B)\|\le C(1+\rho^2U),\qquad
\|\mathcal M_+^{1/2}(B)\|\le C(1+|F|).
\tag{RFD17}
\]

Use (RFD11) with \(t=1-\delta\) for the square root, and (RFD15) with \(t=1/2-\delta\) for the full multiplier. These prove (RFD3).

## Cutoff response in the full domain

Let \(\chi_K\) be a smooth radial cutoff equal to one for \(\rho\le K\), zero for \(\rho\ge2K\), and obeying \(|\partial^j\chi_K|\le C_jK^{-j}\). Put

\[
Y_{\kappa,K}=P\chi_KX_\kappa.
\tag{RFD18}
\]

Its right support is \(G\), its left support is \(P\), and

\[
Y_{\kappa,K}\in\mathcal B(\operatorname{Ran}G,D(H)\cap D(\mathcal M)).
\tag{RFD19}
\]

Indeed the cutoff response is locally in the second Sobolev space with compact support, while the subtracted finite ground vector is in both domains by the accepted ground theorem. Equations (RFD3), (RFD8), and boundedness of \(\mathcal MG\) give

\[
\begin{aligned}
\|Y_{\kappa,K}\|&\le C_\nu\kappa^{-(1-\nu)/2},\\
\|Y_{\kappa,K}-X_\kappa\|
&\le C_\delta\kappa^{-1}K^{-3/2+\delta},\\
\|\mathcal M Y_{\kappa,K}\|
&\le C_\delta\kappa^{-1}K^{3/2+\delta},\\
\|\mathcal M_+^{1/2}Y_{\kappa,K}\|
&\le C_\delta\kappa^{-1}K^\delta.
\end{aligned}
\tag{RFD20}
\]

Because \(HG=0\), its channel residual is computed before or after the left projection:

\[
HY_{\kappa,K}-S
=-\kappa\chi_KX_\kappa+(\chi_K-1)S
-(\nabla\chi_K)\cdot\nabla X_\kappa
-\tfrac12(\Delta\chi_K)X_\kappa.
\tag{RFD21}
\]

The entire right side is orthogonal to \(G\), although its displayed summands need not be. For every \(0<\delta<1/2\), \(0<\nu<1/2\), the source tail and (RFD11) give

\[
\boxed{
\|HY_{\kappa,K}-S\|
\le C_{\delta,\nu}\left(
\kappa^{(1+\nu)/2}
+K^{-3/2+\delta}
+\kappa^{-1}K^{-2+\delta}
\right).
}
\tag{RFD22}
\]

In particular, take \(K=\kappa^{-1}\) and \(0<\delta<1/4\). The concrete domain approximation satisfies

\[
\boxed{
\begin{aligned}
\|Y_{\kappa,\kappa^{-1}}-X_\kappa\|
&\le C_\delta\kappa^{1/2-\delta},\\
\|HY_{\kappa,\kappa^{-1}}-S\|
&\le C_{\delta,\nu}\kappa^{(1+\nu)/2},\\
\|\mathcal M Y_{\kappa,\kappa^{-1}}\|
&\le C_\delta\kappa^{-5/2-\delta},\\
\|\mathcal M_+^{1/2}Y_{\kappa,\kappa^{-1}}\|
&\le C_\delta\kappa^{-1-\delta}.
\end{aligned}
}
\tag{RFD23}
\]

Thus the full multiplier-domain approximation preserves the regularized channel error rate, at an explicitly growing multiplier cost. Its finite-rank skew-adjoint generator \(Y_{\kappa,K}-Y_{\kappa,K}^*\) has bounded commutators with both \(H\) and \(\mathcal M\); for the latter, a bound is \(2(\|\mathcal MY_{\kappa,K}\|+\|\mathcal MG\|\,\|Y_{\kappa,K}\|)\). This is a domain statement and a linear response estimate, not a bound for all nonlinear normal-form errors.

If this cutoff is to enter the physical binary cone with separation \(m\), the additional condition is \(K/m\to0\). With \(K=\kappa^{-1}\), it requires \(\kappa m\to\infty\). The choice \(\kappa=\lambda=m^{-5}\) would instead give \(K=m^5\), outside that cone. A compatible example is

\[
\kappa=m^{-7/8},\qquad K=m^{7/8},\qquad K/m=m^{-1/8}.
\tag{RFD24}
\]

Choosing the strict exponents sufficiently close to their available endpoints gives, for every fixed \(\epsilon>0\),

\[
\|HY_{\kappa,K}-S\|=o(m^{-21/32+\epsilon}),\qquad
\|\mathcal MY_{\kappa,K}\|=O(m^{35/16+\epsilon}).
\tag{RFD25}
\]

This example meets the spatial cone condition only. It does not itself provide the other estimates needed for physical reconstruction or evolution.

## Scope

The available strict source weights stop short of those needed to remove the negative weights in this argument. In particular, the square-root estimate would require the unproved endpoint \(\rho^{3/2}X_\kappa\in L^2\) in (RFD10). This does not prove failure of the actual unweighted domain; no nonzero leading asymptotic coefficient for this source is assumed.

The result retains all positive point and continuous child output and uses no gap above the child ground energy. It supplies a precise cutoff substitute for the previously missing action of \(\mathcal M\) on the regularized response. It does not establish a complete nonlinear conjugation, propagation of the physical fast graph, or a higher-rank point-spectrum conclusion. These new deductions await independent review.
