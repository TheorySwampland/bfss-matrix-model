# SU(2) ground radial cutoff

Date: 2026-10-25. Batch: 102. The [entry](../ENTRY.md) was read fully. A proper cutoff in the total physical child radius has a ground Hamiltonian defect \(o(K^{-\beta})\) for every \(\beta<13/2\). The extra derivative power comes from the actual radial derivative, not from assigning the stronger retained derivative weight to every physical gradient component.

The inputs are the completed [singlet ground decay](su2-singlet-ground-decay.md), its full fast reconstruction, the [exact principal-axis geometry](su2-principal-axis-geometry.md), and the [ground force domain](binary-ground-force-domain.md). No preceding coefficient or decay calculation is repeated. All finite center Clifford spectators are retained. The deductions await independent review.

## Physical radius and input

Write

\[
H=H_2=-\tfrac12\Delta_B+U(B)+V_F(B),\qquad
G=\mathbf1_{\{0\}}(H),\qquad
r_0=|B|,\quad \rho=\langle B\rangle,\quad B\in\mathbb R^{27}.
\tag{RC1}
\]

The ground space is finite. Its accepted physical moment and ordinary derivative bounds are

\[
\rho^aG\in L^2\quad(a<9/2),\qquad
\rho^t\nabla_BG\in L^2\quad(t<4).
\tag{RC2}
\]

All statements of the form \(AG\in L^2\) mean bounded maps from the full finite ground space to the indicated Hilbert space. The external center Clifford module is tensored with the identity.

Use the single fixed exterior decomposition from the singlet decay proof,
\(\psi=Jf+g+\psi_{\rm c}\), where \(\psi_{\rm c}\) has bounded total support. The actual retained and complementary estimates are

\[
\begin{aligned}
r^qf,\ r^{q+1}\nabla_yf&\in L^2 &&(q<9/2),\\
\rho^t g&\in L^2 &&(t<6),\\
g&\in\mathcal E_t &&(t<11/2).
\end{aligned}
\tag{RC3}
\]

Here \(r=|y|\) is the slow radius only in the scalar tube, and \(\mathcal E_t\) is the complete weighted physical complementary charge graph. The artificial exterior boundary is fixed and its actual source has bounded total support. The full \(g\) includes the entire region outside the scalar tube.

The physical Yukawa bound \(\|V_F(B)\|\le C\rho\), applied to bounded truncations of \(\rho^t g\), gives

\[
\|\rho^t\nabla_Bg\|
\le C_t\left(
\|g\|_{\mathcal E_t}
+\|\rho^{t+1/2}g\|
+\|\rho^{t-1}g\|
\right).
\tag{RC4}
\]

This follows from \(T+U\ge0\), the physical charge form and its scalar product rule. Both sides of the fixed exterior cutoff are included before using the estimate. Equations (RC3)–(RC4) therefore put the full complementary ordinary derivative in weight \(t<11/2\). This stronger statement concerns \(g\), rather than all of \(\psi\).

## Exact radial section derivative

On the support of \(J\), use the actual principal-color slice

\[
B=(re,z_2,z_3),\qquad z_2,z_3\perp e,\qquad
Z=(z_2,z_3),\qquad
r_0^2=r^2+|Z|^2.
\tag{RC5}
\]

The last identity is exact in the trace metric. The physical Euler field fixes the principal color axis, the direction \(e\), residual gauge coordinates and normal-frame transitions. It acts as
\(r\partial_r+Z\cdot\nabla_Z\) on the displayed variables.

The exact slice density is

\[
j(r,Z)=\frac{\det(r^2I_2-Z^{\mathsf T}Z)}{r^2},
\qquad
j(\lambda r,\lambda Z)=\lambda^2j(r,Z).
\tag{RC6}
\]

Let \(\mathcal U\) be the exact half-density map, including the fixed gauge reconstruction and intrinsic frame. Homogeneity gives the operator identity

\[
\boxed{
\mathcal U\,r_0\partial_{r_0}\,\mathcal U^{-1}
=r\partial_r+Z\cdot\nabla_Z-1.
}
\tag{RC7}
\]

The \(-1\) is the half-density contribution. There is no angular derivative in (RC7), and no gauge-fermion connection is dropped: the physical dilation leaves its gauge and normal frames fixed. The identity agrees on chart overlaps because their transition functions are homogeneous of degree zero.

In the flattened representation the scalar section is \(I(r,e,Z)\). Its bosonic factor is the normalized compactly cut Gaussian of frequency \(\omega=\sqrt2\,r\), as in the [balanced chart](su2-balanced-chart.md); its fermionic vacuum depends on the direction and frame, which are fixed by (RC7). On the cutoff plateau,

\[
(r\partial_r+Z\cdot\nabla_Z-1)I
=\left(3-\tfrac32\omega|Z|^2\right)I.
\tag{RC8}
\]

Indeed the sixteen-real-dimensional Gaussian normalization supplies \(4\), its radial Gaussian derivative supplies \(-\omega|Z|^2/2\), and its normal Euler derivative supplies \(-\omega|Z|^2\). The remaining half-density term is \(-1\).

The literal smooth compact fast cutoff adds its normal Euler derivative and the radial derivative of its positive normalization. Their Gaussian norms are uniformly bounded; on a fixed physical cutoff collar they decrease faster than every inverse power of \(r\). Thus the complete physical section satisfies

\[
\|(r\partial_r+Z\cdot\nabla_Z-1)I(r,e,\cdot)\|_{\rm fast}
\le C.
\tag{RC9}
\]

This uses the actual cutoff and normalization, rather than extending the Gaussian beyond the physical tube. The finite gauge cover and Weyl identification preserve the same bound.

Applying (RC7) before differentiating \(Jf\), and using \(r_0\asymp r\) on the section support, now gives

\[
\|\rho^\sigma\partial_{r_0}Jf\|
\le C_\sigma\left(
\|r^\sigma\partial_rf\|+\|r^{\sigma-1}f\|
\right).
\tag{RC10}
\]

The multiplication factor \(r/r_0\) is retained in the first term before taking this bound. No substitution of \(r_{\rm ext}\) for the physical cutoff radius has occurred.

Choose \(q=\sigma-1<9/2\) in (RC3). Combine (RC10) with (RC4) for the full complementary field and local regularity for \(\psi_{\rm c}\). This proves

\[
\boxed{
\rho^\sigma\partial_{r_0}G\in L^2
\qquad\text{for every }\sigma<11/2.
}
\tag{RC11}
\]

The radial derivative is used away from the origin; it can be cut off smoothly on a fixed ball without changing the assertion. In particular the physical dilation generator
\(-i(B\cdot\nabla_B+27/2)\) acts on \(G\) with every Hilbert weight below \(9/2\). This does not upgrade every Cartesian derivative to (RC11).

## Proper cutoff and complete source

Choose once a smooth real \(\chi:[0,\infty)\to[0,1]\), equal to one on \([0,1]\) and zero on \([2,\infty)\), and set

\[
\chi_K(B)=\chi(r_0/K),\qquad K\ge1.
\tag{RC12}
\]

This is a proper cutoff in all twenty-seven physical child coordinates. It preserves gauge equivariance, the ordinary child singlet and every center Clifford spectator. The potential and Yukawa multipliers commute with it.

On the ground space the exact full Hamiltonian source is

\[
\boxed{
H\chi_KG=[H,\chi_K]G
=-\frac{\chi'(r_0/K)}K\partial_{r_0}G
-\frac12\left[
\frac{\chi''(r_0/K)}{K^2}
+\frac{26\,\chi'(r_0/K)}{Kr_0}
\right]G.
}
\tag{RC13}
\]

The coefficient \(26\) is the ambient physical dimension minus one; using the nine-dimensional slow radial Laplacian here would give a different commutator.

For a fixed weight \(s\ge0\), (RC2), (RC11) and the support \(K\le r_0\le2K\) give the following uniform operator tails:

\[
\boxed{
\begin{aligned}
\|\rho^s(1-\chi_K)G\|&=o(K^{-a}),
&&a+s<9/2,\\
\|\rho^s[Q_\alpha,\chi_K]G\|&=o(K^{-b}),
&&b+s<11/2,\\
\|\rho^s[H,\chi_K]G\|&=o(K^{-\beta}),
&&\beta+s<13/2.
\end{aligned}
}
\tag{RC14}
\]

The useful exponents are nonnegative. In the charge line, the exact scalar charge symbol has norm \(|\nabla\chi_K|/\sqrt2\). In the Hamiltonian line, take respectively the radial derivative weight \(s+\beta-1<11/2\) and the mass weight \(s+\beta-2<9/2\). The strict inequalities permit these choices directly for \(\beta\ge2\); smaller exponents follow from any larger admitted one.

The little-\(o\) statements are uniform on the unit sphere of the full ground space. Each weighted output in (RC2) or (RC11) is a finite-rank Hilbert-space map, so its norm outside an escaping ball tends to zero. No unknown pointwise ground decay rate is needed.

In particular

\[
\boxed{\|H\chi_KG\|=o(K^{-6}).}
\tag{RC15}
\]

This sharper source rate is compatible with the weaker vector truncation rate in the first line of (RC14); they are different quantities.

## Scale choice

Let \(R\) denote the parent binary separation scale and set \(K=R^\alpha\), \(0<\alpha<1\). The source bound gives

\[
\|H\chi_{R^\alpha}G\|=o(R^{-\gamma})
\quad\text{for every }\gamma<\frac{13\alpha}{2}.
\tag{RC16}
\]

Thus \(\alpha>10/13\) suffices for \(o(R^{-5})\), and \(\alpha>12/13\) suffices for \(o(R^{-6})\), for this cutoff source alone. For example \(\alpha=7/8\) permits every \(\gamma<91/16\). A complete normal-form comparison may impose additional restrictions on \(\alpha\) through its own source envelope.

By contrast the unweighted vector truncation is only \(o(R^{-\delta})\) for \(\delta<9\alpha/2\). When \(\alpha<1\), this statement alone never supplies an \(o(R^{-5})\) vector replacement. The charge, Hamiltonian and state errors must remain in their actual slots.

## Cubic coordinate generator

There is also a useful domain statement for the child coordinate part of the normal form. Let \(v(B)\) be any fixed real gauge-equivariant cubic polynomial vector field, with coefficient bounds
\[
|\partial^jv(B)|\le C_j\rho^{3-j}\qquad(j=0,1,2).
\]
Let \(\theta_K\) be another fixed-profile proper radial cutoff, and put

\[
v_K=\theta_Kv,\qquad
A_K=\tfrac12(v_K\cdot p+p\cdot v_K).
\tag{RC17}
\]

For every fixed \(K\), the compact smooth vector field has a complete physical flow. Its exact half-density pullback gives a self-adjoint realization of \(A_K\), preserving gauge equivariance. Local regularity puts \(G\) in \(D(A_K^2)\). No self-adjoint complete flow for the uncut cubic field is assumed.

The accepted bounds (RC2) and \(\rho^2\partial_A\partial_BG\in L^2\) from [the ground force domain](binary-ground-force-domain.md#ground-double-commutator) imply

\[
\boxed{
\|A_KG\|\le C,\qquad
\|A_K^2G\|\le CK^4.
}
\tag{RC18}
\]

Indeed \(A_K\) has coefficients bounded by \(C\rho^3\) and \(C\rho^2\). Its square has second-, first- and zeroth-order coefficients bounded by \(C\rho^6,C\rho^5,C\rho^4\) on \(\rho\lesssim K\), including every cutoff derivative. The first term costs \(K^4\|\rho^2D^2G\|\); the remaining terms are smaller using \(\rho^3\nabla G\in L^2\) and \(\rho^4G\in L^2\).

The formal uncut differential action \(AG=\tfrac12(v\cdot p+p\cdot v)G\) is an actual \(L^2\) vector. The same tail estimates give

\[
\|(A_K-A)G\|=o(K^{-\delta})\qquad(0\le\delta<1).
\tag{RC19}
\]

This is convergence of the action on ground inputs, rather than a convergence assertion for uncut global flows.

The spectral theorem for each fixed \(A_K\) gives the uniform small-parameter bounds

\[
\begin{aligned}
\|(e^{-i\varepsilon A_K}-1)G\|&\le C|\varepsilon|,\\
\|(e^{-i\varepsilon A_K}-1+i\varepsilon A_K)G\|
&\le C\varepsilon^2K^4.
\end{aligned}
\tag{RC20}
\]

For \(\varepsilon=R^{-5}\), \(K=R^\alpha\), \(\alpha<1\), the second line is \(o(R^{-6})\). This expansion is about the actual cutoff generator \(A_K\). Replacing its linear term by the formal uncut \(AG\), using only (RC19), gives an additional \(o(R^{-5}K^{-\delta})\), which is certainly \(o(R^{-5})\); the same \(o(R^{-6})\) conclusion for that replacement is not asserted.

A Hermitian quadratic Clifford multiplier \(B_2(B)\) has the simpler full multiplication domain \(B_2^2G\in L^2\), since \(\rho^4G\in L^2\). Its exact multiplication unitary consequently has a uniform second-order remainder \(O(\varepsilon^2)\) on \(G\), without a child cutoff. The finite center Clifford module does not change this statement.

## Scope

Equations (RC11)–(RC16) give the proper physical ground localization needed to compare a growing child cutoff with a binary expansion. They keep the exact radial operator, half-density, compact fast section and full complementary field. Equations (RC18)–(RC20) give a controlled cutoff realization of the cubic coordinate generator.

These results do not bound the remaining physical order-six source envelope, choose the parent scale on their own, or turn a Schwartz-only normal-form expansion into a ground theorem without the other weighted coefficient estimates. They supply the cutoff and generator parts of that extension. No new eigenvalue, long-time propagation or point-spectrum conclusion follows here.
