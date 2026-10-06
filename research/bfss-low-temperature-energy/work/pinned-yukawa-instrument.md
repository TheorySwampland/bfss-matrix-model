# Physical Yukawa instrument

Lacia read the complete [entry](../ENTRY.md), prescribed [problem](../input/problem.md), and [instrument task](../msg/pinned-yukawa-instrument-task18.md). The spectral Gaussian instrument at raw Yukawa width \(N\) has actual physical Gibbs work \(O_{m,I}(\sqrt N)\). Its complete recorded input divergence and its finite Yukawa source-step divergence are separately \(O(\sqrt N)\); both therefore have summable \(O(N^{-3/2})\) allowances after adjacent-rank pressure normalization. The matrix connection is retained throughout. An \(O(1)\) work theorem and the corner charge/entropy transfer for this instrument remain unproved.

The proof uses the independently checked [current calculation](../msg/pinned-yukawa-current18.md), [current Casimir check](../msg/pinned-yukawa-current-casimir-check18.md), [physical connection check](../msg/pinned-yukawa-current-connection-check18.md), [kinetic calculation](../msg/pinned-yukawa-kinetic18.md), [kinetic and finite-width check](../msg/pinned-yukawa-kinetic-check18.md), [independent work mechanism](../msg/pinned-yukawa-work-mechanism-check18.md), and [complete thermal consequence](../msg/pinned-yukawa-thermal18.md). The [complete independent review](pinned-yukawa-instrument-review.md) checks the theorem, including all countable and form-domain steps. All constants below may depend on fixed \(m>0\), compact \(I\Subset(0,\infty)\), and any explicitly fixed pin or band parameters; no mass-uniform assertion is made.

## Current and finite frequency

Fix \(N\ge2\). Put \(d=N^2-1\), \(H=T+V+M+F\), \(\rho=e^{-\beta H}/Z\) on the full physical singlet space, and \(R^2=\sum_I\operatorname{Tr}X_I^2\). With \(\operatorname{Tr}(t^at^b)=\delta_{ab}\), the exact current and the checked Casimir bound are
\[
\begin{gathered}
J_I^a=\partial_{x_I^a}F
=\frac i2f^{abc}\Gamma^I_{\alpha\beta}\psi_\alpha^b\psi_\beta^c,
\qquad F=\sum_{I,a}x_I^aJ_I^a,\\
\sum_{I,a}(J_I^a)^2+9C_F\le\Lambda_N I,
\qquad \Lambda_N=240Nd,
\qquad C_F=\sum_a(Q_F^a)^2.
\end{gathered}
\tag{1}
\]
For a fixed flavor, diagonalizing its gamma matrix writes the current as the difference of two eight-Majorana color charges. Each sector is the exterior algebra of four complex adjoint species, whose highest weights lie below \(8\rho_{\mathrm W}\). The trace-normalized Casimir is at most \((8\rho_{\mathrm W},10\rho_{\mathrm W})=(20/3)Nd\); the exact difference-charge square retains the negative total-charge Casimir. This gives (1) without assuming the fermions separately form a singlet.

Write \(F=(i/2)\psi^{\mathsf T}\mathsf M(X)\psi\). Quadratic Clifford conjugation only sees the one-particle frequencies. For a combined coordinate index \(a\), set \(B_a=-i[F,J_a]\). Then
\[
\|\mathsf M(X)\|_{\mathrm{op}}\le3\sqrt2 R,
\qquad
\Omega_X=2\|\mathsf M(X)\|_{\mathrm{op}}\le6\sqrt2 R,
\qquad
\sum_aB_a^2\le72\Lambda_NR^2I=17280NdR^2I.
\tag{2}
\]
The last inequality applies the following dimension-independent derivative formula to the complete current column, whose norm is at most \(\sqrt{\Lambda_N}\) at every real time:
\[
G'(0)=\Omega\sum_{k\in\mathbb Z}
\frac{4(-1)^k}{\pi^2(2k+1)^2}
G\!\left(\frac{(2k+1)\pi}{2\Omega}\right),
\qquad
\sum_{k\in\mathbb Z}\frac4{\pi^2(2k+1)^2}=1.
\tag{3}
\]
Here \(G\) is any finite operator-valued exponential sum with frequencies in \([-\Omega,\Omega]\). Formula (3) is the absolutely convergent half-integer Fourier series for \(ix\) on \([-1,1]\), applied frequency by frequency. At zero bandwidth the derivative vanishes. There is no factor for the number of currents or the many-body Fock dimension.

## Exact channel and work

The width-\(N\) instrument is
\[
\begin{gathered}
g_y=(2\pi N^2)^{-1/4}\exp[-(F-y)^2/(4N^2)],
\qquad \int g_y^2\,dy=I,\\
\Phi(\sigma)=\int g_y\sigma g_y\,dy
=\mathbb E_t[e^{itF}\sigma e^{-itF}],
\qquad t\sim\mathcal N(0,1/(4N^2)),
\qquad \tau=1/(8N^2).
\end{gathered}
\tag{4}
\]
Spectral functions of the even gauge-invariant \(F\) preserve the original singlet support and parity, with the full fermion factor retained. The dual channel fixes every scalar bosonic multiplier and \(F\) itself. Its Fourier identity holds for kernels at distinct configurations as well as for multiplication operators.

With \(P_a=-i\partial_a\), define
\[
\begin{gathered}
A_a(t)=\int_0^t e^{-isF}J_ae^{isF}\,ds,
\qquad e^{-itF}P_ae^{itF}=P_a+A_a(t),\\
C_a=\int g_y(\partial_ag_y)\,dy,
\qquad a_a=-iC_a=\mathbb E_tA_a(t),
\qquad D_a=\int(\partial_ag_y)^2dy=\mathbb E_tA_a(t)^2.
\end{gathered}
\tag{5}
\]
The current bound gives \(\sum A_a(t)^2\le t^2\Lambda_NI\), so these physical unitaries preserve the kinetic form domain. Completeness makes \(C_a\) anti-Hermitian; it does not make it zero. The exact connection and kinetic identities are
\[
\begin{gathered}
C_a=\frac{1-e^{-\tau\operatorname{ad}_F^2}}{\operatorname{ad}_F}J_a,
\qquad
a_a=\tau\int_0^1e^{-u\tau\operatorname{ad}_F^2}B_a\,du,\\
\Phi^*(T)-T=\frac1{2N}\sum_a\bigl(\{P_a,a_a\}+D_a\bigr),
\qquad
0\le\frac1{2N}\sum_aD_a\le\frac{30d}{N^2}I.
\end{gathered}
\tag{6}
\]
The quotient is continuously zero at zero. Anticommutators are symmetric forms, first computed on the invariant smooth core and then extended using the displayed bounds. A complete \(SU(2)\) stabilizer-fixed example in the connection check proves that the connection can remain nonzero on physical wavefunctions. Neither Gauss invariance nor time reversal supplies its cancellation.

Kadison's inequality, Jensen's inequality, and the fact that every dephasing map fixes \(R^2\) give
\[
\sum_a a_a^2
\le\tau^2\int_0^1e^{-u\tau\operatorname{ad}_F^2}
\left(\sum_aB_a^2\right)du
\le\frac{270d}{N^3}R^2I.
\tag{7}
\]
Thus the actual Gibbs work \(w_N=\operatorname{Tr}H\Phi(\rho)-\operatorname{Tr}H\rho\) satisfies the sharper constant version of the kinetic theorem:
\[
\boxed{
0\le w_N
\le\frac{30d}{N^2}
+\sqrt{\frac{540d}{N^4}\langle T\rangle_\rho\langle R^2\rangle_\rho}
=O_{m,I}(\sqrt N).
}
\tag{8}
\]
The established actual moments are \(\langle T\rangle=O(N^2)\) and \(\langle R^2\rangle=O(N)\). Cauchy–Schwarz uses them separately; no mixed kinetic-radius moment is inserted. Gibbs passivity of each physical unitary gives only the lower bound in (8). All multiplication contributions to the work vanish exactly.

## Finite-width improvement criterion

The kinetic check also proves a useful finite-channel reduction. Define the finite form expectation
\[
\mathcal K_F:=\langle[F,[H,F]]\rangle_{\rho,\mathrm{form}}
=\frac1N\left\langle\sum_aJ_a^2-i\sum_a[F,J_a]P_a\right\rangle_\rho.
\tag{9}
\]
Its finiteness follows from (2), finite kinetic energy, and the radius moment. This notation does not assert a second-order operator domain. For the established \(\langle R^4\rangle\le C_4N^2\), that check gives
\[
\boxed{
\left|w_N-\frac{\mathcal K_F}{8N^2}\right|
\le30+
\sqrt{\frac{4976640C_4d\langle T\rangle_\rho}{N^4}}
=O_{m,I}(1).
}
\tag{10}
\]
For completeness, the proof uses the looser bandwidth \(\omega\le12R\) and derivative constant four. The connection remainder \(\mathcal R=a+i\tau\operatorname{ad}_FJ\) obeys
\[
\|\mathcal R\|_{\mathrm{column}}
\le\min\{8\tau\omega,32\tau^2\omega^3\}\sqrt{\Lambda_N},
\qquad
\sum_a\mathcal R_a^2\le256\tau^3\Lambda_N\omega^4I.
\tag{11}
\]
The geometric mean of the two squared bounds in (11) requires only the fourth radius moment. Also \(\sum_a\partial_a[F,J_a]=0\). Consequently the leading connection expectation equals \(\tau\mathcal K_F-\tau\langle\sum J_a^2\rangle/N\); its second term and the positive term in (6) both lie in \([0,30]\), giving (10).

An actual initial-Gibbs upper bound \(\mathcal K_F\le CN^2\) would therefore suffice for \(w_N=O(1)\) at the full required width. No stationarity of intermediate dephased states is required. The proven estimate on \(\mathcal K_F\) is only \(O(N^{5/2})\). Another sufficient condition is a rank-uniform actual second moment of the one-particle norm \(\|\mathsf M(X)\|_{\mathrm{op}}\), as is immediate by retaining that norm in (2)–(8). Neither sufficient condition is established here.

## Branch, pin, and recorded cost

Keep every bin \(B_j=N[j-1/2,j+1/2)\) and define \(p_j\rho_j=\int_{B_j}g_y\rho g_y\,dy\). The classical joint spectral-pointer law is \(y=f+NG\), with unit Gaussian \(G\). It gives
\[
\begin{gathered}
\sum_jp_j\left\langle\frac{(F-Nj)^2}{N^2}\right\rangle_j\le\frac52,
\qquad
\left|\sum_jp_j\left(\frac{\langle F\rangle_j}{N^2}-\frac jN\right)\right|\le\frac1{2N},\\
\mathbb E j^2\le\frac{3\langle F^2\rangle_\rho}{N^2}+\frac{15}4=O(N^2),
\qquad H(p)=O(\log N).
\end{gathered}
\tag{12}
\]
The label entropy follows by adding an independent uniform variable on \([-1/2,1/2]\) and using its differential entropy bound. The needed second moment follows from the established CAR inequality \(F^2\le32NdR^2I\). Every positive-probability branch has finite separate positive kinetic, quartic, and mass expectations, finite absolute Yukawa expectation, and finite entropy; their required means are finite. The forgotten state also has finite energy and entropy. Its entropy increase is nonnegative by the random-unitary representation. If \(\delta S=\sum p_jS(\rho_j)-S(\rho)\), Holevo's inequality yields \(H(p)+\delta S\ge0\), without asserting \(\delta S\ge0\).

On the physical space massless positivity gives \(H\ge M\), and
\[
F^2\le\frac{64d}{m^2}M\le\frac{64d}{m^2}H,
\qquad
Q\!\left(H+\frac\kappa{N^2}(F-Nj-u)^2\right)=Q(H).
\tag{13}
\]
At fixed rank, \(hF\) is infinitesimally form bounded on this domain. Positive pin ordering gives finite heat trace at smaller positive inverse temperature and finite Gibbs pin moments. No \(F^4\) moment or scalar radial quartic coercivity of this new pin is needed.

Let \(W_{j,u}=(F-Nj-u)^2/N^2\), \(Z_{j,\kappa,u}=\operatorname{Tr}_{\rm phys}e^{-\beta(H+\kappa W_{j,u})}\), and \(\Gamma_{j,\kappa,u}\) be its normalized Gibbs state. The scalar lattice inequality and physical Golden–Thompson give, uniformly in \(u\),
\[
\sum_jZ_{j,\kappa,u}\le e^{\ell_\kappa}Z,
\qquad
\ell_\kappa:=\log\left(1+\sqrt{\frac\pi{\beta\kappa}}\right).
\tag{14}
\]
The actual branch trials, positive lower energy bound, and (12)–(14) make the heat-log sums absolutely summable. Thus the complete recorded identity is legitimate. With \(r_{j,u}=Z_{j,\kappa,u}/\sum_kZ_{k,\kappa,u}\), it reads
\[
\begin{aligned}
D_{\mathrm{rec},u}
&:=D(p\Vert r_u)+\sum_jp_jD(\rho_j\Vert\Gamma_{j,\kappa,u})\\
&=\beta w_N+\beta\kappa\sum_jp_j\langle W_{j,u}\rangle_j
+\log\frac{\sum_jZ_{j,\kappa,u}}Z-H(p)-\delta S\\
&\le\ell_\kappa+\beta w_N+
\beta\kappa\left(\sqrt{\frac52}+\frac{|u|}N\right)^2.
\end{aligned}
\tag{15}
\]
In particular the full input-to-reference record cost at \(u=0\) is \(O(\sqrt N)\). The complete record accounts for the label entropy without an extra uncancelled logarithmic term.

## Finite source band and remaining transfer

Fix the actual probabilities \(p_j\). For \(K_j(h)=H+\kappa W_{j,0}+hF\), completing the square gives
\[
\begin{gathered}
K_j(h)=H+\kappa W_{j,u(h)}+hNj-\frac{h^2N^2}{4\kappa},
\qquad u(h)=-\frac{hN^2}{2\kappa},\\
P_b=\frac{2\ell_{\kappa/2}}\beta+2w_N+
2\kappa\left(\sqrt{\frac52}+\frac b{2\kappa}\right)^2
=O_{m,I,\kappa,b}(\sqrt N).
\end{gathered}
\tag{16}
\]
The binwise scalar must be retained in source heat logarithms and Bregman identities. It does not change the normalized state \(\Gamma_j(h)=\Gamma_{j,\kappa,u(h)}\). Apply (15) to the positive translated pins, then compare \(\kappa/2\) with \(\kappa\) at the same translated centers. More explicitly, Gibbs variation with the strength-\(\kappa\) state gives \(\beta\kappa\langle W_{j,u}\rangle_{\Gamma_{j,\kappa,u}}/2\le\log Z_{j,\kappa/2,u}-\log Z_{j,\kappa,u}\). Bound the second heat logarithm below using the actual branch trial, and bound the \(p\)-average of the first above by the total lattice heat logarithm minus \(H(p)\). The resulting bound is \(\ell_{\kappa/2}+\beta w_N+\beta\kappa\sum_jp_j\langle W_{j,u}\rangle_j-H(p)-\delta S\). Its last two terms have nonpositive sum. On \(|h|\le b/N\), (12) and Minkowski give the actual mean pin appearing in (16). This proves
\[
\sup_{|h|\le b/N}\sum_jp_j\langle\kappa W_{j,u(h)}\rangle_{\Gamma_j(h)}\le P_b,
\qquad
\sup_{|h|\le b/N}\sum_jp_j\operatorname{Cov}_{\mathrm{KM},\Gamma_j(h)}(F,F)
\le\frac{N^2P_b}{\kappa}.
\tag{17}
\]
Only the positive translated-pin total heat sum is normalized in this argument. The original source partition functions carry additional label-dependent factors from (16); no identification of their normalized label law with either \(p\) or \(r_u\) is made. The branchwise pin-strength and smaller-temperature trial estimates give a compact-band \(p\)-summable dominator for the \(F^2\) insertion. The common-domain Duhamel formula and countable integration therefore give, in both directions,
\[
\boxed{
D(\Pi_{h_0}\Vert\Pi_{h_1})
=\sum_jp_jD(\Gamma_j(h_0)\Vert\Gamma_j(h_1))
\le\frac{\beta^2N^2P_b}{2\kappa}(h_1-h_0)^2,
\qquad \Pi_h=\bigoplus_jp_j\Gamma_j(h),
\quad |h_0|,|h_1|\le b/N.
}
\tag{18}
\]
For adjacent rank \(n=N-1\ge2\), the exact deletion coefficient is \(c_N=3(N-2)/(N^2-1)<3/N\). Thus one may take \(b=3\), \(h_0=0\), and \(h_1=-c_N\). Equations (15) and (18) give two separate \(O(\sqrt N)\) costs; each divided by \(d_{N-1}\) is \(O(N^{-3/2})\), and hence summable. These two budgets are not combined using a relative-entropy triangle inequality.

This proves an actual global physical instrument theorem and a finite-reference source remainder at the required coefficient scale. It does not prove the unpinned physical susceptibility is \(O(N^2)\). More particularly, the \(F\) instrument need not commute with the individual corner charge projectors and is not established to be a product channel across the color cut. The earlier Gram-instrument charge preservation and corner entropy transfer must therefore be established anew before inserting these estimates into the full rank comparison. The first-order heat change and the remaining quartic terms also stay separate.

## Scope

The completed result controls the actual work, all retained branch and label quantities, the complete input record, and finite source changes of the genuine pinned references. Equation (10) gives a concrete sufficient initial-Gibbs condition for improving the work to order one. The full rank comparison still requires the corner interface described above; this theorem does not establish the pressure limit, mass removal, or the specified low-temperature coefficient.
