# SU(4) positive point current transport

Date: 2026-10-25. Batch: 106. Status: the full bounded-energy two-child point/point current has a regular selected response through all sums of point energies. Each mixed positive-point/continuous current has an exact shifted-energy reduction on the same extracted field, with a transport source in every fixed outer source weight. A normalized cut point column retains its noncommuting energy/Gram term and has an equally strong complete product defect. The remaining shifted continuous currents and the pure continuous two-child source are explicit. The unit [entry](../ENTRY.md), current status and next step 5 were read in full.

## Original physical equation

Keep the original physical field and both residuals:

\[
(H_4-z)u=F=Ar_a+I_{\rm phys}r_s,
\qquad
r_a=M_d^{-1}(\xi-j^\sharp f),
\qquad
r_s=\mathcal S_Af-jM_d^{-1}\xi.
\tag{1}
\]

On the literal \(22\) product put

\[
\begin{gathered}
h_i=H_2^{(i)}=D_i^2,\qquad
K=h_1+h_2+T_Y,\qquad T_Y=-\tfrac12\Delta_Y,
\quad Y\in\mathbb R^9,\quad m=\langle Y\rangle,\\
a=J_{22}^*\zeta_{22}u,\qquad
(K-z)a=S,\\
S=J_{22}^*\zeta_{22}F-\Delta_{22}a-\mathcal M_{22}^*g_{22}
+J_{22}^*[H_4,\zeta_{22}]u,\\
\|a\|_{\mathcal V^{\rm out}_{-1}}
+\|S\|_{\mathcal Y_0}\le CN.
\end{gathered}
\tag{2}
\]

The form is the full physical \((1,D_1,D_2,p_Y)\) graph. The original graded Clifford and gauge restrictions, complete finite center modules, cut Grams, proper/probe columns, source coisometries and independent old residuals remain. No projected coefficient below is independent forcing.

Use the actual auxiliary proper cuts
\[
\theta_i=\chi_i(|X_i|/(L_im^{\alpha_i})),
\qquad 0<\alpha_i<1,\quad L_i\ge1,
\qquad \Theta=\theta_1\theta_2,
\qquad \mathcal J=[K,\Theta].
\]
Each \(\chi_i\) is smooth, real, between zero and one, one near zero and zero beyond a fixed larger radius. The entire current, including mixed outer derivatives, has opposite signs in the two complete sources \(\Theta S+\mathcal Ja\) and \((1-\Theta)S-\mathcal Ja\).

Fix one spectral ceiling \(M>\sup I\) for the original positive parent-energy window. Define
\[
P_i=\mathbf1_{(0,M]}^{\rm pp}(h_i),\qquad
\mathscr E_i=\operatorname{Ran}P_i,\qquad
\Lambda_i=h_i|_{\mathscr E_i}.
\]
The accepted [positive eigenfunction decay](su2-positive-eigenfunction-decay.md), equations (1)–(4), makes \(\mathscr E_i\) finite-dimensional and Schwartz with every physical derivative. The whole finite eigenspace family is used, including all degeneracies and charge images. It is permitted that \(P_i=0\).

## Rapid point transport input

For every fixed \(q>0\), the literal proper cuts satisfy

\[
\boxed{
\begin{aligned}
\|(1-\theta_i)P_i\|
+\|D_i(1-\theta_i)P_i\|&\le C_qm^{-q},\\
\|[h_i,\theta_i]P_i\|&\le C_qm^{-q},\\
\|\partial_Y^j\theta_i P_i\|
+\|D_i(\partial_Y^j\theta_i P_i)\|
&\le C_qm^{-q-j},\qquad j=1,2.
\end{aligned}
}
\tag{3}
\]

The first line includes \((1-\theta_i)D_iP_i\) and the actual scalar charge commutator. Every derivative support lies at \(|X_i|\asymp m^{\alpha_i}\), and every derivative of a vector in \(\mathscr E_i\) is Schwartz. Since \(\alpha_i>0\), an arbitrarily large fixed child weight supplies any prescribed outer power. Constants may depend on \(q\), the fixed ceiling and the cut exponents.

The Hamiltonian source is reflected in its entire form:
\[
P_i[h_i,\theta_i]=-([h_i,\theta_i]P_i)^*.
\]
This avoids any ordinary child derivative of the unknown field. The outer current retains both its derivative and zeroth-order terms. These are physical-radius statements; the scalar scattering coordinate has not replaced \(X_i\).

## Same-field shifted product

For the first point factor define

\[
\begin{gathered}
K_1^P=\Lambda_1+h_2+T_Y,
\qquad v_1=P_1a,\qquad e_1=P_1(\theta_1-1)a,\\
U_1=P_1[K,\theta_1]a,
\qquad T_1=\theta_2U_1+[K_1^P,\theta_2]e_1.
\end{gathered}
\tag{4}
\]

The notation uses the natural embedding of \(\mathscr E_1\) into the first physical child. The reduced form retains \(D_1|_{\mathscr E_1}\), which is bounded but is not zero. Its finite positive energy matrix is part of \(K_1^P\). In particular,

\[
\boxed{
(K_1^P-z)v_1=P_1S,
\qquad
(K_1^P-z)e_1=P_1(\theta_1-1)S+U_1.
}
\tag{5}
\]

For an individual eigenspace \(P_{1,\lambda}\), the first equation is exactly
\[
(h_2+T_Y-(z-\lambda))P_{1,\lambda}a=P_{1,\lambda}S.
\]
The shifted parent interval may be positive, cross zero or be negative. It is not replaced by the original unshifted positive interval, and its field is not assigned a separate outgoing realization.

The bounds (3) give, for every fixed real \(s\),

\[
\boxed{
\begin{aligned}
\|e_1\|_{\mathcal V_s^{P1,\rm out}}&\le C_sN,\\
\|U_1\|_{L_s^2({\rm out})}&\le C_sN,\\
\|T_1\|_{\mathcal Y_s^{P1,\rm out}}&\le C_sN,\\
\|P_1(\theta_1-1)S\|_{\mathcal Y_s^{P1,\rm out}}&\le C_sN.
\end{aligned}
}
\tag{6}
\]

For \(e_1\), reflect the first-child tails onto the critical input. Its second-child charge commutes with that tail map. Its outer derivative keeps \(P_1\partial_Y\theta_1\,a\), and its first-child charge is bounded on the finite module. For \(U_1\), the reflected child Hamiltonian term uses the second line of (3); the actual outer current pairs \(P_1\nabla_Y\theta_1\) with \(\nabla_Ya\) and \(P_1\Delta_Y\theta_1\) with \(a\).

For \(T_1\), the current of \(\theta_2\) costs only the fixed power \(m^{-\alpha_2}\) in the second child and \(m^{-1}\) in the outer variable. The arbitrary gain already proved for \(e_1\) pays both, with their complete product-rule companions.

For the last line of (6), represent the actual weight-zero \(S\) by its full charge-dual coefficients. Move its first-child charge using
\[
P_1(\theta_1-1)D_1f
=D_1P_1(\theta_1-1)f-P_1[D_1,\theta_1]f.
\]
Both coefficient maps have every outer decay power by (3), with \(D_1P_1\) bounded. The second-child charge commutes, and the outer product rule adds the same rapidly decaying derivative of \(\theta_1\). Thus this estimate does not presume that \(S\) is a Hilbert source or change any term of its original definition.

## Complete mixed current identity

The actual projected interior field obeys
\[
P_1\Theta a=\theta_2v_1+\theta_2e_1.
\]
Apply \(K_1^P-z\), retain (5), and cancel the identical complete \(S\) terms. This yields

\[
\boxed{
P_1\mathcal Ja=[K_1^P,\theta_2]v_1+T_1.
}
\tag{7}
\]

Every mixed outer derivative is included in \([K_1^P,\theta_2]e_1\): differentiating \(e_1\) differentiates \(\theta_1\) as well as the original field. Equation (7) is not the reflection of the whole current against a localized first-child eigenfunction. The genuine second-child current remains in its first term.

The symmetric construction gives \(K_2^P=h_1+\Lambda_2+T_Y\), \(v_2=P_2a\), and \(T_2\), with
\[
P_2\mathcal Ja=[K_2^P,\theta_1]v_2+T_2,
\qquad T_2\in\mathcal Y_s^{P2,\rm out}
\quad\text{for every fixed }s.
\]
In both directions this is the original same field and the full finite point module. Cross-energy source entries and degeneracies have not been averaged away.

## Full point-point current

Project the entire current onto \(P_1P_2\). Its child-one term is reflected onto \([h_1,\theta_1]P_1\), while the other cut point factor is bounded. The child-two term is symmetric. In the outer current, each derivative has a rapidly decaying point tail on the child factor which it differentiates. The mixed second derivative carries both tails. Therefore

\[
\boxed{
\|P_1P_2\mathcal Ja\|_{L_s^2({\rm out})}\le C_sN
\quad\text{for every fixed real }s.
}
\tag{8}
\]

The reducing range carries the exact finite matrix product \(\Lambda_1+\Lambda_2+T_9\). Choose any \(s>2-t\), \(1/2<t<1\), and use the established [unrestricted-child selected source theorem](su4-ground-unrestricted-child-return.md), equation (4). It gives

\[
\boxed{
(K-z)^{-1}_\pm P_1P_2\mathcal J:
\mathcal V_{-1}^{\rm out}\to\mathcal V_{-t}^{\rm out}
\quad\text{bounded and operator-norm continuous}.
}
\tag{9}
\]

All thresholds \(E=\lambda_1+\lambda_2\) are included. At such a threshold the outer kinetic energy is zero; the strong source weight in (8), not a positive outer-energy assumption, supplies the selected domain. The finite module may contain several different sums and coherent source vectors throughout.

## Bounded complementary source decomposition

Let
\[
L_i=\mathbf1_{[0,M]}(h_i),\qquad
E_i=L_i(1-G_i-P_i)
\]
be the fixed bounded-energy continuous projection. Keep the same constant annular complements \(C_{i,R}\) after the actual source. Since the low cap vanishes on every positive point in \(P_i\),

\[
\boxed{
C_{i,R}L_i=P_i+C_{i,R}E_i.
}
\tag{10}
\]

The remaining bounded-energy \(CC\) source is consequently exactly

\[
\begin{aligned}
\sum_RC_{1,R}L_1C_{2,R}L_2\pi_R\mathcal Ja
={}&P_1P_2\mathcal Ja\\
&+\sum_RP_1C_{2,R}E_2\pi_R\mathcal Ja\\
&+\sum_RC_{1,R}E_1P_2\pi_R\mathcal Ja\\
&+\sum_RC_{1,R}E_1C_{2,R}E_2\pi_R\mathcal Ja.
\end{aligned}
\tag{11}
\]

The first term has (9). The second, using (7) without moving a cut through a spectral factor, is

\[
\boxed{
\begin{aligned}
&\sum_RP_1C_{2,R}E_2\pi_R\mathcal Ja\\
&\quad=\sum_RC_{2,R}E_2\pi_R[K_1^P,\theta_2]v_1
+\sum_RC_{2,R}E_2\pi_RT_1.
\end{aligned}
}
\tag{12}
\]

The constant annular spectral factors preserve every outer form-dual weight: they commute with the two child charges and the outer weight, and their coefficient representation retains the outer annulus. Thus the second sum in (12) belongs to every fixed \(\mathcal Y_s^{P1,\rm out}\). Applying the complete product inverse with child \(\Lambda_1+h_2\) gives a regular norm-continuous selected response for that whole transport source. The symmetric third term of (11) has the same property.

The first sum in (12) is the actual shifted continuous current on \(v_1\). Its raw bound remains \(\mathcal Y_{\alpha_2-1}^{P1,\rm out}\); the arbitrary positive source statement applies to \(T_1\), not to this current. Equation (12) therefore removes the unquantified mixed point transport from the full \(CC\) source while retaining the precise lower product and its remaining continuous source. The last line of (11) is genuinely continuous in both bounded-energy children. Neither source is declared regular here.

## Cut point Gram and energy matrix

Choose one fixed orthonormal full point frame \(\Phi_i:\mathscr E_i\to\mathcal H_i\), so \(\Phi_i\Phi_i^*=P_i\), \(h_i\Phi_i=\Phi_i\Lambda_i\). The actual auxiliary cut Gram is
\[
\Gamma_i(Y)=\Phi_i^*\theta_i^2\Phi_i.
\]
The physical Schwartz tails imply, for every prescribed \(q>0\),

\[
\boxed{
\|\Gamma_i-I\|\le C_qm^{-q},
\qquad
\|\partial_Y^j\Gamma_i\|\le C_qm^{-q-j},
\quad j=1,2.
}
\tag{13}
\]

These are full finite-matrix estimates. They retain off-diagonal entries between different eigenvalues and all degenerate coherent components. Although the first matrix is positive and tends to the identity, it need not commute with \(\Lambda_i\).

On a sufficiently large fixed outer exterior, the exact inverse square root \(N_{i,\rm ext}=\Gamma_i^{-1/2}\) exists. Choose one fixed smooth outer cutoff \(\eta\), supported where this inverse is defined and equal to one farther out, and set globally
\[
N_i=I+\eta(N_{i,\rm ext}-I),\qquad W_i=\theta_i\Phi_iN_i.
\]
Thus \(W_i^*W_i=I\) on the outer plateau, while the fixed inner core keeps the original column \(\theta_i\Phi_i\) and its actual Gram. The transition retains \(N_i\Gamma_iN_i\) exactly. No inverse of the core Gram is used. Bounded functional calculus around the identity, together with the bounded outer support of derivatives of \(\eta\), gives the same arbitrary outer powers for \(N_i-I\) and its first two derivatives. Keep those exact matrices. Their physical energy intertwiner is

\[
\boxed{
h_iW_i-W_i\Lambda_i
=[h_i,\theta_i]\Phi_iN_i
+\theta_i\Phi_i[\Lambda_i,N_i].
}
\tag{14}
\]

The second term is essential to the identity. Its norm decays with every prescribed outer power, but it is not set to zero. For a physical child charge with finite matrix \(S_i=\Phi_i^*D_i\Phi_i\), the analogous exact formula is
\[
D_iW_i-W_iS_i
=[D_i,\theta_i]\Phi_iN_i
+\theta_i\Phi_i[S_i,N_i].
\]
The full point range is charge invariant, so \(S_i^2=\Lambda_i\). This formula retains the Clifford and charge part of the cut normalization, as well as its energy part.

## Complete normalized point column

For the first point factor and arbitrary second child, let
\[
\mathcal K_1=\Lambda_1+h_2+T_Y.
\]
The normalized column obeys the exact product identity

\[
\boxed{
KW_1-W_1\mathcal K_1
=\mathcal E_1
:=(h_1W_1-W_1\Lambda_1)
-\nabla_YW_1\cdot\nabla_Y
-\tfrac12\Delta_YW_1.
}
\tag{15}
\]

The energy commutator in (14), both outer derivative terms, and all derivatives of \(N_1\) remain in \(\mathcal E_1\). Its coefficient bounds give

\[
\boxed{
\mathcal E_1:
\mathcal V_{-1}^{\mathcal K_1,\rm out}
\longrightarrow L_s^2({\rm out})
\quad\text{for every fixed real }s.
}
\tag{16}
\]

Only the critical Hilbert and outer derivative components of the input are needed. No derivative of the arbitrary second child occurs in (15). The output of \([h_1,\theta_1]\Phi_1\) is the complete physical first child, so its continuum and high-energy parts have not been projected away. The unrestricted-child inverse for the full \(K\), applied to (16) at \(s>2-t\), gives a regular norm-continuous selected response to this complete defect.

The normalization is asserted only on the outer plateau where \(\Gamma_1\) is close to the identity. The joining cutoff has already been included in \(N_1\). Its exact derivative terms have bounded outer support and fixed Schwartz first-child profiles, and hence satisfy (16) as well. The fixed core and transition keep their displayed actual Grams.

For the actual coefficient \(f_1=\Phi_1^*a\),
\[
(\mathcal K_1-z)f_1=\Phi_1^*S.
\]
Equations (15)–(16) imply the complete nonreal source relation
\[
(K-z)W_1f_1=W_1\Phi_1^*S+\mathcal E_1f_1.
\]
Its second term has the proved strong source placement. The first is the original same-field principal source and is not assigned an arbitrary weight-zero selected inverse. Similarly, the actual interior coefficient \(\theta_2f_1\) retains its entire source
\[
\theta_2\Phi_1^*S+[\mathcal K_1,\theta_2]f_1.
\]
No independent lower-rank forcing or boundary condition is substituted for it.

The physical field passage itself has an arbitrarily weighted error:

\[
\boxed{
P_1\Theta a-W_1\theta_2f_1
\in\mathcal V_s^{\rm out}
\quad\text{for every fixed real }s,
\qquad \|\cdot\|\le C_sN.
}
\tag{17}
\]

Indeed its difference is the sum of
\(\theta_2(P_1\theta_1-\theta_1P_1)a\)
and the exact normalization term
\(\theta_1\Phi_1(I-N_1)\theta_2f_1\).
The first keeps both reflected and direct Schwartz tails, and the second uses (13). All physical child charges and outer derivatives are included. This is a controlled physical difference; neither the cut nor its Gram was commuted exactly with the point projection or energy matrix.

## Paired equation and remaining interface

Apply (7), (11) and (12) to both \(\mathcal Ja\) and \(-\mathcal Ja\), using the same outer partition and the same fixed and moving spectral factors. Every point-point source, every shifted reduced current and every transport source then has its exact opposite companion. They cancel before propagation when the two complete equations are added. The full \(\Theta S\) and \((1-\Theta)S\), the original global residuals and all original channel metrics remain.

The new selected domains belong to the point-point current (8), the transport sources (6), and the complete normalized-column defect (16). Strong critical-input convergence, and complete \(S\) convergence where (5) is used, gives strong positive-source and regular selected convergence. Weak input convergence gives weak selected convergence via the reflected bounded maps. Arbitrary outer decay does not by itself assert compactness in the full form graph or upgrade weak convergence to strong convergence.

After the accepted fixed high-energy removal, the full bounded \(CC\) source now has an explicit decomposition into a controlled point-point term, controlled mixed-point transports, the actual shifted bounded-continuous currents on \(P_i a\), and the pure bounded-continuous two-child current in the last line of (11). The ground-derived continuous currents on \(G_i a\) from batch 104 remain as well. This identifies the remaining physical products and source slots without a false reflection of the whole \(CC\) current against one point factor.

The \(31\) row still uses \(H_3+T_9\) and its complete source from (1), with every original physical Jacobi, density and Clifford transport in place. The present point-frame calculation does not give an SU(3) threshold trace or an unrestricted continuous-field comparison across that row. The remaining continuous collision currents and the global stronger-weight extraction are not closed by this note.
