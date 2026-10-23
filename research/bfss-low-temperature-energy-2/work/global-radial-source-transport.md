# Global radial source transport

The exterior polar form bound patches with the elementary interior estimate to give a global inequality

\[
\boxed{
T_{\mathrm{rad}}\preceq H_0+C(N^2-1)^{1/3}.}
\tag{1}
\]

Here \(T_{\mathrm{rad}}\) is the radial half-density kinetic energy. Thus its actual normalized Gibbs expectation is at most \(u+CN^{-4/3}\), where \(u=N^{-2}\langle H_s\rangle\). This also bounds the change of \(\sqrt W\) under actual Heisenberg evolution by the square root of the energy, without a negative power of the regulator.

As an application, the full mass-response current can be transferred, with a rank-uniform mass-integrable error, to a radius-weighted family of physical Hermitian odd contractions whose actual energy transitions lie entirely in \(|E_m-E_n|\le b(s)\), with \(b(s)\to0\). The family retains the exterior thermal Clifford Gram matrix. The growing radius factor is retained in the new current; neither a bound on that remaining signed current nor its temperature difference is proved.

The [entry](../ENTRY.md) was reread in full. The form inputs are [polar supercharge form](polar-supercharge-form.md) and [polar thermal source](polar-thermal-source.md). The current is the original complete physical current and its [weak Ward extension](commuting-probe-reduction.md#weak-complete-current). No heat operator or Gibbs state is replaced by a frozen angular model.

## Global radial form

Use

\[
d=N^2-1,\quad n=9d,\quad r=|X|,\quad
c=(2N)^{-1/2},\quad f_N=\sqrt{32Nd},
\]

\[
p_r=-i\left(\partial_r+\frac{n-1}{2r}\right),
\qquad T_{\mathrm{rad}}=c^2p_r^2,
\qquad W=\frac N2r^2.
\]

On the punctured physical core the established exterior estimate is

\[
\langle T_{\mathrm{rad}}\rangle_\Psi
\le\langle H_0\rangle_\Psi
+\left(\frac{10c^2}{r_0^2}
+\frac{3c\sqrt{f_N}}{\sqrt{r_0}}\right)\|\Psi\|^2
\tag{2}
\]

when \(\operatorname{supp}\Psi\subset\{r\ge r_0\}\). On an interior support \(r\le2r_0\), the simpler bound is

\[
T_{\mathrm{rad}}\preceq T
\preceq H_0+f_Nr
\preceq H_0+2f_Nr_0.
\tag{3}
\]

The first inequality follows from polar decomposition of the scalar kinetic energy: the angular Laplacian and the centrifugal correction are nonnegative for \(n\ge3\). The second uses \(V\ge0\) and \(\|\mathcal F(X)\|\le f_Nr\).

Choose a smooth radial quadratic partition \(\chi_0^2+\chi_1^2=1\), with \(\chi_0\) supported in \(r\le2r_0\), \(\chi_1\) supported in \(r\ge r_0\), and \(\sum_j|\chi_j'|^2\le C/r_0^2\). The two localization identities are

\[
\sum_j\chi_jH_0\chi_j
=H_0+c^2\sum_j|\chi_j'|^2,
\qquad
\sum_j\chi_jT_{\mathrm{rad}}\chi_j
=T_{\mathrm{rad}}+c^2\sum_j|\chi_j'|^2.
\tag{4}
\]

Applying (2)–(3) and cancelling the identical localization terms gives

\[
T_{\mathrm{rad}}
\preceq H_0+
\max\left\{2f_Nr_0,
\frac{10c^2}{r_0^2}
+\frac{3c\sqrt{f_N}}{\sqrt{r_0}}\right\}.
\tag{5}
\]

Take \(r_0=(c^2/f_N)^{1/3}\). Each term on the right is bounded by a numerical multiple of

\[
(cf_N)^{2/3}=2^{4/3}d^{1/3}.
\]

This proves (1). Initially the calculation is on the punctured physical core. An origin cutoff is removable on the original smooth core because \(n\ge27\); its kinetic cost tends to zero. Since \(T_{\mathrm{rad}}\) is a closed nonnegative form, (1) then extends by completion to the physical massless form domain. In particular it applies to the positive-mass Gibbs state and to its unitary time evolution.

For clarity, the geometric radial kinetic energy is

\[
T_{\mathrm{rad,geom}}
=T_{\mathrm{rad}}+\frac{(n-1)(n-3)}{8Nr^2}.
\]

Use the same partition with \(r_0=\sqrt{2N}\), the interior inequality \(T_{\mathrm{rad,geom}}\le T\), and (2) plus the centrifugal term outside. This gives the separate global estimate

\[
\boxed{T_{\mathrm{rad,geom}}\preceq H_0+CN^2.}
\tag{6}
\]

The smaller error in (1) belongs to the half-density operator, which is the one appearing in the exact radial commutator below.

## Actual radial propagation

Put \(M=\sqrt W=r/(2c)\) and \(M(t)=e^{itH_s}Me^{-itH_s}\). The exact commutator is

\[
[H_s,M]=-icp_r,
\qquad i[H_s,M]=cp_r.
\tag{7}
\]

Let \(C_0d^{1/3}\) be the remainder in (1). For a physical vector in the form domain of \(H_s\), energy conservation and (1) give

\[
\|cp_re^{-itH_s}\Psi\|^2
\le\langle\Psi,(H_s+C_0d^{1/3})\Psi\rangle.
\]

Integrating (7) therefore proves

\[
\boxed{
\|(M(t)-M)\Psi\|
\le |t|\,
\langle\Psi,(H_s+C_0d^{1/3})\Psi\rangle^{1/2}.}
\tag{8}
\]

At positive mass the form domain is contained in \(D(M)\), since \(sM^2\le H_s\). Thus both sides of the integrated identity are defined. One may first integrate against compact smooth form-core approximants and then use (1), energy conservation, and closedness of \(M\) to obtain (8). No self-adjoint half-line momentum is assumed.

For the actual Gibbs density \(\rho\), (8) gives

\[
\boxed{
\frac1{N^2}\|M(t)-M\|_\rho^2
\le t^2\left[u+C_0\frac{d^{1/3}}{N^2}\right].}
\tag{9}
\]

Here and below \(\|O\|_\rho^2=\operatorname{Tr}\rho O^\dagger O\). The estimate applies to the full Hamiltonian at every positive mass.

## Exterior Majorana insertion

Fix the cutoff \(f_R\) of the polar thermal note, with \(R\ge1\), and put

\[
B_\alpha=f_RU_\alpha,
\qquad C_\alpha=MU_\alpha=C_{X,\alpha},
\qquad C_{B,\alpha}=MB_\alpha=f_RC_\alpha.
\tag{10}
\]

These are physical odd operators; \(B_\alpha\) is a Hermitian contraction and commutes with \(M\). Write

\[
\mathcal E_R
=C_\chi\left[\frac u{R^2}+\frac1R+\frac1{N^4R^4}\right].
\tag{11}
\]

The previous actual bound is \(16^{-1}\sum_\alpha\|[H_s,B_\alpha]\|_\rho^2\le\mathcal E_R\).

The insertion of \(B_\alpha\) does not create a large thermal energy. Indeed, the exact reflection formula is

\[
U_\alpha H_sU_\alpha-H_s
=\frac{2ic}{r}U_\alpha(-A_\alpha+3L_\alpha).
\]

Apply the exterior \(A/r\) and \(L/r\) bounds to \(f_R\Psi\), then average in the Gibbs state. Radial localization gives \(\langle f_RH_sf_R\rangle\le\langle H_s\rangle+C/(N^2R^2)\). Cauchy–Schwarz in the reflected term consequently yields

\[
\boxed{
\frac1{16}\sum_\alpha
\langle B_\alpha H_sB_\alpha\rangle
\le\langle H_s\rangle
+C_\chi\left[
\frac{\sqrt u}{R}+\frac1{\sqrt R}+\frac1{N^2R^2}
\right].}
\tag{12}
\]

One direct check of the scaling uses \(r_0=\sqrt{2N}R\). If \(a=\overline{\|A_\alpha f_R\Psi\|^2}\), the reflected expectation is at most

\[
2c\left(\frac{\sqrt a}{r_0}
+3\sqrt{\langle f_R^2V/r^2\rangle}\right).
\]

The support estimates bound this by a constant times \(c\sqrt{\langle H_s\rangle}/r_0+c\sqrt{f_N/r_0}+c^2/r_0^2\), which becomes exactly the remainder displayed in (12). A fixed individual spinor index obeys the same estimate with a harmless factor sixteen in the constant. In particular, for \(R\ge1\),

\[
\langle B_\alpha H_sB_\alpha\rangle+C_0d^{1/3}
\le C_\chi\left[\langle H_s\rangle+d^{1/3}\right].
\tag{13}
\]

## Positive time average with finite energy bandwidth

Choose a nonzero real even nonnegative \(h\in C_c^\infty((-1/2,1/2))\). Its normalized autocorrelation defines an even smooth function

\[
g(\omega)=\frac{(h*h)(\omega)}{(h*h)(0)}.
\]

It satisfies \(0\le g\le1\), \(g(0)=1\), and \(g(\omega)=0\) for \(|\omega|\ge1\). Its inverse Fourier transform \(k\) is a nonnegative even Schwartz function with \(\int k=1\). In particular,

\[
\int |t|k(t)\,dt<\infty,
\qquad
0\le1-g(\omega)\le C_g\omega^2.
\tag{14}
\]

For \(b>0\), let

\[
\mathcal G_b(O)
=\int_{\mathbb R}b\,k(bt)
e^{itH_s}Oe^{-itH_s}\,dt,
\qquad Z_\alpha=\mathcal G_b(B_\alpha).
\tag{15}
\]

This is a positive unital time-average map. Thus \(Z_\alpha\) is a physical Hermitian odd contraction. The construction depends on \(N,s,R,b\), but not on temperature. In the actual energy basis,

\[
(Z_\alpha)_{mn}
=g((E_m-E_n)/b)(B_\alpha)_{mn},
\]

so its transitions have exact support in \(|E_m-E_n|\le b\).

The map is a self-adjoint contraction on the thermal operator Hilbert space, and commutes with \(\mathcal L=\operatorname{ad}_{H_s}\). Consequently

\[
\frac1{16}\sum_\alpha
\|[H_s,Z_\alpha]\|_\rho^2\le\mathcal E_R,
\qquad
\frac1{16}\sum_\alpha
\|Z_\alpha-B_\alpha\|_\rho^2
\le\frac{C_g\mathcal E_R}{b^2}.
\tag{16}
\]

There is also a squared-norm retention estimate, with no square-root loss:

\[
\boxed{
0\le\langle f_R^2\rangle-\langle Z_\alpha^2\rangle
\le\frac{C_g\mathcal E_R}{b^2}.}
\tag{17}
\]

Indeed the left side is \((B_\alpha,(1-\mathcal G_b^2)B_\alpha)_\rho\), and \(0\le1-g(\omega/b)^2\le C_g\omega^2/b^2\). Applying the same argument to every real combination \(\sum_\alpha z_\alpha B_\alpha\), whose square is \(|z|^2f_R^2\), shows that the actual thermal Clifford Gram matrix of \(Z_1,\ldots,Z_{16}\) differs from \(\langle f_R^2\rangle I_{16}\) by a positive matrix of operator norm at most \(C_g\mathcal E_R/b^2\). These are thermal statements, not pointwise CAR for the time-averaged operators.

## Transfer through the radius

Define the Hermitian radius-weighted source

\[
\widetilde C_\alpha
=\frac12(MZ_\alpha+Z_\alpha M).
\tag{18}
\]

Its thermal square integrability follows from the following comparison. The time average of \(C_{B,\alpha}=MB_\alpha\) obeys

\[
\begin{aligned}
\mathcal G_b(MB_\alpha)-M\mathcal G_b(B_\alpha)
&=\int b k(bt)(M(t)-M)B_\alpha(t)\,dt,\\
\mathcal G_b(MB_\alpha)-\mathcal G_b(B_\alpha)M
&=\int b k(bt)B_\alpha(t)(M(t)-M)\,dt.
\end{aligned}
\tag{19}
\]

For the first integrand, invariance of the Gibbs norm under the actual time evolution gives

\[
\|(M(t)-M)B_\alpha(t)\|_\rho
=\|(M-M(-t))B_\alpha\|_\rho
\le |t|\sqrt{\langle B_\alpha H_sB_\alpha\rangle+C_0d^{1/3}}.
\]

For the second integrand, the contraction property of \(B_\alpha(t)\) and (9) give the bound \(|t|\sqrt{\langle H_s\rangle+C_0d^{1/3}}\). These are different estimates: right multiplication by a contraction does not in general contract the Gibbs norm, which is why (12) is needed for the first one.

Integrating \(|t|\) against the kernel and using (13) proves

\[
\boxed{
\frac1N\|\mathcal G_b(C_{B,\alpha})-\widetilde C_\alpha\|_\rho
\le\frac{C_{\chi,g}}b
\sqrt{u+\frac{d^{1/3}}{N^2}}.}
\tag{20}
\]

All formulas may first be read as thermal \(L^2\) identities. Since \(C_{B,\alpha}\) has finite thermal norm and the right sides of (19) converge in that norm, they also define the required products in (18) on the Gibbs vectors. No commutation of \(M\) with \(Z_\alpha\) is presumed.

## Complete-current error

For a physical source family \(O=(O_\alpha)\) with finite thermal squared norm, extend the actual Ward functional by

\[
\mathcal K(O)
=\frac{\beta s}{16N^2}\sum_\alpha
\mathscr D_\beta(C_\alpha,O_\alpha),
\qquad j_N=\mathcal K(C).
\tag{21}
\]

Here \(\mathscr D_\beta\) is the Duhamel product. This extension permits nonlocal sources. Spectral Cauchy–Schwarz and \(Q_\alpha^2\le H_s\) also identify it with the thermal quadratic-form ordinary commutator. No independent domain for the products \(Q_\alpha O_\alpha\) is required.

First filter the full source. Positivity of \(1-g\) in the actual thermal spectral representation gives

\[
0\le\frac{j_N-\mathcal K(\mathcal G_bC)}s
\le\frac{C_g\beta}{b^2N^2}
\frac1{16}\sum_\alpha\|[H_s,C_\alpha]\|_\rho^2.
\tag{22}
\]

The exact polar identity is

\[
[H_s,C_\alpha]=-iQ_\alpha+3iL_\alpha.
\]

Thus the right side of (22) is at most \(C_g\beta b^{-2}(u+\langle v\rangle)\). Second, the omitted source \((1-f_R)C\) is supported in \(w\le4R^2\). The Duhamel contraction property of \(\mathcal G_b\) gives

\[
\frac{|\mathcal K(\mathcal G_b[(1-f_R)C])|}{s}
\le C\beta R\sqrt{\langle w\rangle}.
\tag{23}
\]

Finally, (20) and Duhamel Cauchy–Schwarz imply

\[
\frac{|\mathcal K(\mathcal G_bC_B)-\mathcal K(\widetilde C)|}{s}
\le\frac{C_{\chi,g}\beta}{b}
\sqrt{\langle w\rangle
\left(u+\frac{d^{1/3}}{N^2}\right)}.
\tag{24}
\]

Combining (22)–(24) proves the actual full-current transfer

\[
\boxed{
\frac{|j_N-\mathcal K(\widetilde C)|}{s}
\le C_{\chi,g}\beta\left[
b^{-2}(u+\langle v\rangle)
+R\sqrt{\langle w\rangle}
+b^{-1}\sqrt{\langle w\rangle
\left(u+\frac{d^{1/3}}{N^2}\right)}
\right].}
\tag{25}
\]

On a compact positive inverse-temperature interval, use the established actual bounds \(u\le C_I\ell(s)\), \(\langle v\rangle\le C_Is^{-1/2}\ell(s)^{1/2}\), and \(\langle w\rangle\le C_I\ell(s)/s\). Choose

\[
R^2=s^{-\delta},\qquad b^2=s^\kappa,
\qquad 0<\delta<1,\quad 0<\kappa<\delta/2.
\tag{26}
\]

Then (25) is bounded by

\[
C_{I,\chi,g}\left[
s^{-1/2-\kappa}\ell(s)^{1/2}
+s^{-(1+\delta)/2}\ell(s)^{1/2}
+s^{-1/2-\kappa/2}\ell(s)
\right],
\tag{27}
\]

which is integrable at zero uniformly in rank. In the same window, \(\mathcal E_R/b^2\to0\), so (16)–(17) retain the exterior thermal Clifford Gram matrix and an unscaled vanishing full commutator. The energy bandwidth is exactly \(b=s^{\kappa/2}\to0\).

The same source family \(\widetilde C\) is used at two temperatures, because its definition depends only on the Hamiltonian and the regulator parameters. Applying (27) at each temperature transfers the signed current difference with a rank-uniform integrable error as well.

## Remaining weighted correlation

Equation (25) places the complete current in a form with an actual small-energy-transition fermion factor and a controlled radial transport error. It is stronger than an inference from the pointwise Yukawa matrix: the support statement concerns the full thermal Liouvillian. The exterior probability \(\langle f_R^2\rangle\) is retained; no assumption that it tends to one is made.

The source \(\widetilde C=\{\sqrt W,Z\}/2\) still contains the unbounded radius. Exact small-frequency support of \(Z\) does not make this product have small-frequency support, nor does it bound its signed thermal current. The polar identity \(\langle J-1/2\rangle=-\beta\mathscr D_\beta(A',rA)\) continues to require a weighted correlation estimate. The new conclusions are the global radial form bound, actual radial propagation bound, and the integrable transfer to the radius-weighted low-frequency Clifford family.
