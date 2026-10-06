# Yukawa measurement work mechanism

## Result

There is a quantitative improvement for the [spectral Yukawa instrument](pinned-yukawa-instrument-task18.md): its actual Gibbs work is \(O_{m,I}(\sqrt N)\), rather than the generic \(O(N)\) cross-term bound. The proof retains the nonzero matrix connection and uses the one-particle frequency range of quadratic Clifford currents. An \(O(1)\) work bound is not established. The \(O(\sqrt N)\) estimate is already sufficient to give an \(O(N^{-3/2})\) normalized reference-divergence allowance for bounded adjacent-rank Yukawa coefficient steps, after the spectral instrument's pinning and translated-strength comparison are applied.

The complete physical space, actual Gibbs state, original fermions, and original measurement law are retained. The result concerns the new Yukawa-conditioned references, not an identification with the earlier Gram-only references. The first-order heat change and the other terms of the full rank comparison remain separate.

## Exact kinetic form

Put \(d=N^2-1\), \(T=\sum_\mu p_\mu^2/(2N)\), \(F=\sum_\mu x_\mu J_\mu\), and \(J_\mu=\partial_\mu F\), where \(\mu=(I,a)\). The actual current estimate supplied by the [independent current calculation](pinned-yukawa-current-casimir-check18.md) is
\[
K:=\sum_\mu J_\mu^2\le C_N I,
\qquad C_N=240Nd.
\tag{1}
\]
Its normalization agrees with the prescribed \(\operatorname{Tr}(t^at^b)=\delta_{ab}\) convention. No separate current-Casimir proof is duplicated here.

The normalized Kraus density and its nonselective channel are
\[
g_y=(2\pi N^2)^{-1/4}
\exp\left[-\frac{(F-y)^2}{4N^2}\right],
\qquad
\Phi(\rho)=\int_{\mathbb R}g_y\rho g_y\,dy
=\mathbb E_t U_t\rho U_t^*,
\qquad U_t=e^{itF},
\tag{2}
\]
where \(t\) is a centered real Gaussian of variance \(\nu=1/(4N^2)\). Equivalently \(\Phi=\exp[-\tau\operatorname{ad}_F^2]\), with \(\tau=\nu/2=1/(8N^2)\). Spectral functions of \(F\) are even and preserve the full-singlet space.

On the common smooth core, define the Hermitian multiplication connection
\[
A_\mu(t)=-iU_t^*\partial_\mu U_t
=\int_0^t e^{-isF}J_\mu e^{isF}\,ds,
\qquad
U_t^*p_\mu U_t=p_\mu+A_\mu(t).
\tag{3}
\]
Set \(a_\mu=\mathbb E_t A_\mu(t)\) and \(D=\mathbb E_t\sum_\mu A_\mu(t)^2\). The exact adjoint-channel kinetic identity is
\[
\Phi^*(T)-T
=\frac1{2N}\sum_\mu\{p_\mu,a_\mu\}+\frac D{2N},
\qquad
a_\mu=-i\frac{1-e^{-\tau\operatorname{ad}_F^2}}
{\operatorname{ad}_F}J_\mu.
\tag{4}
\]
The scalar quotient is continuously zero at the origin. In particular \(a_\mu=-i\tau[F,J_\mu]+\cdots\); it is generally nonzero. The finite-\(\tau\) anticommutator in (4) must be retained. Neither completeness of the Kraus family nor Gibbs stationarity sets it to zero.

At each configuration the current column \(v\mapsto(J_\mu v)_\mu\) has norm at most \(\sqrt{C_N}\). Its common unitary conjugates have the same bound. Thus
\[
\sum_\mu A_\mu(t)^2\le t^2C_N I,
\qquad
0\le\frac{\langle D\rangle_\rho}{2N}
\le\frac{C_N}{8N^3}=\frac{30d}{N^2}.
\tag{5}
\]
This is the positive kinetic term. The channel fixes \(V,M,F\), so its total actual work is the expectation of (4).

## Quadratic current frequency bound

At fixed configuration write
\[
F=\frac i2\psi^TM(X)\psi,
\qquad h(X)=iM(X),
\qquad \omega_X=2\|h(X)\|_{\rm op}.
\tag{6}
\]
Here \(M\) is the real skew one-particle Yukawa matrix. Its canonical skew blocks give
\(F=\sum_r\varepsilon_r(n_r-\tfrac12)\), with \(|\varepsilon_r|\le\|h\|_{\rm op}\). Every \(J_\mu\) is quadratic in the same Clifford generators. Its conjugation by \(e^{isF}\) therefore has only frequencies \(0\) and \(\pm\varepsilon_r\pm\varepsilon_s\), all bounded in absolute value by \(\omega_X\). This uses the one-particle norm, not the much larger many-body norm of \(F\).

For clarity, the required operator-column derivative bound has an elementary proof. If \(R(s)\) is any finite operator-valued exponential sum with frequencies in \([-\omega,\omega]\), then
\[
R'(s)=\frac{4\omega}{\pi^2}
\sum_{k\in\mathbb Z}\frac{(-1)^k}{(2k+1)^2}
R\left(s+\frac{(2k+1)\pi}{2\omega}\right).
\tag{7}
\]
The sum converges absolutely in operator norm. For each frequency this is the Fourier series of \(\arcsin(\sin z)=z\) on \(|z|\le\pi/2\). Since \(\sum_{k\in\mathbb Z}(2k+1)^{-2}=\pi^2/4\), it follows that
\(\sup_s\|R'(s)\|\le\omega\sup_s\|R(s)\|\).

Apply this to the complete column
\(R_X(s):v\mapsto(e^{-isF}J_\mu e^{isF}v)_\mu\).
Its norm is at most \(\sqrt{C_N}\) for every real \(s\). Therefore
\[
\sum_\mu[F,J_\mu]^*[F,J_\mu]
\le4C_N\|h(X)\|_{\rm op}^2I.
\tag{8}
\]
There is no factor from the number of currents: (7) was applied directly in the norm of the whole column. If \(h(X)=0\), the assertion follows directly without using (7) at zero bandwidth.

Gaussian symmetry cancels the linear term \(tJ\) in the mean connection. Integrating the derivative bound in (8) gives
\[
\left\|\frac{A(t)+A(-t)}2\right\|_{\rm column}
\le t^2\|h(X)\|_{\rm op}\sqrt{C_N},
\qquad
\sum_\mu a_\mu^2
\le\nu^2C_N\|h(X)\|_{\rm op}^2I
=\frac{15d}{N^3}\|h(X)\|_{\rm op}^2I.
\tag{9}
\]
This is the improvement over applying Cauchy–Schwarz before using Gaussian symmetry.

## Actual work bound

Thermal Cauchy–Schwarz in the kinetic form and (9) imply
\[
\left|\frac1{2N}\sum_\mu
\langle\{p_\mu,a_\mu\}\rangle_\rho\right|
\le\frac1N
\sqrt{\langle\textstyle\sum p_\mu^2\rangle_\rho
\langle\textstyle\sum a_\mu^2\rangle_\rho}
\le\frac{\sqrt{30d\langle T\rangle_\rho
\langle\|h(X)\|_{\rm op}^2\rangle_\rho}}{N^2}.
\tag{10}
\]
All expectations here are in the original actual Gibbs state. Because \(U_t\) is a physical unitary and fixes the multiplication part of \(H\), Gibbs passivity gives nonnegative work. Combining it with (5), (10) yields the concrete theorem
\[
\boxed{
0\le e_F:=\operatorname{Tr}H\Phi(\rho)-\operatorname{Tr}H\rho
\le\frac{30d}{N^2}
+\frac{\sqrt{30d\langle T\rangle_\rho
\langle\|h(X)\|_{\rm op}^2\rangle_\rho}}{N^2}.
}
\tag{11}
\]

The one-particle adjoint action satisfies
\[
\|h(X)\|_{\rm op}
\le2\sum_{I=1}^9\|X_I\|_{\rm op}
\le6\sqrt{\sum_I\|X_I\|_{\rm op}^2}
\le6R.
\tag{12}
\]
The completed actual bounds \(\langle T\rangle_\rho=O_{m,I}(N^2)\) and \(\langle R^2\rangle_\rho=O_{m,I}(N)\) now imply
\[
\boxed{e_F=O_{m,I}(\sqrt N).}
\tag{13}
\]
Every term is a finite form expectation: (5) makes each \(U_t\) preserve the kinetic form domain, it commutes with the original multiplication potentials, and the Gaussian \(t^2\) moment controls the average. This also justifies passivity before the final estimate is taken.

A concrete sufficient condition for improving (13) to \(O(1)\) is
\(\sup_N\langle\|h(X)\|_{\rm op}^2\rangle_\rho<\infty\),
or the stronger \(\sup_N\langle\sum_I\|X_I\|_{\rm op}^2\rangle_\rho<\infty\).
The existing radius estimate alone does not establish either condition. No sign for the cross term in (10) is assumed.

## Spectral pin consequence

Take the integrated bins \(B_j=N[j-\tfrac12,j+\tfrac12)\), define
\(p_j\rho_j=\int_{B_j}g_y\rho g_y\,dy\), and retain all bins. Their centers are \(Nj\) in the raw Yukawa variable. The scalar spectral measure of \(F\) gives
\[
\sum_jp_j\left\langle\frac{(F-Nj)^2}{N^2}\right\rangle_j
\le\frac52.
\tag{14}
\]
Indeed the Gaussian noise has variance \(N^2\), and its distance to the bin center is at most \(N/2\); apply the squared triangle bound. The channel preserves \(F^2\), every scalar multiplication moment, and the full physical support. Equation (11) supplies its only new mean energy cost.

The actual bound \(F^2\le32NdR^2\) gives a rank-uniform second moment of \(F/N^2\). Therefore the complete bin law has finite second moment and \(H_J=O_{m,I}(1+\log N)\). Finite mean kinetic energy follows from (5), (10); all separate positive potential moments remain finite in mean. Each positive-weight branch has finite energy. Oscillator Gibbs bounds then give finite full and fixed-cut entropies, with finite required averages. The forgotten state has finite entropy and is a random-unitary image, so its entropy gain is nonnegative. Thus the same finite recorded identity used in the completed scalar construction is valid for this matrix spectral instrument.

For the genuine physical pin
\[
W_j^F=\frac{(F-Nj)^2}{N^2},\qquad
H_{j,\kappa}^F=H+\kappa W_j^F,
\qquad
\Gamma_{j,\kappa}^F=\frac{e^{-\beta H_{j,\kappa}^F}}{Z_{j,\kappa}^F},
\tag{15}
\]
the positive closed form is on the original physical space. Its heat trace is finite and nonzero by min–max. Spectral calculus gives
\[
\sum_j e^{-\beta\kappa W_j^F}
\le\left(1+\sqrt{\frac\pi{\beta\kappa}}\right)I.
\tag{16}
\]
The physical Golden–Thompson estimate consequently bounds the complete heat-trace sum by this constant times \(Z_N^s\). The pin energies in the actual branches have finite average by (14). The common lower energy bound and Gibbs variation prove absolute summability of the branch heat logarithms before the countable recorded identity is used.

Writing \(r_j^\kappa=Z_{j,\kappa}^F/\sum_kZ_{k,\kappa}^F\), that identity gives
\[
\boxed{
D(p\Vert r^\kappa)
+\sum_jp_jD(\rho_j\Vert\Gamma_{j,\kappa}^F)
\le\log\left(1+\sqrt{\frac\pi{\beta\kappa}}\right)
+\beta e_F+\frac52\beta\kappa
=O_{m,I,\kappa}(\sqrt N).
}
\tag{17}
\]
The law \(p\) is the actual Yukawa measurement law and remains fixed in subsequent reference changes. It is not a thermal label law.

## Finite coefficient step

For the same fixed actual law, vary only a coefficient \(s\) multiplying \(F\) in the reference Hamiltonian:
\[
H_{j,\kappa}^F(s)=H+sF+\frac\kappa{N^2}(F-Nj)^2.
\]
Completing the square gives
\[
H_{j,\kappa}^F(s)
=H+\frac\kappa{N^2}
\left(F-Nj+\frac{sN^2}{2\kappa}\right)^2
+sNj-\frac{s^2N^2}{4\kappa}.
\tag{18}
\]
The last two terms are scalar within the bin and do not alter its normalized Gibbs state. For \(|s|\le b/N\), the shifted centers differ from the original ones by a bounded number of bin widths. The actual average of the shifted \(W_j^F\) is bounded by
\[
q_b:=\left(\sqrt{\frac52}+\frac b{2\kappa}\right)^2.
\tag{19}
\]
The lattice heat bound (16) is uniform under the common center translation. Applying (17) with this shifted center family, and then comparing strengths \(\kappa/2\) and \(\kappa\) at those fixed shifted centers, gives
\[
\sum_jp_j\left\langle
\frac\kappa{N^2}
\left(F-Nj+\frac{sN^2}{2\kappa}\right)^2
\right\rangle_{\Gamma_{j,\kappa}^F(s)}
\le P_b,
\qquad
P_b:=\frac2\beta\log\left(1+\sqrt{\frac{2\pi}{\beta\kappa}}\right)
+2e_F+2\kappa q_b
=O_{m,I,\kappa,b}(\sqrt N).
\tag{20}
\]
The auxiliary reference label law in this step is the heat law of the positive shifted pins; it need not equal the heat law before the binwise scalar in (18) is removed. No label law is identified with another, and all expectations in (19)–(20) retain the original \(p_j\).

The within-reference centered Kubo–Mori covariance is no larger than the ordinary variance, which is bounded by the squared deviation from the shifted center. Consequently
\[
\sup_{|s|\le b/N}\sum_jp_j
\operatorname{Cov}_{\rm KM,\Gamma_{j,\kappa}^F(s)}(F,F)
\le\frac{P_b}{\kappa}N^2
=O_{m,I,\kappa,b}(N^{5/2}).
\tag{21}
\]
The common form and fixed-rank Duhamel justification use \(F^2\le32NdR^2\), the positive mass, and a heat trace at smaller inverse temperature. Integrating the nonnegative log-partition Hessian, with Tonelli for the countable average, gives for \(s_0,s_1\in[-b/N,b/N]\)
\[
\boxed{
\sum_jp_j
D\bigl(\Gamma_{j,\kappa}^F(s_0)
\Vert\Gamma_{j,\kappa}^F(s_1)\bigr)
\le\frac{\beta^2P_b}{2\kappa}N^2(s_1-s_0)^2.
}
\tag{22}
\]
For a bounded adjacent rank decrement, the exact Yukawa coefficient change is \(O(1/N)\). Its allowance in (22) is \(O(\sqrt N)\), and division by the adjacent corner dimension gives \(O(N^{-3/2})\), a summable sequence. This is a statement about the second-order reference divergence, not the separate first-order heat difference or the full rank comparison.

## Complete kinetic check

The complete [18-equation kinetic derivation](pinned-yukawa-kinetic18.md) was subsequently read and independently checked. All displayed equations and the instrument-finiteness and finite-step paragraphs pass. Its convolution proof uses a deliberately larger constant than (7), with the same rank scaling. The trapezoidal Fourier transform of \(k(s)=(\cos s-\cos2s)/(\pi s^2)\) is correct. Its inner and outer derivative integrals give \(\|k'\|_1\le37/(3\pi)<4\). Together with \(\|\operatorname{ad}_X\|\le\sqrt2\|X\|_{\mathrm F}\), this verifies its successive constants \(1152\), \(276480\), \(4320\), and \(8640\). Its completely positive map estimate correctly preserves the scalar \(R^2\) bound rather than replacing an arbitrary dephased expectation by the original one.

The kinetic derivation's sharper translated pin constant also passes. The mean Gaussian noise is zero and the rounding error is at most \(N/2\), so
\(\left|\sum_jp_j(\langle F\rangle_j/N^2-j/N)\right|\le1/(2N)\).
Expanding the translated square before averaging therefore gives \(5/2+b/(2\kappa)+b^2/(4\kappa^2)\), improving the sufficient bound (19). Both versions retain the same actual law and the binwise scalar from completing the square.

For completeness, countable differentiation has a direct dominator. On a slightly larger band \(|s|\le b'/N\), let \(E_j=\langle H\rangle_j\) and \(v_j=\langle W_j^F\rangle_j\). Inverse-temperature convexity, the original-branch trial state, and the positive-pin upper trace bound give
\[
\kappa\langle W_j^F(s)\rangle_{\Gamma_j(s)}
\le M_j:=\frac2\beta[\log Z(\beta/2)]_+
+2E_j+4\kappa v_j+\frac{(b')^2}{\kappa},
\qquad \sum_jp_jM_j<\infty.
\]
The shifted center is \(Nj-sN^2/(2\kappa)\). Bounding \(F^2\) by twice its squared deviation from that center plus twice the center square supplies a common summable dominator for the first and second source derivatives. The actual label second moment handles the latter scalar. This verifies the kinetic derivation's countable differentiation and both orientations of its fixed-label record divergence. It also supplies the full countable justification for (22) above.

## Verification boundary

The exact connection and one-particle frequency argument were derived independently, including the operator-column interpolation formula and its constants. An additional independent check of those steps passed. The separate current proof was read in full and agrees with (1). The spectral instrument and finite-step consequences above pass the complete comparison with the independent kinetic derivation. Further order-one or toy-model searches were stopped as requested; none is needed for the proved summable bound.

No frozen source, canonical document, or commit was changed. A universal favorable sign of the Gibbs cross term, or an \(O(1)\) actual spectral norm bound, has not been established here.
