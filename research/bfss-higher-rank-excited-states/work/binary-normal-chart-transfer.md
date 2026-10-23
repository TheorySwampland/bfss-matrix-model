# Binary normal chart transfer

Date: 2026-10-23. Batch: 091. The [entry](../ENTRY.md) was read in full. This note computes the normalized coefficient change between the fixed-axis affine gauge slice and the true Kato normal chart. It transfers the already established complete order-$m^{-3}$ affine coefficient from [positive threshold static virial](positive-threshold-static-virial.md) and [positive threshold dressed charge](positive-threshold-dressed-charge.md). Their charge calculation and coefficient certificates are accepted inputs and are not repeated.

The transfer retains the full neutral Clifford factor and the actual fermionic gauge-frame rotation. Through this order its normalized coefficient map is a scalar transverse child dilation; no additional neutral Clifford generator occurs. The result concerns the complete transferred dressed graph on the old fixed-window annular Schwartz-source class. It is not a claim that two bare fast-vacuum compressions have the same effective Hamiltonian, or an expansion at arbitrary fixed physical center momentum.

## Actual chart transition

Fix the center direction $e$, align it with one spatial axis, and write $\alpha\perp e$. Use the trace metric and real bracket $[A,B]_{\mathbb R}=(AB-BA)/i$. On the external color space put

$$
K_i=\operatorname{ad}_{\mathbb R}(B_i),\qquad
\operatorname{ad}_{\mathbb R}(C_e)=mJ,\qquad J^2=-I.
\tag{1}
$$

Let $b=C+B$ and $Y=T_bz$ be the true normal coordinate, with $z_e=0$. Normality and the canonical Kato isometry give, for fixed bounded $B$,

$$
(mJ+K_e)Y_e+\sum_\alpha K_\alpha Y_\alpha=0,
\qquad
Y_\alpha=z_\alpha+O_K(m^{-2})z,
\qquad
Y_e=\frac Jm\sum_\alpha[B_\alpha,z_\alpha]_{\mathbb R}
+O_K(m^{-2})z.
\tag{2}
$$

Apply the actual color transformation $X'=\operatorname{Ad}_{\exp(-iw)}X$, so its infinitesimal action is $[w,X]_{\mathbb R}$. The fixed-axis affine condition is $Z_e=0$. Its solution begins with

$$
w=(mJ+K_e)^{-1}Y_e+\text{higher terms}
=\frac1{m^2}\sum_\alpha[B_\alpha,z_\alpha]_{\mathbb R}
+O_K(m^{-3})z.
\tag{3}
$$

This sign follows directly by cancelling $Y_e-[b_e,w]_{\mathbb R}$ in the transformed off-block coordinate. Write $X'=b'+Z$. The block-diagonal change is

$$
b'_i-b_i=[w,Y_i]_{\mathbb R}
+\tfrac12[w,[w,b_i]_{\mathbb R}]_{\mathbb R}+\cdots.
\tag{4}
$$

For a transverse child component its leading term is therefore

$$
B'_\beta-B_\beta
=\frac1{m^2}\sum_\alpha
\bigl[[B_\alpha,z_\alpha]_{\mathbb R},z_\beta\bigr]_{\mathbb R}
+O_K(m^{-3}|z|^2),
\qquad \beta\perp e.
\tag{5}
$$

At the parallel component the first two terms in (4) combine to $[w,Y_e]_{\mathbb R}/2$ at leading order, whose Gaussian mean is $O_K(m^{-4})$. The transverse fast-coordinate change begins at $O_K(m^{-2})z$ and is real. All remainders here are local chart expansions with fixed fast cutoffs; fixed weighted normal moments justify their use on the retained source class.

## Mean base transport

The leading fast covariance is $\langle z_\alpha^az_\beta^b\rangle=\delta_{\alpha\beta}\delta^{ab}/(2m)$. The accepted color contraction, in real-bracket form, gives

$$
\sum_{a\in\mathfrak f}[[B,t^a]_{\mathbb R},t^a]_{\mathbb R}=-2B
\qquad(B\in\mathfrak{su}(2)).
\tag{6}
$$

Thus (5), including the exact-band and bounded-child covariance errors, yields

$$
\boxed{
\langle B'_\perp-B_\perp\rangle
=-m^{-3}B_\perp+O_K(m^{-4}),
\qquad
\langle B'_e-B_e\rangle=O_K(m^{-4}).
}
\tag{7}
$$

The center component has zero leading contraction, by the orthogonality of the internal and center color factors. Equation (7) is the transport in the pullback of an affine coefficient $f(B')$ to the true-normal coordinate $B$.

## Fermionic frame and normalization

Let $\mathcal U_\Phi$ be the exact physical chart pullback, including its positive half-density and the full Clifford gauge rotation. If $\mathcal G(w)$ is the fermionic color generator, the latter is an exponential of $\mathcal G(w)$, with the orientation determined by the pullback. On a leading fast column, (3) gives

$$
\|\mathcal G(w)I_0\|=O_K(m^{-5/2}).
\tag{8}
$$

Its bare compression is zero: an off-block gauge generator contains one fast and one neutral Majorana, and its coefficient is odd in the fast coordinate. The common first Yukawa graph has norm $O(m^{-3/2})$, so its cross with (8) is $O_K(m^{-4})$. The gauge-square contribution starts at $O_K(m^{-5})$. Evaluation of a fast fermion vacuum at the shifted base (7) also starts beyond this order, since its base derivative is $O(m^{-1})$. Thus the gauge frame supplies no anti-Hermitian neutral matrix at order $m^{-3}$.

The leading fast-coordinate change in (5) is real and bosonic. Its overlap can change a real normalization at order $m^{-2}$, but cannot supply a Clifford phase. Its pairing with the odd fast-fermion Yukawa graph vanishes. Its pairing with a momentum graph of size $O(m^{-2})$ first enters at order $m^{-4}$. The common order-$m^{-3}$ Yukawa Gram term is Hermitian and is removed by positive graph normalization. These statements retain the complete Clifford fiber rather than choosing a neutral state.

Take the retained overlap of $\mathcal U_\Phi$ applied to the complete accepted affine dressed graph, and make its finite-jet polar normalization in the matched true-normal frame. By (7), its first-order child differential part is $-m^{-3}B_\perp\cdot\partial_{B_\perp}$. The remaining possible terms through this order are Hermitian multiplication terms, removed by the positive polar factor, except for the half-divergence required by the adjoint of that transport. There are $8\cdot3=24$ transverse child coordinates. Hence its normalized unitary part is

$$
\boxed{
M=I-m^{-3}(B_\perp\cdot\partial_{B_\perp}+12)I_{\mathrm n}
+O_K(m^{-4})
=I-i m^{-3}D_\perp+O_K(m^{-4}),
}
\tag{9}
$$

where $D_\perp$ is the self-adjoint transverse child dilation. The finite-jet polar argument is made on the same Schwartz-source class as the accepted affine coefficient; it is not a bounded-operator expansion on unrestricted coefficient $L^2$. The exact unitary $M_0=\exp(-i m^{-3}D_\perp)$ realizes (9) to the required order on that class.

## Transfer of the complete graph

Let $W_{\mathrm{aff}}$ be the accepted normalized physical dressed reconstruction, not merely its fast-vacuum column. Choose the matched true-normal reconstruction as

$$
W_{\mathrm{true}}=\mathcal U_\Phi W_{\mathrm{aff}}M_0^*.
\tag{10}
$$

It is a true-chart representation of the complete physical graph, with its retained coefficient frame fixed by (9). Therefore its effective operator is related by

$$
H_{\mathrm{eff,true}}=M_0H_{\mathrm{eff,aff}}M_0^*.
\tag{11}
$$

Using the complete graph in (10) is essential. An $O(m^{-2})$ complementary discrepancy between bare fast columns can carry fast energy $O(m)$ and affect an order-$m^{-3}$ coefficient. Equation (10) transfers that complementary contribution rather than assuming it vanishes.

The accepted full affine coefficient is

$$
E_{\mathrm{aff}}=m^{-3}\left[
-p_e^2-\tfrac12p_\perp^2
+3V_{4,e}+2V_{4,\perp}
+V_{F,e}+\tfrac12V_{F,\perp}
\right].
\tag{12}
$$

The quartic pieces respectively contain a parallel–transverse pair and a transverse–transverse pair; the Yukawa pieces are split by their single coordinate index. Coordinate conjugation in (11) adds

$$
[-i m^{-3}D_\perp,H_2]
=m^{-3}\left[p_\perp^2-2V_{4,e}-4V_{4,\perp}-V_{F,\perp}\right].
\tag{13}
$$

Consequently the complete transferred child coefficient is

$$
\boxed{
\begin{aligned}
E_{\mathrm{true}}
&=m^{-3}\left[
-p_e^2+\tfrac12p_\perp^2
+V_{4,e}-2V_{4,\perp}
+V_{F,e}-\tfrac12V_{F,\perp}
\right]\\
&=\frac1{2m^3}S_{I-3ee^{\mathsf T}}.
\end{aligned}}
\tag{14}
$$

The final stress notation is exactly that of [quantum child stress removal](quantum-child-stress-removal.md); its identity is not rederived here. The new independent [true-normal magnetic coefficient](true-normal-magnetic-coefficient.md) equals the quartic part of (14), and the preceding [child kinetic return](survivor-child-kinetic-return.md) gives its quadratic-momentum part. Here the full neutral Yukawa partner is transferred from the accepted actual charge jet by the physical chart map, rather than inferred from those two matches or from a supersymmetry expectation.

## Center and time term

The center kinetic operator must also be conjugated. Use the orthonormal center coordinate, so $T_C=|p_C|^2/2$. With $A(C)=m(C)^{-3}D_\perp(e(C))$, its first additional term is

$$
[-iA,T_C]
=\frac12\sum_j\{\partial_{C_j}A,p_{C_j}\}.
\tag{15}
$$

This is $O(R^{-5})$ on the old annular profiles, where $m\asymp R$ and a center derivative costs $R^{-1}$. At arbitrary physical center momentum it is an actual mixed operator and is not discarded. A prescribed time-dependent coefficient change $\psi_{\mathrm{true}}=M_0(t)\psi_{\mathrm{aff}}$ also has the exact connection $i\dot M_0M_0^*$, beginning with $\dot A$. It must be retained in a dynamical comparison.

There is no contradiction with the bare Yukawa multiplier's gauge covariance. Its coordinate change and Clifford-frame conjugation cancel in the uncompressed multiplier. The normalized effective chart transfer acts on the complete dressed reconstruction, including fast virtual terms and its Gram factor; its coefficient change is (13). A bare-multiplier cancellation cannot replace that calculation.

Equation (14) completes this child coefficient in the matched normalized true-chart representation on the accepted finite-window annular source class. It neither identifies the direct compression $K_1$ with that returned effective operator nor establishes the corresponding expansion for arbitrary physical center momentum or exponentially long evolution. Those limitations, the higher-order remainder and the center/time terms remain. The new deduction awaits independent review.
