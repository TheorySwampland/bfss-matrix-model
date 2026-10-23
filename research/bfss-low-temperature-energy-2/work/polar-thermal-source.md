# Polar thermal source estimate

Radially weighted Gibbs localization gives a force and full weighted-kinetic estimate that avoids using the divergent total kinetic expectation. The polar supercharge decomposition additionally controls the unweighted radial kinetic energy and organizes the full radial Majorana commutator. Outside normalized radius \(R\), the resulting bounds include

\[
\boxed{
\left\langle\mathbf1_{\{w\ge4R^2\}}\frac vw\right\rangle
+\frac1{16}\sum_\alpha
\left\|[H_s,f_RU_\alpha]\right\|_\rho^2
\le C_\chi\left[
\frac{u}{R^2}+\frac1R+\frac1{N^4R^4}
\right].}
\tag{1}
\]

Here \(u=N^{-2}\langle H_s\rangle\), \(w=W/N^2\), \(v=V/N^2\), and \(f_R\) is a smooth radial cutoff specified below. The state is the original positive-mass physical Gibbs state. The constants do not depend on rank, mass, or temperature. The established bound \(u\le C_I\log(e/s)\) therefore replaces the previous \(s^{-1/2}\) component-energy budget by a logarithm in (1).

In particular, radial covariance rows vanish on every exterior scale \(w\ge s^{-\delta}\) with \(\delta>0\). The same force estimate improves the source reduction to a nearly commuting exterior: a relative commutator threshold \(v/w^2=s^\kappa\) has vanishing discarded radius weight whenever \(0<\kappa<\delta/2\). Neither conclusion controls the remaining unbounded complete current or its signed temperature difference.

The [entry](../ENTRY.md) was reread in full. The compact-core polar identities and form estimates are proved in [polar supercharge form](polar-supercharge-form.md). This note performs their positive-mass Gibbs localization and source application, and records the simpler direct localization proof of the force and weighted full kinetic bounds in (7a)–(7c). It uses the previously established [thermal energy bound](../../bfss-low-temperature-energy/work/thermal-scaling.md#logarithmic-bound), [weak Ward functional](commuting-probe-reduction.md#weak-complete-current), and [conditional covariance argument](radial-fermion-covariance.md#actual-conditional-covariance-row).

## Polar input

Put

\[
d=N^2-1,\quad n=9d,\quad
r=|X|,\quad W=\frac N2r^2,\quad
c=(2N)^{-1/2},\quad f_N=\sqrt{32Nd}.
\]

The radial half-density momentum and the normalized radial Majorana are

\[
p_r=-i\left(\partial_r+\frac{n-1}{2r}\right),
\qquad
U_\alpha=\frac{C_{X,\alpha}}{\sqrt W},
\qquad U_\alpha^2=1.
\]

On the punctured physical compact core the exact decomposition is

\[
\begin{aligned}
Q_\alpha&=cU_\alpha p_r+A_\alpha,
&\{A_\alpha,U_\alpha\}&=0,
&[A_\alpha,r]&=0,\\
A_\alpha&=A_{\mathrm{kin},\alpha}+\mathcal L_\alpha,
&\partial_rA_\alpha&=\frac{-A_\alpha+3\mathcal L_\alpha}{r}.
\end{aligned}
\tag{2}
\]

Here \(\mathcal L_\alpha\) is the quadratic-in-position part of the original supercharge. In particular \(16^{-1}\sum_\alpha\mathcal L_\alpha^2=V\). The exact physical square \(Q_\alpha^2=H_0\), with \(H_s=H_0+sW\), gives

\[
\boxed{
[H_s,U_\alpha]
=2ic\,\partial_rA_\alpha
=\frac{2ic}{r}(-A_\alpha+3\mathcal L_\alpha).}
\tag{3}
\]

No multiplication by \(U_\alpha\) is present on the right of (3). Such a factor appears when converting (3) to the reflected energy difference \(U_\alpha H_sU_\alpha-H_s\).

For a normalized physical core vector \(\Psi\) supported in \(r\ge r_0>0\), write

\[
h=\langle\Psi,H_0\Psi\rangle,
\qquad
a=\frac1{16}\sum_\alpha\|A_\alpha\Psi\|^2,
\qquad
x^2=\left\langle\Psi,\frac V{r^2}\Psi\right\rangle.
\]

The polar form estimate gives

\[
\begin{aligned}
\langle c^2p_r^2\rangle_\Psi
&\le h+\frac{10c^2}{r_0^2}
+\frac{3c\sqrt{f_N}}{\sqrt{r_0}},\\
a&\le2h+\frac{28c^2}{r_0^2}
+\frac{6c\sqrt{f_N}}{\sqrt{r_0}},\\
x&\le\frac{\sqrt a}{r_0}
+\frac{\sqrt{f_N}}{\sqrt{r_0}}
+\frac{2c}{r_0^2}.
\end{aligned}
\tag{4}
\]

These inequalities also hold for unnormalized vectors, with the scalar remainders multiplied by the appropriate norm or squared norm. Combining the last two lines, using the arithmetic-geometric mean inequality for the mixed remainder, yields the convenient bounds

\[
\boxed{
\begin{aligned}
\left\langle\frac V{r^2}\right\rangle_\Psi
&\le C\left[
\frac h{r_0^2}+\frac{f_N}{r_0}+\frac{c^2}{r_0^4}
\right],\\
\frac1{16}\sum_\alpha
\|[H_s,U_\alpha]\Psi\|^2
&\le Cc^2\left[
\frac h{r_0^2}+\frac{f_N}{r_0}+\frac{c^2}{r_0^4}
\right].
\end{aligned}}
\tag{5}
\]

For the second line use (3), \([A_\alpha,r]=0\), and \(r\ge r_0\). The proof retains the full \(A_\alpha\), including its transverse derivative and potential terms. Bounding those terms separately by the full kinetic expectation would lose the gain.

## Actual Gibbs localization

Fix a smooth function \(0\le\chi\le1\) that is zero on \((0,1]\) and one on \([2,\infty)\). Set

\[
r_0=\sqrt{2N}\,R,
\qquad
f_R(X)=\chi(r/r_0).
\tag{6}
\]

All expectations in the remainder of the note use

\[
\rho=Z_{N,\sqrt s}(\beta)^{-1}e^{-\beta H_s},
\qquad s,\beta>0.
\]

For every bounded smooth radial cutoff \(g\), the quadratic-form localization identity and \([\rho,H_s]=0\) imply

\[
\begin{aligned}
\langle gH_0g\rangle
&\le\langle gH_sg\rangle\\
&=\langle g^2H_s\rangle
+c^2\langle(g')^2\rangle\\
&\le\langle H_s\rangle+c^2\|g'\|_\infty^2,
\qquad 0\le g\le1.
\end{aligned}
\tag{7}
\]

The last inequality uses positivity of \(H_s\rho\), not a pointwise energy density. Thus (4)–(5), applied to each localized Gibbs eigenvector and summed, have their \(h\) replaced by \(\langle H_s\rangle+O_\chi(c^2/r_0^2)\).

There is also a direct estimate for the full kinetic form. Since \(H_0=T+V+\mathcal F\) and \(\|\mathcal F(X)\|\le f_Nr\), every bounded smooth real scalar \(g\) with bounded gradient satisfies

\[
\boxed{
\langle g(T+V)g\rangle
\le\langle g^2H_s\rangle
+c^2\langle|\nabla g|^2\rangle
+f_N\langle g^2r\rangle.}
\tag{7a}
\]

For \(g=f_R/r\), the first term is at most \(\langle H_s\rangle/r_0^2\), the second at most \(C_\chi c^2/r_0^4\), and the third at most \(f_N/r_0\). Consequently

\[
\boxed{
\frac1N\left\langle
\frac{f_R}{r}(T+V)\frac{f_R}{r}
\right\rangle
\le C_\chi\left[
\frac{u}{R^2}+\frac1R+\frac1{N^4R^4}
\right].}
\tag{7b}
\]

This controls all momentum directions. If a first-order expression uses \((f_R/r)P\) rather than \(P(f_R/r)\), the product rule and the same gradient term give

\[
\frac1{N^2}\sum_\mu
\left\|\frac{f_R}{r}P_\mu\right\|_\rho^2
\le C_\chi\left[
\frac{u}{R^2}+\frac1R+\frac1{N^4R^4}
\right].
\tag{7c}
\]

For example, use \(\sum_\mu\|gP_\mu\Psi\|^2\le2\sum_\mu\|P_\mu(g\Psi)\|^2+2\||\nabla g|\Psi\|^2\) and \(T=P^2/(2N)\). Thus the force estimate below does not require the polar square completion: it follows directly by dropping the nonnegative kinetic term from (7b). The polar argument supplies the stronger unweighted radial estimate (12) and the exact current and reflection structure.

Since \(V/W=2V/(Nr^2)\), the first estimate in (5) now gives

\[
\boxed{
\left\langle f_R^2\frac VW\right\rangle
\le C_\chi\left[
\frac{u}{R^2}+\frac1R+\frac1{N^4R^4}
\right].}
\tag{8}
\]

The conversions are \(\langle H_s\rangle/(Nr_0^2)=u/(2R^2)\), \(f_N/(Nr_0)=4\sqrt d/(NR)\le4/R\), and \(c^2/(Nr_0^4)=1/(8N^4R^4)\). Because \(f_R=1\) on \(w\ge4R^2\), this also proves the force term of (1).

The commutator with the radial cutoff is particularly simple in half-density variables:

\[
[H_s,f_R]
=-\frac iNf_R'p_r-\frac1{2N}f_R''.
\tag{9}
\]

This identity includes the radial measure term through \(p_r\); replacing it by \(-i\partial_r\) would create an additional dimension-dependent contribution. Choose an auxiliary smooth radial cutoff \(g_R\) supported in \(r\ge r_0/2\), equal to one on \(r\ge r_0\), and with \(|g_R'|\le C/r_0\). On the support of \(f_R'\),

\[
f_R'p_r\Psi=f_R'p_r(g_R\Psi).
\]

Consequently the first line of (4), together with (7), bounds the first term of (9) in thermal squared norm by

\[
\frac{C_\chi}{Nr_0^2}
\left[
\langle H_s\rangle+\frac{c^2}{r_0^2}
+\frac{c\sqrt{f_N}}{\sqrt{r_0}}
\right].
\tag{10}
\]

The second term contributes at most \(C_\chi/(N^2r_0^4)\). Finally, \(A_\alpha\) and \(\mathcal L_\alpha\) commute with \(f_R\), so (5) and (7) apply directly to \(f_R[H_s,U_\alpha]\). Combining

\[
[H_s,f_RU_\alpha]
=[H_s,f_R]U_\alpha+f_R[H_s,U_\alpha]
\]

with these estimates proves

\[
\boxed{
\frac1{16}\sum_\alpha
\left\langle[H_s,f_RU_\alpha]^\dagger
[H_s,f_RU_\alpha]\right\rangle
\le C_\chi\left[
\frac{u}{R^2}+\frac1R+\frac1{N^4R^4}
\right].}
\tag{11}
\]

At fixed positive mass, the established polynomial Gibbs moments and first-derivative estimates justify the finite-radius compact approximants. Equations (7) and (10) bound the resulting forms uniformly as the outer cutoff is removed. The commutator formula (3) then supplies thermal square integrability. No transport of the Gibbs state or change of Hamiltonian has occurred.

The same argument also controls the localized radial kinetic energy:

\[
\frac1{N^2}\langle f_Rc^2p_r^2f_R\rangle
\le u+C_\chi\left[
\frac1{N^2\sqrt R}+\frac1{N^4R^2}
\right].
\tag{12}
\]

For the geometric radial gradient energy, add

\[
\frac{(n-1)(n-3)}{8Nr^2}
\]

before taking the expectation. After normalization, its cost on this support is at most \(81/(16R^2)\). Thus the exterior geometric radial kinetic energy has a logarithmic thermal budget as well. Equation (12) is not an estimate of the full angular kinetic energy.

## Conditional covariance gain

Let \(p(X)\gamma_X\) be the actual fermion-valued position density, and let

\[
\mathsf M_X
=1-2\operatorname{Tr}_{\mathrm F}(\gamma_X\psi\psi^{\mathsf T}),
\qquad
U_\alpha=\sqrt2\,r_\alpha(X)^{\mathsf T}\psi.
\]

The bounded measurable test direction used in [radial fermion covariance](radial-fermion-covariance.md#actual-conditional-covariance-row) gives

\[
\mathbb E_\rho\bigl[f_R^2\|\mathsf M_Xr_\alpha\|\bigr]
\le\frac\beta2\|[H_s,f_RU_\alpha]\|_\rho.
\]

Every summand in (11) is nonnegative, so its average bounds each one up to the fixed factor sixteen. Therefore

\[
\boxed{
\mathbb E_\rho\bigl[f_R^2\|\mathsf M_Xr_\alpha\|\bigr]
\le C_\chi\beta\left[
\frac{\sqrt u}{R}+\frac1{\sqrt R}+\frac1{N^2R^2}
\right].}
\tag{13}
\]

The covariance row ranges over the entire fermion one-particle space. No derivative of the state-dependent test direction is taken. On a compact positive inverse-temperature interval, choose \(R^2=s^{-\delta}\), with any \(\delta>0\). The logarithmic energy bound then yields

\[
\mathbb E_\rho\bigl[f_R^2\|\mathsf M_Xr_\alpha\|\bigr]
\le C_{I,\chi}\left[
s^{\delta/2}\ell(s)^{1/2}+s^{\delta/4}
\right]\longrightarrow0,
\qquad \ell(s)=\log(e/s).
\tag{14}
\]

The former full-kinetic estimate required \(\delta>1/2\). Equation (14) removes that restriction.

## Improved source budget

Let \(b(X)=\zeta(X)X\), with \(|\zeta|\le1\), be any measurable equivariant source supported in

\[
w\ge s^{-\delta},
\qquad
v\ge\eta(s)w^2.
\tag{15}
\]

On this set \(\zeta^2w\le\eta^{-1}\zeta^2v/w\). Apply (8) with its exterior threshold reduced by a fixed factor, so the cutoff equals one throughout (15). For \(0<s\le1\) and \(\delta>0\),

\[
\boxed{
\frac{\langle W_b\rangle}{N^2}
=\langle\zeta^2w\rangle
\le C_I\eta(s)^{-1}
\left[s^\delta\ell(s)+s^{\delta/2}\right].}
\tag{16}
\]

For \(\eta(s)=s^\kappa\), this tends to zero whenever \(0<\kappa<\delta/2\). This conclusion holds for every positive \(\delta\). The earlier estimate based only on \(\langle V\rangle\) required \(\delta>1/2\) and \(\kappa<\delta-1/2\).

The actual weak Ward functional obeys

\[
\frac{|\mathcal K(b)|}{s}
\le\beta\sqrt{\langle w\rangle\langle\zeta^2w\rangle}.
\]

Using \(\langle w\rangle\le C_I\ell(s)/s\) and (16),

\[
\boxed{
\frac{|\mathcal K(b)|}{s}
\le C_I\eta(s)^{-1/2}
\left[
s^{-1/2+\delta/2}\ell(s)
+s^{-1/2+\delta/4}\ell(s)^{1/2}
\right].}
\tag{17}
\]

For the power threshold this is mass integrable whenever \(\kappa<1+\delta/2\), in particular throughout \(0<\kappa<\delta/2\). The omitted interior source \(w\le s^{-\delta}\) satisfies the already used bound

\[
\frac{|\mathcal K(\mathbf1_{\{w\le s^{-\delta}\}}X)|}{s}
\le C_Is^{-(1+\delta)/2}\ell(s)^{1/2},
\tag{18}
\]

which is integrable when \(\delta<1\). Thus any choice

\[
0<\delta<1,
\qquad 0<\kappa<\delta/2
\]

permits an actual source reduction to \(w>s^{-\delta}\), \(v/w^2<s^\kappa\), with a rank-uniform integrable complete-current error and vanishing discarded exterior radius weight. Indicators may be used because the Ward functional is continuous on measurable sources with finite second moment. Smooth approximants retain the same complete current in the weak limit.

## Remaining current weight

The exact polar current is

\[
J_\alpha=i[Q_\alpha,C_{X,\alpha}]
=\frac12+i\sqrt{2N}\,rA_\alpha U_\alpha,
\qquad
U_\alpha J_\alpha U_\alpha=1-J_\alpha.
\tag{19}
\]

This combines the Cartesian angular and scalar contact into one polar expression. Equations (11)–(14) control the radial Majorana and its full covariance row, but (19) retains the growing factor \(rA_\alpha\). An estimate of that unbounded signed correlation, or its temperature difference, does not follow from a bound on \(A_\alpha/r\). The actual finite-rank infrared current is already known to obstruct absolute mass integrability before temperature subtraction. The new result is the positive thermal force and radial-source estimate (1), together with the improved discarded-source budget (16)–(18); the prescribed planar signed-current limit remains open.
