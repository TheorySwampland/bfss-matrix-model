# Threshold localization domain check

## Result

The actual Haar-normalized restriction isometry has a uniform-in-core zero-extension estimate after a concrete threshold localization. This proves an actual physical Dirichlet domain inclusion for each fixed chart. It does not supply a rank-uniform or large-gap allowance, and its coercive estimate is used for domain closure rather than for a vacuum-preserving fast-kinetic comparison.

The [physical closure task](live-graph-physical-closure-task18.md), [frozen slice theorem](../work/sparse-root-graph-slice.md), [entry](../ENTRY.md), and [problem](../input/problem.md) govern the statement. No frozen source was changed. An independent checker verified the contracted metric inequality, Fisher constant, equivariant core density, and the distinction between the physical and artificial boundaries.

## Concrete localization

Use the actual injective chart `Phi(K,p)`, where `p=(B,Y)` has measure `dp=dB dY`, and write its positive ordinary Jacobian as `j(K,p)`. Choose a nonzero real `chi_0` smooth and compactly supported inside that chart, with its parameter support projecting compactly inside the intended actual total cap. Such a choice exists because the chart and cap are open and contain their common center. For example, an ambient ball of radius `R` with closure in this intersection gives the explicit bump

\[
\chi_0(X)=
\begin{cases}
\exp[-(1-|X-X_0|^2/R^2)^{-1}],&|X-X_0|<R,\\
0,&|X-X_0|\ge R.
\end{cases}
\tag{1}
\]

Here the chart inverse determines membership in the actual total cap. The support requirement is on this actual cap, not on an unrelated coordinate box.

Normalize Haar measure on `G=SU(N)`, and define

\[
a(X)=\int_G\chi_0(\operatorname{Ad}_gX)^2\,dg,
\qquad 0<\delta<\max a,
\qquad \Omega_\delta=\{a>\delta\}.
\tag{2}
\]

One concrete threshold for (1) is `delta=a(X_0)/2`; the integral is strictly positive because a neighborhood of the identity keeps `X_0` in the ball. No regular-value assumption on `delta` is needed. Put

\[
\theta(t)=
\begin{cases}
\exp[-(t-\delta)^{-2}],&t>\delta,\\
0,&t\le\delta,
\end{cases}
\qquad
\chi=\chi_0\theta(a),\qquad \eta=\chi^2.
\tag{3}
\]

Then `chi` is smooth and compactly supported in the chart, `Omega_delta` is a nonempty bounded invariant open set, and the exact Haar average satisfies

\[
\bar\eta=a\theta(a)^2.
\tag{4}
\]

Since `a` is invariant, the true numerator and denominator cancel their threshold factors. With `a(p)=a(B+Y)`,

\[
J_0(p)=\int\chi_0(\Phi(K,p))^2j(K,p)\,dK,
\qquad
W(p)=\frac{J_0(p)}{a(p)}
\quad\text{on }\{a(p)>\delta,\ J_0(p)>0\}.
\tag{5}
\]

For a smooth physical singlet `Psi` compactly supported in `Omega_delta`, write `f(p)=Psi(B+Y)`, extended by zero wherever this physical core vanishes. The actual restriction isometry is

\[
V\Psi=u=\sqrt W\,f,
\qquad
\|u\|_{L^2(dp)}=\|\Psi\|_{L^2(\Omega_\delta)}.
\tag{6}
\]

At zeros of `J_0`, set `u=0`. This is the exact finite-angle Jacobian and full Haar denominator. No zero-angle determinant is substituted.

## Integrated Fisher bound

Let the bare metric normal-connection derivative be `D=(D_B,grad_Y)`. Set

\[
M=\operatorname{diag}(a_0I_B,I_Y),
\qquad
|Dh|_M^2=a_0|D_Bh|^2+|\nabla_Yh|^2,
\qquad
q_0[u]=\frac1{2N}\int|Du|_M^2\,dp,
\tag{7}
\]

where `a_0` is the coefficient in equation (8) of the slice theorem. The slice tangent map has Gram matrix `diag(I+L_Y^*L_Y,I_Y)`. Therefore, at every fixed angle,

\[
D_p\Phi\,M\,(D_p\Phi)^*\le I,
\qquad
|D(\varphi\circ\Phi)|_M\le |\nabla_X\varphi|\circ\Phi.
\tag{8}
\]

Conjugation by the finite angle is orthogonal, so it does not change this assertion. Define the finite constants

\[
C_1=\|\nabla_X\chi_0\|_\infty,
\qquad
J_1=\sup_{\Phi^{-1}(\operatorname{supp}\chi_0)}
|D_p\log j|_M,
\qquad
L=\left(\frac{2C_1}{\sqrt\delta}+\frac{J_1}{2}\right)^2.
\tag{9}
\]

The supremum in `J_1` is over a compact subset of the actual chart. For the explicit bump (1), the crude bound `C_1<=2/R` suffices. Haar differentiation and Cauchy–Schwarz give

\[
|\nabla_Xa|^2
\le4a\int_G|\nabla_X\chi_0(\operatorname{Ad}_gX)|^2\,dg
\le4aC_1^2.
\tag{10}
\]

The notation in the middle term includes the orthogonal pullback of the gradient; its norm is unchanged.

For `a(p)>delta`, introduce the scalar Hilbert-space-valued function

\[
h(K,p)=\chi_0(\Phi(K,p))\sqrt{\frac{j(K,p)}{a(p)}},
\qquad \sqrt W=\|h(\cdot,p)\|_{L^2(dK)}.
\tag{11}
\]

Hilbert-norm differentiation, with the same contracted matrix `M` on both sides, yields

\[
|D\sqrt W|_M^2\le\int|D_ph(K,p)|_M^2\,dK.
\tag{12}
\]

There is no requirement that `sqrt W` be smooth at its zeros. It is locally Sobolev by (11)–(12). Differentiate (11) into its three terms:

\[
D_ph=\sqrt{j/a}\left[
D_p\chi_0(\Phi)
+\frac{\chi_0(\Phi)}2D_p\log j
-\frac{\chi_0(\Phi)}2D_p\log a
\right].
\tag{13}
\]

Measure the terms in joint `(K,p)` `L^2`, multiplying the integrand by `|f(p)|^2`. For the first term, the physical change of variables, singlet norm invariance, and (8) imply

\[
\int\frac ja|D_p\chi_0(\Phi)|_M^2|f|^2\,dK\,dp
\le\frac{C_1^2}{\delta}\|\Psi\|^2.
\tag{14}
\]

The chart integral occupies only a subset of `Omega_delta`; this is why its final norm is at most the full physical norm. The second term has norm at most `J_1||Psi||/2` by (6). Equations (8) and (10) bound the third term by `C_1||Psi||/sqrt(delta)`. Minkowski's inequality now proves the integrated bound

\[
\boxed{
\int|D\sqrt W|_M^2|f|^2\,dp\le L\|\Psi\|^2.
}
\tag{15}
\]

This proof does not divide the Fisher integrand by `W`. Such a pointwise ratio can diverge at zeros of the slice numerator even when (15) holds.

## Core and closure

The compact support of a physical core is separated from `a=delta`; consequently `f` vanishes in a neighborhood of that physical boundary. The projected support of `chi_0` is compactly inside the intended chart and cap; consequently `u` vanishes near every artificial chart or cap boundary. These are different mechanisms. The factor `theta` cancels from `W`, so its flatness does not itself impose the physical Dirichlet condition.

On a neighborhood of the support of a physical core, the denominator in (11) is smooth and uniformly positive. Equation (12), followed by multiplication by smooth `f`, shows that `u` has a compactly supported `H^1` zero extension inside the actual total cap. Smooth local trivializations and ordinary interior mollification approximate it in the horizontal-plus-vertical derivative form by a common compact smooth core. In particular, it belongs to the intersection of the closed base connection form and the zero-extended fiber Dirichlet form used by the direct bundle theorem.

The physical kinetic inequality (17) of the slice theorem and (15) give, for every `epsilon>0`,

\[
\boxed{
q_0[V\Psi]
\le(1+\varepsilon)q_T[\Psi]
+(1+\varepsilon^{-1})\frac{L}{2N}\|\Psi\|^2.
}
\tag{16}
\]

All constants are independent of the chosen physical core state. Although the displayed estimate loses a fast coefficient when read backwards, here it is only a coercivity estimate proving continuity into a closed form domain.

The smooth singlet core is dense in the invariant physical `H_0^1(Omega_delta)` domain: first approximate in `H_0^1` by compact smooth functions, then apply the orthogonal Haar projection to singlets. The projection is an `H^1` contraction, preserves smoothness, and replaces each compact support by its compact group saturation inside the invariant open set. Hence no boundary regularity is required.

Apply (16) to differences of a singlet core approximating sequence. The isometry (6) and completeness of the closed target form show that its images converge in that form to `V Psi`. Thus the actual physical Dirichlet domain has the asserted zero-extension image inclusion. Since `Omega_delta` is bounded, the full physical matrix potential is bounded there, so its form norm is equivalent, after a finite scalar shift, to the physical `H^1` norm. The same argument therefore starts from the actual regulated physical Dirichlet form domain.

Changing from flat `dp` to the reference measure `j_0(B)dp`, or applying the actual smooth fiber translation, preserves this domain inclusion on the fixed compact support. This follows from ordinary bounded-coefficient Sobolev equivalence on that compact set; it is not an identification of an additional physical connection or a coherent interaction comparison.

## Remaining interface

Equation (16) solves the domain-closure issue for this selectable localization at fixed `N` and fixed chart. The constants in (9) have no proved useful `N,r` scaling: `delta` may be very small, and `J_1` is the actual finite-angle Jacobian derivative. The estimate therefore does not establish the required `N^2`-normalized vanishing allowance. It also does not supply the transported coherent graph form. Those quantitative comparisons remain separate from the domain inclusion proved here.
