# Actual regular low-current oblique return

Date: 2026-10-20. Batch: 069. Status: the doubly low-child compressed conic current has a small reflected quadratic return through the actual regular child resolvent and the actual oblique dressed complement. The complete penalty, its persistent finite child coordinate, and all regular-child point spectrum are retained. The result is a bounded quadratic form with the explicit source endpoints below. It does not give an additional positive spatial-weight gain for the full global synthesis row. The new deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. The actual penalty overlap and outer-parameter estimates are proved in [low-energy penalty overlap](positive-threshold-low-energy-penalty-overlap.md). The new [regular penalty zero resolvent](su3-penalty-zero-resolvent.md) proves the complete regular-current return used here. The current factorization itself is the closed [low-energy current theorem](complete-child-low-energy-current-return.md). The actual physical placement of the oblique operator, including its plateau and cutoff companions, is [reflected current subtraction](su4-reflected-current-subtraction.md). The complete free-center critical inverse is the existing [complete product free division](complete-product-radiation-free-division.md).

## Actual operator and fixed cap

Use the actual operators

$$
H=H_3=q^2,\qquad
C_3=(\sqrt\gamma I,B_3),\qquad
V=C_3C_3^*,\qquad h=H+V,
\qquad G(z)=(h+T_y-z)^{-1}.
\tag{1}
$$

The original source column \(I\), its scalar cut, and the finite column \(B_3\) remain unchanged. The factor \(B_3\) is still tensored with the complete outer Hilbert space. Put \(r=\langle y\rangle\) and \(\rho=\langle X_3\rangle\).

Choose a fixed compact parent parameter neighborhood and a fixed smooth compact kinetic cap \(\kappa(T_y)\). Its support is contained in the parameter range admitted by the actual inner fast inverse. It can be chosen equal to one on the low-child part of the parent total-energy window, as in equation (6) of the low-energy current theorem. The cap is fixed before shrinking \(\delta\); its derivatives do not grow with \(\delta\).

Let

$$
F_\delta=f(H/\delta)(1-\Pi_0(H)),\qquad
E_\delta=F_\delta\kappa(T_y),\qquad
L=\epsilon R\ge1,
\tag{2}
$$

and retain the actual annular relative-cone cutoff
\(\chi_{R,\epsilon}=\theta_R(y)\chi(\rho/(\epsilon r))\).
The exact compressed current is

$$
\mathcal C=E_\delta[H+T_y,\chi_{R,\epsilon}]E_\delta.
\tag{3}
$$

All subsequent conclusions concern this displayed spectral placement. The factors in (2) are not moved through \(\chi_{R,\epsilon}\), through \(G\), or through the oblique operator.

The closed current theorem gives

$$
\mathcal C=Xw_L,\qquad
w_L=(\rho+L)^{-1},\qquad
\|X\|\le C\nu,
\quad
\nu=\sqrt\delta+L^{-1}
+\epsilon(1+\delta^{-1/2}L^{-1}).
\tag{4}
$$

The new penalty theorem, retaining both the low and high spectrum of \(h\), proves

$$
\boxed{
\|\mathcal C G(z)\mathcal C^*\|
\le C\bigl(\nu^2+k_\delta^2\bigr),
\qquad
k_\delta=\sqrt\delta+\frac{\delta}{\epsilon}.
}
\tag{5}
$$

It is useful to recall why (5) is an actual penalty statement. The low \(h\)-spectrum uses the proved ground-reduced zero LAP for \(h\). The high \(h\)-spectrum uses the universal outer free inverse and the exact leakage estimate
\(\|\mathcal C\eta(h)r\|\le Ck_\delta\).
That leakage is derived from \(h=H+C_3C_3^*\) and the actual \(F_\delta C_3=O(\sqrt\delta)\), rather than by asserting that \(F_\delta\) commutes with \(h\). Every positive atom of \(h\) in the high spectral part remains present.

## Actual oblique correction

On the admitted common inner plateau, let \(U\) be the actual normalized positive-leaf embedding and \(U_d(z-T_y)\) its actual dressed version. Put

$$
k=e+T_x,\qquad \Lambda=(k+1)^{1/2},
\qquad
Q_d(z)=1-U_d(z-T_y)U^*,
\qquad X^\sharp(z)=X(\bar z)^*.
\tag{6}
$$

The original cut penalty column is \(I=\chi_0U\), not \(U\) itself. The overlap theorem retains the fixed collar \((1-\chi_0)U\) and the actual recut corrections when passing between these columns. No identity \(I=U\) is used here.

Define the fixed extraction row and the low-current dressed column by

$$
T=\Lambda U^*,\qquad
\mathcal B(z)=\mathcal C\,U_d(z-T_y)\Lambda^{-1}.
\tag{7}
$$

Then the exact, derivative-free identity is

$$
\boxed{
\mathcal C Q_d(z)=\mathcal C-\mathcal B(z)T.
}
\tag{8}
$$

The actual extraction estimate is

$$
\|Tu\|\le C\bigl(\|u\|+\|qu\|\bigr),
\qquad
\|T(h+1)^{-1/2}\|\le C.
\tag{9}
$$

The second assertion follows from \(h\ge H=q^2\) as forms. It is not a claim that \(Q_d\), or the undamped dressing, is bounded on the whole physical \(L^2\) space. The row \(T\) acts only on child coordinates and commutes with \(r\).

## Outer-weighted low dressing

The actual overlap theorem proves, with the fixed cap and its original order,

$$
\begin{aligned}
\|r^{-1}F_\delta U_d(z-T_y)\Lambda^{-1}\kappa(T_y)r\|
&\le C\sqrt\delta,\\
\|r^{-1}qF_\delta U_d(z-T_y)\Lambda^{-1}\kappa(T_y)r\|
&\le C\delta.
\end{aligned}
\tag{10}
$$

These estimates include the true spectator dependence of the fast inverse. Their proof differentiates the gapped fast inverse on a fixed parameter neighborhood and applies Fourier kernel estimates to the compact momentum cap. It does not differentiate \(G(z)\). The second estimate uses a wider low-child factor before the dressing, so the two factors of \(\sqrt\delta\) are justified in their actual order.

For
\(a=[q,\chi_{R,\epsilon}]\) and
\(b_j=[p_{y,j},\chi_{R,\epsilon}]\),
the actual coefficients obey

$$
\|ar\|\le C\epsilon^{-1},
\qquad
\|b_jr\|\le C.
\tag{11}
$$

The outer weight commutes with every child spectral factor. Smooth compact kinetic caps and their first moment kernels have uniformly bounded conjugates by \(r\). Consequently the same exact charge expansion as in the current theorem gives

$$
\boxed{
\|\mathcal C r\|\le Cj_\delta,
\qquad
j_\delta=1+\frac{\sqrt\delta}{\epsilon}.
}
\tag{12}
$$

For clarity, the two child terms in \(\mathcal B(z)r\) are

$$
\begin{aligned}
&(qE_\delta)(ar)
\bigl(r^{-1}E_\delta U_d(z-T_y)\Lambda^{-1}r\bigr),\\
&E_\delta(ar)
\bigl(r^{-1}qE_\delta U_d(z-T_y)\Lambda^{-1}r\bigr).
\end{aligned}
\tag{13}
$$

The first has size \(C\delta/\epsilon\) by the first line of (10) and \(\|qE_\delta\|\le C\sqrt\delta\); the second has the same size by the second line. The two outer momentum terms have size \(C\sqrt\delta\): \(p_y\kappa(T_y)\) is bounded and their coefficient in (11) has no inverse aperture. Thus

$$
\boxed{
\|\mathcal B(z)r\|\le Ck_\delta,
\qquad k_\delta=\sqrt\delta+\delta/\epsilon.
}
\tag{14}
$$

The reflected column satisfies the corresponding estimate at \(\bar z\). Equations (10)--(14) retain the original scalar cut and every fixed collar contribution from the same actual dressing. A different unmatched inner section would require its own comparison before applying them.

## Complete regular extraction return

The universal free-center estimate gives, for every self-adjoint \(h\ge0\),

$$
\sup_{\operatorname{Im}z\ne0}
\|r^{-1}(h+T_y-z)^{-1}r^{-1}\|\le C.
\tag{15}
$$

The child spectral theorem also gives, for each fixed upper real energy \(B\),

$$
\boxed{
\sup_{\substack{\operatorname{Re}z\le B\\\operatorname{Im}z\ne0}}
\bigl\|r^{-1}(h+1)^{a/2}G(z)
(h+1)^{b/2}r^{-1}\bigr\|
\le C_B,\qquad a,b\in\{0,1\}.
}
\tag{16}
$$

Indeed, at child energy \(t\), the scalar multiplier in this estimate is \((t+1)^{(a+b)/2}\). For \(t\) in a fixed bounded interval, (15) controls it. For \(t>2(B_++1)\), the outer operator has real spectral distance at least \(t-B\), so its ordinary resolvent norm is at most \(1/(t-B)\). This controls even the largest factor \(t+1\). The argument retains the full direct integral over all child energies and all multiplicities.

Combining (9) and (16) proves the four endpoint estimates

$$
\boxed{
\begin{gathered}
\|r^{-1}G(z)r^{-1}\|
+\|r^{-1}T G(z)r^{-1}\|
+\|r^{-1}G(z)T^*r^{-1}\|\\
+\|r^{-1}T G(z)T^*r^{-1}\|
\le C_B.
\end{gathered}
}
\tag{17}
$$

The source and target spaces differ for entries containing \(T\); each norm is between its actual physical or opening Hilbert spaces. In particular (17) includes the full \(h\)-ground branch and every positive \(h\)-point branch. The persistent finite child border inside \(C_3\) has not been made into a finite parent coordinate.

## Small reflected quadratic form

Use (8) on both reflected endpoints. Exact expansion gives

$$
\begin{aligned}
&
\mathcal C Q_d(z)G(z)Q_d^\sharp(z)\mathcal C^*\\
&\quad
=\mathcal C G(z)\mathcal C^*
-\mathcal B(z)T G(z)\mathcal C^*
-\mathcal C G(z)T^*\mathcal B^\sharp(z)
+\mathcal B(z)T G(z)T^*\mathcal B^\sharp(z).
\end{aligned}
\tag{18}
$$

The first term is (5). The next two use the corresponding mixed entries in (17), together with (12) and (14). The last uses the last entry in (17). This yields the precise bounded-form result

$$
\boxed{
\|\mathcal C Q_d(z)G(z)Q_d^\sharp(z)\mathcal C^*\|
\le C_B\bigl(\nu^2+j_\delta k_\delta+k_\delta^2\bigr).
}
\tag{19}
$$

The proof does not use a Cauchy--Schwarz inequality for a complex resolvent. It estimates each mixed entry in its displayed order. The reflected adjoint at \(\bar z\), rather than a same-parameter ordinary adjoint, is used for the dressed column.

The scale choice is now explicit. If

$$
0<\delta\le\epsilon^4,\qquad
0<\epsilon\le\epsilon_0\le1,\qquad
L=\epsilon R,\qquad L\sqrt\delta\ge1,
\tag{20}
$$

then \(j_\delta\le C\), \(k_\delta\le C\epsilon^2\), and
\(\nu^2\le C(\epsilon^2+L^{-2})\).
Therefore

$$
\boxed{
\|\mathcal C Q_d(z)G(z)Q_d^\sharp(z)\mathcal C^*\|
\le C_B\bigl(\epsilon^2+L^{-2}\bigr).
}
\tag{21}
$$

Choose the cone aperture first, then a sufficiently small fixed child window, and finally the outer radius. The constants depend on the fixed physical chart, cap, source column, and admitted dressing; no uniformity in rank or in a moving chart is claimed.

## Point projection and source order

Let \(\Pi_M\) be the full actual \(H_3\) point projection in the complete low-rank band, and \(Q_M=1-\Pi_M\). The low factor satisfies \(F_\delta Q_M=F_\delta\). Hence

$$
\begin{aligned}
\mathcal C Q_d(z)Q_M
&=\mathcal C-\mathcal B(z)TQ_M,\\
\mathcal C Q_d(z)\Pi_M
&=-\mathcal B(z)T\Pi_M.
\end{aligned}
\tag{22}
$$

These are exact finite-point leakage identities at the actual source endpoint. The extraction estimate for \(TQ_M\) follows from \(Q_Mq=qQ_M\), so the proof of (19) also applies with \(Q_M\) retained on these endpoint sides. It does not require \(Q_M\) to reduce \(h\) or commute with \(G(z)\). The second line is an explicit small leakage column. Its finite child rank is not used as a substitute for outer decay.

The actual ground space of \(h\) is
\(N=\ker H\cap\ker C_3^*\).
Since \(N\subset\operatorname{Ran}\Pi_M\), its oblique leakage is the particular term
\(-\mathcal B(z)TN\).
The full free-center graph estimate (17) controls its product resolvent branch; it is not deleted by claiming \(Q_dN=N\). Such an equality can fail for a normalized plateau section unless its original cut and collar are retained.

For comparison, the penalty overlap theorem keeps the exact identities

$$
\begin{aligned}
[F_\delta,V]
&=(F_\delta C_3)C_3^*
-C_3(F_\delta C_3)^*,\\
[Q_M,V]
&=Q_MV\Pi_M-\Pi_MVQ_M.
\end{aligned}
\tag{23}
$$

The first is \(O(\sqrt\delta)\) in its unweighted norm, and the second has its actual finite child rows and columns. Neither identity is used to move a factor through \(G(z)\) while discarding the resulting resolvent terms. Equations (18) and (22) avoid that uncontrolled operation entirely.

## Critical weight and physical scope

The critical middle weights in (15)--(19) are the true outer weight \(r^{-1}\); the low regular term in (5) also uses the actual child weight \((\rho+L)^{-1}\). The final estimate is a small operator on the current's \(L^2\) endpoint coordinates, equivalently a small bounded quadratic form on those coordinates. It does not assert a gain of a positive power of the total radius.

If the actual physical synthesis places a bounded conic multiplier \(m\) outside the displayed spectral/current factors, with support \(\rho\le c r\), the same estimate holds after left multiplication by \(m\) and the reflected right multiplication by \(m^*\). On that actual support, the complete product radius \(\varrho=\langle X_3,y\rangle\) is comparable with \(r\); the outer critical weights and total critical weights are therefore equivalent there. No such support is assigned to \(F_\delta\), \(G(z)\), or \(Q_d(z)\) themselves, and no new multiplier is inserted into the middle of (18).

Thus one low-child quadratic block of the propagated regular current is absorbable with its actual penalty and oblique complement. The remaining global construction must retain the other child-energy blocks, the original cutoff companions, all cross Grams, and the actual source maps on the chosen total weighted space. This note does not identify those remaining maps or claim that the global SU(4) threshold inverse has been obtained.
