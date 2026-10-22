# SU(3) low-band source second moment

Date: 2026-10-22. Batch: 077. Status: the original source extraction from the entire fixed low-energy spectral band of the modified SU(3) reference has two inner spatial moments. This includes its continuous spectrum and all retained atoms, without a positive physical moment assumption on a modified eigenvector. On an actual source-side neck the estimate gives a point-source weight \(2-s>1\) from an outer coordinate of weight \(-s\), for \(1/2<s<1\). The deep point coordinate remains principal. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Fixed source and low band

Keep the unchanged whole-band reference and its original source coordinates:

$$
\begin{gathered}
H=H_3=Q^2,\qquad h=H+C_3C_3^*,\qquad
C_3=(C_{\mathrm p},B_3),\qquad
C_{\mathrm p}=(C_b)_b,\\
C_b=\sqrt\gamma\,(Iw_b+\Delta_b),\qquad
\Delta_b:L^2_t\longrightarrow\mathcal H_{t+2},\qquad
\gamma>M.
\end{gathered}
\tag{1}
$$

All proper rows, physical scalar cuts, frame copies, and finite probe coordinates are present. The jointly normalized full positive-band opening \(I\), its source matrix \(E_{\mathscr E}\), and the exact original-row comparison in (1) are those of [inverse probe opening moment](su3-inverse-probe-opening-moment.md). Write
\[
k=E_{\mathscr E}+T_x,\qquad r=\langle x\rangle,
\qquad \rho=\langle X_3\rangle.
\]
The source weight on a proper row is \(r\); the finite child probe coordinate has weight one. If the positive band is empty, the proper assertion is omitted.

Let

$$
P_M=\mathbf1_{[0,M]}(h),\qquad
\mathscr H_M=\operatorname{Ran}P_M,\qquad
h_M=h|_{\mathscr H_M}.
\tag{2}
$$

The inclusion of \(\mathscr H_M\) into the physical Hilbert space will also be denoted by \(P_M\). Since \(0\le H\le h\),

$$
\|QP_M\|\le\sqrt M,
\qquad \|h_M\|\le M.
\tag{3}
$$

No finite-dimensional assertion about \(\mathscr H_M\) is made.

## Extra half power from the true fast complement

Use the same fixed, zero-parameter full-fast comparison as in the cited opening note:

$$
J_d=I+V_*,\qquad
hJ_d=I(k+\gamma)+E_h,\qquad
E_h:H^1_t\longrightarrow\mathcal Y_{t+5/2}.
\tag{4}
$$

Here \(\mathcal Y_t=(\mathcal D_{-t})^*\), and \(\mathcal D_t\) is the physical weighted charge graph. This auxiliary identity uses one actual full-fast inverse before restriction to the joint finite band. It changes no part of \(h\), its original source metric, or its parameter-dependent probe dressing.

The correction \(V_*\) is full-fast on its exterior support. The fixed output profile commutes with the fast projection, and joint whole-band normalization acts on its source side. Fixed inner collars and the finite-child neck tails remain explicit bounded operators at every required weight. Thus the annular estimate from [opening fast dressing](opening-threshold-fast-dressing.md), equation (11), has the literal pairing
\[
|\langle u,V_*f_R\rangle|
\le C R^{-3/2}\|Q_{\mathrm f}\kappa_Ru\|\,
\|f_R\|_{H^1},
\qquad r\asymp R,
\]
with padded actual output cuts understood. Separated annular blocks have the established stronger decay of the same fast inverse.

The actual pre-Hardy extraction estimate gives

$$
R^{1/2}\|Q_{\mathrm f}\kappa_Ru\|
\le C a_{R,+}(u),
\qquad
\sum_Ra_{R,+}(u)^2
\le C\bigl(\|Qu\|^2+\|u\|^2\bigr).
\tag{5}
$$

It includes the original cutoff sources and coercive fast collars. It is valid before imposing original-ground orthogonality, so applies to the entire range of (2). Combining the previous pairing with (5), then summing its near-diagonal and separated blocks, proves

$$
\boxed{
V_*^*:\mathcal D_0\longrightarrow H^{-1}_2
\quad\text{boundedly}.
}
\tag{6}
$$

Explicitly, the near-diagonal sum is bounded by
\[
C\left(\sum_Ra_{R,+}(u)^2\right)^{1/2}
\left(\sum_RR^{-4}\|f_R\|_{H^1}^2\right)^{1/2}.
\]
The second factor is the opening \(H^1_{-2}\) norm, which is the test space for \(H^{-1}_2\). No original scalar row is inserted into \(V_*\) before using fast orthogonality. Those original rows are restored through the exact \(\Delta_b\) in (1).

By adjunction of the last map in (4),

$$
E_h^*:\mathcal D_0\longrightarrow H^{-1}_{5/2}
\subset H^{-1}_2.
\tag{7}
$$

The two different powers in (6)–(7) are retained; only their common weight two will be used.

## Exact low-band Sylvester equation

Reflect (4) and apply it to the spectral subspace (2). Put
\[
X=I^*P_M:\mathscr H_M\longrightarrow H^1.
\]
Its unweighted opening graph follows from the original extraction estimate and (3). Since \(hP_M=P_Mh_M\), the exact equation is

$$
\boxed{
(k+\gamma)X-Xh_M=F_M,
\qquad
F_M=V_*^*P_Mh_M-E_h^*P_M.
}
\tag{8}
$$

Equations (3), (6)–(7) prove

$$
F_M\in\mathcal B(\mathscr H_M,H^{-1}_2).
\tag{9}
$$

This keeps the full bounded operator \(h_M\). In particular it does not replace its continuous spectrum by finitely many energies.

Choose a counterclockwise contour \(\Gamma\) enclosing \([0,M]\), lying strictly to the left of \(\gamma\), and a fixed positive distance from that interval. The gap \(\gamma-M>0\) permits this choice. The actual massive opening inverse has the uniform weighted placement
\[
(k+\gamma-z)^{-1}:H^{-1}_2\longrightarrow H^1_2,
\qquad z\in\Gamma.
\]
Hence the operator-valued contour integral

$$
\widetilde X
=\frac1{2\pi i}\int_\Gamma
(k+\gamma-z)^{-1}F_M(z-h_M)^{-1}\,dz
\in\mathcal B(\mathscr H_M,H^1_2)
\tag{10}
$$

is well defined. Its two resolvents act on different spaces. The elementary resolvent identities inside the integral give
\[
(k+\gamma)\widetilde X-\widetilde Xh_M=F_M.
\]
This identity initially has its opening form meaning.

The unweighted solution is unique. If \(Y:\mathscr H_M\to H^1\) is a bounded difference of two solutions, its homogeneous equation puts \((k+\gamma)Y=Yh_M\) in \(L^2\). Consequently
\[
e^{-t(k+\gamma)}Ye^{th_M}=Y,
\qquad
\|Y\|\le e^{-t(\gamma-M)}\|Y\|.
\]
Letting \(t\to\infty\) gives \(Y=0\). Thus (10) is the actual extracted coefficient in (8), and

$$
\boxed{
I^*P_M\in\mathcal B(\mathscr H_M,H^1_2).
}
\tag{11}
$$

The constants depend on the fixed reference, \(M\), and the massive clearance \(\gamma-M\). No vanishing spectral gap is hidden in (10).

## Original source consequence

Restore each original row through (1):

$$
C_b^*P_M
=\sqrt\gamma\left(w_b^*I^*P_M+\Delta_b^*P_M\right).
\tag{12}
$$

The first term has source weight two by (11). The second has that exact weight by the original two-power column comparison in (1), with no spatial weight on \(P_M\). The finite probe coordinate is unchanged. Summing all original rows proves

$$
\boxed{
C_3^*P_M:\mathscr H_M\longrightarrow\mathscr C_{3,2}
\quad\text{boundedly}.
}
\tag{13}
$$

The original reconstruction also gives \(C_3C_3^*P_M:\mathscr H_M\to\mathcal H_2\). Here \(\mathcal H_2\) denotes physical spatial weight two, not the rank-two Hilbert space. Equation (13) is a statement about extracted sources and penalty images; it assigns no positive physical spatial moment to an arbitrary vector in \(\mathscr H_M\).

In particular let \(J_j\) be an isometry onto any retained positive eigenspace of this same \(h\), with \(e_j\le M\). Then
\[
C_3^*J_j\in\mathcal B(\mathbb C^{d_j},\mathscr C_{3,2}).
\]
This proves the two-moment source statement left open in [point-branch source border](su4-point-branch-source-border.md). It uses the actual joint full-band identity (4), rather than a single-energy replacement of the reference.

For the complete retained finite point column \(J\), set \(C_P=J^*C_3\), with its outer spectator identity understood. The weight comparison \(\langle x,y\rangle\le\langle x\rangle\langle y\rangle\), followed by adjunction, yields

$$
\boxed{
C_P:X_t\longrightarrow L^2_t(y),\qquad
C_P^*:L^2_t(y)\longrightarrow X_t,
\qquad |t|\le2.
}
\tag{14}
$$

The original source metric and all finite point multiplicities remain in these maps. They are not compact parent operators merely because their child input is finite dimensional.

## Actual source-side neck

There is a stronger mapping on a specified original source-side neck. Let \(\nu(x,y)\) be a bounded smooth scalar cutoff on a proper source row, supported where
\[
\langle x\rangle\ge c\langle y\rangle,
\qquad c>0.
\]
Write \(c_j(x)=C_b^*J_j\) for that literal original row. For \(0\le s\le2\), the pointwise weight comparison on this support is
\[
\langle x,y\rangle^{2-s}\langle y\rangle^s
\le C_c\langle x\rangle^2.
\]
Equation (13) therefore gives the actual source map

$$
\boxed{
\nu c_j:L^2_{-s}(y;\mathbb C^{d_j})
\longrightarrow X_{2-s},
\qquad 0\le s\le2.
}
\tag{15}
$$

It is compact when the input is \(H^1_{-s}(y;\mathbb C^{d_j})\). Indeed the portion with large total radius is bounded by the tail norm of \(\mathbf1_{\{r>c'R\}}r^2c_j\), which tends to zero because the child point source is finite dimensional and has the moment in (13). On a bounded total-radius region, restriction in \(y\) is compact from the finite-dimensional-fiber \(H^1\) space to \(L^2\); multiplication by the bounded map \(y\mapsto\nu(\cdot,y)c_j\) preserves that compactness. No positive moment of \(J_j\) itself is used.

The original outer cutoff current can also be kept. If the first and second \(y\)-derivatives of \(\nu\) have sizes \(O(\langle y\rangle^{-1})\), \(O(\langle y\rangle^{-2})\), supported in a comparable neck, then the literal product identity is

$$
[T_y,\nu]c_jt
=-\nabla_y\nu\cdot c_j\nabla_yt
-\frac12(\Delta_y\nu)c_jt.
\tag{16}
$$

The first term maps \(H^1_{-s}(y)\to X_{3-s}\), and the second maps \(L^2_{-s}(y)\to X_{4-s}\), by the same weight-two coefficient bound and comparability on their derivative supports. These are bounded source placements; no compactness is asserted for the first-order current merely from compact support.

For the actual total-weight range supplied by [positive probe Hölder closure](su4-positive-probe-holder-closure.md), choose \(1/2<s<1\). Equation (15) then produces source weight \(2-s>1\), suitable for the strict physical-reference radiation-free source theorem once the exact complete optical identity supplies zero radiation of that source. This differs from division by a complete product at a zero-speed fiber, where weight \(2-s\) alone does not yield an unweighted response.

The cutoff in (15) is in its stated source slot. A physical-side neck may be substituted only after retaining the exact discrepancy between its physical extraction and this source-side cutoff. The original frame, collar, and commutator companions are not removed by (13)–(16). On the deep plateau there is no outer gain from (13), so the full point equation and its negatively weighted forcing remain principal in the coupled system. Neither this source estimate nor the massive Sylvester inverse is an inverse for that complete selected principal system.
