# Dressed heat comparison

This note constructs a globally defined conditional boson squeeze and fermion rotation that generates the smooth-frequency trial family. Conjugating a dilation of the distinguished matrix by this unitary preserves that family. Nevertheless, the resulting transformation fails to give a mass-uniform upper form comparison for the actual BFSS singlet Hamiltonian. A compactly supported \(SU(2)\) singlet tube in a different matrix valley gives the obstruction. The dressing frequency may be an arbitrary positive function of the regulator mass.

The conclusion concerns this particular operator comparison method. It does not disprove a relative heat-trace estimate obtained by another method.

## Global unitary

Use the conventions of [smooth-frequency trial](smooth-frequency-trial.md), write \(X=X_1\), \(Y=(X_2,\ldots,X_9)\), \(d=N^2-1\), and fix \(a>0\). Define

\[
S_a(X)=(\Omega_X/a)^{1/2},
\qquad
\theta_a(X)=\arctan(D_X/a).
\tag{1}
\]

The bosonic operator on the eight transverse matrices is

\[
(B_a(X)f)(Y)
=\det_V(S_a(X))^4
f(S_a(X)Y_2,\ldots,S_a(X)Y_9).
\tag{2}
\]

It is unitary, and maps the product of frequency-\(a\) Gaussians to the eight conditional Gaussians \(b_X\) in that note. On the complete fermion space put

\[
U_a(X)
=\exp\!\left[-\frac{i}{4}
\psi^{\mathsf T}(\Gamma^2\otimes\theta_a(X))\psi\right].
\tag{3}
\]

Because \(D_X=iC_X\), the odd matrix function \(\theta_a(X)\) is purely imaginary and antisymmetric as a matrix transpose. Thus the exponent in (3) is anti-Hermitian. Its action on Majorana operators is

\[
U_a(X)^*\psi U_a(X)
=O_a(X)\psi,
\qquad
O_a(X)=\exp[-i\Gamma^2\otimes\theta_a(X)/2].
\tag{4}
\]

The real orthogonal matrix \(O_a(X)\) rotates the vacuum covariance into

\[
O_a(X)(iJ\otimes1)O_a(X)^{\mathsf T}
=iJ\otimes aR_X-\Gamma^1\otimes D_XR_X.
\tag{5}
\]

The phase also agrees with the normalized positive-exponential state in [smooth-frequency trial](smooth-frequency-trial.md). Indeed, on a color root block \(C_X=\left(\begin{smallmatrix}0&\Delta\\-\Delta&0\end{smallmatrix}\right)\), each of the eight spin copies sends the vacuum to

\[
\cos(\vartheta/2)|0\rangle
-i\sin(\vartheta/2)|12\rangle,
\qquad \vartheta=\arctan(\Delta/a).
\tag{6}
\]

Here

\[
\tan(\vartheta/2)
=\frac{\Delta}{\sqrt{\Delta^2+a^2}+a}
=\tanh\!\left(\frac12\operatorname{arsinh}(\Delta/a)\right),
\]

and the vacuum coefficient is positive. Therefore \(U_a(X)|0_J\rangle=u_a(X)\), including its global phase.

The decomposable unitary

\[
(W_a\Psi)(X,\cdot)=B_a(X)U_a(X)\Psi(X,\cdot)
\tag{7}
\]

acts on the complete boson–fermion Hilbert space. All its coefficients are smooth for \(a>0\) and gauge covariant. Hence it commutes with the gauge action and restricts to a unitary on the full singlet space. Both \(W_a\) and \(W_a^*\) map the invariant compactly supported smooth core onto itself: on a compact \(X\)-set the matrices \(S_a(X)\), their inverses, and all their derivatives are bounded. No eigenvalue chart or choice of root order enters (7).

This establishes a full-space unitary, rather than an isometry defined only on the trial subspace. It does not claim that \(W_a\) preserves the closed Hamiltonian form domain.

## Exact dressed dilation

Let \(k=e^s>0\), and dilate only \(X_1\):

\[
(D_s^{(1)}\Psi)(X,Y)=k^{d/2}\Psi(kX,Y),
\qquad
\mathscr D_{a,s}=W_aD_s^{(1)}W_a^*.
\tag{8}
\]

Define

\[
Q_{a,s}(X)
=(\Omega_X\Omega_{kX}^{-1})^{1/2},
\qquad
V_{a,s}(X)=U_a(X)U_a(kX)^*.
\tag{9}
\]

All matrix functions at \(X\) and \(kX\) commute. Consequently the exact action is

\[
(\mathscr D_{a,s}\Psi)(X,Y)
=k^{d/2}\det_V(Q_{a,s}(X))^4
V_{a,s}(X)
\Psi(kX,Q_{a,s}(X)Y_2,\ldots,Q_{a,s}(X)Y_9).
\tag{10}
\]

Its coordinate map will be denoted \(F_{a,s}\). The full positive Jacobian is \(k^d\det(Q_{a,s})^8\): the Jacobian matrix is block triangular despite the \(X\)-dependence of \(Q_{a,s}\). The inverse is \(F_{a,-s}\), and \(\mathscr D_{a,s}^{-1}=\mathscr D_{a,-s}\). These operators preserve the invariant smooth core. If \(q_{N,m}\) denotes the closed Hamiltonian form, the conjugated closed form has the exact domain

\[
\mathcal D(q_{N,m}\circ\mathscr D_{a,s})
=\{\Psi:\mathscr D_{a,s}\Psi\in\mathcal D(q_{N,m})\}.
\tag{11}
\]

All witnesses below lie in the common compactly supported core, so no assertion about equality of the two closed form domains is required.

For the original smooth-frequency trial vectors, the action is exactly \(\mathscr D_{a,s}\Psi_{L,a}=\Psi_{L/k,a}\). Thus the construction repairs the frequency mismatch within its distinguished trial family. The obstruction below uses a different valley direction in the same full singlet space.

## Transverse valley

It suffices to work at \(N=2\). Identify traceless Hermitian matrices with vectors in \(\mathbb R^3\) using \(t^b=\sigma^b/\sqrt2\). Then

\[
\operatorname{Tr}X^2=|x|^2,
\qquad
\|[X,Y]\|_{\rm HS}^2=2|x\times y|^2,
\qquad
D_X^2=2|x|^2(1-P_x),
\tag{12}
\]

where \(P_x\) is the orthogonal projection onto \(x\), when \(x\ne0\). Thus

\[
Q_{a,s}(x)=P_x+q_a(|x|)(1-P_x),
\qquad
q_a(z)=\left(\frac{2z^2+a^2}{2k^2z^2+a^2}\right)^{1/4}.
\tag{13}
\]

The function \(q_a\) is even. The determinant of \(Q_{a,s}\) is \(q_a(|x|)^2\); hence the full Jacobian in (10) is \(k^3q_a(|x|)^{16}\).

Use \(y=X_2=rn\), \(r>0\), \(n\in S^2\), as the long valley coordinate. For \(j\in A:=\{1,3,\ldots,9\}\), write

\[
X_j=z_jn+w_j,
\qquad w_j\perp n,
\qquad \eta_j=\sqrt r\,w_j.
\tag{14}
\]

The definitions of \(z_j=n\cdot X_j\), \(w_j=X_j-z_jn\), and their norms are gauge invariant or gauge covariant. The volume element, using any orthonormal frame in \(n^\perp\), is exactly

\[
d^3y\prod_{j\in A}d^3X_j
=r^2\,dr\,d\Omega(n)\,d^8z\prod_{j\in A}d^2w_j.
\tag{15}
\]

Local choices of tangent frame give the same quantities below. In particular, none of the wavefunctions requires a global tangent frame on the sphere.

### Compact-core trial

Fix \(\alpha>0\). Let \(u^{(2)}_\alpha(y)\) be the smooth-frequency fermion vector with distinguished gamma matrix \(\Gamma^2\) and the same \(J=\Gamma^1\Gamma^2\) vacuum. A spatial spin rotation taking \(\Gamma^1\) to \(\Gamma^2\) and \(\Gamma^2\) to \(-\Gamma^1\) leaves \(J\) fixed and gives this vector directly from the previous construction. Its covariance is

\[
Q^{(2)}_\alpha(y)
=iJ\otimes\alpha(D_y^2+\alpha^2)^{-1/2}
-\Gamma^2\otimes D_y(D_y^2+\alpha^2)^{-1/2}.
\tag{16}
\]

Choose real \(h\in C_c^\infty((1,2))\) and \(\rho\in C_c^\infty(\mathbb R^8)\), with

\[
4\pi\int_1^2\sigma^2h(\sigma)^2\,d\sigma=1,
\qquad
\int|\rho(z)|^2\,dz=1,
\qquad
\operatorname{supp}\rho\subset\{1<z_1<2\}.
\tag{17}
\]

The last condition keeps the distinguished \(X_1\) away from zero, while it remains bounded. Put

\[
\omega_\alpha(r)=\sqrt{2r^2+\alpha^2},
\qquad
G_r(w)=\left(\frac{2\omega_\alpha(r)}{\pi}\right)^4
\exp\!\left[-\omega_\alpha(r)\sum_{j\in A}|w_j|^2\right].
\tag{18}
\]

This is the normalized Gaussian on the sixteen fast real coordinates. Let \(\chi\in C_c^\infty([0,\infty))\) equal one on \([0,1]\), vanish on \([4,\infty)\), and satisfy \(0\le\chi\le1\). For \(R>2\), choose

\[
K_R=\sqrt{C_0\log R},
\qquad
\Psi_R=c_RR^{-3/2}h(r/R)\rho(z)G_r(w)
\chi\!\left(\frac{\sum_j|\eta_j|^2}{K_R^2}\right)
u^{(2)}_\alpha(y),
\tag{19}
\]

where \(c_R>0\) normalizes the vector. The constant \(C_0\) is fixed sufficiently large below. Gaussian tails show that \(c_R\to1\). Equation (19) is a gauge-singlet compactly supported smooth vector: its support has \(R<r<2R\), bounded \(z\), and \(|w|\le2K_R/\sqrt r\). It vanishes near \(y=0\), where the coordinates in (14) would be singular.

Take \(m_R=R^{-2}\). Then

\[
q_{2,m_R}[\Psi_R]\le C,
\tag{20}
\]

with \(C\) independent of \(R\). Here is a direct bound. Add the nonnegative auxiliary potential \(\alpha^2\sum_j|w_j|^2\) to the physical fast oscillator. This replaces its physical potential \(2r^2\sum_j|w_j|^2\) by \(\omega_\alpha(r)^2\sum_j|w_j|^2\). The Gaussian \(G_r\) is the exact ground vector of that auxiliary oscillator, with energy \(8\omega_\alpha(r)\). The physical fast kinetic and \(X_2\)-quartic expectation is \(8\omega_\alpha(r)-4\alpha^2/\omega_\alpha(r)\), and in particular is bounded above by the auxiliary energy. The fermion expectation from (16) is

\[
\langle F_2(y)\rangle
=-\frac{16r^2}{\omega_\alpha(r)},
\qquad
8\omega_\alpha(r)+\langle F_2(y)\rangle
=\frac{8\alpha^2}{\omega_\alpha(r)}.
\tag{21}
\]

Thus the second identity in (21) is an upper bound on the physical residual, whose exact uncut value is \(4\alpha^2/\omega_\alpha(r)\). Every other Yukawa term has expectation zero, pointwise in the bosonic coordinates. Applying the normalized ground-state transform to the auxiliary oscillator shows that inserting the cutoff adds only

\[
\frac14\,
\frac{\int|\nabla_w\chi|^2|G_r|^2\,dw}
{\int\chi^2|G_r|^2\,dw}
\le C R\,\operatorname{poly}(K_R)e^{-cK_R^2}.
\tag{22}
\]

Increasing \(C_0\) makes this bounded and tending to zero. The longitudinal kinetic energy is bounded by a constant times \(\|\nabla\rho\|_2^2\). The remaining quartic terms are \(O(R^{-1})\), because \(z\) has compact support and the Gaussian moments of \(w\) are \(O(R^{-1/2})\) per factor. The \(y\)-kinetic term is bounded: radial derivatives of the normalized Gaussian cost \(O(R^{-2})\), and angular differentiation gives \(O(R^{-1})\), since varying \(n\) changes \(w_j\) by \(-z_j\,dn\) and \(\nabla_wG_r=O(rw)G_r\). The fermion derivative obeys \(\|\partial_yu^{(2)}_\alpha\|\le C/r\) on \(r\ge R\); this follows either by its explicit radial and angular dependence or by the divided-difference metric with eigenvalues \(0,\pm\sqrt2r\). Cutoff derivatives have the same bounds with Gaussian tails. Finally the regulator is \(O(m_R^2R^2)=O(R^{-2})\). These estimates prove (20).

### Physical fast-coordinate transformation

The large transverse change of \(X_2\) under \(Q_{a,s}(X_1)\) must be retained. Applying only the small-\(X_1\) expansion of \(Q\) would miss this effect.

For a commuting background \(X_1=zn\), \(X_2=rn\), set

\[
q=q_a(z),\qquad
b=\frac{1-q}{z},\qquad
\gamma=\frac{q^2-1}{2z^2}.
\tag{23}
\]

Work first with bounded \(z\) whose first component stays away from zero and \(|\eta|\le C K_R\). Under the exact coordinate map \(F_{a,s}\), denote the new version of (14) by primes. Direct expansion of (13) gives

\[
\begin{aligned}
r'&=r+\gamma|\eta_1|^2+O(\operatorname{poly}(K_R)r^{-1/2}),\\
n'&=n+b\eta_1/\sqrt r+O(\operatorname{poly}(K_R)r^{-1}),\\
z'_1&=kz_1+O(\operatorname{poly}(K_R)r^{-1}),\\
z'_j&=z_j+O(\operatorname{poly}(K_R)r^{-1}),\qquad j\ne1,\\
\eta'_1&=kq\eta_1+O(\operatorname{poly}(K_R)r^{-1/2}),\\
\eta'_j&=q\eta_j+O(\operatorname{poly}(K_R)r^{-1/2}),\qquad j\ne1.
\end{aligned}
\tag{24}
\]

The last two formulas identify tangent planes by the minimal local rotation from \(n'\) to \(n\). They and their derivative bounds can be checked from the following exact formulas. Set \(t=z_1\), \(e^2=|\eta_1|^2/r\), \(\varrho^2=t^2+e^2\), \(\widehat q=q_a(\varrho)\), and

\[
A_0=\left(\frac{t^2+\widehat q^{\,2}e^2}{t^2+e^2}\right)^{1/2}.
\]

Then

\[
\begin{aligned}
r'&=rA_0,
& z'_1&=kt/A_0,
&\eta'_1&=k\widehat q A_0^{-1/2}\eta_1,\\
z'_j&=z_jA_0+
\frac{(1-\widehat q^{\,2})t}{r\varrho^2A_0}
(\eta_1\cdot\eta_j),
&&\qquad j\ne1,\\
\eta'_j&=\widehat q\sqrt{A_0}
\left[1+(A_0^{-1}-1)P_{\eta_1}\right]\eta_j,
&&\qquad j\ne1.
\end{aligned}
\tag{24a}
\]

Here \(P_{\eta_1}\) is the rank-one projection along \(\eta_1\) in \(n^\perp\); its product with \(A_0^{-1}-1\) extends smoothly to zero. Also \(n'=Q_{a,s}(X_1)n/A_0\) exactly. Taylor expansion in \(e^2\), on the fixed annulus for \(t\), gives fast remainders \(O((1+K_R)^3/r)\), slow remainders \(O((1+K_R)^2/r)\), and radial remainder \(O((1+K_R)^4/r)\) after the displayed quadratic radial term in (24). The same bounds, with these polynomial powers enlarged if necessary, hold after one \(\eta\)-derivative. These stronger estimates imply all the bounds written in (24).

For clarity, the linear transverse part of the exact calculation is

\[
\begin{aligned}
y'&=rn+rbw_1+O(r|w_1|^2),\\
X'_1&=kz_1n+kw_1,\\
X'_j&=z_jn+z_jbw_1+qw_j+O(|w|^2),\quad j\ne1.
\end{aligned}
\tag{25}
\]

Subtracting the component parallel to \(n'=n+bw_1+O(|w|^2)\) leaves \(k(1-z_1b)w_1=kqw_1\) in the first fast mode and \(qw_j\) in each other fast mode. The large shift \(rbw_1\) is therefore a change of the gauge-orbit direction as well as a coordinate change. Omitting that shift gives the wrong fast transformation.

All the constants in (24) can be chosen uniformly for \(a\in(0,\infty)\). On a compact annulus \(\delta\le|X_1|\le M\), \(q_a(|X_1|)\), its derivatives of any fixed finite order, and the corresponding coefficients of \(Q_{a,s}\) are uniformly bounded. This follows directly from (13), or by writing \(q_a(z)\) as a smooth function of \(a/|z|\), including its limits at zero and infinity. For the fermions, the eigenvalues of \(D_{X_1}\) are \(0,\pm\sqrt2|X_1|\). Its spectral projectors have uniformly bounded derivatives on that annulus, and \(\arctan(\pm\sqrt2|X_1|/a)\) and their radial derivatives are uniformly bounded. Consequently the same statement holds for \(U_a\) and \(V_{a,s}\).

The inverse map is \(F_{a,-s}\), with these same properties. Since (19) has \(z_1\in(1,2)\), the support of \(\mathscr D_{a,s}\Psi_R\) lies, uniformly in \(a\), in an output tube with \(r/R\) bounded above and below, compact \(z\), \(z_1\) bounded away from zero, and \(|\eta|\le C K_R\). Thus all expansions apply on the complete transformed support.

### Fast kinetic control

The following weighted convergence makes the derivative step explicit. Let

\[
c=\sqrt2,
\qquad
g(\eta)=\left(\frac{2c}{\pi}\right)^4e^{-c|\eta|^2},
\qquad
\rho_s(z)=\sqrt{k}\,\rho(kz_1,z_3,\ldots,z_9),
\tag{26}
\]

and define the normalized fast Gaussian

\[
g_{a,s,z}(\eta)
=kq_a(z_1)^8
g\bigl(kq_a(z_1)\eta_1,
q_a(z_1)\eta_3,\ldots,q_a(z_1)\eta_9\bigr).
\tag{27}
\]

The factor \(kq^8\) is the square root of the determinant of the sixteen-dimensional physical fast-coordinate map, whose determinant is \(k^2q^{16}\). Its product with the longitudinal factor \(\sqrt{k}\) agrees with the full amplitude \(k^{3/2}q^8\) in (10).

Use the exact rescaling to flat measure \(d\sigma\,d\Omega(n)\,dz\,d\eta\), where \(r=R\sigma\):

\[
(\mathcal T_R\Phi)(\sigma,n,z,\eta)
=R^{1/2}r^{-3}
\Phi\bigl(rn,\{z_jn+\eta_j/\sqrt r\}_{j\in A}\bigr).
\tag{28}
\]

The exponent \(r^{-3}\) follows from (15): after \(w=\eta/\sqrt r\), the volume is \(r^{-6}dr\,d\Omega\,dz\,d\eta\). Thus (28) is an isometry on this coordinate representation.

The limit \(u^{(2)}_\infty(n)=\lim_{r\to\infty}u^{(2)}_\alpha(rn)\) exists smoothly on the sphere. Put

\[
\zeta_{a,s}(n,z_1)
=V_{a,s}(z_1n)u^{(2)}_\infty(n),
\qquad
f_{a,s}=\sigma h(\sigma)\rho_s(z)
g_{a,s,z}(\eta)\zeta_{a,s}(n,z_1).
\tag{29}
\]

Equations (10), (24), and (28) imply

\[
\sup_{a>0}\left[
\|(1+|\eta|)(\mathcal T_R\mathscr D_{a,s}\Psi_R-f_{a,s})\|_2
+\sum_{j\in A}\|\partial_{\eta_j}
(\mathcal T_R\mathscr D_{a,s}\Psi_R-f_{a,s})\|_2
\right]\longrightarrow0.
\tag{30}
\]

Here and below the functions are extended by zero outside the radial coordinate chart. A detailed way to check (30) is to retain the cutoff through the expansion. On its support, every coordinate and amplitude error, and its first \(\eta\)-derivative, is bounded by \(R^{-1/2}\operatorname{poly}(K_R)\), uniformly in \(a\); (24) gives the coordinate errors, and \(r'/R-r/R=O(K_R^2/R)\) controls the radial envelope. Differentiating the Gaussian exponent preserves such a bound with an additional fixed polynomial in \(K_R\). The leading fast scales \(kq\) and \(q\) are bounded above and below by positive constants depending only on \(k\), so the tails are uniformly Gaussian. Removing the retained cutoff then costs \(\operatorname{poly}(K_R)e^{-c_sK_R^2}\) in each norm in (30). The normalization satisfies \(c_R\to1\). Since \(K_R=O(\sqrt{\log R})\), both error bounds tend to zero.

The fermion derivative causes no missing leading kinetic term in this calculation. On the output tube, \(\partial_\eta X_1=O(r^{-1/2})\), while \(\partial_\eta n'=O(r^{-1/2})\) and \(\partial_\eta r'=O(\operatorname{poly}(K_R))\). The smooth annulus bounds for \(V_{a,s}\) and the radial/angular bounds for \(u^{(2)}_\alpha\) therefore give

\[
\partial_\eta\bigl[V_{a,s}(X_1)u^{(2)}_\alpha(y')\bigr]
=O(\operatorname{poly}(K_R)r^{-1/2}),
\tag{31}
\]

uniformly in \(a\). The leading fermion factor in (29) has no \(\eta\)-dependence. Thus (30) controls the fast derivative of the entire vector, including the fermion rotation, rather than just its scalar amplitude.

At fixed \(y\), the Euclidean kinetic energy in the other eight matrices splits exactly and orthogonally into longitudinal and fast parts:

\[
\frac14\sum_{j\in A}\int|\nabla_{X_j}\Phi|^2
=\frac14\sum_{j\in A}\int
\left(|\partial_{z_j}\mathcal T_R\Phi|^2
+r|\partial_{\eta_j}\mathcal T_R\Phi|^2\right).
\tag{32}
\]

The integration on the right uses the flat measure in (28). There is no mixed longitudinal–fast term. The \(X_2\) kinetic form is separately nonnegative. For a lower bound on the transformed energy, both that kinetic form and the longitudinal term in (32) can therefore be discarded. This avoids any need to infer convergence of kinetic energy from pointwise convergence alone; the only retained derivative form is controlled directly by (30).

### Positive mismatch

On a commuting background \(X_1=z_1n\), the rotation \(V_{a,s}(z_1n)\) commutes with \(F_2(rn)\). At the one-particle level, its generator contains \(\Gamma^2\otimes[\arctan(D_{z_1n}/a)-\arctan(kD_{z_1n}/a)]\), whereas the \(F_2\) matrix is \(\Gamma^2\otimes D_{rn}\); their color factors commute. Hence

\[
\langle\zeta_{a,s},F_2(rn)\zeta_{a,s}\rangle
=-8\sqrt2\,r.
\tag{33}
\]

The uniform convergence underlying (30) also controls the expectation of \(F_2/r\), whose finite-dimensional operator norm is bounded. Every other matrix \(X_j\) is uniformly bounded on the transformed support, so the sum of the other Yukawa terms has operator norm \(O(1)\). The remaining scalar quartic terms and the regulator are nonnegative.

The retained \(X_2\)-quartic potential is exactly

\[
V_{2,\perp}=2r^2\sum_{j\in A}|w_j|^2
=2r\sum_{j\in A}|\eta_j|^2.
\tag{34}
\]

For a two-real-dimensional fast Gaussian with scale \(t\), its leading kinetic energy is \(\sqrt2\,r t^2/2\), and its leading potential energy is \(\sqrt2\,r t^{-2}/2\). Define

\[
\mu_h=4\pi\int_1^2\sigma^3h(\sigma)^2\,d\sigma>0,
\tag{35}
\]

and

\[
\mathcal M_{a,s}(z)
=(kq_a(z))^2+(kq_a(z))^{-2}-2
+7\bigl(q_a(z)^2+q_a(z)^{-2}-2\bigr).
\tag{36}
\]

Equations (30)–(34) yield the uniform lower bound

\[
\frac1R q_{2,m_R}[\mathscr D_{a,s}\Psi_R]
\ge
\frac{\sqrt2}{2}\mu_h
\int|\rho_s(z)|^2\mathcal M_{a,s}(z_1)\,dz
-\varepsilon_R,
\qquad
\sup_{a>0}|\varepsilon_R|\longrightarrow0.
\tag{37}
\]

No potentially negative kinetic cross term has been dropped: (30) evaluates the complete fast derivative, (32) is an exact orthogonal splitting, and only separate nonnegative kinetic forms are omitted.

If \(k>1\), then \(k^{-1/2}\le q_a(z)\le1\), so \(k\le(kq_a(z))^2\le k^2\). If \(0<k<1\), then \(1\le q_a(z)\le k^{-1/2}\), so \(k^2\le(kq_a(z))^2\le k\). The function \(v+v^{-1}-2\) increases away from \(v=1\), and each of the other seven contributions in (36) is nonnegative. Therefore

\[
\mathcal M_{a,s}(z)\ge k+k^{-1}-2>0
\qquad(s\ne0),
\tag{38}
\]

uniformly in \(a>0\) and \(z\). Combining (20), (37), and (38) gives

\[
\boxed{
\sup_R q_{2,m_R}[\Psi_R]<\infty,
\qquad
\liminf_{R\to\infty}\inf_{a>0}
\frac{q_{2,m_R}[\mathscr D_{a,s}\Psi_R]}{R}
\ge\frac{\sqrt2}{2}\mu_h(k+k^{-1}-2)>0.
}
\tag{39}
\]

## Form-comparison consequence

Fix \(s\ne0\). For any positive choice \(a=a(m)\), there are no finite constants \(C,C'\), independent of all sufficiently small masses, such that

\[
\mathscr D_{a(m),s}^*H_{2,m}\mathscr D_{a(m),s}
\le C H_{2,m}+C'
\tag{40}
\]

as a quadratic-form inequality. Indeed, the common-core vectors (19) at \(m_R=R^{-2}\) have bounded right-hand expectation and an unbounded left-hand expectation by (39). The same statement holds with both Hamiltonians shifted by \(E_0(2,m)\): the shift is nonnegative and is bounded above along this sequence by (20). Applying the argument with \(-s\) and conjugating also excludes the reverse comparison with mass-independent constants.

The obstruction is specific enough to include the smooth-frequency conditional dressing on the full singlet space, even with a mass-dependent smoothing frequency. It leaves open a transformation depending on the complete commuting valley direction, and comparisons performed directly at the level of heat traces or spectral counts.

## Validation status

The derivation above is analytic and uses actual compact-core singlets. An independent reviewer checked the unitary convention, auxiliary-oscillator cutoff bound, tube Jacobian and exact minimal-rotation identities, physical fast transformation, normalization, uniform fast-derivative convergence including the fermion factor, dominant-Yukawa commutation, and the forward, reverse, ground-shifted, and arbitrary-\(a(m)\) consequences. A separate coordinate review independently checked the Jacobian, tube measure, exact coordinate formulas, and orthogonal kinetic splitting. The review corrected the initial identification of the auxiliary oscillator energy with the physical oscillator energy; (21)–(22) now state the auxiliary upper comparison explicitly. The corrected derivation passed both checks.
