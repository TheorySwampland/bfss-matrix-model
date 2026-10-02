# Valley IMS form obstruction

The fixed valley partition in [global cluster control](cluster-global-control.md) has an IMS error that is small relative to the scalar quartic potential. It nevertheless has no finite relative form bound with respect to the full unregulated singlet Hamiltonian, and no such bound uniform in positive mass. The exact [smooth-frequency singlet](smooth-frequency-trial.md) proves this at every fixed rank. Subtracting the same IMS multiplier from both local Hamiltonians gives an exact same-mass identity, but its shifted valley operator loses mass-uniform lower stability at all sufficiently large ranks.

The [entry](../ENTRY.md), [complete problem](../input/problem.md), full smooth-frequency construction and its [algebra review](smooth-frequency-algebra-review.md), and the global cluster partition were read. All eighteen equations and both obstructions passed an [independent review](valley-ims-form-obstruction-review.md). This note concerns this fixed partition and these two proposed repairs. It does not rule out a different valley partition, a mass-uniform trace inequality proved by another method, or the already established fixed-positive-mass comparison.

## Fixed partition

Let \(N\ge2\), \(d=N^2-1\), and write the prescribed physical singlet Hamiltonian as \(H_{N,m}=T+V+F+M_m\), where \(H_N=H_{N,0}\ge0\) and \(M_m=Nm^2R^2/2\). Set

\[
a_N=\sqrt{32Nd},\qquad
R^2=\sum_{I=1}^9\operatorname{Tr}X_I^2,\qquad
\rho_N=\sqrt{R^2+N},\qquad
u_N=\frac{V}{a_N\rho_N}.
\tag{1}
\]

Take the same smooth nondecreasing cutoff \(\theta\) as in the global partition: it is zero on \([0,4]\), equals \(\pi/2\) on \([8,\infty)\), and \(C_\theta=\|\theta'\|_\infty<\infty\). The two multipliers and their exact IMS error are

\[
\chi_{\rm v}=\cos\theta(u_N),\qquad
\chi_{\rm b}=\sin\theta(u_N),\qquad
W_N=\frac{\theta'(u_N)^2}{2N}|\nabla u_N|^2.
\tag{2}
\]

Their enlarged Dirichlet regions are \(\mathcal V_N=\{u_N<16\}\) and \(\mathcal B_N=\{u_N>2\}\). All these quantities are gauge invariant. The pointwise fermion estimate is \(F\ge-a_NR\).

There is indeed a rank-small pointwise comparison to \(V\). The reviewed gradient bound is \(|\nabla V|^2\le16NR^2V\). Also \(\|[A,B]\|_{\rm HS}\le2\|A\|_{\rm HS}\|B\|_{\rm HS}\) gives \(V\le NR^4\). Consequently, on \(V>0\),

\[
\begin{aligned}
\frac{|\nabla u_N|^2}{2NV}
&\le
\frac{16R^2}{a_N^2\rho_N^2}
+\frac{VR^2}{Na_N^2\rho_N^6}
\le\frac{17}{a_N^2},\\
0\le W_N&\le\delta_NV,\qquad
\delta_N=\frac{17C_\theta^2}{32Nd}.
\end{aligned}
\tag{3}
\]

At \(V=0\), nonnegativity and smoothness of \(V\) imply \(\nabla V=0\), so the final comparison extends there. The counterexample below shows why (3) cannot be replaced by a comparison to \(H_N\): the actual fermion cancellation remains essential in the large-radius valley.

## Exact physical trial

Use the normalized smooth-frequency state \(\Psi_L=\Psi_{L,1}\) from equation (11) of the trial source. Distinguish \(X=X_1\), and write \(Y_I=X_I\), \(2\le I\le9\). For fixed \(X\), its eight independent transverse bosonic probabilities are centered Gaussians of covariance

\[
\frac1{2N}R_X,\qquad
R_X=(D_X^2+1)^{-1/2},\qquad
D_X(Z)=-[X,Z],
\tag{4}
\]

where \(D_X\) acts on the complexification of the traceless Hermitian color space. Its square preserves the real color space and is positive there. The fermion vector has unit norm at every \(X\). The \(X\)-marginal has density proportional to \(e^{-N\operatorname{Tr}X^2/L^2}\). Thus these bosonic probabilities are the exact probabilities for every scalar observable below, without discarding or projecting any fermion state.

The trial source proves global gauge invariance and singlet form-domain membership for each \(N,L\). Its exact total-energy identity gives

\[
\begin{aligned}
q_{N,m}[\Psi_L]
&=\frac d4(L^{-2}+m^2L^2)
+2(1+m^2)\mathbb E_L\operatorname{Tr}_{\rm ad}R_X
+\frac8N\mathbb E_L\mathcal B(X),\\
\operatorname{Tr}_{\rm ad}R_X&\le d,\qquad
0\le\mathcal B(X)\le Nd,\\
q_{N,m}[\Psi_L]
&\le 10d+\frac d{4L^2}
+m^2\left(\frac{dL^2}{4}+2d\right).
\end{aligned}
\tag{5}
\]

The bound on \(\mathcal B=\sum_i(\sum_jr_{ij})^2-N\) follows from \(0<r_{ij}\le1\). In particular \(q_N[\Psi_L]\) stays bounded as \(L\to\infty\). The positive-mass sequence \(m_L=L^{-2}\) has the same property.

## Positive-probability event

Set \(X=LA\). The law of \(A\) has the fixed strictly positive density proportional to \(e^{-N\operatorname{Tr}A^2}\). Restrict \(A\) to a compact neighborhood with nonempty interior consisting of nonzero matrices with simple spectrum. In a local smooth orthonormal frame, decompose the real traceless Hermitian color space into the Cartan space \(\mathfrak t_A=\ker D_A^2\) and its orthogonal complement \(\mathfrak t_A^\perp\). Write

\[
Y_I=T_I+L^{-1/2}Z_I,\qquad
T_I\in\mathfrak t_A,\quad Z_I\in\mathfrak t_A^\perp.
\tag{6}
\]

Conditional on \(A\), \(T_I\) and \(Z_I\) are independent Gaussians. Their covariances are, respectively,

\[
\frac1{2N}1_{\mathfrak t_A},\qquad
\frac1{2N}(D_A^2+L^{-2})^{-1/2}
\big|_{\mathfrak t_A^\perp}
\longrightarrow
\frac1{2N}|D_A|^{-1}
\big|_{\mathfrak t_A^\perp}.
\tag{7}
\]

The convergence is uniform on the chosen compact \(A\)-neighborhood. Every limiting covariance is positive definite. Hence any sufficiently small open event with compact closure in these \((A,T,Z)\) coordinates has probability bounded below by a positive constant for all large \(L\). The constant may depend on \(N\) and the event. No uniform lower probability in rank is needed.

Since the \(T_I\) commute with \(A\) and with each other, the exact quartic expression and the radius have the following limits, uniformly on compact subsets of this chart:

\[
\begin{aligned}
\frac{V(LA,T+L^{-1/2}Z)}{L}
&\longrightarrow
v(A,Z):=\frac N2\sum_{I=2}^9\|[A,Z_I]\|_{\rm HS}^2,\\
\frac{\rho_N(LA,T+L^{-1/2}Z)}L
&\longrightarrow r(A):=\|A\|_{\rm HS},\\
u_N(LA,T+L^{-1/2}Z)
&\longrightarrow U(A,Z):=\frac{v(A,Z)}{a_Nr(A)}.
\end{aligned}
\tag{8}
\]

For example, the \(X,Y_I\) quartic contribution is exactly \(Lv(A,Z)\), and the purely transverse quartic contribution is \(O(L^{-1})\). The radius expansion has relative error \(O(L^{-2})\).

The gradient in a physical transverse direction must be taken before performing the rescaling in (6). Projecting that gradient to \(\mathfrak t_A^\perp\) gives

\[
L^{-1/2}\nabla_{Y_I,\perp}u_N
\longrightarrow
\frac{N D_A^2Z_I}{a_Nr(A)}.
\tag{9}
\]

Indeed, the leading derivative of \(V\) is \(NL^{3/2}D_A^2Z_I\); derivatives of the purely transverse quartic and the denominator are lower order. This convergence too is uniform on compact events.

The cutoff increases by \(\pi/2\) between four and eight, so some nonempty open interval \(J\subset(4,8)\) has \(\theta'>b>0\). Fix a regular nonzero \(A\). Scaling any nonzero off-diagonal tuple \(Z\) makes \(U(A,Z)\) range over \((0,\infty)\), while the right side of (9) remains nonzero. One can therefore choose an open event with compact closure as above on which \(U\in J\) and the sum of squared limits in (9) is bounded below by a positive constant. Equations (7)–(9) imply

\[
\boxed{\displaystyle
\langle\Psi_L,W_N\Psi_L\rangle\ge c_NL
\quad(L\ge L_N),\qquad c_N>0.}
\tag{10}
\]

All expectations in (10) are finite for finite \(L\), for example by the global bound \(W_N\le\delta_NV\).

## Failed relative form bound

Combining (5) and (10) disproves, at every fixed \(N\ge2\), the existence of any finite constants \(\varepsilon_N,C_N\ge0\) such that

\[
\langle\Psi,W_N\Psi\rangle
\le\varepsilon_N q_N[\Psi]+C_N\|\Psi\|^2
\quad\text{for all physical singlet form vectors }\Psi.
\tag{11}
\]

The failure holds for arbitrary finite \(\varepsilon_N\), not only for a coefficient tending to zero with rank. Taking \(m=m_L=L^{-2}>0\) in the same exact states also disproves the mass-uniform version

\[
W_N\le\varepsilon_NH_{N,m}+C_N
\quad\text{as forms for every sufficiently small }m>0,
\tag{12}
\]

when the two constants are independent of \(m\). Fixed-positive-mass bounds, including those already proved in global cluster control, are unaffected. In particular, (11)–(12) do not by themselves disprove an ordinary heat-trace comparison.

## Shifted local instability

Consider also the exact proposed repair

\[
A_{{\rm v},m}=H^{{\rm v},D}_{N,m}-W_N,\qquad
A_{{\rm b},m}=H^{{\rm b},D}_{N,m}-W_N.
\tag{13}
\]

At positive mass these are well-defined lower-bounded forms: the already reviewed scalar bound \(W_N\le M_m/2+\delta_{N,m}\), together with \(H_N\ge0\), makes the subtraction a relative form perturbation of bound at most one half. At zero mass, the following argument concerns the corresponding quadratic expressions on compactly supported smooth singlets and proves that the valley expression has no lower-bounded extension agreeing on that core.

Choose \(N\) large enough that \(\delta_N\le1/4\). On \(\mathcal B_N\), one has \(F\ge-V/2\), so

\[
A_{{\rm b},m}\ge T^D+\frac14V+M_m
\quad(m\ge0).
\tag{14}
\]

Repeat the positive-event construction with \(8<U<9\), where \(\chi_{\rm b}=1\). The positive limiting value of \(v\) then gives, for some \(b_N>0\) and all large \(L\),

\[
q_{A_{{\rm b},m}}[\chi_{\rm b}\Psi_L]\ge b_NL.
\tag{15}
\]

The two localized vectors have their required Dirichlet support margins. The exact IMS identity, with the identical multiplier \(W_N\) subtracted in both regions, is

\[
q_{A_{{\rm v},m}}[\chi_{\rm v}\Psi_L]
+q_{A_{{\rm b},m}}[\chi_{\rm b}\Psi_L]
=q_{N,m}[\Psi_L].
\tag{16}
\]

All terms are finite on these states. Smooth invariant radial cutoffs justify (16) on the local cores and its use at zero mass; convergence follows from the finite kinetic, quartic, mass, and absolute Yukawa expectations of \(\Psi_L\), together with \(W_N\le\delta_NV\).

For all sufficiently large \(L\ge1\) and \(0\le m\le1\), (5), (15), and (16) yield constants \(K_N,D_N>0\) independent of \(L,m\) such that

\[
q_{A_{{\rm v},m}}[\chi_{\rm v}\Psi_L]
\le K_N+D_Nm^2L^2-b_NL.
\tag{17}
\]

The localized vector is nonzero: another fixed positive-probability event has \(U<4\), where \(\chi_{\rm v}=1\). Its norm is at most one. At \(m=0\), (17) tends to \(-\infty\); normalizing a vector with a negative numerator only decreases its Rayleigh quotient. Thus \(A_{{\rm v},0}\) is unbounded below on its singlet core. For positive \(m\) sufficiently small, taking \(L=b_N/(2D_Nm^2)\) proves

\[
\boxed{\displaystyle
\inf\sigma(A_{{\rm v},m})
\le K_N-\frac{b_N^2}{4D_Nm^2}
\longrightarrow-\infty
\quad(m\downarrow0).}
\tag{18}
\]

This is a loss of mass-uniform lower stability in the shifted valley operator, while the shifted bulk remains controlled by (14). The exact identity (16) is valid but does not supply the desired stable mass-uniform replacement of the unshifted local trace. The separate [logarithmic threshold construction](logarithmic-valley-localization.md) supplies a different partition and proves its own mass-uniform form estimate. Its moving threshold is outside the scope of this fixed-partition obstruction.
