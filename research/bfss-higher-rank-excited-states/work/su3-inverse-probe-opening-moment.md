# SU(3) inverse probe opening moment

Date: 2026-10-22. Batch: 075. Status: the exact original proper penalty differs from the jointly normalized whole-band opening penalty by a four-power physical operator. Its reflected massive opening equation gives every source moment strictly below \(5/2\) for \(C_3^*Z\), where \(Z\) is the actual ground-reduced inverse of the reflected finite probe. The physical moment of \(Z\) remains below one half. No reference, probe, source metric or point coordinate is changed. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Fixed whole-band object

Keep

$$
H=H_3=Q_3^2,\qquad
h=H+C_3C_3^*,\qquad
C_3=(C_{\mathrm p},B_3),\qquad
C_{\mathrm p}=(C_a)_a,
\tag{1}
$$

where \(C_a=I_{32,a}(\sqrt\gamma\,\iota_{\mathscr E}\otimes1_x)\) are all original proper physical cut columns. The finite band \(\mathscr E\), with all positive energies and multiplicities used in the fixed reference, is unchanged. Set
\[
E_{\mathscr E}=H_2|_{\mathscr E},\qquad
k=E_{\mathscr E}+T_x.
\]
The source radius is \(r=\langle x\rangle\); physical weights use \(\rho=\langle X_3\rangle\). The direct sum over genuinely different proper supports is understood. Compatible frames of one support describe the same intrinsic section.

Let \(I=\chi_0U\) be the jointly normalized intrinsic opening used in [original opening cut overlap](su3-original-opening-cut-overlap.md). Its uncut exterior section is

$$
U=J\,a(B/r)\iota_{\mathscr E}g_{\mathscr E}^{-1/2},
\qquad
g_{\mathscr E}=\iota_{\mathscr E}^*a(B/r)^2\iota_{\mathscr E}.
\tag{2}
$$

This is the same full-band section used by the actual \(Q_d\). The physical density, Clifford action and exact intrinsic frame transitions are included. It is not a separate single-energy child reference.

The auxiliary inner cutoff and the original physical row cutoffs agree in the far exterior; every fixed collar difference remains in the operators below. If the positive band is empty, the proper block is omitted.

## Exact coherent penalty remainder

On a common proper source kernel, write the original physical scalar amplitudes as \(\mu_a(X)\), and put
\[
w_a(x)=\mu_a(X_0(x)),
\]
where \(X_0(x)\) is the scalar pair configuration. The actual 073 comparison gives
\[
\mu_a(X)-w_a(x)
=O\!\left(r^{-2}(|B|^2+|Y|^2)\right)
\]
on the restricted finite-band kernel. The complement of that restriction is rapid by the whole-band moments and the Gaussian tail. On the same restricted kernel the original potential gate is flat, every active fast cutoff equals one, and the other trimmed channel types are absent. Thus the original proper partition has squared sum one there.

There is a direct two-kernel version of the scalar cancellation. The kernel of \(C_aC_a^*\) has the same source center \(x\) in its two physical arguments \(X,X'\). After the exact intrinsic frame identifications, source frame unitaries cancel within this product. Therefore, on the restricted kernels,

$$
\sum_a\mu_a(X)\mu_a(X')-1
=-\frac12\sum_a\bigl(\mu_a(X)-\mu_a(X')\bigr)^2.
\tag{3}
$$

Both squared sums in this identity are the actual original physical partition sums. They are not replaced by one on arbitrary configurations. The scalar-pair comparison bounds the right side of (3) by
\[
Cr^{-4}
\bigl(|B|^2+|Y|^2+|B'|^2+|Y'|^2\bigr)^2.
\]
The complete positive band supplies its fourth moment and the normal sections their corresponding Gaussian moments. All missing-partition tails, fixed profile differences, joint normalization corrections and inner collars are retained.

Consequently the following is an exact definition and an actual weighted bound:

$$
\boxed{
K_4:=C_{\mathrm p}C_{\mathrm p}^*-\gamma II^*,
\qquad
K_4:\mathcal H_b\longrightarrow\mathcal H_{b+4}
}
\tag{4}
$$

for every fixed admitted weight \(b\). Here \(\mathcal H_b=L^2_b(\mathscr H_3)\). The fixed core contributes at every such weight. Incompatible proper supports can only meet the finite-band kernel on its internal-neck tail; these terms have the same stronger retained bound. This is also the scalar-pair instance of the exact coherent physical calculation in [deep source quadratic cancellation](su4-deep-source-quadratic-cancellation.md), equations (4)–(7).

The coefficient in (4) is exactly the original \(\gamma\). There is no frame multiplicity: it is the original squared partition that produced (3). Every row remains in \(C_3\), and every cross entry remains in \(C_3^*C_3\). Formula (4) is an identity for the unchanged physical penalty, not a replacement reference.

## One whole-band dressed identity

For this comparison only, evaluate the one actual full-fast inverse at parameter zero and use its supported dressing \(J_d=I+V_*\). Zero lies in its coercive parameter region. The full fast complement is constructed before the finite-band restriction. This auxiliary fixed comparison does not replace the \(\lambda\)-dependent dressing inside the actual probe.

The actual opening theorem gives

$$
HJ_d=Ik+E_H,\qquad
E_H:H_a^1\longrightarrow\mathcal Y_{a+5/2},
\qquad
I^*J_d=\chi_0^2.
\tag{5}
$$

Here \(\mathcal Y_b=(\mathcal D_{-b})^*\), with \(\mathcal D_b\) the physical first-charge graph. Equation (5) uses the unrestricted opening-momentum estimate of [opening threshold fast dressing](opening-threshold-fast-dressing.md), equation (19), not its separately momentum-capped improvement. The same form calculation at zero uses the gapped inverse on the same padded exterior; it changes no term of \(h\).

For clarity, its whole-band extension uses the finite sum of those opening estimates with one common full-fast inverse. Before joint normalization each energy block has that estimate. Right multiplication by \(g_{\mathscr E}^{-1/2}\) adds the commutator with \(E_{\mathscr E}+T_x\); its off-diagonal energy entries and its center derivatives are rapidly decreasing by the finite-band moments. It is therefore a bounded first-graph source at every required fixed weight. This proves (5) for the joint band in (2), with its full energy matrix. No energy-dependent replacement of \(h\), \(B_3\), or its source coordinates is made.

Using the exact penalty decomposition (4), the unchanged \(h\) satisfies

$$
\boxed{
hJ_d=I(k+\gamma)+E_h,
}
\tag{6}
$$

where

$$
E_h
=E_H+\gamma I(\chi_0^2-1)
+K_4J_d+B_3B_3^*J_d.
\tag{7}
$$

The inner collar term in (7) is kept. The four-power operator acts on the actual \(J_d:H_a^1\to\mathcal D_a\), so its contribution is stronger than the required form-dual gain. The prescribed \(B_3\) has every fixed moment, and its coefficient \(B_3^*J_d\) is bounded on each admitted opening graph. Thus

$$
\boxed{E_h:H_a^1\longrightarrow\mathcal Y_{a+5/2}.}
\tag{8}
$$

This is the same actual \(h\) that appears in the inverse probe. It is not the local one-leaf normal form of a different child reference.

## Reflected massive extraction

Let

$$
N=\mathbf1_{\{0\}}(h),\qquad Q_h=1-N,\qquad
S(\lambda)=Q_d^\#(\lambda)B_3,\qquad
Z(\lambda)=h^{-1}Q_hS(\lambda).
\tag{9}
$$

The actual 074 result gives, uniformly on a smaller fixed fast-parameter disk,

$$
Z(\lambda)\in\mathcal H_q,\qquad
\rho^{q+1}Q_3Z(\lambda)\in L^2,
\qquad 0\le q<\frac12.
\tag{10}
$$

It also gives \(Z\in D(h)\). The forcing
\[
f(\lambda)=Q_hS(\lambda)=S(\lambda)-NS(\lambda)
\]
has every physical moment strictly below \(5/2\), because the actual ground space is contained in the original \(H\)-ground space. No stronger moment is assigned to \(NS\).

Reflect (6) and apply it to this actual solution. In the opening form dual the equation is exactly

$$
\boxed{
(k+\gamma)I^*Z(\lambda)
=J_d^*f(\lambda)-E_h^*Z(\lambda).
}
\tag{11}
$$

The first term belongs to \(H_t^{-1}\) for each \(t<5/2\): \(J_d:H_{-t}^1\to\mathcal D_{-t}\), and \(f\in\mathcal H_t\). The second term belongs to \(H_{5/2}^{-1}\) by (8) and \(Z\in\mathcal D_0\). These are literal adjoint graph placements; unrestricted Hilbert boundedness of an oblique dressing is unnecessary.

The complete opening operator \(k+\gamma\) is uniformly massive and retains all center momenta. Its actual weighted free inverse satisfies
\[
(k+\gamma)^{-1}:H_t^{-1}\longrightarrow H_t^1
\]
for every fixed \(t\). The extracted coefficient \(I^*Z\) is already in the unweighted opening graph. Uniqueness there identifies it with the weighted solution of (11). Thus

$$
\boxed{
I^*Z(\lambda)\in H_t^1(\text{whole opening source}),
\qquad t<\frac52.
}
\tag{12}
$$

All the bounds are uniform on the same fixed parameter disk, and all fixed fast-parameter derivatives have the same assertion.

## Original source moment

Return the exact 073 original-row identity, without changing its cuts:
\[
C_a=\sqrt\gamma\,(Iw_a+\Delta_a),
\qquad
\Delta_a:L_b^2\longrightarrow\mathcal H_{b+2}.
\]
Its reflected placement is

$$
C_a^*Z
=\sqrt\gamma\left(w_a^*I^*Z+\Delta_a^*Z\right).
\tag{13}
$$

The first term has every source moment below \(5/2\) by (12) and boundedness of the source multiplier. The second belongs to source weight \(q+2\) whenever \(Z\in\mathcal H_q\). For any requested \(t<5/2\), choose \(q<1/2\) with \(t<q+2\). Equation (10) supplies that choice. The finite probe coordinate is finite dimensional in the child source and is retained separately.

Summing the complete original row set proves

$$
\boxed{
C_3^*Z(\lambda):
\mathbb C^m\longrightarrow\mathscr C_{3,t},
\qquad t<\frac52.
}
\tag{14}
$$

The source radius on each proper row is its original center radius; the finite probe coordinate has unit child weight. The statement does not say that the parent product probe space is finite dimensional. No source-coordinate metric is normalized or discarded.

Since \(C_3:\mathscr C_{3,t}\to\mathcal H_t\) is the original weighted reconstruction, the exact equation for the unmodified physical child now gives

$$
\boxed{
HZ(\lambda)=Q_hS(\lambda)-C_3C_3^*Z(\lambda)
\in\mathcal H_t,\qquad t<\frac52.
}
\tag{15}
$$

Equation (15) improves the controlled right side of the original-child equation. It does not improve the physical moment of \(Z\) beyond (10), because the projected ground tail remains present.

The actual raw-generator estimate can now also be applied to \(Q_3Z\), since \(\rho HZ\in L^2\). In particular, for the established parent-filtered homogeneous conjugate, the bounded filtered charge commutator makes \(A_{\mathrm{hom}}Z\) a first-charge-domain vector. Further weighted conjugate or positive-boundary conclusions still require their stated operator placements; no inverse-energy factor is commuted through a conjugate in this argument.
