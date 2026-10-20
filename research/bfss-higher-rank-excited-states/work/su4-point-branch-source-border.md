# SU(4) point branch source border

Date: 2026-10-20. Batch: 070. Status: an exact point-channel border for the one fixed whole-band child reference, total-weight bounds for its point-product resolvent, and one inner spatial moment for the original point-source extraction. No positive spatial moment of a modified-child eigenvector is assumed. The complete point source remains in the principal system. A two-moment source estimate and the full interface inverse are not proved. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Fixed reference

Keep exactly the reference of [inherited threshold reference](su4-inherited-threshold-reference.md), equations (1)–(4), and its source coordinates from [inherited threshold return](su4-inherited-threshold-return.md), equation (2):

$$
\begin{aligned}
\pi_2^+&=\mathbf1_{(0,M]}(H_2)P_{\rm pp}(H_2),
&V_2&=\gamma\pi_2^+,
&\gamma&>M,\\
V_3&=\sum_aL_a^*V_2L_a+t_3W_3,
&h_3&=H_3+V_3,
&V_3&=C_3C_3^*.
\end{aligned}
\tag{1}
$$

Here
\[
C_3=\left(
\left(L_a^*(\sqrt\gamma\,\iota_2\otimes1_x)\right)_a,\ B_3
\right),
\qquad B_3B_3^*=t_3W_3.
\]
All original scalar cuts, frame copies, full positive-band multiplicities, and the finite child probe remain present. The spectator identity on every column is understood below. The reference and its probe are not changed when the child spectral parameter changes.

Let \(P_j\) be the selected actual positive eigenspaces of this \(h_3\), with \(0<e_j\le M\), and choose isometries \(J_j:\mathbb C^{d_j}\to\operatorname{Ran}P_j\). The selected family is finite. Put
\[
P=\sum_jP_j=JJ^*,\qquad Q=1-P,\qquad
k_{\rm p}=\operatorname{diag}(e_j)+T_y.
\]
The original parent energy interval \(\mathcal I\) is fixed inside the atom-free neighborhood of its target \(\tau\). For each accessible selected point branch retain the clearance
\[
E-e_j\ge\delta>0,\qquad E\in\mathcal I,
\tag{2}
\]
from [inherited threshold reference](su4-inherited-threshold-reference.md), equation (5). A point branch above the interval is a separate closed branch.

Positivity alone gives the unweighted graph information

$$
\|Q_3J_jv\|^2+\|C_3^*J_jv\|^2=e_j\|v\|^2.
\tag{3}
$$

Also \(D(h_3)=D(H_3)\), since \(V_3\) is bounded. Thus \(J_jv\in D(H_3)\) and
\[
H_3J_jv=(e_j-V_3)J_jv.
\]
These assertions concern the modified-child atoms themselves. No decay statement for an \(H_3\)-atom is substituted for them.

## Physical point product

Use
\[
\rho=\langle X_3,y\rangle,\qquad r=\langle y\rangle,
\qquad
\mathcal D_a=\{u:\rho^au\in\mathcal V_{H_3+T_y}\},
\qquad
\mathcal Y_a=(\mathcal D_{-a})^*.
\]
For \(b\ge0\), the charge product rule and \(\rho^{-b}\le r^{-b}\) give

$$
J_j\otimes1:H^1_{-b}(y;\mathbb C^{d_j})
\longrightarrow\mathcal D_{-b}.
\tag{4}
$$

Only (3) enters this estimate. Derivatives of the negative total weight are bounded by the same outer weight. By adjunction, for \(a\ge0\),

$$
J_j^*:\mathcal Y_a\longrightarrow H^{-1}_a(y;\mathbb C^{d_j}).
\tag{5}
$$

At the positive outer energies in (2), the ordinary free weighted form resolvent gives, for \(a,b>1/2\),
\[
R_j(z):=(e_j+T_y-z)^{-1}:
H^{-1}_a(y)\longrightarrow H^1_{-b}(y),
\]
uniformly and norm continuously up to either selected boundary. A compact kinetic cap containing the on-shell sphere can be retained; its complement has a uniformly elliptic inverse. Consequently

$$
\boxed{
J_jR_j(z)J_j^*:\mathcal Y_a\longrightarrow\mathcal D_{-b},
\qquad a,b>\tfrac12.
}
\tag{6}
$$

The same argument with the first free energy derivative gives
\[
J_jR_j(z)^2J_j^*:\mathcal Y_a\longrightarrow\mathcal D_{-b},
\qquad a,b>\tfrac32.
\tag{7}
\]
Neither statement requires positive child-radius moments of \(J_j\). The weights in (6) are total physical weights, while the free estimate is used only after the exact finite child extraction (5).

## Original source moment

There is nevertheless a useful spatial moment for the extracted source \(C_3^*J_j\), even without a spatial moment for \(J_j\) itself.

For one original proper extraction \(L_a\), write
\[
S_a^2=K_a=H_2+T_x,\qquad
\mathcal F_a=S_aL_a-L_aQ_3,\qquad
\mathcal G_a=V_2L_a-L_aV_3.
\]
The actual [penalty reference](positive-threshold-penalty-reference.md), equations (15)–(17), supplies

$$
\|r_x\mathcal F_av\|\le C\|v\|_{D(Q_3)}
\tag{8}
$$

and the exact charge-square identity

$$
(K_a+V_2-z)L_a-L_a(h_3-z)
=S_a\mathcal F_a+\mathcal F_aQ_3+\mathcal G_a.
\tag{9}
$$

The finite-band extension of that construction is the one already used in (1). The original actual penalty comparison, equation (7) of that reference and its use in equation (17), controls \(\mathcal G_a\) with the needed exterior weight after the physical graph factors in (9). Its additional \(-L_at_3W_3=-L_aB_3B_3^*\) term stays in the forcing and has every required fixed weight because the prescribed probe columns do. All scalar angular currents and compact inner-collar terms remain in \(\mathcal F_a\); equation (8) is the inhomogeneous estimate and includes them.

Set \(\psi=J_jv\). Both \(\psi\) and \(Q_3\psi\) belong to \(D(Q_3)\), by (3) and \(D(h_3)=D(H_3)\). Therefore
\[
\mathcal F_a\psi,\ \mathcal F_aQ_3\psi\in L^2_1.
\]
Projecting (9) to the entire \(\pi_2^+\) band gives

$$
\begin{aligned}
D_{aj}\,\pi_2^+L_a\psi
&=\pi_2^+S_a\mathcal F_a\psi
+\pi_2^+\mathcal F_aQ_3\psi
+\pi_2^+\mathcal G_a\psi,\\
D_{aj}
&=H_2|_{\operatorname{Ran}\pi_2^+}+T_x+\gamma-e_j
\ge\gamma-M>0.
\end{aligned}
\tag{10}
$$

The complete band satisfies \([\pi_2^+,S_a]=0\). Weighted massive calculus makes \(D_{aj}^{-1}S_a\) a bounded map from \(L^2_1\) to the opening \(H^1_1\), and \(D_{aj}^{-1}\) has the stronger order-two gain. This applies the massive inverse to \(S_a\mathcal F_a\psi\); it never differentiates \(\mathcal F_a\psi\). The scalar cutoff companions are already in (9), so no interface term is removed in using the whole opening-coordinate inverse. The unweighted extracted vector is the unique unweighted solution of (10).

It follows that

$$
\boxed{
\pi_2^+L_aJ_j:\mathbb C^{d_j}\longrightarrow H^1_1(x),
\qquad
C_3^*J_j\text{ has one inner source moment}.
}
\tag{11}
$$

The \(B_3^*J_j\) component is a finite matrix. Equation (11) is a statement about the original cut source row, including its original frame partition. It needs neither a normalized physical Gram nor an identification with a single-leaf local reference.

Let \(X_s\) be the full source Hilbert space with total weight \(\langle x,y\rangle^s\) on the proper-source coordinates and weight \(r^s\) on the probe coordinate. Put \(C_P=J^*C_3\). The inequality
\[
r^{-1}\langle x,y\rangle\le\langle x\rangle
\]
and (11), followed by duality and interpolation, give

$$
\boxed{
C_P:X_s\longrightarrow L^2_s(y),\qquad
C_P^*:L^2_s(y)\longrightarrow X_s,
\qquad |s|\le1.
}
\tag{12}
$$

Their unweighted norm also satisfies \(C_PC_P^*\le\operatorname{diag}(e_j)\). These finite child rows are tensored with the complete outer identity. They are not compact parent operators.

In particular the critical coordinate weight is included:
\[
C_P:X_{-1}\longrightarrow L^2_{-1}(y),
\qquad
C_P^*:L^2_{-1}(y)\longrightarrow X_{-1}.
\tag{12a}
\]

## Actual interface output

Retain the literal quantities from [reflected current subtraction](su4-reflected-current-subtraction.md):
\[
\Gamma=A^*D-qC_3^*,\qquad Q_d=1-U_dU^*,
\]
with the actual supported outer dressing, the admitted padded whole-band inner complement, and all cutoff companions.

Their established outer-weight form maps, the point injection (3), and the weighted physical source extraction give, for \(b\ge0\),

$$
\boxed{
\Gamma Q_dJ_j:
H^1_{-b}(y)\longrightarrow X_{-b}.
}
\tag{13}
$$

For \(A^*DQ_dJ_j\), the physical output cutoff of \(D\) makes the outer and physical weights comparable. For \(-qC_3^*Q_dJ_j\), retain the outer weight through the child extraction and use \(\langle x,y\rangle^{-b}\le r^{-b}\). The product fast inverse in \(U_d\) preserves fixed outer weights by scalar conjugation of its gapped form, with \(T_y\) retained. No positive atom moment enters.

Thus the actual point-interface product has the usable estimate

$$
\Gamma Q_dJ_jR_j(z)J_j^*:
\mathcal Y_a\longrightarrow X_{-b},
\qquad a,b>\tfrac12.
\tag{14}
$$

This is a boundedness statement. It retains the literal frame principal term in \(\Gamma\), and it does not identify the local \(D\) with a global Feshbach reconstruction.

An actual atom graph moment \(\rho_3^mJ_j\in\mathcal V_3\), if separately proved, can be spent on a neck cutoff supported where \(\rho_3\gtrsim r\). With a neck extraction of order \(a_0\), positively weighted free forcing of order \(s>1/2\), and target coordinate weight \(b_0\), the resulting tail is bounded by a constant times
\[
R^{\,b_0+s-a_0-m}.
\]
The cutoff stays on the specified source output. This conditional neck observation supplies no child moment and no outer decay on a deep plateau.

## Complete point source

For an actual source \(E_{\rm reg}\), set
\[
\ell_j(z)=J_j^*E_{\rm reg}(z),\qquad
B_j(z)=\Gamma Q_dJ_j.
\]
The exact point contribution is \(B_jR_j\ell_j\). Introduce a principal free unknown \(t_j\) by

$$
\boxed{
(e_j+T_y-z)t_j=\ell_j(z)\eta,\qquad
\text{interface output}=B_j(z)t_j.
}
\tag{15}
$$

Where an actual same-reference decomposition
\[
E_{\rm reg}(f,c)=B_3c-\sqrt\gamma F_{3,y}f
\]
has been established, both terms belong to \(\ell_j\). The matrix \(J_j^*B_3\) provides no outer decay. The \(5/2\) decay of an inner \(F_3\), by itself, also provides no outer decay on a general deep input. Only an actual comparable source cutoff, in its original slot before propagation, can convert that inner estimate into a total one.

Consequently (6) or (14) is applicable to \(\ell_j\eta\) only after its positive outer source weight has been proved. A generic negatively weighted source coordinate does not have that property. Equation (15) retains its full principal channel instead of applying a boundary resolvent outside its domain. The positive gap (2) does not change this domain requirement.

## Exact child point border

There is a symmetric exact border using the full \(C_3\), without choosing a local opening normal form. Set
\[
C_Q=QC_3,\qquad
G_Q(z)=Q(h_3+T_y-z)^{-1}Q,\qquad
M_Q(z)=1-C_Q^*G_Q(z)C_Q.
\]
For the physical equation
\[
(H_3+T_y-z)u=f,
\]
put \(\xi=C_3^*u\), \(t=J^*u\), \(f_Q=Qf\), and \(f_P=J^*f\). The exact system is

$$
\boxed{
\begin{pmatrix}
M_Q(z)&-C_P^*\\
-C_P&k_{\rm p}-z
\end{pmatrix}
\binom{\xi}{t}
=
\binom{C_Q^*G_Q(z)f_Q}{f_P},
\qquad
u=Jt+G_Q(z)(f_Q+C_Q\xi).
}
\tag{16}
$$

Indeed \(h_3=H_3+C_3C_3^*\), so the \(Q\) equation gives the reconstruction and the \(P\) equation gives the second row; applying \(C_3^*\) gives the first row. For nonreal \(z\), eliminating \(t\) recovers exactly

$$
1-C_3^*(h_3+T_y-z)^{-1}C_3
=M_Q(z)-C_P^*(k_{\rm p}-z)^{-1}C_P.
\tag{17}
$$

All selected point branches and their cross-source couplings therefore remain explicit principal coordinates. The probe \(B_3\) is included in both \(C_P\) and \(C_Q\). These formulas do not assert a selected inverse on negative-weight coordinates before the coupled system has been solved.

## Two-moment boundary

Equation (11) closes one inner source moment using the actual original extraction identity. It does not prove two moments.

The [whole fine leaf extension](su4-whole-fine-leaf-extension.md) retains its energy placements and its weaker unfiltered estimate. The single-energy reference in [complete child Schur lift](su4-complete-child-schur-lift.md), equations (1)–(5), does not identify itself with this fixed whole-band reference. Those statements do not, by themselves, certify a massive-normalized coherent full-band identity with an unrestricted \(5/2\)-gain source at every admitted modified-child atom energy. No two-moment conclusion is made here.

The completed finite result is (6), the original one-moment source extraction (11)–(12), the actual point-output estimate (13)–(14), and the complete principal border (16). The full interface inverse and any stronger source moment remain separate.
