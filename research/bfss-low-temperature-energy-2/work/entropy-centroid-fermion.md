# Entropy centroid fermion

The entropy penalty gives a reference inverse weighted by binary entropy. Its active and Gaussian averages retain a uniform \(\kappa^{-1/2}\) cubic bound. The asymmetric-rank improvement is logarithmic, rather than the square-root rank improvement of the center-number penalty.

The active split estimate also bounds the full ambient Yukawa operator of the internal residual by \(C\sqrt\kappa N^2\). More strongly, internal block fluctuations commute exactly with their own centroid Majorana, including the Yukawa operator's action on cross-block fermions. For a normal active mean, the longitudinal coefficient cancels before averaging, leaving an explicit off-block quadratic form.

The [entry](../ENTRY.md) was reread in full. This uses [entropy centroid compaction](entropy-centroid-compaction.md) and the CAR and current identities in [active centroid cubic](active-centroid-cubic.md). Those earlier notes are unchanged. All fermion statements below hold on the full Clifford module before physical restriction. The AI forum is closed and no partner unit is used.

## Entropy-weighted inverse

Use natural logarithms and the penalty

\[
p_{\mathcal P}=\kappa N H(n_1/N,\ldots,n_k/N).
\]

For an active pair of blocks put

\[
r_{pq}=\frac{n_p}{n_p+n_q},\qquad
h(r)=-r\log r-(1-r)\log(1-r),\qquad
\eta_{pq}=\frac{r_{pq}(1-r_{pq})}{h(r_{pq})}.
\tag{1}
\]

Merging the pair saves penalty \(\kappa(n_p+n_q)h(r_{pq})\). The active merge inequality is therefore

\[
|c_p-c_q|^2\ge\frac{2\kappa}{\eta_{pq}},
\qquad
0<\eta_{pq}\le\frac1{4\log2}.
\tag{2}
\]

For the last inequality, set \(t=1-2r\) in the convergent entropy expansion

\[
h(r)=\log2-\sum_{j\ge1}\frac{t^{2j}}{2j(2j-1)}
\ge(\log2)(1-t^2)=4(\log2)r(1-r).
\]

The coefficients sum to \(\log2\), and \(t^{2j}\le t^2\). Equality in the interior occurs at \(r=1/2\).

Let \(D=(1+\lambda)C\) be a scaled active centroid and \(P_{pq}\) its real cross-block color projection. With \(J_D=(A_D^*A_D)^+A_D^*\), the exact root formula gives

\[
\boxed{
J_DJ_D^*
\le\frac1{2\kappa(1+\lambda)^2}
\sum_{p<q}\eta_{pq}P_{pq},
\qquad
\|J_D\|\le\frac1{(1+\lambda)\sqrt{8\kappa\log2}}.
}
\tag{3}
\]

The uniform inverse constant is sharp, already for \(N=2\) at the two-singleton merge tie. Set \(\eta_*=\max_{p<q}\eta_{pq}\), with value zero for a one-block atom. For a pair rank ratio \(q=n_{\rm large}/n_{\rm small}\),

\[
\eta=
\frac{q/(q+1)}{\log(q+1)+q\log(1+1/q)}
\sim\frac1{\log q+1}.
\tag{4}
\]

Thus this pair gains \((\log q)^{-1/2}\) in inverse norm. A different balanced pair can still determine \(\eta_*\); the weighted projections in (3) retain that distinction.

## Active cubic and covariance

Use the normalized Moreau Hessian \(H\), with \(0\le H\le\Lambda I\) and \(\Lambda=(1+\lambda)/\lambda\). Include optional Gaussian smoothing in the joint expectation, as in the preceding cubic note:

\[
\widehat B=\mathbb E D(Y),\qquad
\widehat H=\mathbb E H(Y),\qquad
\widehat{\mathcal J}=\mathbb E[J_{D(Y)}H(Y)].
\]

Operator Jensen proves

\[
\boxed{
\widehat{\mathcal J}\widehat{\mathcal J}^*
\le\frac1{2\kappa\lambda^2}
\mathbb E\sum_{p<q}\eta_{pq}P_{pq},
\qquad
\|\widehat{\mathcal J}\|
\le\frac1{\lambda\sqrt{8\kappa\log2}}.
}
\tag{5}
\]

The full fermionic charge is retained in \(K_\alpha(J)=i\sum_a\{(J\sigma_\alpha)_a,G_a^{\rm F}\}/16\). The rectangular CAR bound and linearity give

\[
\boxed{
\|K_\alpha(\widehat{\mathcal J})\|
\le\frac9{4\lambda}\sqrt{\frac{N(N^2-1)}\kappa}
\mathbb E\sqrt{\eta_*}
\le\frac{9\sqrt{N(N^2-1)}}{8\lambda\sqrt{\kappa\log2}}.
}
\tag{6}
\]

These cubic constants are inherited from the CAR estimate; optimality is asserted only for the inverse constant in (3). In the full-supercharge KMS normalization of the preceding note, put \(e_N=\langle\mathbb E\eta_*\rangle\). The actual cubic contribution obeys

\[
\boxed{
|\mathcal G_N|
\le\frac{18\beta}{\lambda\sqrt\kappa}
\sqrt{u_{0,N}}\sqrt{(1-N^{-2})e_N}
\le\frac{9\beta}{\lambda\sqrt{\kappa\log2}}\sqrt{u_{0,N}}.
}
\tag{7}
\]

The complete remainder and contact identities in that note are algebraic and unchanged. Their signed covariance is

\[
\mathcal V=
\mathbb E\operatorname{Tr}\bigl(J_DH(Y)A_{\widehat B-D}\bigr),
\qquad v_D=\mathbb E|D-\widehat B|^2.
\]

Equation (3) gives \(\|J_D\|_{\rm HS}^2\le(N^2-1)/[8\kappa(1+\lambda)^2\log2]\). Hence

\[
\boxed{
\frac{|\mathcal V|}{N^2}
\le\frac\Lambda{2(1+\lambda)\sqrt{\log2}}
\sqrt{\frac{v_D}{\kappa N}}.
}
\tag{8}
\]

The unestimated normal trace, angular current, and relative charge remain. No gap is assigned to \(\widehat B\), which can be noncommuting.

## Internal Yukawa amplitude

At any active input \(U\), write its internal centered residual as \(Y=\bigoplus_pY_p\), with \(\operatorname{Tr}Y_{p,I}=0\). The compaction theorem supplies

\[
|Y_p|^2\le c_0\kappa n_p,
\qquad |Y|^2\le c_0\kappa N,
\qquad c_0=18(2+\log2).
\tag{9}
\]

This applies equally when the active input is a Moreau proximal point. It imposes no commutation condition on the nine internal matrices and no operator-norm cutoff.

For a traceless rank-\(n\) tuple \(Y_p\), the one-particle Yukawa matrix \(D_{Y_p}\) has dimension \(16(n^2-1)\), and gamma trace together with the adjoint Casimir gives

\[
\operatorname{Tr}D_{Y_p}^2=32n|Y_p|^2,
\qquad
\|\mathcal F_n(Y_p)\|=\frac14\operatorname{Tr}|D_{Y_p}|.
\tag{10}
\]

The second identity follows by diagonalizing the quadratic Majorana Hamiltonian into independent real two-mode blocks. Trace-norm Cauchy–Schwarz and (9) prove

\[
\boxed{
\left\|\sum_p\mathcal F_{n_p}(Y_p)\right\|
\le4\sqrt{2c_0\kappa}\sum_p n_p^2.
}
\tag{11}
\]

There is also a bound for the full ambient operator, including its action on fermions joining distinct blocks:

\[
\boxed{
\|\mathcal F_N(Y)\|
\le4\sqrt{2N(N^2-1)}\,|Y|
\le4\sqrt{2c_0\kappa}\,N^2.
}
\tag{12}
\]

Thus every positive moment of \(|\mathcal F_N(Y)|/N^2\) in any state is bounded by the corresponding power of \(4\sqrt{2c_0\kappa}\). In particular this holds in the actual Gibbs state when the active residual is evaluated at its configuration. Active averaging preserves the same operator bound by linearity and convexity. This is a bounded internal potential amplitude, not a smallness claim as \(\kappa\) grows.

## Exact removal of internal width

Let \(D_I=\sum_pd_{p,I}P_p\) be any block-central tuple, and define

\[
E_D(X)_I=\sum_{p\ne q}P_pX_IP_q,
\qquad
\zeta_{D,\alpha}=D\cdot\sigma_\alpha.
\]

Every block-diagonal tuple \(Y\) commutes componentwise with \(D\), so the full ambient Yukawa operator satisfies

\[
\boxed{
[\mathcal F_N(Y),\zeta_{D,\alpha}]=0,
\qquad
[\mathcal F_N(X),\zeta_{D,\alpha}]
=[\mathcal F_N(E_D(X)),\zeta_{D,\alpha}].
}
\tag{13}
\]

The statement includes cross-block fermions in \(\mathcal F_N(Y)\). Their contribution is not discarded.

The commutator is a linear Majorana, and its square is exactly scalar:

\[
\boxed{
[\mathcal F_N(X),\zeta_{D,\alpha}]^*
[\mathcal F_N(X),\zeta_{D,\alpha}]
=\sum_{p<q}|d_p-d_q|^2
\sum_I\|P_pX_IP_q\|_{\rm HS}^2\,I.
}
\tag{14}
\]

To see the coefficient, take one real root component between \(p,q\), put \(d=d_p-d_q\), and let \(z\) be its nine real off-block coordinates. Up to the common harmless phase, the spin coefficient is the row of \(\Gamma(d)\Gamma(z)\). Its squared row norm is \(|d|^2|z|^2\). CAR contributes a factor \(1/2\), and combining the two real root components gives the complex-block Hilbert–Schmidt norm in (14).

For \(E=E_D(X)\), define

\[
V_{\rm quad}(D,E)
=\frac N2\sum_{I<J}
\|[D_I,E_J]+[E_I,D_J]\|_{\rm HS}^2.
\]

The Euclidean wedge identity on each root rewrites (14) as

\[
\boxed{
[\mathcal F_N(X),\zeta_{D,\alpha}]^*
[\mathcal F_N(X),\zeta_{D,\alpha}]
=\left[
\frac{V_{\rm quad}(D,E)}N
+\frac12\left\|\sum_I[D_I,E_I]\right\|_{\rm HS}^2
\right]I.
}
\tag{15}
\]

For an active centroid evaluated against its own input, stationarity makes the last term zero. It also vanishes on a single-active Moreau branch evaluated at the actual \(X\). It need not vanish for each atom of an active mixture evaluated at that \(X\).

## Normal mean before averaging

The longitudinal term nevertheless cancels before the estimate for the averaged source. Suppose \(\widehat B=\mathbb E D\), where every atom is commuting, and use its actual gradient normality

\[
\sum_I[X_I,\widehat B_I]=0.
\tag{16}
\]

This includes the active Moreau source and its isotropic Gaussian smoothing. For fixed \(\alpha\), split each atom's Majorana coefficient in (14) into its spin-\(\alpha\) component and its orthogonal spin component. The first is the longitudinal coefficient \(\sum_I[X_I,D_I]\). The second comes from the two-gamma part; its squared Majorana norm is \(V_{\rm quad}(D,E_D(X))/N\), by (15). These two components are orthogonal because the real antisymmetric matrix \(\Gamma^{IJ}\) has zero diagonal.

Equation (16) makes the mean first component zero. Applying ordinary Euclidean Jensen only to the second coefficient proves the pointwise positive bound

\[
\boxed{
[\mathcal F_N(X),\zeta_{\widehat B,\alpha}]^*
[\mathcal F_N(X),\zeta_{\widehat B,\alpha}]
\le\mathbb E\left[
\frac{V_{\rm quad}(D,E_D(X))}{N}\right]I.
}
\tag{17}
\]

For Gaussian averaging, the atoms may come from \(Y\ne X\), but the off-block part and quadratic form in (17) are evaluated at the actual \(X\). This preserves the actual Hamiltonian and does not substitute a shifted Gibbs state.

The inequality may be integrated directly against the original Gibbs density; its equal-time bound also bounds the Duhamel norm. The remaining off-block quadratic form has not been estimated here. Internal block width is absent from this Hamiltonian-Yukawa remainder, but the ordinary supercharge current \(i[L_X,\zeta_D]\) and the derivative remainder of the full current are not asserted to vanish.
