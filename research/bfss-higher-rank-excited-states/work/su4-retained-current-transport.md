# SU(4) retained current transport

Date: 2026-10-20. Batch: 068. Status: exact transport of a physical scalar current through the actual global full-fast Schur reduction, with quantitative control of the physical-cutoff/fast-projection correction. A homogeneous invariant conic cutoff gives two form weights and three Hilbert weights for its transported-cutoff error; extraction by the original source improves the relevant error to a \(5/2\)-gain source map. The complete child current remains in the principal expression. No global selected threshold inverse is asserted. The unit [entry](../ENTRY.md) was reread in full.

The construction uses the actual [physical partition Feshbach assembly](su4-physical-partition-feshbach.md). In particular its fast projection precedes every finite child restriction, its row domains are the padded minimal physical form domains, and its connection contains the bounded coercive pieces as well as the homogeneous slow pieces. The source is the original flattened physical source, with the complete child, spectator, and finite probe coordinates described in [inherited return Gram](su4-inherited-return-gram.md). These deductions await independent review.

## Actual Schur graph

Use the notation

$$
\mathbb H_\chi-z=
\begin{pmatrix}
A(z)&B\\
B^*&D_{\rm f}-z
\end{pmatrix},
\qquad
R_{\rm f}(z)=(D_{\rm f}-z)^{-1},
\qquad
\mathcal V(z)=-R_{\rm f}(z)B^*,
\tag{1}
$$

$$
\mathcal S(z)=A(z)-BR_{\rm f}(z)B^*,
\qquad
\mathcal D(z)=\binom1{\mathcal V(z)},
\qquad
\mathcal I=\binom10.
\tag{2}
$$

Here \(\mathsf P,\mathsf Q\) are the complete retained and fast projections. The symbols \(\mathscr V_{\rm p},\mathscr V_{\rm q}\) below denote their actual form graphs; \(\mathcal Y_{\rm p}\) denotes the retained form dual. A subscript \(a\) means multiplication by the fixed polynomial slow weight of order \(a\). The equivalent softened weights and the physical weight on coercive rows are those of the global construction.

Besides the established weighted form bounds, the genuine fast gap gives

$$
\boxed{
\mathcal V(z):
\mathscr V_{{\rm p},a}
\longrightarrow
\mathscr V_{{\rm q},a}\cap\mathscr H_{{\rm q},a+1/2}.
}
\tag{3}
$$

Indeed \(B^*:\mathscr V_{{\rm p},a}\to\mathscr V_{{\rm q},-a}^*\) is the actual cross form. The weighted inverse sends this dual into the fast form graph, and the inequality \(\mathfrak h_\chi[w]\ge c\|\rho^{1/2}w\|^2\) on \(\mathsf Q\) gives the additional half Hilbert weight. This does not give an extra half form weight for a general form-dual forcing. All constants are uniform for \(z\) in the fixed neighborhood below the fast gap.

## Physical scalar and its fast value

Let \(c\) be a real smooth physical scalar multiplier, and let \(C\) act by that same physical multiplier in every row. Consequently \(C\) commutes with the physical coherence projection \(P_\chi\). Its commutator with the covariant charge is exactly the physical scalar product rule: there is no additional commutator between \(C\) and the matrix connection.

The estimate below concerns the homogeneous invariant conic part of a cutoff. On a padded exterior normal row, use its actual slow variables \(b\) and full off-block fast variable \(Y\), with \(|Y|\le K\) and slow radius \(r\asymp\rho\). Suppose

$$
\begin{aligned}
c_a(b,0)&=c_{0,a}(b),&
\partial_Yc_a(b,0)&=0,\\
|c_a(b,Y)-c_{0,a}(b)|&\le C r^{-2}|Y|^2,&
|\nabla(c_a-c_{0,a})|&\le C_K r^{-2}.
\end{aligned}
\tag{4}
$$

The derivatives in the last inequality are physical first derivatives after the actual coordinate pullback. These are the bounds for smooth homogeneous physical radius and ratio cuts on the admitted normalized shape set. The vanishing first normal derivative follows from the block-center gauge group: it fixes the block-diagonal base and has no invariant linear functional on an off-block normal fiber. Homogeneity supplies the two inverse powers in the second normal derivative. No positive child eigenspace is used in this argument.

The constants depend on the fixed conic aperture. For a cut on \(\rho_3/(\varepsilon r)\), no uniformity as \(\varepsilon\downarrow0\), or absorption of its inverse-aperture derivative loss, is asserted.

The condition in (4) is recorded explicitly because bounded fixed-fast gates are not homogeneous conic cuts. Their currents remain in the original global operator. A gate can be included in this estimate only after its actual fixed-fast collar estimate is supplied; its bounded derivative is not called \(O(r^{-1})\).

Let \(C_0\) act on a normal row by the fast-constant multiplier \(c_{0,a}\). On a core or coercive row choose \(C_0=C\). Thus \(C_0\) commutes with \(\mathsf P,\mathsf Q\). Put

$$
T=C-C_0,
\qquad
c_{\rm p}=C_0|_{\mathsf P\mathscr H}.
\tag{5}
$$

The actual normalized fast vacuum \(J_a\) has the uniform moment

$$
\bigl\||Y|^2J_a f\bigr\|
\le C r^{-1}\|f\|.
\tag{6}
$$

It follows by rescaling the full Gaussian with frequencies comparable to \(r\); the normalized compact fast cutoff contributes its already retained rapidly decreasing tail. The bound is uniform on the complete retained child fiber. It does not require a child moment or energy restriction.

Equations (4) and (6), followed by adjunction, give the Hilbert bounds

$$
\boxed{
\mathsf P T\mathsf P:
\mathscr H_{{\rm p},a}\to\mathscr H_{{\rm p},a+3},
\qquad
\mathsf P T\mathsf Q:
\mathscr H_{{\rm q},a}\to\mathscr H_{{\rm p},a+3}.
}
\tag{7}
$$

For example \(\|T J_a f\|\le C r^{-3}\|f\|\), so the norm of \(J_a^*T\) has the same gain. This is a Gaussian estimate for the genuine full fast projection, not for \(1-U_eU_e^*\).

A different estimate is useful on form graphs:

$$
\boxed{
\mathsf P T\mathsf P:
\mathscr V_{{\rm p},a}\to\mathscr V_{{\rm p},a+2},
\qquad
\mathsf P T\mathsf Q:
\mathscr V_{{\rm q},a}\to\mathscr V_{{\rm p},a+2}.
}
\tag{8}
$$

On the fixed-width row, both \(T\) and its physical first derivatives are \(O(r^{-2})\). The charge product rule therefore bounds \(T\) between the stated form graphs. The off-diagonal connection term also satisfies this estimate: it is bounded, and the difference of the row values of \(T\) is \(O(\rho^{-2})\) on each intersection. Apply the already established bounded weighted form projections \(\mathsf P,\mathsf Q\). This proof deliberately uses only two form weights. The stronger Hilbert bound (7) does not automatically improve (8).

## Exact current identity

Define the transported right cutoff and its reflection by

$$
C_{\rm R}(z)=\mathcal I^*C\mathcal D(z)
=\mathsf P C\mathsf P+\mathsf P C\mathsf Q\,\mathcal V(z),
\qquad
C_{\rm L}(z)=C_{\rm R}^{\sharp}(z).
\tag{9}
$$

As usual \(X^\sharp(z)=X(\bar z)^*\). The right cutoff acts on the retained form graph; its reflected left cutoff has the corresponding dual action. In particular no unfiltered Hilbert boundedness of \(\mathcal V\) is required.

The two exact Schur identities \((\mathbb H_\chi-z)\mathcal D=\mathcal I\mathcal S\) and \(\mathcal D^\sharp(\mathbb H_\chi-z)=\mathcal S\mathcal I^*\) imply

$$
\boxed{
\mathcal D^\sharp[\mathbb H_\chi,C]\mathcal D
=\mathcal S C_{\rm R}-C_{\rm R}^\sharp\mathcal S.
}
\tag{10}
$$

This is an identity of actual forms, first on the common core and then on the weighted graph placements for which the factors act. It needs neither \([\mathsf P,C]=0\) nor a replacement of the physical cutoff by a common-center scalar.

Set

$$
E_c(z)=C_{\rm R}(z)-c_{\rm p}
=\mathsf P T\mathsf P+\mathsf P T\mathsf Q\,\mathcal V(z).
\tag{11}
$$

Equations (3), (7), and (8) prove the quantitative statement

$$
\boxed{
E_c(z):
\mathscr V_{{\rm p},a}
\longrightarrow
\mathscr V_{{\rm p},a+2}
\cap\mathscr H_{{\rm p},a+3}.
}
\tag{12}
$$

The second term in (11) has the still stronger Hilbert gain \(7/2\); the diagonal mean in the first term limits the displayed Hilbert gain to three.

Thus the complete retained current satisfies

$$
\boxed{
\mathcal D^\sharp[\mathbb H_\chi,C]\mathcal D
-[\mathcal S,c_{\rm p}]
=\mathcal S E_c-E_c^\sharp\mathcal S.
}
\tag{13}
$$

All principal complete-child currents remain in the first term on either side. Formula (13) isolates only the error caused by transporting a physical scalar through a noncommuting full-fast projection. For a homogeneous retained solution \(\mathcal Sf=0\), its right error \(\mathcal S E_cf\) lies in \(\mathcal Y_{{\rm p},a+2}\) when \(f\in\mathscr V_{{\rm p},a}\). At the critical input \(a=-1\), this is a weight-one source. It is not, by itself, a strict compactness margin in the full form graph.

## Original source extraction

Let \(\mathcal A\) be the original physical source, with its actual weighted source spaces \(\mathscr X_a\), so

$$
\mathcal A_\chi=\mathsf U_\chi\mathcal A,
\qquad
a=\mathsf P\mathcal A_\chi,\qquad
d=\mathsf Q\mathcal A_\chi,
\qquad
j=a-BR_{\rm f}d.
\tag{14}
$$

Here \(a,d\) are source columns, distinct from the scalar weight index. The natural weighted Hilbert bounds of the original cut columns give \(a,d:\mathscr X_b\to\mathscr H_b\) for every fixed weight used below. This assertion is not made for an arbitrary polar change of source variables.

The reflected extracted column is exactly

$$
j^\sharp=a^*+d^*\mathcal V.
\tag{15}
$$

Applying (15) to (12) gives a stronger conclusion than the bare form estimate:

$$
\boxed{
j^\sharp(z)E_c(z):
\mathscr V_{{\rm p},b}
\longrightarrow\mathscr X_{b+5/2}.
}
\tag{16}
$$

Indeed \(a^*E_c\) has Hilbert gain three. For the other term first use \(E_c:\mathscr V_{{\rm p},b}\to\mathscr V_{{\rm p},b+2}\), then (3), and finally the weighted Hilbert extraction \(d^*\). This gives gain \(2+1/2\), with no decay assumption on \(d\).

The exact metric

$$
M_d(z)=1+d^*R_{\rm f}(z)d
\tag{17}
$$

is retained. Its weighted inverse, equivalently the fast-reference Woodbury expression, preserves every fixed source weight here; the actual-source estimates are recorded in [coherent regular response](su4-coherent-regular-response.md). Hence (16) remains true with \(M_d^{-1}\) leftmost. Reflection gives the opposite source placement. This is a \(5/2\)-gain estimate in an original extracted source slot, including every cross Gram and persistent spectator coordinate.

For clarity, the exact reference form is \(\mathcal S_{\mathcal A}=\mathcal S+jM_d^{-1}j^\sharp\). Wherever its selected inverse \(G=\mathcal S_{\mathcal A}^{-1}\) has the displayed actions, put

$$
\mathcal B=j^\sharp G j,\qquad
\mathcal K_c=j^\sharp E_cG j.
\tag{18}
$$

Multiplying (13) on both sides by the actual reference factors gives

$$
\boxed{
\begin{aligned}
j^\sharp G\bigl(
\mathcal D^\sharp[\mathbb H_\chi,C]\mathcal D-[\mathcal S,c_{\rm p}]
\bigr)G j
={}&(1-\mathcal B M_d^{-1})\mathcal K_c\\
&-\mathcal K_c^\sharp(1-M_d^{-1}\mathcal B).
\end{aligned}
}
\tag{19}
$$

This follows from \(G\mathcal S=1-GjM_d^{-1}j^\sharp\) and its reverse identity. It neither divides out a small source Gram mode nor asserts that \(Gj\) already acts on every negatively weighted source. The new estimate in (16) concerns the explicit extracted correction in (19), independently of that outstanding boundary action.

## Remaining complete-child current

The propagated \(31\) field

$$
J_0[H_3+T_y,\chi]Q_dG_{3,y}
\bigl(B_3c-\sqrt\gamma F_{3,y}f\bigr)
\tag{20}
$$

is not replaced by a fast source in this argument. Its dressing difference, original scalar amplitude, and complete source Gram remain as in [complete child Schur lift](su4-complete-child-schur-lift.md). The operator \(Q_d\) is not the \(\mathsf Q\) used in (1)–(19).

The present result instead supplies a current identity for the one actual global retained operator and pays its physical-cutoff/fast-projection correction in the original extracted source slot. It permits a complete physical current estimate to be transported without differentiating a propagated finite-leaf complement or assuming that its whole complement is gapped.

The global selected Fredholm estimate still requires a principal estimate for the remaining complete-child current, with actual point subtraction and the exact allowed energy factors. Neither (12) nor (16) supplies that estimate. Fixed-fast and coercive cutoff currents outside the homogeneous class (4) also retain their original physical support and bounds. No negative-weight kernel is declared an unweighted eigenvector.
