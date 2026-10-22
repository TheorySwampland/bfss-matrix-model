# SU(4) complete source optical border

Date: 2026-10-22. Batch: 077. Status: the unchanged whole-band child reference admits a complete point-preserving source border with an exact reflected energy identity. The true ground-center coordinate decouples before any boundary inverse is applied. For the original complete source columns, a total-radius cutoff mismatch is \(O(R^{2s-2})\) on weight \(-s\), \(0<s<1\); hence the full persistent source has a real cutoff energy pairing in this range. This supplies a source-flux cancellation, not positivity of the full selected outgoing flux or a global interface inverse. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Fixed complete system

Retain exactly
\[
H=H_3,\qquad C=C_3=(C_{\mathrm{proper}},B_3),\qquad
h=H+CC^*,\qquad K=h+T_y,\qquad H_0=H+T_y.
\]
Every source row, whole-band multiplicity, physical cut and frame remains in \(C\). Every child operator carries its full \(y\)-spectator identity. In particular the \(B_3\) source is \(\mathbb C^{m_3}\otimes L^2_y\).

Let \(J_+\) contain the complete selected positive eigenspaces of the actual \(h\), as in [point branch source border](su4-point-branch-source-border.md). Also let \(J_0\) isometrically include \(N=\ker h\). Put
\[
J=(J_0,J_+),\qquad P=JJ^*,\qquad Q=1-P,
\]
and
\[
k=\operatorname{diag}(0,e_1,\ldots,e_\nu)+T_y,\qquad
C_P=J^*C,\qquad C_Q=QC,\qquad
G_Q(z)=Q(K-z)^{-1}Q.
\]
All removed positive eigenspaces are retained in \(J_+\). An unremoved spectral component stays in \(Q\); the notation does not assert that an incomplete point removal has produced a continuous projection.

The complete bordered pencil is

$$
\boxed{
\mathbb B(z)=
\begin{pmatrix}
1-C_Q^*G_Q(z)C_Q&-C_P^*\\
-C_P&k-z
\end{pmatrix}.
}
\tag{1}
$$

For \(H_0u-zu=f\), the exact coordinates are \(\xi=C^*u\), \(t=J^*u\), and

$$
\boxed{
\mathbb B(z)\binom{\xi}{t}
=
\binom{C_Q^*G_Q(z)Qf}{J^*f},
\qquad
u=G_Q(z)Qf+\mathscr R(z)\binom{\xi}{t},
\quad
\mathscr R(z)=\bigl(G_Q(z)C_Q,\ J\bigr).
}
\tag{2}
$$

This is the full point border of the cited note, with the actual ground coordinate displayed. No free point branch has been inverted. All proper–probe and distinct-frame cross entries remain in \(C_Q^*G_QC_Q\) and \(C_P\).

There is a useful exact physical intertwining identity:

$$
\boxed{
(H_0-z)\mathscr R(z)
=(C,\ J)\mathbb B(z).
}
\tag{3}
$$

Indeed, if \((a,b)=\mathbb B(z)(\xi,t)\) and \(u=\mathscr R(z)(\xi,t)\), then \(C^*u=\xi-a\). The \(Q\) and \(P\) equations therefore give \((H_0-z)u=Ca+Jb\). In particular a homogeneous source solution with zero physical reconstruction is zero: (3) together with \(C^*u=\xi\) and \(J^*u=t\) gives \(\xi=t=0\). This is an exact nonreal or admitted-domain statement, not a construction of the global physical SU(4) synthesis.

For nonreal \(z\), one can also write the complete inverse without introducing a separate modified-point resolvent:

$$
\mathbb B(z)^{-1}
=
\begin{pmatrix}
1+C^*(H_0-z)^{-1}C&C^*(H_0-z)^{-1}J\\
J^*(H_0-z)^{-1}C&J^*(H_0-z)^{-1}J
\end{pmatrix}.
\tag{4}
$$

Formula (4) fixes the nonreal algebra. It does not assert a new weighted bound for the entries involving \(J\), or use an unknown parent resolvent to prove such a bound.

## Original interface source weight

There is a concrete version of (1) for the actual completed coarse–fine interface. Keep the original commuting source multipliers \(c,s\), with \(c^2+s^2=1\), and the complete source columns
\[
K_{\mathrm{int}}=\binom{-C_3s}{C_fc},\qquad
J_{\mathrm{int}}=\binom{C_3c}{C_fs},\qquad
B=\operatorname{diag}(h_3+T_y,L_f+C_fC_f^*).
\]
Thus \(L_{\mathrm{int}}=B-J_{\mathrm{int}}J_{\mathrm{int}}^*\), exactly as in [complementary source return](su4-complementary-source-return.md), equation (3). Unused original source coordinates have \(C_f=0,s=0,c=1\); they are retained. For the selected complete positive fine leaf, put
\[
R_f(z)=(L_f+C_fC_f^*-z)^{-1}.
\]
Its complete massive fine graph remains in the following formulas. No multiplier is commuted through a resolvent or through \(C_P\).

The actual point-preserving interface return is

$$
\boxed{
\mathbb B_{\mathrm{int}}(z)=
\begin{pmatrix}
1-cC_Q^*G_Q(z)C_Qc-sC_f^*R_f(z)C_fs&-cC_P^*\\
-C_Pc&k-z
\end{pmatrix}.
}
\tag{4a}
$$

Its reconstruction is

$$
\mathscr R_{\mathrm{int}}(z)\binom gt
=
\binom{G_Q(z)C_Qcg+Jt}{R_f(z)C_fsg}.
\tag{4b}
$$

It obeys the counterpart of (3), with physical columns \((J_{\mathrm{int}},(J,0)^{\mathsf T})\), and the exact energy identity (5) with \(\mathscr R_{\mathrm{int}}\). The fine absorption norm in that identity is \(\|R_fC_fsg\|^2\); the coarse point norm is \(\|t\|^2\). This is an actual complete coupled source equation, including its source weight on both point couplings.

For the original global source completion, the same formula uses the one completed product source \(J_{\mathrm{at}}\), its whole product reference \(B_{\mathrm{at}}\), and the selected commuting product-point inclusion \(J_{\mathrm p}\): its upper block is
\[
1-J_{\mathrm{at}}^*Q(B_{\mathrm{at}}-z)^{-1}QJ_{\mathrm{at}},
\]
and its point couplings are \(-J_{\mathrm{at}}^*J_{\mathrm p}\) and their adjoints. Every other product component remains in \(Q\); in particular a full \(22\) spectator is not replaced by finitely many eigenvectors. This is the original completed product principal, before its separate physical synthesis comparison. Independent pairwise completions that reuse an original source row would change it and are not used.

## Reflected energy identity

The exact two-parameter resolvent identity gives

$$
\boxed{
\mathbb B(z)-\mathbb B(w)^*
=-(z-\bar w)\mathscr R(w)^*\mathscr R(z).
}
\tag{5}
$$

The cross terms between \(G_QC_Q\) and \(J\) vanish here because \(QJ=0\), not because the original source columns are orthogonal. Its source entry is the full matrix \(C_Q^*G_Q(w)^*G_Q(z)C_Q\).

With the inner product conjugate linear in the first slot, (5) implies

$$
\boxed{
-\operatorname{Im}\langle v,\mathbb B(z)v\rangle
=(\operatorname{Im}z)
\left(
\|G_Q(z)C_Q\xi\|^2+\|t\|^2
\right),
\qquad v=(\xi,t).
}
\tag{6}
$$

This is nonreal absorption coercivity on the genuine Hilbert/form domain. The retained point norm appears with the same sign as the complete \(Q\)-field. Replacing the second row by a free inverse on negative-weight forcing is neither needed nor authorized.

One self-adjoint realization that explains the sign is the descriptor pencil

$$
\mathbb A(z)=
\begin{pmatrix}
K-z&-C\\
-C^*&1
\end{pmatrix}.
\tag{7}
$$

Its source equation is exactly \(\xi=C^*u\), and its physical Schur complement is \(H_0-z\). Eliminating only the actual \(Q\)-physical block gives (1). The spectral parameter in (7) multiplies the physical Hilbert metric; the source coordinate itself carries no additional spectral mass. Thus the positive metric in (5) is the full physical reconstruction norm.

A selected boundary system must retain this complete relation, including the boundary selection of every point coordinate. A raw homogeneous equation (1) on a negatively weighted space is not a selection rule: free spherical solutions remain possible in its point rows. The accepted [positive probe Hölder closure](su4-positive-probe-holder-closure.md) supplies the stated low-continuous map for \(1/2<s<\beta<1\); it does not impose a radiation condition on an unrelated homogeneous point solution.

## True ground reduction

Positivity of the unchanged reference gives, for \(v\in\ker h\),
\[
0=\langle v,hv\rangle=\|H^{1/2}v\|^2+\|C^*v\|^2.
\]
Consequently

$$
\boxed{
HJ_0=0,\qquad C^*J_0=0,\qquad
(T_y-z)t_0=J_0^*f.
}
\tag{8}
$$

Thus the true \(h\)-ground center is a decoupled free block of the complete border. In a homogeneous selected system its zero-source selected value is zero. This uses the zero-source selection on that block; the bare negatively weighted differential equation alone would not imply it. A genuine external ground forcing remains in (8).

There is a similar exact reduction inside each degenerate positive eigenspace. Let \(J_e\) include that eigenspace and set \(\mathscr D_e=\ker(C^*J_e)\). Then
\[
v\in\mathscr D_e
\quad\Longleftrightarrow\quad
hJ_ev=eJ_ev,\quad HJ_ev=eJ_ev,\quad C^*J_ev=0.
\]
The fixed orthogonal splitting \(\mathscr D_e\oplus\mathscr D_e^\perp\) commutes with its free point kinetic operator. Its first summand is a dark free branch, decoupled from the source in (1) and (4a). It is retained for external point forcing; its homogeneous zero-source selected value is zero. The active source Gram is not normalized or assumed nonsingular on the original full point space. Splitting only within one degenerate eigenspace avoids mixing distinct point energies.

This also distinguishes a physical ground coordinate from the ground leakage of an isolated dressed return. In general
\[
NQ_d^\sharp B_3=-NU\,U_d^\sharp B_3
\]
need not vanish, even though \(NB_3=0\). That residue cannot be interpreted as an independent physical ground forcing while its coherent companion is omitted.

More precisely, retain any actual supported lift with its exact companions,
\[
(K-z)\mathcal P(z)=C\mathcal A(z)+\mathcal F(z).
\]
Projection to \(N\) gives
\[
J_0^*\mathcal F=(T_y-z)J_0^*\mathcal P.
\]
In dressed coordinates the actual ground amplitude is
\[
t_0^{\mathrm{phys}}=J_0^*\mathcal P f-t_0^{\mathrm{dress}}.
\]
Its equation is precisely (8). For \(\mathcal P=(P_{\mathrm{proper}},0)\), the persistent probe column of \(\mathcal F\) is \(-B_3\), whose ground projection is zero. No inverse on a generic negative-weight probe forcing enters this cancellation.

## Point-preserving dressed congruence

For the same exact lift, use reflection \(X^\sharp(z)=X(\bar z)^*\), and define
\[
\mathcal T(z)=
\begin{pmatrix}
\mathcal A(z)&0\\
J^*\mathcal P(z)&-1
\end{pmatrix},\qquad
\mathcal F_Q=Q\mathcal F,\qquad
\mathcal F_P=J^*\mathcal F.
\]
On its actual graph core, direct multiplication gives

$$
\boxed{
\mathcal T^\sharp\mathbb B\mathcal T
=
\begin{pmatrix}
\mathcal L_{\mathrm{loc}}-\mathcal F_Q^\sharp G_Q\mathcal F_Q&
-\mathcal F_P^\sharp\\
-\mathcal F_P&k-z
\end{pmatrix},
}
\tag{9}
$$

where
\[
\mathcal L_{\mathrm{loc}}
=\mathcal A^\sharp\mathcal A
-\mathcal A^\sharp C^*\mathcal P+\mathcal P^\sharp\mathcal F.
\]
The reconstruction is
\[
\mathscr U(z)(f,t)
=\mathcal P(z)f-G_Q(z)\mathcal F_Q(z)f-Jt
=\mathscr R(z)\mathcal T(z)(f,t).
\]
In particular its complete Hilbert metric is

$$
\mathscr U(z)^*\mathscr U(z)
=
\begin{pmatrix}
(\mathcal P-G_Q\mathcal F_Q)^*(\mathcal P-G_Q\mathcal F_Q)&-\mathcal P^*J\\
-J^*\mathcal P&1
\end{pmatrix}.
\tag{10}
$$

The off-diagonal metric entries remain. Equation (9) applies to an actual supplied lift; it neither constructs a missing global lift nor assigns a total-radius gain to its deep child source. A child \(5/2\)-gain is still an inner gain until its literal comparable-support placement has been proved.

There is also a nonreal placement precaution. Put \(\mathbb L=\mathcal T^\sharp\mathbb B\mathcal T\). Whenever the massive diagonal makes \(\mathcal T\) invertible between its stated graph spaces, the exact absorption identity is

$$
-\operatorname{Im}
\left\langle
\mathcal T(z)x,\,
(\mathcal T^\sharp(z))^{-1}\mathbb L(z)x
\right\rangle
=(\operatorname{Im}z)\|\mathscr U(z)x\|^2.
\tag{11}
$$

One must not replace the left side by \(-\operatorname{Im}\langle x,\mathbb L(z)x\rangle\) off the real axis merely because the normalizer is reflected symmetric. The ordinary same-parameter adjoint and reflection differ there.

## Full fast source metric

The same energy identity persists under exact full-fast elimination. This can be seen directly from (7), without diagonalizing the original source Gram.

Let \(Q_{\mathrm f}\) be an actual gapped physical fast block and \(P_{\mathrm f}=1-Q_{\mathrm f}\). These are not the child point projections above, and no commutation between those decompositions is assumed. In this physical splitting write
\[
H_0=\begin{pmatrix}A_H&B_H\\B_H^*&D_H\end{pmatrix},
\qquad C=\binom ad.
\]
For \(R_H^{\mathrm f}(z)=(D_H-z)^{-1}\), retain
\[
S_H=A_H-z-B_HR_H^{\mathrm f}B_H^*,\qquad
j=a-B_HR_H^{\mathrm f}d,\qquad
M_d=1+d^*R_H^{\mathrm f}d.
\]
The exact reduced pencil of (7), on the retained physical coordinate and the entire original source coordinate, is

$$
\boxed{
\begin{pmatrix}
S_H+jM_d^{-1}j^\sharp&-jM_d^{-1}\\
-M_d^{-1}j^\sharp&M_d^{-1}
\end{pmatrix}.
}
\tag{12}
$$

All entries of \(d^*R_H^{\mathrm f}d\), including distinct-frame and proper–probe entries, remain in \(M_d\). Indeed the fast inverse of \(K\) is
\[
R_K^{\mathrm f}=(D_H+dd^*-z)^{-1},
\qquad
1-d^*R_K^{\mathrm f}d=M_d^{-1}.
\]
The physical reconstruction from a reduced pair \((v,\xi)\) is
\[
u=v+R_K^{\mathrm f}\bigl(d\xi-(B_H^*+da^*)v\bigr).
\]
Its absorption metric is exactly
\[
\|v\|^2+
\left\|R_K^{\mathrm f}\bigl(d\xi-(B_H^*+da^*)v\bigr)\right\|^2.
\]
Deleting the mixed terms in this square changes (5)–(6). Formula (12) is the actual source metric from full-fast Schur elimination; it is not replaced by an identity or a collection of independent scalar metrics. A further source isometry transports the entire pencil and this metric together.

## Original total-radius cutoff estimate

There is a useful new estimate precisely in the weight range reached by the accepted continuous-probe result. Let
\[
\rho=\langle X_3,y\rangle,
\]
and on each original proper source row let \(r_a=\langle x,y\rangle\); on the probe row let \(r_B=\langle y\rangle\). Write \(X_b\) for this full source space with weight \(r_a^b\), and \(\mathcal H_b\) for physical Hilbert weight \(\rho^b\).

Choose one real smooth function \(\vartheta\), equal to one on \([0,1]\) and zero on \([2,\infty)\). Define the actual physical and source cutoffs by
\[
\phi_R=\vartheta(\rho^2/R^2),\qquad
\psi_R=\operatorname{diag}_a\vartheta(r_a^2/R^2).
\]
Then

$$
\boxed{
E_R:=\phi_RC-C\psi_R:
X_{-s}\longrightarrow\mathcal H_s,\qquad
\|E_R\|\le C_sR^{2s-2},
\quad 0<s<1.
}
\tag{13}
$$

The same estimate holds with \(\phi_R,\psi_R\) replaced by their squares.

Here is the actual kernel argument. A proper cut column preserves its original source center. In its orthogonal mass-normalized tubular coordinates,
\[
\rho^2=r_a^2+q_a,\qquad
q_a=|B_{\mathrm{retained\ finite\ leaf}}|^2+|Y_{\mathrm f}|^2\ge0.
\]
The label “finite leaf” refers to the compact positive SU(2) profile integrated out by that source column; it is not an unrestricted spectator. The full positive band supplies every fixed profile moment. The genuine fast sections supply the corresponding uniform normal moments. Original scalar cuts and unitary physical frame maps do not remove these bounds. Joint frame cross terms are not used in this individual-column estimate.

The cutoff difference vanishes when \(r_a^2>2R^2\), since \(\rho\ge r_a\), and otherwise
\[
\left|\vartheta(\rho^2/R^2)-\vartheta(r_a^2/R^2)\right|
\le C R^{-2}q_a.
\]
For \(0<s<1\), multiplication by the output and input weights gives the fiberwise bound
\[
\rho^s r_a^s
\left|\vartheta(\rho^2/R^2)-\vartheta(r_a^2/R^2)\right|
\le C_sR^{-2}\bigl(R^{2s}q_a+R^s q_a^{1+s/2}\bigr).
\]
Both moment-weighted profile maps have uniformly bounded norm. Since \(R^s\le R^{2s}\) for \(R\ge1\), this proves (13) for each actual proper row. On the finite probe column, \(q_B=|X_3|^2\); its prescribed moments give the same estimate. Fixed inner collars and cut profile tails obey the same inequality or its stronger tail bound. Summing the finite original row set proves (13).

This proof also applies to the original flattened parent source in [inherited threshold return](su4-inherited-threshold-return.md), equation (3), with its total source radius on every row. On a \(22\) row that radius contains the entire spectator child. On a \(31\) proper row it contains both retained centers; on its child-probe row it contains the outer center. Only finite-profile and genuine fast variables occur in \(q_a\). The genuinely finite parent probe has its prescribed moments. Thus an unrestricted \(22\) spectator is not assigned a finite-profile moment in this extension.

No spatial cutoff is moved through a resolvent in (13). The physical and source cutoffs are compared only across the literal original column.

## Complete cutoff optical pairing

Let \(u\in\mathcal H_{-s}\), \(0<s<1\), and impose the complete source constraint \(\xi=C^*u\). The actual weighted column bounds give \(\xi\in X_{-s}\). Every term in the following compactly cut identity is therefore well defined:

$$
\boxed{
\langle\phi_R^2u,C\xi\rangle
=
\|\psi_R\xi\|^2+
\langle u,(\phi_R^2C-C\psi_R^2)\xi\rangle .
}
\tag{14}
$$

Consequently,

$$
\boxed{
\left|
\langle\phi_R^2u,C\xi\rangle-\|\psi_R\xi\|^2
\right|
\le C_sR^{2s-2}
\|u\|_{\mathcal H_{-s}}\|\xi\|_{X_{-s}}
\longrightarrow0.
}
\tag{15}
$$

In particular
\[
\lim_{R\to\infty}
\operatorname{Im}\langle\phi_R^2u,C\xi\rangle=0.
\]
Neither \(\xi\) nor its persistent \(B_3\) component is assumed square integrable without the cutoff. The real nonnegative term in (14) is retained at every finite \(R\), even if it diverges as \(R\to\infty\).

For a generalized equation
\[
(K-z)u=f+C\xi,\qquad \xi=C^*u,
\]
the exact cutoff optical balance is therefore

$$
\operatorname{Im}\langle\phi_R^2u,(K-\operatorname{Re}z)u\rangle
=
(\operatorname{Im}z)\|\phi_Ru\|^2
+\operatorname{Im}\langle\phi_R^2u,f\rangle+o(1),
\tag{16}
$$

whenever \(u\) has the physical local form regularity needed for that pairing. The error in (16) has the explicit bound in (15). At a real homogeneous complete-source solution, the limiting imaginary energy current is zero.

This is a cancellation of the full source energy, including the persistent probe and every source cross coupling. It does not require each point forcing \(C_P\xi\) to acquire a positive outer weight. An exact full-fast reduction may use it by reconstructing the physical field and original source constraint; replacing \(M_d\) in (12) by its diagonal would lose that route.

## Combined parent regular source

The regular source for the actual parent reference must be combined before applying radiation-free division. In the notation of [complementary source return](su4-complementary-source-return.md), retain the actual physical synthesis \(I\), dressed column \(D\), original interface columns \(K_{\mathrm{int}},J_{\mathrm{int}}\), and
\[
L=L_{\mathrm{diag}}+K_{\mathrm{int}}K_{\mathrm{int}}^*,
\qquad B=L+J_{\mathrm{int}}J_{\mathrm{int}}^*,
\qquad A=I J_{\mathrm{int}},
\qquad K_A=H_4+AA^*.
\]
Write the exact original column equation as
\[
(H_4-z)D=I(L-z)+\Omega,
\qquad
\Omega=F-I K_{\mathrm{int}}K_{\mathrm{int}}^*,
\qquad G_D=A^*D-J_{\mathrm{int}}^*.
\]
The complete principal/source equations and reconstruction are

$$
\begin{aligned}
(B-z)f&=J_{\mathrm{int}}g,\\
g-J_{\mathrm{int}}^*f+A^*R_A(z)\Omega f&=0,\\
\Phi&=-\Omega f,\qquad
u=Df+R_A(z)\Phi,\qquad
a=g+G_Df=A^*u.
\end{aligned}
\tag{17}
$$

Every retained point and ground coordinate belongs to the selected complete realization of the first line; the complete child border (1) is inserted there without dropping its source or spectator coordinates. Formula (17) is exact on its admitted nonreal domains. Its global weighted closure and synthesis properties must still be proved in the actual assembled geometry.

The combined regular source is therefore \(-\Omega f\), with every physical cutoff current, source discrepancy, and retained finite-probe companion in its original order. A single term such as \(B_3c\), or a single dressed ground residue, is not that complete source. The actual new [low-band source second moment](su3-low-band-source-second-moment.md), equation (15), puts an original source-side point neck into \(X_{2-s}\), which is positively weighted beyond one for \(1/2<s<1\). This can pay that term in (17); it supplies no outer gain to an uncut deep point forcing.

Applying (14)–(16) to the complete physical source constraint \(a=A^*u\) cancels its source-metric cutoff defect once the physical reconstruction is in \(\mathcal D_{-s}\). This does not by itself identify the remaining principal current with zero, or prove
\[
\operatorname{Im}\langle\Phi,R_A^\pm(E)\Phi\rangle=0.
\]
That last optical-zero statement requires the full reflected principal pairing, including its retained point flux and all synthesis cross terms. The exact reflected local identity is
\[
D^\sharp\Omega-\Omega^\sharp D
=(L-z)I^*D-D^\sharp I(L-z).
\]
Where the actual common Gram satisfies \(I^*D=D^\sharp I=\Gamma\), this becomes \([L,\Gamma]\), as in the cited source-return note. Both versions retain the differentiated Gram terms in their actual slots. When the assembled \(\Phi\) has the required total weight and this optical zero has been justified, the strict physical-reference radiation-free theorem can be applied to \(R_A^\pm\Phi\). Neither an outer-weight product theorem nor an individual point inverse substitutes for that step.

## Remaining boundary statement

The finite advance is the complete absorption identity (5)–(6), the actual ground reduction (8), and the new cutoff estimate (13)–(16). The strict range \(s<1\) is essential to the vanishing norm bound; at \(s=1\) this argument gives only an endpoint bound.

For the actual SU(4) principal system, two further analytic statements remain distinct. Its complete selected reconstruction must have the physical weight and local form regularity used in (14)–(16). Its outgoing or incoming boundary condition must also turn the limiting current into the sum of nonnegative open-channel fluxes, including the retained point branches and continuous child. Negative weights alone give neither that sign nor the needed flux asymptotic.

The accepted low-continuous-probe estimate is not re-audited here. It places the corresponding coordinate in the interval \(1/2<s<1\), where (13) removes the original source-metric cutoff defect once the complete physical reconstruction is available. The point equation remains coupled until its actual forcing or its complete selected realization has been controlled. No generic negatively weighted point forcing has been separately inverted, and no global interface Fredholm or physical-kernel conclusion is claimed.
