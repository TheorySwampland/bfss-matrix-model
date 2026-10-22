# Radial fermion covariance in the actual Gibbs state

This continuation gives an unconditional estimate of the **actual conditional fermion covariance**, averaged over the expanding exterior. It uses gauge-invariant normalized Majorana fields and the ordinary thermal KMS identity. It does not assume that the conditional fermion state is Gaussian or that its relative entropy decays.

The estimate controls every covariance row originating in the sixteen radial fermion directions selected by \(C_\alpha\), including its correlations with arbitrary other fermion directions. Those are precisely the rows entering the complete cubic current. The remaining obstacle is the current's unbounded \(\sqrt{WV}\) weight. A separate thermal spectral-gap lemma states the additional gain available from a genuinely fast intermediate operator; a large eigenvalue of the pointwise Yukawa matrix does not by itself prove that hypothesis.

The [entry](../ENTRY.md) was reread in full, along with the [Yukawa current note](yukawa-curvature-current.md) and [exterior-current reduction](exterior-supercharge-current.md). The AI forum is closed and no partner unit was used. No unchanged proof was re-audited.

## Canonical radial fermion

Let \(r=|X|\), \(n=9(N^2-1)\), and \(w=W/N^2=r^2/(2N)\). Fix a spinor index \(\alpha\), and write

\[
\chi_A=\Gamma^i_{\alpha\beta}\psi_\beta^a,
\qquad A=(i,a).
\]

The gamma identities give \(\{\chi_A,\chi_B\}=\delta_{AB}\). Thus \(\gamma_A=\sqrt2\chi_A\) are a Clifford family with \(\{\gamma_A,\gamma_B\}=2\delta_{AB}\). Away from the origin define

\[
U_\alpha(X)=\frac{C_\alpha}{\sqrt W}
=\sum_A\gamma_A\frac{x_A}{r}.
\tag{1}
\]

These are Hermitian, gauge-invariant multiplication operators satisfying

\[
U_\alpha^2=1,\qquad
\{U_\alpha,U_\gamma\}=2\delta_{\alpha\gamma}.
\tag{2}
\]

Gauge invariance is important: these operators preserve the physical singlet Hilbert space, so the ordinary thermal KMS identity applies without introducing a charged intermediate trace.

Use the normalized coefficient vectors

\[
r_\alpha(X)=\frac{c_\alpha(X)}{\sqrt{2W}},
\qquad
U_\alpha=\sqrt2\,r_\alpha^{\mathsf T}\psi.
\tag{3}
\]

The sixteen \(r_\alpha\) form an orthonormal real frame. All formulas below are cut off before reaching \(X=0\).

Choose a smooth scalar \(\chi:[0,\infty)\to[0,1]\) with \(\chi=0\) on \([0,1]\) and \(\chi=1\) on \([2,\infty)\). For \(R>0\), put

\[
f_R(X)=\chi(w/R^2),
\qquad
A_{\alpha,R}=f_RU_\alpha.
\tag{4}
\]

This is a globally smooth bounded physical operator, with support in \(w>R^2\).

## Commutator estimate

Let \(H_s=T+V+F+sW\), with \(s=m^2>0\), and let \(\rho\) be its actual singlet Gibbs density. Write

\[
\tau=\frac{\langle T\rangle_\rho}{N^2},
\qquad
v=\frac{\langle V\rangle_\rho}{N^2}.
\]

There is a constant \(C_\chi\), independent of \(N,s,R,\beta\), such that

\[
\boxed{
\left\langle[H_s,A_{\alpha,R}]^\dagger
[H_s,A_{\alpha,R}]\right\rangle_\rho
\le C_\chi\left[
\frac{\tau+v}{R^2}+\frac1{R^4}\right].
}
\tag{5}
\]

The same form estimate holds for any state having the indicated finite kinetic and quartic expectations.

The scalar potentials commute with \(A_{\alpha,R}\). The exact Yukawa commutator has the sign fixed by
\([H_s,C_\alpha]=-iK_\alpha+2iL_\alpha\):

\[
[F,U_\alpha]=\frac{2iL_\alpha}{\sqrt W},
\qquad
[F,U_\alpha]^\dagger[F,U_\alpha]
=\frac{4V}{W}\,1.
\tag{6}
\]

Consequently,

\[
\left\langle[F,A_{\alpha,R}]^\dagger
[F,A_{\alpha,R}]\right\rangle
=4\left\langle\frac{f_R^2V}{W}\right\rangle
\le\frac{4v}{R^2}.
\tag{7}
\]

This estimate uses the actual fermionic operator, not an absolute norm of the entire Yukawa Hamiltonian.

For the kinetic part, set \(r_0=\sqrt{2N}\,R\), write \(f=f_R(r)\), and let
\(\mathscr D_\alpha=\sum_A\gamma_AP_A\). Since the Clifford coefficients are constant,

\[
\|\mathscr D_\alpha\Phi\|=\|P\Phi\|
\tag{8}
\]

on its \(H^1\) domain. Direct radial differentiation gives

\[
\begin{aligned}
\sum_A(\partial_A(fU_\alpha))P_A
&=\frac f r\mathscr D_\alpha
+\left(f'-\frac f r\right)U_\alpha P_{\rm rad},\\
\Delta(fU_\alpha)
&=\left[
f''+\frac{n-1}{r}f'
-\frac{n-1}{r^2}f
\right]U_\alpha,
\end{aligned}
\tag{9}
\]

where \(P_{\rm rad}=\sum_A(x_A/r)P_A\). The scalar coefficients satisfy

\[
\left|\frac f r\right|\le r_0^{-1},
\quad
\left|\nabla\frac f r\right|\le C_\chi r_0^{-2},
\quad
\left|f'-\frac f r\right|\le C_\chi r_0^{-1},
\]

and the bracket in the second line of (9) is bounded by \(C_\chi n/r_0^2\).

The Clifford contraction must be estimated before taking component norms; bounding it by \(n\) separate derivatives would lose the rank scaling. If \(g=f/r\), (8) and the Leibniz rule imply

\[
\|g\mathscr D_\alpha\Phi\|
\le \|\mathscr D_\alpha(g\Phi)\|
+\|(\nabla g)\Phi\|
\le r_0^{-1}\|P\Phi\|
+2C_\chi r_0^{-2}\|\Phi\|.
\tag{10}
\]

The radial derivative has norm at most the full gradient. Substituting (9)–(10) into

\[
[T,fU_\alpha]
=-\frac iN\sum_A(\partial_A(fU_\alpha))P_A
-\frac1{2N}\Delta(fU_\alpha)
\]

therefore gives

\[
\|[T,A_{\alpha,R}]\Phi\|
\le C_\chi\left[
\frac{\|P\Phi\|}{Nr_0}
+\frac{n}{Nr_0^2}\|\Phi\|\right].
\]

After squaring, taking the Gibbs expectation, and using \(n\le9N^2\) and
\(\langle P^2\rangle=2N\langle T\rangle\), this is

\[
\langle[T,A_{\alpha,R}]^\dagger[T,A_{\alpha,R}]\rangle
\le C_\chi\left[\frac{\tau}{R^2}+\frac1{R^4}\right].
\tag{11}
\]

Equations (7) and (11) prove (5). Positive-mass Gibbs component moments ensure that the commutator applied to energy eigenvectors is square integrable. Radial cutoff approximation and the fixed-rank polynomial estimates already established in the unit justify the spectral thermal use below. The constants in (5) itself are rank uniform.

## Actual conditional covariance row

Let \(p(X)\gamma_X\) be the fermion-valued position density of the actual Gibbs state. Define its one-particle covariance by

\[
\mathsf M_X=1-2\operatorname{Tr}_{\rm F}
\bigl(\gamma_X\psi\psi^{\mathsf T}\bigr).
\tag{12}
\]

It is imaginary antisymmetric Hermitian and satisfies
\(\|\mathsf M_X\|_{\rm op}\le1\). The latter follows from positivity of both Majorana two-point matrices related by the CAR.

For every \(\alpha\),

\[
\boxed{
\mathbb E_\rho\left[
f_R^2\|\mathsf M_Xr_\alpha(X)\|\right]
\le\frac\beta2
\left\langle[H_s,A_{\alpha,R}]^\dagger
[H_s,A_{\alpha,R}]\right\rangle_\rho^{1/2}.
}
\tag{13}
\]

This is an \(L^1\) estimate of the magnitude of a conditional covariance row, not merely a signed cancellation after position integration.

To prove it, at points where
\(q_\alpha(X)=\|\mathsf M_Xr_\alpha\|>0\), choose the real unit vector

\[
g_\alpha(X)=\frac{i\mathsf M_Xr_\alpha}{q_\alpha}.
\]

Where \(q_\alpha=0\), use \(g_\alpha=r_\alpha\). This vector is measurable and gauge covariant. Consequently

\[
B_{\alpha,R}(X)
=f_R(X)\sqrt2\,g_\alpha(X)^{\mathsf T}\psi
\]

is a bounded Hermitian physical operator with \(B_{\alpha,R}^2=f_R^2\le1\). The CAR give the exact conditional identity

\[
\operatorname{Tr}_{\rm F}
\left(\gamma_X\,i[A_{\alpha,R},B_{\alpha,R}]\right)
=2f_R^2q_\alpha(X).
\tag{14}
\]

For bounded Hermitian \(A,B\) with thermally square-integrable \([H_s,A]\), the ordinary KMS identity and Duhamel Cauchy–Schwarz imply

\[
|\langle i[A,B]\rangle|
\le\beta
\langle[H_s,A]^\dagger[H_s,A]\rangle^{1/2}
\langle B^2\rangle^{1/2}.
\tag{15}
\]

Only \(A\) is differentiated. Thus no derivative estimate for the state-dependent direction \(g_\alpha(X)\) is required. Equation (15) is obtained directly from energy-eigenbasis matrix elements, so bounded measurable \(B\) is sufficient; it is also the limit of bounded smooth gauge-invariant approximants. Applying (15) to (14) proves (13).

Combining (5) and (13) yields

\[
\boxed{
\mathbb E_\rho\left[
f_R^2\|\mathsf M_Xr_\alpha\|\right]
\le C_\chi\beta\left[
\frac{\sqrt{\tau+v}}R+\frac1{R^2}\right].
}
\tag{16}
\]

The test direction ranges over the full fermion space. Hence (16) includes radial-to-internal and radial-to-fast covariances, not only the \(16\times16\) radial block.

## Exterior mass scale

For \(\beta\) in a compact positive interval \(I\), the existing actual-Gibbs virial and energy estimates give

\[
\tau+v\le C_I s^{-1/2}\ell(s)^{1/2},
\qquad \ell(s)=1+\log(1/s).
\]

Choose \(R^2=s^{-\delta}\), with \(1/2<\delta<1\). Then

\[
\boxed{
\sup_{N\ge2,\ \beta\in I}
\mathbb E_{N,\beta,s}\left[
f_R^2\|\mathsf M_Xr_\alpha\|\right]
\le
C_{I,\chi}\left[
s^{\delta/2-1/4}\ell(s)^{1/4}+s^\delta\right]
\longrightarrow0.
}
\tag{17}
\]

This is an unconditional estimate in the prescribed Gibbs state, uniform in rank. It does not normalize by the probability of the exterior and therefore does not claim a uniform pointwise estimate or convergence of the state conditioned on a possibly rare exterior event.

For the static fermion reference,
\(\mathsf M_X^0=\tanh(\beta\mathsf D_X/2)\). The exact relation
\(\mathsf D_Xc_\alpha=-2il_\alpha\) gives

\[
\|\mathsf M_X^0r_\alpha\|
\le\frac\beta2\|\mathsf D_Xr_\alpha\|
=\beta\sqrt{V/W}.
\tag{18}
\]

Its exterior average has the same upper rate as (17). Thus

\[
\mathbb E\left[
f_R^2\|(\mathsf M_X-\mathsf M_X^0)r_\alpha\|\right]
\le C_{I,\chi}
\left[s^{\delta/2-1/4}\ell(s)^{1/4}+s^\delta\right].
\tag{19}
\]

Summing over the sixteen orthonormal \(r_\alpha\) controls the Hilbert–Schmidt norm of the covariance difference with its input projected onto their span, with a fixed numerical factor. This supplies an actual covariance estimate without invoking the unproved local-entropy hypothesis in the preceding note.

## Why the current weight remains

The complete conditional cubic expectation can be written as

\[
j_L(X)
=-\frac{W}{16}
\sum_{\alpha=1}^{16}
\operatorname{Re}
\langle\mathsf D_Xr_\alpha,\mathsf M_Xr_\alpha\rangle.
\tag{20}
\]

Consequently its difference from the static reference obeys the pointwise estimate

\[
|j_L(X)-j_L^0(X)|
\le\frac{\sqrt{WV}}8
\sum_{\alpha=1}^{16}
\|(\mathsf M_X-\mathsf M_X^0)r_\alpha\|.
\tag{21}
\]

The rows in (19) are exactly the rows needed in (21). However, (19) is unweighted, whereas (21) contains \(\sqrt{WV}\). That factor is unbounded on the exterior and can correlate with the covariance error.

Even on a shell where \(w=W/N^2\) is comparable to \(R^2\), bounding \(v=V/N^2\) by a separate constant makes the \(R^{-1}\) gain in (16) cancel against \(\sqrt w\). Dividing the resulting current bound by \(s\) does not give the required integrable estimate. Thus the theorem advances the conditional-covariance question but does not close the exterior current transfer. A spectral-gap improvement, or a cancellation retaining the angular current, is still needed.

## Thermal gap gain

There is a precise operator-level gain available from a genuinely fast intermediate field. On the thermal operator Hilbert space define

\[
(A,B)_+
=\frac12\operatorname{Tr}\rho(A^\dagger B+BA^\dagger),
\qquad
\mathcal L=[H_s,\cdot].
\]

In the energy matrix-unit basis, \(\mathcal L\) is self-adjoint with eigenvalues \(E_n-E_m\). For Hermitian \(A\) and arbitrary \(B\),

\[
\langle[A,B]\rangle
=2\left(A,\tanh(\beta\mathcal L/2)B\right)_+.
\tag{22}
\]

Put
\(g_\beta(\omega)=\tanh(\beta\omega/2)/\omega\), continuously extended at zero. Moving \(\mathcal L\) across the inner product gives

\[
|\langle[A,B]\rangle|
\le2\|\mathcal LA\|_+\,
\|g_\beta(\mathcal L)B\|_+.
\tag{23}
\]

The bound \(|g_\beta|\le\beta/2\) recovers (15). If the thermal spectral support of \(B\) lies in \(|\mathcal L|\ge\Delta>0\), then instead

\[
\boxed{
|\langle[A,B]\rangle|
\le\frac2\Delta\|\mathcal LA\|_+\|B\|_+.
}
\tag{24}
\]

A quantitative approximate version is also immediate. If
\((\mathcal L-\omega)B=E\), with real \(|\omega|\ge\Delta\), splitting at \(|\mathcal L|=\Delta/2\) gives

\[
\|g_\beta(\mathcal L)B\|_+
\le\frac2\Delta\|B\|_+
+\frac\beta\Delta\|E\|_+.
\tag{25}
\]

Indeed the low-gap component of \(B\) has norm at most \(2\|E\|_+/\Delta\), while the high-gap component has \(|g_\beta|\le2/\Delta\). This yields an explicit remainder when an annihilation or creation field is only approximately an eigenoperator. Such \(B\) need not be Hermitian.

These statements use the **many-body thermal Liouvillian**, not the pointwise one-particle Yukawa matrix. A gap in \(\mathsf D_X\), or in a frozen off-diagonal oscillator, does not automatically imply (24) or (25) for the interacting, gauge-invariant field. Derivatives of its moving coefficients, interactions, and transitions involving slow states enter \(E\). Bare colored fermions do not preserve the singlet space and cannot be inserted into the physical KMS identity without a charged-sector treatment.

The desired second fast-coupling gain for a center-to-internal covariance would therefore require a controlled intermediate physical field satisfying (25), or an equivalent projected Green-function estimate. The present note supplies the actual slow-row estimate and the exact gap mechanism, but not that interacting fast-field construction.

## Clifford reflection companion

On the punctured smooth core, the same radial unitary gives a useful exact identity. Let
\(J_{K,\alpha}=i[K_\alpha,C_\alpha]\) and
\(J_{L,\alpha}=i[L_\alpha,C_\alpha]\). Direct Clifford differentiation gives

\[
U_\alpha T U_\alpha-T
=\frac{J_{K,\alpha}-1/2}{2W},
\qquad
U_\alpha F U_\alpha-F
=-\frac{J_{L,\alpha}}W.
\tag{26}
\]

For the first formula, the connection
\(-iU_\alpha\partial_AU_\alpha\) has zero divergence and squared norm sum
\((n-1)/r^2\). Its first-order contraction equals
\((J_{K,\alpha}-n/2)/r^2\), leaving the constant \(1/2\) in (26). For the second, use (6) and \(\{L_\alpha,C_\alpha\}=0\). The scalar potential and regulator commute with \(U_\alpha\), so

\[
\boxed{
U_\alpha H_sU_\alpha-H_s
=\frac{J_{K,\alpha}/2-J_{L,\alpha}-1/4}{W}.
}
\tag{27}
\]

At fixed positive mass this also has a Gibbs form interpretation. The Hardy inequality in \(n\ge27\) dimensions bounds multiplication by \(r^{-1}\) on the kinetic form domain. Since \(\sum_A|\partial_AU_\alpha|^2=(n-1)/r^2\), multiplication by \(U_\alpha\) preserves that domain. It preserves the scalar potential domain; its transformed Yukawa term is bounded by the same linear position norm as the original. Gauge equivariance preserves singlets. Thus the finite-energy Gibbs variational identity applies:

\[
D(U_\alpha\rho U_\alpha\|\rho)
=\beta\left\langle
\frac{J_{K,\alpha}/2-J_{L,\alpha}-1/4}{W}
\right\rangle
\ge0.
\tag{28}
\]

This retains a weighted combination of the angular and cubic currents. It does not give an upper bound on their sum, and no such conclusion is extracted from it. The reflection formula is supplementary; the exterior covariance theorem (17) uses only the smooth cutoff fields and needs no origin-domain argument.
