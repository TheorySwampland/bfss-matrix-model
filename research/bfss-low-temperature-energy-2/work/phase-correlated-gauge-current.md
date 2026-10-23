# Phase-correlated gauge current

The gauge component of a randomly shifted grid-center source has an actual Gibbs estimate with a first inverse only. The phase dependence of the source and inverse is retained through their Fourier coefficients. Averaging the inverse before taking its operator norm removes the close-pair singularity, and comparison with a smooth commuting-approximation field transfers the estimate to a sharp commuting reference.

This does not bound the complete complementary current. The inverse below is built from the commuting reference, while Gauss law uses the actual configuration. The exact represented component and its full complement are specified separately. Arithmetic block centers are replaced by grid centers only at the level of the complete Ward source.

The [entry](../ENTRY.md) was reread in full. The inputs are the [complete source Ward estimate](commuting-probe-reduction.md), the [full-inertia cubic algebra](full-inertia-fermionic-current.md), and the [equivariant Majorana thermal estimate](equivariant-majorana-current.md). The random-cube and Fourier construction was developed jointly with the spectral-center branch. No auxiliary Gibbs state is introduced.

## Reference and grid source

Let \(C_0(X)\) be a Borel gauge-equivariant commuting tuple with at most linear growth, and let \(U(X)\) be a globally Hilbert–Schmidt Lipschitz, gauge-equivariant tuple with Lipschitz constant \(\Lambda\). The field \(U\) need not commute. Write

\[
d_N=\left\langle\frac{|U-C_0|^2}{2N}\right\rangle^{1/2},
\qquad w_N=\left\langle\frac{|X|^2}{2N}\right\rangle.
\tag{1}
\]

All expectations refer to the original physical positive-mass Gibbs state. A canonical choice is a nearest commuting reference and the fixed-parameter Gaussian-smoothed Moreau field. The existing source bounds then imply

\[
d_N\le 2d_{\mathcal M,N}+C\delta,
\qquad
d_{\mathcal M,N}
\le C_I s^{-1/2+\varepsilon_0}
\ell(s)^{1/2-\varepsilon_0},
\qquad
\varepsilon_0=\frac1{17496},\quad \ell(s)=\log(e/s),
\tag{2}
\]

where \(\delta\) is the fixed Gaussian smoothing parameter. Only this source distance and the Lipschitz bound on \(U\) will be used.

Let \(0<\epsilon\le1/4\). Smooth the zero-mean periodic sawtooth \(1/2-\{t\}\) by a fixed mollifier of width \(\epsilon\), obtaining a real smooth one-periodic function \(f_\epsilon\). It has mean zero, a uniform bound, and Fourier coefficients satisfying

\[
f_\epsilon(t)=\sum_{k\ne0}f_{\epsilon,k}e^{2\pi ikt},
\qquad
S_\epsilon:=1+2\pi\sum_{k\ne0}|k f_{\epsilon,k}|
\le\frac C\epsilon.
\tag{3}
\]

For example, \(f_{\epsilon,k}=(2\pi ik)^{-1}\widehat\eta(\epsilon k)\). Rapid decay of the fixed mollifier transform proves the last bound.

For independent uniform phases \(\theta=(\theta_1,\ldots,\theta_9)\in[0,1)^9\), define the tuple field

\[
B_\theta(V)_I
=\left[V_I+L f_\epsilon(V_I/L-\theta_I I)\right]_0.
\tag{4}
\]

Functional calculus is applied separately to the nine Hermitian components. Thus (4) is meaningful and equivariant for both \(V=C_0\) and the generally noncommuting \(V=U\). For the commuting reference, away from the scalar transition buffers it is constant on each joint cube of side \(L\). Uniformly in \(\theta,\epsilon\),

\[
|B_\theta(V)-V|\le C\sqrt N\,L,
\qquad
\boxed{\mathbb E_\theta B_\theta(V)=V.}
\tag{5}
\]

If \(C_\theta^{\mathrm{ctr}}(C_0)\) denotes the arithmetic center of each occupied joint cube, its distance from \(C_0\), and hence from \(B_\theta(C_0)\), has the same bound. Therefore

\[
\boxed{
\mathbb E_\theta\frac{
|\mathcal K(C_\theta^{\mathrm{ctr}})-\mathcal K(B_\theta(C_0))|}{s}
\le C_I L\sqrt{w_N}.
}
\tag{6}
\]

Here \(\mathcal K\) is the complete weak Ward current, including every boundary contribution. Equation (6) permits the grid source to be chosen before decomposing its gauge current. It is not a comparison of the gauge components of the two sources.

## First inverse and Fourier bound

In a joint eigenframe of \(C_0\), let \(c_a\in\mathbb R^9\) be its joint eigenvalues and let \(\chi_{ab,\theta}\) indicate that \(c_a,c_b\) belong to different shifted cubes. Let \(\chi_\theta\) be the corresponding orthogonal color projection onto cross-cube root planes. For \(b>0\), define

\[
J_{\theta,b}
=\chi_\theta(\mathcal I_{C_0}+b)^{-1}A_{C_0}^*,
\qquad \mathcal I_{C_0}=A_{C_0}^*A_{C_0}.
\tag{7}
\]

This is an equivariant real map from tuple space to color space, defined intrinsically through the joint spectral projectors. It is zero on the joint centralizer. Its norm is at most \(1/(2\sqrt b)\), but that bound will not enter the final estimate. The map is defined from \(C_0\), not from \(U\) or the actual \(X\).

For \(r=c_a-c_b\), the elementary shifted-grid bound is

\[
\mathbb P_\theta(\chi_{ab,\theta}=1)
\le\sum_{I=1}^9\min\{1,|r_I|/L\}
\le\frac{3|r|}{L}.
\tag{8}
\]

For every integer multi-index \(m\in\mathbb Z^9\), take the Fourier coefficient of the inverse first:

\[
\widehat J_{m,b}
=\mathbb E_\theta e^{-2\pi im\cdot\theta}J_{\theta,b}.
\tag{9}
\]

All root decompositions in this phase average use the same reference \(C_0(X)\). On a root plane its norm is bounded by

\[
\left|\mathbb E_\theta
e^{-2\pi im\cdot\theta}\chi_{ab,\theta}\right|
\frac{|r|}{|r|^2+b}
\le\frac3L\frac{|r|^2}{|r|^2+b}.
\]

The root blocks are orthogonal, so

\[
\boxed{\|\widehat J_{m,b}(X)\|\le\frac3L}
\tag{10}
\]

uniformly in rank, configuration, mode, and \(b>0\). This does not assert a bound on \(\mathbb E\|J_{\theta,b}\|\), nor on a derivative-weighted inverse such as \(J_{\theta,b}DB_\theta\).

## Exact represented component

For any smooth real equivariant field \(B\) and smooth real equivariant map \(J\), define

\[
\begin{aligned}
\zeta_\alpha&=B\cdot\sigma_\alpha,&
\mathcal L_{\alpha,\mu}&=-\frac i2[\sigma_{\alpha,\mu},\zeta_\alpha],\\
K_\alpha(J)&=\frac i{16}\sum_c
\{(J\sigma_\alpha)_c,G_c^{\mathrm F}\},&
\mathcal E_J(B)&=-\frac12\sum_\alpha[\zeta_\alpha,K_\alpha(J)].
\end{aligned}
\tag{11}
\]

The full-inertia algebra extends to this general \(J\). Equivariance gives \(DB\,A_X=A_B\), while the fully symmetrized kinetic identity holds for an arbitrary \(B\), not only a gradient. The antisymmetric part of \(DB\) is already included in \(\operatorname{div}\mathcal L_\alpha\) inside its anticommutator. Thus, on physical singlets,

\[
\boxed{
\mathcal E_J(B)
=\frac12\operatorname{Tr}(J A_B)
-\frac1{16}\sum_{\alpha,\mu}
\{(A_XJ\mathcal L_\alpha)_\mu,P_\mu\}.
}
\tag{12}
\]

Neither \(JA_X=I\) nor a gradient premise is required. The trace identity is \(\operatorname{Tr}(J A_B)=\operatorname{Tr}(A_XJDB)\); the Hermitian Gauss reduction uses the divergence-free columns of \(A_X\) and contracted covariance of \(J\mathcal L\).

The exact complete complement is therefore

\[
\boxed{
\mathcal J_B-\mathcal E_J(B)
=\frac12\operatorname{Tr}[(I-A_XJ)DB]
-\frac1{16}\sum_{\alpha,\mu}
\{((I-A_XJ)\mathcal L_\alpha)_\mu,P_\mu\}
+J_{L,B}.
}
\tag{13}
\]

For (7), \(A_XJ_{\theta,b}\) need not be a projection or a positive operator. No positivity or smallness of (13) is inferred. In particular, replacing \(A_X\) by \(A_{C_0}\) in this formula would remove an actual relative-orbit contribution and is not done.

For Borel reference and partition fields, define \(\mathcal E_J(B)\) by its multiplication expression (11) and the complete current by the weak Ward functional. At fixed \(b>0\), bounded equivariant mollification of \(J\), together with smooth equivariant source approximation and radial cutoffs, recovers (12)–(13) as identities of the combined weak expectations. The actual positive-mass position marginal and the fixed-rank source moment justify these limits. Separate classical derivatives across a partition boundary are not assigned to the individual terms. Equivalently the weak complement is \(\mathcal K(B)-N^{-2}\langle\mathcal E_J(B)\rangle\).

## Actual phase-correlated estimate

For \(I=1,\ldots,9\), let \(B_{I,k}(V)\) be the tuple with only component \(I\) nonzero, equal there to

\[
L f_{\epsilon,k}[e^{2\pi ikV_I/L}]_0.
\tag{14}
\]

Then

\[
B_\theta(V)=V+\sum_{I=1}^9\sum_{k\ne0}
e^{-2\pi ik\theta_I}B_{I,k}(V).
\tag{15}
\]

The cubic is linear in \(J\). Consequently the phase average of the source–cubic commutator is exactly

\[
\boxed{
\mathbb E_\theta\mathcal E_{J_{\theta,b}}(B_\theta(V))
=\mathcal E_{\widehat J_{0,b}}(V)
+\sum_{I=1}^9\sum_{k\ne0}
\mathcal E_{\widehat J_{k e_I,b}}(B_{I,k}(V)).
}
\tag{16}
\]

The nonzero modes are complex. Formula (16) is a bilinear identity; conjugate modes restore Hermiticity. In estimates, real and imaginary parts are treated separately, changing only numerical constants. No individual complex cubic is asserted to be anti-Hermitian.

For Hermitian matrices, the integral formula for the exponential gives

\[
\|e^{itA}-e^{itC}\|_{\mathrm{HS}}
\le |t|\|A-C\|_{\mathrm{HS}}.
\tag{17}
\]

Thus \(B_{I,k}(U)\) has global Lipschitz constant at most \(2\pi\Lambda|k f_{\epsilon,k}|\). The cubic bound applied to (10), followed by the actual equivariant Majorana KMS theorem mode by mode, proves

\[
\boxed{
\frac1{N^2}\left|
\mathbb E_\theta\langle
\mathcal E_{J_{\theta,b}}(B_\theta(U))\rangle
\right|
\le\frac{C\Lambda S_\epsilon}{L}
\left\{\beta\left(1+\sqrt{t_N}+\sqrt{v_N}\right)+1\right\}.
}
\tag{18}
\]

All moments on the right are actual Gibbs moments. The inverse may be merely Borel; its derivatives are not used by that theorem. Each Fourier coefficient supplies a bounded physical cubic, which is all the KMS argument needs.

There is also a sharp-reference comparison with no derivative of \(C_0\). Apply (17) to each source difference in (16), and use the multiplication norm of its commutator with the bounded cubic. Cauchy–Schwarz in the actual position marginal gives

\[
\boxed{
\frac1{N^2}\left|
\mathbb E_\theta\langle
\mathcal E_{J_{\theta,b}}(B_\theta(C_0))
-\mathcal E_{J_{\theta,b}}(B_\theta(U))\rangle
\right|
\le\frac{C S_\epsilon}{L}\,d_N.
}
\tag{19}
\]

In particular,

\[
\boxed{
\frac1{N^2}\left|
\mathbb E_\theta\langle
\mathcal E_{J_{\theta,b}}(B_\theta(C_0))\rangle
\right|
\le\frac{C S_\epsilon}{L}
\left[
\Lambda\left\{\beta(1+\sqrt{t_N}+\sqrt{v_N})+1\right\}
+d_N\right].
}
\tag{20}
\]

This is an estimate of the phase-correlated gauge component in the actual state. It does not replace the phase-dependent product by a product of independent averages.

The bound is uniform in \(b>0\). Each Fourier inverse has a pointwise limit as \(b\downarrow0\), with zero on coinciding joint eigenvalues, and remains bounded by (10). The source moments and the summable Fourier estimates therefore give a well-defined limiting averaged expectation obeying (18)–(20). This avoids requiring integrability of an individual sharp inverse before phase averaging.

## Signed Ward transfer and mass scale

Linearity of the complete weak current and the exact mean identity (5) imply

\[
\boxed{
\mathbb E_\theta\mathcal K(B_\theta(C_0))=\mathcal K(C_0),
\qquad
\mathbb E_\theta\mathcal K(B_\theta(U))=\mathcal K(U).
}
\tag{21}
\]

Hence their signed averaged complete-current difference obeys the stronger comparison

\[
\boxed{
\frac{|
\mathbb E_\theta\mathcal K(B_\theta(C_0))
-\mathbb E_\theta\mathcal K(B_\theta(U))|}{s}
\le\beta\sqrt{w_N}\,d_N.
}
\tag{22}
\]

There is no \(\epsilon^{-1}\) loss in (22). It uses cancellation at the source level before taking an absolute value. Combining (19) and (22) yields the corresponding signed comparison of the full weak complements with an additional \(C S_\epsilon d_N/(sL)\) term.

For fixed \(\Lambda,\delta\), the established actual estimates and (2), (3), (20) give

\[
\begin{aligned}
\frac1{N^2s}\left|
\mathbb E_\theta\langle
\mathcal E_{J_{\theta,0}}(B_\theta(C_0))\rangle
\right|
\le\frac{C_I}{\epsilon L}\bigl[
s^{-5/4}\ell(s)^{1/4}
+s^{-3/2+\varepsilon_0}\ell(s)^{1/2-\varepsilon_0}
+s^{-1}\bigr].
\end{aligned}
\tag{23}
\]

A fixed positive \(\epsilon\) already makes (23) integrable whenever \(1/2-\varepsilon_0<\gamma<1/2\) and \(L=s^{-\gamma}\). If a shrinking scalar transition fraction is desired, choose

\[
L=s^{-\gamma},\qquad \epsilon=\frac14s^\eta,
\qquad
\boxed{\frac12-\varepsilon_0<\gamma-\eta<\gamma<\frac12.}
\tag{24}
\]

Every term in (23) is mass integrable. The bounded internal source replacement (6) is also integrable because \(\gamma<1/2\), and (22) has the existing integrable commuting-approximation envelope. One admissible choice is

\[
\gamma=\frac12-\frac{\varepsilon_0}{4},
\qquad \eta=\frac{\varepsilon_0}{4}.
\tag{25}
\]

The first-inverse gauge component has therefore been controlled without the centroid derivative-weighted inverse. The unresolved object is the full averaged complement in (13), with its actual \(A_XJ_{\theta,0}\), Cartan and boundary contributions, and potential current. Equation (21) makes clear that the averaged complete source still carries the original commuting-source current; neither phase averaging nor (20) evaluates it. No decay of the actual weak-inertia count is assumed.
