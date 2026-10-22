# SU(4) positive-energy mixed probe

Date: 2026-10-22. Batch: 079. Status: the literal complete-source probe subblock is bounded and has selected norm boundaries on one common critical/regular momentum frame. A sufficiently small outer low-momentum cap lies entirely in a fixed positive, atom-free chart of the unchanged modified child. The critical probe estimate there and the regular estimate through shifted child energy zero fit the same frame. This is a coordinate bound and its exact dual; it supplies no positive source gain for an undecaying probe. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Fixed energy and cap

Keep the actual reference, source and probe

$$
h=H_3+C_3C_3^*,\qquad C_3=(C_{3,\mathrm{proper}},B_3),
\qquad T_y=-\tfrac12\Delta_y.
\tag{1}
$$

The finite child probe still has the full spectator space \(\mathbb C^m\otimes L^2_y\). The source includes every original proper row and frame copy. Fix the parent interval \(\mathcal I\Subset(0,M_{\mathrm{ref}})\) inside the atom-free neighborhood used for this same \(h\). Choose a slightly larger compact interval \(J_+\Subset(0,M_{\mathrm{ref}})\) which is also atom-free and contains a neighborhood of \(\mathcal I\).

There is a number \(\nu>0\), chosen once, such that

$$
E-t\in J_+\quad
(E\in\mathcal I,\ 0\le t\le3\nu),
\qquad 3\nu<\tfrac12\inf\mathcal I.
\tag{2}
$$

This uses the actual atom-free neighborhood, not only a lower bound for the parent energy. Equivalently one may take \(\nu\) smaller than both its fixed spectral margin and the point clearance in [inherited threshold reference](su4-inherited-threshold-reference.md), equation (5). The reference and its point spectrum are not varied to obtain (2).

Let \(\kappa_0(T_y),\kappa_1(T_y)\) be exactly the cosine/sine frame of [mixed deep-product selection](su4-mixed-deep-product-selection.md), equation (3):

$$
\kappa_0^2+\kappa_1^2=1,\qquad
\kappa_0=1\text{ for }T_y\le\nu,\qquad
\kappa_0=0\text{ for }T_y\ge2\nu.
\tag{3}
$$

The same operators act on all proper, probe, point and physical slots of this product. In particular the shifted-child threshold \(E-T_y=0\) lies wholly in the region \(\kappa_1=1\), uniformly for \(E\in\mathcal I\).

Retain a fixed smooth outer kinetic cap \(\eta(T_y)\), compactly supported and equal to one on a neighborhood of every resonant sphere under consideration and of \([0,2\nu]\). This is the bounded exterior-energy piece of the original coordinate reduction. The present result concerns this literal capped operator; it makes no new claim about an uncapped high-coordinate-energy tail.

## Literal reduced probe

Let \(P=JJ^*\) include the genuine modified ground and every selected modified-child point eigenspace that meets the shifted-energy range of \(\eta\), with their whole multiplicities, and set \(Q=1-P\). The established atom-free zero window and compact positive-band finiteness make this a finite child family. Other spectral components remain inside \(Q\).

Keep the original jointly normalized whole-band dressing \(Q_d(z)\), its supported child radial extensions, and its reflected family \(Q_d^\sharp(z)=Q_d(\bar z)^*\). Before any outer physical cone multiplier, these maps are translation invariant in \(y\). Define

$$
\begin{aligned}
G_Q(z)&=Q(h+T_y-z)^{-1}Q,\\
\mathcal T_B(z)
&=C_3^*Q_d(z)G_Q(z)Q_d^\sharp(z)(B_3\otimes1_y)\eta(T_y).
\end{aligned}
\tag{4}
$$

Every factor in (4) commutes with (3). On a proper source component put \(R=\langle x\rangle\), and on a probe output put \(R=1\). The complete source radius is \(\varrho_s=(R^2+|y|^2)^{1/2}\). Denote its Hilbert scale by \(X_b\).

For fixed \(1/2<\sigma<1\), use the exact negative mixed norms

$$
\begin{aligned}
\|c\|_{L^{2,\mathrm{mix}}_-}^2
&=\|\kappa_0c\|_{L^2_{-1}(y)}^2
+\|\kappa_1c\|_{L^2_{-\sigma}(y)}^2,\\
\|\xi\|_{X^{\mathrm{mix}}_-}^2
&=\|\kappa_0\xi\|_{X_{-1}}^2
+\|\kappa_1\xi\|_{X_{-\sigma}}^2.
\end{aligned}
\tag{5}
$$

Their positive spaces are the exact unweighted-pairing duals. They retain the overlap relation \(\kappa_1c_0=\kappa_0c_1\), rather than two independent coefficient copies.

## Critical low-cap estimate

By (2), a fixed positive child cutoff \(\theta\in C_c^\infty((0,M_{\mathrm{ref}}))\), equal to one near \(J_+\), obeys
\[
\theta(E-T_y)\kappa_0(T_y)=\kappa_0(T_y).
\]
Choose a fixed padded cap \(\widetilde\kappa_0(T_y)\), equal to one on \([0,2\nu]\) and zero for \(T_y\ge3\nu\). Thus the actual [probe first-moment estimate](su4-probe-return-first-moment.md), equations (15)–(21), applies directly to (4) on this padded cap. It gives

$$
\boxed{
\mathcal T_B(z)\widetilde\kappa_0:
L^2_{-1}(y)\longrightarrow X_{-1}
\quad\text{uniformly, with selected norm boundaries}.
}
\tag{6}
$$

The fixed finite projection in (4) can be larger than the projection used in one local positive chart. This does not require weighted boundedness of that projection. Every additionally subtracted point term is spectrally separated from \(J_+\); its finite projection is bounded \(\mathcal Y_a\to\mathcal D_{-b}\) for \(a,b\ge0\), using only the modified eigenvectors' unweighted charge graphs. The separated first and second resolvent factors are therefore bounded in the same physical placements as the local estimate. Applying the original extraction endpoints gives the same symbol bounds.

More explicitly, the Fourier symbol \(m_0(p,z)\) of the padded low-cap operator has

$$
\sup_{p,z}\|m_0(p,z)\|\le C,\qquad
\sup_{p,z}\|R^{-1+\epsilon}\partial_{p_k}m_0(p,z)\|\le C_\epsilon,
\qquad 0<\epsilon<\tfrac14.
\tag{7}
$$

These are the actual reduced derivative-resolvent placements with the literal \(Q_d^\sharp B_3\) endpoint. The identity \(c=v_0+\sum y_kv_k\), with \(\sum\|v_k\|_2^2\le C\|c\|_{L^2_{-1}}^2\), and \(\varrho_s^{-1}\le R^{-1}\) prove (6). No derivative estimate through shifted child energy zero is needed in (7).

## Regular high-cap estimate

Choose a second fixed padded cap \(\widetilde\kappa_1\), zero near \(T_y=0\) and equal to one on \(\operatorname{supp}\kappa_1\cap\operatorname{supp}\eta\). There is also a uniform bound

$$
\boxed{
\mathcal T_B(z)\widetilde\kappa_1:
L^2_{-\sigma}(y)\longrightarrow X_{-\sigma},
\qquad \tfrac12<\sigma<1,
}
\tag{8}
$$

with selected norm boundaries. Here is the precise assembly of the already established symbol inputs.

Near shifted child energy zero, choose
\[
\max\{0,\sigma-\tfrac12\}<q<a<\tfrac12,
\qquad \sigma<\beta<\tfrac12+q.
\]
The actual [positive probe Hölder closure](su4-positive-probe-holder-closure.md), equation (22), gives the weighted \(C^\beta\) symbol with output factor \(R^{-a}\). Its ordinary unweighted symbol is bounded. Since \(a<\sigma<\beta\), the [fractional total-weight lemma](mixed-weight-fractional-symbol-bound.md), equation (4), applies. Subtracting the other retained point terms near zero only changes an analytic, spectrally separated family in these placements.

On a compact positive shifted-energy interval away from zero, the reduced first-moment estimate supplies the analog of (7), including at every retained point level after its exact pole has been subtracted. It also supplies every subcritical total weight required in (8). To see this last implication without an unjustified weight comparison, put \(b=1-\epsilon\) and choose
\[
\sigma<\alpha<\min\{1,\sigma/b\}.
\]
Hilbert-space interpolation of the output radius gives

$$
\begin{aligned}
\|R^{-\alpha b}(m(p,z)-m(p',z))\|
&\le
\|m(p,z)-m(p',z)\|^{1-\alpha}
\|R^{-b}(m(p,z)-m(p',z))\|^\alpha\\
&\le C|p-p'|^\alpha.
\end{aligned}
\tag{9}
$$

Since \(\alpha b<\sigma<\alpha\), the same fractional lemma applies. The derivative bound is used along the compact momentum support after inserting the original smooth spectral partition; its cutoff derivative has the ordinary symbol bound.

On a negative shifted-energy interval separated from zero the nonnegative child has a uniform spectral gap, and the same endpoint maps and their differentiated fast inverses give a smooth symbol. A finite smooth partition in shifted energy covers the compact momentum support of \(\eta\). The estimates near zero, on the reduced positive pieces and on the negative pieces prove (8). The corresponding selected norm convergence follows from the actual symbol convergence and the interpolation argument in the fractional lemma. This proof keeps the reduced child operator in each symbol; it does not infer that the child is nonthreshold from the total energy.

## One mixed coordinate map

Exact cap commutation and the padding in (4) now give
\[
\kappa_j\mathcal T_Bc
=\mathcal T_B\widetilde\kappa_j(\kappa_jc).
\]
Consequently (6) and (8) control each output by the corresponding component norm \(\|\kappa_jc\|_{L^2_{-w_j}}\), with \(w_0=1,w_1=\sigma\). Applying these estimates to the two terms of (5) proves

$$
\boxed{
\mathcal T_B(z):L^{2,\mathrm{mix}}_-
\longrightarrow X^{\mathrm{mix}}_-
\quad\text{uniformly, with selected operator-norm boundaries}.
}
\tag{10}
$$

On the overlap these are estimates of the same literal operator. No mismatch between two selected realizations is introduced. The full critical product inverse in the mixed deep-product note only has strong boundaries; the stronger continuity in (10) concerns this specific probe coordinate correction, with its actual source moments and derivative estimates.

Taking the true adjoint yields the exact dual placement

$$
\boxed{
\mathcal T_B(z)^*:X^{\mathrm{mix}}_+
\longrightarrow L^{2,\mathrm{mix}}_+.
}
\tag{11}
$$

Reflection exchanges the two selected signs. Formula (11) uses the original pairing and the exact dual norm of (5); it does not replace that norm by a commuting diagonal spatial weight.

The original bounded scalar conic source multipliers may be applied in their literal output slots. Their cap commutator gains one total source power, by equation (15) of the mixed deep-product note, so they are bounded on (5) and on its exact dual. A physical Gram discrepancy or an operator involving a child derivative still needs its own actual endpoint estimate; it is not covered by this scalar statement.

## Point branch and source boundary

The full probe response retains the exact missing point equations

$$
\begin{aligned}
(k-z)t
&=J^*Q_d^\sharp(z)(B_3\otimes1_y)\eta(T_y)c,\\
\text{point source output}
&=C_3^*Q_d(z)Jt,
\qquad k=\operatorname{diag}(0,e_1,\ldots,e_m)+T_y.
\end{aligned}
\tag{12}
$$

They remain part of the complete source border. Condition (2) only makes their low-cap restriction spectrally separated; it does not remove their on-shell high-cap poles or allow a free boundary inverse on arbitrary negative-weight point forcing. The original \(H_3\) atoms in the unpenalized complete-product selection are likewise unchanged.

The gain in (10) is a domain simplification: the critical low-momentum probe uses the positive child derivative theorem, while the shifted zero threshold uses the regular high-momentum weight. It is not a conversion from negative source weight to positive external forcing. Indeed (4) is translation invariant in \(y\). A nonzero fixed momentum-localized input can be translated to arbitrarily large \(|y|\); no fixed positive outer weight can then be created by this operator. A selected global bordered construction still has to prove positive mixed-dual convergence of its actual external residual, with the complete retained incidence and source metric. Equations (10)–(11) supply the probe coordinate maps needed in that construction, rather than its missing residual estimate.
