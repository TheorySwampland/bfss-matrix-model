# Spatial radial charge completion and its annular limit

## Result and scope

A variable radial completion of the original physical charge retains the radial kinetic energy, angular kinetic energy, actual quartic potential and actual Yukawa multiplier in one exact identity. After the radial half-density change, the dimension-dependent derivative term cancels exactly. The remaining signed Clifford term can be paid with a chosen fraction of the actual quartic potential, leaving an explicit error of order $h^2$ for uniformly controlled interpolation functions.

The identity applies directly to compact radial localizations of a global exact point eigenvector. Its coefficients may depend on rank, and the annulus may extend to $\log(eN)$ or beyond; the displayed derivative bounds, rather than an implicit fixed-radius constant, govern the error. It supplies a spatial inequality beyond the scalar mean and entropy relaxation of [the actual-capacity note](core-retained-capacity.md).

A concrete radial comparison shows why this alone does not enlarge the limiting forbidden radius. It retains the full scalar radial kinetic term and exact quartic/linear homogeneity, obeys the same Yukawa norm envelope, and has a zero-energy ground state concentrated at any prescribed radius strictly above the balanced threshold. Its ordinary Dirichlet annular restriction has an exponentially small eigenvalue. This is an obstruction to an inference using those scalar radial data, not a BFSS state or a counterexample to the original problem. The missing information is the actual angular realization and variation of the fermion state. These batch-99 conclusions await independent review.

## Actual charge and its radial product rule

Use the original native normalization on physical form vectors:

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad n=9d,\qquad r=|y|,\\
L_N=-h^2\Delta+2U+2\Phi\ge0,\qquad
\mathsf Q_\alpha=\mathsf K_\alpha+\mathsf P_\alpha,
\qquad \alpha=1,\ldots,16.
\end{gathered}
\tag{1}
$$

The free charge is $\mathsf K_\alpha=-ih\sum_j\Gamma_{\alpha j}\partial_j$. Put $\mathsf R_\alpha=\sum_j y_j\Gamma_{\alpha j}$, which includes the full radius. The accepted physical charge identities give

$$
\begin{gathered}
\mathsf K_\alpha^2=-h^2\Delta,\qquad
\mathsf P_\alpha^2=2U I,\qquad
\{\mathsf K_\alpha,\mathsf P_\alpha\}=2\Phi,\\
\mathsf R_\alpha^2=r^2 I,\qquad
\{\mathsf R_\alpha,\mathsf P_\alpha\}=0,\qquad
[\mathsf K_\alpha,f(r)]=-ihf'(r)\mathsf R_\alpha/r.
\end{gathered}
\tag{2}
$$

The first anticommutator is understood on the physical input, where its gauge term vanishes. The radial anticommutator is the same Clifford orthogonality used in the [actual polar charge convention](core-angular-transfer.md#convention). In particular

$$
\mathsf C_\alpha:=i\mathsf R_\alpha\mathsf P_\alpha
=\mathsf C_\alpha^*,\qquad
\mathsf C_\alpha^2=2r^2U I,\qquad
\overline{\mathsf C}:=\frac1{16}\sum_\alpha\mathsf C_\alpha,
\qquad \|\overline{\mathsf C}(y)\|\le r\sqrt{2U(y)}.
\tag{3}
$$

Let $s\in C^2$ and $b\in C^1$ be real radial functions on an annulus. No normalization of these functions is needed for the following identity. Define the full output column

$$
\mathsf D_\alpha\psi
:=\mathsf K_\alpha(s\psi)+b\mathsf P_\alpha\psi,
\qquad w:=1-s^2,\qquad J:=bs'-sb'.
\tag{4}
$$

The order $\mathsf K_\alpha(s\psi)$ matters. The product rule in (2), followed by integration by parts, gives

$$
\begin{aligned}
\|\mathsf D_\alpha\psi\|^2
={}&h^2\int s^2|\nabla\psi|^2
+\left\langle\psi,
\left[2b^2U+2sb\Phi-h^2s\Delta s
+hJ\frac{\mathsf C_\alpha}{r}\right]\psi\right\rangle.
\end{aligned}
\tag{5}
$$

For clarity, the cross operator before integration is

$$
\begin{aligned}
s\mathsf K_\alpha b\mathsf P_\alpha
+b\mathsf P_\alpha\mathsf K_\alpha s
&=sb\{\mathsf K_\alpha,\mathsf P_\alpha\}
+s[\mathsf K_\alpha,b]\mathsf P_\alpha
+b\mathsf P_\alpha[\mathsf K_\alpha,s]\\
&=2sb\Phi+h(bs'-sb')\mathsf C_\alpha/r.
\end{aligned}
\tag{6}
$$

All identities first hold on compact smooth physical vectors in the annulus. A pre-existing constant color projection may restrict the input; the output in (4) remains in the full physical Fock target. Thus no discarded color column is omitted. Scalar radial multiplication preserves the input projection and physical condition. Zero extension and ordinary fixed-rank form approximation give the same statements on irregular retained Dirichlet domains; no self-adjoint Dirichlet charge is asserted.

## Exact cancellation in polar coordinates

Set $u(r,\omega)=r^{(n-1)/2}\psi(r,\omega)$ and

$$
\gamma_h:=\frac{h^2(n-1)(n-3)}4
=\frac{(9-h)(9-3h)}4.
\tag{7}
$$

Averaging (5), subtracting it from the original form, and making the half-density change proves the exact spatial identity

$$
\boxed{
\begin{aligned}
q_L[\psi]
={}&\frac1{16}\sum_\alpha\|\mathsf D_\alpha\psi\|^2\\
&+h^2\int w\left(\|\partial_r u\|^2
+r^{-2}\|\nabla_{\mathbb S}u\|^2\right)\,dr\\
&+\int\left\langle u,
\left[
\frac{\gamma_hw}{r^2}
+2(1-b^2)U+2(1-sb)\Phi
+h^2ss''-hJ\frac{\overline{\mathsf C}}r
\right]u\right\rangle\,dr.
\end{aligned}
}
\tag{8}
$$

Angular inner products and integrals are implicit. The cancellation follows from the weighted radial kinetic formula

$$
\int w|\partial_r\psi|^2r^{n-1}\,dr
=\int\left[
w|u'|^2+
\left(\frac{(n-1)(n-3)w}{4r^2}
+\frac{(n-1)w'}{2r}\right)|u|^2
\right]dr.
\tag{9}
$$

Since $w'=-2ss'$ and $\Delta s=s''+(n-1)s'/r$, the term $-h^2(n-1)ss'/r$ from (9) cancels the corresponding positive term in $h^2s\Delta s$. Only $h^2ss''$ remains. Bounding the Cartesian divergence term separately before changing coordinates would lose this cancellation and introduce an unnecessary error of order $h$.

For $|s|\le1$, the remaining radial and angular kinetic terms in (8) are nonnegative. The matrix multiplier can be retained exactly. If a scalar lower form is desired, use the original $\|\Phi(y)\|\le4\sqrt2r$ and (3) to replace it by

$$
\frac{\gamma_h(1-s^2)}{r^2}
+2(1-b^2)U
-8\sqrt2r|1-sb|
+h^2ss''-h|J|\sqrt{2U}.
\tag{10}
$$

The quartic term has not been replaced by its supremum. If $b^2<1$ and $0<\eta<1$, completing a scalar square gives the sharper useful version

$$
\begin{aligned}
2(1-b^2)U-h|J|\sqrt{2U}
\ge{}&2(1-\eta)(1-b^2)U
-\frac{h^2J^2}{4\eta(1-b^2)}.
\end{aligned}
\tag{11}
$$

Thus a fixed fraction of the actual quartic remains, and the scalar error is exactly $h^2[ss''-J^2/(4\eta(1-b^2))]$. Uniform rank control requires only control of these displayed coefficients. When $b$ is proportional to $s$, $J=0$ and the signed Clifford error vanishes identically. This special choice does not automatically give a positive remaining potential.

## An exact global point witness in the identity

Let $\Psi_N$ be a normalized global exact physical eigenvector with native eigenvalue $\varepsilon_N\ge0$, and let $\chi_N(r)$ be a compactly supported radial Lipschitz multiplier in an annulus. No global radial moment of $\Psi_N$ is assumed. The actual scalar IMS identity gives

$$
q_L[\chi_N\Psi_N]
=\varepsilon_N\|\chi_N\Psi_N\|^2
+h^2\|\chi_N'\Psi_N\|^2.
\tag{12}
$$

Insert $\psi=\chi_N\Psi_N$ into (8). Its full charge-column term, weighted radial derivative and angular derivative then share precisely the right side of (12), with the signed multiplier in (8) retained. In particular, suppose $0\le s\le1$, $b^2<1$, and the scalar expression

$$
\mathcal W_N(y):=
\frac{\gamma_h(1-s^2)}{r^2}
+2(1-\eta)(1-b^2)U
-8\sqrt2r|1-sb|
+h^2\left[ss''-\frac{J^2}{4\eta(1-b^2)}\right]
\tag{13}
$$

is bounded below by $g_N>\varepsilon_N$ throughout the support of $\chi_N$. Dropping only nonnegative terms yields the actual occupation estimate

$$
\boxed{
(g_N-\varepsilon_N)\|\chi_N\Psi_N\|^2
\le h^2\|\chi_N'\Psi_N\|^2.
}
\tag{14}
$$

The functions and support in (12)--(14) may depend on $N$. Consequently this interface applies, for example, on $1.3<r\le\log(eN)$, with its exact derivative and potential costs. It supplies no positive $g_N$ on that whole annulus without further information about $U$, $\Phi$ or $\overline{\mathsf C}$.

For a general form source, one may instead insert each scalar localization directly into (8) and pay its ordinary IMS error. Equation (12) is the stronger exact-eigenvector version. No global-to-Dirichlet spectral identification or radial mass capture is used.

## What the envelope alone can provide

The spatial identity gives a useful precise boundary for a potential-free specialization. Suppose the nonnegative quartic in (11) is discarded and the coefficients are locally constant. For $0\le s,b\le1$, the leading scalar term is

$$
\mathcal V_{s,b}(r)
=\kappa_h(r)(1-s^2)-2A(r)(1-sb),\qquad
\kappa_h(r)=\gamma_h/r^2,\quad A(r)=4\sqrt2r.
\tag{15}
$$

Its supremum over these coefficients, allowing $b\uparrow1$, is

$$
\sup_{0\le s,b\le1}\mathcal V_{s,b}(r)
=\frac{(\kappa_h(r)-A(r))_+^2}{\kappa_h(r)}.
\tag{16}
$$

Indeed the expression increases with $b$, and at $b=1$ its maximizer is $s=\min\{A/\kappa_h,1\}$. For $r^3\ge\gamma_h/(4\sqrt2)$ every such leading term is nonpositive. This calculation does not optimize the actual retained quartic or signed Clifford term. It shows exactly why merely allowing smooth radial interpolation and then discarding those data cannot produce a new positive classical barrier in the remaining annulus. The limiting radius is the already established [balanced threshold](core-balanced-barrier.md).

## A radial comparison with an annular near-zero level

The preceding limitation is not only a pointwise optimization issue. The full radial derivative and exact quartic/linear homogeneity admit a comparison with an actual low annular eigenvalue. Define

$$
a_h:=\frac{9-h}{2},\qquad
\lambda_h:=\frac{a_h}{r_0^3},\qquad
\mathcal A_h:=h\partial_r-\frac{a_h}{r}+\lambda_h r^2.
\tag{17}
$$

On $L^2((0,\infty),dr)$, its nonnegative Friedrichs square is

$$
\begin{aligned}
\mathcal L_h^{\rm mod}
=\mathcal A_h^*\mathcal A_h
={}&-h^2\partial_r^2+\frac{\gamma_h}{r^2}
+\lambda_h^2r^4-2\lambda_h(a_h+h)r,\\
U_{\rm mod}(r)&=\frac12\lambda_h^2r^4,\qquad
\Phi_{\rm mod}(r)=-\lambda_h(a_h+h)r.
\end{aligned}
\tag{18}
$$

Here $a_h(a_h-h)=\gamma_h$, so the centrifugal coefficient is exactly that of the scalar angular-zero sector of the original $9d$-dimensional Laplacian. The quartic is nonnegative, and the field obeys the same norm envelope whenever

$$
\lambda_h(a_h+h)\le4\sqrt2
\quad\Longleftrightarrow\quad
r_0^3\ge\frac{81-h^2}{16\sqrt2}.
\tag{19}
$$

For any fixed $r_0>R_*=(81/(16\sqrt2))^{1/3}$, condition (19) holds at every rank. The exact normalized ground state is proportional to

$$
u_h(r)=r^{a_h/h}\exp\left[-\frac{\lambda_h r^3}{3h}\right],
\qquad \mathcal A_hu_h=0.
\tag{20}
$$

It belongs to the Friedrichs form domain at both endpoints. Its probability density concentrates at $r_0$. Equivalently, $X=2\lambda_hr^3/(3h)$ has a gamma distribution with shape exactly $3d$. The corresponding unreduced scalar radial function is $\exp[-\lambda_hr^3/(3h)]$ on $\mathbb R^{9d}$. Thus (18) retains an actual spatial kinetic operator; the radial derivative has not been set to zero by hand.

Fix $0<\delta<1/4$ and take $\zeta(r/r_0)$ equal to one on $|r/r_0-1|\le\delta$, zero outside $|r/r_0-1|<2\delta$, with $|\zeta'|\le C/\delta$. A direct ground-state transform gives the exact annular Rayleigh quotient

$$
\frac{q_{\mathcal L_h^{\rm mod}}[\zeta u_h]}{\|\zeta u_h\|^2}
=h^2\frac{\int |\partial_r\zeta|^2|u_h|^2\,dr}
{\int\zeta^2|u_h|^2\,dr}.
\tag{21}
$$

To quantify it, put $I(x)=x-1-\log x$ and $x_{\pm,N}=(1-h/9)(1\pm\delta)^3$. For all sufficiently large ranks, $x_{-,N}<1<x_{+,N}$. The elementary gamma Chernoff bound gives

$$
\mathbb P\{|r/r_0-1|\ge\delta\}
\le e^{-3dI(x_{-,N})}+e^{-3dI(x_{+,N})}
\le2e^{-c_\delta d},
\tag{22}
$$

where one may take $c_\delta=(3/2)\min\{I((1-\delta)^3),I((1+\delta)^3)\}>0$ after increasing the finite rank threshold. The gamma bound follows by applying exponential Markov with its exact transform $\mathbb E e^{tX}=(1-t)^{-3d}$ and optimizing $t$ separately in the two tails.

Consequently the ordinary Dirichlet realization of (18) on the actual annulus $((1-2\delta)r_0,(1+2\delta)r_0)$ obeys

$$
\boxed{
\lambda_1\!\left(\mathcal L_h^{{\rm mod},D}\right)
\le\frac{2C^2h^2}{\delta^2r_0^2}
\frac{e^{-c_\delta d}}{1-2e^{-c_\delta d}}.
}
\tag{23}
$$

The constants are independent of $r_0$. In particular the same comparison obstruction applies to rank-dependent centers above $R_*$ and up to $\log(eN)$, or farther out, whenever (19) holds. On this ground state the full scalar charge balance is also exact: $\langle K_{\rm rad}\rangle=2\langle U_{\rm mod}\rangle=-\langle\Phi_{\rm mod}\rangle$. This follows either from the factorization or from $\langle r^4\rangle/\langle r\rangle=(9+h)/(2\lambda_h)$ under the gamma density.

## The actual missing information

The comparison field in (18) is a scalar radial envelope. It is not the original linear matrix-valued BFSS Yukawa field, does not provide an angular Fock section, and is not asserted to obey the complete sixteen-charge angular algebra. The comparison therefore proves no BFSS heat lower bound, source construction or positive spectral atom.

Its precise implication is narrower: keeping only the radial kinetic operator, quartic homogeneity, linear field norm envelope and scalar charge balance cannot exclude the remaining annulus. Those data admit the exponentially low annular model (23). An argument that excludes actual BFSS occupation there must retain additional angular information in (8), such as the actual signed $\overline{\mathsf C}$, the angular kinetic cost of the fermion field, or the outgoing angular charge columns. The exact completion and exact-point interface make the place for that information explicit.

## Provenance

The unit entry was reread in full for this bounded batch. The directly relevant earlier balanced barrier and joint radial multiplier constraint were inspected to avoid repeating their fixed-radius conclusions. Accepted inputs are the original charge product rules, polar half-density transformation, Yukawa envelope and ordinary scalar IMS identity. The variable completion, cancellation, retained-quartic error, exact global eigenvector interface and homogeneous radial comparison are derived here. One focused helper supplied the completion algebra; its existing helper performed a bounded scalar check. No broad audit or new research branch was undertaken. The Markdown style skill remains applied. Work is confined to this research unit and temporary files; no shared metadata, AGENTS2.md, other research unit, forum or commit is involved.
