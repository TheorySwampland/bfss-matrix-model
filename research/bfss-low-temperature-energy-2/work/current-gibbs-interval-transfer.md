# Current transfer to interval Gibbs states

The full ordinary supercharge current can be transferred to the exact physical Dirichlet interval Gibbs mixture, with a rank-vanishing error whose quotient by the squared mass is integrable. This requires an additional current second-moment estimate; it is not a consequence of the earlier radius-moment transfer alone.

For the mass-dependent intervals specified below,

\[
\boxed{
\sup_{\beta\in I}\frac{|j_N(\beta,s)-\overline j_N(\beta,s)|}{s}
\le C_I N^{-1/8}s^{-1/2}\log(e/s),
\qquad0<s\le1,
}
\tag{1}
\]

for all sufficiently large ranks. Here \(j_N\) is the original physical Gibbs current, while \(\overline j_N\) is the expectation of the same physical current operator in a mixture of exact Dirichlet interval Gibbs states. No supercharge Ward identity for the Dirichlet Hamiltonian is assumed.

The [entry](../ENTRY.md) was read in full. Inputs are [actual radial Gibbs localization](radial-gibbs-localization.md), the [global radial form comparison](global-radial-source-transport.md), and the [radius-moment IMS identity](radius-moment-gibbs-transfer.md). The Markdown style skill is applied. The new deduction has not undergone independent review.

## Physical current and reflection form

Fix one spinor index, and put

\[
H=H_s=Q^2+sW,\qquad
M=\sqrt W,\qquad y=\frac MN,\qquad
C=MU,\qquad J=i[Q,C],
\]

\[
U^2=1,\qquad [M,U]=0,\qquad
[Q,M]=-\frac i2U,\qquad
\epsilon_N=C_0(N^2-1)^{1/3}.
\tag{2}
\]

In the physical radial decomposition,

\[
Q=cUp_r+A_\alpha,\qquad
H=T_{\rm rad}+B_N(y)+sW,
\qquad
B_N=A_\alpha^2-icU A_\alpha',
\]

where the prime in this formula denotes the original \(r\) derivative. The established global comparison gives

\[
T_{\rm rad}\preceq H_0+\epsilon_N,
\qquad
\mathfrak M_N:=\frac1{16}\sum_\alpha A_\alpha^2
\preceq5(H_0+\epsilon_N).
\tag{3}
\]

Each positive square is at most \(16\mathfrak M_N\). Since \(U\) commutes with the radial kinetic operator and scalar regulator, while \(UA_\alpha U=-A_\alpha\),

\[
UHU=2T_{\rm rad}+2A_\alpha^2+2sW-H.
\]

Therefore, on the physical form domain,

\[
\boxed{UHU\preceq C(H+\epsilon_N).}
\tag{4}
\]

The precise numerical constant is immaterial here. This form estimate retains the complete angular operator and original fermion interaction.

For any physical Dirichlet radius interval \(I\), write \(H_I\) for the form restriction. Both \(U\) and radial multiplication preserve the interval form domain. Restricting (3)–(4) gives the same estimate with \(H_I\), with constants independent of the interval and its endpoints. In particular, no eigenvector of \(H_I\) is assumed to remain in its operator domain after application of \(Q\).

## Current second moment

For a physical core vector \(\psi\),

\[
\|J\psi\|^2
\le2\|QC\psi\|^2+2\|CQ\psi\|^2.
\tag{5}
\]

The first term is bounded, using (4), by

\[
\begin{aligned}
\|QC\psi\|^2
&\le\langle C\psi,H C\psi\rangle\\
&=\langle M\psi,UHU M\psi\rangle\\
&\le C\langle M\psi,H M\psi\rangle
+C\epsilon_N\langle\psi,W\psi\rangle.
\end{aligned}
\]

For the second term, \(U\) commutes with \(M\), so

\[
\|CQ\psi\|=\|MQ\psi\|,
\qquad
MQ\psi=QM\psi+\frac i2U\psi.
\]

Consequently

\[
\|CQ\psi\|^2
\le2\langle M\psi,H M\psi\rangle+\frac12\|\psi\|^2.
\]

Together these prove

\[
\boxed{
J^2\preceq C MHM+C\epsilon_N W+C.}
\tag{6}
\]

This is a quadratic-form inequality. Exactly the same proof holds on a Dirichlet interval with \(H_I\): the vectors \(M\psi\) and \(C\psi\) still satisfy its form boundary condition, and \(\|Q\phi\|^2\) is the restricted massless physical form for such vectors. There is no use of an operator identity \(Q^2=H_{0,I}\) with a self-adjoint Dirichlet supercharge.

The scalar IMS contact gives, in either the full or interval Gibbs state,

\[
\langle MHM\rangle=\langle HW\rangle+\frac14,
\qquad
s\langle W^2\rangle\le\langle HW\rangle+\frac14.
\tag{7}
\]

The \(H\) in (7) denotes the appropriate full or interval Hamiltonian. Thus, with \(h=H/N^2\) and \(w=W/N^2\),

\[
\sqrt{\langle w^2\rangle}
\le\frac{\sqrt{\langle h^2\rangle}}s
+\frac1{2N^2\sqrt s},
\]

\[
\boxed{
\left\langle\left(\frac J{N^2}\right)^2\right\rangle
\le C\sqrt{\langle h^2\rangle\langle w^2\rangle}
+C\frac{\epsilon_N}{N^2}\langle w\rangle+\frac C{N^4}.}
\tag{8}
\]

For the original Gibbs state the actual energy hierarchy immediately implies

\[
\boxed{
\left\langle\left(\frac J{N^2}\right)^2\right\rangle_\rho
\le C_I\frac{\ell(s)^2}s,
\qquad \ell(s)=\log(e/s).}
\tag{9}
\]

The next step proves the same estimate for the interval mixture without introducing a cell-width contribution to its radius tail.

## Mixture energy hierarchy

Let \(\delta>0\), \(0<\varepsilon<1/4\), and use the exact shifted-interval construction from the localization note. For its local Hamiltonians and partition functions write

\[
H_j(t),\qquad Z_j(t;\beta)=\operatorname{Tr}e^{-\beta H_j(t)},
\qquad
\overline Z(\beta)=\int\sum_j Z_j(t;\beta)\,d\nu(t),
\]

\[
\overline\gamma_\beta
=\frac1{\overline Z(\beta)}
\int\sum_j e^{-\beta H_j(t)}\,d\nu(t).
\tag{10}
\]

At a fixed physical mass the intervals and shift measure are independent of \(\beta\). The partition bracket is

\[
e^{-\beta\Delta}Z(\beta)\le\overline Z(\beta)
\le(1+2\varepsilon)Z(\beta),
\qquad
\Delta=\frac{C_\vartheta}{4N^2\varepsilon\delta^2}.
\tag{11}
\]

Define positive local-energy moments in the mixture by

\[
\overline{\mathcal M}_q
=\frac1{\overline Z(\beta)}
\int\sum_j
\operatorname{Tr}\left[
\left(\frac{H_j(t)}{N^2}\right)^q e^{-\beta H_j(t)}
\right]d\nu(t).
\tag{12}
\]

These are moments of the local energy spectrum with the mixture weights. They are not defined by replacing every \(H_j\) inside (12) by a power of the full Hamiltonian.

If \(\Delta\le C\varepsilon\), then (11) gives

\[
\frac{\overline Z(\beta/2)}{\overline Z(\beta)}
\le(1+2\varepsilon)e^{\beta\Delta}
\frac{Z(\beta/2)}{Z(\beta)}.
\tag{13}
\]

The actual logarithmic energy bound on an expanded positive temperature interval bounds the logarithm of the right side by \(C_I N^2\ell(s)\). Exponential Markov inequality for the positive mixture spectral measure, exactly as for the original energy hierarchy, therefore proves

\[
\boxed{
\overline{\mathcal M}_q\le C_{q,I}\ell(s)^q,
\qquad q\ge0.}
\tag{14}
\]

The constants do not depend on the mesh \(\delta\), provided \(\Delta\le C\varepsilon\). In particular the intervals may grow with decreasing mass.

Sum the interval version of (7) with the mixture weights and use Cauchy–Schwarz in that positive mixture. This gives

\[
\sqrt{\langle w^2\rangle_{\overline\gamma}}
\le\frac{\sqrt{\overline{\mathcal M}_2}}s
+\frac1{2N^2\sqrt s},
\qquad
\langle w\rangle_{\overline\gamma}
\le\frac{\overline{\mathcal M}_1}s.
\]

Now sum (8) in the same manner. Equations (14) and \(\epsilon_N/N^2\le C\) imply

\[
\boxed{
\left\langle\left(\frac J{N^2}\right)^2\right\rangle_{\overline\gamma}
\le C_I\frac{\ell(s)^2}s.}
\tag{15}
\]

Thus the same current tail estimate holds in both states, independently of the interval width. This avoids the \(\delta^2\) contribution obtained by a cell-supremum bound on the radius.

## Trace interpolation and mass choice

The current \(J\) has a self-adjoint angular realization at each radius:

\[
J-\frac12=\frac{ir}{c}A_\alpha U,
\qquad (iA_\alpha U)^\dagger=iA_\alpha U.
\]

Its radial direct integral defines the same physical current used in (5)–(9). For any two density operators \(\rho,\sigma\) with the finite second moments at issue, their spectral probability laws for \(J/N^2\) satisfy

\[
\left|\operatorname{Tr}\left[(\rho-\sigma)\frac J{N^2}\right]\right|
\le\|\rho-\sigma\|_1^{1/2}
\left[
\operatorname{Tr}\left((\rho+\sigma)\left(\frac J{N^2}\right)^2\right)
\right]^{1/2}.
\tag{16}
\]

This is Cauchy–Schwarz for the signed difference of those spectral measures. It does not assume that either density commutes with \(J\).

The localization theorem gives, when \(\Delta\le C\varepsilon\),

\[
\|\rho-\overline\gamma\|_1\le C_I\sqrt\varepsilon.
\]

Combining (9), (15), and (16) proves

\[
\boxed{
\left|\frac{\langle J\rangle_\rho-
\langle J\rangle_{\overline\gamma}}{N^2}\right|
\le C_I\varepsilon^{1/4}\frac{\ell(s)}{\sqrt s}.}
\tag{17}
\]

Choose a stronger mass dependence than in the radius-only transfer:

\[
\boxed{
\varepsilon_{N,s}=N^{-1/2}s^4,
\qquad \delta_{N,s}=N^{-1/2}s^{-4},
\qquad \varepsilon_{N,s}\delta_{N,s}=N^{-1}.}
\tag{18}
\]

For sufficiently large \(N\), \(\varepsilon_{N,s}<1/4\) uniformly on \(0<s\le1\). The IMS cost is

\[
\Delta=\frac{C_\vartheta}{4}N^{-1/2}s^4
=\frac{C_\vartheta}{4}\varepsilon_{N,s}.
\tag{19}
\]

Thus (17), divided by \(s\), becomes

\[
\boxed{
\frac1s\left|\frac{\langle J\rangle_\rho-
\langle J\rangle_{\overline\gamma}}{N^2}\right|
\le C_I N^{-1/8}s^{-1/2}\ell(s).}
\tag{20}
\]

The mesh is large at very small mass for a fixed rank. This is allowed: at every fixed positive mass it still tends to zero in the required first rank limit. The energy hierarchy in (14) is what permits this choice without an uncontrolled cell-width tail.

All estimates are uniform over the sixteen spinor indices. Define

\[
j_N(\beta,s)=\frac1{16N^2}\sum_\alpha\langle J_\alpha\rangle_\rho,
\qquad
\overline j_N(\beta,s)
=\frac1{16N^2}\sum_\alpha\langle J_\alpha\rangle_{\overline\gamma}.
\tag{21}
\]

Equation (20) proves (1) and therefore

\[
\boxed{
\int_0^1\sup_{\beta\in I}
\frac{|j_N(\beta,s)-\overline j_N(\beta,s)|}{s}\,ds
\le C_I N^{-1/8}.}
\tag{22}
\]

The same bound, with a factor absorbed into \(C_I\), controls the error in the signed difference between any two temperatures in \(I\), uniformly as the lower mass cutoff tends to zero.

## Exact scope

The observable in \(\overline j_N\) is the original angular current \(i[Q_\alpha,C_\alpha]\). It is evaluated in the exact interval Gibbs states. Equation (22) does not assert an interval identity \(\overline j_N=\beta s\langle w\rangle_{\overline\gamma}\); a Dirichlet boundary can obstruct the original supercharge intertwining argument.

Nor are the interval angular Gibbs states frozen at a single radius. A subsequent application of a fixed-radius current theorem would need its own comparison, or an argument retaining the interval radial kinetic term. The result here supplies the previously missing direct current transfer, with its unbounded observable and mass-integrated error both controlled.
