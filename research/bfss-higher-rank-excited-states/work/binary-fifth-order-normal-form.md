# Binary fifth-order normal form

Date: 2026-10-25. Batch: 101. The [entry](../ENTRY.md) was reread fully. The new actual center-connection calculation and scalar momentum-parity argument close the remaining order-five classes in the same positive-Gram true-normal Cartesian representative. On the physical child Schwartz core, the full operator through this order has the ordered form
$$
\boxed{
H_{\rm can}
=L+S_L(Q)
+m^{-5}\bigl(C_g+S_F+C_2+\mathcal M\bigr)
+\mathcal E_6,
\qquad
\mathcal M=\frac14\left(|\nabla U|^2+\nabla U\cdot\nabla V_F\right).
}
\tag{1}
$$
The error in (1) is an order-six finite-source error, specified below. In particular the nonconstant multiplier $\mathcal M$ remains. The comparison with the free-center/exact-child operator $L$ is still generally of order five after removable terms are eliminated.

## Convention and source

Let
$$
L=T_C+H_2,\qquad
T_C=\frac12|p_C|^2,\qquad
H_2=\frac12|p_B|^2+U+V_F,\qquad
m=\sqrt{\frac32}|C|,\quad e=C/|C|.
\tag{2}
$$
The child coordinate has three color components in each of nine spatial directions. The neutral Clifford carrier includes all three child colors and the center color. Write $U=\sum_{i<j}|B_i\times B_j|^2$ and use either consistent global Yukawa sign from [the convention record](binary-yukawa-sign-convention.md). All child gradients in this note act on the twenty-seven Cartesian coordinates.

The source family is
$$
f_{R,k}(C,B)=e^{ik\cdot C}R^{-9/2}F(C/R,B),
\qquad |k|\le P,
\qquad
F\in C_c^\infty(\mathcal A;\mathcal S(\mathbb R^{27})\otimes\mathcal F_N).
\tag{3}
$$
Here $\mathcal A$ is a fixed center annulus, $\mathcal F_N$ is the complete neutral module, and the physical relation $(L_{\rm orb}+J)F=0$ is imposed. A finite prepared child window may restrict the input; no child output is recompressed.

The operator $H_{\rm can}$ is the actual finite normalized fast-graph operator in the single positive-Gram representative used in the preceding physical calculations. The finite graph is taken to the order needed for (1), with the exact physical chart, half-density, moving normal connection and Gauss action retained. The meaning of the remainder is
$$
\|\mathcal E_6 f_{R,k}\|\le C_P R^{-6}p_N(F),
\tag{4}
$$
for a fixed finite collection of Schwartz seminorms $p_N$. This is not a global operator-norm expansion.

## Finite source inventory

The inventory concerns Hermitian Weyl symbols before rewriting the physical Gauss relation. It is useful to distinguish an independent Weyl coefficient from lower derivative terms already fixed by ordering that coefficient.

The bare quadratic fast energy has size $m$ and each child Taylor derivative costs $m^{-1}$. Its static order-five scalar is therefore homogeneous of child degree six. The first nonlinear static sources have size $m^{-2}$; their third child jets supply degree-three multiplication terms. Their next connected return and normalization fold have size $m^{-5}$ and child degree zero. The exact direct geometric and ordinary Born--Huang sources have the same relevant homogeneity. Color and stabilizer covariance exclude a scalar cubic invariant and a constant neutral bilinear.

For momentum, the bare complementary derivative source has size $m^{-1}p$ and its positive-fast return begins at $m^{-3}p^2$. The actual off-diagonal slow-metric source begins at $m^{-3}p^2$. A first common-kinetic commutator or a cross between these two sources can produce $m^{-5}p^3$. Both must be retained before using parity. A second such kinetic step, or the square of the off-diagonal metric source, first produces $m^{-7}p^4$.

The first nonlinear static graph is $m^{-3/2}$ and its derivative is $m^{-5/2}$. The odd fast parity kills its cross with the bare quadratic derivative. Its quadratic derivative return, and the square of the gauge-momentum source, first have size $m^{-6}p^2$. Thus there is no neutral-bilinear quadratic momentum coefficient at order five. Four Yukawa factors can supply a static neutral quartic at this order, but adding a slow derivative to their normalized connection first gives order seven. Common child-potential commutators remove a momentum factor; they do not create an omitted higher-momentum Clifford class.

The resulting complete order-five inventory is as follows.

| Weyl class | Physical value or exclusion |
| --- | --- |
| Scalar $B^2p_B^2$ | The fourteen [actual child metric coefficients](binary-fifth-order-child-metric-exact.md) |
| Scalar $B^2p_C^2$ | The [actual center quadrupole](binary-fifth-order-center-quadrupole.md), equal to the center part of $S_L(Q)$ |
| Scalar $B^2p_Cp_B$ | Zero by the quadratic fast child-sign symmetry |
| Scalar odd total momentum, including $p^3$ and $B^4p$ | Zero by the full physical antiunitary argument |
| Scalar momentum degree at least four | First possible at order seven |
| Neutral bilinear $Bp_B$ | The complete twenty-eight-component [actual child connection](binary-mixed-child-connection.md) |
| Neutral bilinear $Bp_C$ | The new [actual center calculation](binary-center-child-connection.md): zero in all full-matrix determining classes |
| Momentum-dependent Clifford degree at least four, or bilinear momentum degree at least two | Excluded by the source count above |
| Scalar static $B^6$ | The [actual sextic coefficient](binary-scalar-sextic.md) |
| Neutral bilinear static $B^3$ | The [actual thirty-six-component cubic coefficient](binary-child-cubic-clifford.md) |
| Constant neutral quartic | The [complete Cartesian quartic](binary-neutral-force-frame.md), including the normalized common-force term |
| Constant scalar | The independently assembled [value $105/4$](binary-constant-scalar-assembly.md) |

The [new scalar parity note](binary-scalar-momentum-parity.md) proves the exclusions in the third through fifth rows for the actual fixed representative. For the odd-momentum assertion it uses the full physical antiunitary, not only a real quadratic oscillator. Its action on the flat quadratic determinant section has constant phase, and exact positive-Gram normalization preserves the induced constant neutral-spin action. At any symbol point the four spatial base vectors and four spatial momentum vectors span at most eight dimensions. A reflection normal perpendicular to their span turns the antiunitary covariance into scalar momentum reversal. This retains center and child momenta together.

The same note retains both cubic-momentum sources identified above before proving their sum is zero. For the mixed quadratic tensor, only the bare quadratic/direct metric can contribute through order five. Its center-center and child-child blocks are even under child sign reversal, while its center-child block is odd. The prospective second-child-jet mixed term therefore vanishes. These statements concern the complete Hermitian Weyl symbol; they do not discard the first-order or scalar pieces produced by ordering a nonzero even-momentum tensor.

The center Clifford calculation retains first static graph, second static graph, gauge-metric cross, both common-potential insertion routes and sequential-to-canonical normalization. All neutral blocks are computed. Its five spatial classes include nonzero intermediate child--center matrices, so the zero is not obtained by omitting the center Clifford carrier.

## Ordered identification

Put
$$
A=m^{-3}(I-3ee^{\mathsf T}),\qquad
Q=-\frac2m+\frac12\sum_a B^a\cdot A B^a,\qquad
S_L(Q)=-\frac12[L,[L,Q]].
\tag{5}
$$
The complete order-three and order-four terms were identified in [the preceding normal form](binary-fourth-order-normal-form.md). Its once-unevaluated order-five center term is now the actual quadrupole:
$$
-\frac12[T_C,[T_C,Q_B]]
=\frac14\operatorname{Op}^{\rm W}
\sum_a p_{C,i}p_{C,j}B_k^aB_l^a
\partial_{C_i}\partial_{C_j}A_{kl},
\qquad
Q_B=\frac12\sum_aB^a\cdot A B^a.
\tag{6}
$$
The equality is exact as an ordered operator. Center derivatives in its left-ordered expression also generate order-six and order-seven terms. Including those particular terms in (5) only fixes the definition of the remainder in (1); it makes no claim about the physical higher-order coefficients.

For the remaining child operator, decompose $h=B_e$ and $v_i=B_i$ for $i\perp e$, and set $a=|h|^2$, $\mathsf Q=\sum_i v_iv_i^{\mathsf T}$ and $t=\operatorname{Tr}\mathsf Q$. Define
$$
g_h=-ah+\frac74th-\frac14\mathsf Qh,\qquad
g_{v_i}=\left(\frac32a-\frac38t\right)v_i,\qquad
D_g=\operatorname{Op}^{\rm W}(g\cdot p_B),\qquad
C_g=-i[D_g,H_2].
\tag{7}
$$
Next write $V_F=V_e+V_\perp$ and define
$$
Q_F=\frac18(V_e-V_\perp),\qquad
S_F=-\frac12[H_2,[H_2,Q_F]].
\tag{8}
$$
Finally, in the convention $\mathfrak f(M)=i\eta^{\mathsf T}M\eta/2$, let $D_h=E(h)\otimes\Gamma_e$, $D_v=\sum_iE(v_i)\otimes\Gamma_i$, where $E(x)y=x\times y$. The fixed quadratic frame is
$$
P_G=-\frac18[D_h,D_v],\qquad
G_2=\mathfrak f(P_G),\qquad
C_2=-i[G_2,H_2].
\tag{9}
$$
These operators act in the complete neutral module, with the stated matrices embedded in the child block. Their absence of center blocks is an actual computed result.

The [ordered physical comparison](binary-linear-connection-basis.md#physical-joint-comparison) and [complete cubic partner identity](binary-cubic-partner-comparison.md) retain the orbital currents, the full Gauss relation and all scalar ordering constants. They yield the actual child coefficient
$$
\mathcal H_{5,\rm child}
=C_g+S_F+C_2
+\left(c_0-\frac{105}{4}\right)I
+\bigl(V_6-\mathcal P_6\bigr)
+\bigl(V_3-s\sqrt2\,\mathfrak f(\mathcal P_3)\bigr)
\tag{10}
$$
on physical Schwartz fields. The independently computed values are
$$
c_0=\frac{105}{4},\qquad
V_6-\mathcal P_6=\frac14|\nabla U|^2,\qquad
V_3-s\sqrt2\,\mathfrak f(\mathcal P_3)
=\frac14\nabla U\cdot\nabla V_F.
\tag{11}
$$
Equations (10)--(11), together with the new completion of the center/differential inventory, prove (1). In particular no physical-current scalar is appended to the already computed Cartesian $c_0$. Those contractions are the reason the offset in (10) is $105/4$.

## Removal and domain

The ordered expression also gives a concrete local normal form with only the multiplier $\mathcal M$ left at order five. Define the symmetric first-order generators
$$
G=\frac i2[L,Q],\qquad
G_F=\frac i2[H_2,Q_F],\qquad
Z_5=m^{-5}(D_g+G_F+G_2).
\tag{12}
$$
At fixed $C$, their exact child identities are
$$
i[G,L]=-S_L(Q),\qquad
i[Z_5,H_2]=-m^{-5}(C_g+S_F+C_2).
\tag{13}
$$
The center commutator $[Z_5,T_C]$ has source size $O(R^{-6})$: differentiating either $m^{-5}$ or the axis-dependent coefficient gains one center inverse radius. The first quadratic commutator of $G$ with the order-three stress is likewise $O(R^{-6})$, as in the earlier joint-coordinate calculation. Its action on an order-five child coefficient starts later.

For a genuine unitary realization, first put invariant smooth cutoffs in these generators, equal to one on a slightly larger center annulus and for $|B|\le R^\epsilon$, with fixed sufficiently small $\epsilon>0$. Smooth symmetric first-order matrix coefficients then have bounded derivatives and compact base support. The corresponding finite-time symmetric hyperbolic evolution preserves the $L^2$ norm and gives the unitary exponential on the smooth core; existence follows by regularization and the same energy estimate. The finite-dimensional neutral matrix coefficients cause no change to that estimate. Polynomial child tails from the cutoff are bounded by taking a larger but still finite Schwartz seminorm in (4).

The cutoff generators preserve the physical Gauss subspace. Their unit-time evolution is bounded on every finite weighted derivative graph needed here, uniformly for large $R$: the largest child coordinate coefficients and their derivatives have the small prefactors displayed in (12). The same argument handles the coordinate half-density generator $G$. Thus the finite commutator expansion can be applied to the actual source family rather than to an unspecified global domain.

With these understood cutoffs, let
$$
\mathcal U_R=e^{iZ_5}e^{iG}.
\tag{14}
$$
Equations (1) and (13) give
$$
\boxed{
\mathcal U_R H_{\rm can}\mathcal U_R^*
=L+m^{-5}\mathcal M+\widetilde{\mathcal E}_6,
\qquad
\|\widetilde{\mathcal E}_6 f_{R,k}\|
\le C_P R^{-6}\widetilde p_N(F).
}
\tag{15}
$$
The transformation of $m^{-5}\mathcal M$ by $G$ or $Z_5$ affects only the remainder at this precision. This is a coordinate and fermion transformation in the retained coefficient space; it does not discard fast components from the underlying physical graph.

## Remainder argument

The completion supplies all degree-five coefficients of the finite physical source jet. To obtain (4), take the next finite jet of the actual chart Hamiltonian and normalized massive graph on (3). Every fixed child word and normal oscillator word is bounded by a finite source seminorm. The principal massive Sylvester inverse acts only across the positive fast gap; the common leading slow Hamiltonian cancels in its equation. No child inverse, isolated child gap or projection of the output is introduced.

The leading source count and the Gaussian parity of its fast contractions give integer inverse-mass powers in the retained Hamiltonian. Thus no intervening half-integer coefficient occurs between orders five and six. The Taylor remainder, the finite differentiated graph recursion and the exact positive normalization are bounded by the next finite collection of source seminorms. Normal and child collars can then be restored with the established finite-moment and Schwartz-tail estimates at a higher order. This is the same finite-source mechanism as in the preceding normal form, with one additional completed coefficient. It does not identify the actual order-six operator.

Neither (4) nor (15) is asserted on a propagated positive-energy window, on arbitrary high center momenta, or on an exact ground state merely from its being square-integrable. A ground-state application requires its own weighted domain argument. The multiplier $\mathcal M$ need not vanish and has its separate [force interpretation](binary-force-yukawa-bound.md). The result gives a complete ordered through-five coefficient and an order-six error relative to that coefficient, without an improved order-six comparison to $L$, a long-window propagation estimate, or a point-spectrum conclusion.
