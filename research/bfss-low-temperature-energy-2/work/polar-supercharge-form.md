# Polar supercharge form estimate

The original BFSS supercharge controls the radial half-density kinetic energy outside a large radius, with an error that tends to zero and does not contain the total kinetic energy. The mechanism is a positive angular supercharge square, combined with a second exact square identity that controls its quadratic multiplication term. Both identities retain the full Yukawa interaction and physical singlet constraint.

This note establishes the polar algebra and its quadratic-form consequence. It does not bound the complete ordinary thermal current by the radial kinetic energy. The distinction between the radial half-density kinetic energy and the geometric radial kinetic energy is explicit below. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The deductions have not undergone independent review.

## Definition

Use the [Hamiltonian normalization](normalization.md), and write

\[
d=N^2-1,\qquad n=9d,\qquad r=|X|,\qquad
c=(2N)^{-1/2},\qquad W=\frac N2r^2.
\tag{1}
\]

For each fixed spinor index \(\alpha\), abbreviate

\[
\begin{aligned}
\chi_{ia,\alpha}&=\Gamma^i_{\alpha\beta}\psi^a_\beta,
&\gamma_{ia,\alpha}&=\sqrt2\,\chi_{ia,\alpha},\\
Q_\alpha&=Q_{\mathrm{kin},\alpha}+L_\alpha,
&Q_{\mathrm{kin},\alpha}&=c\gamma_{ia,\alpha}p_i^a,\\
L_\alpha&=\frac{\sqrt N}{2}
f_{abc}x_i^bx_j^c\Gamma^{ij}_{\alpha\beta}\psi^a_\beta.
\end{aligned}
\tag{2}
\]

The repeated color, spatial and fermion indices are summed. A bar denotes the average over the sixteen values of \(\alpha\). The spinor index is not summed in an identity stated for an individual supercharge.

Because the \(\Gamma^i\) are real symmetric and \(\Gamma^{ij}\) is antisymmetric,

\[
\{\chi_{ia,\alpha},\chi_{jb,\alpha}\}
=\delta_{ij}\delta_{ab},\qquad
\{\gamma_{ia,\alpha},\gamma_{jb,\alpha}\}
=2\delta_{ij}\delta_{ab}.
\tag{3}
\]

Put \(\omega=X/r\) and define

\[
U_\alpha=\gamma_\alpha\cdot\omega
=\frac{C_{X,\alpha}^{\mathrm{src}}}{\sqrt W},\qquad
C_{X,\alpha}^{\mathrm{src}}=\sqrt N\,X\cdot\chi_\alpha,
\qquad
p_r=-i\left(\partial_r+\frac{n-1}{2r}\right).
\tag{4}
\]

Initially all formulas are on smooth compactly supported physical spinors whose support avoids the origin. On this core \(p_r\) is symmetric, \(U_\alpha\) is a Hermitian unitary, and \([p_r,U_\alpha]=0\).

## Polar algebra

The exact anticommutator is

\[
\boxed{\{Q_\alpha,U_\alpha\}=2c\,p_r.}
\tag{5}
\]

For the kinetic part, differentiate \(\omega\):

\[
\partial_\mu\omega_\nu
=\frac{\delta_{\mu\nu}-\omega_\mu\omega_\nu}{r}.
\]

This derivative is symmetric, so its contraction with two Clifford matrices is its trace. Consequently

\[
\{c\gamma_\alpha\cdot p,\gamma_\alpha\cdot\omega\}
=2c\,\omega\cdot p-ic\frac{n-1}{r}
=2c\,p_r.
\tag{6}
\]

The remaining anticommutator \(\{L_\alpha,U_\alpha\}\) vanishes. One can contract \(\Gamma^{ij}\Gamma^k\) directly: its three-form part has zero diagonal, while the remaining term is proportional to \(f_{abc}x_i^bx_j^cx_j^a\), which is zero by color antisymmetry. Thus (5) does not require imposing Gauss' law.

Define the angular operators

\[
A_\alpha=Q_\alpha-cU_\alpha p_r,
\qquad
A_{\mathrm{kin},\alpha}=Q_{\mathrm{kin},\alpha}-cU_\alpha p_r.
\tag{7}
\]

They are symmetric, commute with scalar multiplication by \(r\), and satisfy

\[
\{U_\alpha,A_\alpha\}
=\{U_\alpha,A_{\mathrm{kin},\alpha}\}=0,
\qquad A_\alpha=A_{\mathrm{kin},\alpha}+L_\alpha.
\tag{8}
\]

In polar coordinates,

\[
A_{\mathrm{kin},\alpha}
=\frac c r\left[-i\gamma_\alpha\cdot\nabla_S
+\frac{i(n-1)}2U_\alpha\right].
\tag{9}
\]

In particular \(A_{\mathrm{kin},\alpha}\) is homogeneous of degree \(-1\) and has no radial derivative. The multiplication operator \(L_\alpha\) is homogeneous of degree two. Therefore

\[
\partial_rA_\alpha=\frac{-A_\alpha+3L_\alpha}{r},
\qquad
[p_r,A_\alpha]=-i\partial_rA_\alpha.
\tag{10}
\]

Squaring \(Q_\alpha=cU_\alpha p_r+A_\alpha\), using (8), gives

\[
\boxed{
Q_\alpha^2
=c^2p_r^2+A_\alpha^2
+\frac{ic}{r}U_\alpha A_\alpha
-\frac{3ic}{r}U_\alpha L_\alpha.}
\tag{11}
\]

Both \(iU_\alpha A_\alpha\) and \(iU_\alpha L_\alpha\) are Hermitian. The positive radial term in this formula is

\[
T_{\mathrm{rad}}:=c^2p_r^2.
\tag{12}
\]

The physical square identity \(\overline{Q_\alpha^2}=H_0=T+V+\mathcal F\) now yields

\[
\boxed{
H_0=T_{\mathrm{rad}}+\overline{A_\alpha^2}
+\frac{ic}{r}\overline{U_\alpha A_\alpha}
-\frac{3ic}{r}\overline{U_\alpha L_\alpha}.}
\tag{13}
\]

## Second square identity

The multiplication square satisfies

\[
\overline{L_\alpha^2}=V.
\tag{14}
\]

For example, the spinor trace needed to verify this normalization is

\[
\frac1{16}\sum_{\alpha,\beta}
\Gamma^{ij}_{\alpha\beta}\Gamma^{kl}_{\alpha\beta}
=\delta_{ik}\delta_{jl}-\delta_{il}\delta_{jk}.
\tag{15}
\]

In fact \(L_\alpha^2=V\) for each \(\alpha\). The possible four-form in the unaveraged Clifford product contracts with the full antisymmetrization of \(\operatorname{Tr}([X_i,X_j][X_k,X_l])\), which vanishes by trace cyclicity and the Jacobi identity. Only (14) is needed for the estimates below.

The purely kinetic version of (11) is

\[
T=T_{\mathrm{rad}}+A_{\mathrm{kin},\alpha}^2
+\frac{ic}{r}U_\alpha A_{\mathrm{kin},\alpha}.
\tag{16}
\]

Subtract (16) from (13), and use \(A=A_{\mathrm{kin}}+L\). This gives the second exact identity

\[
\boxed{
\overline{A_\alpha^2}
=\overline{A_{\mathrm{kin},\alpha}^2}
+V+\mathcal F
+\frac{2ic}{r}\overline{U_\alpha L_\alpha}.}
\tag{17}
\]

The last term is retained with its sign. The pointwise bound following from \(U_\alpha^2=1\), \(\{U_\alpha,L_\alpha\}=0\), and (14) is

\[
\left|\overline{iU_\alpha L_\alpha}\right|\le\sqrt V.
\tag{18}
\]

We also use the existing [fermion norm estimate](radius-packing-control.md), in the form

\[
\|\mathcal F(X)\|\le f_Nr,
\qquad f_N=\sqrt{32Nd}.
\tag{19}
\]

## Exterior form estimate

Let \(\Psi\) be a normalized physical core vector supported in \(r\ge R>0\), and set

\[
h=\langle H_0\rangle_\Psi,
\qquad a=\overline{\|A_\alpha\Psi\|^2},
\qquad x^2=\left\langle\frac V{r^2}\right\rangle_\Psi
=\overline{\|L_\alpha\Psi/r\|^2}.
\tag{20}
\]

All angular operators in (17) commute with \(r\). Thus multiplication of that identity by \(r^{-2}\) preserves the nonnegativity of its kinetic square. The Yukawa estimate and Cauchy–Schwarz give

\[
\begin{aligned}
x^2
&\le\left\langle\frac{\overline{A_\alpha^2}}{r^2}\right\rangle
+f_N\langle r^{-1}\rangle
+2c x\sqrt{\langle r^{-4}\rangle}\\
&\le\frac a{R^2}+\frac{f_N}R+\frac{2c}{R^2}x.
\end{aligned}
\tag{21}
\]

Solving this scalar quadratic inequality, and then separating its nonnegative terms, yields

\[
\boxed{
x\le\frac{\sqrt a}R+\frac{\sqrt{f_N}}{\sqrt R}
+\frac{2c}{R^2}.}
\tag{22}
\]

Equation (13) then implies

\[
\begin{aligned}
\langle T_{\mathrm{rad}}\rangle
&\le h-a+\frac cR\sqrt a+3cx\\
&\le h-a+\frac{4c}R\sqrt a
+\frac{3c\sqrt{f_N}}{\sqrt R}+\frac{6c^2}{R^2}.
\end{aligned}
\tag{23}
\]

The maximum of \(-a+4c\sqrt a/R\) over \(a\ge0\) is \(4c^2/R^2\). Therefore

\[
\boxed{
\langle T_{\mathrm{rad}}\rangle_\Psi
\le\langle H_0\rangle_\Psi
+\frac{10c^2}{R^2}
+\frac{3c\sqrt{f_N}}{\sqrt R}.}
\tag{24}
\]

There is also an upper bound on the angular supercharge square itself. Drop the nonnegative \(T_{\mathrm{rad}}\) from (13), use (22), and apply \(4c\sqrt a/R\le a/2+8c^2/R^2\). The result is

\[
\boxed{
a\le2h+\frac{28c^2}{R^2}
+\frac{6c\sqrt{f_N}}{\sqrt R}.}
\tag{25}
\]

In terms of the normalized radius threshold \(R=\sqrt{2N}\,L\), these become

\[
\begin{aligned}
\langle T_{\mathrm{rad}}\rangle
&\le h+\frac{5}{2N^2L^2}
+3\sqrt2\left(\frac d{N^2}\right)^{1/4}L^{-1/2},\\
a&\le2h+\frac7{N^2L^2}
+6\sqrt2\left(\frac d{N^2}\right)^{1/4}L^{-1/2}.
\end{aligned}
\tag{26}
\]

The factor \((d/N^2)^{1/4}\) is at most one. These are inequalities for the original unshifted Hamiltonian; replacing \(h\) by \(\langle H_s\rangle\), with \(H_s=H_0+sW\), is also valid.

The multiplication bounds needed with either power of \(W\) follow without a new estimate:

\[
\begin{aligned}
\left(\overline{\|L_\alpha\Psi/\sqrt W\|^2}\right)^{1/2}
&=\sqrt{\frac2N}\,x=2cx,\\
\left(\overline{\|L_\alpha\Psi/W\|^2}\right)^{1/2}
&\le\frac{2}{NR}\,x.
\end{aligned}
\tag{27}
\]

Here \(x\) is bounded by (22), and its \(a\) by (25). A convenient squared version, directly from (21), is

\[
x^2\le\frac{2a}{R^2}+\frac{2f_N}R+\frac{4c^2}{R^4}.
\tag{28}
\]

## Variable radial weight

The exterior lower bound can be made pointwise in the radial coordinate before integrating. Indeed, (9) and the homogeneity of \(L\) show that \(A,A_{\mathrm{kin}},L\) act within the angular Hilbert space at each fixed \(r\). Apply the scalar argument (21)–(23) to a normalized physical angular spinor with \(R\) replaced by that exact \(r\). The angular part of (13) then has lower bound

\[
\overline{A_\alpha^2}
+\frac{ic}{r}\overline{U_\alpha A_\alpha}
-\frac{3ic}{r}\overline{U_\alpha L_\alpha}
\succeq-\frac{10c^2}{r^2}
-\frac{3c\sqrt{f_N}}{\sqrt r}.
\tag{29}
\]

Integrating the angular form against the radial measure proves

\[
\boxed{
T_{\mathrm{rad}}
\preceq H_0+10c^2r^{-2}
+3c\sqrt{f_N}\,r^{-1/2}.}
\tag{30}
\]

The same fiber argument and \(T_{\mathrm{rad}}\succeq0\) give

\[
\boxed{
\overline{A_\alpha^2}
\preceq2H_0+28c^2r^{-2}
+6c\sqrt{f_N}\,r^{-1/2}.}
\tag{31}
\]

These are quadratic-form inequalities on the annular physical core. In particular, the radial weight in them is a multiplication operator, and no derivative of a localization function has been suppressed.

## Current and reflection

The full ordinary dilation current has an exact polar expression. Since \(C_{X,\alpha}^{\mathrm{src}}=rU_\alpha/(2c)\),

\[
\boxed{
J_\alpha:=i[Q_\alpha,C_{X,\alpha}^{\mathrm{src}}]
=\frac12+\frac{ir}{c}A_\alpha U_\alpha
=\frac12+i\sqrt{2N}\,rA_\alpha U_\alpha.}
\tag{32}
\]

The contact term comes from \([p_r,r]=-i\). The angular and Yukawa parts of the original current are both included in \(A_\alpha\). Its anticommutation with \(U_\alpha\) gives

\[
\boxed{U_\alpha J_\alpha U_\alpha=1-J_\alpha.}
\tag{33}
\]

On the physical core, the accepted [charge-square identity](../input/openai/threshold-bound-state/sections/02-algebra.tex) gives \(Q_\alpha^2=H_0\) for each \(\alpha\); the additional terms before imposing Gauss are proportional to gauge generators. Thus the unaveraged version of (11) also proves

\[
\boxed{
U_\alpha H_sU_\alpha-H_s
=2ic\,U_\alpha\partial_rA_\alpha
=\frac{2ic}{r}U_\alpha(-A_\alpha+3L_\alpha).}
\tag{34}
\]

The scalar regulator commutes with \(U_\alpha\), so the right side is independent of \(s\). The current is proportional to \(rA_\alpha\), whereas the reflection energy defect contains \(A_\alpha/r\) and \(L_\alpha/r\). Consequently (24)–(31) do not on their own estimate the current or its thermal temperature difference. A further weighted correlation estimate is needed for that application.

## Radial kinetic convention and domain

The operator \(T_{\mathrm{rad}}\) in (12) is the kinetic energy after the radial half-density transformation \(\Psi\mapsto r^{(n-1)/2}\Psi\). It differs from the geometric radial kinetic operator:

\[
\begin{aligned}
T_{\mathrm{rad,geom}}
&=-\frac1{2N}\left(\partial_r^2+\frac{n-1}{r}\partial_r\right)\\
&=T_{\mathrm{rad}}+\frac{(n-1)(n-3)}{8Nr^2}.
\end{aligned}
\tag{35}
\]

In particular, on \(r\ge\sqrt{2N}\,L\), the additional normalized cost obeys

\[
\frac1{N^2}\left\langle
T_{\mathrm{rad,geom}}-T_{\mathrm{rad}}\right\rangle
\le\frac{(n-1)(n-3)}{16N^4L^2}
\le\frac{81}{16L^2}.
\tag{36}
\]

This centrifugal term must be included when (24) is interpreted as a bound on \((2N)^{-1}\int|\partial_r\Psi|^2\,dX\).

Every operator used above preserves the physical singlet space. In particular, \(U\) contracts the adjoint transformation of \(X\) with that of the original Majoranas, and \(r,p_r\) are gauge invariant. The use of \(p_r\) is a symmetric-operator and quadratic-form calculation; it requires no self-adjoint half-line momentum.

For vectors supported outside a fixed positive radius, ordinary radial cutoffs at infinity extend the inequalities whenever the displayed forms are finite. Removing a cutoff at the origin or taking a Gibbs trace requires the corresponding form estimates and cutoff limit. No origin limit or uniform thermal estimate is inferred merely from the polar algebra. The variable weights in (30)–(31), the centrifugal correction (35), and the current weight in (32) specify the terms that such a passage must retain.
