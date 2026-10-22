# SU(3) penalty zero inverse column

Date: 2026-10-22. Batch: 073. Status: the actual two-weight low-source estimate makes the complete ground-reduced zero inverse bounded from physical weight two to the unweighted charge graph. The original dressed finite probe consequently has one full inverse-energy factor and a uniform small-o linear low-spectral bound. A squared zero inverse is obtained with its literal weights. No uniform derivative estimate on the positive real boundary is inferred. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Fixed source and new input

Keep the one fixed whole-band reference and source:

$$
H=H_3=q^2,\qquad C=C_3,\qquad h=H+CC^*,
\qquad \Pi_0=\mathbf1_{\{0\}}(H),\quad P_0=1-\Pi_0.
\tag{1}
$$

The proper-source copies, their original physical cuts, the complete positive matching band and the prescribed finite probe all remain in \(C\). Let \(\rho=\langle X_3\rangle\), \(\mathcal H_s=L^2_s\), and \(\mathcal D_s=\{u:\rho^su\in D(q)\}\).

The new [fast overlap gain](positive-threshold-fast-overlap-gain.md), together with the [original opening cut comparison](su3-original-opening-cut-overlap.md), proves, for a fixed smooth low-energy factor \(\chi\),

$$
\chi(H)C:\mathscr C\longrightarrow\mathcal D_2.
\tag{2}
$$

This is the actual full source. It does not use a finite upper cutoff on the opening momentum. The known original ground moments include weight two, so \(P_0\) preserves \(\mathcal H_2\). Every source projection below is the original one from [penalty zero resolvent](su3-penalty-zero-resolvent.md).

## Original zero inverse with an unweighted output

Write \(R_0\) for the original ground-reduced zero Green operator. Its critical weighted realization supplies
\[
R_0:\mathcal H_1\longrightarrow\mathcal D_{-1},
\qquad HR_0f=P_0f.
\]
The inhomogeneous assertion in [all-rank zero Green](all-rank-zero-green.md), equation (17), says that a distributional solution of this equation in \(\mathcal H_{-1}\), with right side in \(\mathcal H_2\), belongs to unweighted \(L^2\). It applies to \(P_0f\), because the original ground vectors have the actual second moment. The physical maximal-domain statement then gives \(R_0f\in D(H)\).

The resulting map is bounded. Its graph is closed: convergence of the source in \(\mathcal H_2\) gives convergence of the critical Green realization in \(\mathcal D_{-1}\); an unweighted graph limit must be that same distributional solution. Closed graph and the energy identity therefore give

$$
\boxed{
R_0:\mathcal H_2\longrightarrow\mathcal D_0,
\qquad
\|R_0f\|+\|qR_0f\|\le C\|\rho^2f\|.
}
\tag{3}
$$

The equation also bounds \(HR_0f=P_0f\). No positive-energy boundary assertion enters (3).

## Complete residual source

Use exactly the zero Schur coordinates of the 069 construction:

$$
\begin{gathered}
\mathcal N=\ker h=\ker H\cap\ker C^*,\qquad Q_h=1-\Pi_{\mathcal N},\\
C_0=\Pi_0C,\quad \mathcal E=\operatorname{Ran}C_0,
\quad A=C_0C_0^*|_{\mathcal E}>0,\\
C_1=P_0C,\quad B=C_1C_0^*,\quad
\Pi_{\mathcal R}=C_0^*A^{-1}C_0,\quad
D=C_1(1-\Pi_{\mathcal R}).
\end{gathered}
\tag{4}
$$

When \(\mathcal E=0\), omit its finite blocks. The column \(B\) in (4) is the lifted original-ground coupling, not the prescribed probe \(B_3\). It has every physical weight strictly below \(5/2\), in particular weight two. The source space of \(D\) is still the complete persistent source space.

Equation (2), the actual original-ground moments and the bounded source projection in (4) give \(\chi(H)D:\mathscr C\to\mathcal H_2\). Choose a smooth squared partition \(\chi^2+\eta^2=1\), with \(\eta=0\) near zero. Then

$$
\boxed{
Z_D:=R_0D
=R_0\chi(H)^2D+H_{P_0}^{-1}\eta(H)^2D
\in\mathcal B(\mathscr C,\mathcal D_0).
}
\tag{5}
$$

The first term uses (3); the second is an ordinary gapped spectral multiplier, including the entire high spectrum. Both solve the original equation, so \(HZ_D=D\). In particular this is a genuine unweighted inverse column, not only a weighted distribution.

The original zero source Gram is unchanged:

$$
M_0=1+D^*Z_D\ge1,\qquad \|M_0^{-1}\|\le1.
\tag{6}
$$

Its positivity is the same nonnegative zero-limit identity used in 069. The new input in (5) improves the output of the inverse column; it does not replace the full Gram by a finite matrix.

For \(f\in P_0\mathcal H_2\), put

$$
R_{D,0}f=R_0f-Z_DM_0^{-1}D^*R_0f.
\tag{7}
$$

Every factor now has an unweighted realization. The vector lies in \(D(H)\), is orthogonal to the original ground space, and direct substitution gives
\[
(H_{P_0}+DD^*)R_{D,0}f=f.
\]
Thus \(R_{D,0}:P_0\mathcal H_2\to\mathcal D_0\) is bounded. In addition,

$$
R_{D,0}D=Z_DM_0^{-1}.
\tag{8}
$$

## Actual zero reconstruction

For \(f\in\mathcal H_2\), retain its original finite ground component \(f_{\mathcal E}=\Pi_{\mathcal E}f\), and define

$$
\begin{aligned}
g&=P_0f-BA^{-1}f_{\mathcal E},\\
v&=R_{D,0}g,\\
u&=v+A^{-1}f_{\mathcal E}-A^{-1}B^*v.
\end{aligned}
\tag{9}
$$

The last two summands lie in \(\mathcal E\); the first lies in \(P_0\mathscr H_3\). The source \(g\) has weight two because the actual \(B\) does. Formula (9) is precisely the zero value of the complete finite-ground Schur reconstruction, including both reflected couplings.

Substitution into the block operator in equation (9) of the 069 note gives \(hu=Q_hf\). Also \(u\in D(H)=D(h)\), and \(u\perp\mathcal N\). Hence it is the unique unweighted inverse on this source class. We obtain

$$
\boxed{
h^{-1}Q_h\rho^{-2}:L^2\longrightarrow\mathcal D_0
\quad\text{bounded}.
}
\tag{10}
$$

This is a source-specific bounded extension; it asserts no positive gap above \(\mathcal N\). It retains all positive \(h\)-point spectrum.

There is also a bounded inverse on the complete original penalty source. For \(f=C\xi\), the first line of (9) is exactly \(g=D\xi\). Equation (8) gives its unweighted realization even though a general \(C\xi\) need not belong to \(\mathcal H_2\):

$$
\boxed{
h^{-1}C\xi
=Z_DM_0^{-1}\xi
+A^{-1}C_0\xi
-A^{-1}B^*Z_DM_0^{-1}\xi.
}
\tag{11}
$$

The expression is bounded from the full source Hilbert space into \(\mathcal D_0\), and direct substitution verifies its equation. Here \(Q_hC=C\), since \(C^*\mathcal N=0\). The complete source and its cross couplings have not been made finite dimensional.

## Actual dressed probe

Keep the literal finite endpoint from [zero probe spectral factor](su4-zero-probe-spectral-factor.md):

$$
S(\lambda)=Q_d^\#(\lambda)B_3
=B_3-UU_d^\#(\lambda)B_3.
\tag{12}
$$

Its fixed fast-parameter dependence is analytic in every prescribed physical source weight. Consequently (10) gives the actual analytic finite column

$$
\boxed{
Z(\lambda)=h^{-1}Q_hS(\lambda)
\in\mathcal B(\mathbb C^m,\mathcal D_0),
\qquad Q_hS(\lambda)=hZ(\lambda).
}
\tag{13}
$$

The same assertion holds for each prescribed finite fast-parameter derivative. This supplies the full inverse-energy factor that was not established in batch 072.

For \(E_\delta=\mathbf1_{(0,\delta]}(h)\),

$$
\|E_\delta S(\lambda)\|
\le\delta\|E_\delta Z(\lambda)\|.
\tag{14}
$$

The images of the finite source unit ball under \(Z(\lambda)\), for \(\lambda\) in a smaller closed fast-parameter disk, form a compact subset of the child Hilbert space. Strong convergence \(E_\delta\to0\) is uniform on that set. Thus

$$
\boxed{
\sup_\lambda\|E_\delta S(\lambda)\|=o(\delta).
}
\tag{15}
$$

For dyadic \(\delta_j=2^{-j}\delta_*\), this has the exact inverse-second-power budget

$$
\sum_{j\ge0}\delta_j^{-2}
\|\mathbf1_{(\delta_j/2,\delta_j]}(h)S(\lambda)\|_{\mathrm{HS}}^2
\le\|Z(\lambda)\|_{\mathrm{HS}}^2.
\tag{16}
$$

The bare \(B_3\) retains its separate positive spectral gap. Thus every term on the left side at sufficiently low energy still comes from the exact dressed column \(-UU_d^\#B_3\). The original ground coefficient \(\Pi_{\mathcal N}S\) is unchanged and remains its principal \((T_y-z)^{-1}\) coordinate. Equation (15) concerns the strictly positive low spectral interval only.

## Squared zero inverse and sector

Let \(T_2=h^{-1}Q_h\rho^{-2}\), viewed first as a bounded Hilbert-space map from (10). It defines the squared zero inverse by

$$
\boxed{
\rho^{-2}Q_hh^{-2}Q_h\rho^{-2}=T_2^*T_2.
}
\tag{17}
$$

For \(z\notin[0,\infty)\), spectral calculus gives

$$
\rho^{-2}Q_h(h-z)^{-2}Q_h\rho^{-2}
=T_2^*\frac{h^2}{(h-z)^2}T_2.
\tag{18}
$$

It is uniformly bounded when \(z\to0\) in any fixed sector satisfying
\(\operatorname{dist}(z,[0,\infty))\ge c|z|\). In particular this covers the entire negative real approach. It does not cover approach to the positive boundary.

For \(s>2\), \(T_s=h^{-1}Q_h\rho^{-s}\) is compact. To see this, use the adjoint. Its tail is bounded by \(CR^{2-s}\) using the bounded map \(\rho^{-2}Q_hh^{-1}=T_2^*\). On a fixed physical core, the equation \(hu=Q_hf\), the weighted \(L^2_{-2}\) bound and local ellipticity give a compact local restriction by Rellich. Therefore for \(s_1,s_2>2\),

$$
\rho^{-s_1}Q_h(h-z)^{-2}Q_h\rho^{-s_2}
\longrightarrow T_{s_1}^*T_{s_2}
\quad\text{in norm in those sectors}.
\tag{19}
$$

The literal finite source permits the corresponding distributional squared inverse. Equation (10) and adjunction give \(h^{-1}Q_h:\mathcal H_0\to\mathcal H_{-2}\); applying it to (13) defines \(h^{-2}Q_hS(\lambda)\in\mathcal H_{-2}\). Its equation has right side \(Z(\lambda)\in L^2\). The weighted charge energy estimate, with the actual bounded conjugate \(\rho^{-2}CC^*\rho^2\), upgrades the output to

$$
h^{-2}Q_hS(\lambda):\mathbb C^m\longrightarrow\mathcal D_{-2}.
\tag{20}
$$

For this energy step, bounded scalar-weight truncations give
\[
\|q(\rho^{-2}u)\|^2
\le C\|\rho^{-2}u\|^2
+C\|\rho^{-2}u\|\,\|\rho^{-2}hu\|;
\]
the penalty term is bounded by the displayed actual conjugate. Passing to the limit uses the closed charge graph. Thus the actual extraction \(C_3^*Q_d\) of (20) has child source weight \(-1/2\) at zero. This is an exact-zero endpoint statement, not a positive-axis derivative bound.

## Negative shifted energy

The same literal finite column controls the negative shifted-energy half of the dyadic problem. In a fixed sector from (18),

$$
\begin{aligned}
\rho^{-2}Q_h(h-z)^{-2}Q_hS(z)
&=T_2^*\frac{h^2}{(h-z)^2}Z(z),\\
Q_h(h-z)^{-1}Q_hS(z)
&=\frac{h}{h-z}Z(z).
\end{aligned}
\tag{21}
$$

Both right sides are uniformly bounded. For the squared response \(u_z\), its equation is \(hu_z=Q_h(h-z)^{-1}Q_hS(z)+zu_z\). The same weighted charge estimate therefore makes \(u_z\) uniformly bounded in \(\mathcal D_{-2}\). The sectorial multipliers converge strongly to one; the finite continuous family \(Z(z)\) makes this convergence uniform on its source unit ball. The first line of (21) converges in \(\mathcal H_{-2}\), its equation converges in the same weighted space, and the weighted energy estimate upgrades the convergence to \(\mathcal D_{-2}\).

Consequently the actual squared-resolvent probe return has a norm limit with inner source weight \(-1/2\) along the negative real axis. The endpoint-derivative terms have the corresponding ordinary inverse-column bounds by (13). In particular the negative-real half of each constant \(D_n\) in the 072 criterion is now uniformly bounded, since its requested source weight is \(-(1-\epsilon)\) with \(0<\epsilon<1/4\). This closes that half with growth exponent zero. No approach to the positive real boundary is included in (21).

## Remaining real-boundary problem

The two-weight source estimate has removed the strict \(3/2\) source loss in the old zero-Schur bookkeeping. It has also strengthened the actual dressed spectral budget from \(o(\sqrt\delta)\) to (15).

Neither conclusion controls the positive real-boundary constants in [low probe dyadic criterion](su4-low-probe-dyadic-criterion.md). A column with one full inverse-energy factor can still have unresolved variation on small positive spectral shells. Equations (18)–(19) deliberately keep their sector restriction. To obtain the fractional total-weight return, one still needs a quantitative positive-boundary estimate or a source-specific cancellation in the real-energy Schur derivative. All original point coordinates, the persistent probe and the complete source Gram remain in that problem.

