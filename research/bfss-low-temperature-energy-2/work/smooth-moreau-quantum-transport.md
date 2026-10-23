# Smooth Moreau quantum transport

A scaled Moreau envelope followed by Gaussian smoothing gives a global physical coordinate unitary with a rank-uniform kinetic connection cost. The key estimate uses symmetry of the third derivative of the convex scalar before bounding its Jacobian trace. It costs one power of the configuration dimension, rather than two.

The inverse transport also decreases the complete BFSS quartic potential pointwise. Its mass defect relative to uniform slow contraction is controlled by the established nearest-commuting approximation error. These are positive, quantitative replacements for the infinite-energy nearest-flow map. The remaining kinetic and Yukawa expectation is retained explicitly; its required thermal cancellation is not proved here.

## Smooth field

Use the nearest-commuting scalar \(\Phi\) and its scaled Moreau envelope from [regularized commuting probe](regularized-commuting-probe.md). Set the envelope parameter to one and write

\[
\Psi=2\Phi_1,\qquad B=\nabla\Psi,
\qquad r(X)=X-B(X),\qquad D=9(N^2-1).
\tag{1}
\]

The established properties are

\[
0\le DB\le2I\quad\text{a.e.},\qquad
|B(X)|\le|X|,\qquad
B(C)=C\quad(C\in\mathcal M).
\tag{2}
\]

The field \(B\) is odd, degree-one homogeneous, and equivariant under simultaneous gauge conjugation. It is the gradient of a convex invariant scalar. Since the almost-everywhere derivative of \(r\) has spectrum in \([-1,1]\), the global Lipschitz bounds are

\[
\operatorname{Lip}(B)\le2,
\qquad \operatorname{Lip}(r)\le1,
\qquad r(C)=0\quad(C\in\mathcal M).
\tag{3}
\]

For \(G\) a standard real Gaussian in the original Cartesian matrix coordinates, let

\[
\sigma=\frac\delta{\sqrt N},\qquad
B_\sigma(X)=\mathbb E B(X+\sigma G),\qquad
r_\sigma(X)=X-B_\sigma(X)=\mathbb E r(X+\sigma G).
\tag{4}
\]

Both fields are smooth and equivariant. The smoothed Hessian \(H=DB_\sigma\) obeys \(0\le H\le2I\); \(r_\sigma\) remains 1-Lipschitz. Oddness gives \(B_\sigma(0)=r_\sigma(0)=0\).

Choosing any nearest commuting point \(C\) to \(X\), Jensen's inequality and (3) give the pointwise estimate

\[
\boxed{
|r_\sigma(X)|^2
\le\mathbb E|r(X+\sigma G)-r(C)|^2
\le d_{\mathcal M}(X)^2+D\sigma^2.}
\tag{5}
\]

Thus the smoothing error is controlled in the original state without translating its Gibbs density. If

\[
w=\frac{|X|^2}{2N},\qquad
e=\frac{d_{\mathcal M}(X)^2}{2N},\qquad
h=\frac{D\sigma^2}{2N}
=\frac{D\delta^2}{2N^2}\le\frac92\delta^2,
\tag{6}
\]

then \(W_{r_\sigma}/N^2\le e+h\). The same Gaussian source bound holds for every positive envelope parameter by the nearest-distance inequality in the linked note. The choice of parameter one additionally supplies the residual Lipschitz property used in the inverse mass comparison below.

## Jacobian connection

Fix \(u>0\) and \(\alpha\ge0\), and define

\[
S(X)=uX+\alpha B_\sigma(X),\qquad
A(X)=DS(X)=uI+\alpha H(X),\qquad K=u+2\alpha.
\tag{7}
\]

The bounds \(uI\le A\le KI\) imply strong monotonicity, properness, and a global smooth inverse \(R=S^{-1}\). In particular the map has no proper-image boundary. Both maps commute with the gauge action.

Let \(H_0=DB\) be the bounded almost-everywhere Hessian before Gaussian smoothing, and put

\[
J=\det A,\qquad b=\nabla\log J,\qquad M=A^{-1}.
\]

Differentiating the determinant and then using the distributional third-derivative symmetry gives

\[
\begin{aligned}
b_i
&=\alpha\sum_{j,k}M_{kj}\partial_i H_{jk}
=\alpha\sum_{j,k}M_{kj}\partial_j H_{ik}\\
&=\frac\alpha\sigma\mathbb E
\sum_{j,k}(H_0)_{ik}(X+\sigma G)M_{kj}G_j.
\end{aligned}
\]

Equivalently,

\[
\boxed{
b(X)=\frac\alpha\sigma
\mathbb E\big[H_0(X+\sigma G)M(X)G\big].}
\tag{8}
\]

There is no derivative of \(M\) in this identity: it is the fixed matrix from the first derivative of \(\log\det A\), evaluated at the base point \(X\). Gaussian differentiation of the bounded Hessian justifies (8) even though \(\Psi\) need not have classical third derivatives before smoothing.

Using \(\|H_0\|\le2\), \(\|M\|\le u^{-1}\), and \(\mathbb E|MG|^2=\operatorname{Tr}M^2\), one obtains the global pointwise bounds

\[
\boxed{
|b|^2\le\frac{4\alpha^2D}{u^2\sigma^2},
\qquad
|A^{-1}b|^2\le\frac{4\alpha^2D}{u^4\sigma^2}.}
\tag{9}
\]

A direct componentwise bound on \(\partial_i H\), followed by a bound on its trace, would lose an additional factor of \(D\). The index exchange in (8) is what makes (9) useful in the rank limit. No thermal estimate, gauge slice, or horizontal restriction enters this bound.

## Physical coordinate unitary

For either diffeomorphism \(F=S\) or \(F=R\), define the half-density unitary by

\[
(U_F\psi)(F(X))=\det DF(X)^{-1/2}\psi(X).
\tag{10}
\]

The determinant is positive. Equivariance of \(F\) and invariance of its determinant imply that \(U_F\) preserves the physical singlet Hilbert space, including the original fermion representation. It acts as the identity on fermion indices. Since \(F\) is onto, (10) is a unitary, rather than an isometry onto a proper support region.

For \(T=-\Delta/(2N)\), the exact forward kinetic form is

\[
q_T[U_S\psi]
=\frac1{2N}\int
\left|A^{-1}\left(\nabla\psi-\frac12b\psi\right)\right|^2dX.
\tag{11}
\]

For the inverse map, write \(Y=R(X)\). Since
\(DR(X)=A(Y)^{-1}\) and
\(\nabla_X\log\det DR(X)=-A(Y)^{-1}b(Y)\), the exact formula becomes

\[
\boxed{
q_T[U_R\psi]
=\frac1{2N}\int
\left|A(Y)\nabla\psi(X)+\frac12b(Y)\psi(X)\right|^2dX.}
\tag{12}
\]

These expressions include the full ambient kinetic metric and its Jacobian connection. Smooth compactly supported functions first justify the chain rule. The bounded derivatives and (9) extend it to the full kinetic form domain, so no boundary admissibility hypothesis remains.

For every \(\eta>0\), equations (9)–(12), \(\sigma^2=\delta^2/N\), and \(D/N^2\le9\) yield

\[
\boxed{
\begin{aligned}
q_T[U_S\psi]
&\le\frac{1+\eta}{u^2}q_T[\psi]
+\frac92(1+\eta^{-1})
\frac{\alpha^2}{u^4\delta^2}N^2\|\psi\|^2,\\
q_T[U_R\psi]
&\le(1+\eta)K^2q_T[\psi]
+\frac92(1+\eta^{-1})
\frac{\alpha^2}{u^2\delta^2}N^2\|\psi\|^2.
\end{aligned}}
\tag{13}
\]

Thus the actual kinetic connection cost per \(N^2\) is bounded uniformly in rank. Summing the form inequalities over any physical density matrix with finite kinetic energy is valid. In particular it applies to the original positive-mass Gibbs density, without replacing its position marginal.

Unitary conjugation preserves all density-matrix eigenvalues and therefore

\[
S_{\rm vN}(U_F\rho U_F^*)=S_{\rm vN}(\rho).
\tag{14}
\]

There is no classical Jacobian entropy correction. This supplies a finite-energy replacement for the map ruled out in [nearest-flow quantum transport](nearest-flow-quantum-transport.md).

## Quartic and mass comparison

The gauge-equivariant Lipschitz estimate from [regularized commuting probe](regularized-commuting-probe.md#force-and-commutator-control) gives

\[
V(SX)\le K^4V(X),\qquad
\boxed{V(RX)\le u^{-4}V(X).}
\tag{15}
\]

For clarity, the second inequality follows from \(\operatorname{Lip}(R)\le u^{-1}\): for every fixed Hermitian generator \(Q\),
\(\|[Q,R(X)]\|_{\rm tuple}\le u^{-1}\|[Q,X]\|_{\rm tuple}\).
Apply this with \(Q=R_I(X)\), sum over \(I\), exchange the commutator indices, and apply it once more with \(Q=X_J\). This controls the original full quartic potential, with no operator-norm cutoff.

In particular, for

\[
u=1,\qquad t=1+\alpha,
\qquad X=S(Y)=tY-\alpha r_\sigma(Y),
\tag{16}
\]

the inverse transport satisfies \(|Y|\le|X|\) and \(V(Y)\le V(X)\). Its quartic contribution to an upper energy comparison is nonpositive.

There is also a sharper mass estimate than the global Lipschitz bound. By (16),
\(Y=X/t+(\alpha/t)r_\sigma(Y)\).
The 1-Lipschitz property of \(r_\sigma\) gives

\[
|r_\sigma(Y)|\le t|r_\sigma(X/t)|
=|r_{t\sigma}(X)|
\le\sqrt{d_{\mathcal M}(X)^2+t^2D\sigma^2}.
\tag{17}
\]

The middle identity uses degree-one homogeneity of the unsmoothed residual \(r\), not a homogeneity claim about \(r_\sigma\).

Expanding \(|X|^2=|tY-\alpha r_\sigma(Y)|^2\) now proves

\[
\boxed{
\frac{s\,[t^2W(RX)-W(X)]}{N^2}
\le2st\alpha\sqrt{w(X)\,[e(X)+t^2h]}.}
\tag{18}
\]

This compares the mass \(s\) input with the mass \(t^2s\) target. It retains the nearest-distance advantage even though the smooth field is not commuting valued.

For the forward map, Jensen's inequality and \(|B(X)|\le|X|\) give \(|B_\sigma(X)|^2\le|X|^2+D\sigma^2\). Weighted Cauchy–Schwarz therefore supplies the additional bound

\[
W(SX)\le(u+\alpha)^2W(X)
+\frac{N}{2}(u+\alpha)\alpha D\sigma^2.
\tag{19}
\]

## Actual Gibbs comparison and surviving term

Let \(\rho_{\beta,s}=e^{-\beta H_s}/Z_{\beta,s}\) be the actual physical Gibbs density, where \(H_s=T+V+\mathcal F+sW\), and retain \(u=1\). All expectations in this section are in \(\rho_{\beta,s}\). Linearity of the Yukawa operator gives the exact identity

\[
\mathcal F(RX)-\mathcal F(X)
=-\alpha\mathcal F(B_\sigma(RX)).
\tag{20}
\]

Thus the kinetic term in (12), the nonpositive quartic difference in (15), and the term in (20) remain in the exact energy comparison. No fast-mode cancellation between them has been assumed.

For a fully quantitative coarse bound, the established [fermion-force Casimir estimate](free-fermion-insertion.md) is
\(\sum_A\mathcal B_A^2\le240N(N^2-1)I\), where \(\mathcal F(Z)=\sum_A Z_A\mathcal B_A\). It implies

\[
\|\mathcal F(Z)\|\le\sqrt{240N(N^2-1)}\,|Z|.
\]

Since \(|B_\sigma(RX)|\le2|RX|\le2|X|\), (20) gives

\[
\frac{|\langle\mathcal F(RX)-\mathcal F(X)\rangle|}{N^2}
\le2\sqrt{480}\,\alpha\sqrt{\langle w\rangle}.
\tag{21}
\]

Write \(\tau=\langle T\rangle/N^2\). Equations (13), (15), (18), and (21) prove

\[
\begin{aligned}
\frac{\operatorname{Tr}(H_{t^2s}U_R\rho_{\beta,s}U_R^*)
-\operatorname{Tr}(H_s\rho_{\beta,s})}{N^2}
\le{}&[(1+\eta)(1+2\alpha)^2-1]\tau\\
&+\frac92(1+\eta^{-1})\frac{\alpha^2}{\delta^2}
+2\sqrt{480}\,\alpha\sqrt{\langle w\rangle}\\
&+2st\alpha\sqrt{\langle w\rangle(\langle e\rangle+t^2h)}.
\end{aligned}
\tag{22}
\]

All terms are finite at positive mass. Together with (14), the actual Gibbs variational principle therefore gives

\[
\boxed{
\frac1{N^2}\log\frac{Z_{\beta,s}}{Z_{\beta,t^2s}}
\le\beta\,\mathcal E_{N,\beta,s}(\alpha,\delta,\eta),}
\tag{23}
\]

where \(\mathcal E\) is the complete right side of (22). This is a proved pressure inequality for the regularized physical transport. Its kinetic and Yukawa upper bounds are coarse and do not by themselves imply the ordered infrared assertion.

For \(0<\alpha\le1\), choosing \(\eta=\alpha\) bounds the first two terms of (22) by
\(17\alpha\tau+9\alpha\delta^{-2}\).
The known actual-state estimates, with \(a=1/13122\) and \(\ell(s)=\log(e/s)\), give

\[
\begin{aligned}
\langle w\rangle&\le C_I s^{-1}\ell(s),\\
\langle e\rangle&\le C_I s^{-1+3a/2}\ell(s)^{1-3a/2},\\
s\sqrt{\langle w\rangle(\langle e\rangle+t^2h)}
&\le C_I s^{3a/4}\ell(s)^{1-3a/4}
+C_I\delta\sqrt{s\ell(s)}.
\end{aligned}
\tag{24}
\]

Here \(t\le2\); the constants are independent of rank on a compact positive inverse-temperature interval. Thus the mass defect in (22) vanishes at small mass. Its logarithmic-mass derivative scale is integrable, since \(3a/4=1/17496>0\).

One may also choose \(\delta(s)=s^{-\gamma}\) with \(0<\gamma<1/2\). The connection cost per unit small \(\alpha\) then behaves as \(s^{2\gamma}\), and the smoothing part of the mass defect behaves as \(s^{1/2-\gamma}\ell(s)^{1/2}\). Both vanish and remain integrable after division by \(s\), as required when converting a logarithmic mass step to a mass integral. The corresponding ordinary-current source error from (5) remains mass integrable. Fixed \(\delta\), however, already suffices for a finite, rank-uniform transport theorem.

The unresolved contribution is the combined kinetic and Yukawa expectation retained in (12) and (20). Bounding them separately in (22) loses their possible fast-mode cancellation: after division by a logarithmic mass step, the known kinetic bound and \(\sqrt{\langle w\rangle}\) do not furnish the desired mass-integrable signed thermal pressure control. The present result removes the actual kinetic-domain obstruction and quantifies both the connection and potential comparison; it does not settle that remaining correlation.

At rank two, [SU(2) Moreau potential](su2-moreau-potential.md) gives an additional sharp forward-map quartic contraction before Gaussian smoothing and an explicit transition-band defect. That statement has a separate rank-two scope and is not used in (13)–(24).
