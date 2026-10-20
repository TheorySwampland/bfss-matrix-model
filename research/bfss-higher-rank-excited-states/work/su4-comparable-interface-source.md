# SU(4) comparable interface source

Date: 2026-10-20. Batch: 062. Status: an actual first-form-graph estimate for the cutoff commutator of the dressed child inclusion, an exact asymmetric incidence identity on a comparable collar, and an explicit coupled return that remains when deep product inverses are glued. Original source-cutoff defects are retained algebraically. The note does not assert a selected inverse for the final coupled interface operator. The unit [entry](../ENTRY.md) was read in full.

The source row is the actual row after [coisometric reduction](su4-coisometric-return-reduction.md) and [scalar completion with genuine fast elimination](su4-energy-adapted-spectator-defect.md). The complete deep products, persistent child probe, two genuine \(22\) leaf counts, and finite parent border remain present. The construction below concerns a comparable \(31\leftrightarrow211\) or \(22\leftrightarrow211\) collar. No inner error is assigned an outer weight in a region where the inner radius is much smaller.

## Full child transition

On one padded collar let

$$
L_c=H_3+T_y,\qquad
L_f=H_2+T_{x,y},
\qquad |x|\asymp |y|\asymp R.
\tag{1}
$$

For the spectator refinement, use the corresponding \(H_2\)-to-free child transition instead. All mass-normalized Jacobi and Clifford identifications are included. The following argument first uses the complete retained child graph; restriction to a positive SU(2) point column occurs only afterwards.

Let \(J:\mathscr H_f\to\mathscr H_c\) be the actual normalized fast section, including its density, phase, and normalized fixed fast cutoff. Set

$$
P=JJ^*,\qquad Q=1-P,\qquad
H_Q=Q L_c Q,\qquad
R_Q(z)=(H_Q-z)^{-1}.
\tag{2}
$$

The projection \(P\) contains the entire retained SU(2) Hilbert space. Its complement is the genuine fast complement. It is not the complement of a finite positive leaf.

The admitted fast construction gives the first form graph \(\mathcal V_c\), its complete retained counterpart \(\mathcal V_f\), and the following estimates on a padded annular realization:

$$
H_Q\ge cR,\qquad
\|R_Q(z)\|\le CR^{-1},\qquad
\|(H_Q+1)^{1/2}R_Q(z)\|\le CR^{-1/2},
\tag{3}
$$

uniformly for \(z\) in the fixed bounded energy window. The form-to-form estimate
\[
\|(H_Q+1)^{1/2}R_Q(z)(H_Q+1)^{1/2}\|\le C
\]
is understood in its closed form sense. For the actual single exterior fast inverse, these are the localized annular estimates with its retained radial off-diagonal tails; a separate unconstrained slow resolvent is not substituted on each annulus.

Write the dressed inclusion as

$$
U_d(z)=J+V(z),\qquad
V(z)=-R_Q(z)Q(L_c-z)J.
\tag{4}
$$

The existing complementary charge and Schur estimates give

$$
\|Vf\|\le CR^{-3/2}\|f\|_{\mathcal V_f},
\qquad
\|Vf\|_{\mathcal V_c}\le CR^{-1}\|f\|_{\mathcal V_f}.
\tag{5}
$$

Its source identity is asymmetric:

$$
(L_c-z)U_d(z)=J(L_f-z)+F_c(z),
\tag{6}
$$

with \(F_c:\mathcal V_f\to\mathcal V_c^*\) gaining \(5/2\) inner weights. On (1) these are also outer weights. Using \(U_d\) in place of \(J\) on the right of (6) would introduce \((J-U_d)(L_f-z)\), which has a different order and is not included in \(F_c\).

## Actual cutoff commutator

Choose a common-center scalar multiplier \(\chi\) on the child model and the corresponding fine multiplier \(w\), constant along the fast fiber, such that

$$
\chi J=Jw,\qquad [\chi,P]=0,\qquad
|\nabla\chi|+|\nabla w|\le CR^{-1}.
\tag{7}
$$

These are the common-center multipliers used after scalar source completion. Padded physical localization is retained separately. A physical child-radius cutoff that fails the first identity in (7) is treated in the source-defect section below.

Define

$$
K_d(z)=\chi U_d(z)-U_d(z)w.
\tag{8}
$$

Then the actual fast resolvent algebra gives

$$
\boxed{
K_d
=R_Q[H_Q,\chi]V+R_QQ[L_c,\chi]J.
}
\tag{9}
$$

In fact \(K_d=\chi V-Vw\). Substitute (4), use
\([\chi,R_Q]=R_Q[H_Q,\chi]R_Q\), and use
\[
Q(L_c-z)Jw-\chi Q(L_c-z)J
=Q[L_c,\chi]J.
\]
This proves (9) on a common core and then in the closed form spaces.

The second term in (9) has a stronger bound than a generic Hamiltonian current. To prove it, take one admitted physical charge \(S_c\), its complete retained charge \(S_f\), and write

$$
S_c^2=L_c,\qquad S_f^2=L_f,\qquad
\mathcal F=S_cJ-JS_f.
\tag{10}
$$

The actual coefficient inventory in [fixed-rank retained supercharge](fixed-rank-retained-supercharge.md), equations (19)–(24), gives

$$
\|\mathcal Ff\|\le CR^{-1}\|f\|_{\mathcal V_f},
\qquad
\|J^*S_ca\|
\le C\bigl(R^{-3/2}\|a\|_{\mathcal V_c}+R^{-1}\|a\|\bigr),
\quad Qa=a.
\tag{11}
$$

More precisely, the coefficients of the slow first derivatives in the complementary charge are \(O(R^{-3/2})\); their first derivatives are \(O(R^{-5/2})\). The retained first-derivative correction is smaller, of order \(R^{-3}\). These coefficient facts, rather than the aggregate graph estimate alone, imply

$$
\begin{aligned}
c&=[S_c,\chi],\qquad d=[S_f,w],
\\
\delta_\chi&=cJ-Jd=\mathcal Fw-\chi\mathcal F,
\\
\|c\|+\|d\|&\le CR^{-1},
\qquad
\|\delta_\chi f\|\le CR^{-5/2}\|f\|.
\end{aligned}
\tag{12}
$$

Only a first derivative of \(w\) occurs: the order-zero curvature coefficient in \(\mathcal F\) drops out of this commutator. The actual scalar lift in (7) is essential.

For \(Qa=a\), expand the Hamiltonian current using \(c^*=-c\):

$$
\begin{aligned}
\langle a,[L_c,\chi]Jf\rangle
={}&
\langle S_ca,Jdf+\delta_\chi f\rangle
\\
&-\langle ca,JS_ff+\mathcal Ff\rangle.
\end{aligned}
\tag{13}
$$

Since \(J^*a=0\), (12) also gives \(J^*ca=-\delta_\chi^*a\). Equations (11)–(13) therefore imply

$$
\boxed{
|\langle a,Q[L_c,\chi]Jf\rangle|
\le C\bigl(R^{-5/2}\|a\|_{\mathcal V_c}
+R^{-2}\|a\|\bigr)\|f\|_{\mathcal V_f}.
}
\tag{14}
$$

This retains the complete child graph. In particular it does not use a gap on the complement of the positive-point projection.

For the first term of (9), the scalar form current satisfies

$$
|\langle a,[H_Q,\chi]b\rangle|
\le CR^{-1}
\bigl(\|a\|_{\mathcal V_c}\|b\|
+\|a\|\|b\|_{\mathcal V_c}\bigr).
\tag{15}
$$

Apply (15) with \(b=Vf\) and use (5). The resulting functional has the same two coefficients as (14):
\[
R^{-5/2}\|a\|_{\mathcal V_c}
+R^{-2}\|a\|.
\]
Testing with \(a=R_Q(\bar z)g\) and then with
\(a=R_Q(\bar z)(H_Q+1)^{1/2}g\), using (3), proves

$$
\boxed{
\|K_df\|\le CR^{-3}\|f\|_{\mathcal V_f},
\qquad
\|K_df\|_{\mathcal V_c}
\le CR^{-5/2}\|f\|_{\mathcal V_f}.
}
\tag{16}
$$

Consequently

$$
\boxed{
\|(L_c-z)K_df\|_{\mathcal V_c^*}
\le CR^{-5/2}\|f\|_{\mathcal V_f}.
}
\tag{17}
$$

Equation (17) is a first-form-graph statement. It does not assert that \(K_df\) has two charge derivatives. The same estimates hold with reflected spectral parameter and the admitted radial-locality bounds. Finite positive-leaf restriction is applied only after (16)–(17).

## Asymmetric incidence identity

Consider the finite paths \(p\) leading to the same positive leaf on a comparable collar. Use their physical Jacobi identifications and coherent fine frame, and choose the completed common-center source weights \(w_p\) with

$$
\sum_p w_p^2=1.
\tag{18}
$$

Every derivative below is interpreted in that coherent frame. Equivalently, the redundant path frame carries its exact connection
\(\Gamma_j=[P_{\rm inc},\partial_jP_{\rm inc}]\).
No connection term is omitted from a diagonal kinetic operator.

Let the actual outer dressed comparison satisfy

$$
(H_4-z)D_{o,p}
=I_{o,p}(L_{c,p}-z)\chi_p+F_{o,p}.
\tag{19}
$$

Thus the raw outer cutoff current is included in the ordered product \((L_{c,p}-z)\chi_p\). It has not been assigned a decay gain. The remaining \(F_{o,p}\) is the genuine outer fast source, with its original padded support.

For each path use the child pair

$$
(L_{c,p}-z)U_{d,p}
=U_{0,p}(L_f-z)+F_{c,p},
\qquad
K_{d,p}=\chi_pU_{d,p}-U_{d,p}w_p.
\tag{20}
$$

A direct fine path is included by taking the identity transition. Define

$$
\begin{aligned}
D_{\rm coh}&=\sum_pD_{o,p}U_{d,p}w_p,
\\
I_{\rm coh}&=\sum_pI_{o,p}U_{0,p}w_p^2,
\\
E_p&=I_{o,p}U_{0,p}-J_f.
\end{aligned}
\tag{21}
$$

Here \(J_f\) is the common actual fine section. The difference \(E_p\) keeps the actual density, phase, shear, and normalized profile difference of the path. It is not differentiated.

An exact form calculation gives

$$
\boxed{
\begin{aligned}
(H_4-z)D_{\rm coh}-I_{\rm coh}(L_f-z)
=\sum_p\Bigl\{&
F_{o,p}U_{d,p}w_p
+I_{o,p}F_{c,p}w_p^2
\\
&+E_p[L_f,w_p^2]
+I_{o,p}(L_{c,p}-z)K_{d,p}w_p
\Bigr\}.
\end{aligned}
}
\tag{22}
$$

To prove it, combine the outer current and the outer cutoff before making a comparison:
\[
\chi_p(L_{c,p}-z)+[L_{c,p},\chi_p]
=(L_{c,p}-z)\chi_p.
\]
Substitute \(\chi_pU_{d,p}=U_{d,p}w_p+K_{d,p}\), then (20). The remaining common contribution is
\(J_f\sum_p[L_f,w_p^2]\), which vanishes by (18).

The two derivative families are both necessary. For a flat center kinetic energy \(T=-\Delta/2\),

$$
\sum_p w_p[T,w_p]
=\frac12\sum_p|\nabla w_p|^2,
\qquad
\sum_p[T,w_p]w_p
=-\frac12\sum_p|\nabla w_p|^2.
\tag{23}
$$

Keeping only one family leaves a false critical IMS term. Equation (22) keeps their anticommutator and cancels it exactly.

Each term on the right of (22) has the admitted \(5/2\) source gain on the comparable collar:

* \(F_{o,p}U_{d,p}w_p\) uses the actual outer source and boundedness of the child dressing on the complete first form graph.
* \(I_{o,p}F_{c,p}w_p^2\) uses the actual child source. Its inner gain becomes an outer gain only because the collar satisfies (1). The embedding acts on the child form dual by its actual extraction adjoint.
* \(E_p[L_f,w_p^2]\) uses the arbitrary-vector extraction difference \(E_p^*:\mathcal V_{\rm phys}\to\mathscr H_f\) of size \(R^{-3/2}\), and the center-current map \([L_f,w_p^2]:\mathcal V_f\to\mathscr H_f\) of size \(R^{-1}\). The weighted form adjoint of the first estimate supplies the required direction.
* The last term is (17), followed by the same bounded form-dual embedding.

There is no estimate of a derivative of \(E_p\), and no small \(H^1\)-to-\(H^1\) norm for a coordinate translation is presumed. Full fine energy factors stay on the right of the source and on the left of its reflected adjoint; they are not commuted through \(w_p\).

The admitted padding, finite cover, and radial off-diagonal estimates permit the same bounded-overlap dyadic sum as the genuine fast source. After the exact reflected form is sandwiched with the prescribed smooth energy factors, its \(5/2\) part has the conic form class of [conic return compactness](su4-conic-return-compactness.md). Thus this comparable-interface contribution is compact under complete-child preconditioning for \(1<s<5/4\). This conclusion uses the actual source representation (22), not a replacement of a raw current by its size.

An alternative comparison lift makes the cancellation especially transparent. If \(D_{o,p}=D_{o,p}^0\chi_p\) with a padded uncut extension, subtract
\(\sum_pD_{o,p}^0K_{d,p}w_p\)
from \(D_{\rm coh}\). The result is
\(\sum_pD_{o,p}^0U_{d,p}w_p^2\).
Its source replaces the last term in (22) by a genuine outer-source factor times \(K_{d,p}\). The argument above does not require this extension: (17) already controls the original comparison lift.

## Original source cutoff

The source identity in (7) must be checked for the actual source placement. A raw physical child-radius cutoff can fail it. Put

$$
K_0=\chi U_0-U_0w.
\tag{24}
$$

For a dressed pair (6), the exact identity is then

$$
\boxed{
[L_c,\chi]U_d-U_0[L_f,w]
=(L_c-z)K_d-K_0(L_f-z)
+F_cw-\chi F_c.
}
\tag{25}
$$

In particular, estimating \(K_0=O(R^{-2})\) by Taylor expansion of a physical child radius does not give a \(5/2\) source estimate. On a positive leaf, the expansion can produce
\([H_2,|B_2|^2]/R^2\).
That term is not discarded.

The completed common-center source partition can use (7) on the normalized section, with padded physical cutoffs equal to one on the relevant support. Original profile or physical-coordinate differences remain in the actual coherent column. Their effect must either be included in that column's exact frame/Gram calculation or retained as the following source discrepancy; no cutoff is defined by division at a vanishing weight.

The simultaneous [filtered coherent Gram calculation](su4-filtered-coherent-gram.md) makes this amplitude issue explicit. If the actual physical path amplitudes \(\Theta_p\) satisfy \(\sum_p\Theta_p^2=1\) on the same common physical collar, then with \(\delta_p=\Theta_p-w_p\) one has \(\sum_pw_p\delta_p=-\frac12\sum_p\delta_p^2\). All linear coarse-radius amplitude shifts cancel in the coherent sum. The remaining section and center-kernel commutators have the proved third-power form gain after the prescribed energy factors. If that exact physical partition identity has not been established for a chosen source subdivision, its amplitude remainder is kept in \(\Delta\) below. An original cut-weighted path section is not declared isometric.

Suppose the comparison has produced

$$
(H_4-z)D=I_0(L-z)+F,
\qquad
Aq=I_0C+\Delta,
\tag{26}
$$

where \(A\) is the actual active source row and \(q\) is the chosen source-column inclusion. Write

$$
K_A=H_4+AA^*,\quad
G_A=(K_A-z)^{-1},\quad
M_A=1-A^*G_AA,\quad
R_0=(L-z)^{-1}.
\tag{27}
$$

Then the exact nonreal algebra gives

$$
\boxed{
M_A\bigl(q+A^*DR_0C\bigr)
=q-A^*G_A\Delta+A^*G_AF R_0C,
}
\tag{28}
$$

and

$$
\boxed{
G_AA\bigl(q+A^*DR_0C\bigr)
=DR_0C+G_A\Delta-G_AF R_0C.
}
\tag{29}
$$

These are the source-discrepancy version of the [deep child return identity](su4-deep-child-return-source.md). A term \(K_0(L-z)\) cancels against \(R_0\) before a boundary estimate is attempted. The surviving \(\Delta\) is undifferentiated and retains its actual physical cutoff and profile.

This also identifies a useful distinction in compactness requirements. A filtered, conically supported \(\Delta\) with gain \(2\) can give a compact map \(X_{-s}\to\mathcal Y_t\) whenever \(s+t<2\). The regular-reference factor \(A^*G_A:\mathcal Y_t\to X_{-s}\) then makes \(A^*G_A\Delta\) compact. At \(s=9/8\) and \(t=3/4\), the available exterior margin is \(2-s-t=1/8\). Its local compactness is proved with the original cone and smooth energy factor before the nonlocal reference resolvent, exactly as in the conic factor argument.

This observation concerns the displayed undifferentiated return term. It does not upgrade \(\Delta\) to a \(5/2\) differential source, assign cone support to \(G_A\Delta\), or establish its optical bootstrap. Reflection still uses the original coherent Gram and the exact identities (26)–(29).

## Coupled interface return

The local cancellation above does not by itself turn separate product inverse families into one global selected inverse. There is a concrete operator that records this remaining issue.

Use the complete child source space \(\mathscr X_3\otimes L^2_y\). Let \(C_3=\mathcal J_3\otimes1_y\), retaining every child proper source and finite border, and put

$$
\begin{aligned}
L_3&=H_3+T_y,
\\
M_3(z)&=1-C_3^*(L_3+C_3C_3^*-z)^{-1}C_3,
\\
N_3(z)&=M_3(z)^{-1}
=1+C_3^*(L_3-z)^{-1}C_3.
\end{aligned}
\tag{30}
$$

On a chosen fine leaf-source copy, use the corresponding full fine product \(L_f\) and its positive source \(C_f\). Extend \(C_f\) by zero on unused source rows, so

$$
N_f(z)=1+C_f^*(L_f-z)^{-1}C_f,\qquad
M_f(z)=N_f(z)^{-1}
\tag{31}
$$

act on the same source space. On unused source rows take \(C_f=0\), \(M_f=N_f=1\), and, in the partition below, \(w_f=0\), \(w_3=1\). The unused source coordinates are identity coordinates in the fine copy, while the entire child return remains in the coarse copy. In particular \(N_3\) has not been replaced by a compression to one eigenstate of \(H_3\).

For two scalar source weights with \(w_3^2+w_f^2=1\), set

$$
W=\binom{w_3}{w_f},\qquad
Z=\binom{-w_f}{w_3},\qquad
\mathbb D=\operatorname{diag}(M_3,M_f),\qquad
\mathbb N=\operatorname{diag}(N_3,N_f).
\tag{32}
$$

All equations in this section initially hold at nonreal \(z\), where the displayed inverses exist. The natural compressed candidate and transported inverse satisfy

$$
\begin{aligned}
\mathbb C&=W^*\mathbb D W,\qquad
\mathbb G=W^*\mathbb N W,
\\
\boxed{\mathbb C\mathbb G
=1-(W^*\mathbb D Z)(Z^*\mathbb N W).}
\end{aligned}
\tag{33}
$$

The surviving block contains

$$
\boxed{
Z^*\mathbb N W
=w_3w_f(N_f-N_3)
+w_3[N_f,w_f]-w_f[N_3,w_3].
}
\tag{34}
$$

The exact Schur inverse of \(\mathbb C\) uses the orthogonal interface return

$$
S_Z=Z^*\mathbb N Z
=w_fN_3w_f+w_3N_fw_3,
\tag{35}
$$

through

$$
\mathbb C^{-1}
=\mathbb G
-(W^*\mathbb N Z)S_Z^{-1}(Z^*\mathbb N W).
\tag{36}
$$

This is an exact finite block identity. Separate weighted bounds for \(N_3^\pm\) and \(N_f^\pm\) do not justify the boundary products in (33)–(36) without the corresponding source spaces and interface inverse.

The operator in (35) has an explicit realization. Define

$$
\mathcal K u=
\binom{-C_3w_fu}{C_fw_3u},
\qquad
L_{\rm diag}=\operatorname{diag}(L_3,L_f).
\tag{37}
$$

Then

$$
\boxed{
S_Z=1+\mathcal K^*(L_{\rm diag}-z)^{-1}\mathcal K,
\qquad
S_Z^{-1}
=1-\mathcal K^*(L_{\rm int}-z)^{-1}\mathcal K,
}
\tag{38}
$$

where

$$
\boxed{L_{\rm int}=L_{\rm diag}+\mathcal K\mathcal K^*.}
\tag{39}
$$

The coupled operator is self-adjoint on the diagonal operator domain, nonnegative, and contains the complete actual \(H_3\). It invokes no inverse of \(H_4\). Its off-diagonal block is

$$
-C_3w_fw_3C_f^*.
\tag{40}
$$

Whenever the admitted positive SU(2) leaf source is nonzero, this is a genuine principal coupling. On an exterior fine leaf chart, take normalized center packets escaping along a ray where both weights stay nonzero, with that fixed positive leaf. The actual child column \(C_3\) is asymptotically isometric on that chart, up to its fixed amplitude and the admitted point-column tails. Applying (40) to these packets therefore has a norm bounded below. Thus the corresponding block (40) is not a compact correction and cannot be classified as a filtered \(R^{-5/2}\) form error solely from its conic support. This test does not assert that a positive SU(2) eigenstate exists.

The scalar incidence connection accounts for differential changes of frame but does not remove the full nonlocal return current. For an actual physical multiplier \(\widetilde w\), put
\(\delta_w=C_3w-\widetilde wC_3\).
The exact commutator is

$$
\begin{aligned}
[N_3,w]
={}&-C_3^*(L_3-z)^{-1}
[L_3,\widetilde w](L_3-z)^{-1}C_3
\\
&+C_3^*(L_3-z)^{-1}\delta_w
-\delta_w^*(L_3-z)^{-1}C_3.
\end{aligned}
\tag{41}
$$

The two-resolvent sandwich and both embedding defects remain in (34). In an exact common-model limit the entire coupled block can be rotated to the common principal with its connection; (40) is therefore not asserted to be an irreducible obstruction. For the actual models, (22), the coherent Gram calculation, and the filtered conic comparison identify which differences can be compact. They do not alone prove the selected inverse or eliminate a finite-dimensional kernel of (39).

The remaining global task is now a specific coupled boundary problem: realize the admitted boundary inverse of (39), or an equivalent exact finite-cover interface operator, with its full Gram and source spaces. The comparable cutoff current itself is controlled by (16)–(22); the complete deep child remains in (30), and any original source discrepancy remains in (28)–(29).
