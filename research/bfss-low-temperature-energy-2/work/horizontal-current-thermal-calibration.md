# Horizontal current thermal calibration

A scalar horizontal-contact estimate becomes a complete-current estimate if it controls a specific Duhamel norm of the horizontal Hamiltonian commutator. The required normalization is contact divided by inverse temperature. This implication follows from an exact decomposition using the original supercharge. The proposed Duhamel bound itself is not established for the interacting BFSS Gibbs state.

Two exact reference calculations identify what that missing bound must retain. Free Cartan directions carry a temperature-independent ordinary current equal to their contact, even though their angular-current variance diverges as the mass vanishes. A supersymmetric oscillator instead cancels its contact against its potential current at zero regulator. Neither calculation permits replacing the actual interacting state by a free conditional state.

The [entry](../ENTRY.md) was read in full. The algebra uses the corrected signs in [frozen-orbit supercharge current](frozen-orbit-supercharge-current.md), the rectangular cubic bound in [full-inertia fermionic current](full-inertia-fermionic-current.md), and the exact [supercharge bridge](gauge-current-supercharge-bridge.md). The geometric input under investigation is [regular-branch horizontal contact](regular-branch-horizontal-contact.md). The AI forum is closed and no partner unit is used.

## Actual remainder

Let \(B\) be a smooth equivariant gradient, \(H=DB\), and assume \(0\le H\le LI\). The same symbol \(H\) is not used for the Hamiltonian below: the actual regulated Hamiltonian is \(H_s=T+V+F+sW\). For \(a>0\), put

\[
\begin{aligned}
J_a&=(\mathcal I_X+a)^{-1}A_X^*,&
P_a&=A_XJ_a,&Q_a&=I-P_a,\\
\widetilde J_a&=J_aH,&
D_a&=Q_aH,&
\zeta_\alpha&=B\cdot\sigma_\alpha.
\end{aligned}
\tag{1}
\]

Here \(J_a\) is a rectangular inverse, rather than the scalar effective dimension denoted by the same letter in the geometric note. The factorization of the Majorana derivative is exact:

\[
\nabla\zeta_\alpha
=H\sigma_\alpha
=A_X\widetilde J_a\sigma_\alpha+D_a\sigma_\alpha.
\tag{2}
\]

Define the physical odd cubic and the complete residual by

\[
\begin{aligned}
\widetilde K_{a,\alpha}
&=\frac i{16}\sum_b
\{(\widetilde J_a\sigma_\alpha)_b,G_b^{\rm F}\},\\
\mathcal R_{a,\alpha}
&=-\frac i{2N}\sum_\mu
\{P_\mu,(D_a\sigma_\alpha)_\mu\}
 +[F,\zeta_\alpha].
\end{aligned}
\tag{3}
\]

The columns of \(A_X\) are divergence free. Contracted gauge covariance and total Gauss law therefore give, on the physical core,

\[
\boxed{
[H_s,\zeta_\alpha]
=-\frac8N\widetilde K_{a,\alpha}
+\mathcal R_{a,\alpha}.}
\tag{4}
\]

All derivatives of \(D_a\), the Hessian, and the moving filter remain in the anticommutator in (3). The scalar multiplication potentials commute with \(\zeta_\alpha\). The inverse in (1) need not commute with \(H\), and no projection property of \(P_a\) was used.

The rectangular cubic estimate gives

\[
\|\widetilde J_a\|\le\frac L{2\sqrt a},
\qquad
\|\widetilde K_{a,\alpha}\|
\le\frac9{4\sqrt2}\frac{L N^{3/2}}{\sqrt a}.
\tag{5}
\]

For the ordinary normalized Duhamel pairing \(\mathscr D_\beta\), define

\[
\begin{aligned}
u_D&=\frac1{16N^2}\sum_\alpha
\mathscr D_\beta(Q_\alpha,Q_\alpha)
\le\frac{\langle H_0\rangle}{N^2}=u_0,\\
\xi_a^2&=\frac1{16N}\sum_\alpha
\mathscr D_\beta(\mathcal R_{a,\alpha}^*,
\mathcal R_{a,\alpha}),\\
h_a&=\frac1{N^2}\left\langle\operatorname{Tr}(Q_aH)\right\rangle.
\end{aligned}
\tag{6}
\]

These are actual physical Gibbs quantities. Use the complete current \(k_N(B)=\sqrt N(16N^2)^{-1}\sum_\alpha\langle i[Q_\alpha,\zeta_\alpha]\rangle\). For smooth fields in the established Ward domain, ordinary KMS, (4), and Duhamel Cauchy–Schwarz imply

\[
\boxed{
|k_N(B)|
\le9\sqrt2\,\frac{\beta L}{\sqrt a}\sqrt{u_D}
+\beta\sqrt{u_D}\,\xi_a.}
\tag{7}
\]

Thus one precise sufficient estimate for converting contact into current is

\[
\boxed{
\xi_a^2\le\frac{C L}{\beta}h_a+\epsilon_a^2.}
\tag{8}
\]

If (8) holds, (7) gives

\[
|k_N(B)|
\le9\sqrt2\,\frac{\beta L}{\sqrt a}\sqrt{u_D}
+\sqrt{C\beta L u_Dh_a}
+\beta\sqrt{u_D}\,\epsilon_a.
\tag{9}
\]

The already controlled gauge-current component can then be subtracted to obtain a bound for the complementary ordinary current. The cubic in (4) is formed from \(J_aH\); it is not identified with the cubic formed from \(J_a\) in that original current decomposition.

The geometric contact estimate controls only a coefficient trace:

\[
\boxed{
\operatorname{Tr}(D_a^*D_a)
=\operatorname{Tr}(H Q_a^2H)
\le L\operatorname{Tr}(Q_aH).}
\tag{10}
\]

It does not establish (8). The latter includes the actual momentum covariance, all connection derivatives, the Yukawa commutator, and their cross pairing. In particular, replacing a position-dependent momentum covariance by \(N/\beta\) times the identity is an additional thermal statement. The branch restriction and exceptional contact integral in the geometric note also remain in force.

## Free Cartan reference

Let \(d\) commuting physical coordinates have a free fermion module with \(\{\sigma_i,\sigma_j\}=\delta_{ij}\). Put

\[
H_s=\frac{|p|^2}{2N}+\frac{Nm^2|x|^2}{2},
\quad Q=\frac{p\cdot\sigma}{\sqrt N},
\quad\zeta=x\cdot\sigma,
\quad z=\frac{\beta m}{2},\quad m=\sqrt s.
\tag{11}
\]

The ordinary Gibbs state is the bosonic oscillator state times the tracial fermion state. Its source-scaled ordinary current is

\[
\begin{aligned}
\mathcal J&=i[Q,\sqrt N\zeta]
=\frac d2+T_h,\\
T_h&=2\sum_{i<j}(-i\sigma_i\sigma_j)
(x_ip_j-x_jp_i).
\end{aligned}
\tag{12}
\]

Consequently

\[
\boxed{
\langle T_h\rangle=0,\qquad
\langle\mathcal J\rangle=\frac d2,\qquad
k=\frac d{2N^2}.}
\tag{13}
\]

For a regular commuting \(SU(N)\) reference, \(d=9(N-1)\). The commuting-manifold tangent splits into these diagonal directions and gauge-orbit directions. With a sharp gauge subtraction, (13) is exactly its surviving Cartan contact. With the soft filter, the pointwise contact also contains

\[
\frac1{2N^2}\sum_{p<q}
\frac{2a}{|c_p-c_q|^2+a}
\tag{14}
\]

at a regular rank-one joint spectrum. Formula (14) is geometric; the free reference calculation is not an assertion about the actual conditional BFSS measure in that tube.

The full Hamiltonian commutator and its Duhamel covariance are particularly simple:

\[
\begin{aligned}
[H_s,\zeta]&=-\frac i{\sqrt N}Q,\\
\mathscr D_\beta(Q,Q)&=\frac d{2\beta},\\
i\beta\sqrt N\,
\mathscr D_\beta([H_s,\zeta],Q)&=\frac d2.
\end{aligned}
\tag{15}
\]

Duhamel Cauchy–Schwarz is an equality. In the notation of (6), with no gauge directions and \(H=I_d\),

\[
\boxed{
h=\frac d{N^2},\qquad
u_D=\xi^2=\frac{h}{2\beta},\qquad
\beta\sqrt{u_D}\,\xi=\frac h2=k.}
\tag{16}
\]

Thus the contact-over-temperature normalization in (8) is exact in the free reference. An estimate proportional to \(\sqrt{u_0h}\) with a temperature-independent constant cannot cover the regime \(\beta\to\infty\), \(\beta m\to0\), because the current stays \(h/2\) while \(u_0\sim h/(2\beta)\). The corresponding factor is \(\sqrt\beta\), as in (9).

The distinction between equal-time and Duhamel kinetic covariance is also exact:

\[
\begin{aligned}
\langle p_ip_j\rangle
&=\delta_{ij}\frac{Nm}{2}\coth z,
&\mathscr D_\beta(p_i,p_j)
&=\delta_{ij}\frac N\beta,\\
\langle Q^2\rangle&=\frac{dm}{4}\coth z,
&\langle\zeta^2\rangle&=\frac d{4Nm}\coth z,\\
\mathscr D_\beta(\zeta,\zeta)
&=\frac d{2\beta Nm^2},
&\mathscr D_\beta(Q,\zeta)&=0.
\end{aligned}
\tag{17}
\]

Replacing both Duhamel factors in (15) by equal-time factors gives only

\[
k\le\beta u_0
=\frac h2\,z\coth z.
\tag{18}
\]

The loss \(z\coth z\) is unbounded when \(\beta m\) grows. It tends to one in the infrared regime at fixed positive temperature.

## Angular variance and energy insertion

Despite its zero expectation, the horizontal angular operator in (12) has

\[
\boxed{
\langle T_h^2\rangle
=\operatorname{Var}(\mathcal J)
=\frac{d(d-1)}4\operatorname{csch}^2z.}
\tag{19}
\]

One obtains (19) by tracing the distinct fermion bivectors, and using
\(\langle(x_ip_j-x_jp_i)^2\rangle=\tfrac12\operatorname{csch}^2z\).
The current commutes with \(H_s\), so its connected Duhamel variance has the same value. As \(s\downarrow0\) at fixed \(\beta\), it is asymptotic to \(d(d-1)/(\beta^2s)\). A thermal norm estimate on the angular current alone therefore cannot be inferred from contact. The full commutator in (15) avoids this divergence.

The supercharge bridge retains a different cancellation. Direct algebra gives

\[
\{Q,\mathcal J\}=Q,
\qquad
Q\mathcal JQ=H_0(1-\mathcal J),
\qquad H_0=Q^2.
\tag{20}
\]

The free fermion trace then yields

\[
\boxed{
\langle\{H_0,\mathcal J\}\rangle
=d\langle H_0\rangle,\qquad
2\langle Q\mathcal JQ\rangle
=(2-d)\langle H_0\rangle.}
\tag{21}
\]

Their sum is \(2\langle H_0\rangle\), while the ordinary current is \(d/2\). Smallness or evaluation of one expectation cannot be substituted for the energy-inserted combination.

## Supersymmetric oscillator reference

For a gapped supersymmetric mode, take \([x,p]=i\), \(\{\psi_i,\psi_j\}=\delta_{ij}\), and

\[
\begin{aligned}
Q&=p\psi_1+\omega x\psi_2,&
S&=-2i\psi_1\psi_2,&
\Omega&=\sqrt{\omega^2+s},\\
H_0&=\frac{p^2+\omega^2x^2}{2}+\frac\omega2S,&
H_s&=\frac{p^2+\Omega^2x^2}{2}+\frac\omega2S.
\end{aligned}
\tag{22}
\]

For \(C=x\psi_1\), the ordinary current has scalar contact \(1/2\), no one-dimensional angular term, and an explicit potential term:

\[
J=i[Q,C]=\frac12+\omega x^2S,
\]

\[
\boxed{
j_{\beta,s}=\langle J\rangle
=\frac12\left[
1-\frac\omega\Omega
\coth\frac{\beta\Omega}{2}
\tanh\frac{\beta\omega}{2}\right].}
\tag{23}
\]

At \(s=0\), the potential expectation is \(-1/2\), so the complete ordinary current is zero at every temperature. At fixed positive regulator,

\[
\begin{aligned}
j_{\infty,s}
&=\frac12\left(1-\frac\omega\Omega\right),\\
j_{\beta,s}
&=s\left[\frac1{4\omega^2}
+\frac\beta{4\omega\sinh(\beta\omega)}\right]+O(s^2).
\end{aligned}
\tag{24}
\]

The first small-mass coefficient survives at zero temperature. A bound asserting only thermal exponential suppression at fixed regulator is therefore false even in this reference.

Write \(P=p\psi_1\) and \(U=\omega x\psi_2\). The full KMS calculation is

\[
\begin{aligned}
[H_s,C]&=-iP+iU,&[H_s,Q]&=isC,\\
j_{\beta,s}
&=\beta\left[\mathscr D_\beta(P,Q)
-\mathscr D_\beta(U,Q)\right]
=s\beta\mathscr D_\beta(C,C).
\end{aligned}
\tag{25}
\]

At \(s=0\), both pairings are

\[
\mathscr D_\beta(P,Q)
=\mathscr D_\beta(U,Q)
=\frac\omega{2\sinh(\beta\omega)}.
\tag{26}
\]

Dropping the Yukawa commutator in (25) would replace the zero complete current by \(\beta\omega/[2\sinh(\beta\omega)]\). The kinetic KMS term is itself different from the ordinary scalar contact \(1/2\). Consequently a pointwise vanishing or a norm bound for one term cannot be transferred between these decompositions without its partner.

Finally,

\[
\boxed{
\left\langle\{H_0,J\}+2QJQ\right\rangle
=\langle p^2-\omega^2x^2\rangle
=\frac{s}{2\Omega}\coth\frac{\beta\Omega}{2}.}
\tag{27}
\]

This bridge quantity has a different frequency power from \(j_{\beta,s}\). The reference models support the complete Duhamel remainder (6) as the next thermal object to control. They do not prove (8) for the BFSS state, remove the transition-region contact, or settle the prescribed planar signed-current limit.
