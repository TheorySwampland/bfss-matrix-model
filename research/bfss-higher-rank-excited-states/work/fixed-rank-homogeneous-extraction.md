# Fixed-rank homogeneous extraction

Date: 2026-10-20. Batch: 063. Status: an actual homogeneous extraction theorem on the complete physical charge-form domain at every fixed rank. It controls retained coefficients, fast complements, bulk charge defects, and omitted mass by the parent charge norm after removing only the zero eigenspace. It does not use an eigenvector equation, an energy cutoff, or a child spectral truncation. The [ENTRY](../ENTRY.md) was read in full. The new deduction awaits independent review.

The inputs are the [fixed-rank cluster cover](fixed-rank-cluster-cover.md), [real vacuum reduction](fixed-rank-vacuum-reduction.md), [retained supercharge estimate](fixed-rank-retained-supercharge.md), the actual complementary form estimate in [eigenvector complement](fixed-rank-eigenvector-complement.md), equation (8), and the ground-shift Hardy theorem in [all-rank zero Green](all-rank-zero-green.md). Only the raw form estimate in the fourth input is used; its subsequent eigenvector reconstruction is not used. This extends the extraction part of [SU(3) homogeneous extraction](su3-homogeneous-extraction.md) to arbitrary proper partitions and addresses bounded-gradient coercive cutoff collars explicitly.

## Result

Fix \(n<\infty\), one physical real supercharge \(Q\), and

$$
H=H_n=Q^2,\qquad
\rho=\langle X\rangle,\qquad
P_0=1-\Pi_0(H),\qquad
\mathcal Q=D(Q).
\tag{1}
$$

The previously proved ground-shift Hardy estimate gives

$$
\|\rho^{-1}v\|\le C_n\|Qv\|,
\qquad v\in\mathcal Q\cap P_0\mathcal H.
\tag{2}
$$

Choose a finite padded physical cluster cover with a sufficiently large fixed exterior onset. A channel label \(a\) includes its proper partition, a normalized center-shape patch, and a coordinate patch. Its exact normalized real fast embedding is \(J_a\), including the density, gauge reconstruction, Clifford convention, and compact fast cutoff. Put

$$
\begin{gathered}
L_a=J_a^*\tau_a,\qquad
f_a=L_av,\qquad
g_a=(1-J_aJ_a^*)\tau_av,\\
S_a^2=K_a
=\sum_{G\in\mathcal P_a}H_{|G|}^{\rm phys}+T_{C_a},
\qquad T_{C_a}=-\tfrac12\Delta_{C_a},
\qquad r_a=|C_a|\asymp\rho.
\end{gathered}
\tag{3}
$$

Singleton internal operators vanish. Every nontrivial child is the complete physical operator, with its entire continuum and point spectrum. The cone restriction is geometric and is not a projection onto low internal energy.

The fixed finite family can be chosen with \(\sum_a\tau_a^2\le1\). Its omitted scalar pieces consist of a compact interior piece and pieces in coercive regions. All maps and norms below are transported by the actual local coordinate unitaries; a fast complementary vector is extended with its zero boundary trace.

There is an exact charge equation

$$
S_af_a=L_aQv+F_a^{\rm b}v+N_av,
\qquad
N_av=J_a^*[Q,\tau_a]v.
\tag{4}
$$

Here \(N_a\) is the entire ordinary physical cutoff source. Define the bulk term by the uncut charge blocks in (8) below, rather than by assigning an additional radius weight to \(N_a\). Then

$$
\boxed{
\sum_a\left(
\|S_af_a\|^2+\|r_a^{-1}f_a\|^2
+\|Qg_a\|^2+\|r_a^{1/2}g_a\|^2
+\|r_a^{3/2}F_a^{\rm b}v\|^2+\|N_av\|^2
\right)
\le C_n\|Qv\|^2 .
}
\tag{5}
$$

The same estimate holds for the finite number of padded extractions needed by these cutoffs. In particular,

$$
\sum_a\|\mathbf1_{r_a>R}r_aF_a^{\rm b}v\|^2
\le C_nR^{-1}\|Qv\|^2.
\tag{6}
$$

Let \(\mathcal L v=(L_av)_a\) and \(\mathcal M=(1-\mathcal L^*\mathcal L)^{1/2}\). The complete cover also satisfies

$$
\boxed{\quad
\|\mathcal Mv\|^2
=\|v\|^2-\sum_a\|L_av\|^2
\le C_n\|Qv\|^2 .
\quad}
\tag{7}
$$

All statements apply to arbitrary \(v\in\mathcal Q\cap P_0\mathcal H\). The projection \(P_0\) removes only the actual parent zero modes; positive parent atoms remain. Constants can depend on the fixed rank and the selected geometric margins.

## Raw charge block

Suppress the chart index. On an annulus \(r\asymp R\), write \(P=JJ^*\) and

$$
\Delta=J^*QJ-S,\qquad
B=(1-P)QJ,\qquad
U=J^*Q(1-P).
\tag{8}
$$

The actual unfiltered estimates are

$$
\begin{aligned}
\|\Delta f\|
&\le C\left(R^{-3}\|Sf\|+R^{-5/2}\|f\|\right),\\
\|Bf\|
&\le C\left(R^{-3/2}\|Sf\|+R^{-1}\|f\|\right),\\
\|Ug\|
&\le C\left(R^{-3/2}\|Qg\|+R^{-1}\|g\|\right),\\
\|Qg\|^2&\ge cR\|g\|^2,
\qquad g=(1-P)g .
\end{aligned}
\tag{9}
$$

The first line is the retained estimate already proved for arbitrary fixed partitions. For the second line, retain the separate coefficient bounds \(R^{-3/2}\) for slow derivatives and \(C(\kappa R^{-3/2}+R^{-1})\) for the multiplier. On the relative cone, the complete child form and its Yukawa lower bound give

$$
\|\nabla_bf\|+\|\kappa f\|
\le C\left(\|Sf\|+R^{1/2}\|f\|\right).
\tag{10}
$$

This proves the stated second line of (9), rather than only a rough form-to-Hilbert bound. The same inequality also gives the first line from the retained coefficient formula. It is not a claim that ordinary child kinetic and quartic energies are controlled by \(H_{\rm child}+1\) globally.

The third line follows from the accepted adjoint extraction estimate and the fourth line. Indeed, on the actual complementary form space, its reference graph is uniformly equivalent to \((\|Qg\|^2+\|g\|^2)^{1/2}\), and the physical complementary gap absorbs the mass. This gap is for the actual localized physical form, with all child energies present. It is not merely the gap of a frozen oscillator. Anticommutation of the complete graded child and center charges gives \(\|Sf\|^2=\sum_G\|Q_Gf\|^2+\|q_Cf\|^2\).

Since \(\tau v=Jf+g\), the exact equation (4) has

$$
F^{\rm b}v=-\Delta f-Ug.
\tag{11}
$$

No complementary inverse, corrected eigenvector lift, or energy-dependent choice of \(J\) occurs here.

## Coercive cutoff collar

One must not replace every physical cutoff derivative by \(O(\rho^{-1})\). Homogeneous shape and radial derivatives have that size, but fixed fast cutoffs have bounded derivatives on collars where \(V\ge c\rho^2\). The latter are controlled for arbitrary form vectors as follows.

Work on one enlarged annulus \(\rho\asymp R\), with three nested invariant scalar cutoffs \(\xi_0,\xi_1,\xi_2\). Each has bounded gradient, all are supported in a slightly wider coercive collar \(V\ge cR^2\), and \(\xi_{j+1}=1\) on the support of \(\xi_j\) and its derivative. Additional radial derivatives cost \(C/R\). Since the Yukawa matrix is bounded below by \(-C\rho\), ordinary local coercivity and the exact charge product rule give

$$
R\|\xi_jv\|
\le C\|Q(\xi_jv)\|
\le C\left(\|\eta_RQv\|+\|\xi_{j+1}v\|
+R^{-1}\|\eta_Rv\|\right),
\qquad j=0,1.
\tag{12}
$$

Here \(\eta_R\) is a common enlarged annular cutoff. Iterating twice and bounding the final \(\xi_2v\) by \(\eta_Rv\) proves

$$
R\|\xi_0v\|
\le C\left(\|\eta_RQv\|+R^{-1}\|\eta_Rv\|\right).
\tag{13}
$$

Moving the padding inward once gives the same bound on the support of any specified bounded-gradient cutoff derivative. Consequently its charge source is controlled by the right side of (13), with an additional harmless factor \(R^{-1}\). No exponential eigenstate localization has been used.

A suitable squared partition requires no potential gate. Begin with a homogeneous invariant squared partition near the normalized commuting set and an exterior shape remainder away from that set. In each channel split the fixed fast cutoff as \((\cos\vartheta_a,\sin\vartheta_a)\), with \(\vartheta_a=0\) inside the narrow tube and \(\vartheta_a=\pi/2\) outside a larger fixed tube. The second component lies where \(V\ge c\rho^2\). Their derivatives have precisely the two types just considered. The shape remainder has \(V\ge c\rho^4\). This construction preserves the exact squared partition and supplies the finite nested coercive collars needed in (12).

For each annulus, let

$$
\mathfrak a_R(v)
=C\left(\|\eta_RQv\|+R^{-1}\|\eta_Rv\|\right).
\qquad
\sum_R\mathfrak a_R(v)^2
\le C\left(\|Qv\|^2+\|\rho^{-1}v\|^2\right).
\tag{14}
$$

The fixed enlargement has bounded overlap. Equations (12)–(13), the homogeneous cutoff bounds, and the compact inner cutoff imply that the norm of every localized parent charge and ordinary cutoff source used below is bounded by \(\mathfrak a_R(v)\), with the analogous compact term controlled by \(\|\rho^{-1}v\|+\|Qv\|\).

## Homogeneous absorption

Localize with a center-radius partition \(\sum_R\beta_R(r)^2=1\). The fast projection commutes exactly with \(\beta_R\). The additional charge commutators are \(O(R^{-1})\), so they are already included in (14). Write \(f_R=\beta_Rf\) and \(g_R=\beta_Rg\), with slightly padded supports when a coefficient derivative is taken.

Weight comparison and contraction give \(R^{-1}\|f_R\|\le C\mathfrak a_R(v)\). The diagonal and complementary parts of \(QJf_R\), followed by (9), imply

$$
\|QJf_R\|\le C\left(\|Sf_R\|+R^{-1}\|f_R\|\right),
\qquad
\|Qg_R\|\le C\left(\mathfrak a_R(v)+\|Sf_R\|\right).
\tag{15}
$$

The exact retained equation, the bounds on \(N_R\), and (9) give

$$
\begin{aligned}
\|Sf_R\|
&\le C\mathfrak a_R(v)
+CR^{-3}\|Sf_R\|
+CR^{-3/2}\|Qg_R\|+CR^{-1}\|g_R\|\\
&\le C\mathfrak a_R(v)
+CR^{-3}\|Sf_R\|+CR^{-3/2}\|Qg_R\|.
\end{aligned}
\tag{16}
$$

In the second line the actual complementary gap was used. Choose the fixed exterior onset so that substituting (15) into (16) absorbs both small coefficients. Therefore

$$
\|Sf_R\|+\|Qg_R\|+R^{1/2}\|g_R\|
\le C\mathfrak a_R(v).
\tag{17}
$$

This is a raw form estimate. In particular, it gives only the homogeneous \(R^{-1/2}\) complementary mass gain relative to the local charge control; it does not insert the stronger \(R^{-3/2}\) eigenvector reconstruction.

Multiplying (11) by \(R^{3/2}\) and using (9) yields

$$
R^{3/2}\|F_R^{\rm b}v\|
\le C\left(
R^{-3/2}\|Sf_R\|+R^{-1}\|f_R\|
+\|Qg_R\|+R^{1/2}\|g_R\|
\right)
\le C\mathfrak a_R(v).
\tag{18}
$$

The annular bulk localization here is applied to the already formed source (11). If one instead writes an equation for \(\beta_Rf\), its new ordinary radial derivative belongs to \(N_R\), not to \(F_R^{\rm b}\). This distinction prevents an artificial radius-weighted partition source.

Summing (17)–(18), using bounded annular overlap, and applying (2) proves (5) and (6). In particular, the only use of ground orthogonality is the final replacement of \(\|\rho^{-1}v\|\) by \(\|Qv\|\). No ground orthogonality is assigned to an individual \(g_a\); its control comes from its local complementary gap.

## Omitted mass and homogeneous operator map

For each retained piece, the exact isometry gives

$$
\|\tau_av\|^2=\|L_av\|^2+\|g_a\|^2.
\tag{19}
$$

The compact omitted piece is controlled by \(\|\rho^{-1}v\|\). Every exterior omitted piece is in one of the coercive collars just treated, or in the stronger region \(V\ge c\rho^4\); (13) bounds its mass by the right side of (14). Sum (19) over the exact physical squared partition and use (17). This proves (7) for the complete cover. The complement of a single channel can contain another open valley and is not covered by (7).

The estimates have a useful operator formulation. On the dense range of \(|Q|P_0\), all of

$$
\begin{gathered}
S_aL_a|Q|^{-1}P_0,\quad
r_a^{-1}L_a|Q|^{-1}P_0,\quad
Q(1-J_aJ_a^*)\tau_a|Q|^{-1}P_0,\\
r_a^{1/2}(1-J_aJ_a^*)\tau_a|Q|^{-1}P_0,\quad
r_a^{3/2}F_a^{\rm b}|Q|^{-1}P_0,\quad
N_a|Q|^{-1}P_0,\quad
\mathcal M|Q|^{-1}P_0
\end{gathered}
\tag{20}
$$

extend boundedly. The inverse notation denotes these bounded homogeneous extensions, not a spectral gap or an everywhere-defined unweighted inverse. The same statement with \(Q^{-1}\) follows by its bounded sign on \(P_0\mathcal H\).

For \(u\in D(H)\cap P_0\mathcal H\), apply (7) to \(Qu\). Then

$$
\sum_a\|L_aQu\|^2
=\|Qu\|^2-\|\mathcal MQu\|^2,
\qquad
\|\mathcal MQu\|\le C\|Hu\|.
\tag{21}
$$

On \(\mathbf1_{(0,\delta]}(H)\mathcal H\), the lost charge energy is at most \(C\delta\|Qu\|^2\). This conclusion retains every low positive parent atom and every child continuum. It follows from an arbitrary-form operator estimate, not from applying eigenvector bounds to spectral superpositions.

## Ordinary source and current boundary

Equation (5) does not give a bound for \(r_aN_a\). Even in a completely free scalar chart, a nonconstant homogeneous angular cutoff has

$$
[S,\theta]=\sigma_S(d\theta),\qquad
\|[S,\theta]f\|^2
=\tfrac12\||d\theta|f\|^2.
\tag{22}
$$

A normalized packet of scale and radius \(R\), located where \(R|d\theta|\ge c\), has charge norm \(O(R^{-1})\) but \(r[S,\theta]f\) of order one. Compact fast embeddings preserve this comparison by the raw estimates (9). If needed, subtracting the finite-rank parent ground projection preserves the charge energy and changes the moving-shell quantity by a term tending to zero, using the established ground-state spatial moments. Thus the missing radius factor cannot be supplied by the Hardy estimate.

The theorem gives the following precise input to a possible recursive zero-energy current. Suppose complete model generators \(a_a\), on suitable cores, additionally obey

$$
\|r_a^{-1}a_aL_av\|\le C\|Qv\|.
\tag{23}
$$

For the candidate form \(\mathcal A=\sum_aL_a^*a_aL_a\), the exact charge-current comparison contains the bulk pairings
\(\langle F_a^{\rm b}u,a_aL_av\rangle\) and their adjoints. Equations (6) and (23) bound their exterior tail by

$$
C R^{-1/2}\|Qu\|\,\|Qv\|.
\tag{24}
$$

After inserting \(Qu\) in one slot, this is an \(O(R^{-1/2}\sqrt\delta)\) relative Hamiltonian-form error below energy \(\delta\). Equation (21) separately controls the omitted principal charge energy. These are the actual homogeneous extraction and bulk-conversion steps needed by that approach.

The remaining ordinary terms still contain \(N_a\), with their signed physical partition structure. A complete argument must transport one common full-child principal current through every compatible refinement, prove its original-support generator estimate (23), realize the assembled generator self-adjointly, and establish the relative regularity of its Hamiltonian current. None of those statements follows from (5) alone. In particular, ordinary bounded or compact errors cannot simply be absorbed into an inverse-square positive current at zero.

The accompanying fixed-energy plateau obstruction identifies why a scalar degree-two Mellin field cannot supply this missing relative regularity automatically. A compatible kinetic contribution in the complete child directions, with its own actual transport estimate, remains necessary for that route. This note proves no positive-axis zero-energy LAP, no inherited positive-threshold LAP, and no new eigenvalue existence or absence theorem.

## Domain passage

The proof begins on the invariant compact smooth physical core, with finite radial sums and nested slow and fast boundary margins. The fixed real fast projections preserve the complete form domain by the accepted vacuum reduction. All product rules use bounded scalar cutoffs and their actual Clifford symbols. The local estimates (9) and (12) are uniform in the annular index.

For a general \(v\in\mathcal Q\cap P_0\mathcal H\), approximate in the physical charge graph and apply the proved estimates first with finite radial cutoffs. Equation (2) supplies convergence of the weighted mass. Closedness of the physical and model charges identifies the limits in (5); bounded-overlap summation and monotone limits remove the radial truncation. Projection onto \(P_0\) can be performed before taking this graph limit because \(P_0\) strongly reduces \(Q\). The homogeneous extensions (20) then follow by density of the range of \(|Q|P_0\). No inverse-energy estimate, energy eigenbasis, or angular-sector truncation enters this passage.
