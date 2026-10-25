# SU(2) physical stable tail transport

Date: 2026-10-25. Batch: 105. The [entry](../ENTRY.md) and current next step 2 were read fully. The first neutral excited common-charge stable line has the physical even Spin(9)-singlet and Weyl compatibility. Its first actual radial transport factor is \(r^{-1/4}\). A finite correction cancels the first error in all sixteen physical charge equations, with every fast component retained.

This constructs a controlled exterior approximate solution. It does not construct an exact exterior solution, match a solution through the core, or prove that the ground tail map is zero or nonzero. The accepted inputs are the [neutral frozen charge algebra](su2-ground-tail-charge-obstruction.md), new [stable singlet representation](su2-frozen-stable-singlet.md), [principal-axis geometry](su2-principal-axis-geometry.md), actual [slice charge](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), and [transverse occupation convention](su2-transverse-occupation.md). No unchanged coefficient calculation is rerun. The new deductions await independent review.

## First stable line

Use \(B=(re,z_2,z_3)\), \(z_2,z_3\perp e\), and frequency \(\omega=\sqrt2\,r\). The fast Hamiltonian is

\[
H_{\mathrm f}(r)=\sqrt2\,rN,\qquad
E_2(r)=2\sqrt2\,r,\qquad
\kappa(r)=\sqrt{2E_2(r)}=\kappa_0\sqrt r,\qquad
\kappa_0=\sqrt{4\sqrt2}.
\tag{ST1}
\]

The first positive neutral level is \(N=2\). Its fast fiber is one irreducible sixteen-generator Clifford module, of dimension \(256\), with graded Spin(8) representation equal to the slow module \(F_{16}\) restricted to Spin(8). This is the complete level, including its bosonic and fermionic excitations.

Let \(\mathsf E_\alpha(r)\) be the sixteen frozen fast charges and
\(a_\alpha(e)=(\Gamma\cdot e\,\xi)_\alpha\) the radial slow Clifford operators. On this level put

\[
b_\alpha=\kappa(r)^{-1}\mathsf E_\alpha(r),\qquad
d_\alpha=\frac{b_\alpha+i a_\alpha}{\sqrt2}.
\tag{ST2}
\]

The graded tensor product obeys
\(\{a_\alpha,a_\beta\}=\{b_\alpha,b_\beta\}=\delta_{\alpha\beta}\) and
\(\{a_\alpha,b_\beta\}=0\). Thus the \(d_\alpha\) are sixteen canonical annihilation operators. Their common kernel in the full fast-level/slow-module tensor product is one line. Choose a unit vector \(\Omega\) on it:

\[
\mathsf E_\alpha(r)\Omega=-i\kappa(r)a_\alpha\Omega,
\qquad d_\alpha\Omega=0.
\tag{ST3}
\]

Spin(8) preserves this line and has no nontrivial continuous character, so the line is fixed. Its central element \(-1\) acts as total fermion parity, making the line even. Transport under Spin(9) therefore gives a well-defined invariant unit section over the oriented sphere. Its Berry one-form is zero, since an invariant one-form on \(S^8\) vanishes. The remaining color-normalizer sign is determined next.

## Physical Weyl sign

At \(e=e_9\), let \(w=\operatorname{diag}(-1,1,-1)\) be the color rotation reversing the principal color axis. Combine it with the spatial rotation \(R\) by \(\pi\) in the \((8,9)\)-plane. The combined transformation preserves the reference oriented slice. Write \(P\) for its reflection of the eighth transverse spatial coordinate and \(h=\Gamma^8\Gamma^9\) for its spinor matrix.

The charge-\(+1\) and charge-\(-1\) bosonic creators transform by

\[
a_{+,i}^\dagger\longmapsto P_{ij}a_{-,j}^\dagger,\qquad
a_{-,i}^\dagger\longmapsto P_{ij}a_{+,j}^\dagger.
\tag{ST4}
\]

The fast fermion creators transform by \(h\), which exchanges their two transverse chiralities. The canonical fast ground section has the positive combined lift. The slow Clifford action is its parity operator times the spatial rotation action, since \(w\) sends every slow real fermion \(\xi\) to \(-\xi\).

Both \(a_\alpha\) and \(b_\alpha\) in (ST2) transform by the same matrix \(h\). The common stable line is consequently preserved, but its sign still needs to be fixed.

Let

\[
\zeta_{\mathrm f}
=\frac1{\sqrt8}\sum_{i=1}^8
a_{+,i}^\dagger a_{-,i}^\dagger\Omega_{\mathrm f,0}
\tag{ST5}
\]

be the unique fast Spin(8) singlet at \(N=2\), and let \(\zeta_{\mathrm s}\) be the unit slow Spin(8) singlet in the even \(44\). Formula (ST4) fixes \(\zeta_{\mathrm f}\). The slow singlet is the traceless tensor in the \(e_9e_9\) direction; \(R\) fixes it and slow parity is positive. Thus the combined transformation fixes \(\zeta_{\mathrm f}\otimes\zeta_{\mathrm s}\).

This tensor has nonzero overlap with \(\Omega\). Indeed the CAR vacuum in (ST2) has no nontrivial covariance involving only the \(b\)'s. Wick contraction and parity give zero expectation for every nonconstant Clifford basis monomial on the fast factor. Its reduced density matrix is therefore \(I_{256}/256\). Since \(\Omega\) is Spin(8)-invariant, contraction with \(\zeta_{\mathrm f}\) lies on the unique slow singlet line, and

\[
\left|\langle\zeta_{\mathrm f}\otimes\zeta_{\mathrm s},\Omega\rangle\right|
=\frac1{16}.
\tag{ST6}
\]

The preserved stable line must consequently have the positive combined sign. It descends through the actual color normalizer:

\[
\boxed{
\Omega(r,e,Z)\text{ defines an even, gauge-equivariant,}
\quad\text{Spin(9)-singlet physical section with the Weyl rule.}
}
\tag{ST7}
\]

All statements use the full neutral \(N=2\) fiber and full slow Clifford module. The normalizer conclusion is stronger than merely finding a connected stabilizer singlet.

## Actual first radial transport

The first transport coefficient can be computed without constructing a large Clifford matrix. Use the physical sign convention

\[
\begin{aligned}
B_0&=i\sqrt2\,r\,(\theta^2)^{\mathsf T}\Gamma^9\theta^3
=\sqrt2\,r(N_{\mathrm f}-8),\\
B_\perp&=i\sqrt2\,\xi^{\mathsf T}
\sum_{i=1}^8\Gamma^i(\theta^2z_{3,i}-\theta^3z_{2,i}).
\end{aligned}
\tag{ST8}
\]

The fast charge splits into its momentum and linear-potential parts,

\[
\begin{aligned}
\mathsf E_\alpha^{\rm kin}
&=\sum_i\bigl[\Gamma^i(\theta^2p_{2,i}+\theta^3p_{3,i})\bigr]_\alpha,\\
\mathsf E_\alpha^{\rm pot}
&=\sqrt2\,r\sum_i
\bigl[\Gamma^i\Gamma^9(\theta^2z_{3,i}-\theta^3z_{2,i})\bigr]_\alpha.
\end{aligned}
\tag{ST9}
\]

For a fixed total oscillator level \(P_N\),

\[
P_N\mathsf E_\alpha^{\rm pot}P_N
=P_N\mathsf E_\alpha^{\rm kin}P_N
=\tfrac12\mathsf E_\alpha P_N,\qquad
\sum_\alpha a_\alpha\mathsf E_\alpha^{\rm pot}=irB_\perp.
\tag{ST10}
\]

For the first identity, express \(z,p\) through the bosonic creators and
\(c=(\theta^2+i\Gamma^9\theta^3)/\sqrt2\). The level-preserving terms are \(c\,a^\dagger\) and \(c^\dagger a\); their coefficients in the two parts of (ST9) coincide. The terms changing the total level by two have opposite coefficients and cancel in the full fast charge. The second identity follows from \(\Gamma^9\Gamma^i\Gamma^9=-\Gamma^i\), with slow fermions placed to the left.

Combining (ST3), (ST10), and \(\sum_\alpha a_\alpha^2=8\) gives an operator statement on the stable line:

\[
\boxed{
P_2B_\perp P_2\Omega
=-\frac{4\kappa(r)}r\,\Omega.
}
\tag{ST11}
\]

This is not merely its expectation. The entire level-preserving image is the displayed multiple of \(\Omega\).

Now flatten the exact physical half-density and set \(t=\sqrt r\,Z\). Write \(\Omega_0(e,t)\) for the unit section in this fixed oscillator fiber, and

\[
\mathcal D=4+\tfrac12t\cdot\nabla_t,\qquad
P_2\mathcal DP_2=0,\qquad
S(r)=\frac23\kappa_0r^{3/2}.
\tag{ST12}
\]

The operator \(\mathcal D\) is the anti-Hermitian generator introduced by the unitary fast dilation. It changes the bosonic oscillator level by two.

For \(w_\beta(r)=r^\beta e^{-S(r)}\), the full principal-axis Hamiltonian on the invariant section has the expansion

\[
\mathcal V H\mathcal V^{-1}(w_\beta\Omega_0)
=w_\beta r^{-1/2}
\left[
\kappa_0(\mathcal D+\beta+17/4)+B_\perp^0
\right]\Omega_0
+O_{\rm fast}(w_\beta r^{-2}).
\tag{ST13}
\]

Here \(\mathcal V\) is the actual half-density/frame/fast-dilation map, and \(B_\perp=r^{-1/2}B_\perp^0\) in this representation. The leading \(r\)-terms cancel because \(S'(r)^2/2=E_2(r)\). The number \(17/4\) is \(4+1/4\), from the nine-dimensional radial measure and \(S''/2\), respectively.

All remaining physical kinetic, angular, gauge and half-density terms contribute at order \(r^{-2}\) or smaller on a fixed finite oscillator section. The transverse quartic term has order \(r^{-2}\). Thus no first transport term from those operators has been omitted. The derivative of the actual fast dilation is the explicit \(\mathcal D\) term, not a suppressed connection.

Projection of (ST13) to \(N=2\), using (ST11)–(ST12), gives
\(\kappa_0(\beta+1/4)\Omega_0\). Hence the first transport factor is fixed:

\[
\boxed{
w(r)=r^{-1/4}
\exp\!\left[-\frac23\sqrt{4\sqrt2}\,r^{3/2}\right].
}
\tag{ST14}
\]

The factor \(r^{-1/4}\) includes the actual transverse Yukawa contribution. Keeping only the radial kinetic term would give a different power.

## Simultaneous charge correction

The first correction can be made for all sixteen actual charges, not only their common square. In the same fixed oscillator representation, the exact principal-axis charge has, on the finite invariant polynomial-Gaussian sections used here,

\[
\mathcal V Q_\alpha\mathcal V^{-1}
=-ia_\alpha\partial_r+\sqrt r\,\mathsf E_\alpha^0
+r^{-1}\mathcal B_\alpha
+\mathcal R_\alpha(r),\qquad
\|\mathcal R_\alpha(r)v\|\le C_v r^{-5/2}.
\tag{ST15}
\]

The operator \(\mathcal B_\alpha\) is the literal first subleading coefficient of the exact charge. It includes fast dilation, the half-density term, angular transport, gauge-spin terms and the quadratic normal-coordinate multiplier. Its definition is not a diagonal projection.

To justify the orders in (ST15), the radial coefficient is exactly
\((\Gamma\cdot e\,\xi)_\alpha\). The inverse angular/color metric contains
\((r^2I-Z^{\mathsf T}Z)^{-1}
=r^{-2}(I-r^{-3}t^{\mathsf T}t)^{-1}\).
Its leading angular and gauge momenta have order \(r^{-1}\), with first off-diagonal terms of order \(r^{-5/2}\). The normal quadratic multiplier has order \(r^{-1}\); the first normal derivative of the half-density has order \(r^{-5/2}\). The unitary dilation contributes its stated \(r^{-1}\) term. These are the complete exact slice-charge types. On finite Gaussian-polynomial sections their remaining rational coefficients have uniform oscillator bounds after the physical conic cutoff.

Put

\[
\begin{aligned}
L&=H_{\mathrm f}^0-E_2(1),&
D_\alpha&=\mathsf E_\alpha^0+i\kappa_0a_\alpha,\\
h_\alpha&=(\mathcal B_\alpha+\tfrac i4a_\alpha)\Omega_0,&
z&=\left[\kappa_0(\mathcal D+4)+B_\perp^0\right]\Omega_0.
\end{aligned}
\tag{ST16}
\]

Thus \(Q_\alpha(w\Omega_0)=w r^{-1}h_\alpha+O_{\rm fast}(w r^{-5/2})\) and
\(H(w\Omega_0)=w r^{-1/2}z+O_{\rm fast}(w r^{-2})\). The actual superalgebra, applied before extracting these coefficients, gives

\[
D_\alpha^2=L,\qquad
D_\alpha h_\beta+D_\beta h_\alpha=2\delta_{\alpha\beta}z,
\qquad P_2z=0.
\tag{ST17}
\]

The last identity is the transport cancellation already proved, including its full \(N=2\) output.

On the complementary oscillator levels set
\(\Omega_{1,\perp}=-L^{-1}(1-P_2)z\). Since \(D_\alpha\) commutes with \(L\), equation (ST17) implies
\(D_\alpha\Omega_{1,\perp}=-(1-P_2)h_\alpha\) for every \(\alpha\).

On \(P_2\), write \(\mathcal N_d=\sum_\alpha d_\alpha^*d_\alpha\). The remaining compatibility condition is
\(d_\alpha P_2h_\beta+d_\beta P_2h_\alpha=0\).
Its explicit CAR homotopy gives

\[
\begin{aligned}
\Omega_{1,\parallel}
&=-\frac1{\sqrt2\kappa_0}
\sum_\alpha d_\alpha^*(\mathcal N_d+1)^{-1}P_2h_\alpha,\\
\Omega_1&=\Omega_{1,\perp}+\Omega_{1,\parallel},&
D_\alpha\Omega_1&=-h_\alpha\quad(\alpha=1,\ldots,16).
\end{aligned}
\tag{ST18}
\]

For clarity, on a degree-\(k\) component \(v_\alpha\) with
\(d_\alpha v_\beta+d_\beta v_\alpha=0\),
\(d_\beta\sum_\alpha d_\alpha^*v_\alpha=(k+1)v_\beta\).
This proves the displayed inverse with its indicated ordering. No inverse of a nilpotent charge is asserted.

The first subleading coefficient changes the total oscillator level by at most two, so \(\Omega_1\) has only levels \(0,2,4\). Its level-zero part is retained. Every operation in (ST18) is covariant, preserves residual neutrality and the physical normalizer, and gives an even invariant section. Also \(\langle\Omega_0,\Omega_1\rangle=0\).

## Physical residual and limit

Reconstruct the actual section, including the exact positive half-density, by

\[
u_{\rm app}
=\mathcal V^{-1}\left[
w(r)\bigl(\Omega_0+r^{-3/2}\Omega_1\bigr)
\right].
\tag{ST19}
\]

Multiply its fast fiber by the same smooth invariant conic cutoff used by the physical scalar-channel construction. Gaussian concentration makes the resulting section and derivative errors \(O(e^{-cr^3})\) relative to \(w\). The cutoff preserves the full gauge, Spin(9), Weyl and parity conditions.

The cancellation in (ST18) then yields actual exterior estimates in the flattened fast norm, uniformly over directions:

\[
\boxed{
\|Q_\alpha u_{\rm app}(r)\|_{\rm fast}
\le C\,w(r)r^{-5/2}\quad(\alpha=1,\ldots,16),\qquad
\|Hu_{\rm app}(r)\|_{\rm fast}
\le C\,w(r)r^{-2}.
}
\tag{ST20}
\]

The Hamiltonian bound follows either from the same exact expansion or from applying a charge to its retained residual. The finite oscillator coefficients and all their needed derivatives have the indicated bounds. In particular the estimates retain, rather than compress away, the excited and scalar-channel output of the correction.

These are estimates on the exterior field. An inner radial cutoff produces the additional actual collar source \([Q_\alpha,\chi]u_{\rm app}\), or \([H,\chi]u_{\rm app}\), which is not removed by (ST20). Normalizing an inner-cut field does not preserve a small relative collar defect automatically. No global ground quasimode, eigenvector, or vanishing compact incidence is inferred.

The new conclusion is that the first stable branch survives the actual symmetry tests and its first simultaneous transport equation. Thus those tests do not exclude a Schwartz ground vector. An exact exterior construction with controlled scalar tail, and its matching to the full compact core, remain separate tasks. The ground amplitude \(\mathsf A\), and the compact incidence \(GT\) realizing it, remain undetermined.

All constructions tensor with the identity on any finite external center Clifford spectator. The one-dimensional stable-line statement concerns the child fiber before that tensor product.
