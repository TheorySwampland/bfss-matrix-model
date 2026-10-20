# SU(4) complete child Schur lift

Date: 2026-10-20. Batch: 067. Status: an exact spectator lift of the already constructed SU(3) symmetric return, with its complete physical reconstruction and all persistent finite child coordinates. It supplies an actual inner interaction to retain on a deep face. The local parameter estimates are confined to the previously solved child-energy chart. A propagated complementary current remains explicit; neither the local lift nor the new deep-continuum bound proves the global SU(4) selected inverse. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

The input is the exact [smooth opening return](smooth-opening-return-elimination.md), with the completed physical interpretation in [SU(3) continuous threshold inverse](su3-positive-threshold-continuous-resolvent.md). The actual outer row is [deep child return source](su4-deep-child-return-source.md). The complete-coarse cutoff issue is isolated in [supported coherent row](su4-supported-coherent-row.md) and [full coarse polar Gram](su4-full-coarse-polar-gram.md). The new uniform continuous-child estimate used at the end is [complete-band continuum localization](su3-complete-band-continuum-localization.md).

## Exact child pencil

Fix one of the already solved positive child-energy neighborhoods, centered at a positive SU(2) point energy \(e\). Every opening channel and eigenspace multiplicity belonging to that neighborhood is retained. Write its actual fixed SU(3) reference as

$$
h_3=H_3+C_3C_3^*,
\qquad C_3=(\sqrt\gamma I,B_3),
\qquad G_3(\lambda)=(h_3-\lambda)^{-1}.
\tag{1}
$$

The finite column \(B_3\) is the original finite reference correction for this chart. No inverse of its finite return block is assumed. Define

$$
\begin{aligned}
D_3(\lambda)&=e+T_x+\gamma-\lambda,\\
A_3(\lambda)&=\operatorname{diag}(D_3(\lambda)^{1/2},1),\\
M_3(\lambda)&=1-C_3^*G_3(\lambda)C_3,\\
\mathcal L_3(\lambda)&=A_3(\lambda)M_3(\lambda)A_3(\lambda).
\end{aligned}
\tag{2}
$$

For several openings, \(e+T_x\) denotes their full diagonal kinetic operator. The massive powers use the fixed holomorphic branch. The proved inner return is exactly

$$
\boxed{
\mathcal L_3(\lambda)=
\begin{pmatrix}
e+T_x-\lambda+V_3(\lambda)&b_3(\lambda)\\
b_3^\sharp(\lambda)&a_3(\lambda)
\end{pmatrix},
}
\tag{3}
$$

where \(X^\sharp(\lambda)=X(\bar\lambda)^*\), and

$$
\begin{aligned}
V_3&=\gamma\bigl[C_0+P_3^\sharp F_3-F_3^\sharp G_3F_3\bigr],\\
P_3&=J_{3,d}D_3^{-1/2},
\qquad F_3=E_3D_3^{-1/2},\\
b_3&=-\sqrt\gamma\bigl[P_3^\sharp B_3-F_3^\sharp G_3B_3\bigr],\\
a_3&=1-B_3^*G_3B_3.
\end{aligned}
\tag{4}
$$

The original collar operator \(C_0\), its reflected expression, and every Gram term remain as in the child return. In particular the local Hermitian part of (3) is not obtained by discarding the collar commutator. The physical source identity is
\[
(h_3-\lambda)J_{3,d}=I D_3+E_3.
\]
After normalization, the established maps are

$$
P_3:L^2_a\to\mathcal D_{3,a},
\qquad
F_3:L^2_a\to\mathcal Y_{3,a+5/2},
\tag{5}
$$

uniformly on this fixed child-energy chart. These are full inner physical form maps. The complete child continuum occurs in \(G_3\), and no eigenfunction expansion of that continuum has been made.

For nonreal \(\lambda\), the exact inverse relation is

$$
\boxed{
\mathcal L_3(\lambda)^{-1}
=A_3(\lambda)^{-1}
\bigl[1+C_3^*(H_3-\lambda)^{-1}C_3\bigr]
A_3(\lambda)^{-1}.
}
\tag{6}
$$

Thus (3) retains the actual full child dynamics. Its kernel at a real parameter is not removed by calling \(V_3\) a short-range interaction; the physical pole and border conventions are those of the solved child return.

## Spectator lift and domain

Let \(T_y=-\Delta_y/2\) be the complete outer free kinetic operator. All inner operators act on their original inner Hilbert spaces and commute with \(T_y\). In the Fourier representation of \(y\), define the lift by the literal substitution

$$
\lambda=z-|p_y|^2/2.
\tag{7}
$$

The global algebraic objects
\[
G_{3,y}(z)=(h_3+T_y-z)^{-1},
\qquad
M_{3,y}(z)=1-C_3^*G_{3,y}(z)C_3
\]
are defined for nonreal \(z\), with the spectator identities on \(C_3\). If the source penalty is chosen above the fixed parent energy window, the massive factor is

$$
A_{3,y}(z)
=\operatorname{diag}\bigl((e+T_x+T_y+\gamma-z)^{1/2},1\bigr).
\tag{8}
$$

Fiberwise multiplication gives the exact form pencil

$$
\boxed{
\mathcal L_{3,y}(z)
=A_{3,y}(z)M_{3,y}(z)A_{3,y}(z),
}
\tag{9}
$$

and the nonreal inverse identity

$$
\boxed{
\mathcal L_{3,y}(z)^{-1}
=A_{3,y}(z)^{-1}
\bigl[1+C_3^*(H_3+T_y-z)^{-1}C_3\bigr]
A_{3,y}(z)^{-1}.
}
\tag{10}
$$

These identities first hold on the common graph core and then as the indicated closed forms and inverse maps. The source form domain of \(A_{3,y}\) is the complete opening \(H^1_{x,y}\) plus \(\mathbb C^{m_3}\otimes L^2_y\). The finite inner coordinate is therefore an infinite-dimensional parent product coordinate. It must not be replaced by a finite parent border or by a constant invertible matrix. Its actual diagonal is \(a_3(z-T_y)\), and its cross entries retain their full spectator dependence.

On fibers whose inner parameter belongs to the fixed solved chart, (9) is precisely

$$
\begin{pmatrix}
e+T_x+T_y-z+V_3(z-T_y)&b_3(z-T_y)\\
b_3^\sharp(z-T_y)&a_3(z-T_y)
\end{pmatrix}.
\tag{11}
$$

The known inner bounded order-zero interaction gives the corresponding local closed realization and selected boundary interpretation. Equation (10), rather than a separate choice of a homogeneous fine solution, fixes the complete-child selection.

No uniform boundary estimate for every shifted parameter \(z-|p_y|^2/2\) is inferred from one local child-energy theorem. In particular, (11) is not asserted to supply a uniform zero-child-energy estimate or a high-negative-parameter estimate without their separate inputs. The complete-band theorem below controls the actual continuous resolvent in the required half-plane; it is a different statement from a uniform weighted derivative calculus for every coefficient of (11).

Likewise, the notation \(V_3(z-T_y)\) is functional calculus in the spectator energy, not multiplication in \(y\). A physical cone cutoff does not commute with it. A sharp spectator spectral restriction used to inspect a fiber also carries no automatic polynomial \(y\)-weight bound. Any subsequent physical gluing must keep these operators in their original order.

## Deep interaction and comparable source

Equation (11) is a concrete way to retain an actual inner interaction in a common fine kinetic description. The complete \(V_3(z-T_y)\), both finite cross entries, and \(a_3(z-T_y)\) stay in the deep face principal. They are not assigned an outer decay rate when \(|x|\ll|y|\).

On an actual comparable support \(|x|\asymp|y|\), the local source estimate (5) can be converted to a total-radius source estimate in the admitted graph placements: the physical child radius on the cut positive-leaf output is comparable with \(|x|\), and hence with \(\langle x,y\rangle\). The fixed fast and massive inverses retain their proved separated radial tails. This is the same source-placement issue as in the earlier complete-child conic comparison.

This observation applies to the original local source factors and to their reflected adjoints with the cone in the actual input or output slot. It does not assign conic support to \(G_{3,y}\), to \(V_3(z-T_y)\), or to a spectator spectral multiplier. In particular, the feedback term \(F_3^\sharp G_{3,y}F_3\) must retain both source factors and the intervening complete product inverse. Its cross terms with a deep source are part of the remaining gluing problem, rather than a consequence of the local radius comparison.

## Exact propagated complementary field

The useful consequence of the child pencil concerns the propagated response, not merely the original source range. For a child source \(q\), set on the nonreal graph domain

$$
\binom fc
=\mathcal L_3(\lambda)^{-1}A_3(\lambda)q.
\tag{12}
$$

The exact reconstruction identity is

$$
\boxed{
(H_3-\lambda)^{-1}C_3q
=\sqrt\gamma P_3(\lambda)f
+G_3(\lambda)\bigl(B_3c-\sqrt\gamma F_3(\lambda)f\bigr).
}
\tag{13}
$$

Indeed \(G_3C_3A_3=(\sqrt\gamma[P_3-G_3F_3],G_3B_3)\), and \(A_3\mathcal L_3^{-1}A_3=M_3^{-1}\). Formula (13) lifts fiberwise to the complete spectator and keeps its selected boundary meaning wherever the displayed maps are admitted. The regular physical source is exactly

$$
\mathfrak f_3=B_3c-\sqrt\gamma F_3f.
\tag{14}
$$

On a padded common fine plateau, write the actual inner dressing as \(U_d=U+V\), with
\[
U^*U_d=1.
\]
Here the genuine fast complement was constructed before restricting to the whole positive leaf. Define the oblique operator on this plateau

$$
Q_d=1-U_dU^*,
\qquad Q_dU_d=0.
\tag{15}
$$

It is neither the orthogonal finite-leaf complement nor a global gapped projection. The supported cut versions require their own cutoff terms outside the plateau.

Keep the actual dressing difference
\[
\Delta P_3=P_3-U_dD_3^{-1/2}.
\]
Equation (13) then gives the unconditional local propagated identity

$$
\boxed{
Q_d(H_3-\lambda)^{-1}C_3q
=\sqrt\gamma Q_d\Delta P_3f
+Q_dG_3(\lambda)\mathfrak f_3.
}
\tag{16}
$$

If the chosen child opening dressing in (13) is realized by this same actual \(U_d\), then \(\Delta P_3=0\). If two differently recut or normalized dressings are used, their explicit difference remains on the right side of (16); their names alone do not identify them. The finite inner core and every collar difference remain in \(F_3\) or in that stated difference.

For the outer row, the raw source is \(G_\chi=J_0[H_3+T_y,\chi]\). After an actual coherent cancellation has removed its common dressed fine component on the overlap, the complementary part to be controlled is therefore

$$
\boxed{
J_0[H_3+T_y,\chi]\,
Q_d\,G_{3,y}(z)
\bigl(B_3c-\sqrt\gamma F_{3,y}(z)f\bigr).
}
\tag{17}
$$

This is the remaining propagated regular field, together with the exact term \(\sqrt\gamma J_0[L_c,\chi]Q_d\Delta P_{3,y}f\) when the dressings have not been identified. The condition \(Q_dC_3\) small does not estimate (17). The actual complete resolvent lies between the cutoff current and the source.

The same point is visible without choosing the oblique form. The exact supported-row calculation leaves
\[
\bigl(F_cE_{\rm cut}+I_c[L_c,E_{\rm cut}]\bigr)
(L_c-z)^{-1}C_3,
\qquad L_c=H_3+T_y,
\]
where \(E_{\rm cut}\) is the original scalar coarse cutoff minus the supported partial-rotation coefficient. A derivative of a finite-leaf projection cannot be estimated as if that projection's complement had the genuine fast gap. Formula (17) is a useful decomposition of the propagated obstruction after the common dressed contribution has actually been matched; it does not itself perform that matching.

## Available deep continuous estimate

Let \(Q_M\) remove all actual \(H_3\) point eigenspaces in the fixed complete band specified by the [complete-band continuum theorem](su3-complete-band-continuum-localization.md), including the ground space. Put \(\rho_3=\langle X_3\rangle\), \(r=\langle y\rangle\), and let \(m\) be a norm-one multiplication operator supported in \(\rho_3\le\varepsilon r\). For \(\operatorname{Re}z\le M+b\), that theorem proves

$$
\|\rho_3^{-1}Q_M(H_3+T_y-z)^{-1}Q_M\rho_3^{-1}\|
\le\widetilde C_M.
\tag{18}
$$

Hence, with the displayed factor order preserved,

$$
\boxed{
\begin{aligned}
\|r^{-1}mQ_M(H_3+T_y-z)^{-1}Q_Mm^*r^{-1}\|
&\le\widetilde C_M\varepsilon^2,\\
\|r^{-1}mQ_M(H_3+T_y-z)^{-1}Q_M\rho_3^{-1}\|
&\le\widetilde C_M\varepsilon.
\end{aligned}
}
\tag{19}
$$

Both inequalities are immediate from \(\|r^{-1}m\rho_3\|\le\varepsilon\); no projection is moved through \(m\). Equation (19) is the actual deep continuous return compression, with no child spectral cutoff and no replacement of the continuum by finitely many states. The actual removed point channels remain separate.

The same theorem gives a narrow-energy uncertainty estimate with actual spatial leakage retained. This can support a future global a priori Fredholm argument. Neither version controls the derivative of the deep cutoff. For a transition on the scale \(\rho_3/(\varepsilon r)\), an inner derivative can cost \((\varepsilon r)^{-1}\); one may not declare it absorbed by the factor \(\varepsilon\) in (19). In particular (19) is not a proof that (17), or the full commutator \([L_c,E_{\rm cut}]\), has the required positive source-weight margin.

## Frozen conclusion

Equations (9)–(16) supply an actual complete-child face pencil and its propagated physical decomposition. They preserve the exact inner interaction and every persistent finite child coordinate. Equations (18)–(19) add a quantitative small deep-continuum compression from the accepted zero-uniform child theorem.

The missing global statement remains specific: bound or retain (17) and the exact row's corresponding Gram/current terms in one coherent physical operator, with a selected inverse or Fredholm estimate on its full graph domain. The supported rotations and local polar identities do not supply this estimate, and the finite common-leaf angular comparator does not replace it. No global SU(4) threshold inverse or kernel-to-\(L^2\) conclusion is claimed here.
