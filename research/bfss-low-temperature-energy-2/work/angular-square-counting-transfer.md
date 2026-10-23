# Angular square counting transfer

The exact physical angular Hamiltonian has a same-temperature heat-trace lower comparison with its positive angular supercharge square, together with an upper comparison whose temperature change is only a relative \(N^{-2}\). Their counting functions also bound one another after explicit energy shifts. At energies \(N^2e\), these shifts are bounded independently of rank and vanish as the normalized radius tends to infinity. Thus an ordinary angular counting or heat estimate for the positive square transfers to the full angular Hamiltonian, with the original gauge constraint and fermion interaction retained. No Cartan-sized counting estimate is established here.

The [entry](../ENTRY.md) was read in full, and the style-markdown skill was applied. The inputs are the physical polar identities in [polar supercharge form](polar-supercharge-form.md) and the fixed angular Hilbert space in [angular heat trace reduction](angular-heat-trace-reduction.md). Those inputs are used within their recorded scope, without rechecking their proofs. The new deductions below have not undergone independent review.

## Operator and domain

Write

\[
d=N^2-1,\qquad n=9d,\qquad
y=\frac{|X|}{\sqrt{2N}},\qquad
\eta_N=\frac1{2N},\qquad
\kappa_n=\frac{(n-1)(n-3)}4.
\tag{1}
\]

The exact radial half-density decomposition uses

\[
\mathcal H_{\mathrm{ang},N}
=\left[L^2(S^{n-1})\otimes\mathcal F_N\right]^{SU(N)},
\qquad
H_0=-\eta_N^2\partial_y^2+B_N(y),
\tag{2}
\]

where

\[
B_N(y)=K_N(y)+V_y+\mathcal F_y,
\qquad
K_N(y)=\frac{-\Delta_{S^{n-1}}+\kappa_n}{4N^2y^2}.
\tag{3}
\]

Here \(V_y=y^4V_0\ge0\) and \(\mathcal F_y=y\mathcal F_0\) are the full original quartic and Yukawa multiplication operators at \(X=\sqrt{2N}\,y\omega\). Their coefficients may depend on \(N\); no normal quadratic approximation is made.

For each of the sixteen physical supercharges, write

\[
Q_\alpha=\eta_NU_\alpha p_y+A_\alpha(y),
\qquad U_\alpha^*=U_\alpha,
\qquad U_\alpha^2=1,
\qquad\{U_\alpha,A_\alpha\}=0.
\tag{4}
\]

The multiplication unitary \(U_\alpha\) is independent of \(y\) and preserves the physical angular Hilbert space. Set

\[
M_\alpha(y)=A_\alpha(y)^2,
\qquad
M_N(y)=\frac1{16}\sum_{\alpha=1}^{16}M_\alpha(y).
\tag{5}
\]

At each fixed \(y>0\), the angular first-order operators have smooth coefficients on the compact sphere and elliptic principal symbol. Their self-adjoint closures have domain \(H^1\), restricted to the invariant subspace. The nonnegative square forms in (5), their average, and the semibounded form of \(B_N(y)\) have the same \(H^1\) form domain. They have compact resolvent and finite heat traces at every positive inverse temperature. Multiplication by \(U_\alpha\) preserves these domains. All identities below first hold on smooth invariant angular spinors and extend to these forms; no radial momentum domain or limit at \(y=0\) is needed.

## Exact reflected average

The physical identity \(Q_\alpha^2=H_0\) and (4) give

\[
B_N(y)=A_\alpha(y)^2-i\eta_NU_\alpha A_\alpha'(y),
\qquad
U_\alpha B_N(y)U_\alpha
=A_\alpha(y)^2+i\eta_NU_\alpha A_\alpha'(y).
\tag{6}
\]

Consequently,

\[
\boxed{
M_\alpha(y)=\frac{B_N(y)+U_\alpha B_N(y)U_\alpha}{2},
\qquad
M_N(y)=\frac12B_N(y)
+\frac1{32}\sum_{\alpha=1}^{16}U_\alpha B_N(y)U_\alpha.
}
\tag{7}
\]

Equivalently, the self-adjoint angular operator \(S_\alpha=iU_\alpha A_\alpha\) satisfies

\[
B_N=S_\alpha^2-\eta_NS_\alpha',
\qquad
U_\alpha B_NU_\alpha=S_\alpha^2+\eta_NS_\alpha'.
\tag{8}
\]

The degree \(-1\) and degree two homogeneities of the kinetic and potential parts give \(S_\alpha(y)=D_\alpha/y+y^2E_\alpha\), hence \(S_\alpha''=2S_\alpha/y^2\). These are identities for the full physical angular operator.

For any of these angular operators let \(Z_A(\beta,y)=\operatorname{Tr}_{\mathrm{ang}}e^{-\beta A(y)}\). Convexity of \(A\mapsto\log\operatorname{Tr}e^{-\beta A}\), together with unitary invariance and (7), proves the exact comparison

\[
\boxed{
Z_{M_\alpha}(\beta,y)\le Z_{B_N}(\beta,y),
\qquad
Z_{M_N}(\beta,y)\le Z_{B_N}(\beta,y).
}
\tag{9}
\]

The Gibbs variational formula proves this convexity directly for the finite angular heat traces and their common forms. No operator monotonicity of the exponential is asserted.

There is also an exact relative-entropy interpretation for an individual supercharge. Fix \(\alpha\), suppress \(y\), and define

\[
R_\alpha=M_\alpha-B_N
=\frac{U_\alpha B_NU_\alpha-B_N}{2},
\qquad
\rho_A=Z_A^{-1}e^{-\beta A}.
\tag{10}
\]

Since \(U_\alpha M_\alpha U_\alpha=M_\alpha\) and \(U_\alpha R_\alpha U_\alpha=-R_\alpha\), one has \(\langle R_\alpha\rangle_{\rho_{M_\alpha}}=0\). Therefore

\[
\boxed{
\log\frac{Z_{B_N}}{Z_{M_\alpha}}
=D_{\mathrm{rel}}(\rho_{M_\alpha}\Vert\rho_{B_N}),
\qquad
D_{\mathrm{rel}}(\rho_{B_N}\Vert\rho_{M_\alpha})
=\beta\langle R_\alpha\rangle_{\rho_{B_N}}
-\log\frac{Z_{B_N}}{Z_{M_\alpha}}.
}
\tag{11}
\]

In particular,

\[
0\le\log\frac{Z_{B_N}}{Z_{M_\alpha}}
\le\beta\langle R_\alpha\rangle_{\rho_{B_N}}
=\frac12D_{\mathrm{rel}}
(\rho_{B_N}\Vert U_\alpha\rho_{B_N}U_\alpha).
\tag{12}
\]

The first-order insertion has finite Gibbs expectation by the form estimates below. The individual relative-entropy identity is not asserted with \(M_N\) in place of \(M_\alpha\): the averaged square need not commute with every \(U_\alpha\).

## Quantitative form difference

The following bound holds with \(M=M_N\), and also with any individual \(M=M_\alpha\). For every normalized vector in the common angular form domain,

\[
\boxed{
\left|\langle B_N-M\rangle\right|
\le\gamma_N(y)\sqrt{\langle M\rangle}+\delta_N(y),
}
\tag{13}
\]

where

\[
\gamma_N(y)=\frac2{Ny},
\qquad
\delta_N(y)=
3\sqrt2\left(\frac d{N^2}\right)^{1/4}y^{-1/2}
+\frac3{2N^2y^2}.
\tag{14}
\]

To retain the constants, temporarily use \(r=\sqrt{2N}\,y\), \(c=(2N)^{-1/2}\), and \(f_N=\sqrt{32Nd}\). Let \(m=\langle M\rangle\) and \(v=\langle V\rangle\). The second polar square and the full Yukawa bound imply

\[
v\le m+f_Nr+\frac{2c}{r}\sqrt v,
\qquad
\sqrt v\le\sqrt m+\sqrt{f_Nr}+\frac{2c}{r}.
\tag{15}
\]

The first polar square then gives

\[
\begin{aligned}
\left|\langle B_N-M\rangle\right|
&\le\frac cr\sqrt m+\frac{3c}{r}\sqrt v\\
&\le\frac{4c}{r}\sqrt m
+\frac{3c\sqrt{f_N}}{\sqrt r}
+\frac{6c^2}{r^2}.
\end{aligned}
\tag{16}
\]

Substitution of \(r=\sqrt{2N}\,y\) gives (13)–(14). For the average over \(\alpha\), Cauchy–Schwarz bounds the averaged linear terms by the square root of the averaged square. For an individual \(\alpha\), the same argument uses the physical unaveraged square and \(L_\alpha^2=V\). Thus no independence of spinor channels is assumed.

## Counting transfer

Let

\[
\mathcal N_A(E;y)
=\operatorname{Tr}_{\mathrm{ang}}
\mathbf1_{(-\infty,E]}(A(y)).
\tag{17}
\]

Fix \(y>0\), write \(\gamma=\gamma_N(y)\), \(\delta=\delta_N(y)\), and take \(E\ge0\). Min–max and (13) give

\[
\boxed{
\begin{aligned}
\mathcal N_M(E;y)
&\le\mathcal N_{B_N}(E+\gamma\sqrt E+\delta;y),\\
\mathcal N_{B_N}(E;y)
&\le\mathcal N_M\!\left(
\left[\frac\gamma2+
\sqrt{E+\delta+\frac{\gamma^2}{4}}\right]^2;y\right).
\end{aligned}}
\tag{18}
\]

For the first inequality, every normalized vector in the \(M\le E\) spectral subspace has \(\langle B_N\rangle\le E+\gamma\sqrt E+\delta\). For the second, every normalized vector in the \(B_N\le E\) spectral subspace obeys

\[
\langle M\rangle-\gamma\sqrt{\langle M\rangle}-\delta\le E.
\]

Solving this scalar quadratic bounds \(\langle M\rangle\) by the threshold in the second line of (18), after which min–max applies again. This proof does not require \(B_N\ge0\).

At \(E=N^2e\), the first energy shift is exactly

\[
\gamma\sqrt E+\delta
=\frac{2\sqrt e}{y}+\delta_N(y).
\tag{19}
\]

The second threshold exceeds \(E\) by

\[
\delta_N(y)+\frac2{N^2y^2}
+\frac2y\sqrt{
e+\frac{\delta_N(y)}{N^2}+\frac1{N^4y^2}}.
\tag{20}
\]

For bounded \(e\ge0\) and \(y\ge1\), both shifts are bounded independently of \(N\ge2\), and both tend to zero uniformly in rank as \(y\to\infty\). They are therefore subextensive energy displacements at the \(N^2e\) scale. Equations (18) do not identify counts at exactly the same energy threshold; multiplicities and spectral jumps are retained by the shifted inequalities.

## Heat sandwich

For \(0<\varepsilon<1\), Young's inequality in (13) yields the form comparison

\[
B_N(y)\succeq
(1-\varepsilon)M(y)
-\left[\delta_N(y)+\frac{\gamma_N(y)^2}{4\varepsilon}\right].
\tag{21}
\]

Together with (9), min–max gives

\[
\boxed{
Z_M(\beta,y)
\le Z_{B_N}(\beta,y)
\le
\exp\left\{\beta\left[
\delta_N(y)+\frac{\gamma_N(y)^2}{4\varepsilon}\right]\right\}
Z_M((1-\varepsilon)\beta,y).
}
\tag{22}
\]

The rank-dependent choice \(\varepsilon=N^{-2}\) is admissible for every \(N\ge2\) and gives the particularly simple exact bounds

\[
\boxed{
\begin{aligned}
B_N(y)&\succeq(1-N^{-2})M(y)
-\delta_N(y)-y^{-2},\\
Z_M(\beta,y)&\le Z_{B_N}(\beta,y)
\le e^{\beta[\delta_N(y)+y^{-2}]}
Z_M((1-N^{-2})\beta,y).
\end{aligned}}
\tag{23}
\]

These hold for the averaged square \(M_N\) and for every individual square \(M_\alpha\). At \(y\ge1\), the scalar exponential factor is bounded uniformly in rank and on a compact positive temperature interval; it tends to one as \(y\to\infty\). The shift of inverse temperature is retained explicitly.

In particular, suppose an ordinary heat estimate for one of these positive squares is proved in the form

\[
Z_M(b,y)\le e^{C_{I'}N^2}(1+y)^{q_N},
\qquad q_N\le C_{I'}N,
\qquad y\ge1,
\tag{24}
\]

uniformly for \(b\in I'=[3\beta_{\min}/4,\beta_{\max}]\), where \(I=[\beta_{\min},\beta_{\max}]\subset(0,\infty)\). Then (23) proves a bound of the same form for \(Z_{B_N}(\beta,y)\), uniformly for \(\beta\in I\). Conversely, a bound for \(Z_{B_N}\) immediately bounds \(Z_M\) at the same temperature by (9). The trace called \(\Theta_N(\beta,y)\) in [angular heat trace reduction](angular-heat-trace-reduction.md#sliced-heat-trace) is \(Z_{M_N}(\beta/5,y)\); its fixed factor is handled by the corresponding rescaling of the compact temperature interval.

The unresolved step is the ordinary count in (24), including all commuting strata and their charged or noncommuting internal blocks. The reflected average and the counting transfer preserve those states. They provide a quantitative reduction to the positive angular square, without discarding interaction terms or replacing the physical angular Gibbs trace by a normal oscillator trace.
