# Actual slow Clifford defect

The fermionic charge in the modified moving-slice momentum is not an auxiliary connection commuting with the slow kinetic Clifford coefficients. Symmetrizing the corresponding slow supercharge produces a cubic multiplier, whose square generates a different first-order connection. The difference survives the average over the sixteen supercharges. It is nonzero in the actual two-block \(SU(2)\) geometry, where the additional nonlinear normal vector field vanishes identically.

This identifies an exact missing term in a proposed covariant slow-supercharge reduction. It does not exclude a reduction using the transported full Clifford frame, or cancellations with the fast supercharge. The defect and its cubic primitive have the appropriate rank-defect norm scale; the unresolved issue is their occurrence as a first-order term, rather than only as a curvature multiplier.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read in full. The Markdown style skill was applied. The displayed moving momentum is taken from [moving normal slice density](moving-normal-slice-density.md), without rederiving its density or metric estimates. The cubic norm and Clifford derivative row estimates are inputs from [intrinsic Gauss cubic norm](intrinsic-gauss-cubic-norm.md) and [Gauss connection curvature](gauss-connection-curvature.md). This new deduction has not undergone independent review.

## Ordered momentum and symmetric connection

Use the notation of the moving-slice note, with slow coordinate index \(\mu=(I,h)\), offblock color space \(\mathfrak m\), and normal coordinates \(Y\). Set

\[
\mathsf V=\mathsf K C^*,\qquad
\mathsf A=\mathsf K M^{-1/2},\qquad
\mathcal C_\mu=\sum_{a\in\mathfrak m}\mathsf A_{\mu a}G_F^a.
\tag{1}
\]

The notation \(\mathcal C_\mu\) distinguishes the fermionic charge multiplier from the geometric map \(C=P_HG_YM^{-1/2}\). The exact momentum from that note is

\[
\widehat p_\mu=-iX_\mu+\mathcal C_\mu,
\qquad
X_\mu=D_\mu+\mathsf V_{\mu r}\partial_{Y_r}.
\tag{2}
\]

The natural normal-frame horizontal derivative \(D_\mu\) has zero divergence in the reference measure \(db\,dY\). Let

\[
d_\mu=\operatorname{div}X_\mu
=\operatorname{div}_Y\mathsf V_\mu,
\qquad
P_\mu=-i\left(X_\mu+\frac12d_\mu\right),
\qquad
\Pi_\mu=P_\mu+\mathcal C_\mu.
\tag{3}
\]

Both \(P_\mu\) and \(\Pi_\mu\) are formally symmetric on the compact chart core. The ordered momentum itself is \(\widehat p_\mu=\Pi_\mu+id_\mu/2\). Consequently its actual form satisfies the exact identity

\[
\boxed{
\frac1{2N}\sum_\mu\widehat p_\mu^*\widehat p_\mu
=\frac1{2N}\sum_\mu\Pi_\mu^2+V_{\rm div},
\quad
V_{\rm div}=\frac1{2N}\sum_\mu
\left(\frac12X_\mu d_\mu+\frac14d_\mu^2\right).
}
\tag{4}
\]

Indeed \([\Pi_\mu,d_\mu]=-iX_\mu d_\mu\), because the charge multiplier commutes with the scalar divergence. Equation (4) is an identity, not a bound on \(V_{\rm div}\). The scalar density and divergence estimates remain in the moving-slice calculation.

## Clifford commutator

For each supercharge label \(\alpha\), write

\[
t_{\alpha,Ih}=\sum_\beta\Gamma^I_{\alpha\beta}\psi_\beta^h,
\qquad
\{t_{\alpha\mu},t_{\alpha\nu}\}=\delta_{\mu\nu}.
\tag{5}
\]

The orbital operators \(P_\mu\) commute with every \(t_{\alpha\nu}\). In contrast, in the convention
\(G_F^a=-\tfrac i2f^{abc}\sum_\beta\psi_\beta^b\psi_\beta^c\),

\[
\boxed{
[\mathcal C_\mu,t_{\alpha,Jk}]
=i\sum_{a\in\mathfrak m,c,\beta}
\mathsf A_{\mu a}f^{akc}\Gamma^J_{\alpha\beta}\psi_\beta^c.
}
\tag{6}
\]

Since \([\mathfrak m,\mathfrak k]\subset\mathfrak m\), the right side is a fast Majorana multiplier. It is generally nonzero. No residual singlet condition makes this local Clifford commutator vanish.

Let \(L_\alpha(b)\) be the ordinary inherited slow potential supercharge. Define the symmetric candidate slow supercharge by

\[
\begin{aligned}
\widetilde Q_\alpha
&=\frac1{2\sqrt N}\sum_\mu
\{t_{\alpha\mu},\Pi_\mu\}+L_\alpha
=Q_\alpha^{\rm orb}+S_\alpha,\\
Q_\alpha^{\rm orb}
&=\frac1{\sqrt N}\sum_\mu t_{\alpha\mu}P_\mu+L_\alpha,
\qquad
S_\alpha=\frac1{2\sqrt N}\sum_\mu
\{t_{\alpha\mu},\mathcal C_\mu\}.
\end{aligned}
\tag{7}
\]

The multiplier \(S_\alpha\) is pure Clifford degree three: the anticommutator cancels the degree-one contraction. The unsymmetrized expression \(N^{-1/2}\sum t_{\alpha\mu}\Pi_\mu\) differs from its adjoint by the nonzero contraction in (6), so it cannot be used as a symmetric supercharge without this ordering step.

For any even multiplier \(C\), the Clifford relation gives

\[
\{t_\nu,\{t_\mu,C\}\}
=2\delta_{\mu\nu}C+[t_\mu,[C,t_\nu]].
\tag{8}
\]

It follows that

\[
\boxed{
\sqrt N\{t_{\alpha\nu},S_\alpha\}
=\mathcal C_\nu+\mathcal R_{\alpha\nu},
\qquad
\mathcal R_{\alpha\nu}
=\frac12\sum_\mu
[t_{\alpha\mu},[\mathcal C_\mu,t_{\alpha\nu}]].
}
\tag{9}
\]

Every \(\mathcal R_{\alpha\nu}\) is Hermitian and of Clifford degree two. Denote the spinor average by an overline. Explicitly,

\[
\boxed{
\overline{\mathcal R}_{Jk}
=\frac{i}{16}
\sum_{I,h,a,c,\beta,\gamma}
\mathsf A_{Ih,a}f^{akc}
(\Gamma^I\Gamma^J)_{\beta\gamma}
\psi_\beta^h\psi_\gamma^c.
}
\tag{10}
\]

The slow and fast color supports in this expression are disjoint. There is therefore no scalar Clifford contraction hidden in (10). The sixteen-spinor average leaves a gamma-matrix product and does not generally annihilate the expression.

## Exact square separation

The operators \(P_\mu\) are the half-density lifts of the vector fields \(X_\mu\). Hence \([P_\mu,P_\nu]\) is the half-density lift of a vertical vector-field bracket, and is at most first order in the normal coordinates. Put

\[
\Xi_\alpha
=\frac1{4N}\sum_{\mu,\nu}
[t_{\alpha\mu},t_{\alpha\nu}]
[P_\mu,P_\nu].
\tag{11}
\]

Let \(V_s+F_s\) denote the unchanged slow quartic and Yukawa terms. The ordinary averaged supercharge algebra, with only the momenta replaced by \(P_\mu\), gives

\[
\overline{(Q_\alpha^{\rm orb})^2}
=\frac1{2N}\sum_\mu P_\mu^2+V_s+F_s+\overline\Xi.
\tag{12}
\]

To see why no other replacement term occurs, note that \(L_\alpha\) depends only on \(b\), so \([P_\mu,L_\alpha]=-i\partial_\mu L_\alpha\). The averaged first-order gauge source cancels by the same spinor trace as for ordinary slow momentum. The only new kinetic commutators are the displayed orbital curvature terms. A positive scalar regulator may be added to both Hamiltonian sides separately; it is not represented as a new supercharge square here.

Define the exact multipliers

\[
F_{\mathcal C}=\overline{\{L_\alpha,S_\alpha\}},
\qquad
R_0=-\frac{i}{32\sqrt N}
\sum_{\alpha,\mu}[t_{\alpha\mu},X_\mu S_\alpha],
\qquad
W_{\mathcal C}=\frac1{2N}\sum_\mu\mathcal C_\mu^2.
\tag{13}
\]

Here \(R_0\) is pure Clifford degree four. Symmetric ordering, using (9), yields

\[
\overline{\left\{
N^{-1/2}\sum_\mu t_{\alpha\mu}P_\mu,S_\alpha
\right\}}
=\frac1{2N}\sum_\mu
\{\mathcal C_\mu+\overline{\mathcal R}_\mu,P_\mu\}+R_0.
\tag{14}
\]

For the actual ordered modified slow form

\[
H_{\rm slow}^{\widehat p}
=\frac1{2N}\sum_\mu\widehat p_\mu^*\widehat p_\mu+V_s+F_s,
\]

equations (4), (12), and (14) give the exact decomposition

\[
\boxed{
\begin{aligned}
H_{\rm slow}^{\widehat p}
={}&\overline{\widetilde Q_\alpha^2}
-\overline\Xi-F_{\mathcal C}-R_0
-\overline{S_\alpha^2}+W_{\mathcal C}+V_{\rm div}\\
&-\frac1{2N}\sum_\mu
\{\overline{\mathcal R}_\mu,P_\mu\}.
\end{aligned}
}
\tag{15}
\]

In particular the last line is a genuine extra first-order operator. It is not included in the orbital curvature \(\overline\Xi\), the covariant derivative of the cubic \(R_0\), or the potential anticommutator \(F_{\mathcal C}\). No identification of \(F_{\mathcal C}\) with a physical longitudinal Yukawa correction is assumed in (15).

## Rank-defect norm scale

Write \(\Delta=\dim\mathfrak m\), \(M\succeq g^2I\), and retain the tube parameter \(\kappa=6K/g<1\) of the moving-slice note. Its coefficient estimate gives

\[
\|\mathsf A\|
\le b_\kappa\frac\kappa g,
\qquad
b_\kappa=\frac{2+\kappa}{(1-\kappa)^2}.
\tag{16}
\]

The cubic in (7) has distinguished coefficient map \(k_\alpha\mathsf A:\mathfrak m\to\) the full Majorana coefficient space. The offblock distinguished-leg estimate in the intrinsic cubic note permits an arbitrary numerical contraction on this leg, including a target in slow color. Thus

\[
\boxed{
\sup_\alpha\|S_\alpha\|^2
\le C\frac{n\Delta}{N}\|\mathsf A\|^2
\le C_\kappa\frac{n\Delta\kappa^2}{Ng^2}.
}
\tag{17}
\]

The offblock gauge-current row and the cubic Clifford derivative row likewise give

\[
\boxed{
\sum_\mu\mathcal C_\mu^2,
\quad
\sum_\mu(\mathcal C_\mu+\overline{\mathcal R}_\mu)^2,
\quad
\sum_\mu\overline{\mathcal R}_\mu^2
\preceq C_\kappa\frac{n\Delta\kappa^2}{g^2}I.
}
\tag{18}
\]

For the first row, contract \(\sum_{a\in\mathfrak m}(G_F^a)^2\preceq Cn\Delta I\) by \(\mathsf A\). For the second, apply the known degree-three derivative bound \(\sum_\mu\{t_{\alpha\mu},S_\alpha\}^2\preceq18\|S_\alpha\|^2I\), average, and use (9). The third follows by subtraction and operator Cauchy–Schwarz. These estimates are uniform on the full inherited fermion module; they need no fermion-state factorization.

Equation (18) controls the multiplier coefficient of the remaining first-order term, not that term by itself. Absorbing its momentum factor by Cauchy–Schwarz changes a kinetic coefficient. A comparison of complete slow Hamiltonians would still have to retain the accompanying Yukawa and potential terms. No such heat comparison is inferred from (18).

## Actual two-block example

Take \(SU(2)\), with \(t^a=\sigma_a/\sqrt2\) and \(f^{abc}=\sqrt2\epsilon^{abc}\). Split into two singleton blocks, so \(\mathfrak k=\mathbb Rt^3\), \(\mathfrak m=\operatorname{span}(t^1,t^2)\). At the chart point

\[
b_9=R t^3,
\qquad Y_1=y t^1,
\qquad b_I=Y_J=0\quad(I\ne9,\ J\ne1),
\qquad R>0,
\tag{19}
\]

one has \(G_b^*Y=0\) and \(M=2R^2I_{\mathfrak m}\). Because \([\mathfrak m,\mathfrak m]\subset\mathfrak k\), the geometric map \(C=P_HG_YM^{-1/2}\) vanishes identically for this two-block partition. Thus \(\mathsf V=0\) and \(d_\mu=0\); there is no nonlinear normal vector field or divergence defect in this example.

At (19), \(G_b^*G_Y=0\), so \(L=I\), and \(B\) has the single nonzero entry \(B_{(1,3),2}=y/R\). Hence the exact charge coefficient is

\[
\boxed{
\mathcal C_{(1,3)}=aG_F^2,
\qquad a=\frac{\sqrt2y}{R^2+y^2},
\qquad \mathcal C_{(J,3)}=0\quad(J\ne1).
}
\tag{20}
\]

Here \(G_F^2=-i\sqrt2\sum_\beta\psi_\beta^3\psi_\beta^1\). Substitution into (10) gives

\[
\boxed{
\overline{\mathcal R}_{(J,3)}
=\frac{ia\sqrt2}{16}
\sum_{\beta,\gamma}(\Gamma^1\Gamma^J)_{\beta\gamma}
\psi_\beta^3\psi_\gamma^1,
\qquad
\overline{\mathcal R}_{(1,3)}=-\frac1{16}\mathcal C_{(1,3)}.
}
\tag{21}
\]

For \(J\ne1\), the gamma product is a nonzero matrix, and the mixed slow-fast Clifford monomials are linearly independent. Thus these transverse components are nonzero whenever \(y\ne0\), although the corresponding components of the actual charge connection vanish. The first-order connection generated by the averaged symmetric slow-supercharge square has component \(15\mathcal C_{(1,3)}/16\) in direction \((1,3)\), and has the additional transverse components in (21).

This is a local identity in the actual moving-slice coefficients, within the small tube for \(|y|/R\) sufficiently small. It isolates the Clifford incompatibility from nonlinear orbital and scalar-density effects. A successful full reduction may instead transport the slow kinetic Clifford coefficients so that the total connection is Clifford compatible, or use the complete ambient supercharge and its slow-fast cross terms. Treating the fixed slow Clifford coefficients and the charge in (20) as a commuting auxiliary connection omits the explicit term in (15).
