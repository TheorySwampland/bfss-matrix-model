# Flattened two-fast dressing

The exact two-fast primitive can be replaced by a primitive depending only on the actual spectral projectors and arithmetic block-center gap. On a chart of finite spectral width, the resulting source error is bounded by the internal longitudinal width divided by the center gap, with no power of rank. The replacement has no intrinsic internal horizontal derivative. Its remaining block-center derivative has the desired \(N^3/q^4\) square bound.

This is a positive estimate for the actual Gibbs source on a finite-width chart. It does not remove the orbit derivative, prove a bound on the chart-cutoff derivative, or control the Gibbs probability of such charts. The [entry](../ENTRY.md) was reread in full. The exact source and CAR norm are from [two-fast current dressing](two-fast-current-dressing.md); the mixed orbit term is retained as in [mixed orbit bandwidth](mixed-orbit-bandwidth.md).

## Primitive

Let the ordered upper and lower spectral groups of \(X_1\) have ranks \(a,b\), with \(a+b=N\) and \(m=ab\). Their actual spectral projectors are \(P_A,P_B\). Define

\[
c_A=\frac1a\operatorname{Tr}(P_AX_1),\qquad
c_B=\frac1b\operatorname{Tr}(P_BX_1),\qquad
q=c_A-c_B>0.
\tag{1}
\]

Use the arithmetic center probe

\[
H_0=\sqrt{\frac b{aN}}P_A-\sqrt{\frac a{bN}}P_B,
\qquad
v=q\sqrt{\frac mN}\,H_0.
\tag{2}
\]

On the complex rectangle \(\mathcal M=\operatorname{Hom}(P_B\mathbb C^N,P_A\mathbb C^N)\), put

\[
\mathcal R Z=X_AZ-ZX_B,\qquad W=\mathcal R^{-1},
\qquad
\delta=\|\mathcal R-qI\|,\qquad \eta=\delta/q.
\tag{3}
\]

The following comparison is used where \(\eta<1\), so \(\mathcal R\ge q(1-\eta)I\). No centrality of either block is assumed. In particular, eigenvalue collisions inside either group are allowed.

Use the notation of the exact primitive: \(T_u\) is the slow-color action on the rectangle, \(Q^\dagger_{\mu\nu}(M)\) transfers an original negative-polarization root fermion to a positive-polarization root fermion, and

\[
\zeta_\alpha=v\cdot\psi_\alpha,\qquad
C_{\mu\nu,u}=\zeta_\mu\psi_{\nu u}-\zeta_\nu\psi_{\mu u}.
\]

Replace both inverse Sylvester factors in the exact \(D_2\) by \(q^{-1}I\):

\[
\boxed{
\overline D_2
=-\frac1{16q^2}\sum_{\mu,\nu,u}
\bigl(Q^\dagger_{\mu\nu}(T_u)+Q_{\mu\nu}(T_u)\bigr)
C_{\mu\nu,u}.
}
\tag{4}
\]

The projectors and all fermion decompositions in (4) are the actual ones at \(X_1\). Thus (4) defines a smooth, gauge-equivariant anti-Hermitian multiplier throughout the separated chart. It is not a primitive defined only on the measure-zero central locus. Its Clifford degree is four.

Write

\[
S_N=N^3+Nm-N.
\]

The CAR estimate for the unit-weight primitive gives

\[
\boxed{
\|\overline D_2\|
\le\frac{2}{q}\sqrt{\frac mN}\sqrt{S_N}
\le\frac{\sqrt5}{2}\frac{N^2}{q}.
}
\tag{5}
\]

The sharper first bound will remove the apparent dependence on an unbalanced partition in the derivative estimate.

## Comparison with the exact inverse

For rectangle matrices \(A,B\), let \(\mathscr D(A,B)\) denote the real-bilinear version of the unit-weight expression in which \(Q^\dagger(T_u)\) is replaced by \(Q^\dagger(AT_uB)\), and its adjoint is replaced accordingly. For the Hermitian matrices used below,

\[
D_2=\mathscr D(W,W),\qquad
\overline D_2=q^{-2}\mathscr D(I,I).
\]

Independent CAR attenuation of the positive- and negative-polarization fast fermions proves

\[
\boxed{
\|\mathscr D(A,B)\|
\le\|A\|\,\|B\|\,\|\mathscr D(I,I)\|.
}
\tag{6}
\]

To see this, first divide \(A,B\) by their operator norms. A linear contraction on each flavor has a unitary CAR dilation using independent empty ancillary fermions. Taking the ancillary vacuum expectation is a unital completely positive map, hence contracts the operator norm. On the cross-flavor quadratic transfer it acts by the indicated left and right contractions. There is no scalar contraction between the distinct spin labels. The map acts trivially on the slow fermions, and applies to the full sum in (4). This is an auxiliary norm proof, not a channel applied to the actual Gibbs state.

Bilinearity and (6) give

\[
\begin{aligned}
\|D_2-\overline D_2\|
&\le(\|W\|+q^{-1})\|W-q^{-1}I\|
\|\mathscr D(I,I)\|,\\
\|W\|&\le\frac1{q(1-\eta)},\qquad
\|W-q^{-1}I\|\le\frac{\eta}{q(1-\eta)}.
\end{aligned}
\]

Using \(\|\mathscr D(I,I)\|\le(\sqrt5/2)qN^2\), one obtains

\[
\boxed{
\frac{\|D_2-\overline D_2\|}{N^2}
\le\frac{\sqrt5}{2q}
\frac{\eta(2-\eta)}{(1-\eta)^2}.
}
\tag{7}
\]

Let \(\mathcal A_2=[F_1,D_2]\) be the exact pair source and define the Hermitian residual

\[
E_2=[F_1,\overline D_2]-\mathcal A_2
=[F_1,\overline D_2-D_2].
\tag{8}
\]

The one-particle norm of \(F_1\) is the spectral diameter of \(X_1\), which is at most \(q+\delta\). Degree-four Clifford bandwidth therefore gives

\[
\boxed{
\frac{\|E_2\|}{N^2}
\le2\sqrt5\,
\frac{\eta(1+\eta)(2-\eta)}{(1-\eta)^2}
\le18\sqrt5\,\frac{\delta}{q},
\qquad 0\le\eta\le\frac12.
}
\tag{9}
\]

Equation (9) replaces exact inversion by an explicit longitudinal amplitude error. It does not replace the actual \(F_1\) by its central value.

## Horizontal derivative

At each \(X_1\), let \(\Pi_{\rm h}\) be the Hilbert–Schmidt orthogonal projection onto block-diagonal traceless perturbations, and let \(\nabla_{\rm h}=\Pi_{\rm h}\nabla_{X_1}\). Its orthogonal complement consists of the cross-block orbit directions.

For a block-diagonal perturbation, both spectral projectors remain fixed to first order. The only dependence of (4) on such a perturbation is the factor \(q^{-1}\), because \(\zeta\) is linear in \(q\). Consequently

\[
d_{\rm h}\overline D_2
=-\frac{\overline D_2}{q}\,dq,
\qquad
\nabla q=\sqrt{\frac Nm}\,H_0,
\qquad |\nabla q|^2=\frac Nm.
\tag{10}
\]

Every internal traceless horizontal derivative vanishes. The remaining center derivative satisfies the exact square identity and bound

\[
\boxed{
\sum_a(\partial_{{\rm h},a}\overline D_2)^\dagger
(\partial_{{\rm h},a}\overline D_2)
=\frac{N}{mq^2}\overline D_2^\dagger\overline D_2
\le\frac{4S_N}{q^4}I
\le\frac{5N^3}{q^4}I.
}
\tag{11}
\]

This is a full fermion-operator inequality, uniform even for very unequal \(a,b\). It holds at every point of the finite-width chart.

For a real smooth scalar chart cutoff \(\chi(X_1)\), put \(B=\chi^2\overline D_2\). Retaining its derivative gives

\[
\sum_a(\partial_{{\rm h},a}B)^\dagger
(\partial_{{\rm h},a}B)
=\overline D_2^\dagger\overline D_2
\left|2\chi\nabla_{\rm h}\chi-\frac{\chi^2}{q}\nabla q\right|^2.
\tag{12}
\]

Define its actual Gibbs derivative moment by

\[
\overline g_{{\rm h},N}
=\frac1{N^3}\left\langle
\sum_a(\partial_{{\rm h},a}B)^\dagger
(\partial_{{\rm h},a}B)\right\rangle.
\]

Equations (5) and (12) imply

\[
\boxed{
\overline g_{{\rm h},N}
\le10\left\langle\frac{\chi^4}{q^4}\right\rangle
+40\frac mN
\left\langle\frac{\chi^2|\nabla_{\rm h}\chi|^2}{q^2}\right\rangle.
}
\tag{13}
\]

If a cutoff depends only on \(q\), there is the sharper estimate

\[
\overline g_{{\rm h},N}
\le5\left\langle
\frac{(2q\chi\chi'-\chi^2)^2}{q^4}
\right\rangle.
\tag{14}
\]

A cutoff depending only on \(q\) need not localize to \(\delta/q\le1/2\). In particular, (14) cannot be assigned to a general tube cutoff. A derivative of an operator-norm width cutoff may lack the factor \(N^{-1/2}\) needed to make the second term of (13) rank uniform. No such factor is assumed here.

## Actual Gibbs identity

Take \(\chi\) smooth, real, gauge invariant, compactly supported inside the separated chart, and extend \(B=\chi^2\overline D_2\) by zero. Define the Hermitian horizontal and orbit current forms by

\[
\begin{aligned}
\mathcal K_{\rm h}(B)
&=-\frac i{2N}\sum_a
\{P_1^a,(\Pi_{\rm h}\nabla B)_a\},\\
\mathcal K_{\rm o}(B)
&=-\frac i{2N}\sum_a
\{P_1^a,((I-\Pi_{\rm h})\nabla B)_a\}.
\end{aligned}
\tag{15}
\]

Their sum is exactly \([T,B]\). The anticommutator form in (15) includes derivatives of the moving projections; no connection or divergence term is deleted. Thermal Cauchy–Schwarz gives, with \(t_N=\langle T\rangle/N^2\),

\[
\boxed{
\frac{|\langle\mathcal K_{\rm h}(B)\rangle|}{N^2}
\le\sqrt{2t_N\overline g_{{\rm h},N}}.
}
\tag{16}
\]

Stationarity in the actual original singlet Gibbs density gives

\[
\boxed{
\langle\chi^2\mathcal A_2\rangle
=-\langle\mathcal K_{\rm h}(B)\rangle
-\langle\mathcal K_{\rm o}(B)\rangle
-\langle\chi^2[F_\perp,\overline D_2]\rangle
-\langle\chi^2E_2\rangle.
}
\tag{17}
\]

All scalar bosonic potentials commute with \(B\). The established positive-mass core and Gibbs moment bounds justify this compactly cut off trace identity.

Put \(\mathcal A(X)^2=\|\sum_{i=2}^9X_i^2\|_{\rm op}\). The same Clifford bandwidth estimate used for the exact primitive, together with (5), gives

\[
\frac{\|[F_\perp,\overline D_2]\|}{N^2}
\le8\sqrt{10}\,\frac{\mathcal A(X)}q.
\tag{18}
\]

If the cutoff is supported where \(\delta/q\le1/2\), (9) and (16)–(18) prove

\[
\boxed{
\begin{aligned}
\frac{|\langle\chi^2\mathcal A_2\rangle|}{N^2}
\le{}&
\sqrt{2t_N\overline g_{{\rm h},N}}
+\frac{|\langle\mathcal K_{\rm o}(B)\rangle|}{N^2}\\
&+8\sqrt{10}\left\langle\chi^2\frac{\mathcal A}q\right\rangle
+18\sqrt5\left\langle\chi^2\frac{\delta}q\right\rangle.
\end{aligned}
}
\tag{19}
\]

This is an inequality for the actual Gibbs state. Neither the source nor the state has been projected to a fast vacuum or a central configuration.

## Local rate and remaining term

On a finite-width region with \(q\ge R(s)\), \(\delta\le\delta_*\), and \(\mathcal A\le A_*\), the two multiplication errors in (19), divided by \(s\), are bounded by

\[
\frac{8\sqrt{10}A_*+18\sqrt5\delta_*}{sR(s)}
\langle\chi^2\rangle.
\tag{20}
\]

They have a rank-uniform integrable envelope for \(R(s)=s^{-\alpha}\), \(\alpha>0\). The intrinsic horizontal derivative in (11), before differentiating the chart cutoff, contributes at most

\[
\frac{\sqrt{10t_N}}{sR(s)^2}.
\tag{21}
\]

For the established virial scale \(t_N\le C s^{-1/2}L(s)^{1/2}\), recalled in [dressed Majorana kinetic](dressed-majorana-kinetic.md), (21) is integrable when \(\alpha>1/8\), with the same logarithmic factor. This statement concerns only the intrinsic horizontal term.

The orbit current \(\mathcal K_{\rm o}(B)\), the explicit cutoff term in (13), and control of the actual weighted amplitude outside such regions remain. In particular, the mixed transverse orbital charge identified in the mixed-orbit note is still present in (15). Flattening the inverse removes the intrinsic internal-horizontal derivative loss by paying an amplitude error; it does not resolve that distinct orbit problem or the original low-temperature proposition.
