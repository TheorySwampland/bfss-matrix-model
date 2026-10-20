# Spectator exterior scattering energy window

Date: 2026-10-20. Batch: 068. Status: a new uniform physical-energy comparison for the complete local exterior scattering operator, with an exact remaining global matching row; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [full thin return](spectator-thin-section-quantum-return.md), [logarithmic return inverse](spectator-logarithmic-return-leakage.md), [complete incoming flux gain](spectator-incoming-flux-gain.md), the actual [independent rest entry](spectator-quantum-rest-entry.md), and the new [exterior flux scattering](spectator-exterior-flux-scattering.md). No previous coefficient certificate or numerical calculation is rerun.

## Result

Write the actual full operator as

$$
P_h(\lambda)=P_h(0)-\lambda,\qquad
|\lambda|\le Z h^{4/3},
\qquad
r=\epsilon h^{1/6},\quad
\theta=h/r^2,\quad
L=\log(K_0^2r^2/h).
\tag{1}
$$

The constant \(Z\) is fixed. The section space contains all forty-four tangential variables, the full Clifford and intertwiner fiber, and the inherited physical coefficient space. The complete local rest input is retained.

After eliminating the controlled internal return, let \(\mathcal S_h(\lambda)\) be the complete exterior scattering operator constructed below. There are compatible fixed section Hilbert spaces and fixed smooth masks for which

$$
\boxed{
\|\mathcal S_h(\lambda_2)-\mathcal S_h(\lambda_1)\|
\le C L\frac{|\lambda_2-\lambda_1|}{h}.
}
\tag{2}
$$

Equation (2) is exact in the compact auxiliary first-order model. For the actual microlocal Poisson maps, append \(O(\theta^N L^2)\), with arbitrary prescribed \(N\), after increasing the parametrix order. In particular,

$$
\sup_{|\zeta|\le Z}
\|\mathcal S_h(\zeta h^{4/3})-\mathcal S_h(0)\|
\le C_Z h^{1/3}L+O(\theta^N L^2)=o(1).
\tag{3}
$$

The logarithmic loss in (2) uses both flux rows. Differentiating the internal inverse by its norm alone would introduce an unnecessary second power of \(L\).

This theorem compares the full scattering operator, including the actual independent rest-entry column. It does not assert that this input is small. It also does not construct the remaining exterior return or an inverse for the global matching problem.

## Fixed physical energy comparison

Use the common positive-crossing section, nested wider preimage and output patches, and the actual uniformly finite return from the accepted construction. On these patches,

$$
cr\le -p_v\le Cr,\qquad
0<\tau_-\le\tau\le\tau_+<\infty.
\tag{4}
$$

The energy change in (1) is much smaller than \(r^2\). In the uniform scaled coordinates, its size is

$$
\frac{|\lambda|}{r^2}=O(h).
\tag{5}
$$

Consequently, the same nested compact patches retain transversality, a fixed margin from every cutoff transition, and the same uniform flight-time bounds throughout the interval (1). No long-time Egorov argument is used.

The incoming and outgoing positive flux metrics depend on \(\lambda\). Identify their Hilbert spaces with their values at zero by the positive square-root maps. In the configuration section these metrics have principal symbol \(|p_v(\lambda)|\); differentiating the characteristic root gives

$$
|\partial_\lambda p_v|\le C/r,\qquad
\|G(\lambda)^{-1/2}\partial_\lambda G(\lambda)
G(\lambda)^{-1/2}\|\le C/r^2.
\tag{6}
$$

These statements are localized between the fixed nested patches. The corresponding full tangential operators satisfy the same bounds in the uniform scaled calculus. The complete Hermitian Clifford term is retained.

Choose the masks \(E,F\) on these fixed identified spaces:

$$
E=E^*,\quad F=F^*,\quad EF=FE,\qquad
E^2+F^2=I.
\tag{7}
$$

Their plateaus can be chosen inside the common energy-independent margins furnished by (5). Thus they are independent of \(\lambda\) in the identified spaces. Their physical symbols need not be independent of the characteristic root.

Let \(U_h(\lambda)\) be the complete flux-unitary finite-flight transfer in these identifications. Then

$$
\boxed{
\|U_h(\lambda_2)-U_h(\lambda_1)\|
\le C\frac{|\lambda_2-\lambda_1|}{h}.
}
\tag{8}
$$

Here is a direct finite-flight justification. The rescaled equation has parameter \(\theta=h/r^2\), while its scalar energy variable is \(\lambda/r^2\). Differentiating its uniformly bounded first-order generator with respect to \(\lambda\) costs \(C/r^2\). Duhamel over the uniformly bounded flight interval therefore costs

$$
\frac1\theta\frac{|\lambda_2-\lambda_1|}{r^2}
=\frac{|\lambda_2-\lambda_1|}{h}.
\tag{9}
$$

The same estimate follows by applying the accepted inhomogeneous Poisson transfer to
\((P_h(0)-\lambda_2)K_{\lambda_1}
=(\lambda_1-\lambda_2)K_{\lambda_1}\).
The normalized bulk Poisson operator is uniformly bounded on a finite flight, and the source-to-section transfer has norm \(C/h\). Endpoint normalization contributes at most \(C|\lambda_2-\lambda_1|/r^2\) by (6), which is smaller than the right side of (8). Moving output hitting times and the complete matrix transport are already included in the fixed first-order identification.

One may use an exact compact first-order auxiliary propagator and then pull it back microlocally. This auxiliary propagator does not select a global self-adjoint extension of the original minimal operator. The actual pullback has the prescribed arbitrary-order \(\theta\) error.

The retained inverse remains uniformly controlled:

$$
M_\lambda=E U_h(\lambda)E,\qquad
R_\lambda=(I-M_\lambda)^{-1},\qquad
\|R_\lambda\|\le CL.
\tag{10}
$$

Indeed, the scalar shift commutes with the bounded logarithmic observable, and (5) preserves all strict finite-flight margins. The accepted one-return proof therefore applies uniformly on (1), with the same retained mask.

## Complete exterior port

For smooth masks, the matrix with entries \(EUE,EUF,FUE,FUF\) is not a unitary on the doubled space. The new exterior-flux note supplies the exact completion

$$
\mathcal V_\lambda
=
\begin{pmatrix}
E U_\lambda E&E U_\lambda F&F\\
-F&E&0\\
-F U_\lambda E&-F U_\lambda F&E
\end{pmatrix}
=
\begin{pmatrix}
M_\lambda&N_\lambda\\
K_\lambda&D_\lambda
\end{pmatrix}.
\tag{11}
$$

The internal space is one copy of the section space; the exterior space is its direct sum with itself. The first exterior input is the physical discarded trace. The second is the explicit completion port. Formula (11) is a product of two unitary mask rotations and one copy of \(U_\lambda\), so it is unitary. In particular,

$$
N_\lambda N_\lambda^*=I-M_\lambda M_\lambda^*,
\qquad
K_\lambda^*K_\lambda=I-M_\lambda^*M_\lambda.
\tag{12}
$$

For exterior input \(e\), the closed internal amplitude and complete exterior output are

$$
a=R_\lambda N_\lambda e,\qquad
\mathcal S_\lambda e
=D_\lambda e+K_\lambda R_\lambda N_\lambda e.
\tag{13}
$$

Internal input and output are equal. Unitarity of (11), and the inverse internal problem for \(\mathcal V_\lambda^*\), prove that \(\mathcal S_\lambda\) is unitary on the complete exterior space. The physical input is \((y_-,0)\); the completion output vanishes only when the actual stationary consistency equation holds. It must not be omitted from a general input calculation.

Both reconstruction maps gain only the square root of the internal inverse:

$$
\begin{aligned}
(R_\lambda N_\lambda)(R_\lambda N_\lambda)^*
&=R_\lambda+R_\lambda^*-I,\\
(K_\lambda R_\lambda)^*(K_\lambda R_\lambda)
&=R_\lambda+R_\lambda^*-I.
\end{aligned}
\tag{14}
$$

Thus

$$
\|R_\lambda N_\lambda\|+\|K_\lambda R_\lambda\|
\le C\sqrt L.
\tag{15}
$$

These identities use the complete incoming and outgoing defects in (12). They remain valid when one of the physical columns is the order-one independent rest-entry transfer.

## Two-energy identity

Use subscripts \(1,2\) for the two energies. Put

$$
\Gamma_j=
\begin{pmatrix}R_jN_j\\I\end{pmatrix},
\qquad
\Delta_j=
\begin{pmatrix}K_jR_j&I\end{pmatrix}.
\tag{16}
$$

The following exact identity holds:

$$
\boxed{
\mathcal S_2-\mathcal S_1
=\Delta_2(\mathcal V_2-\mathcal V_1)\Gamma_1.
}
\tag{17}
$$

To verify it, write \(A_j=R_jN_j\). The internal equation gives

$$
A_2-A_1
=R_2\bigl((M_2-M_1)A_1+N_2-N_1\bigr).
\tag{18}
$$

Substituting (18) into
\(\mathcal S_2-\mathcal S_1
=D_2-D_1+(K_2-K_1)A_1+K_2(A_2-A_1)\)
is exactly (17). No derivative of \(R_\lambda\) is estimated separately.

By (15), both \(\Gamma_j\) and \(\Delta_j\) have norm \(O(\sqrt L)\). The fixed unitary factors in (11) give

$$
\|\mathcal V_2-\mathcal V_1\|
=\|U_2-U_1\|.
\tag{19}
$$

Equations (8), (17), and (19) prove (2).

The same estimate applies to every fixed input and output subcolumn, including the physical discarded-to-discarded map and the completion-consistency map. This follows by composing (17) with the corresponding norm-one inclusions and projections. It does not require an incoming packet to have an earlier selected outgoing history.

The separate [feedback-phase identity](spectator-exterior-feedback-phase.md) concerns a phase inserted at each internal traversal. Its positive dwell identity is useful but is not substituted for the physical-energy argument (8). In particular, no identification of an artificial feedback phase with the scalar energy variable is made here.

## Physical global matching row

The new exterior-flux note identifies the physical blocks as

$$
\mathcal S_\lambda
\begin{pmatrix}y\\0\end{pmatrix}
=
\begin{pmatrix}Q_\lambda y\\-T_\lambda y\end{pmatrix},
\qquad
T_\lambda^*T_\lambda+Q_\lambda^*Q_\lambda=I.
\tag{20}
$$

For the actual localized stationary solution, its source \(g\) gives

$$
Q_\lambda y_-=A_\lambda g,\qquad
y_+=T_\lambda y_-+C_\lambda g,
\qquad
\|A_\lambda\|+\|C_\lambda\|\le C\sqrt L.
\tag{21}
$$

All these traces use the positive flux normalization. The source obeys

$$
\|g\|
\le\frac C h
\bigl(
\|\Gamma_{\mathrm{fl}}P_h(\lambda)u\|
+\|[P_h(\lambda),B_{\mathrm{fl}}]u\|
\bigr)
+O(\theta^N)\bigl(\|u\|+h^{-1}\|P_h(\lambda)u\|\bigr).
\tag{22}
$$

The second norm in (22) is included when an independent nontransported cutoff is used. For the fully transported covered flight it is absent. An uncovered preimage or a real additional interface is instead retained as a separate incoming source column. Equation (22) is a graph-continuous localized trace statement on the minimal domain, obtained from the compact physical core; it assigns no raw trace or boundary condition to an arbitrary unlocalized domain vector.

Suppose, as an additional input not established here, that the actual exterior region provides a return map \(\mathcal W_\lambda\) and its complete exterior source \(d\):

$$
y_-=\mathcal W_\lambda y_++d.
\tag{23}
$$

If this map is flux contractive, the exact remaining matching row is

$$
\boxed{
\mathcal G_\lambda y_-=
\begin{pmatrix}
Q_\lambda\\ I-\mathcal W_\lambda T_\lambda
\end{pmatrix}y_-
=
\begin{pmatrix}
A_\lambda g\\
\mathcal W_\lambda C_\lambda g+d
\end{pmatrix}.
}
\tag{24}
$$

Neither (23) nor a lower bound for (24) follows from the local internal inverse. In particular, setting \(d=0\) would require an actual covered exterior propagation or an independently proved boundary condition.

If a future exterior theorem establishes

$$
\|\mathcal G_\lambda y\|\ge\alpha_h\|y\|,
\qquad 0<\alpha_h\le1,
\tag{25}
$$

then (21)–(24) and the internal reconstruction give the concrete conditional estimate

$$
\boxed{
\|x\|
\le C\frac{L}{\alpha_h}\|g\|
+C\frac{\sqrt L}{\alpha_h}\|d\|.
}
\tag{26}
$$

Thus the natural budget for a target residual \(o(h^{4/3})\), with the complete exterior source separately controlled, is

$$
\frac{h^{1/3}L}{\alpha_h}=O(1),
\tag{27}
$$

or a smaller ratio for a robust vanishing error. This is a sufficient conditional budget, not a claimed lower bound for \(\alpha_h\).

The local part of the row (24) varies by \(O(h^{1/3}L)\) throughout the target energy window, by (3). An exterior comparison
\(\|\mathcal W_{\lambda_2}-\mathcal W_{\lambda_1}\|\)
would supply the remaining variation. Hence a matching lower bound much larger than \(h^{1/3}L\) would be stable across this window if the exterior variation is smaller as well. No such exterior estimate is asserted.

For clarity, when \(\mathcal W\) is contractive and \(v=T y\),

$$
\|y\|^2-\|\mathcal W T y\|^2
=\|Qy\|^2
+\|(I-\mathcal W^*\mathcal W)^{1/2}Ty\|^2.
\tag{28}
$$

This is the exact flux loss remaining after the internal return has been eliminated. It includes the completion consistency and the genuine exterior loss. Without a quantitative lower bound on this loss or on the full row (24), a lossless returning component is still possible. The actual independent rest input is compatible with that possibility; its order-one transfer is retained in (20)–(28).

The new result is therefore an energy-stable, flux-complete local scattering interface with the correct source budget. The global exterior return and its quantitative matching lower bound remain the unresolved parts.

The accompanying [full rest flux balance](spectator-full-rest-flux-balance.md) constructs uniform incoming and outgoing annular ports over the compact occupied base and keeps the complete classical source balance. Those ports are not automatically identified with the common return section used here. The new [weighted asinh calculus](spectator-weighted-asinh-functional-calculus.md) supplies an actual bounded nonlinear shifted \(h/L\) estimate, retaining its signed drift and transformed collar forms. Neither result is substituted for the missing exterior map or matching lower bound in (23)–(25).
