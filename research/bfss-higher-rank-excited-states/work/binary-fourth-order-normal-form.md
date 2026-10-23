# Binary fourth-order normal form

Date: 2026-10-23. Batch: 094. The [entry](../ENTRY.md) was reread in full and the current status inspected. The two actual pure-child Clifford calculations now close the order-four coefficient in the matched normalized true-normal graph. No additional fermion-frame rotation is needed at this order. The complete coefficient through order four is removed by one explicit joint child–center coordinate change, with an unevaluated order-five physical remainder.

## Completed physical coefficient

Let $L=H_2+T_C$, with $T_C=|p_C|^2/2$ in trace-orthonormal center coordinates. Put $m=\sqrt{3/2}|C|$, $e=C/|C|$, and $A=m^{-3}(I-3ee^{\mathsf T})$. The accepted order-three child stress and center kinetic coefficient, together with the completed order-four sector, give

$$
\boxed{
H_{\mathrm{eff}}
=L+S_{A/2}
+\operatorname{Op}^{\mathrm W}_C\left(\frac32p_C\cdot A p_C\right)
+\operatorname{Op}^{\mathrm W}_{C,B}
\left(\sum_a p_{C,i}B_k^ap_{B,j}^a\partial_{C_k}A_{ij}\right)
+\mathcal R_5.
}
\tag{1}
$$

The [fourth-order center ledger](binary-fourth-order-center-coupling.md) supplies the center terms, their physical ordering, and the scalar multiplication exclusion. The [new child momentum calculation](binary-child-clifford-connection.md) gives $\mathcal A_B^{(2)}=0$, with both child-Yukawa insertions and the full physical Gauss condition retained. The [new static calculation](binary-child-static-clifford.md) separately gives $\mathcal V_4^{(2)}=0$ by the exact normal-oscillator, Yukawa-Sylvester and gauge-square contractions. These are the actual values of the remaining pair, not coefficients chosen to fit a frame transformation.

The source class is

$$
f_{R,k}(C)=e^{ik\cdot C}R^{-9/2}F(C/R),\qquad |k|\le P,
\tag{2}
$$

where $F$ is smooth, annularly supported, and has values in the complete child Schwartz class. A prepared finite child point window may be imposed on the input; the output is not recompressed. The remainder in (1) obeys

$$
\|\mathcal R_5f_{R,k}\|\le C_P R^{-5}p(F)
\tag{3}
$$

for a fixed finite collection $p$ of child and profile Schwartz seminorms. This is a finite-source expansion in the actual physical graph. It is not an unrestricted $L^2$ operator-norm assertion.

For clarity, the remainder count uses the same finite-source inverse construction as the accepted charge jet, now with the bounded boost inserted before expanding. The new contractions evaluate the complete order-four class. Taking the next finite source jet bounds the residual, and the actual fast inverse supplies its massive factor. Fast reflection removes the intervening half-integer coefficient. All intermediate child words act on the full output. No child energy inverse or gap is introduced. Physical chart cutoffs can be placed after the source construction; the fixed finite Schwartz tails and normal moments make their additional source smaller than the displayed order.

## Joint coordinate generator

Define the concrete scalar function

$$
Q(C,B)=-\frac2m+Q_B(C,B),
\qquad Q_B=\frac12\sum_a B^a\cdot A B^a,
\qquad
S_L(Q)=-\frac12[L,[L,Q]].
\tag{4}
$$

The child part of $S_L(Q)$ is $S_{A/2}$, including the complete Yukawa term. Its pure-center part from $-2/m$ is the second term in (1), and its mixed part is precisely the third term, with Weyl ordering. These identifications were calculated in the earlier bounded-momentum note. The remaining center part is

$$
J_5=-\frac12[T_C,[T_C,Q_B]]
=\frac12\operatorname{Op}^{\mathrm W}_C
\left(\sum_{\alpha,\beta}p_{C,\alpha}p_{C,\beta}
\partial_{C,\alpha}\partial_{C,\beta}Q_B\right).
\tag{5}
$$

It has source size $O(R^{-5})$ on (2). Thus (1) is equivalently

$$
H_{\mathrm{eff}}=L+S_L(Q)+\widetilde{\mathcal R}_5,
\qquad \widetilde{\mathcal R}_5=\mathcal R_5-J_5.
\tag{6}
$$

The subtraction in (6) is explicit. Equation (5) is not claimed to equal the actual order-five center coefficient; that coefficient has not been calculated.

Set

$$
G=\frac i2[L,Q],\qquad U=e^{iG}.
\tag{7}
$$

This is a bosonic coordinate and half-density transformation, acting as the identity on the neutral Clifford factor. Its vector field is $v=\nabla_{B,C}Q/2$, namely

$$
v_B^a=\frac12A B^a,
\qquad
v_C=\frac32\frac C{m^3}
+\frac14\nabla_C\sum_aB^a\cdot A B^a.
\tag{8}
$$

The full child Hamiltonian enters (7); its multiplication terms commute with $Q$, but its commutator in the next identity acts on both the quartic and Yukawa terms. Direct algebra gives

$$
S_L(Q)+i[G,L]=0.
\tag{9}
$$

Choose a smooth invariant cutoff equal to one on a slightly larger source patch to make the coordinate vector field complete. Its exact flow gives a unitary half-density pullback. The cutoff affects the finite-source comparison only in the already controlled collars. This realizes (7) without exponentiating a formal unbounded operator on unspecified domains.

## Remainder after removal

On the source graphs in (2), the first remaining commutator of $G$ with $S_L(Q)$ has size $O(R^{-6})$. The center vector field is $O(R^{-2})$, but its derivative and the center derivative of the order-three coefficient supply the required additional inverse radius. The child vector field is $O(R^{-3})B$, so its commutator with the child order-three coefficient is also $O(R^{-6})$. These statements retain the required finite child graphs.

Consequently

$$
\boxed{
UH_{\mathrm{eff}}U^*=L+\mathcal E_5,
\qquad
\|\mathcal E_5 f_{R,k}\|\le C_P R^{-5}p_1(F).
}
\tag{10}
$$

The order-five term contains the transported actual remainder in (6). The coordinate expansion adds a known-order contribution only at order six and later; it does not determine the physical coefficient of order five or six. The identity fermion frame is justified by the two new zero calculations, and the joint coordinate generator in (7) removes the independently established bosonic and full-Yukawa coefficient.

Gauge invariance and simultaneous spatial covariance follow from the invariant scalar $Q$. The construction keeps the complete child output and can mix a prepared point window with other child states. It does not establish invariance of that window, summability on exponentially long survivor intervals, or a positive-point-spectrum conclusion. The new finite-order normal form and coefficient deductions await independent review.
