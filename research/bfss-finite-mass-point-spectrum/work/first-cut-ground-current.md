# Actual first-cut ground curvature as a bounded current

**Batch 80 update.** The [positive-child current](positive-child-squeeze-current.md) and [actual paired squeeze commutator](first-cut-child-squeeze-commutator.md) now control the remaining positive-to-positive block. Together with the whole ground block proved here, they give [full rank-three compression and a rank-four point gap](rank-three-curvature-threshold.md). The actual connection remains essential.

The ground-to-positive part of the retained rank-two child curvature is below the parent charge scale on the complete positive rank-three low-energy interval. Its leading different-axis connection is retained. The argument expresses that curvature block as a bounded current, transfers the current through the actual grouped first-cut map, and uses the actual cross-axis comparison only in a paired commutator. In particular, no derivative-free estimate on an arbitrary ambient coefficient row is required.

This is a batch-79 derivation, pending independent review. The positive-to-positive child block remains. Thus the result removes one specific obstruction to a rank-three continuous compression theorem, without asserting that theorem or a rank-uniform exclusion.

## Actual map and statement

Fix rank three and an admissible fixed original root floor. Use the original decorated exterior map and the real unit polar column of [paired first-cut curvature](paired-first-cut-curvature.md). Set

$$
F=N_0^*F_{\rm dec},\qquad \eta=Fu,
\qquad P_E=\mathbf1_{(0,E]}(H_3).
\tag{1}
$$

The codomain retains one copy of each actual first cut and its ordinary canonical product. Its Hamiltonian and charges are denoted by $\mathscr H$ and $T_\alpha$. Every nontrivial child is the physical rank-two operator. Let $P$ be its whole zero projection on each copy, tensored with the complete free-center factor, and let $P^\perp=I-P$. Both projections commute with $T_\alpha$ and $\mathscr H$.

For the graded child curvature $M_{s,\alpha}$, define its entire ground cross block as a weak form:

$$
M^{\rm cross}_{s,\alpha}
=P M_{s,\alpha}P^\perp+P^\perp M_{s,\alpha}P.
\tag{2}
$$

Then, for fixed rank and floor,

$$
\boxed{
\|P_EF^*M^{\rm cross}_{s,\alpha}FP_E\|
\le C E^{3/4},\qquad 0<E\le E_0.
}
\tag{3}
$$

All constants are fixed-rank constants. The map $F$ in (1) is not replaced by an independently prescribed channel. It includes the actual fast gate, common band, slice density, Slater section and scalar weights through $F_{\rm dec}$.

## Whole-kernel bounded primitive

On a rank-two child put

$$
f=|x|^2/2,\qquad P_0=\mathbf1_{\{0\}}(H_2),
\qquad A=H_2fP_0,\qquad B=\frac{A-A^*}{3i}.
\tag{4}
$$

The [whole-kernel quadratic Ward primitive](point-quadratic-ward-resonance.md#ground-to-continuum-compression) and [quadratic domain theorem](binary-quadratic-threshold-primitive.md) give

$$
M_{2,\alpha}P_0=\frac13Q_{2,\alpha}H_2fP_0,
\qquad P_0M_{2,\alpha}P_0=0.
\tag{5}
$$

The entire kernel is finite dimensional, and $fP_0$ is bounded into the stated $H_2$ graph domains. Hence $A$, $B$ and $Q_{2,\alpha}B$ are bounded. No uniqueness is used. Also $P_0A=0$, $AP_0=A$, and $B$ is self-adjoint and even in child fermion parity.

Since $Q_{2,\alpha}P_0=0$,

$$
\boxed{
i[Q_{2,\alpha},B]
=\frac13(Q_{2,\alpha}A+A^*Q_{2,\alpha})
=P_0M_{2,\alpha}P_0^\perp+P_0^\perp M_{2,\alpha}P_0.
}
\tag{6}
$$

Extend $B$ to every actual cut, with its original grading convention, and call the direct sum $B_\oplus$. Its even parity makes it commute with the free-center charge. Thus

$$
M^{\rm cross}_{s,\alpha}=i[T_\alpha,B_\oplus].
\tag{7}
$$

For any canonical form vector $z$, the factorization $A=H_2fP_0$ gives the additional diagonal bound

$$
|\langle z,B_\oplus z\rangle|
\le C\mathscr q[z]^{1/2}\|z\|,
\qquad \mathscr q[z]=\|\mathscr H^{1/2}z\|^2.
\tag{8}
$$

Indeed $\langle z,Az\rangle=\langle H_2^{1/2}z,H_2^{1/2}fP_0z\rangle$, and the second factor is bounded by $C\|z\|$. Row Cauchy--Schwarz keeps the original summed norm and energy; there is no source-label count.

## Complete corrected first-cut source

Let $r=(r_c)_c$ and $\Gamma=\Gamma_{\rm cut}$ be the original grouped scalar column and extraction. Retain its actual self-adjoint connection

$$
L_\alpha=([Q_\alpha,r_c])_c,\qquad
\mathcal C^r_\alpha=L_\alpha r^*+rL_\alpha^*,
\qquad K^r_\alpha=\Gamma\mathcal C^r_\alpha\Gamma^*.
\tag{9}
$$

On the exterior radial plateau $r^*r=1$. In the fixed root transition region the defect of this identity is retained as a compact-radius source. Equivalently one can temporarily include the original core scalar row and then remove its displayed transition terms. No exterior point equation is assumed.

The actual paired identity (22)--(23) of [the first-cut theorem](paired-first-cut-curvature.md) and the original geometric cancellation give

$$
(T_\alpha-K^r_\alpha)F-FQ_\alpha=e_\alpha.
\tag{10}
$$

Here $e_\alpha$ contains the full local extraction residual, the complete geometric discard, the paired decoration error, the transport difference between $F$ and $\Gamma r$, and the fixed root transition terms. In particular, $K^r_\alpha F$ has not been discarded from the canonical equation.

The complete residual satisfies

$$
\boxed{\|e_\alpha P_E\|\le C E^{3/4}.}
\tag{11}
$$

We give the all-form local estimate behind (11), since a point-state source estimate would have insufficient scope. Let $v$ have physical radial support in $L\le r\le4L$, with $L$ above the fixed floor, and put $m=\|v\|$, $a=q_3[v]^{1/2}$. The intrinsic row estimate (26) and discard estimate (20)--(23) in [the common-frame construction](common-frame-connection.md) imply

$$
\|e^{\rm int}_\alpha v\|+
\|e^{\rm discard}_\alpha v\|
\le C L^{-3/2}(a+m).
\tag{12}
$$

The factors $1+A_L$ in that argument are bounded for $L$ above the fixed admissible floor. The scalar root factors and their derivatives retain their square-summed bounds after polar contraction. Multiplication by the unit output column cannot enlarge the intrinsic row. The discarded-vector estimate includes the original removed fast tail; it is not only a normal-projection bound.

The fast-gate row obeys the same estimate: choose the third Gaussian moment in the actual gate bound (27) of that source. The paired decoration error is bounded by $C\|\rho^{-5/2}v\|$, and $K^r_\alpha(F-\Gamma r)$ has right radius order four. Both are smaller than (12).

The common diagonal needs its stronger actual cancellation. The bound (44) in [the common-fast-band theorem](common-fast-band.md) is

$$
\|W_\alpha(b)\|\le C\frac{\sqrt{\delta_b}}{B^2}.
\tag{13}
$$

On the shell, actual canonical allocation gives $\mathscr q[\eta_v]\le C(a^2+L^{-2}m^2)$. The ordinary child Yukawa lower bound is $-CL$ there. Hence

$$
\int\delta_b^2|\eta_v|^2
\le C(a^2+Lm^2),\qquad
\|W_\alpha\eta_v\|^2
\le C L^{-4}(a+L^{1/2}m)m.
\tag{14}
$$

The second estimate uses Cauchy--Schwarz and the original contraction $\|\eta_v\|\le m$. Therefore

$$
\|W_\alpha\eta_v\|
\le C(L^{-3/2}a+L^{-7/4}m)
\le C L^{-3/2}(a+m).
\tag{15}
$$

For the first inequality, apply the geometric-mean inequality to $L^{-2}a^{1/2}m^{1/2}$, using $L^{-3/2}a$ and $L^{-5/2}m$. Thus every term of the actual residual has been included in (12).

Use the nonsquare dyadic partition and exact floor-plateau identity from [weighted actual allocation](physical-charge-form-envelope.md#weighted-actual-allocation). Locality in the original slow output and the hard gate on every fast integral leg give uniformly finite radial overlap. The removed-tail part is local. Summing the squared shell bounds, including the scalar commutator of the partition, yields

$$
\|e_\alpha u\|
\le C\left(\|\rho^{-3/2}Qu\|_{\rm rms}
+\|\rho^{-3/2}u\|\right).
\tag{16}
$$

The fixed inner shell obeys the same estimate with a floor-dependent constant. This uses a bounded compact-radius row, not a compactness assertion for an unbounded source. The partial sums converge in the actual charge graph, so the original closed map and source identify the limit.

The accepted [weighted reduced Hardy bound](point-weighted-hardy-escape.md), already at exponent $3/2$, applies to $u\in\operatorname{Ran}P_E$ and to every $Q_\beta u$, since the charges preserve that interval. It gives $\|\rho^{-3/2}u\|\le CE^{3/4}\|u\|$ and $\|\rho^{-3/2}Qu\|_{\rm rms}\le CE^{5/4}\|u\|$. This proves (11). The argument needs neither a point equation nor the stronger Hardy extension developed separately in batch 79.

## Paired actual connection comparison

The [actual cross-axis finite-column comparison](first-cut-finite-column-transport.md) applies to the finite child column generated by $\operatorname{Ran}P_0$ and $\operatorname{Ran}A$. Its required weighted ordinary graph norms are finite: the [rank-two full-state moments](binary-rank-two-collar-transfer.md) give every position moment below nine, and the ordinary shell graph hierarchy makes $A=H_2fP_0$ have the necessary second position moment and first weighted derivative. This uses only fixed-rank whole-kernel bounds.

For this finite column $\Phi$, the comparison retains the actual nonlinear slice changes, fast Gaussian, Slater line, gauge action, density and center displacement. Its consequence is

$$
|\langle z,i[K^r_\alpha,B_\oplus]z\rangle|
\le C\mathscr q[z]
\tag{17}
$$

on the canonical form domain, with the fixed radial transition included. More explicitly, the complete connection has a free-center reference $C^\infty_\alpha$ which commutes with $B_\oplus$. For $v=\Phi^*z$, the comparison controls the paired difference by

$$
\|\mathsf B^{-1}z\|
\left(\||c|^{-1}v\|+\|\nabla_cv\|\right),
\qquad \mathsf B=(1+|x|^2+|c|^2)^{1/2}.
\tag{18}
$$

Nine-dimensional free-center Hardy and nonnegativity of the ordinary child Hamiltonian bound both factors by $C\mathscr q[z]^{1/2}$. Each adjoint term is the conjugate pairing of a column term; no derivative of an arbitrary internally excited input is introduced. The center derivative in (18) remains and is paid by its actual canonical form. Equation (17) is a form comparison, not an unweighted norm estimate for a cross-axis row.

## Transfer of the current

Define the bounded physical observable

$$
\mathcal B=F^*B_\oplus F.
\tag{19}
$$

Actual allocation gives $\mathscr q[Fu]\le CE\|u\|^2$ on $P_E$. Equation (8) and polarization therefore imply

$$
\|P_E\mathcal BP_E\|\le C E^{1/2},\qquad
\|P_Ei[Q_\alpha,\mathcal B]P_E\|\le C E.
\tag{20}
$$

The second identity is the weak charge commutator compressed to its invariant physical spectral interval. All factors preserve the form domains needed for the preceding calculation; alternatively it follows directly by closing its bounded compressed pairings.

Using (10) on the two physical legs gives the exact weak identity

$$
F^*i[T_\alpha,B_\oplus]F
=i[Q_\alpha,\mathcal B]
+F^*i[K^r_\alpha,B_\oplus]F
+i(e_\alpha^*B_\oplus F-F^*B_\oplus e_\alpha).
\tag{21}
$$

Equations (11), (17) and (20) bound these three terms on $P_E$ by $CE$, $CE$ and $CE^{3/4}$ respectively. Together with (7), they prove (3).

## Remaining positive-child block

The ground diagonal is exactly zero, so (3) reduces the actual retained form to

$$
\boxed{
P_EF^*M_{s,\alpha}FP_E
=P_EF^*P^\perp M_{s,\alpha}P^\perp FP_E
+O_{\mathcal B}(E^{3/4}).
}
\tag{22}
$$

The remaining coefficient $P^\perp Fu$ has small mean child energy. It is still a forced vector and need not lie in a shrinking child spectral interval. This proof does not infer a strict all-form bound for the positive-child curvature. Further actual control of that block, or an ordered higher canonical graph estimate, is required before the rank-three continuous compression rate follows. The original increasing-rank finite-mass existence problem remains unresolved.

The exact unit entry was read in full. The forum stayed closed, no other research unit or AGENTS2.md was used, and no unchanged certificate was rerun. The finite-column transport was developed by a focused helper; the actual residual and bounded-current transfer are derived here. All new conclusions await independent review.
