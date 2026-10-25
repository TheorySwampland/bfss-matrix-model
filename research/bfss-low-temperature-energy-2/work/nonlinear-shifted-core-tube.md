# Nonlinear shifted core tube

The complete supercharge comparison transfers the low-rank harmonic frequency estimate to the actual nonlinear shifted core Hamiltonian on a fixed operator-width tube. The comparison scales the entire positive affine oscillator, including its fermions. Its scalar loss is at most \(72(\delta^{-1}-1)Nn w^4\), where \(w\) is the tube width; it has no additional term proportional to the size of the background tuple.

This is an ordinary Dirichlet heat theorem on a fixed local tube. It does not assemble such tubes into a global centered-domain estimate or impose a separate core-singlet condition. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The harmonic frequency and soft-ball estimate are used from [low-rank curvature frequency](low-rank-curvature-frequency.md), without re-review. The whole-core comparison here is distinct from the projected normal-plane setting of [relative tube nonlinear square](relative-tube-nonlinear-square.md): every differential coordinate and every original core fermion is retained. This new transfer has not undergone independent review.

## Fixed local operator

Let \(2\le n\le N\), put \(\mathfrak g=\mathfrak{su}(n)\), and fix \(B\in\mathfrak g^9\). Let \(K=(K_{IJ})_{I<J}\) be a constant Hermitian two-form. Decompose

\[
K=K^0+K^{\rm cen},
\qquad
c_K=\frac N2\sum_{I<J}\|K_{IJ}^{\rm cen}\|_{\rm HS}^2
=\frac N{2n}\sum_{I<J}(\operatorname{Tr}K_{IJ})^2.
\tag{1}
\]

Here \(K^0\) is tracefree in color. Write \([X,Y]_R=-i[X,Y]\), and define the background residual and linearized commutator by

\[
\begin{aligned}
E_{0,IJ}&=[B_I,B_J]_R+K^0_{IJ},\\
(\mathcal L_BY)_{IJ}
&=[B_I,Y_J]_R+[Y_I,B_J]_R.
\end{aligned}
\tag{2}
\]

For \(w>0\), let \(\Omega\) be any open set satisfying

\[
\Omega\subset\Omega_w
:=\{Y\in\mathfrak g^9:\max_I\|Y_I\|_{\rm op}<w\}.
\tag{3}
\]

On \(L^2(\Omega)\otimes\mathscr F_n\), where \(\dim\mathscr F_n=2^{8(n^2-1)}\), consider the actual translated nonlinear Dirichlet operator

\[
\begin{aligned}
H_{B,K}^{\Omega}
={}&-\frac1{2N}\Delta_\Omega^D
+\frac N2\sum_{I<J}
\|[B_I+Y_I,B_J+Y_J]_R+K_{IJ}\|_{\rm HS}^2\\
&+F_n(B+Y).
\end{aligned}
\tag{4}
\]

The superscript \(\Omega\) always denotes the Dirichlet form realization. All polynomial coefficients are bounded on this tube at fixed \(B,K,n\), and its form domain is \(H_0^1(\Omega;\mathscr F_n)\). No boundary smoothness is needed for the comparisons below. An empty domain has zero heat trace.

## Complete supercharge comparison

Define the affine and quadratic multiplier pieces by

\[
\begin{aligned}
Q_\alpha^{\rm aff}
&=\frac1{\sqrt N}p_I^a\Gamma^I_{\alpha\beta}\psi_\beta^a
+\sqrt N\sum_{I<J}
(E_0+\mathcal L_BY)_{IJ}^a
\Gamma^{IJ}_{\alpha\beta}\psi_\beta^a,\\
S_{2,\alpha}(Y)
&=\sqrt N\sum_{I<J}[Y_I,Y_J]_R^a
\Gamma^{IJ}_{\alpha\beta}\psi_\beta^a.
\end{aligned}
\tag{5}
\]

The exact full shifted charge is \(Q_\alpha^{\rm aff}+S_{2,\alpha}\). The ordinary spinor-averaged identities give

\[
\begin{aligned}
H_{B,K}^{\Omega}-c_K
&=\frac1{16}\sum_\alpha
(Q_\alpha^{\rm aff}+S_{2,\alpha})^2,\\
H_{\rm aff}^{\Omega}
&:=\frac1{16}\sum_\alpha(Q_\alpha^{\rm aff})^2\\
&=-\frac1{2N}\Delta_\Omega^D
+\frac N2\|E_0+\mathcal L_BY\|^2+F_n(B)\succeq0,\\
\frac1{16}\sum_\alpha S_{2,\alpha}(Y)^2
&=V_4(Y)\,1,
\qquad
V_4(Y)=\frac N2\sum_{I<J}\|[Y_I,Y_J]_R\|_{\rm HS}^2.
\end{aligned}
\tag{6}
\]

All squares in (6) denote quadratic forms. The constant \(E_0\) contributes no differentiated Yukawa term; differentiating \(\mathcal L_BY\) gives exactly \(F_n(B)\). The full square in the first line retains \(F_n(B+Y)\). The averaged first-order terms vanish by the gamma traces, so no Gauss constraint is required.

For \(0<\delta<1\), the Hilbert-space inequality

\[
\|u+v\|^2\ge(1-\delta)\|u\|^2
-(\delta^{-1}-1)\|v\|^2
\tag{7}
\]

applied to the complete sixteen-charge column proves

\[
\boxed{
H_{B,K}^{\Omega}
\succeq(1-\delta)H_{\rm aff}^{\Omega}
+c_K-(\delta^{-1}-1)V_4.
}
\tag{8}
\]

For \(Y\in\Omega_w\), each of the 36 spatial pairs satisfies

\[
\|[Y_I,Y_J]_R\|_{\rm HS}^2
\le n\|[Y_I,Y_J]_R\|_{\rm op}^2
\le4nw^4.
\]

Thus

\[
\boxed{
V_4(Y)\le72Nn w^4,
\qquad
H_{B,K}^{\Omega}
\succeq(1-\delta)H_{\rm aff}^{\Omega}
+c_K-72(\delta^{-1}-1)Nn w^4.
}
\tag{9}
\]

Before the final scalar bound, symmetrizing the pair estimate also gives \(V_4(Y)\le8Nw^2|Y|_{\rm HS}^2\) on \(\Omega_w\). The scalar version in (9) follows from \(|Y|_{\rm HS}^2\le9nw^2\).

The coefficient \(1-\delta\) multiplies both the bosonic and fermionic parts of the affine oscillator, preserving its vacuum cancellation. No separate lower bound on \(F_n(B)\) is used.

## Actual nonlinear heat transfer

Set

\[
\tau=(1-\delta)\beta,
\qquad \ell=3\sqrt n\,w.
\tag{10}
\]

Since \(|Y|_{\rm HS}^2<9nw^2\) on \(\Omega_w\), one has \(\Omega\subset B_\ell\), the Hilbert–Schmidt ball in the same traceless real space. Min–max applied to (9), followed by Dirichlet domain monotonicity for the affine operator, gives

\[
\boxed{
\begin{aligned}
\operatorname{Tr}e^{-\beta H_{B,K}^{\Omega}}
&\le
\exp\!\left[72\beta(\delta^{-1}-1)Nn w^4-\beta c_K\right]
\operatorname{Tr}e^{-\tau H_{\rm aff}^{\Omega}}\\
&\le
\exp\!\left[72\beta(\delta^{-1}-1)Nn w^4-\beta c_K\right]
\operatorname{Tr}e^{-\tau H_{\rm aff}^{B_\ell}}.
\end{aligned}
}
\tag{11}
\]

These are trace consequences of form and eigenvalue ordering; they do not use operator monotonicity of the exponential. They apply to the actual nonlinear operator (4), with every core fermion and every ordinary gauge charge.

## Shifted-zero heat theorem

Suppose now that

\[
[B_I,B_J]_R=-K^0_{IJ},
\qquad
K_{IJ}=P_SK_{IJ}P_S,
\qquad s=\dim S.
\tag{12}
\]

Thus \(E_0=0\) and the affine operator is the full frozen harmonic operator from the frequency note. Put

\[
d=n^2-1,
\qquad
r_S=2ns-s^2-1\le2ns
\quad(s\ge1),
\tag{13}
\]

and set \(r_S=0\) for the zero source with zero chosen support. Let \(\mu_1,\ldots,\mu_d\) be all eigenvalues, including zeros, of

\[
\mathcal I_B=-\sum_{I=1}^9\operatorname{ad}_R(B_I)^2.
\tag{14}
\]

Define

\[
\begin{aligned}
A_\tau&=\frac{N\ell^2}{\tau}=\frac{9Nn w^2}{\tau},\\
k_0&=d+8\#\{a:\sqrt{\mu_a}\le\tau^{-1}\},\\
\Phi_{A_\tau}(k_0)&=\frac{k_0}{2}\log_+\frac{A_\tau}{k_0},
\qquad \log_+x=\max\{0,\log x\}.
\end{aligned}
\tag{15}
\]

Equation (29) of the frequency note, at inverse temperature \(\tau\) and radius \(\ell\), combined with (11), gives the actual nonlinear estimate

\[
\boxed{
\begin{aligned}
\log\operatorname{Tr}e^{-\beta H_{B,K}^{\Omega}}
\le{}&72\beta(\delta^{-1}-1)Nn w^4-\beta c_K\\
&+Cd+\Phi_{A_\tau}(k_0)\\
&+8\sum_{\sqrt{\mu_a}>\tau^{-1}}
\log\frac1{1-e^{-\tau\sqrt{\mu_a}}}\\
&+8\sum_{a=1}^d\log(1+e^{-\tau\sqrt{\mu_a}})\\
&+Cr_S\left[1+\log_+\frac{9Nn w^2}{\tau d}\right].
\end{aligned}
}
\tag{16}
\]

The constant \(C\) is universal. No estimate on \(\|B\|\) enters the scalar nonlinear loss. All dependence on the background frequencies remains in the displayed inertia quantities.

For a Gram source generated by \(q\) columns, the common support can be chosen with \(s\le9q\), and hence \(r_S\le18nq\). The last line of (16) is therefore a defect-size term. If \(N\) is comparable to \(n\), it is

\[
O\!\left(nq\left[1+\log_+\frac{w^2}{\tau}\right]\right),
\tag{17}
\]

with no \(n^2\log n\) from replacing a soft ball by a coordinate box. The baseline soft dimension \(k_0\) still contains all ordinary orbit-coordinate contributions, and its inertia-dependent part has not been bounded away.

In particular, \(\delta=1/2\) gives \(\tau=\beta/2\) and the explicit nonlinear scalar exponent \(72\beta Nn w^4\). For fixed \(w,\beta\) and \(N\) comparable to \(n\), that exponent is \(O(n^2)\), uniformly in the size of \(B\) and of the constant source. Allowing \(w\) to grow retains the displayed quartic width cost.

## Arbitrary affine residual

The comparison (8)–(11) is valid for every fixed \(B,K\), without the shifted-zero condition (12). To describe its affine trace, decompose

\[
E_0=E_\parallel+E_\perp,
\qquad
E_\parallel\in\operatorname{ran}\mathcal L_B,
\qquad
E_\perp\perp\operatorname{ran}\mathcal L_B.
\tag{18}
\]

Choose the minimum-norm \(Y_0\in(\ker\mathcal L_B)^\perp\) satisfying \(\mathcal L_BY_0=-E_\parallel\). Then

\[
\begin{aligned}
\|E_0+\mathcal L_BY\|^2
&=\|\mathcal L_B(Y-Y_0)\|^2+\|E_\perp\|^2,\\
H_{\rm aff}
&=-\frac1{2N}\Delta_Y
+\frac N2\|\mathcal L_B(Y-Y_0)\|^2+F_n(B)
+\frac N2\|E_\perp\|^2.
\end{aligned}
\tag{19}
\]

The homogeneous quadratic operator with \(Y_0=0\) is positive for every frozen \(B\), by the same averaged linear-supercharge identity. Thus translation leaves its nonnegative vacuum floor intact, while the orthogonal residual supplies the additional positive constant in (19).

There is no radius enlargement by \(|Y_0|\) in the soft-ball heat argument. After translation, the fluctuation ball has radius \(\ell\) and a translated center. It is contained in the product of its translated soft-coordinate ball of the same radius and the unrestricted hard-coordinate space. The ground-removed soft Mehler diagonal bound is uniform in the center, and the hard full-space oscillator trace is invariant under translation. The heat estimate consequently retains the additional factor

\[
\exp\!\left[-\frac{\tau N}{2}\|E_\perp\|^2\right]
\tag{20}
\]

whenever the relevant frequency bound is available.

The low-rank frequency count, however, concerns the actual commutators \([B_I,B_J]_R\). For example, if these equal the negatives of the tracefree parts of some raw source \(J\) with common support \(S\), the frequency theorem applies with that \(S\), for arbitrary \(K\), and (16) has the extra term \(-\tau N\|E_\perp\|^2/2\). Low rank of \(K\) alone does not imply this hypothesis when \(E_0\ne0\). Translation changes neither \(\mathcal L_B\), the inertia, nor the curvature ranks.

The orthogonal residual alone does not measure the size of the curvature. For example, when \(K=0\), one has \(E_0=[B,B]_R=\mathcal L_BB/2\), so \(E_\perp=0\) for every \(B\). The translated-ball upper bound deliberately does not exploit the displacement of the oscillator center from the original tube.

## Remaining assembly

Equation (16) is an estimate for an actual nonlinear local operator, rather than only a frozen oscillator. The operator-width condition controls its complete quadratic supercharge remainder and preserves the original fermions throughout. A global centered-domain comparison still requires a covering and localization argument, control of the retained inertia quantities, and treatment of any moving gauge slice or dynamic incident columns. None of those steps follows from this fixed-tube theorem alone.

In particular, if background coordinates are retained as dynamical variables, their derivatives and the cross terms generated by the affine charges must remain in the affine square. The frozen formula containing only \(F_n(B)\) is not a replacement for that larger operator.
