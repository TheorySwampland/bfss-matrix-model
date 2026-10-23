# Coherent weighted supercharge

Positive coherent-state quantization gives a rank-uniform bound on the complete radius-weighted slow supercharge for a fixed-width smoothed Moreau field. It controls the kinetic square directly, including all moving-frame and Clifford terms. The relative curvature potential left in the earlier weighted comparison is not needed for this construction.

The state throughout is the original physical BFSS Gibbs state. The result concerns a smooth probe in the original coordinates; it does not yet control the coefficient field evaluated at the inverse of a finite balanced transport.

## Probe and coherent width

Let \(D=9(N^2-1)\), and use the original nearest-commuting convex scalar \(\Phi\). Fix \(\lambda\ge3\), and define

\[
B_0=(1+\lambda)\nabla\Phi_\lambda,
\qquad H_0=DB_0,
\qquad L=\frac{1+\lambda}{\lambda}\le\frac43.
\tag{1}
\]

Here \(\Phi_\lambda\) is the Moreau envelope of the original \(\Phi\), rather than of the additional homogeneous smoothing. The construction in [regularized commuting probe](regularized-commuting-probe.md) gives \(0\le H_0\le LI\) almost everywhere, gauge equivariance, oddness, and

\[
|X-B_0(X)|^2\le d_{\mathcal M}(X)^2,
\qquad B_0(C)=C\quad(C\in\mathcal M).
\tag{2}
\]

For \(a>0\), choose the coherent width

\[
\sigma^2=\frac aN,
\qquad
B_\sigma=e^{\sigma^2\Delta/4}B_0,
\qquad H_\sigma=DB_\sigma=e^{\sigma^2\Delta/4}H_0,
\qquad r_\sigma=X-B_\sigma.
\tag{3}
\]

Thus the real-coordinate Gaussian variance is \(\sigma^2/2=a/(2N)\). This convention agrees with [coherent supercharge square](coherent-supercharge-square.md) and differs by a factor of two from a convention in which \(\sigma\) denotes the Gaussian standard deviation.

The smoothed fields are globally smooth and equivariant, with

\[
0\le H_\sigma\le LI,
\qquad \operatorname{Lip}(B_\sigma)\le L,
\qquad \operatorname{Lip}(r_\sigma)\le1,
\qquad B_\sigma(0)=r_\sigma(0)=0.
\tag{4}
\]

The residual Lipschitz bound follows since every eigenvalue of \(I-H_\sigma\) lies in \([-1/3,1]\).

## Complete kinetic square

For each supercharge label \(\alpha\), put

\[
c_{A,\alpha}=\Gamma^I_{\alpha\beta}\psi_\beta^b,
\qquad A=(I,b),
\qquad \{c_{A,\alpha},c_{B,\alpha}\}=\delta_{AB}.
\]

The symmetric kinetic coefficient operator is

\[
K_{\sigma,\alpha}
=\frac1{2\sqrt N}\sum_{A,B}c_{A,\alpha}
\{(H_\sigma)_{AB},p_B\}.
\tag{5}
\]

The coherent-state lemma applies to the matrix-valued symbol
\(A_\alpha(x,p)=N^{-1/2}c_\alpha\cdot H_0(x)p\).
The CAR give the scalar symbol square
\(A_\alpha(x,p)^2=|H_0(x)p|^2/(2N)\), and its exact anti-Wick quantization is (5). The coherent-state isometry, or equivalently its positive Schwarz inequality, proves

\[
\boxed{
\|K_{\sigma,\alpha}\psi\|^2
\le L^2\left[q_T[\psi]
+\frac{D}{4N\sigma^2}\|\psi\|^2\right],
\qquad \psi\in H^1.}
\tag{6}
\]

The factor \(D/(4N\sigma^2)\) is the coherent momentum variance divided by \(2N\). Bounded measurable \(H_0\) suffices; no derivative of its singular branches enters (6).

This is a bound on the full operator in (5), not only its principal symbol. In particular no Clifford-curvature term has been dropped. The ambient boson–fermion inequality restricts to physical singlets because the smoothed coefficient is equivariant. The auxiliary coherent vectors need not themselves be singlets, and they do not replace the Gibbs density by another state.

## Weighted kinetic and potential budget

Let \(\rho=Z_{\beta,s}^{-1}e^{-\beta H_s}\) be the actual physical Gibbs density, with

\[
H_s=T+V+\mathcal F+sW,
\qquad
W=\frac N2|X|^2=N^2w,
\qquad u_E=\frac{\langle H_s\rangle}{N^2}.
\tag{7}
\]

Use a smooth radial cutoff \(f_R\) that vanishes on \(w\le R^2\), equals one on \(w\ge4R^2\), and has the fixed rescaled profile used in [polar thermal source](polar-thermal-source.md). Define

\[
g_R=\frac{f_R}{\sqrt W},
\qquad
\|g_R\|_\infty\le\frac1{NR},
\qquad
\|\nabla g_R\|_\infty\le\frac{C_\chi}{N^{3/2}R^2}.
\tag{8}
\]

The actual Gibbs localization identity and positivity of \(H_s\rho\) give

\[
\langle g_RH_sg_R\rangle
=\langle g_R^2H_s\rangle
+\frac1{2N}\langle|\nabla g_R|^2\rangle
\le\frac{u_E}{R^2}+\frac{C_\chi}{N^4R^4}.
\tag{9}
\]

The established full Yukawa bound
\(\|\mathcal F(X)\|\le\sqrt{32N(N^2-1)}\,|X|\)
implies

\[
\frac{\|\mathcal F(X)\|}{W}
\le\frac{8\sqrt{N^2-1}}{N\sqrt w}
\le\frac8{\sqrt w}.
\tag{10}
\]

Subtract the nonnegative regulator term from (9), use (10) only on the support of \(g_R\), and retain both nonnegative component forms. This proves the combined estimate

\[
\boxed{
\langle g_RTg_R\rangle+\langle g_R^2V\rangle
\le E_R,
\qquad
E_R:=\frac{u_E}{R^2}+\frac8R+\frac{C_\chi}{N^4R^4}.}
\tag{11}
\]

Equation (11) uses the complete supersymmetric thermal energy. It does not insert the separate unweighted kinetic or potential budgets. The cutoff and the derivative of \(W^{-1/2}\) are both included in the displayed localization cost.

## Weighted slow square

Use the exact split from [balanced supercharge split](balanced-supercharge-split.md), now with \(B=B_\sigma\):

\[
Q_{{\rm s},\alpha}
=K_{\sigma,\alpha}+L_\alpha(r_\sigma)-L_\alpha(B_\sigma).
\tag{12}
\]

This remains one of two symmetric physical operators whose sum is the original supercharge. Its multiplication-square average is

\[
\frac1{16}\sum_\alpha
[L_\alpha(r_\sigma)-L_\alpha(B_\sigma)]^2
=V_{\rm s}
\le2[V(r_\sigma)+V(B_\sigma)]
\le2(1+L^4)V(X).
\tag{13}
\]

The last step uses equivariance and the Lipschitz bounds in (4), so it has no minimum-gap or matrix-amplitude hypothesis.

Apply (6) to \(g_R\) times each Gibbs eigenvector. By the norm-square triangle inequality, (8), and (13),

\[
\begin{aligned}
\frac1{16}\sum_\alpha\|Q_{{\rm s},\alpha}g_R\|_\rho^2
\le{}&2L^2\langle g_RTg_R\rangle
+4(1+L^4)\langle g_R^2V\rangle\\
&+\frac{L^2D}{2N\sigma^2}\langle g_R^2\rangle.
\end{aligned}
\tag{14}
\]

Here \(\|A\|_\rho^2=\operatorname{Tr}(\rho A^*A)\). Since \(L\le4/3\), \(\sigma^2=a/N\), and \(D/N^2\le9\), equations (11) and (14) give

\[
\boxed{
\frac1{16}\sum_\alpha\|Q_{{\rm s},\alpha}g_R\|_\rho^2
\le17 E_R+\frac8{aR^2}
\le C_\chi\left[
\frac{u_E}{R^2}+\frac1R+
\frac1{N^4R^4}+\frac1{aR^2}\right].}
\tag{15}
\]

This bound has no remaining curvature expectation. For the other operator ordering,
\([Q_{{\rm s},\alpha},g_R]=-iN^{-1/2}c_\alpha\cdot H_\sigma\nabla g_R\), whose squared norm is at most \(L^2|\nabla g_R|^2/(2N)\). Therefore (15), with a changed numerical constant, also holds for
\(16^{-1}\sum_\alpha\|g_RQ_{{\rm s},\alpha}\|_\rho^2\).

All form quantities are finite at positive mass. The bounded field derivatives at fixed width, the established polynomial Gibbs moments, and (6) permit outer cutoffs to be removed. Essential self-adjointness of the individual degenerate first-order operator is not required for the squared-form estimate.

## Source compatibility and scope

Gaussian Jensen applied to the residual field gives

\[
\boxed{
|X-B_\sigma(X)|^2
\le d_{\mathcal M}(X)^2+\frac{D\sigma^2}{2},
\qquad
\frac{W_{X-B_\sigma}}{N^2}
\le e+\frac{Da}{4N^2}\le e+\frac94a,}
\tag{16}
\]

where \(e=d_{\mathcal M}(X)^2/(2N)\). Thus the ordinary complete-current source obeys the previously established rank-uniform error bound

\[
\frac{|j_N-k_N(B_\sigma)|}{s}
\le C_I s^{-1+1/17496}\ell(s)^{1-1/17496}
+C_I\sqrt a\,s^{-1/2}\ell(s)^{1/2},
\qquad \ell(s)=\log(e/s).
\tag{17}
\]

In particular, the fixed choices \(\lambda=3\), \(a=1\) work. Taking \(R^2=s^{-\delta}\), \(0<\delta<1\), the logarithmic energy bound \(u_E\le C_I\ell(s)\) makes the right side of (15) tend to zero and remain integrable after division by \(s\). The source replacement (17) and the usual interior source estimate are mass integrable at these same scales. One may instead take \(a=s^\kappa\) with \(0<\kappa<\delta<1\), allowing the coherent width to decrease while preserving those conclusions.

This closes the radius-weighted slow-square estimate for this fixed-width smoothed probe. It bypasses the individual curvature bound from [weighted transport defect](weighted-transport-defect.md), without invalidating that note's identities for the different homogeneous construction. In a finite balanced coordinate transport, the coefficient becomes \(H_\sigma(RX)\) and its symmetric connection changes. That pulled coefficient is not automatically the Gaussian convolution appearing in (6). Extending (15) to that finite transported operator, or obtaining the required signed current comparison directly from the weighted square, remains open.

## Statewise extension

The same weighted square bound holds, with a changed constant, for any physical positive density \(\varrho\) with finite \(\operatorname{Tr}(\varrho H_s)\). Write \(u_\varrho=N^{-2}\operatorname{Tr}(\varrho H_s)\). The physical supercharge square and its scalar commutator give directly

\[
\begin{aligned}
\operatorname{Tr}(\varrho\,g_RH_0g_R)
&=\frac1{16}\sum_\alpha\|Q_\alpha g_R\|_\varrho^2\\
&\le2\|g_R\|_\infty^2\operatorname{Tr}(\varrho H_0)
+\frac1N\|\nabla g_R\|_\infty^2\\
&\le\frac{2u_\varrho}{R^2}+\frac{C_\chi}{N^4R^4}.
\end{aligned}
\tag{18}
\]

No stationarity or commutation of \(\varrho\) with \(H_s\) is used. Subtracting the Yukawa term as in (10)–(11), and then applying the coherent kinetic square, proves

\[
\boxed{
\frac1{16}\sum_\alpha\|Q_{{\rm s},\alpha}g_R\|_\varrho^2
\le C_\chi\left[
\frac{u_\varrho}{R^2}+\frac1R+
\frac1{N^4R^4}+\frac1{aR^2}\right].}
\tag{19}
\]

The corresponding bound for \(g_RQ_{{\rm s},\alpha}\) follows from the same commutator used after (15). Finite positive-mass energy supplies the required component form domains; compact form approximants and the bounded commutator with \(g_R\) extend (18)–(19) beyond the physical compact core. This extension permits testing states along a unitary path, while leaving the separate problem of identifying and controlling its finite pulled coefficient explicit.
