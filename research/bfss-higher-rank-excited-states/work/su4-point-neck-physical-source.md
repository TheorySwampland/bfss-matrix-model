# SU(4) point-neck physical source

Date: 2026-10-22. Batch: 077. Status: the literal point-neck contribution to the penalty part of the complete physical comparison source has total weight greater than one. Its original source cutoff currents are retained. The estimate uses two moments of the extracted modified-child source, without assigning a physical moment to the modified atom. It does not identify the full selected kernel with an \(L^2\) state. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Exact source slot

Use the unchanged complete pair source and physical synthesis from [complementary source return](su4-complementary-source-return.md), equations (2), (10)–(15). Write the angle multipliers as \(c_\theta,s_\theta\), to distinguish them from a spatial-weight exponent:

$$
K=\binom{-C_3s_\theta}{C_fc_\theta},\qquad
I=[I_{\mathrm c},I_{\mathrm f}],\qquad
\Omega=F-IKK^*.
\tag{1}
$$

The complete \(C_3\) includes every original proper row, the whole positive band, and \(B_3\). The unused source coordinates, all frame copies, and every source Gram entry are retained. No scalar multiplier is moved through \(C_3\).

Let \(J\) inject the entire retained finite positive point space of the same fixed \(h_3=H_3+C_3C_3^*\), and put \(C_P=J^*C_3\). For the actual point coordinate \(t\), set \(f_P=(Jt,0)^{\mathsf T}\). Then

$$
\boxed{
K^*f_P=-s_\theta C_P^*t,\qquad
-IKK^*f_P=IKs_\theta C_P^*t.
}
\tag{2}
$$

This is the literal penalty term of \(\Omega f_P\). It is not the complete \(\Omega f_P\), which also contains \(F(Jt,0)\).

On each proper source row choose an original source-side neck multiplier \(\nu\), supported where \(\langle x\rangle\ge c\langle y\rangle\), with its admitted padding. Keep it in the source slot and define

$$
\Phi_{\mathrm{p,neck}}=IK\,\nu s_\theta C_P^*t.
\tag{3}
$$

The complementary source piece remains in the principal system. The finite probe row has no inner \(x\)-neck to which this estimate could assign an outer gain.

## Physical weight and compactness

Let \(1/2<\sigma<1\), and let \(X_b\) denote the original source space with total radius \(\langle x,y\rangle\). The new actual [low-band source second moment](su3-low-band-source-second-moment.md), equations (13), (15), proves

$$
\nu s_\theta C_P^*:
L^2_{-\sigma}(y)\longrightarrow X_{2-\sigma}.
\tag{4}
$$

Here \(s_\theta\) is the original bounded source multiplier. It does not change the weighted estimate or its specified neck support. Equation (4) uses the original extracted column \(C_3^*J\), not a moment of \(J\).

The original physical source columns have the bounded placements

$$
IK:X_b\longrightarrow L^2_b(\mathscr H_4)
\longrightarrow\mathcal Y_{4,b}
\tag{5}
$$

for the fixed weights used here. To verify the relevant column types, a proper source has its complete positive SU(2) profile and the actual normalized inner and outer fast sections; their prescribed moments bound the difference between source and physical total radii. A finite \(B_3\) column has the corresponding prescribed child moments. Fine source columns have the same finite profiles and unchanged retained spectator variables. The original physical scalar cutoffs only restrict these supports. Thus (5) follows in the original Hilbert column norm before the continuous inclusion into the physical charge-form dual \(\mathcal Y_{4,b}\). It assumes no positive spatial moment of an arbitrary coarse child vector.

Combining (3)–(5) gives the actual physical source estimate

$$
\boxed{
\Phi_{\mathrm{p,neck}}\in\mathcal Y_{4,\,2-\sigma},
\qquad
\|\Phi_{\mathrm{p,neck}}\|_{\mathcal Y_{4,\,2-\sigma}}
\le C_\sigma\|t\|_{L^2_{-\sigma}(y)} ,
\qquad 2-\sigma>1.
}
\tag{6}
$$

For \(t\in H^1_{-\sigma}(y)\), this map is compact into the displayed physical form-dual space. The source-side map (4) is compact on that input by the finite point-column second moment and local Rellich compactness, as proved in the cited note. Composing it with the bounded original column (5) preserves compactness. This includes its escaping total-radius tail, not merely compactness on a bounded physical region.

The same estimate applies to the finite sum of the literal point-neck terms in the original atlas. The columns and their source multipliers are summed in their original order; no independent pair inverse or normalized physical Gram is introduced.

## Retained cutoff current

Write \(c_j(x)=C_{3,b}^*J_j\) on one original proper source row. The specified source cutoff has the exact current

$$
[T_y,\nu]c_jt_j
=-\nabla_y\nu\cdot c_j\nabla_yt_j
-\frac12(\Delta_y\nu)c_jt_j.
\tag{7}
$$

On its comparable derivative support, the actual bounds
\(|\nabla_y\nu|\le C\langle y\rangle^{-1}\) and
\(|\Delta_y\nu|\le C\langle y\rangle^{-2}\)
combine with the same two-moment column. The first and second terms of (7) therefore belong to \(X_{3-\sigma}\) and \(X_{4-\sigma}\), respectively. Applying the original \(IK\) gives

$$
\begin{aligned}
IK\bigl(\nabla_y\nu\cdot c_j\nabla_yt_j\bigr)
&\in\mathcal Y_{4,\,3-\sigma},
&&t_j\in H^1_{-\sigma}(y),\\
IK\bigl((\Delta_y\nu)c_jt_j\bigr)
&\in\mathcal Y_{4,\,4-\sigma},
&&t_j\in L^2_{-\sigma}(y).
\end{aligned}
\tag{8}
$$

The first current is not declared compact merely from this bound. Equation (8) keeps the source-side derivative exactly where it occurs. It does not commute \(T_y\) through \(IK\); derivatives of that physical column remain in the original \(F\). Nor is a physical-side neck substituted for \(\nu\) without its exact extraction discrepancy.

## Remaining physical kernel term

The complete regular source in the augmented physical reconstruction is still
\[
\Phi=-\Omega f.
\]
The actual term (6), and its companions (8), have the positive total source weight required by the strict physical-reference radiation-free theorem. No separate optical zero is assigned to this component: interference with every other original source row remains in the full pairing.

In particular the present estimate does not control \(F(Jt,0)\) or the complete propagated deep current
\[
G_\chi Q_dG_{3,y}\bigl(B_3c-\sqrt\gamma F_{3,y}f\bigr).
\]
The retained probe coordinate \(c\) remains in \(L^2_{-\sigma}(y)\). The new negative-total-weight probe bound is not an additional positive source moment.

The matched physical/source cutoff cancellation makes the complete persistent-source imaginary pairing tend to zero for \(\sigma<1\). By itself it does not establish existence or nonnegativity of the selected outgoing physical flux, and hence does not identify the full \(\Phi\) with optical-zero data for the strict reference. The exact point border and the free ground-center coordinate therefore remain principal. The completed result here is the physical penalty-source placement (6), including the original cutoff currents and its compact point-neck map.
