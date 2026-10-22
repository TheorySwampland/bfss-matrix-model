# SU(4) mixed deep-product selection

Date: 2026-10-22. Batch: 078. Status: an actual mixed-weight selected response for the complete deep \(31\) source and point border. The entire low outer-momentum fiber uses critical weight one; the complementary fiber uses a fixed weight \(\sigma\in(1/2,1)\). Physical reconstruction is performed from admissible positive data through the original complete product before extracting source or modified-point coordinates. The result is a selected boundary range, not an unrestricted boundary action on every negative-weight source vector. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## One complete product fiber

Keep exactly

$$
H_0=H_3+T_y,\qquad
K=h_3+T_y=H_0+CC^*,\qquad
C=C_3\otimes1_y,
\qquad T_y=-\tfrac12\Delta_y.
\tag{1}
$$

The source \(C_3\) has every original proper row, frame copy and the finite child probe. Its probe coordinate is still infinite dimensional after tensoring with \(L^2_y\).

Let \(J\) include the complete selected modified-child point spaces and its genuine ground space, with their original multiplicities. Put
\[
P=JJ^*,\qquad Q=1-P,\qquad
k=\operatorname{diag}(0,e_1,\ldots,e_m)+T_y,
\]
\[
C_P=J^*C,\qquad C_Q=QC,\qquad
G_Q(z)=Q(K-z)^{-1}Q.
\]
All other child spectral components remain in \(Q\). In particular no continuum or unselected atom is deleted by this notation. The exact border is

$$
\mathbb B(z)=
\begin{pmatrix}
1-C_Q^*G_Q(z)C_Q&-C_P^*\\
-C_P&k-z
\end{pmatrix}.
\tag{2}
$$

The [complete source border](su4-complete-source-optical-border.md) proves its nonreal algebra and physical metric. The present construction supplies a specific admissible boundary range for this whole deep block.

## Mixed frame and its dual

Choose \(\nu>0\) and real smooth functions of \(T_y\) satisfying

$$
\kappa_0^2+\kappa_1^2=1,\qquad
\kappa_0=1\text{ on }[0,\nu],\qquad
\kappa_0=0\text{ on }[2\nu,\infty),\qquad
\kappa_1=0\text{ on }[0,\nu].
\tag{3}
$$

For example take the cosine and sine of one smooth angle. The same two operators act on every proper, probe, point and physical coordinate of this fixed deep product. They commute exactly with \(H_0,K,C,J,P,Q\), their nonreal resolvents, and the complete border (2). No row label determines its spatial weight.

Set \(w_0=1\), \(w_1=\sigma\), where \(1/2<\sigma<1\). For a weighted Hilbert or form scale \(\mathscr E_b\), define the negative mixed norm by

$$
\|u\|_{\mathscr E_-^{\mathrm{mix}}}^2
=\|\kappa_0u\|_{\mathscr E_{-1}}^2
+\|\kappa_1u\|_{\mathscr E_{-\sigma}}^2.
\tag{4}
$$

The form versions include their actual charge graphs. The positive source space is the dual of (4) under the original unweighted pairing. Equivalently its exact norm is

$$
\|f\|_{(\mathscr E_-^{\mathrm{mix}})^*}
=\inf_{f=\kappa_0f_0+\kappa_1f_1}
\left(
\|f_0\|_{\mathscr E_{-1}^*}^2
+\|f_1\|_{\mathscr E_{-\sigma}^*}^2
\right)^{1/2}.
\tag{5}
$$

These formulas retain the overlapping frame. Its range obeys \(\kappa_1u_0=\kappa_0u_1\); it is not the unrestricted direct sum of two independent channels. In the Hilbert case its negative quadratic metric is
\[
\kappa_0r^{-2}\kappa_0+\kappa_1r^{-2\sigma}\kappa_1.
\]
Outer position weights do not commute with the momentum caps. Neither (4) nor (5) replaces that metric by a pointwise diagonal weight.

For the physical product use the **outer** graph
\[
\mathcal V_b^{(y)}
=\{u:\langle y\rangle^bu\in D((H_0+1)^{1/2})\},
\qquad
\mathcal Y_b^{(y)}=(\mathcal V_{-b}^{(y)})^*.
\]
Write \(\mathcal V_-^{\mathrm{mix},y}\) for (4) on these graphs and \(\mathcal Y_+^{\mathrm{mix},y}\) for its exact dual (5).

On the original source space \(X_b\), the proper-row radius is \(\langle x,y\rangle\), while the probe radius is \(\langle y\rangle\). Denote the resulting spaces by \(X_-^{\mathrm{mix}}\) and its dual \(X_+^{\mathrm{mix}}\). On the finite point coordinates use outer \(H^1_b(y)\) and its \(H^{-1}_b(y)\) dual, with the same frame and weights.

## Complete product bound

The [asymmetric product source return](su4-asymmetric-product-source-return.md), equations (4), (16), gives the following two full-form inputs for an arbitrary nonnegative child operator, here \(H_3\):

$$
\begin{aligned}
R_0(z)\kappa_0^2:
\mathcal Y_1^{(y)}&\longrightarrow\mathcal V_{-1}^{(y)},\\
R_0(z)\theta(T_y):
\mathcal Y_a^{(y)}&\longrightarrow\mathcal V_{-b}^{(y)},
\qquad a,b>\tfrac12,
\end{aligned}
\tag{6}
$$

where \(R_0(z)=(H_0-z)^{-1}\), and the second line applies to a fixed smooth momentum factor \(\theta\) vanishing near zero. The constants are uniform on a fixed bounded real energy window and small nonzero imaginary parts. The first line has selected strong and reflected strong boundaries, including zero-speed fibers. The second has operator-norm continuous boundaries.

These inputs can also be read directly by resolving the entire \(H_3\) spectrum. The low cap uses the critical free weight-one theorem uniformly in the child energy. On the high cap every resonant outer momentum stays away from zero, so the positive-energy free estimate is uniform in that spectral parameter; the nonresonant large child-energy part is gapped. Weighted energy testing and reflected duality retain both the complete child charge and the outer derivative. No child nonthreshold assertion follows from the parent energy in this argument.

For data represented as in (5), the four output terms are
\[
\kappa_iR_0(z)\kappa_j f_j
=R_0(z)\kappa_i\kappa_j f_j.
\]
The \(00\) term uses the first line of (6). Every other term has a nonzero outer-momentum cap and uses its second line, with source weight \(w_j\) and output weight \(w_i\). Taking the infimum in (5) proves

$$
\boxed{
R_0(z):\mathcal Y_+^{\mathrm{mix},y}
\longrightarrow\mathcal V_-^{\mathrm{mix},y}
\quad\text{uniformly bounded}.
}
\tag{7}
$$

Both selected boundaries exist strongly in these exact spaces, with reflected strong continuity. Uniform boundedness and density pass the convergence from a fixed decomposition in (5) to its completion. The high and overlap blocks are norm continuous. A norm-continuity assertion for the whole critical block is not made.

Every original \(H_3\) atom remains in (7), through its exact summand \(\Pi_e(H_3)\otimes(T_y+e-z)^{-1}\). The original ground branch remains as well. The continuous child part includes the restored inherited \(211\) threshold. At a zero-speed fiber the low cap still carries weight one, so (7) is not a uniform \(\sigma/\sigma\) estimate across such a threshold.

## Actual source and point endpoints

The endpoint directions needed to use (7) are specific. For \(w\in\{1,\sigma\}\), the original bounded source column and the inequality \(\langle y\rangle\le\langle x,y\rangle\) give

$$
\begin{aligned}
C:X_w&\longrightarrow\mathcal Y_w^{(y)},\\
C^*:\mathcal V_{-w}^{(y)}&\longrightarrow X_{-w}.
\end{aligned}
\tag{8}
$$

Indeed \(C\) commutes with outer weights and is bounded from its original source Hilbert space to the physical Hilbert space. Positive total source weight therefore supplies positive outer weight. In the adjoint direction, negative outer physical weight supplies negative total source weight. Neither implication is reversed.

The point injection needs only its actual unweighted charge bound. Positivity of \(h_3\) gives \(Q_3J\in\mathcal B\) on the finite selected band, while \(J\) is isometric. Consequently

$$
\begin{aligned}
J:H^{-1}_w(y)&\longrightarrow\mathcal Y_w^{(y)},\\
J^*:\mathcal V_{-w}^{(y)}&\longrightarrow H^1_{-w}(y).
\end{aligned}
\tag{9}
$$

The first map is defined by adjunction of the second, with its displayed dual placements. No positive physical spatial moment of a modified-child eigenvector enters (9).

All these columns commute with the frame (3). Therefore (8)–(9) induce the same bounded maps between the exact mixed spaces. The actual [two-moment source estimate](su3-low-band-source-second-moment.md) also gives
\[
C_P:X_-^{\mathrm{mix}}\longrightarrow L^{2,\mathrm{mix}}_-(y),
\]
since it proves the original source maps for every absolute weight at most two. This makes the point forcing a well-defined negative-weight term in the coupled equation; it does not justify applying a separate free boundary inverse to it.

## Selected boundary triple

Take admissible positive data
\[
a\in X_+^{\mathrm{mix}},\qquad
b\in H^{-1,\mathrm{mix}}_+(y).
\]
Define the actual nonreal solution by

$$
\boxed{
\begin{aligned}
F_{a,b}&=Ca+Jb,\\
u(z)&=R_0(z)F_{a,b},\\
\xi(z)&=a+C^*u(z),\qquad
t(z)=J^*u(z).
\end{aligned}
}
\tag{10}
$$

Equations (7)–(9) prove

$$
\boxed{
\|u(z)\|_{\mathcal V_-^{\mathrm{mix},y}}
+\|\xi(z)\|_{X_-^{\mathrm{mix}}}
+\|t(z)\|_{H^{1,\mathrm{mix}}_-(y)}
\le C\left(
\|a\|_{X_+^{\mathrm{mix}}}
+\|b\|_{H^{-1,\mathrm{mix}}_+(y)}
\right).
}
\tag{11}
$$

The identity term \(a\) in \(\xi\) is allowed because the positive mixed source space embeds into the unweighted source Hilbert space, hence into its negative mixed space.

On the nonreal core, (10) is precisely the full inverse formula

$$
\binom\xi t
=
\begin{pmatrix}
1+C^*R_0(z)C&C^*R_0(z)J\\
J^*R_0(z)C&J^*R_0(z)J
\end{pmatrix}
\binom ab,
\qquad
\mathbb B(z)\binom\xi t=\binom ab.
\tag{12}
$$

Thus the construction keeps the full point border, including every source cross entry. It first solves the complete original product and then extracts its coordinates.

The selected triples \((u^\pm(E),\xi^\pm(E),t^\pm(E))\) are the strong limits of (10) in the spaces of (11). Data converging in the displayed positive norm have the same limit rule. They obey

$$
\begin{aligned}
(H_0-E)u^\pm&=Ca+Jb,\\
\xi^\pm-a&=C^*u^\pm,\qquad t^\pm=J^*u^\pm,\\
(k-E)t^\pm&=C_P\xi^\pm+b
\end{aligned}
\tag{13}
$$

in their admitted distributional form spaces.

On this selected range the reference-side expression \(G_Q^\pm C_Q\xi^\pm\) is defined as \(Qu^\pm\), equivalently by the nonreal limit in (12). This definition retains the selection and the physical reconstruction. An arbitrary \(\xi\in X_-^{\mathrm{mix}}\) need not make \(C\xi\) a negatively outer-weighted physical source, and (10) makes no such assertion. In particular no unrestricted boundary action of \(G_QC_Q\), or of the upper row of (2), on all negative source vectors is inferred.

The true modified-ground and dark degenerate point branches retain the exact reductions of the complete-source note. Their external forcing is included in \(b\); their selected homogeneous zero-source value is zero. Neither this reduction nor (12) removes original-child point thresholds from \(R_0\).

## Boundary continuity on actual compact sources

Let \(Z(E)\) be a norm-continuous compact column into the positive data space in (10), including finite columns as a special case. Strong selected continuity and the uniform bound (11) imply

$$
\boxed{
E\longmapsto
\bigl(u^\pm(E),\xi^\pm(E),t^\pm(E)\bigr)Z(E)
\quad\text{is norm continuous}.
}
\tag{14}
$$

This is uniform convergence on a compact image. It neither upgrades the entire critical resolvent to norm continuity nor permits a noncompact identity forcing to be treated as such a column.

The actual point-neck source has compactness at its exact weight \(2-\sigma\), so its appropriate positive source leg can use this principle. For the \(22\) complementary current, equation (26) of the asymmetric-product note explicitly extends compactness to every weight strictly below \(2-\sigma\). Choosing \(1<t<2-\sigma\) makes it an admissible compact critical source. A direct asymmetric return to output weight \(-\sigma\) at the exact sum-two endpoint is only bounded unless the actual source is compact at that endpoint; the strict compactness margin is retained here.

The original source operators and any massive or coisometric factors must occupy their literal slots before invoking (14). Independent inverses of duplicated fine rows are not supplied by this argument.

## Original scalar incidence

There is an actual boundedness check for the original scalar source multipliers in this mixed frame. Let \(c(x,y)\) be one of the fixed smooth conic incidence cutoffs, with
\[
|\nabla_yc(x,y)|\le C\langle x,y\rangle^{-1},
\]
and its original bounded inner collar. For either cap in (3),

$$
\boxed{
[\kappa_j(T_y),c]:X_b\longrightarrow X_{b+1}
\quad\text{boundedly for every fixed admitted }b.
}
\tag{15}
$$

The nonconstant part of each cap has a Schwartz convolution kernel in \(y\). On \(|y-y'|\le\langle x,y\rangle/2\), the multiplier difference is bounded by \(C|y-y'|/\langle x,y\rangle\), and the two total radii are comparable. On the complement, the Schwartz tail pays every fixed weight ratio. Weighted Schur integration proves (15), uniformly in the retained \(x\) variable and with the original finite source fiber.

Since \(X_-^{\mathrm{mix}}\subset X_{-1}\), (15) sends the commutator into \(X_0\). Applying
\[
\kappa_j c u=c\kappa_j u+[\kappa_j,c]u
\]
therefore proves that the literal scalar multipliers \(c_\theta,s_\theta\) are bounded on the mixed source space; their real adjoints are bounded on its exact dual. The same proof applies to a fixed matrix multiplier whose outer derivative has the same operator bound. No compactness on a source Hilbert space is inferred merely from a gain in spatial weight without local smoothing.

Equation (15) is a model source calculation. A physical embedding, a differentiated Gram entry, or a frame transition with an unbounded child derivative still requires its own established graph placement. Across different coarse centers, a Jacobi transformation can mix the two fine momenta. The cap in (3) must then be transported exactly, or replaced through a proved common fine-kinetic comparison; it cannot simply be relabeled as the other outer cap.

## Scope of the selected principal

Equations (10)–(13) provide an actual selected response of one complete deep \(31\) border on a mixed dual pair. The reconstructed field has the stronger outer negative graph needed for point extraction without modified-atom moments. Its admissible forcing has a positive outer dual norm, so the full absorption-limit argument may be applied to this complete field with its original physical metric.

The construction does not solve the entire geometric interface network. The full unpenalized retained child field exposed by the deep fast/slow decomposition still has to be matched to the \(211\) and \(22\) principal with the exact kinetic connection, scalar incidence, frame maps and source metric. The selected inverse is available for actual positive cross sources once their original placements have been proved; generic negative-weight point forcing remains inside the complete coupled relation. No global physical kernel identification or optical zero of the separate dressed regular response is asserted here.
