# Spectator planar tail weighted current

Date: 2026-10-22. Batch: 073. Status: a new full-operator radial current and weighted graph estimate in a planar outgoing phase cone, with the actual lateral observation and domain completion retained; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully, together with the current status and the batch-069 quantum boundary notes. Inputs are the accepted [complete planar profile](spectator-planar-c-escape.md), the validated [finite-flight attachment](spectator-planar-finite-flight.md), its [tail graph](spectator-planar-tail-graph-bound.md), and the actual [full operator](weighted-quartic-core-operator.md). No old coefficient certificate or validated flight is rerun.

## Result

The actual planar outgoing characteristic has a radial escape observable whose derivative is positive of order \(r^2\), where \(r=|c|\). This yields a weighted estimate for the complete forty-five-variable operator. Its lateral term observes every mode which can leave the planar phase cone; it is not deleted by the existence of the attached scalar orbit.

For suitable fixed nested outgoing cones and a fixed sufficiently large \(R_0\), the estimate on the physical compact smooth core is

$$
\boxed{
h\,\mathcal X_h(u)
\le C\|P_{h,\zeta}u\|
+Ch\,\mathcal Y_h(u)
+ChR_0\,\mathcal Z_h(u)
+O_N(h^N)\|u\|.
}
\tag{1}
$$

Here \(\mathcal X_h\) is the full weighted norm \(r\) times localization to the inner planar cone, defined precisely below; \(\mathcal Y_h\) is its weighted lateral-cone observation; and \(\mathcal Z_h\) is a bounded observation on the fixed inner radial collar. The full Clifford and physical coefficient fibers are retained. The constants may depend on the fixed cones and \(R_0\), but not on \(h\). The real parameter \(\zeta\) may range in any fixed compact set.

Equation (1) extends to the closure of the physical core in the minimal graph norm augmented by the displayed side and inner observations. Identifying that closure with every minimal-domain vector having a finite side observation is a separate density question; it is not assumed here.

This is the actual full-operator weight needed by the finite-endpoint discussion. It does not give an unconditional endpoint trace theorem or a lower bound for the global matching row.

## Actual planar cone

Use the canonical coordinates and complete kinetic matrix

$$
q=(s,c,a,b),\qquad
G=\operatorname{diag}(I_5,-\mu I_7,-3\mu I_3/2,I_{30}/2),
$$

$$
P_{h,\zeta}=\operatorname{Op}_h^w(p)+hF(q)-\zeta h^{4/3},
\qquad p=\tfrac12p_q^{\mathsf T}Gp_q+V_4(q).
\tag{2}
$$

The repeated letter \(p\) in \(\operatorname{Op}^w(p)\) denotes the scalar Hamiltonian; \(p_q\) denotes the full momentum vector. The exact matrix coefficient is

$$
F(q)=F_1(s)+F_r(b).
\tag{3}
$$

In particular it is independent of every spin-three coordinate and momentum. All its matrix entries remain present.

Let \(e\) be the trace-unit planar cubic from the accepted profile, and let \(\mathcal O=SO(3)e\). Its complete scalar coefficients satisfy

$$
V_4(e_c)=\frac34,\qquad
\nabla_cV_4(e_c)=3e,
\qquad
\alpha=\sqrt{\frac3{2\mu}}.
\tag{4}
$$

For \(r=|c|>0\), a planar outgoing cone is described by small fixed bounds on

$$
\operatorname{dist}(c/r,\mathcal O),\qquad
\frac{|s|+|a|+|b|}{r},\qquad
\frac{|p_s|+|p_a|+|p_b|}{r^2},\qquad
\left|\frac{p_c}{r^2}+\alpha\frac c r\right|.
\tag{5}
$$

Every configuration and momentum is allowed to vary in this cone. It is an open full-phase neighborhood of the outgoing planar characteristic; it is not the classical codimension-three stable manifold. The defining quantities and smooth tubular cutoffs can be chosen invariant under the physical compact group, including the six-copy perpendicular action.

Choose nested fixed cones \(\mathcal C_0\Subset\mathcal C_1\Subset\mathcal C_2\) of the form (5). Their widths will be small enough for the positivity below. Let \(\chi\) be a real scalar cutoff equal one on \(\mathcal C_0\), supported in \(\mathcal C_1\), and homogeneous of degree zero under the quartic scaling \(q\mapsto tq,\ p_q\mapsto t^2p_q\). A fixed side cutoff \(\gamma\), supported in \(\mathcal C_2\setminus\mathcal C_0'\) for a smaller inner cone, equals one near all angular transitions of \(\chi\) and near the required symbol-calculus padding. This is the lateral observation in (1).

## Radial derivative

The scalar observable is

$$
a_0(q,p_q)=-\frac{c\cdot p_c}{|c|^2}.
\tag{6}
$$

On (5), \(a_0\asymp r>0\). Direct differentiation in the actual canonical variables gives

$$
\boxed{
H_pa_0
=\mu\frac{|p_c|^2}{r^2}
-2\mu\frac{(c\cdot p_c)^2}{r^4}
+\frac{c\cdot\nabla_cV_4(q)}{r^2}.
}
\tag{7}
$$

At \(q=re_c,\ p_c=-\alpha r^2e\), with all other coordinates and momenta zero, (4) yields

$$
H_pa_0
=-\mu\alpha^2r^2+3r^2
=\frac32r^2.
\tag{8}
$$

The expression \(r^{-2}H_pa_0\) is a smooth function of the normalized variables (5). Compactness of the planar orientation orbit therefore supplies fixed cone widths and \(c_0>0\) such that

$$
H_pa_0\ge c_0r^2
\quad\text{on }\mathcal C_2.
\tag{9}
$$

This proves positivity using the complete quartic potential. It does not discard the shear, spin-one, or perpendicular feedback. The scalar spectral shift in (2) commutes with the observable.

Let \(\vartheta(r/R_0)\) be a fixed smooth radial cutoff, zero for \(r\le R_0\) and one for \(r\ge2R_0\). Define

$$
a=\vartheta(r/R_0)^2\chi^2a_0.
\tag{10}
$$

The derivative of the angular cutoff contributes only in the side observation. The radial transition is outward oriented on the chosen cone; it may be kept with its favorable sign at principal level. For a simple uniform operator statement we retain the fixed inner collar as well. Thus

$$
H_pa
\ge c\,r^2\vartheta^2\chi^2
-C r^2\gamma^2
-C R_0^2\gamma_0^2,
\tag{11}
$$

where \(\gamma_0\) is a compact full-phase symbol on a fixed enlargement of \(R_0\le r\le2R_0\) and the same conic momentum window. No outer radial boundary occurs in (10).

## Full quantum estimate

Use a proper symmetric Weyl realization \(A_h\) of (10). Properness can be arranged so that its kernel only connects comparable configuration radii. On compact smooth inputs the operator and its commutator with (2) are therefore well-defined without imposing a condition at infinity.

The unlocalized radial differential observable obtained from (6) commutes exactly with the full matrix coefficient (3). Only the scalar phase cutoffs in (10) create a Clifford commutator. This is estimated in matrix norm, with no selected spinor.

The uniform calculus follows directly from quartic dilation. On a shell \(r\asymp R_j=2^jR_0\), set

$$
q=R_jQ,\qquad p_q=R_j^2P,
\qquad h_j=h/R_j^3.
\tag{12}
$$

After the unitary configuration dilation,

$$
P_{h,0}=R_j^4P_{h_j,0},\qquad
A_h=R_j\widetilde A_{h_j}.
\tag{13}
$$

The scalar and complete Clifford terms scale together: \(hF(R_jQ)=R_j^4h_jF(Q)\). The normalized symbols have compact phase support and uniform derivative bounds. Hence the normalized commutator has the positive principal symbol from (11), with a form error of order \(h_j\); the scalar higher Moyal term is smaller. In physical variables the error in \((i/h)[P,A_h]\) is \(O(h/R_j)\), compared with the principal size \(R_j^2\).

To specify the weighted norms, take a smooth bounded-overlap radial partition \(\psi_j(r)\) on \(r\ge R_0\), with its fixed inner padding. Let \(X_j,Y_j\) be proper order-zero phase localizations with symbols \(\psi_j\vartheta\chi\) and \(\psi_j\gamma\), using nested padding as required for the quadratic forms. Define

$$
\mathcal X_h(u)^2=\sum_{j\ge0}R_j^2\|X_ju\|^2,
\qquad
\mathcal Y_h(u)^2=\sum_{j\ge0}R_j^2\|Y_ju\|^2,
\qquad
\mathcal Z_h(u)=\|Z_0u\|,
\tag{14}
$$

where \(Z_0\) is the fixed inner-collar localization. These norms are equivalent, with the usual nested cutoffs, to the stated \(r\)-weighted inner and side observations. The definition (14) avoids assigning a pointwise support interpretation to a Weyl operator.

The partition is used to prove estimates for the single observable (10); it does not insert artificial radial exit currents. In particular, on the region where the partition sums to one its radial derivatives cancel in the principal commutator. Finite overlap and the uniform shell calculus give

$$
\|A_hu\|
\le C\bigl(\mathcal X_h(u)+\mathcal Y_h(u)+R_0\mathcal Z_h(u)\bigr)
+O_N(h^N)\|u\|.
\tag{15}
$$

The same shell estimate, positivity of the principal form (11), and sufficiently small \(h/R_0^3\) give

$$
\begin{aligned}
\langle u,i[P_{h,\zeta},A_h]u\rangle
\ge{}&c h\mathcal X_h(u)^2
-Ch\mathcal Y_h(u)^2
-ChR_0^2\mathcal Z_h(u)^2\\
&-O_N(h^N)\|u\|^2.
\end{aligned}
\tag{16}
$$

One way to make the remainder uniform over the infinite shell sum is to retain it with its shell factor. A normalized error of arbitrary order \(h_j^N\), multiplied by \(R_j^2\), has summable coefficients for \(N\ge1\). Errors of first order \(h_j\) on the inner cone are absorbed in its positive term; their padded support lies in the explicit side or inner observation. Proper localization and bounded overlap then sum the remaining norm squares. There is no assertion that a separate global operator-norm error \(O(h_j)\) can be summed without its shell support.

For the physical core,

$$
|\langle u,i[P_{h,\zeta},A_h]u\rangle|
\le2\|P_{h,\zeta}u\|\,\|A_hu\|.
\tag{17}
$$

Combining (15)–(17) and completing the elementary quadratic inequality proves (1). The estimate is on the full operator (2), not the quantization of a twelve-dimensional restriction.

## Domain and side source

Let \(\mathcal D_0\) denote the inherited physical compact smooth core. For fixed \(h\), let \(\mathcal X_{\mathrm{side,min}}\) be its closure in the norm

$$
\|u\|+\|P_{h,\zeta}u\|
+h\mathcal Y_h(u)+hR_0\mathcal Z_h(u).
\tag{18}
$$

Estimate (1) applied to differences makes all \(R_jX_ju\) Cauchy in their direct-sum Hilbert space. Their distributional limit is the corresponding localization of the minimal-domain limit. Thus (1) extends to (18), and its elements have the required finite \(r\)-weighted inner norm.

This argument proves a concrete continuous extension. It does not silently replace (18) by

$$
D(P_{\min})\cap\{u:\mathcal Y_h(u)<\infty\}.
\tag{19}
$$

A minimal graph approximation need not converge in the unbounded side weight. A separate density or bounded-regularization argument would be needed for that identification.

The scale of this observation is forced by the actual dynamics. For a degree-zero angular cutoff \(B\) in (5),

$$
H_pB=O(r),\qquad
[P_h,B]=h\operatorname{Op}_h(O(r))
+\text{lower terms}
\tag{20}
$$

on the conic characteristic window. The finite-flight source after such a localization is exactly

$$
BP_{h,\zeta}u+[P_h,B]u.
\tag{21}
$$

Consequently a tail continuation cannot be controlled by \(\|P_{h,\zeta}u\|\) alone unless this actual lateral observation is also bounded. Formula (1) supplies the radial weight inside the cone while retaining the side weight needed in (20)–(21). It does not make that side term small.

## Connection to the validated trajectory

The validated attachment reaches an actual tail tending to the planar profile. For every fixed cone width permitted in (9), this tail eventually enters its inner cone. Choose one such entry time strictly before its finite endpoint. Its radius \(R_1\) is finite, although no numerical upper bound for the first such entry is asserted here.

The preceding trajectory from its validated launch to this fixed \(R_1\) is a compact finite flight of the actual full polynomial vector field. Smooth dependence thickens it to full scalar phase caps. The new [canonical indicial geometry](spectator-planar-canonical-indicial.md) constructs nearby generic rank-five perpendicular data with zero spatial charge and an occupied momentum correction restoring energy and the remaining charge. The nonzero radial speed makes the energy constraint independent of the rotation constraints. Thus regular physical finite-flight caps exist arbitrarily close to the attached orbit. This uses nearby regular points; it does not identify the singular attached orbit itself with the principal physical stratum.

The accepted full-fiber Poisson construction quantizes that fixed finite flight with all forty-four tangential pairs and complete Clifford transport. It has a positive-flux source estimate \(C_{R_1}h^{-1}\) and nonvanishing transfer on packets centered in the smaller caps. This uses the validated connection to reach a genuine exterior cone beyond the old thin annulus. It does not say that the full nearby cap follows the planar tail to infinity: the stable tail has transverse codimension three.

The companion [radial endpoint analysis](spectator-planar-radial-endpoint-domain.md) proves a zero-amplitude minimal endpoint and a Hardy estimate for the exact scalar radial restriction, and states the additional full-operator transfer hypotheses. That scalar restriction is not a reducing quantum sector. The present estimate supplies a full-operator radial weight with its actual side term; it does not remove those hypotheses.

The companion [quantum tail calculation](spectator-planar-quantum-tail.md) retains the full transverse Fock evolution. In particular, fixed-chart finite-Fock compression and a finite Gaussian propagation budget cannot be interpreted as complete geometric loss, since the number of transverse states fitting in a fixed relative tail aperture grows toward the endpoint.

The separate [quantum aperture estimate](spectator-planar-quantum-aperture.md) optimizes arbitrary input squeezing in the exact principal quadratic pair. Its all-state spectral-cap bound distinguishes a necessary aperture condition from the balanced-Gaussian horizon. That principal-model estimate is not used to extend the actual nonlinear propagation interval or to remove the side observation in (1).

## Matching consequence and remaining condition

The new estimate makes one missing physical requirement explicit: a source-generated exterior solution would need a quantitative bound on \(\mathcal Y_h(u)\), together with the inner interface and a justified endpoint normal form, before the planar trajectory could yield a lower bound for the complete matching row

$$
\mathcal G_\lambda=
\begin{pmatrix}Q_\lambda\\I-\mathcal W_\lambda T_\lambda\end{pmatrix}.
\tag{22}
$$

For example, an additional estimate absorbing a fixed small multiple of \(\mathcal X_h\) from the right side of (1), with all remaining side terms controlled by the same physical source and observed interfaces, would give a genuine tail graph estimate. No such side absorption is proved by the attached orbit or by its center Clifford transport.

The budget \(h^{1/3}L/\alpha_h=O(1)\) therefore remains a target for the complete source-specific matching problem. The completed new physical input is the positive full-quartic current (7)–(11), its quantum weighted estimate (1), and the precisely specified graph completion (18). Independent rest input, every lateral mode, and the unresolved endpoint identification remain present.
