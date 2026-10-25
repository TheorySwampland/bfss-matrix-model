# Approximate centralizer entropy

This note derives a direct orbit cover of a bounded-commutator class from the exact commuting-extension theorem. The construction adds one matrix at a time. Each addition uses one spectral pinching and two residual nets, so it never feeds a pinched curvature into another pinching estimate.

For a traceless Hermitian \(d\)-tuple, \(1\le d\le9\), of operator radius \(D\), either of the budgets

\[
\sum_{i<j}\|[B_i,B_j]\|_{\mathrm{HS}}^2\le vn,
\qquad\text{or}\qquad
\sum_{i<j}\|[B_i,B_j]\|_1\le sn
\tag{1}
\]

gives an internal simultaneous-\(SU(n)\)-orbit cover of unit maximum-operator width, with respective logarithmic cardinalities

\[
\boxed{
\begin{aligned}
\log M_{\mathrm{HS}}
&\le C_dn^2[1+\log(1+v)]
+d(n-1)\log(e+D),\\
\log M_{\mathrm{tr}}
&\le C_dn^2[1+\log(1+s)]
+d(n-1)\log(e+D).
\end{aligned}
}
\tag{2}
\]

Here \(\|\cdot\|_1\) is the unnormalized trace norm. The reference points may be chosen from any prescribed subset satisfying the displayed bounds. In particular, additional exact shell or algebraic restrictions remain true at the references.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The inputs are [Exact commuting extension cover](exact-commuting-extension-cover.md), the Hilbert–Schmidt first-pinch estimate in [Potential-sensitive pair cover](potential-sensitive-pair-cover.md), the trace-norm first-pinch estimate in [Trace commutator pair cover](trace-commutator-pair-cover.md), and [Spectral residual operator cover](spectral-residual-operator-cover.md). This note establishes their new composition and the actual-reference induction. It asserts no Hamiltonian estimate.

## Conditional class

Fix \(1\le q\le8\), an arbitrary Hermitian reference tuple \(A=(A_1,\ldots,A_q)\), and a constant \(R\ge0\). There is no bound on the amplitude or commutators of \(A\), and its components need not be traceless. Let \(\mathscr T\) be any collection of pairs \((X,B)\), where \(X\) is a Hermitian \(q\)-tuple and \(B\) is traceless Hermitian, satisfying

\[
\inf_{U\in SU(n)}\|UXU^*-A\|_{\max}\le R,
\qquad
\|B\|_{\mathrm{op}}\le D.
\tag{3}
\]

Suppose also that one of the cross-commutator budgets holds:

\[
\sum_{i=1}^q\|[B,X_i]\|_{\mathrm{HS}}^2\le vn,
\qquad\text{or}\qquad
\sum_{i=1}^q\|[B,X_i]\|_1\le sn.
\tag{4}
\]

Then the joint tuples \((X_1,\ldots,X_q,B)\) have internal unit-width orbit covers with

\[
\boxed{
\begin{aligned}
\log M_{\mathrm{HS}}
&\le C_{q,R}n^2[1+\log(1+v)]
+(n-1)\log(e+D),\\
\log M_{\mathrm{tr}}
&\le C_{q,R}n^2[1+\log(1+s)]
+(n-1)\log(e+D).
\end{aligned}
}
\tag{5}
\]

The constants in (5) are independent of the reference \(A\). The old coordinates \(X\) contribute no additional radius factor. No commutator bound among the components of \(X\) is required for this conditional statement.

## First pinching

For a Hermitian tuple \(E\), use the dyadic spectral profile

\[
J_\tau(E)=\sum_i\sum_{k\ge0}
\#\{\text{singular values of }E_i\text{ at least }2^k\tau\}.
\tag{6}
\]

Fix the numerical scales

\[
a=h=\frac1{16},
\qquad \tau=\frac1{64}.
\tag{7}
\]

For each source pair, first choose a gauge in which \(\|X-A\|_{\max}\le R\). Such a gauge exists because the group is compact. Both budgets in (4) are unchanged by this simultaneous conjugation.

Apply the appropriate first-pinch lemma with anchor \(B\), bin width \(h\), and the \(q\) matrices \(X_i\). For a suitable common offset, let \(\mathcal P\) be pinching onto the spectral bins of \(B\), and set

\[
X_i'=\mathcal P(X_i),
\qquad E_i=X_i-X_i'.
\tag{8}
\]

Let \(\widetilde B\) replace the eigenvalues of \(B\) by their bin midpoints. Restore its trace by setting

\[
B'=\widetilde B+
\frac{\operatorname{Tr}(B-\widetilde B)}n I.
\tag{9}
\]

Then

\[
[X_i',B']=0,
\qquad
\operatorname{Tr}B'=0,
\qquad
\|B-B'\|_{\mathrm{op}}\le h,
\qquad
\|B'\|_{\mathrm{op}}\le D+h.
\tag{10}
\]

In the Hilbert–Schmidt case, equation (3) of the first-pinch input gives

\[
J_\tau(E)
\le12nq\log\left[
1+\left(\frac{v}{q h^2\tau^2}\right)^{1/3}
\right]
\le C_qn[1+\log(1+v)].
\tag{11}
\]

In the trace-norm case, the trace first-pinch input gives

\[
J_\tau(E)
\le C_qn\log\left[
1+\sqrt{\frac{s}{h\tau}}
\right]
\le C_qn[1+\log(1+s)].
\tag{12}
\]

Only the existence of one offset controlling the whole residual tuple is used. Write \(L\) for the applicable upper bound in (11) or (12). The residual profile is invariant under simultaneous conjugation.

## First residual net

Pad the residual tuple by zero matrices to length nine if necessary. The spectral-profile covering theorem supplies a finite auxiliary net \(\{F_\alpha\}\) for all residuals with \(J_\tau(E)\le L\), such that

\[
\min_\alpha\|E-F_\alpha\|_{\max}\le2\tau<a,
\qquad
\log M_F\le18nL.
\tag{13}
\]

Discard any unused zero components of the centers. These auxiliary centers need not have zero trace and need not belong to the source class.

Select one \(F_\alpha\) for the residual in the current, \(A\)-aligned gauge. Equations (3), (8), and (13) give

\[
\|X'-(A-F_\alpha)\|_{\max}
\le R+a.
\tag{14}
\]

Thus \((X',B')\) is an exactly commuting extension of a tuple in a fixed-width neighborhood of the reference \(A-F_\alpha\). The amplitude of \(F_\alpha\) may be large. It creates no radius cost in (14), because the exact-extension theorem is uniform over its reference tuple.

## Exact extension and second residual net

For each fixed \(\alpha\), apply the exact commuting-extension theorem to (10) and (14), with neighborhood width \(R+a\), new-coordinate radius \(D+h\), and target joint width \(a\). It supplies auxiliary centers \((C_{\alpha j},D_{\alpha j})\) such that a suitable simultaneous gauge \(V\) satisfies

\[
\|VX'V^*-C_{\alpha j}\|_{\max}\le a,
\qquad
\|VB'V^*-D_{\alpha j}\|_{\mathrm{op}}\le a.
\tag{15}
\]

Uniformly in \(\alpha\), their count obeys

\[
\log M_{\mathrm{ex}}
\le C_{q,R}n^2+(n-1)\log(e+D).
\tag{16}
\]

The fixed numerical changes from \(D+h\) and the target scale \(a\) are absorbed in the first term. No assumption about the curvature or amplitude of \(A-F_\alpha\) is made.

The gauge in (15) may substantially rotate the residual. It is therefore not legitimate to keep the first residual center as its approximation in the new gauge. Instead, use the same spectral-profile theorem a second time. Since

\[
J_\tau(VEV^*)=J_\tau(E)\le L,
\tag{17}
\]

there is a center \(G_\gamma\) from another copy of the net in (13) for which \(\|VEV^*-G_\gamma\|_{\max}\le2\tau<a\). Consequently the original joint tuple, in the combined gauge, lies within \(2a\) of

\[
\bigl(C_{\alpha j}+G_\gamma,\ D_{\alpha j}\bigr):
\qquad
\begin{cases}
\|VXV^*-(C_{\alpha j}+G_\gamma)\|_{\max}\le2a,\\
\|VBV^*-D_{\alpha j}\|_{\mathrm{op}}\le a+h=2a.
\end{cases}
\tag{18}
\]

The number of these auxiliary joint centers has logarithm at most

\[
36nL+C_{q,R}n^2+(n-1)\log(e+D).
\tag{19}
\]

There is no remaining operator-radius bound on the residual in this argument. Both copies of its net are paid solely through its spectral profile.

## Actual reference selection

The choices of the first gauge, bin offset, net label, and second gauge may be made separately for every source pair. No continuous selection is required. Retain the original source pair as a tag throughout these choices.

Assign every source pair to one auxiliary orbit neighborhood in (18). From each occupied neighborhood choose one original tagged source pair. Any two pairs assigned to the same neighborhood differ, after composing their selected gauges, by at most \(4a=1/4\) in joint maximum operator norm. Thus the selected actual pairs give an internal unit-width orbit cover, with ample unused radius margin. This works even if \(\mathscr T\) is not invariant under conjugation or is not closed.

The gauges can be taken in \(SU(n)\): multiplying a unitary by a scalar phase does not change its conjugation action. Substituting (11) or (12) into (19) proves the two conditional estimates (5).

## Coordinate induction

Let \(\mathscr S\) be any collection of traceless Hermitian \(d\)-tuples satisfying one budget in (1) and \(\max_i\|B_i\|_{\mathrm{op}}\le D\). Let \(\pi_q\mathscr S\) denote its projection onto the first \(q\) coordinates. All references at stage \(q\) will be chosen from \(\pi_q\mathscr S\).

For the first coordinate, diagonalization and a volumetric net in the tracefree diagonal space give an internal unit-width orbit cover with

\[
\log M_1\le(n-1)\log(e+D)+Cn.
\tag{20}
\]

The tracefree diagonal space has dimension \(n-1\) and maximum-norm radius at most \(D\). One may first use an auxiliary net of width \(1/2\), then recenter occupied orbit neighborhoods at actual first-coordinate source points. No unitary net is needed.

Suppose an actual-reference unit-width cover of \(\pi_q\mathscr S\) has been constructed. Partition \(\pi_{q+1}\mathscr S\) according to a covering reference \(A\) of its first \(q\) coordinates. Within each part, the first condition in (3) holds with \(R=1\). The original total curvature bound implies the appropriate cross-budget (4) for the new coordinate \(B_{q+1}\), with the same \(v\) or \(s\).

Apply (5) to each such part. It gives a cover of that part by actual \((q+1)\)-coordinate source points. Taking their union preserves the unit width and yields

\[
\begin{aligned}
\log M_{q+1}^{\mathrm{HS}}
&\le\log M_q^{\mathrm{HS}}
+C_qn^2[1+\log(1+v)]
+(n-1)\log(e+D),\\
\log M_{q+1}^{\mathrm{tr}}
&\le\log M_q^{\mathrm{tr}}
+C_qn^2[1+\log(1+s)]
+(n-1)\log(e+D).
\end{aligned}
\tag{21}
\]

At the next stage, the source is again an actual prefix of the original tuple. Its cross-commutator budget is therefore the original one. The earlier approximate centers are used only as references in (3); no commutator estimate is transferred from a source to a reference by an ordinary operator perturbation.

Summing (21) for \(q=1,\ldots,d-1\), starting from (20), proves (2). At the last stage, \(\pi_d\mathscr S=\mathscr S\), so all final centers belong to the prescribed full source set. For \(d=1\), equation (20) already gives the result. For \(n=1\), every traceless tuple is zero.

## Relation to the earlier obstruction

The failure of ordinary profile iteration in [Logarithmic curvature pinching obstruction](log-curvature-pinching-obstruction.md) is respected throughout. The tuple \(X'\) in (8) may have large internal commutators. The exact-extension theorem uses only \([X_i',B']=0\) and the neighborhood condition (14), so none of those internal commutators is estimated or discarded.

The two residual nets have different roles. The first converts a source neighborhood of \(A\) into a fixed-width neighborhood of one reference \(A-F_\alpha\). The second pays for the rotation of the residual during the exact-extension gauge. Omitting the second net would leave an uncontrolled change of frame.

In particular, this argument proves direct entropy bounds without constructing a uniformly narrow commuting tube for the entire tuple, and without proving that one commuting decomposition has a uniformly bounded residual profile. The earlier polynomial commuting-tube estimate remains valid, but its \(n^2\log n\) cost is not used in (2).
