# Radius moment transfer to interval Gibbs states

The exact radial Gibbs localization also transfers the unbounded scalar-mass response, with an error integrable at zero mass and vanishing with rank. A mass-dependent interval mesh makes the localization error decrease as the infrared regulator decreases. The actual second energy moment controls the fourth radius moment, and heat compression gives the corresponding moment bound for the interval Gibbs mixture.

For \(w=W/N^2\), the resulting actual-state estimate is

\[
\boxed{
\sup_{\beta\in I}
\left|\langle w\rangle_{\rho_{N,\beta,s}}
-\langle w\rangle_{\overline\gamma_{N,\beta,s}}\right|
\le C_I N^{-1/8}s^{-7/8}\log(e/s),
\qquad 0<s\le1,
}
\tag{1}
\]

for all sufficiently large \(N\). The state \(\overline\gamma\) is a normalized mixture of Gibbs states of the exact physical Dirichlet radius intervals. Its full angular and fermionic interaction is unchanged. In particular the error in the signed two-temperature mass response has an \(L^1(ds)\) norm of order \(N^{-1/8}\), uniformly as the lower mass cutoff tends to zero.

The [entry](../ENTRY.md) was read in full. Inputs are [actual radial Gibbs localization](radial-gibbs-localization.md), the [positive energy hierarchy](weighted-crowding.md#positive-energy-weight), and the [exact radial contact](band-limited-radius-transport.md#thermal-spectral-convention). The Markdown style skill is applied. The new deduction has not undergone independent review.

## Actual fourth radius moment

Set

\[
H=H_s=H_0+sW,\qquad
M=\sqrt W,\qquad
y=\frac MN,\qquad w=y^2,\qquad h=\frac H{N^2}.
\tag{2}
\]

The exact radial kinetic contact is

\[
[M,[H,M]]=\frac12.
\]

Equivalently, as quadratic forms,

\[
MHM=\frac12\{W,H\}+\frac14.
\tag{3}
\]

Since \(H\succeq sW\), the ordinary thermal expectation of (3) gives

\[
\boxed{s\langle W^2\rangle\le\langle HW\rangle+\frac14.}
\tag{4}
\]

The expectation \(\langle HW\rangle\) is real and nonnegative: in the energy basis it is the sum of \(E_n\langle n|W|n\rangle\) with Gibbs weights. Thermal Cauchy–Schwarz implies

\[
\langle HW\rangle
\le\sqrt{\langle H^2\rangle\langle W^2\rangle}.
\]

Solving the resulting scalar quadratic inequality proves

\[
\boxed{
\sqrt{\langle y^4\rangle_\rho}
\le\frac{\sqrt{\langle h^2\rangle_\rho}}s
+\frac1{2N^2\sqrt s}.}
\tag{5}
\]

The established energy hierarchy gives \(\langle h^2\rangle\le C_I\ell(s)^2\), where \(\ell(s)=\log(e/s)\). Consequently

\[
\boxed{
\sup_{\beta\in I}\sqrt{\langle y^4\rangle_\rho}
\le C_I\frac{\ell(s)}s,
\qquad N\ge2,\quad0<s\le1.}
\tag{6}
\]

This uses the actual positive-mass Gibbs state. It does not infer \(W^2\preceq H^2/s^2\), which would be invalid without commutation. Equation (4) supplies the needed replacement.

The polynomial position and energy moments are already finite at fixed positive mass. Alternatively, (3)–(5) follow by radial cutoffs, the scalar IMS identity, and monotone removal of the moment cutoff. The same physical Friedrichs realization is used throughout.

## Interval mixture moment

Use the shifted smooth partition from the localization note, with mesh \(\delta>0\), overlap \(0<\varepsilon<1/4\), and interval length at most

\[
L=(1+2\varepsilon)\delta\le\frac32\delta.
\]

For the exact interval Hamiltonians \(H_j(t)\), write

\[
Z_j(t)=\operatorname{Tr}e^{-\beta H_j(t)},\qquad
\overline Z=\int\sum_jZ_j(t)\,d\nu(t),
\]

\[
\overline\gamma
=\frac1{\overline Z}\int\sum_j e^{-\beta H_j(t)}\,d\nu(t),
\qquad d\nu(t)=\frac{dt}{\delta},\quad0\le t<\delta.
\tag{7}
\]

All interval operators are extended by zero to the full physical Hilbert space. Let \(P_j(t)\) be the position projection onto the interval. The two exact inputs are

\[
Z_j(t)\le\operatorname{Tr}(P_j(t)e^{-\beta H}),
\qquad
\int\sum_j\mathbf1_{I_j(t)}(y)\,d\nu(t)=1+2\varepsilon.
\tag{8}
\]

For any \(y\in I_j(t)\), every point of that interval is at most \(y+L\). Therefore

\[
\begin{aligned}
\overline Z\langle y^4\rangle_{\overline\gamma}
&\le\int\sum_j\left(\sup_{I_j(t)}y^4\right)Z_j(t)\,d\nu(t)\\
&\le Z(1+2\varepsilon)\langle(y+L)^4\rangle_\rho.
\end{aligned}
\tag{9}
\]

This is an estimate of a positive radius moment, not an operator ordering between two heat operators. The elementary inequality \((a+b)^4\le8(a^4+b^4)\) gives

\[
\boxed{
\langle y^4\rangle_{\overline\gamma}
\le8(1+2\varepsilon)\frac Z{\overline Z}
\left(\langle y^4\rangle_\rho+L^4\right).}
\tag{10}
\]

The localization partition bracket is

\[
e^{-\beta\Delta}\le\frac{\overline Z}Z\le1+2\varepsilon,
\qquad
\Delta=\frac{C_\vartheta}{4N^2\varepsilon\delta^2}.
\tag{11}
\]

Thus if \(\beta\Delta\) is bounded, (6) and (10) imply

\[
\boxed{
\sqrt{\langle y^4\rangle_\rho+
\langle y^4\rangle_{\overline\gamma}}
\le C_I\left[\frac{\ell(s)}s+\delta^2\right].}
\tag{12}
\]

In particular the interval replacement has the radius tail control needed below. Trace-norm approximation alone was not used to assert that control.

## From trace distance to the unbounded response

Let \(\mu_\rho\) and \(\mu_{\overline\gamma}\) be the ordinary probability laws of the multiplication observable \(y\) in the two states. Their total variation mass satisfies

\[
\int|d\mu_\rho-d\mu_{\overline\gamma}|
\le\|\rho-\overline\gamma\|_1=:T.
\]

Cauchy–Schwarz for this signed measure gives

\[
\begin{aligned}
\left|\langle y^2\rangle_\rho-
\langle y^2\rangle_{\overline\gamma}\right|
&\le\left(\int|d\mu_\rho-d\mu_{\overline\gamma}|\right)^{1/2}
\left(\int y^4|d\mu_\rho-d\mu_{\overline\gamma}|\right)^{1/2}\\
&\le\sqrt T\,
\sqrt{\langle y^4\rangle_\rho+
\langle y^4\rangle_{\overline\gamma}}.
\end{aligned}
\tag{13}
\]

The actual localization theorem bounds

\[
T\le\sqrt{2\beta\Delta}
+\sqrt{2\log(1+2\varepsilon)+2\beta\Delta}.
\tag{14}
\]

Whenever \(\Delta\le C\varepsilon\) and \(\varepsilon<1/4\), equations (12)–(14) prove

\[
\boxed{
\left|\langle w\rangle_\rho-
\langle w\rangle_{\overline\gamma}\right|
\le C_I\varepsilon^{1/4}
\left[\frac{\ell(s)}s+\delta^2\right].}
\tag{15}
\]

This argument only uses classical radius laws after their total variation has been bounded by the quantum trace distance. It requires no commutation between the two density operators.

## Mass-dependent mesh

For \(0<s\le1\), choose

\[
\boxed{
\delta_{N,s}=\frac1{\sqrt{Ns}},\qquad
\varepsilon_{N,s}=\sqrt{\frac sN},\qquad
\varepsilon_{N,s}\delta_{N,s}=\frac1N.}
\tag{16}
\]

For sufficiently large \(N\), the overlap parameter is less than \(1/4\) for every mass in this interval. The transition width is exactly \(N^{-1}\), while the mesh is a fraction \(N^{-1/2}\) of the infrared radius scale \(s^{-1/2}\). At each fixed positive mass the mesh tends to zero with rank.

Equation (11) becomes

\[
\Delta=\frac{C_\vartheta}{4}\sqrt{\frac sN}
=\frac{C_\vartheta}{4}\varepsilon_{N,s}.
\tag{17}
\]

Thus (15) gives

\[
\begin{aligned}
\left|\langle w\rangle_\rho-
\langle w\rangle_{\overline\gamma}\right|
&\le C_I N^{-1/8}s^{1/8}
\left[\frac{\ell(s)}s+\frac1{Ns}\right]\\
&\le C_I N^{-1/8}s^{-7/8}\ell(s),
\end{aligned}
\tag{18}
\]

which is (1). All constants are uniform on the chosen compact positive inverse-temperature interval. No rank limit has been used in deriving this finite-rank inequality.

Since

\[
\int_0^1s^{-7/8}\log(e/s)\,ds=72,
\]

we obtain the rank-vanishing integrated transfer

\[
\boxed{
\int_0^1\sup_{\beta\in I}
\left|\langle w\rangle_\rho-
\langle w\rangle_{\overline\gamma}\right|\,ds
\le C_I N^{-1/8}.}
\tag{19}
\]

In particular, for \(\beta,\beta_*\in I\), define the actual and interval-mixture signed responses by

\[
\mathcal S_N(s)
=\beta\langle w\rangle_{\rho_{\beta,s}}
-\beta_*\langle w\rangle_{\rho_{\beta_*,s}},
\]

\[
\overline{\mathcal S}_N(s)
=\beta\langle w\rangle_{\overline\gamma_{\beta,s}}
-\beta_*\langle w\rangle_{\overline\gamma_{\beta_*,s}}.
\tag{20}
\]

The same mass-dependent intervals are used at both temperatures. Equation (19) implies

\[
\boxed{
\int_0^1|\mathcal S_N(s)-\overline{\mathcal S}_N(s)|\,ds
\le C_I N^{-1/8}.}
\tag{21}
\]

The bound is uniform under replacement of the integration domain by any positive-cutoff interval. It does not assert that either response separately has an integrable limit at zero mass. It transfers precisely that remaining cancellation problem to the exact interval Gibbs family.

## Partition derivative distinction

Both the cell width and the shift averaging depend on \(s\) in (16). Therefore the identity

\[
\partial_s\left(N^{-2}\log\overline Z\right)
=-\beta\langle w\rangle_{\overline\gamma}
\]

is not assumed. It would omit the variation of the Dirichlet domains and of the averaging measure.

For an exact weak accounting, put

\[
F_N(\beta,s)=\frac1{N^2}\log Z(\beta,s),\qquad
\overline F_N(\beta,s)=\frac1{N^2}\log\overline Z(\beta,s),
\qquad E_N=\overline F_N-F_N.
\]

The partition bracket and (17) imply

\[
\boxed{|E_N(\beta,s)|\le C_I N^{-5/2}\sqrt s.}
\tag{22}
\]

The distribution that records the moving-domain contribution is exactly

\[
\boxed{
\partial_s\overline F_N
+\beta\langle w\rangle_{\overline\gamma}
=\partial_s E_N
+\beta\left(\langle w\rangle_{\overline\gamma}
-\langle w\rangle_\rho\right).}
\tag{23}
\]

This uses only the true identity \(\partial_sF_N=-\beta\langle w\rangle_\rho\). Over any \(0<a<b\le1\), the integral of the left side of (23), interpreted by its displayed endpoint primitive, is bounded in absolute value by

\[
2C_I N^{-5/2}+C_I N^{-1/8}.
\tag{24}
\]

Thus the moving-domain term is controlled after mass integration, without claiming a pointwise shape derivative estimate or deleting it from the formula. The same statement holds for a signed difference of the two temperatures.

The unresolved quantity is now the signed radius response of the physical interval Gibbs family in (20). The angular operator inside each interval still contains the full BFSS commutator potential, fermionic coupling, gauge constraint and centrifugal term. Neither (21) nor the partition bracket evaluates its temperature dependence. An angular or gauge cancellation is still required for the original infrared and low-temperature claim.
