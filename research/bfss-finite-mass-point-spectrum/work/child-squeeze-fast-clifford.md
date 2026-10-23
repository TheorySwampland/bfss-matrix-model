# Fast Clifford part of a child squeeze commutator

## Result

An arbitrary child Clifford multiplier does not commute with the actual bounded squeeze correction. Its fast-fermion-odd part nevertheless has zero retained-retained commutator block. On a reduced child with a free nine-dimensional spectator center, this normal-leg identity gives a strict $E^{2/3}$ form bound for a symbol of total inverse-radius size. The result concerns the scalar multiplication part of a parent connection. It does not identify the full different-axis parent kernels with such multipliers.

Use the actual rank-two squeeze correction $C_{2,R_2}$ from [the physical squeeze construction](physical-squeeze-current.md), with fixed child floor $R_2$. The child coordinate is $x$, its radius is $r$, and the free center is $c\in\mathbb R^9$. Put

$$
W=(1+r^2+|c|^2)^{1/2},\qquad
\mathfrak q[u]=q_2[u]+\frac12\|\nabla_cu\|^2.
\tag{1}
$$

The child form is amplified over every center and fermion spectator. Suppose

$$
P_{0,2}u=0,\qquad \|u\|\le1,\qquad \mathfrak q[u]\le E\le1.
\tag{2}
$$

No child spectral interval is assumed in (2). The complete child kernel is removed, as in the accepted reduced Hardy theorem.

In each original child chart let $A_{f,j}$ be a bounded Hermitian multiplication symbol that is odd in fast fermion parity and has

$$
\|A_{f,j}(b,t,c)\|\le C_A(1+|b|^2+|c|^2)^{-1/2}
\quad\text{on the original fast gate.}
\tag{3}
$$

Take the actual scalar factors, band factors, collars, slice unitaries and fast gates from the squeeze construction. Define the corresponding summed commutator form by inserting $i[A_{f,j},C_j^{\rm bare}]$ in those exact factors, where

$$
C_j^{\rm bare}=-\frac32(J_js_j^*+s_jJ_j^*),
\qquad s_j=A_{t_j}J_j.
\tag{4}
$$

Then the complete fast-odd contribution, denoted $\mathcal B_f[u]$, obeys

$$
\boxed{|\mathcal B_f[u]|\le C_{R_2,A}E^{2/3}.}
\tag{5}
$$

This is a fixed-rank all-form statement. Its derivation uses the original normal budget and both Hardy inequalities. The normal component is the one of the actual localized child vector, with no replacement by an idealized parent normal projection.

## Exact Clifford algebra

Suppress a chart label. At each slow background, $J$ and $s=A_tJ$ have the same even fast fermion parity. Also $J^*s=0$. If $P=JJ^*$ and $Z=1-P$, then every fast-odd $A_f$ satisfies

$$
J^*A_fJ=J^*A_fs=s^*A_fJ=0,
\qquad
P[A_f,C^{\rm bare}]P=0.
\tag{6}
$$

The scalar gate and all real scalar partition factors preserve fast parity. They are kept outside the bare commutator in the exact localized form, so (6) applies to that form without removing a gate.

The commutator itself is generally nonzero. For a constant fast Clifford generator $\theta_f$, on the ungated fiber,

$$
[\theta_f,C^{\rm bare}]J
=-\frac32\theta_fs,
\tag{7}
$$

because $C^{\rm bare}\theta_fJ=0$. A nonzero fast Clifford generator is invertible up to its scalar CAR normalization, and $s\ne0$ for the nontrivial Gaussian. Thus (7) has order-one norm after oscillator rescaling. In contrast, a slow Clifford multiplier independent of the fast variable commutes with (4). These are different algebraic assertions.

Let $v$ be the actual chart-localized vector, including its band and collar factors, and write $v=Pv+Zv$. Boundedness of the squeeze column and (3), together with (6), gives

$$
|\langle v,i[A_f,C^{\rm bare}]v\rangle|
\le C C_A W_b^{-1}\|v\|\,\|Zv\|,
\qquad W_b=(1+|b|^2+|c|^2)^{1/2}.
\tag{8}
$$

One may first regard (8) as a fiberwise estimate and then integrate in $b,c$. It follows by expanding the two cross blocks and the normal-normal block; there is no retained-retained block. For a variable multiplication symbol, its supremum over the fixed fast gate in (3) is sufficient. No derivative of $A_f$ or of a discarded vector is taken.

## Child radius split

Choose $S\ge C R_2$, and split the actual chart forms by a real quadratic partition in their slow child radius $B_j=|b_j|$. This is exactly the radius insertion used in [the low-energy squeeze estimate](low-energy-squeeze-compression.md), equations (6)–(8). It commutes with the fiber squeeze and the multiplier. The inner piece has physical child radius at most $CS$ on both gated endpoints.

The full-kernel reduced child Hardy inequality and free-center Hardy inequality give

$$
\|\mathbf1_{\{r\le CS\}}u\|\le C S\sqrt E,
\qquad
\|W^{-1}u\|\le\||c|^{-1}u\|
\le\frac27\|\nabla_cu\|\le C\sqrt E.
\tag{9}
$$

The original quadratic partition and gated endpoint radius comparison transfer these bounds to the matching chart sums. On the inner piece use $\|Zv_j\|\le\|v_j\|$ in (8) and Cauchy–Schwarz with the total inverse radius on one leg. This proves

$$
|\mathcal B_f[u]_{\rm inner}|\le C S E.
\tag{10}
$$

Using only the bounded coefficient and inner child mass would instead cost $S^2E$. The free-center factor in (9) is what improves this part.

For the outer piece the accepted actual normal budget says

$$
\sum_j\int B_j\|Z_jv_j\|_{\rm fast}^2
\le C\left(\mathfrak q[u]+S^{-1}\|u\|^2\right),
\qquad B_j\ge S.
\tag{11}
$$

This is the fast-gap version of [the original outer budget](low-energy-squeeze-compression.md), equation (8), including the inserted radius derivative and original gate loss. Its proof is an all-form estimate, so (2), rather than a child spectral projection, is enough. Since $W_{b,j}\ge B_j$,

$$
\sum_j\|W_{b,j}^{-1}Z_jv_j\|^2
\le C S^{-3}(E+S^{-1}).
\tag{12}
$$

The unweighted sum of the matching chart norms is at most a fixed multiple of $\|u\|^2$. Summing (8) therefore yields

$$
|\mathcal B_f[u]_{\rm outer}|
\le C\left(S^{-3/2}\sqrt E+S^{-2}\right).
\tag{13}
$$

Combining (10) and (13), and choosing $S=E^{-1/3}$ for sufficiently small $E$, proves (5). Increasing the constant covers the remaining compact range of energies. Polarization gives the corresponding bounded compression on any linear family satisfying the uniform reduced canonical energy bound (2).

## What remains in the parent commutator

For a physical scalar multiplication symbol $A$, its exact child-slice expression may be decomposed as

$$
A_j=A_{s,j}^0+A_{f,j}+\Delta A_{s,j},
\tag{14}
$$

where $A_{s,j}^0$ is independent of the child fast coordinate and uses only slow or spectator Clifford generators. Its commutator with (4) vanishes. Equation (5) controls the second term when (3) holds. The third term is the actual slow-symbol variation across the child fast kernel; it requires its own scalar-jet estimate. The earlier [scalar squeeze calculation](squeeze-scalar-jet.md) supplies that estimate for its specified matching root scalar factors. It is not automatically an estimate for every inherited parent scalar factor expressed in another child axis.

The full parent connection also contains different-axis parent extraction kernels. Those are operators in child and center coordinates, not merely the symbols in (14). Neither the exact zero block (6) nor the estimate (5) proves that their commutator with $C_{2,R_2}$ has the same structure. Their coordinate, density, common-band and fermion transport must be compared separately. The current result rules out the shortcut that every child Clifford commutes with the squeeze, while supplying the strict normal-leg estimate that replaces that shortcut for the actual multiplication contribution.

The own-unit entry was read in full. No external input, independent re-audit, numerical experiment, other research unit, forum or AGENTS2.md was used. This is a batch-80 forward derivation, pending independent review. It does not establish full rank-three continuous curvature compression or settle the original finite-mass question.
