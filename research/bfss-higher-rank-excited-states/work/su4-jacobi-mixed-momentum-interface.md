# SU(4) Jacobi mixed momentum interface

Date: 2026-10-23. Batch: 079. Status: exact mass-weighted Jacobi geometry, compatible full-form frames on the common fine model, a quantitative positive-child-energy clearance on the union of low coarse caps, and an ordered critical probe endpoint on that localized output. The local coarse mixed norms are not equivalent under substitution of a different outer cap; the obstruction is explicit below. An actual off-shell weighted inverse retains its original cutoff currents. The unit [ENTRY](../ENTRY.md) was read fully for this batch.

The inputs are the accepted [mixed deep-product selection](su4-mixed-deep-product-selection.md), [asymmetric product source return](su4-asymmetric-product-source-return.md), and the positive-child critical endpoint in [probe return first moment](su4-probe-return-first-moment.md). The new [coherent two-pair cap source](su4-two-pair-coherent-cap-source.md) supplies the literal source-metric placement of a joint fine frame. No previous certificate or calculation is rerun, and no new interacting squared-resolvent theorem is asserted.

## Actual center metric

Fix one \(211\) refinement: a surviving pair \(A\) of mass two and singleton centers \(B,C\) of mass one. Remove their center of mass, so \(2A+B+C=0\), and use the \(22\)-adapted Jacobi coordinates

$$
X=\frac{C-B}{\sqrt2},\qquad
Y=\frac{B+C}{2}-A.
\tag{1}
$$

Indeed
\(A=-Y/2\), \(B=Y/2-X/\sqrt2\), \(C=Y/2+X/\sqrt2\), and the original mass metric is exactly

$$
2|dA|^2+|dB|^2+|dC|^2=|dX|^2+|dY|^2.
\tag{2}
$$

The two \(31\) outer coordinates, for the clusters \((A,B)|C\) and \((A,C)|B\), are

$$
Y_+=\sqrt{\frac23}X+\frac1{\sqrt3}Y,
\qquad
Y_-=-\sqrt{\frac23}X+\frac1{\sqrt3}Y.
\tag{3}
$$

One compatible choice of inner coordinates is
\(X_+=-X/\sqrt3+\sqrt{2/3}Y\) and
\(X_-=X/\sqrt3+\sqrt{2/3}Y\). Each displayed two-by-two transformation is orthogonal; its absolute Jacobian is one. The same matrices act on the canonical momenta.

Let \(p,q\) be conjugate to \(X,Y\), and set

$$
\begin{aligned}
q_0&=q,&
q_+&=\sqrt{2/3}\,p+q/\sqrt3,&
q_-&=-\sqrt{2/3}\,p+q/\sqrt3,\\
T_j&=\tfrac12|q_j|^2\quad(j=0,+,-),&
T_{\mathrm f}&=\tfrac12(|p|^2+|q|^2).
\end{aligned}
\tag{4}
$$

The exact relation is

$$
\boxed{T_{\mathrm f}=\frac34(T_++T_-)+\frac12T_0.}
\tag{5}
$$

The absolute scalar products of two distinct outer axes are \(1/3\) for \((+,-)\), and \(1/\sqrt3\) for \((0,+)\) or \((0,-)\). In particular no two outer axes are orthogonal. The common center kinetic operator is invariant under a passive Jacobi change, while the three individual outer kinetic operators are different physical observables.

All assertions concern this one actual mass pattern and its three coarse parents. Relabeling a different retained pair requires its corresponding actual source identification; it is not an equal-three-mass substitution.

## Joint fine frame

Let \(A\ge0\) be an independent retained child Hamiltonian, possibly the complete physical \(H_2\), and put
\(K_{\mathrm f}=A+T_{\mathrm f}\). Use the full form
\(\mathcal Q=D((K_{\mathrm f}+m)^{1/2})\), \(m\ge1\), and total center radius
\(\rho=\langle X,Y\rangle\). Write
\(\mathcal D_t=\{u:\rho^tu\in\mathcal Q\}\) and
\(\mathcal Y_t=(\mathcal D_{-t})^*\).

Choose the same smooth squared frame as in the deep-product note,

$$
\kappa_0^2+\kappa_1^2=1,\qquad
\kappa_0=1\text{ on }[0,\nu],\qquad
\kappa_0=0\text{ on }[2\nu,\infty),\qquad \nu>0.
\tag{6}
$$

For \(\epsilon=(\epsilon_0,\epsilon_+,\epsilon_-)\in\{0,1\}^3\), define the exact commuting fine multipliers

$$
k_\epsilon=\prod_{j=0,+,-}\kappa_{\epsilon_j}(T_j),
\qquad
\sum_\epsilon k_\epsilon^2=I.
\tag{7}
$$

These are an overlapping frame, not disjoint spectral projections. The analysis map \(\Pi u=(k_\epsilon u)_\epsilon\) is an isometry in the unweighted fine Hilbert space, with synthesis \(\Pi^*(u_\epsilon)=\sum_\epsilon k_\epsilon u_\epsilon\). Its range retains the relations
\(k_\epsilon u_{\epsilon'}=k_{\epsilon'}u_\epsilon\).

Every cap is bounded on each fixed weighted full form \(\mathcal D_t\) and its dual. The nonconstant part of one cap is a Schwartz convolution in its nine-dimensional outer subspace, with identity in the orthogonal subspace. Peetre's inequality for \(\rho\) and weighted Young bounds prove weighted Hilbert boundedness. The constant free momenta commute with the caps, and \(A^{1/2}\) commutes with both caps and center weights. The product rule for \(\rho^t\) then proves the full-form assertion. This accounts for the weight-cap commutator; it does not pretend that a position weight commutes with a Fourier cap.

For \(1/2<s<1\), there are two useful, distinct joint norms:

$$
\begin{aligned}
\|u\|_{\mathfrak D_{\mathrm{strong}}}^2
&=\|k_{000}u\|_{\mathcal D_{-1}}^2
+\sum_{\epsilon\ne000}\|k_\epsilon u\|_{\mathcal D_{-s}}^2,\\
\|u\|_{\mathfrak D_{\mathrm{weak}}}^2
&=\sum_{\epsilon\ne111}\|k_\epsilon u\|_{\mathcal D_{-1}}^2
+\|k_{111}u\|_{\mathcal D_{-s}}^2.
\end{aligned}
\tag{8}
$$

The first is critical only where all three caps are low. The second is critical wherever at least one cap is low. For either choice, with its displayed weight \(w_\epsilon\in\{1,s\}\), the exact positive dual is the quotient norm

$$
\|f\|_{\mathfrak Y}^2
=\inf_{f=\sum_\epsilon k_\epsilon f_\epsilon}
\sum_\epsilon\|f_\epsilon\|_{\mathcal Y_{w_\epsilon}}^2.
\tag{9}
$$

It is not the norm obtained by applying the caps to a source and ignoring their overlap metric.

On the same total-center form space, the individual tree norms are
\(\|u\|_{\mathfrak D_j}^2=
\|\kappa_0(T_j)u\|_{\mathcal D_{-1}}^2+
\|\kappa_1(T_j)u\|_{\mathcal D_{-s}}^2\). Then

$$
\boxed{
\|u\|_{\mathfrak D_{\mathrm{strong}}}^2
\asymp\sum_j\|u\|_{\mathfrak D_j}^2,
\qquad
\|u\|_{\mathfrak D_{\mathrm{weak}}}
\le C\|u\|_{\mathfrak D_j}\quad\text{for each }j.
}
\tag{10}
$$

For the first comparison, use the exact reconstruction
\[
\kappa_i(T_j)u
=\sum_{\epsilon:\epsilon_j=i}
\left(\prod_{r\ne j}\kappa_{\epsilon_r}(T_r)\right)k_\epsilon u.
\]
A high tree component uses only joint components with that high label. Conversely every nonzero joint label contains a high tree component. Boundedness of the other caps and \(\mathcal D_{-s}\hookrightarrow\mathcal D_{-1}\) prove the two directions. The second comparison follows in the same way, retaining the weaker weight on every cell with a low label.

Both exact dual pairs in (8)–(9) admit the actual selected fine-product inverse

$$
\boxed{
(K_{\mathrm f}-z)^{-1}_\pm:
\mathfrak Y\longrightarrow\mathfrak D
\quad\text{uniformly on a fixed bounded real energy window.}
}
\tag{11}
$$

Indeed each matrix entry is \(R_K(z)k_\epsilon k_{\epsilon'}\). If both assigned weights are one, use the full critical product theorem. Otherwise at least one factor contains \(\kappa_1(T_j)\), so its support has \(T_{\mathrm f}\ge\nu\). Insert a fixed smooth radial function of \(T_{\mathrm f}\), equal to one there and vanishing near zero, before the unchanged product of caps. The momentum-separated full-form theorem then applies with both endpoint weights above \(1/2\). This uses the caps' bounded weighted maps and never commutes a cap through a position weight. Critical entries have the established strong selected continuity; the other entries have norm continuity. Every child ground state, positive atom, continuous component and spectator charge remains in (11).

A passive Jacobi unitary preserves \(\rho\), the full form and the quotient pairing, and transports every labelled \(T_j\) to that same observable in the new coordinates. It therefore gives an exact unitary identification of the corresponding transported frame. Substituting the new chart's own outer cap for a transported cap is a different operation.

## Actual mismatch obstruction

Two distinct tree caps need not induce equivalent mixed norms. Choose a nonzero Schwartz function \(v\) whose Fourier support lies in an open region where tree \(a\) is on its pure low plateau and tree \(b\) is on its pure high plateau. Such a region exists because the two outer axes are not parallel. Tensor it with one fixed child form vector, and translate in a fixed center direction \(\omega\):

$$
u_R(X,Y)=R\,v((X,Y)-R\omega).
\tag{12}
$$

Then \(\|u_R\|_{\mathfrak D_a}\asymp1\), whereas
\(\|u_R\|_{\mathfrak D_b}\asymp R^{1-s}\to\infty\). The full form causes no change to this power: all constant momentum and child-form factors are translated with the same vector. Thus relabeling these caps gives an unbounded transition in one direction. Replacing the factor \(R\) by \(R^s\) gives a weakly null bounded sequence with nonvanishing image under \(\kappa_1(T_b)-\kappa_1(T_a)\); that difference is not compact on the regular weighted graph either.

This is a zeroth-order mismatch. It is different from the commutator of one fixed cap with a slowly varying spatial incidence cutoff, which has a derivative gain. It also distinguishes the two joint norms in (8): the weak frame cannot be promoted to the strong frame on mismatch cells by a bounded identity map.

The issue can occur on an actual fine energy shell. If \(T_a=0\), then a momentum in the remaining Jacobi direction has
\(T_b=(1-|v_a\cdot v_b|^2)T_{\mathrm f}\). Thus whenever the available fine kinetic energy exceeds \(2\nu/(1-|v_a\cdot v_b|^2)\), it can lie on the pure low/high mismatch plateaus. At the exact opening \(E=e\), on the other hand, all free momenta can vanish. No positive parent energy alone removes that opening.

## Positive child energy on the union of low caps

Fix a parent energy interval \(I=[E_{\min},E_{\max}]\), \(E_{\min}>0\), and an energy-localization width \(\delta>0\). On the joint spectral region

$$
|A+T_{\mathrm f}-E|\le\delta,
\qquad E\in I,
\tag{13}
$$

nonnegativity of the entire child implies \(T_{\mathrm f}\le E+\delta\). Suppose one outer energy obeys \(T_a\le2\nu\). For another outer axis let \(c=|v_a\cdot v_j|\ge1/3\). Decomposing its momentum in the \(a\)-adapted Jacobi coordinates and applying a weighted two-term square estimate gives

$$
T_j\le(1-c^2/2)T_{\mathrm f}+2T_a.
\tag{14}
$$

For instance choose the square-estimate parameter \(c^2/[2(1-c^2)]\); its two coefficients are \(1-c^2/2\) and \(2-c^2\le2\). Therefore every shifted coarse child parameter, including the original low one, satisfies

$$
\boxed{
E-T_j\ge\lambda_*:=\frac{E_{\min}}{18}-\delta-4\nu>0
\quad\text{if}\quad
\delta+4\nu<\frac{E_{\min}}{18}.
}
\tag{15}
$$

For the original low axis, the direct bound \(E-T_a\ge E_{\min}-2\nu\) is stronger. Thus (15) holds on every joint cell except the all-high cell, provided the fine energy localization (13) is also present. It is not a claim that a positive child parameter avoids child thresholds or point eigenvalues.

Equation (5) also gives the useful sharp support bounds: all three low supports \(T_j\le2\nu\) imply \(T_{\mathrm f}\le4\nu\), and the three low plateaus imply \(T_{\mathrm f}\le2\nu\). Equality is possible with perpendicular \(p,q\) of equal length. On an exact energy shell these statements only place the retained child energy at least \(E-4\nu\); they do not remove an atom there. A cap of the invariant total kinetic energy consequently cannot be substituted for each coarse outer cap without retaining the mismatch cells.

## Ordered positive probe endpoint

Fix a coarse tree \(j\), and use its unchanged translation-invariant actual probe return before a physical outer spatial cutoff is inserted:

$$
T_{B,j}(z)
=C_3^*Q_d(z)\,Q(h_3+T_j-z)^{-1}Q\,
Q_d^\#(z)(B_3\otimes1).
\tag{16}
$$

The child point projection in \(Q\) is the complete projection in a fixed compact positive interval covering the parameters used below. Its exact poles stay in the separate original point coordinates. The ground branch and every remaining coordinate remain in the complete border. The [critical positive-child probe theorem](su4-probe-return-first-moment.md), equation (6), applies to (16) with a smooth cutoff \(\theta(E-T_j)\) supported in that positive interval; it is independent of the low-child Hölder result near zero.

Let \(P_j\) extract one actual proper source output that corresponds to the specified \(211\) refinement, in its original source metric. Its restored fine operator is
\(\ell_j=E_{\mathscr E}+T_{\mathrm f}\), with the complete fixed positive leaf-energy matrix. Choose a real \(\chi_\delta\) supported in \([-\delta,\delta]\), equal to one on \([-\delta/2,\delta/2]\). On any joint cell \(\epsilon\ne111\), define the fine-output observation in this exact order:

$$
\mathcal O_{\epsilon,j}(E)
=\chi_\delta(\ell_j-E)\,k_\epsilon P_j.
\tag{17}
$$

It acts on the proper output, not on the finite probe input or on an arbitrary full \(H_3\) vector. By (15), choose \(\theta=1\) on \([\lambda_*,E_{\max}]\), with compact positive support inside the fixed admitted child interval. The fine multipliers in (17) commute with \(T_j\), and its support gives \(\mathcal O_{\epsilon,j}=\mathcal O_{\epsilon,j}\theta(E-T_j)\). The actual translation invariance of (16) in the outer variable then proves the exact ordered identity

$$
\boxed{
\mathcal O_{\epsilon,j}(E)T_{B,j}(z)
=\mathcal O_{\epsilon,j}(E)
T_{B,j}(z)\theta(E-T_j).
}
\tag{18}
$$

All the fine output multipliers in (17) are bounded on the total-weight source space, uniformly in \(E\in I\). The energy multiplier's corresponding bound is proved below. The positive-child theorem supplies both its critical endpoint and the unweighted symbol bound in its equation (15). Interpolation of these actual Hilbert maps, with their selected norm-continuous boundaries, therefore gives

$$
\boxed{
\mathcal O_{\epsilon,j}(E)T_{B,j}^{\pm}(E):
L^2_{-t}(y_j;\mathbb C^m)\longrightarrow X_{-t}^{\mathrm{fine}},
\quad 0\le t\le1,
\quad\text{bounded and norm continuous on each selected side.}
}
\tag{19}
$$

Taking \(t=1\) gives the critical forward endpoint for the weak frame. Taking \(t=s\) gives the regular forward endpoint on a mismatch cell of the strong frame when its input is actually supplied in \(L^2_{-s}\). This is a common-domain option for the intersection norm in (10); it is not an upgrade of a critical \(L^2_{-1}\) input to a regular output. No fine inner-momentum cap has been defined on the probe space. Physical conic multipliers may be composed afterward in their original slots; (18) does not move them through \(T_{B,j}\).

The reflected conclusion is the adjoint map from \(X_t^{\mathrm{fine}}\) to \(L^2_t(y_j)\), with the order \(T_{B,j}^{\mp}(E)^*\mathcal O_{\epsilon,j}(E)^*\). It is not a negative-weight map from a critical proper field to a probe field of weight \(-s\). Nor does the positive child interval permit omission of the exact point poles: those remain principal throughout this use of the reduced probe theorem. Pulling a complete coarse source into the common \(-s\) mismatch domain still requires its literal coherent extraction and metric placement.

## Actual off-shell inverse

The complement of (13) has a weighted inverse that can be proved directly in the same fine model. For \(z=E+i\eta\), \(E\in I\), define

$$
Q_E=1-\chi_\delta(K_{\mathrm f}-E),
\qquad
R_{\mathrm{off}}(E,z)
=Q_E(K_{\mathrm f}-z)^{-1}.
\tag{20}
$$

The quotient has no singularity at \(\eta=0\): on the support of its numerator, \(|K_{\mathrm f}-E|\ge\delta/2\). For every fixed finite spatial exponent \(t\),

$$
\boxed{
R_{\mathrm{off}}(E,z):\mathcal Y_t\longrightarrow\mathcal D_t,
\qquad
Q_E:\mathcal D_t\longrightarrow\mathcal D_t,
}
\tag{21}
$$

uniformly for \(E\in I\), \(|\eta|\le1\), with norm-continuous dependence on the parameters. This is preservation of the displayed weight, not a conversion from a critical negative weight to a stronger regular negative weight.

To prove (21), resolve \(A\) with parameter \(\lambda\ge0\) and Fourier transform all eighteen center variables. The exact multiplier is

$$
m_{E,\eta}(\lambda,p)
=\frac{1-\chi_\delta(\lambda+|p|^2/2-E)}
{\lambda+|p|^2/2-E-i\eta}.
\tag{22}
$$

Let \(D_i\) range over \(\sqrt m\), the free momentum components divided by \(\sqrt2\), and \(A^{1/2}\). Each full graph block \(D_iR_{\mathrm{off}}D_j\) has multiplier \(d_i d_jm_{E,\eta}\). Its numerator is bounded by a constant times \(\lambda+|p|^2+m\); its denominator has the displayed fixed clearance and grows with that same quantity at high energy. All finitely many \(p\)-derivatives needed for a prescribed weight are uniformly bounded in \(\lambda,p,E,\eta\). The same is true after a parameter difference quotient, and for the energy-cutoff multipliers.

Integer weighted \(L^2\) bounds follow from the exact identities
\([x_k,m(D,A)]=i(\partial_{p_k}m)(D,A)\) and their finite iterates. Adjunction handles negative weights, and interpolation handles intermediate fixed powers. Representing a full source by the adjoints of \((\rho^{-t}D_i)_i\) therefore bounds
\(\rho^tD_iR_{\mathrm{off}}D_j\rho^{-t}\) on \(L^2\), which is exactly (21), including both derivative slots and the complete child form. This proof uses the actual symbol (22), not an unspecified weighted elliptic multiplier principle. It also proves the weighted boundedness of \(\chi_\delta(\ell_j-E)\) used in (17).

For an admitted weighted form field satisfying \((K_{\mathrm f}-z)u=f\), the exact off-shell identity is
\(Q_Eu=R_{\mathrm{off}}(E,z)f\). It extends from the core to \(\mathcal D_t\to\mathcal Y_t\) by the proved maps, so the off-shell forcing may have that same negative weight. This does not apply the full threshold inverse to such forcing.

Let \(c(X,Y)\) be one actual smooth fine-center incidence cutoff, with its admitted conic derivative bounds and fixed inner collar. Then

$$
\boxed{
cQ_Eu
=R_{\mathrm{off}}(E,z)
\bigl(cf+[K_{\mathrm f},c]u\bigr)
+[c,Q_E]u.
}
\tag{23}
$$

The first commutator is the literal free-center current
\(-\nabla c\cdot\nabla-\tfrac12\Delta c\), while \(A\) commutes with this center multiplier. It maps \(\mathcal D_t\to\mathcal Y_{t+1}\) for the stated \(O(\rho^{-1})\), \(O(\rho^{-2})\) derivatives. The energy-cutoff commutator maps \(\mathcal D_t\to\mathcal D_{t+1}\): the compact total-energy Fourier kernel is uniformly Schwartz in the center displacement, even after the child spectral integral, and its multiplier difference has the same one-power conic gain. The analogous fixed-cap commutator has this gain as well. These are bounded placements; no compactness in a complete spectator space is inferred merely from the gain.

Equation (23) retains every term generated by changing the order of a physical incidence and the off-shell selection. A physical cutoff with child or fast-coordinate dependence requires its own actual charge-form commutator estimate; the center calculation does not replace it.

## Coherent source order and remaining boundary

The actual two-pair source split is the one in [coherent cap source](su4-two-pair-coherent-cap-source.md), equations (4) and (7). In particular, the original \(S,N,W,G\) commute with their own outer \(T_y\), while a rotated Jacobi cap remains on the common fine input. For an original supported source column \(\mathcal C\), the frame refinement is \(\mathcal C\Pi^*\), and its complete Gram is \(\Pi\mathcal C^*\mathcal C\Pi^*\), including all cross entries. On the compatible range it reconstructs exactly \(\mathcal C\Pi^*\Pi=\mathcal C\). It does not move a cap through the fast section or replace the physical Gram by identity.

If a local section is defined only on a padded exterior, its original supported extension and fixed core companion remain inside \(\mathcal C\). A Fourier cap is not assumed to preserve a raw Dirichlet core. The new frame is composed on the right of that complete column, with the already identified core and cutoff sources retained.

The results give a compatible fine model and an actual critical forward probe placement on its energy-localized mismatch output. They do not identify either joint fine norm with every complete coarse physical outer norm. The other Jacobi caps involve a resolved inner free momentum; that momentum is unavailable as a commuting observable on a general full \(H_3\) child or a finite probe coordinate. The full retained extraction, its kinetic connection and the physical source metric must still carry those transitions. Equations (12), (18), and (23) isolate respectively the noncompact cap substitution, the admissible ordered probe endpoint, and the off-shell source terms that such a global assembly must retain.
