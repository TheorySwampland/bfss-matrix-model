# BFSS axial port dynamical cubic jet

Date: 2026-10-23. Batch: 086. Status: the next configuration and momentum jet in an explicitly orthogonal canonical gauge. The unit [ENTRY](../ENTRY.md) was reread fully. Inputs are the [exact factor](bfss-axial-cubic-factor.md), [frozen periodic cell](core-axial-sixth-cell.md), and [previous canonical launch](bfss-axial-port-canonical-lift.md). No earlier coefficient evaluation or trajectory is rerun.

The cubic frozen-cell correction is not the full cubic dynamical reconstruction. A slow-acceleration term changes the cubic \(b\) coefficient. It vanishes at the central point \(y=0\), but changes the derivative in \(y\), hence the central momentum launch at weight four. The new coefficient is one orthogonal Green value, defined below. The previously retained launch orders are unaffected.

## Convention

First take breathing amplitude \(A=1\), with primes denoting fast physical time derivatives. Use

$$
q''=-2q^3,\qquad q'^2=1-q^4,\qquad q(0)=1,\qquad
\mu=\langle q^2\rangle,\qquad U''=-q,\quad \langle U\rangle=0.
$$

To distinguish two quantities previously denoted by the same letter, set

$$
k_0=\langle qU\rangle,\qquad
W'=q^2-\mu,\quad W(0)=0,\qquad
g=-q'-qW,\qquad K=q^3-q'W.
$$

The linear cubic Floquet reconstruction and its identities are

$$
b=qy+gP_c,\qquad p_b=q'y+KP_c,\qquad
g'=K+\mu q,\qquad K'=-2q^2g+\mu q'.
\tag{1}
$$

The leading canonical normal Hamiltonian is

$$
H_4=\frac12P_s^2-\frac\mu2P_c^2+\mathcal V_4(x,y),
\qquad
\mathcal V_4=\frac\kappa4x^4-9\mu x^2y^2+\frac34y^4.
\tag{2}
$$

Thus \(\dot x=P_s\), \(\dot y=-\mu P_c\), and \(\dot P_c=-\mathcal V_{4,y}\), where

$$
\mathcal V_{4,y}=-18\mu x^2y+3y^3.
\tag{3}
$$

Weight counts \(x,y\) as one and \(P_s,P_c\) as two. Time reversal fixes the turning section and maps the slow momenta to their negatives. Configuration is therefore even in those momenta on that section. Its weight-three part is determined by the zero-momentum reconstruction.

## Dynamical cell equation

Write the zero-momentum cubic configuration correction as \(B_3\), reserving \(W_3\) for the frozen-cell correction. The lower configuration terms are

$$
(r,s,b)=(q,0,0)+(0,x,qy)
+\left(-\frac{y^2q}{12},\ \frac{\sqrt3}{2}x^2U-\frac5{2\sqrt3}y^2q,\ \frac5{\sqrt3}xy\right)
+B_3+\cdots.
\tag{4}
$$

The unprojected cubic force source in the \(b\) equation is

$$
N_b=x^2y\left(-5q^2U-\frac{31}2q\right)+9y^3q^3.
\tag{5}
$$

It satisfies \(\langle qN_b\rangle=\mathcal V_{4,y}\). The frozen cell removes the orthogonal kernel component:

$$
D_b=N_b-\frac q\mu\mathcal V_{4,y},
\qquad J_b=-\partial_t^2-2q^2,\qquad W_{3,b}=J_b^\dagger D_b.
\tag{6}
$$

For the dynamical reconstruction, the Hamiltonian vector field also differentiates \(gP_c\). At \(P_s=P_c=0\), the physical velocity through weight three is

$$
p_b=q'y+W_{2,b}'+B_{3,b}'-g\mathcal V_{4,y}+\cdots.
\tag{7}
$$

When differentiating (7), retain the linear term \(KP_c\) before setting \(P_c=0\). Its derivative contributes \(-K\mathcal V_{4,y}\). Consequently the exact \(b\) equation gives

$$
\boxed{J_bB_{3,b}=N_b-(2g'-\mu q)\mathcal V_{4,y}.}
\tag{8}
$$

This is the missing term in a frozen-loop identification. The lower quadratic responses do not add another weight-three acceleration term: differentiating a quadratic configuration correction twice in slow time first produces weight four.

Define

$$
C=\left(\mu+\frac1\mu\right)q-2g'
=\left(\frac1\mu-\mu\right)q-2K,
\qquad \psi=J_b^\dagger C,\qquad \langle q\psi\rangle=0.
\tag{9}
$$

These are even, half-antiperiodic functions. The inverse is well defined because

$$
\langle qg'\rangle=\frac{1+\mu^2}{2},
\qquad
\langle qC\rangle=0.
\tag{10}
$$

For example, (10) follows from \(g'=K+\mu q\), \(\langle q^4\rangle=1/3\), and

$$
\langle qq'W\rangle
=-\frac12\langle q^2W'\rangle
=-\frac12\left(\frac13-\mu^2\right).
$$

In the orthogonal cubic gauge, (8) therefore has the unique solution

$$
\boxed{B_{3,b}=W_{3,b}+\psi\mathcal V_{4,y}.}
\tag{11}
$$

The shear has constant kernel and no periodic momentum column. Its slow acceleration is \(\ddot x=-\mathcal V_{4,x}\), precisely the constant source removed by orthogonal projection. Hence \(B_{3,s}=W_{3,s}\), with no analogue of (11). The radial block has no leading slow configuration column and no additional weight-three acceleration source.

Equivalently, the linear cubic reconstruction with slowly varying orthogonal coordinate begins

$$
b=qy-\frac g\mu\dot y+\frac\psi\mu\ddot y+\cdots.
\tag{12}
$$

Since \(\ddot y=\mu\mathcal V_{4,y}\) at leading order, (12) gives (11). The correction is a slow-acceleration response; it is not a displacement of the fast turning phase.

## Orthogonal canonical gauge

The required gauge condition at cubic configuration order is

$$
\langle B_{3,s}\rangle=0,\qquad
\langle qB_{3,b}\rangle=0.
\tag{13}
$$

It is compatible with canonical normal variables. If a pre-existing canonical chart has cubic kernel components \(c_s(x,y)\) and \(q c_b(x,y)\), set \(Q_{\rm new}=Q_{\rm old}+c_3(Q_{\rm old})\) and transform the momenta by the inverse transpose Jacobian. Reexpressing the reconstruction in \(Q_{\rm new}\) removes those components. This time-independent cubic point change, equivalently a resonant generator cubic in \(Q\) and linear in \(P\), preserves the leading Hamiltonian (2) and changes weight-six coefficients. It also fixes the corresponding momentum change at weight four.

Condition (13) is an additional choice beyond merely making every nonresonant Lie generator have zero fast mean. The distinction already appears in the pure shear sector. Put \(a=1/(2\sqrt3)\), \(V'=U\), and \(\langle V\rangle=0\). The cubic homological hierarchy there contains

$$
G_{3,3}=aU'x^3,\qquad
G_{3,4}=-3aUx^2P_s,\qquad
G_{3,5}=6aVxP_s^2.
$$

In the convention old coordinates \(=\exp(-X_{G_3})\) of new coordinates, the second Lie term in \(s\), evaluated at \(P_s=0\), is

$$
\left(9a^2U^2-18a^2VU'\right)x^3.
$$

Its mean is \(27a^2\langle U^2\rangle x^3=(9/4)\langle U^2\rangle x^3\). A quartic generator with zero fast mean contributes zero to that mean. Thus a resonant cubic coordinate adjustment is actually needed if one starts with the zero-mean Lie gauge and then imposes (13). The previous quadratic launch agrees in both gauges; the distinction begins at the order considered here.

## Turning-section coefficient

Let

$$
\alpha=\frac{\sqrt3}{2}U(0),\qquad
\beta=\frac5{\sqrt3},\qquad
\gamma=\frac5{2\sqrt3},\qquad
f=qU-k_0,\qquad h=q^3-\frac{q}{3\mu}.
$$

The frozen coefficients supplied by the cell are

$$
\begin{aligned}
\sigma&=\frac32(J_s^\dagger f)(0),&
\tau&=-18(J_s^\dagger(q^2-\mu))(0),\\
\rho_{\rm cell}&=\frac52\left(U(0)-\frac{k_0}\mu\right),&
\chi_{\rm cell}&=9(J_b^\dagger h)(0),
\end{aligned}
\qquad J_s=-\partial_t^2.
\tag{14}
$$

The actual orthogonal dynamical coefficients are

$$
\boxed{\rho=\rho_{\rm cell}-18\mu\psi(0),\qquad
\chi=\chi_{\rm cell}+3\psi(0).}
\tag{15}
$$

Restoring amplitude \(A\), the turning-section configuration through weight three is

$$
\begin{aligned}
s&=x+\frac{\alpha x^2-\gamma y^2}{A}
+\frac{\sigma x^3+\tau xy^2}{A^2}+O_{\mathrm w}(4),\\
b&=y+\frac{\beta xy}{A}
+\frac{\rho x^2y+\chi y^3}{A^2}+O_{\mathrm w}(4).
\end{aligned}
\tag{16}
$$

The cubic amplitude factor follows because the Jacobi operator scales as \(A^2\), while the force source in (8) is amplitude independent. Momentum dependence in the positions can first enter at weight four, by time reversal.

## Momentum and fast coupling

On the true fixed-energy section \(p_r=0\), the exact symplectic form is \(ds\wedge dp_s+db\wedge dp_b\). A reversible canonical map with zero-momentum configuration \(f_A\) therefore has

$$
\binom{p_s}{p_b}=(Df_A)^{-\mathsf T}\binom{P_s}{P_c}
+O(|P|^3).
\tag{17}
$$

Using the configuration polynomial (16), (17) determines the full momentum jet through weight four. At the central launch \(y=0\), it reduces to

$$
\boxed{\begin{aligned}
p_s&=\left[1-\frac{2\alpha x}{A}
+\frac{(4\alpha^2-3\sigma)x^2}{A^2}\right]P_s+O_{\mathrm w}(5),\\
p_b&=\left[1-\frac{\beta x}{A}
+\frac{(\beta^2-\rho)x^2}{A^2}\right]P_c+O_{\mathrm w}(5).
\end{aligned}}
\tag{18}
$$

In particular, replacing the frozen \(\rho_{\rm cell}\) by the dynamical \(\rho\) changes the weight-four cubic momentum by \(18\mu\psi(0)x^2P_c/A^2\). Although (11) itself vanishes at \(y=0\), this momentum change generally does not.

There is no additional central fast-variable contribution at this order. At canonical fast phase zero, the prior lift gives \(p_r=O_{\mathrm w}(4)\) and \(r_x=O_{\mathrm w}(2)\). Their contribution \(p_r r_x\,dx\) to the central one-form begins at weight six. The projection to the physical radial turn takes time \(O_{\mathrm w}(4)\); at \(y=0\), it changes normal positions and momenta only at weight six or higher. Neither mechanism changes (18). Equivalently, the Hamiltonian-flow identification of the two fixed-energy sections preserves their reduced symplectic forms.

## Scope of the sixth cell

The frozen stationary cell and its Green expressions remain a defined variational calculation. Equation (11) prevents identifying its sixth scalar coefficient with the canonical dynamical \(H_6(Q,0)\) in gauge (13) without the corresponding slow-derivative and fixed-fast-action reduction. Acceleration-squared terms already have weight six, and the resonant cubic coordinate change in the gauge discussion also changes a sixth coefficient through reexpression of \(\mathcal V_4\). This note does not complete that sixth-order Hamiltonian reduction.

The previous launch retained configuration only through weight two and momentum only through weight three. All corrections here lie inside its stated \(O(\delta^3)\) configuration and \(O(\delta^4)\) momentum omissions. Its conditional \(O(\delta^6)\) action comparison therefore survives. Neither an improved action order nor a certified finite-amplitude launch error follows from (16)–(18) alone. Numerical evaluation and enclosure of the new Green value \(\psi(0)\) are separate from this derivation.
