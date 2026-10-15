# Actual vacuum geometry and weighted child curvature

This is a new batch-58 analytic derivation on the accepted quadratic geometry. It uses the actual modified selected charge, including its graph/Gauss curvature correction. No distance to the commuting locus is used. All constants below depend only on the fixed radius, quadratic gap, active selected gap, and finite auxiliary spin/spatial dimensions; they do not depend on the bulk rank.

The accepted inputs are the [exact quadratic slice](core-quadratic-slice.md), [actual modified selected capture](core-quadratic-capture.md), [common Dirac gap](core-quadratic-band.md), and [corrected physical compatibility and full-curvature coercivity](core-quadratic-vacuum-compatibility.md). Their unchanged proofs are used at the stated scope.

Let

\[
\delta^2=\ell\sum_{i<j}\|[A_i,A_j]\|_{\rm HS}^2
+k\sum_{i<j}\|[B_i,B_j]\|_{\rm HS}^2.
\]

For two actual active scalar selected vacua on the same frozen geometry, the conclusion is

\[
\boxed{1-|\langle\Omega'_g,\Omega'_h\rangle|^2\le C\delta^2.}
\tag{1}
\]

The inner product is the intrinsic scalar Gaussian/Slater overlap before the label-dependent physical graph Spin dressing. The common bosonic coordinate change used below is unitary and does not change this overlap.

Together with the accepted batch-57 lower bound, this proves a two-sided dispersion theorem in the actual fixed small-curvature region. It also constructs a label-independent approximate fast vacuum with a curvature-dependent residual for all sixteen charges. The final sections compare the complete physical columns and identify precisely the derivative/source estimate that is not supplied by scalar overlap control.

## A common horizontal coordinate

Use complex rectangular color space \(\mathcal W=\operatorname{Hom}(\mathbb C^\ell,\mathbb C^k)\), regarded as real when it enters the bosonic and Clifford spaces. Set

\[
\Delta_i z=A_i z-zB_i,\quad L_i z=A_i z+zB_i,
\quad D=(\Delta_1,\ldots,\Delta_9),\quad L=(L_1,\ldots,L_9),
\]
\[
T=LD^*=DL^*\ge\gamma I,\quad
R=(DD^*)^{1/2},\quad
P=I-D^*R^{-2}D,\quad \mathcal H=\ker D.
\tag{2}
\]

The radius bound and quadratic gap give constants \(0<r_-\le r_+<\infty\) with

\[
r_-I\le R\le r_+I.
\tag{3}
\]

Indeed \(\|LD^*x\|\ge\gamma\|x\|\), so \(\|D^*x\|\ge\gamma\|x\|/\|L\|\).

The map \(w=Pz\) is an invertible position map from \(\ker L\) to \(\mathcal H\), with bounded inverse

\[
z=S w,\qquad S=(I-D^*T^{-1}L)|_{\mathcal H}.
\tag{4}
\]

The actual frozen horizontal momentum belongs to \(\ker D\); therefore \(\langle\pi,dz\rangle=\langle\pi,dw\rangle\). Equation (4), together with the contragredient momentum map, is one common real linear canonical coordinate change for every label. Its Schrödinger implementation includes the exact constant determinant half-density and is unitary. There is no estimate of that determinant and no dimension loss.

## The actual charge in horizontal coordinate

Let \(C_v x=\sum_i\gamma^iv\otimes x_i\), an isometry, and introduce the label-independent Hermitian color-spin Dirac matrix

\[
\mathfrak D=\sum_i\gamma^i\otimes\Delta_i.
\tag{5}
\]

Write \(i_{\rm col}\) for the real orthogonal color complex structure, to distinguish it from scalar multiplication by \(i\) on the quantum Hilbert space. The original frozen fast potential is

\[
B_{v,1}(z)=i_{\rm col}\sum_{i<j}\gamma^{ij}v
 \otimes(\Delta_i z_j-\Delta_j z_i).
\tag{6}
\]

On \(w\in\ker D\), the Clifford identity gives exactly

\[
B_{v,1}(w)=i_{\rm col}\mathfrak D C_vw.
\tag{7}
\]

Replacing \(w\) by \(Sw=w-D^*T^{-1}Lw\) adds exactly

\[
-i_{\rm col}\sum_{i<j}\gamma^{ij}v
 \otimes[\Delta_i,\Delta_j]T^{-1}Lw.
\tag{8}
\]

Moreover,

\[
\sum_{i<j}\|[\Delta_i,\Delta_j]\|_{{\rm HS},\mathbb C}^2=\delta^2.
\tag{9}
\]

The cross term between the left and right multipliers vanishes because each associative commutator has trace zero. Real Hilbert–Schmidt norms differ only by the fixed factor two.

The actual extra potential is \(-T_v(Sw)B_{s0}\), with

\[
T_v(z)=-C_v H Z_z^* C_s^*,\qquad
\beta_v=C_s^*B_{s0}.
\tag{10}
\]

Each component of \(\beta_v\) is a fixed bounded linear combination of the internal commutators of the two blocks. Thus its block components are traceless. The rectangular row \(z\mapsto Z_z^*\beta_v\) is, up to fixed signs and \(i_{\rm col}\),

\[
z\longmapsto\sum_i(\beta_{A,i}z_i-z_i\beta_{B,i}).
\]

Its complex Hilbert–Schmidt norm squared is

\[
\sum_i\bigl(\ell\|\beta_{A,i}\|_{\rm HS}^2
+k\|\beta_{B,i}\|_{\rm HS}^2\bigr)\le C\delta^2.
\tag{11}
\]

All surrounding maps \(C_v,H,S\) are bounded uniformly. Equations (8)–(11) prove that, after the common coordinate change and the usual \(\sqrt{hs}\) normalization, the actual modified charge is

\[
\mathcal E'_v
=\theta_f\bigl(C_vp+i_{\rm col}\mathfrak D C_vw+G_vw\bigr),
\qquad \|G_v\|_{\rm HS}\le C\delta.
\tag{12}
\]

Here \(p=-i\partial_w\). The kinetic identity in (12) is exact: the accepted actual kinetic coefficient is precisely \(C_v\pi\), and the canonical change identifies \(\pi\) with the horizontal momentum \(p\).

## A common approximate vacuum

It is enough to prove (1) for \(\delta\le\delta_0\) with fixed sufficiently small \(\delta_0\); otherwise its left side is at most one and the constant can be increased to \(\delta_0^{-2}\). Thus the following reference gap requires no additional global hypothesis.

The exact identity

\[
\mathfrak D^2=I_{16}\otimes R^2
+\sum_{i<j}\gamma^{ij}\otimes[\Delta_i,\Delta_j]
\tag{13}
\]

and (3),(9) show that \(|\mathfrak D|\) has a fixed positive lower bound. Set

\[
R_9=I_9\otimes R,\quad R_{16}=I_{16}\otimes R,
\quad R_{\mathcal H}=PR_9P|_{\mathcal H}.
\tag{14}
\]

Then \(r_-I\le R_{\mathcal H}\le r_+I\). There are two useful estimates:

\[
\bigl\||\mathfrak D|-R_{16}\bigr\|_{\rm HS}\le C\delta,
\qquad
\|(I-P)R_9P\|_{\rm HS}\le C\delta.
\tag{15}
\]

For the first, \(X=|\mathfrak D|-R_{16}\) solves the Sylvester equation

\[
|\mathfrak D|X+XR_{16}
=\mathfrak D^2-R_{16}^2.
\]

The integral inverse \(X=\int_0^\infty e^{-t|\mathfrak D|}(\mathfrak D^2-R_{16}^2)e^{-tR_{16}}dt\) is uniformly bounded in Hilbert–Schmidt norm. For the second, use

\[
R[R,\Delta_j]+[R,\Delta_j]R
=[R^2,\Delta_j]
=\sum_i\bigl(\Delta_i[\Delta_i,\Delta_j]+[\Delta_i,\Delta_j]\Delta_i\bigr),
\]

which gives \(\sum_j\|[R,\Delta_j]\|_{\rm HS}^2\le C\delta^2\). Since \(DP=0\),

\[
(I-P)R_9P=D^*R^{-2}(DR_9-RD)P,
\]

and the desired bound follows. Because \(R_{16}C_v=C_vR_9\), (15) implies

\[
\|C_vR_{\mathcal H}-|\mathfrak D|C_v\|_{\rm HS}\le C\delta
\quad\text{on }\mathcal H.
\tag{16}
\]

Choose the normalized real Gaussian \(\Omega_{B,*}(w)\propto\exp(-\langle w,R_{\mathcal H}w\rangle/2)\), and the normalized pure fermion vacuum determined by the real orthogonal complex structure

\[
\mathsf J_*=i_{\rm col}\operatorname{sign}\mathfrak D.
\tag{17}
\]

Fix its occupied-sign convention by

\[
\bigl(\theta_f(\mathsf J_*a)+i\theta_f(a)\bigr)\Omega_{F,*}=0
\quad\text{for every real fast fermion vector }a.
\tag{18}
\]

This defines one line. Both factors, and hence \(\Omega_*\), are independent of \(v\). Since \(p\Omega_{B,*}=iR_{\mathcal H}w\Omega_{B,*}\) and \(i_{\rm col}\mathfrak D=\mathsf J_*|\mathfrak D|\), (12),(18) give

\[
\mathcal E'_v\Omega_*
=\left[i\theta_f\bigl((C_vR_{\mathcal H}-|\mathfrak D|C_v)w\bigr)
+\theta_f(G_vw)\right]\Omega_*.
\tag{19}
\]

Use \(\|\theta_f(a)\|^2=|a|^2/2\) and the Gaussian covariance \((2R_{\mathcal H})^{-1}\). Equations (12),(16) prove

\[
\boxed{\|\mathcal E'_v\Omega_*\|^2\le C\delta^2.}
\tag{20}
\]

The expectation of a linear coefficient matrix uses its Hilbert–Schmidt norm once; no trace of the boson or fermion dimension is introduced.

This source estimate does not require the selected spinor to be active. With the inherited semiclassical parameters restored, and with the common coordinate unitary inverted, it reads

\[
\boxed{
\|E'^{h,s}_v\Omega_*\|^2\le C\lambda\delta^2,
\qquad \lambda=hs,
}
\tag{20a}
\]

uniformly for every real unit spinor \(v\). The reference Dirac gap used in (13) holds throughout the accepted fixed sufficiently small operator-curvature region, by the [quadratic-band Dirac estimate](core-quadratic-band.md), even when the weighted Hilbert–Schmidt curvature is large. Alternatively it follows directly from \(\delta\le\delta_0\), which suffices for the pair-overlap argument. The selected gap has not been used in this source theorem. Thus for the complete slow spinor module \(\mathscr S\), the column \(J_*\eta=\Omega_*\widehat\otimes\eta\) has

\[
\boxed{
\sum_{\beta=1}^{16}\|E'^{h,s}_{v_\beta}J_*\eta\|^2
\le C\lambda\delta^2\|\eta\|^2.
}
\tag{20b}
\]

The fixed number sixteen changes only the constant. Neither the full slow dimension nor a slow trace enters this estimate. Thus the modified fast residual has an actual common curvature-free cancellation at commuting backgrounds on all slow-spinor columns. This is an actual modified frozen-charge source bound; the label-dependent physical graph Spin dressing and the full physical charge after slow differentiation are separate from this assertion.

## Gap to overlap

Let \(P'_v\) be the rank-one actual modified vacuum projector. The accepted active gap in normalized variables is \((\mathcal E'_v)^2\ge c(1-P'_v)\). Equation (20) gives

\[
1-|\langle\Omega'_v,\Omega_*\rangle|^2\le C\delta^2.
\tag{21}
\]

For rank-one projectors \(\|P-Q\|_{\rm HS}^2=2(1-|\langle\Omega_P,\Omega_Q\rangle|^2)\). The Hilbert–Schmidt triangle inequality through \(P_*\), followed by (21) for \(g,h\), proves (1). The common bosonic canonical change and fixed semiclassical dilation are unitary, so the statement is exactly the original actual selected scalar overlap.

## Pauli derivative obstruction

The following uses the accepted [actual Pauli matrix jet](core-quadratic-projected-connection.md) and extracts its pairwise consequence. Take

\[
A_8=R\sigma_z,\qquad A_9=e\sigma_y,\qquad B_i=0,
\quad \gamma^9v=v,\quad\gamma^9w=w,
\quad c=v^tw.
\tag{22}
\]

For each label put \(u_v=\gamma^8v\). The actual graph modification has zero first variation here: \(B_{s0}=2Re\,u_v\otimes\sigma_x\), and \(C_s^*\dot B_{s0}\) is supported only in slot 8. At \(e=0\), the slice has \(z_8=0\), so \(Z_z^*C_s^*\dot B_{s0}=0\). Since \(B_{s0}(0)=0\), this proves \(\partial_e(T_vB_{s0})|_0=0\), including both differentiated factors.

In the common slice frame with slots \(a\ne8\), the actual selected Hermitian fermion matrix satisfies

\[
D_v(0)=R\gamma^8\otimes\sigma_z,
\qquad \dot D_v=(\gamma^9-I+4u_vu_v^t)\otimes\sigma_y.
\tag{23}
\]

The first bosonic vacuum variation vanishes: its first quadratic perturbation has only the color-rotation \(pt\) term, which annihilates the base radial Gaussian. The positive occupied projector jet obtained from the two eigenvalues \(\pm R\) is

\[
\dot\Pi_v=\frac1{4R}\bigl[-2I+4(P_v+P_{u_v})\bigr]\otimes\sigma_y,
\]
\[
\dot\Pi_v-\dot\Pi_w
=\frac1R(P_v+P_{u_v}-P_w-P_{u_w})\otimes\sigma_y.
\tag{24}
\]

The \(\gamma^9\)-positive and negative spin subspaces are orthogonal, \(u_v^tu_w=c\), and \(\operatorname{tr}\sigma_y^2=2\). Consequently, per bulk column,

\[
\|\dot\Pi_v-\dot\Pi_w\|_{\rm HS}^2
=\frac8{R^2}(1-c^2).
\tag{25}
\]

The Slater Fubini–Study norm squared is one half of the occupied-projector Hilbert–Schmidt norm squared. Including the zero boson first variation and exact independent bulk-column replication yields

\[
\log|\langle\Omega'_v(e),\Omega'_w(e)\rangle|^2
=-\frac{4\ell}{R^2}(1-c^2)e^2+O_R(\ell e^4).
\tag{26}
\]

The even remainder follows from simultaneous conjugation by \(i\sigma_z\), which sends \(e\) to \(-e\), and analyticity on the fixed selected gap. In particular the full fast vacuum rank-one projectors obey

\[
\left\|\partial_e(P'_v-P'_w)|_{e=0}\right\|_{\rm HS}^2
=\frac{8\ell}{R^2}(1-c^2)>0\quad\text{if }|c|<1.
\tag{27}
\]

But \(\delta^2=8\ell R^2e^2\), so \(\delta=0\) at that base point. Therefore an unweighted pointwise estimate of the derivative difference by \(C\delta\) is false. The norm-dispersion upper bound (1) is compatible with this nonzero normal derivative. This does not identify the physically graph-dressed overlap with the scalar overlap, nor does it by itself exclude cancellations in a particular combined differentiated physical operator.

The same example shows why the bulk weight in \(\delta^2\) is necessary. Set \(e=\zeta/\sqrt\ell\), with fixed small nonzero \(\zeta\), and take \(|c|<1\). The unweighted internal curvature tends to zero as \(\ell^{-1}\), whereas the pair fidelity tends to
\(\exp[-4(1-c^2)\zeta^2/R^2]<1\). A rank-independent upper bound by the unweighted commutator norm squared would therefore be false.

## Two-sided dispersion

Write \(\mathfrak W=\delta^2\). For the actual bounded scalar label weights, let

\[
\Phi_0=\int w_g|\Omega'_g\rangle\langle\Omega'_g|\,dg,
\qquad d_0=1-\|\Phi_0\|,
\]
\[
D_2=\iint w_gw_h
\bigl(1-|\langle\Omega'_g,\Omega'_h\rangle|^2\bigr)\,dg\,dh.
\tag{28}
\]

The accepted actual compatibility calculation gives \(d_0\le D_2\le2d_0\) and
\(d_0\ge c\min\{1,\mathfrak W\}\). The pairwise upper bound (1), together with the trivial upper bound one, therefore proves

\[
\boxed{
c\min\{1,\mathfrak W\}\le d_0\le D_2
\le C\min\{1,\mathfrak W\}.
}
\tag{29}
\]

Thus the scalar dispersion of the actual modified selected lines is comparable to the full rank-weighted child curvature. The lower bound uses the accepted bounded spinor-frame weights; the individual pair upper bound does not require any weight. Locally \(\mathfrak W\) itself is comparable to \(d_0\). In this region \(d_0=0\) is equivalent to both child tuples being commuting. This assertion concerns the actual modified vacua in their common fiber and does not invoke the old component-slice common-kernel result.

The common reference also gives a concrete finite-geometry substitute for choosing nearby commuting matrices: no commuting approximation, eigenbasis of commuting blocks, or distance-to-commuting theorem is required. All of its matrices are smooth functions of the actual tuple as long as the fixed gaps remain open. This smoothness alone gives no curvature factor in their normal derivatives.

## Full slow-spin column

Use the actual common density-flat fiber and the notation of the accepted corrected-vacuum compatibility theorem. Let

\[
\widehat V_g=e^{-G_g}(J_g-Y_g)(I+Y_g^*Y_g)^{-1/2},
\qquad Y_g=E_g'^\dagger B_{0,g},\qquad
\|Y_g\|\le Cs^{-1/2}.
\tag{30}
\]

Here \(G_g\) is the full graph Spin logarithm and every column acts on the entire slow spinor module. Define

\[
Y_{r,g}=Y_g+G_{1,g}J_g,\qquad
R_g=(J_g-Y_{r,g})(I+Y_{r,g}^*Y_{r,g})^{-1/2}.
\tag{31}
\]

The accepted actual graph calculation gives

\[
\|\widehat V_g-R_g\|\le C/s,
\qquad \|Y_{r,g}\|\le Cs^{-1/2}.
\tag{32}
\]

For \(\mathfrak W\le\delta_0^2\), choose a local normalized reference section \(\Omega_*\), and align each actual scalar phase by

\[
a_g=\frac{\langle\Omega'_g,\Omega_*\rangle}
{|\langle\Omega'_g,\Omega_*\rangle|}.
\tag{33}
\]

After decreasing \(\delta_0\), the denominator is uniformly positive by (21). These are scalar phases. They act as scalar multiples of the identity on \(\mathscr S\); no slow-spin polar decomposition or deletion of slow Clifford components is made. Then

\[
\|a_gJ_g-J_*\|\le C\sqrt{\mathfrak W},
\qquad
\|a_g\widehat V_g-J_*\|
\le C\bigl(\sqrt{\mathfrak W}+s^{-1/2}\bigr).
\tag{34}
\]

The cut columns obey the same estimates with an exponentially small addition. It follows in particular that

\[
\boxed{
\|\widehat P_g-\widehat P_h\|^2
\le C\bigl(\mathfrak W+s^{-1}\bigr),
\qquad \widehat P_g=\widehat V_g\widehat V_g^*.
}
\tag{35}
\]

This is a bound on the full physical fiber projections, uniform on every slow spinor. It keeps the actual graph Spin factors through (30)–(32). Its \(s^{-1}\) floor is not replaced by a curvature factor without further information about the odd trial.

More precisely, let

\[
\Delta Y_{r,gh}=a_gY_{r,g}-a_hY_{r,h}.
\tag{36}
\]

Expansion of the two normalization factors in (31), whose differences from the identity are \(O(s^{-1})\), gives the sharper structural comparison

\[
\boxed{
\|a_g\widehat V_g-a_h\widehat V_h\|
\le C\sqrt{\mathfrak W}
+\|\Delta Y_{r,gh}\|+C/s.
}
\tag{37}
\]

The even scalar-vacuum difference and the odd difference in (36) lie in orthogonal fast-parity sectors before the \(O(s^{-1})\) normalization and graph remainder. Consequently (37) isolates the exact additional term needed for a sharper physical comparison. No equality or curvature bound for \(\Delta Y_{r,gh}\) is inferred from (1).

There is also a two-sided statement for the averaged physical projection defect. Put
\(\widehat A=\int w_g\widehat P_gdg\) and
\(\widehat d=1-\|\widehat A\|\). The parity coercivity from the preceding batch and (29) give

\[
\left(\sqrt{c\min\{1,\mathfrak W\}}-C/s\right)_+^2
\le\widehat d.
\tag{38}
\]

For the upper bound, test \(\widehat A\) on \(J_*\eta\), with \(\|\eta\|=1\), and use (34). Together with the trivial upper bound one, this gives

\[
\boxed{
\widehat d\le C\min\{1,\mathfrak W+s^{-1}\}.
}
\tag{39}
\]

The different floors in (38) and (39) are deliberate. The lower theorem uses fast parity and the dressed norm capture; the upper theorem retains the unresolved odd column difference.

## Paid curvature collar

Suppose an ordinary physical canonical coefficient \(f\) has been constructed with support in \(\mathfrak W\le2t\), using a separately justified cutoff and its actual derivative cost. Then all the preceding fiber bounds apply pointwise to this same coefficient. In particular,

\[
\|(a_gJ_g-a_hJ_h)f\|^2\le Ct\|f\|^2,
\qquad
\|(a_g\widehat V_g-a_h\widehat V_h)f\|^2
\le C(t+s^{-1})\|f\|^2,
\tag{40}
\]

and the common frozen source obeys

\[
\sum_{\beta=1}^{16}\|E'_{v_\beta}J_*f\|^2
\le C\lambda t\|f\|^2.
\tag{41}
\]

These conclusions require no derivative of the phase choices (33). They do not assert that an unmodified spectral filter preserves an original packet's curvature moment. They apply only after the actual coefficient has the stated support. The [paid postfilter curvature collar](core-quadratic-curvature-collar.md) provides this premise with its stated norm and form costs.

Equation (41) is still much larger than a mass-order physical source for the proposed slowly shrinking collar. For example \(t=h^{1/12}\) gives \(\lambda t\asymp h^{5/6}\), whereas the mass scale is \(h^{5/3}\). More importantly, the full physical charge also differentiates the reference column and the phase in (33). Thus neither (40) nor (41) is promoted to a physical mass-energy estimate. They provide a genuine geometry comparison that can be combined with a separately proved native charge lift.

## Derivative and source boundary

The Pauli calculation (22)–(27) shows that an estimate of the form
\(\|\nabla(P'_g-P'_h)\|\le C\sqrt{\mathfrak W}\) fails, even at a commuting background. The normal derivative need not vanish when the value of the difference vanishes. Consequently differentiating (34) or (40) as if its right side were a derivative budget would lose a real leading term.

The new source estimate (20b) removes every curvature-free term from the common **frozen** sixteen-charge residual. It does not remove the curvature-free differentiated trial contribution \(D_+Y_g\), the full Gauss/metric return, or the ordinary derivative of \(J_*\). A physical mass-order comparison needs their combined operator cancellation or a native correction with its graph-domain estimates. The companion [physical lift](core-quadratic-curvature-lift.md) supplies such a correction, with its own reconstruction and support scope; it does not obtain that conclusion by differentiating the scalar overlap bound.

## Source record

The unit ENTRY was read in full at the start of batch 58. The accepted exact quadratic kinetic/graph formulas, modified selected gap, Dirac gap, actual corrected-column estimate, and batch-57 full-curvature coercivity were used at their stated scope through the direct links above. The [actual Pauli matrix jet](core-quadratic-projected-connection.md) supplies (23)–(24); its pairwise fidelity and normal-derivative consequences are new here. No unchanged result was independently re-audited.

One existing helper derived the common horizontal reference, its Hilbert–Schmidt residual, and the Pauli pair consequence. Its full new temporary proof was read before synthesis. No new agent tree, external retrieval, numerical research computation, partner-local or partner-linked input, other research unit, excluded batch-30 source, forum action, index edit, or git operation was used in this task.

## Fifty-ninth batch continuation

The fifty-ninth batch gives a [finite peeled-cluster construction and actual diffuse-bulk example](core-quadratic-cluster-geometry.md). Its frozen admissible bulk has vanishing weighted curvature but fixed Hilbert–Schmidt distance from every commuting tuple. This refines the geometric scope of the dispersion comparison; it is not a physical low-state example.
