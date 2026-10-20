# SU(4) reflected current subtraction

Date: 2026-10-20. Batch: 068. Status: exact subtraction identities for the propagated regular current, with every penalty commutator and the physical-middle comparison retained. An asymmetric identity transports the dressed complement without differentiating it. These identities do not establish the missing global weighted return estimate. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

The actual inputs are the [deep child return source](su4-deep-child-return-source.md), the [complete child Schur lift](su4-complete-child-schur-lift.md), and the asymmetric inner dressing in [whole fine leaf extension](su4-whole-fine-leaf-extension.md). The source comparison used below is the arbitrary-form extraction estimate in [inherited penalty comparison](su4-inherited-penalty-comparison.md), with the source coordinate operations of [coisometric return reduction](su4-coisometric-return-reduction.md).

## Reflection convention

Write

$$
X^\sharp(z)=X(\bar z)^*,\qquad
L=H_3+T_y,\qquad
\Pi=C_3C_3^*,\qquad
B=L+\Pi,\qquad
R(z)=(B-z)^{-1}.
\tag{1}
$$

The complete child and the spectator identity on every column of \(C_3\), including the finite child probe, remain present. In particular, \(\Pi\) is not a finite-rank parent operator.

Set \(\mathfrak A=B-z\). Then \(\mathfrak A^\sharp=\mathfrak A\) and \(R^\sharp=R\). These are pencil reflection identities. They do not say that the ordinary adjoint of a nonreal resolvent equals that resolvent.

Let \(\chi\) be the actual real scalar cone cutoff, and put

$$
X=[L,\chi],\qquad
Y=[\Pi,\chi],\qquad
Z=X+Y=[\mathfrak A,\chi].
\tag{2}
$$

All three commutators are reflected skew operators. The local physical kinetic energy gives

$$
[\chi,X]=|\nabla\chi|^2,
\tag{3}
$$

with the gradient norm in the actual kinetic metric. The physical matrix potential commutes with the scalar cutoff. The nonlocal penalty need not do so, and \(Y\) is retained below.

The identities first hold on the common nonreal graph core. Their use at a selected boundary requires that the displayed compositions already have admitted weighted form realizations.

## Exact response subtraction

Define

$$
\mathscr S_\chi(R)
=\chi R\chi-\frac12(\chi^2R+R\chi^2).
\tag{4}
$$

The resolvent commutator gives

$$
[\chi,R]=RZR,\qquad
[\chi,[\chi,R]]
=2RZRZR+R[\chi,Z]R.
\tag{5}
$$

Since \(\mathscr S_\chi(R)=-[\chi,[\chi,R]]/2\), it follows that

$$
\boxed{
\begin{aligned}
RZ^\sharp RZR
&=\mathscr S_\chi(R)+\frac12R[\chi,Z]R,\\
Z^\sharp RZ
&=\mathfrak A\mathscr S_\chi(R)\mathfrak A
+\frac12[\chi,Z].
\end{aligned}
}
\tag{6}
$$

The local double commutator has coefficient one half.

For the physical current \(X\), rather than the reference current \(Z\), define

$$
\mathscr P_\Pi
=\frac12[\chi,Y]+XRY+YRX+YRY.
\tag{7}
$$

Expanding \(Z=X+Y\) in (6) gives

$$
\boxed{
X^\sharp RX
=\mathfrak A\mathscr S_\chi(R)\mathfrak A
+\frac12|\nabla\chi|^2+\mathscr P_\Pi.
}
\tag{8}
$$

Thus the symmetric regular-response subtraction does not remove the penalty commutators. Formula (7) retains the complete source penalty, including its persistent finite child coordinate.

## Physical middle response

Keep the actual parent reference

$$
K_A=H_4+AA^*,\qquad
R_A(z)=(K_A-z)^{-1},\qquad
M_A(z)=1-A^*R_A(z)A,
\tag{9}
$$

and let

$$
\mathscr R_c(z)=J_0^\sharp R_A(z)J_0.
\tag{10}
$$

No identification of \(\mathscr R_c\) with \(R\) is made.

The actual outer dressing satisfies \(D^\sharp J_0=\chi\) and \(J_0^\sharp D=\chi\). For any admitted \(T\), including the propagated complementary field

$$
T=Q_dR\mathfrak f_3,\qquad
\mathfrak f_3=B_3c-\sqrt\gamma F_{3,y}f,
\tag{11}
$$

interpret \(\mathfrak f_3\) as the linear source row on \((f,c)\), so that \(T\) is an operator with its displayed source domain. Put \(P=DT\) and \(E_\chi=J_0XT\). Direct reflection yields

$$
P^\sharp E_\chi+E_\chi^\sharp P
=T^\sharp[\chi,X]T
=T^\sharp|\nabla\chi|^2T.
\tag{12}
$$

No commutator with \(Q_d\) occurs. The multiplier in the last expression is nonnegative, but the analytically reflected expression is not automatically a positive Hermitian quadratic form at a generic selected boundary.

Combining (8) and (12) gives the exact mixed-minus-quadratic contribution

$$
\boxed{
\begin{aligned}
P^\sharp E_\chi+E_\chi^\sharp P
-E_\chi^\sharp R_AE_\chi
={}&\frac12T^\sharp|\nabla\chi|^2T\\
&-(\mathfrak A T)^\sharp
\mathscr S_\chi(R)(\mathfrak A T)\\
&-T^\sharp\mathscr P_\Pi T\\
&-T^\sharp X^\sharp(\mathscr R_c-R)XT.
\end{aligned}
}
\tag{13}
$$

Equation (13) isolates the exact physical-middle comparison that would have to be estimated or cancelled by the remaining return terms. Replacing \(\mathscr R_c\) by \(R\) silently deletes its last line.

For orientation, if an exact residual equation is
\[
(K_A-z)P=J+E,
\]
then its full return is

$$
1-J^\sharp R_AJ
=1-P^\sharp(K_A-z)P
+P^\sharp E+E^\sharp P-E^\sharp R_AE.
\tag{14}
$$

Consequently a further cancellation of the response subtraction in (13), if available, must use the other actual principal terms in (14). It does not follow from (12) alone.

## Source coordinate absorption

Use the actual deep row notation

$$
Aq=IC_3,\qquad I=J_0\chi,\qquad
\Gamma=A^*D-qC_3^*.
\tag{15}
$$

The exact parent reference identity is

$$
(K_A-z)D
=I(B-z)+F_{\mathrm{fast}}+J_0X+A\Gamma.
\tag{16}
$$

Multiplication by the two nonreal resolvents gives

$$
\boxed{
A^*R_AJ_0XR
=qC_3^*R-A^*R_AI
-A^*R_AF_{\mathrm{fast}}R
+M_A\Gamma R.
}
\tag{17}
$$

This absorbs the raw current into an exact source coordinate correction and the displayed reference terms. It makes no one-leg positive source-weight assertion for \(J_0XR\).

There is also an exact version with the dressed complement that avoids differentiating that complement. On the admitted inner plateau, retain the actual asymmetric pair

$$
\begin{aligned}
(L-z)U_d&=U(l-z)+F_c,\\
U_d^\sharp(L-z)&=(l-z)U^*+F_c^\sharp,
\end{aligned}
\qquad U^*U_d=1,
\tag{18}
$$

and define

$$
Q_d=1-U_dU^*,\qquad Q_d^\sharp=1-UU_d^\sharp.
\tag{19}
$$

Neither operator is assigned a fast gap. Subtracting the two equations in (18) in their actual order gives

$$
\boxed{
\begin{aligned}
(B-z)Q_d-Q_d^\sharp(B-z)
&=\mathscr K_F+\mathscr K_\Pi,\\
\mathscr K_F&=UF_c^\sharp-F_cU^*,\\
\mathscr K_\Pi&=\Pi Q_d-Q_d^\sharp\Pi
=UU_d^\sharp\Pi-\Pi U_dU^*.
\end{aligned}
}
\tag{20}
$$

In particular,

$$
(B-z)Q_dR
=Q_d^\sharp+(\mathscr K_F+\mathscr K_\Pi)R.
\tag{21}
$$

The first term on the right is \(Q_d^\sharp\), not \(Q_d\). Substitution into (16) proves

$$
\boxed{
\begin{aligned}
A^*R_AJ_0XQ_dR
={}&M_A\Gamma Q_dR+qC_3^*Q_dR
-A^*R_AI Q_d^\sharp\\
&-A^*R_A
\bigl(F_{\mathrm{fast}}Q_d
+I\mathscr K_F+I\mathscr K_\Pi\bigr)R.
\end{aligned}
}
\tag{22}
$$

Only the already constructed inner source and the exact penalty extraction enter (20)–(22). No new derivative of \(U\), \(U_d\), or \(Q_d\) is introduced. These are local plateau identities unless the cutoff companions of (18) have been included in \(F_c\); they do not authorize an unsupported global extension of the inner dressing.

The penalty term has the useful exact factorization

$$
\mathscr K_\Pi
=C_3(C_3^*Q_d)-(C_3^*Q_d)^\sharp C_3^*.
\tag{23}
$$

Thus an actual small extraction \(C_3^*Q_d\) controls both penalty slots in their reflected placements.

## Local extraction criterion

On a padded common-center collar, suppose a specified set of actual source rows has the factorization

$$
A_{\mathrm{sh}}=J_0UW_A+E_A,\qquad
C_3=UW_C+E_C.
\tag{24}
$$

All original scalar amplitudes stay in \(W_A,W_C\) or in the displayed errors. Let \(\chi U=Uw\) for the common scalar center cutoff. Since \(U^*Q_d=0\) and \(J_0^*D=\chi\), the corresponding rows of the Gram correction obey

$$
\boxed{
\begin{aligned}
C_3^*Q_d&=E_C^*Q_d,\\
\Gamma_{\mathrm{sh}}Q_d
&=E_A^*DQ_d-q_{\mathrm{sh}}E_C^*Q_d.
\end{aligned}
}
\tag{25}
$$

This is a cancellation in source extraction. It requires neither a small norm for \(Q_d\) nor a gap on its range.

For shared fine rows, the actual arbitrary-form comparison gives annular extraction errors of size \(R^{-3/2}\); an original order-two scalar amplitude error is retained within that bound. The incompatible child positive leaves and the fixed child probe have their previously proved tails on this collar. Combining those estimates with the form preservation of \(D,Q_d\) gives, in these localized shared-row slots,

$$
\|C_3^*Q_dv\|
+\|\Gamma_{\mathrm{sh}}Q_dv\|
\le CR^{-3/2}\|v\|_{\mathcal V_c}.
\tag{26}
$$

Bounded source rotations and coisometric source operations preserve a bound once it has been proved for all original rows to which they are applied.

There are two distinct remaining requirements.

* A complete \(22\) spectator defect column is not a shared fine column in (24). Its relevant quantity is the actual cross extraction \(A_{22,\mathrm{def}}^*DQ_d\). At the common block-diagonal base the two outer vacuum projections intersect in the fully fine vacuum, but an estimate for the actual transported cross kernel is still needed. The single-section comparison alone does not prove that all-row bound.
* The global correction \(\Gamma=A^*D-qC_3^*\) contains \(-qC_3^*\) outside the outer cutoff support. Therefore a collar estimate such as (26) does not by itself bound \(\Gamma Q_dR\) globally. Inserting a new collar cutoff into the coordinate correction produces its own exact current companion.

These are support and source-domain issues in (22), separate from its algebraic validity.

## Compactness placement

Even the derivative-free term in (13) needs the actual endpoint weights. For example, suppose an actual source operator \(\mathcal T(z)\), including all input weights in its definition, satisfies a uniform map
\[
\mathcal T(z):\mathscr X\longrightarrow\mathcal V_{-t},
\qquad t<1,
\]
on the physical support of \(d\chi\). Then

$$
\|\mathbf1_{\{r>R\}}|\nabla\chi|\mathcal T(z)\|
\le CR^{t-1}.
\tag{27}
$$

If its local graph maps have the usual Rellich compactness and norm-continuous truncations, (27) makes \(|\nabla\chi|\mathcal T(z)\) compact and norm continuous. Both reflected endpoint maps must have their corresponding bounds.

On the comparable support, truncating the outer radius also bounds the complete child radius, so this local Rellich statement does not replace an infinite child identity by a compact operator. However, the source map in (11) contains the persistent finite child coordinate tensored with the entire outer space. An additional active input weight must be included in \(\mathcal T\) before using (27); it cannot be ignored because \(|\nabla\chi|^2\) has two inverse powers.

Accordingly, (13), (22), and (25) identify exact possible cancellations and the remaining maps to estimate. They do not assert compactness of the full reflected current contribution, a global inverse for the corrected source coordinate, or the SU(4) selected boundary inverse.

## Algebra check

A finite-dimensional nonreal check used complex self-adjoint \(5\times5\) matrices \(L,\chi\), a positive matrix \(\Pi=VV^*\), and \(z=0.37+0.61i\). It evaluated the literal matrix products in (8), (13), and (20), with independently chosen reflected dressing values in the last identity. The respective residual norms were \(4.7\times10^{-13}\), \(5.5\times10^{-12}\), and \(2.3\times10^{-14}\). The check also verified \(R(z)=R(\bar z)^*\); replacing reflection by the ordinary same-parameter adjoint changed the test matrix by norm \(3.19\). This checks the signs, the coefficient one half, and the nonreal placements; it is not a boundary-domain argument.
