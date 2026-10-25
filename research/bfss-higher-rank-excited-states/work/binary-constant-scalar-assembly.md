# Binary constant scalar assembly

Date: 2026-10-25. Batch: 100. The [entry](../ENTRY.md) was reread fully. The actual constant Weyl scalar in the single positive-Gram true-normal Cartesian representative is
$$
\boxed{c_0=\frac{105}{4}.}
\tag{1}
$$
This is obtained by summing the physical sources below. The earlier compatibility offset is not used to assign a source coefficient. The result completes the specified order-five child multiplier; it does not determine every other center or differential monomial at that order.

## Representative and partition

Use the globally plus-Yukawa convention, the complete neutral Clifford module, canonical center coordinates $C$, and $m=\sqrt{3/2}|C|$. The coefficient means
$$
c_0=\left[
\operatorname{Coeff}_{m^{-5}}
\sigma_{\mathrm W}(H_{\mathrm{can}})
\right]_{B=p_B=p_C=0,\ \mathrm{Cl}\,0},
\tag{2}
$$
before physical-current/Gauss reorganization or a further slow coordinate change. The exact half-density Hamiltonian and positive-graph prescription are those of [the scalar source inventory](binary-fifth-order-scalar-source.md).

For transparent counting, first normalize the pointwise static fast graph, then compress and eliminate its differential sources, and finally convert this sequential frame to the single positive-Gram frame. The following sectors are disjoint.

The pointwise frozen sector contains $W$, the physical leading gauge square $G$, the pure fast quartic $\mathcal U$, and the leading density $S_0(b)I$. At the base $S_0=-24/m^2$. Its central insertion and fold cancel exactly, and it has no complementary first derivative, $Q(\partial_aS_0)P=0$. It therefore supplies no missing frozen or ordinary Born–Huang graph source. Its direct higher jet is included separately.

The differential sector first takes ordinary covariant derivatives of the normalized static section. The first graph, second graph and positive-Gram derivative determine its order-five scalar. The actual slow-metric correction then has its own section quadratic form, real compression divergence and scalar principal Weyl correction. The mixed gauge-momentum block is compressed and Weyl ordered as an entire operator. These metric terms are not added again as frozen complementary vertices.

The remaining complementary kinetic return is computed from the quadratic section. Its nonlinear static corrections have odd fast parity at first order and are three inverse-mass powers later at the next nonzero scalar order. Its own principal ordering is already included in its scalar result. Finally the established sequential-to-canonical unitary contributes the specified force scalar once.

## Direct principal ordering

This is the last ordering entry needed beyond the new source calculations. Let
$$
K^{\mathrm{dir}}_{ab}
=\frac12\langle I_0,\delta G_{ab}I_0\rangle .
$$
The [exact compression identity](binary-metric-compression-divergence.md) is
$$
\frac12I_0^*p_a\delta G_{ab}p_bI_0
=p_aK^{\mathrm{dir}}_{ab}p_b
+\frac12\langle\nabla_aI_0,\delta G_{ab}\nabla_bI_0\rangle
-\frac12\partial_a\langle I_0,\delta G_{ab}\nabla_bI_0\rangle .
\tag{3}
$$
The latter two terms are respectively $288/m^5$ and $270/m^5$. Neither replaces the lower Weyl term of the first operator:
$$
p_aK^{\mathrm{dir}}_{ab}p_b
=\operatorname{Op}^{\mathrm W}(K^{\mathrm{dir}}_{ab}p_ap_b)
+\frac14\partial_a\partial_bK^{\mathrm{dir}}_{ab}.
\tag{4}
$$

The new [exact polynomial contraction](binary-direct-metric-ordering.py), with its [record](binary-direct-metric-ordering.json), uses the accepted direct column of the fourteen [certified child metric coefficients](binary-fifth-order-child-metric-exact.json). The fourth-derivative weights are
$$
(12,24,0,0,0,0,48,144,48,96,192,432,1200,528).
\tag{5}
$$
One half of their contraction with the direct coefficients is the child tensor double divergence, $-684/m^5$.

For the center and mixed entries, the actual direct tensors are
$$
\begin{aligned}
K_{CC}^{\mathrm{dir}}
&=\frac9{2m^3}(I-ee^{\mathsf T}),\\
k_{CB,B}^{\mathrm{dir}}
&=\frac{\kappa}{m^4}\sum_c\Big[
-9B_e^c\,p_C\cdot p_B^c
-3(p_C\cdot B^c)p_{B,e}^c\\
&\hspace{37mm}
-3p_{C,e}(B^c\cdot p_B^c)
+15p_{C,e}B_e^c p_{B,e}^c
\Big],\qquad \kappa=\sqrt{\frac32}.
\end{aligned}
\tag{6}
$$
The second identity is the direct part of the established first child mixed jet: it also follows by differentiating the actual direct root metric $3(|v|^2-v_e^2)/(2|r|^3)$, then using the unique one-child color contraction. Its tensor has two ordered mixed slots. Their double divergences are $-216/m^5$ and $-432/m^5$. Consequently the complete direct principal ordering term is
$$
\boxed{
\frac14\partial_a\partial_bK^{\mathrm{dir}}_{ab}
=\frac{-684-216-432}{4m^5}
=-\frac{333}{m^5}.
}
\tag{7}
$$
This is a new contraction of the already determined physical tensors, not a rerun of their matrix jets. The virtual tensor ordering belongs instead to the complementary kinetic result below.

## Complete source ledger

Every entry in the following table is in units of $m^{-5}I$. The linked notes provide physical source formulas and exact records.

| Source in the fixed Cartesian representative | Coefficient | Placement |
| --- | ---: | --- |
| [Complete frozen $W/G/\mathcal U$ return and fold](binary-frozen-scalar-contraction.md) | $-1665/4$ | Includes the accepted entire quartic frozen increment once |
| Leading scalar density shift in the frozen return | $0$ | Central $-1152$ and fold $+1152$ cancel |
| [Direct higher half-density potential](binary-direct-density-gauge.md) | $-216$ | Full fast, slow and mixed divergence |
| [Next inverse-orbit gauge square](binary-direct-density-gauge.md#next-gauge-square) | $864$ | Separate from leading $G$ in the frozen core |
| [Ordinary static $W/G$ Born–Huang term](binary-static-born-huang-scalar.md) | $348$ | Includes the first/second graphs and positive-Gram derivative |
| [Ordinary pure-quartic Born–Huang cross](binary-quartic-mixed-scalar.md#ordinary-bornhuang-cross) | $-315/2$ | Accepted separate differential source |
| [Bare slow-metric section quadratic form](binary-direct-section-metric.md#bare-section-metric) | $288$ | Second term of (3) |
| [Real metric-compression divergence](binary-metric-compression-divergence.md) | $270$ | Third term of (3) |
| [Mixed gauge/Yukawa metric, Weyl ordered](binary-direct-section-metric.md#weyl-extraction-of-the-mixed-metric) | $-672$ | Whole compressed mixed operator |
| Direct scalar-principal Weyl term (7) | $-333$ | Only the direct tensor |
| [Quadratic complementary kinetic return](binary-quadratic-kinetic-scalar.md) | $-15$ | Includes its own virtual-tensor Weyl term |
| [Sequential-to-canonical force scalar](binary-fifth-order-scalar-source.md#differential-return-and-positive-normalization) | $66$ | Applied once after the sequential calculation |

The ordinary Born–Huang subtotal is $381/2$. The full direct geometric subtotal, including compression and Weyl ordering, is $201$. Therefore
$$
\boxed{
c_0=-\frac{1665}{4}
+\frac{381}{2}
+201
-15
+66
=\frac{105}{4}.
}
\tag{8}
$$
The [assembly record](binary-constant-scalar-assembly.json) obtains each new subtotal from its structured source output and records the accepted inputs separately. It executes no previous physical calculation.

## Exhaustion and overlap

The order-five constant scalar has no other potential vertex: the binary split has no pure-fast bosonic cubic, and the quartic physical potential and fast-linear Yukawa interaction are already retained. Four Yukawa vertices, two order-two static vertices, their three mixed placements, and the positive fold comprise the complete frozen fourth return. The scalar density vertex is fiberconstant at leading order, while its nonconstant direct jet is in the table.

For the kinetic part, the exact binary inverse differential supplies the covariant slow derivative, the direct $bb$ correction, the gauge-square block and the mixed gauge-momentum block. The pure normal metric is exactly the identity at the scalar base. The normal connection remains in the covariant derivatives and in the new normal-shape and magnetic Hessian contractions. Equations (3)–(7) include both lower scalar terms from compressing and ordering the $bb$ block; evaluating the metric at $B=0$ before these derivatives would omit them.

Ordinary differentiation of the pointwise normalized band is complete through its first and second graphs at this order. The complement of the remaining quadratic kinetic action is
$$
D=-i(\nabla_aI_0)p_a-\frac12Q\Delta_bI_0 .
\tag{9}
$$
Its return $-D^*H_f^{-1}D$ is the entire pure quadratic constant order-five contribution. Extra common-free-kinetic commutators yield at least cubic slow momentum with an order-five coefficient; reaching their constant Weyl component costs three further base derivatives. Nonlinear corrections to this complementary return first contribute scalar grade at a later order. The common child force is retained: its isolated force-square graph cancels against normalized higher graphs, while the established second common insertion has zero contracted scalar ordering divergence. The remaining mixed force effect is exactly the final $66$ frame conversion in the table. A scalar part of that frame change has no constant scalar commutator at this order.

In particular the quartic Born–Huang cross is not a second copy of its frozen return. The mixed gauge-momentum action on a section is not also inserted as a separate odd frozen source. The $288$ quadratic-form term is not the $270$ real divergence. The direct Weyl term $-333$ is not the virtual Weyl part already contained in $-15$. Physical Gauss/current scalar contractions are not appended to (8); they belong to the subsequent ordered comparison and its previously determined offset.

These facts close the constant Clifford-scalar ledger in (2), rather than merely adding selected pieces of the earlier inventory.

## Physical consequence and scope

The [actual cubic coefficient](binary-child-cubic-clifford.md) and [actual sextic coefficient](binary-scalar-sextic.md) already give the nonconstant child residual. Substituting the computed value (8) into that comparison yields
$$
\boxed{
\mathcal R_5
=\frac14\left(
|\nabla U|^2+\nabla U\cdot\nabla V_F
\right)
}
\tag{10}
$$
with the common overall factor $m^{-5}$ suppressed. The equality of $c_0$ with the earlier offset follows from the independent physical source sum. It does not remove (10). Its sharp pointwise lower bound and ordered eigenspace identities are handled in [the force calculation](binary-force-yukawa-bound.md).

This is completion of the specified constant and child-multiplier class in the fixed true-normal Cartesian graph. It is not a complete order-five operator for arbitrary center momenta, a removal of the nonconstant multiplier, an improved full $O(R^{-5})$ remainder, an invariant prepared window, or a point-spectrum conclusion. The new calculations and exhaustive source placement await independent review.
