# Protected core curvature obstruction

The intrinsic core Clifford rows are exactly orthogonal to every frozen selected fast phase column when the retained near fields occur only in the halo. This remains true with arbitrary buffer fields. The protected affine core multiplier, however, contains the core–buffer curvature. It need not equal the intrinsic core commutator. A rank-one buffer can cancel that commutator exactly, even when the selected fluctuation is zero and the selected gaps are arbitrarily large.

This is an algebraic result on the enlarged ordinary chart. It does not show that the example belongs to the original nearest-point localization class, and it does not refute a physical heat estimate that treats buffer dynamics. The moving graph introduces a further connection issue, distinct from the exact flat tangent kinetic bound on a fixed affine slice.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The selected principal map is from [selected root frozen heat](selected-root-frozen-heat.md), the full-charge multiplier bound is from [selected Gauss cubic removal](selected-gauss-cubic-removal.md), and the motivating geometry is [buffered collision obstruction](buffered-collision-obstruction.md). These deductions have not undergone independent review.

## Color decomposition

Write the defining color space as

\[
\mathbb C^N=P_0\mathbb C^N\oplus P_h\mathbb C^N\oplus Q\mathbb C^N,
\qquad P=P_0+P_h,
\tag{1}
\]

where \(P_0\) is the protected core, \(P_h\) is the remaining halo, and \(Q\) is the buffer. The halo may be divided into many scalar-center cells. Put

\[
\mathfrak k_0=\mathfrak{su}(P_0\mathbb C^N),
\qquad n_0=\operatorname{rank}P_0.
\tag{2}
\]

The selected real color space \(E\) contains core–halo root planes and may contain halo–halo root planes. It contains no color internal to \(P_0\), no cell-diagonal color, and no buffer-incident color. The retained background has the form

\[
A=b+V+\beta,
\tag{3}
\]

where \(b\) is cell diagonal, \(V\) is supported on retained near halo–halo pairs, and \(P\beta_I P=0\) for each spatial component. Thus every buffer-incident coordinate is retained, without an operator-norm restriction on \(\beta\). No assertion that the retained color complement is a Lie algebra is used.

Let \(B_I=P_0A_IP_0\), with its scalar part suppressed whenever an intrinsic \(\mathfrak k_0\) variable is required. The selected fluctuation \(Y\) is supported in \(E^9\), so \(QY_I=Y_IQ=0\) and \(P_0Y_IP_0=0\).

## Frozen Clifford orthogonality

For every selected tuple \(Y\),

\[
\boxed{
P_0[A_I,Y_J]P_0=0
\quad\text{for every }I,J.
}
\tag{4}
\]

The three contributions in (3) vanish separately. A commutator of cell-diagonal \(b_I\) with a selected field stays off the core diagonal. The near field \(V_I\) has neither a core row nor a core column. The buffer field \(\beta_I\) can meet a core row only through \(Q\), whereas \(Y_J\) has no buffer row or column.

Consequently the linearized bracket

\[
(L_AY)_{IJ}=[A_I,Y_J]_R+[Y_I,A_J]_R,
\qquad [M_1,M_2]_R=-i[M_1,M_2],
\tag{5}
\]

has no \(\mathfrak k_0\) output. For any real unit spinor \(v\), let \(\mathcal D_v\) be the kinetic Clifford coefficient map and \(\mathcal B_{v,A}\) the bracket coefficient map, with the conventions of the frozen-heat note. Gamma matrices change only the spin label. Therefore

\[
\begin{aligned}
\mathcal D_v(\mathfrak k_0^9)&\subset\mathbb R^{16}\otimes\mathfrak k_0,\\
\mathcal D_v(E^9)&\subset\mathbb R^{16}\otimes E,\\
\mathcal B_{v,A}(E^9)&\subset\mathbb R^{16}\otimes\mathfrak k_0^\perp.
\end{aligned}
\tag{6}
\]

The intrinsic core potential coefficient, formed from \([B_I,B_J]_R\), also lies in \(\mathbb R^{16}\otimes\mathfrak k_0\). Thus both intrinsic core momentum columns and the intrinsic core affine potential vector are orthogonal to the complete raw selected fast phase-column range. Restricting the selected coordinates and momenta to a normal plane preserves this orthogonality. It holds for every \(v\), without a spinor selection or a root-gap-ratio bound.

This is a coefficient-space statement. It does not assert differential anticommutation when the fast coefficients depend on the core coordinates, and it does not identify the actual core-row affine potential with its intrinsic part.

## Selected Gauss coefficient

Let \(C\) be the scalar-center tuple, let \(U\) be its fixed selected orbit isometry, and set

\[
S=(\operatorname{ran}U)^\perp,
\qquad
M_X=P_E\mathcal G_X^*U,
\qquad
T_Xp=p-UM_X^{-1}P_E\mathcal G_X^*p.
\tag{7}
\]

At \(X=A\), a core momentum \(p_0\in\mathfrak k_0^9\) satisfies

\[
P_E\mathcal G_A^*p_0=0,
\qquad
\boxed{T_Ap_0=p_0.}
\tag{8}
\]

Indeed, commutators with the cell-diagonal background have core-diagonal output, near halo fields commute with \(p_0\), and the buffer contribution has buffer incidence. None belongs to \(E\). The selected fast momentum columns remain in selected colors after the correction by \(U\), so (6) also applies to the actual frozen principal map.

At \(X=A+Y\),

\[
T_Xp_0-p_0
=-UM_X^{-1}P_E\mathcal G_Y^*p_0.
\tag{9}
\]

For example, if \(\max_I\|Y_I\|_{\rm op}\le K_Y\) and \(\|M_X^{-1}\|\le g_*^{-1}\), then

\[
\|(T_X-1)p_0\|
\le\frac{6K_Y}{g_*}|p_0|.
\tag{10}
\]

The correction has selected color support and is independent of the buffer amplitude. Couplings to buffer momentum can nevertheless appear when the complete quadratic kinetic form is written in moving intrinsic coordinates.

On the fixed affine slice, one always has the exact principal identity

\[
|T_Xp|^2
=|p|^2+
|M_X^{-1}P_E\mathcal G_X^*p|^2
\ge |p|^2.
\tag{11}
\]

With the complete fermionic charge retained, the second term is the corresponding complete nonnegative normal square. Dropping that square preserves all ordinary fixed-slice tangent derivatives with coefficient one. The moving intrinsic core pullback is a different derivative; the [protected core Gauss principal](protected-core-gauss-principal.md) comparison concerns that distinction. Neither its connection issue nor the curvature example below invalidates (11).

## Actual core curvature

Use the ordinary matrix commutator in the following block identity, and define

\[
\begin{aligned}
F^0_{IJ}&=[B_I,B_J],\\
C^\beta_{IJ}
&=\beta_{I,0Q}\beta_{J,Q0}
-\beta_{J,0Q}\beta_{I,Q0},\\
C^Y_{IJ}
&=Y_{I,0h}Y_{J,h0}
-Y_{J,0h}Y_{I,h0}.
\end{aligned}
\tag{12}
\]

Here the halo contraction includes every remaining halo cell. Direct multiplication gives

\[
\boxed{
P_0[X_I,X_J]P_0
=F^0_{IJ}+C^\beta_{IJ}+C^Y_{IJ},
\qquad X=A+Y.
}
\tag{13}
\]

There is no term linear in \(Y\), by (4). Projecting (13) to \(\mathfrak k_0\) removes the scalar core trace of the last two terms. The intrinsic core Hamiltonian with inherited ambient kinetic mass \(N\) has bosonic potential

\[
V_0(B)=\frac N2\sum_{I<J}\|F^0_{IJ}\|_{\rm HS}^2.
\tag{14}
\]

After averaging the sixteen supercharge squares, the scalar potential carried by the actual core Clifford rows is instead

\[
\frac N2\sum_{I<J}
\|F^0_{IJ}+\operatorname{tf}_0 C^\beta_{IJ}
+\operatorname{tf}_0 C^Y_{IJ}\|_{\rm HS}^2.
\tag{15}
\]

Here \(\operatorname{tf}_0\) is the trace-free core compression. At \(Y=0\), the protected affine core charge is therefore the intrinsic core charge plus the buffer-curvature multiplier. The relative scalar cross term is

\[
N\sum_{I<J}
\langle F^0_{IJ},\operatorname{tf}_0 C^\beta_{IJ}\rangle_{
\rm HS}.
\tag{16}
\]

Nothing in the frozen column orthogonality fixes its sign or controls it by the selected gap.

The core–core fermion Yukawa block does equal the intrinsic one, because \(\mathfrak k_0\) is a Lie algebra. Mixed core–external fermion terms from \(\beta\) and \(Y\) remain in the full Hamiltonian. Thus separating the core Yukawa block does not remove the bosonic discrepancy (15), and the frozen coefficient orthogonality does not justify discarding those mixed terms.

## Rank-one buffer cancellation

Take \(P_0\mathbb C^3=\operatorname{span}\{e_1,e_2\}\), \(Q\mathbb C^3=\operatorname{span}\{e_3\}\), and

\[
u=\frac1{\sqrt2}(1,0,1)^{\mathsf T},
\qquad
v=\frac1{\sqrt6}(1,2,-1)^{\mathsf T}.
\tag{17}
\]

The unit vectors \(u,v\) are orthogonal. For \(t>0\), set

\[
X_1=tuu^*,\qquad X_2=tvv^*,\qquad X_I=0\ (I\ge3).
\tag{18}
\]

Subtracting each full scalar trace makes the tuple traceless and changes none of the following commutators. Since \(uu^*vv^*=0\),

\[
[X_1,X_2]=0.
\tag{19}
\]

The core compressions and core–buffer columns are

\[
\begin{aligned}
B_1&=t\begin{pmatrix}1/2&0\\0&0\end{pmatrix},
&B_2&=\frac t6\begin{pmatrix}1&2\\2&4\end{pmatrix},\\
z_1&=t\begin{pmatrix}1/2\\0\end{pmatrix},
&z_2&=t\begin{pmatrix}-1/6\\-1/3\end{pmatrix}.
\end{aligned}
\tag{20}
\]

Therefore

\[
\begin{aligned}
[B_1,B_2]
&=\frac{t^2}{6}
\begin{pmatrix}0&1\\-1&0\end{pmatrix},\\
z_1z_2^*-z_2z_1^*
&=-\frac{t^2}{6}
\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\end{aligned}
\tag{21}
\]

The core trace-free projection changes neither expression. In particular,

\[
\boxed{
\|[B_1,B_2]\|_{\rm HS}^2=\frac{t^4}{18},
\qquad
V_0(B)=\frac{Nt^4}{36},
\qquad
V_{
\rm full}(X)=0.
}
\tag{22}
\]

The cancellation uses only one buffer color. It already occurs at \(Y=0\), where (8) gives an unmodified core principal column.

## Embedding and scope

Pad the protected core with any number of zero colors, and append as many scalar halo cells as desired. Put their centers in the first spatial direction, at distance at least \(\rho\) from the core scalar center, and retain the three-dimensional tuple (18) in the core-plus-buffer sector. The complete tuple still commutes, all selected core–halo fields are zero, and optional selected halo–halo fields are also zero. The core rank can be a fixed fraction of \(N\).

The core width is \(O(t)\), while \(\rho/t\) can be arbitrarily large. In particular, the enlarged-chart assumptions permit \(t=R=D^\alpha\) and \(\rho=D/\operatorname{polylog}D\) for any fixed \(0<\alpha<1\) at large \(D\). Extra buffer colors needed by a chosen halo threshold can be appended diagonally and do not change (22).

Equation (22) gives a precise limitation on coefficient-level extraction. A uniform pointwise estimate of the form

\[
V_{
\rm full}(A+Y)
\ge cV_0(B)+V_{
\rm remainder}(A,Y)-E,
\qquad V_{
\rm remainder}\ge0,
\tag{23}
\]

would require

\[
E\ge\frac{cNt^4}{36}
\tag{24}
\]

on this example. Thus column orthogonality alone cannot supply an intrinsic-core potential comparison with a scalar debt uniform in the retained buffer amplitudes and core width. The same conclusion applies to a pointwise averaged affine-supercharge coefficient inequality, since its scalar potential is (15).

This is deliberately not a claimed counterexample to a full physical differential-form inequality. Derivatives, the complete buffer Hamiltonian, the original localization class, and its gauge-equivariant domain are additional data. In fact, the tuple (18) itself is commuting; a decomposition determined by a nearest commuting tuple can use its common eigenbasis and need not select the projection \(P_0\) in (17). The construction therefore must not be used to assert failure of that original nearest-point class.

The proven positive statement is the exact frozen orthogonality (4)–(8). To retain an intrinsic core Hamiltonian from the enlarged chart, a further argument must control the actual buffer curvature and mixed dynamics, impose a suitable geometric restriction, or retain a different core operator whose curvature includes those fields. The selected gap and the frozen column angle alone do not perform that step.
