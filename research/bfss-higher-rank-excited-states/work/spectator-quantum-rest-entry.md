# Spectator quantum rest entry

Date: 2026-10-20. Batch: 067. Status: an actual full-fiber rest-entry transfer of order-one norm, including incoming data with a large logarithmic stable weight; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the new [independent rest-entry geometry](spectator-independent-rest-entry.md), the accepted [full thin-section quantization](spectator-thin-section-quantum-return.md), [complete incoming flux row](spectator-incoming-flux-gain.md), and [mesoscopic cone barrier](spectator-mesoscopic-quantum-cone-barrier.md). No earlier coefficient calculation, certificate, or independent audit is rerun.

This note constructs actual incoming data which the complete matching problem must retain. It does not construct a global stationary approximate eigenfamily.

## Result

Keep the actual operator

$$
P_{h,\zeta}
=\tfrac12(hD)^{\mathsf T}G(hD)+\mathcal V_4
+h\bigl(F_1(s)+F_r(b)\bigr)-\zeta h^{4/3},
\qquad \zeta\in\mathbb R,
\tag{1}
$$

on its inherited minimal graph domain, with all 45 configuration variables and the complete Clifford and intertwiner fiber. Fix

$$
r=\epsilon h^{1/6},\qquad
\theta=\frac h{r^2},\qquad
L=\log(K^2r^2/h),
\tag{2}
$$

where \(\epsilon>0\) is a fixed permitted small constant.

There are actual outer-normal incoming caps, an actual interior cap on the full common section

$$
\Sigma^+=\{v=0,\ p_v<0,\ p=0\},
\tag{3}
$$

and a uniformly finite-time scalar flight between them, with the following properties.

* Its full normal radius decreases by a fixed factor, independent of \(h\).
* The whole flight stays over the certified occupied region with all normal variables \(O(r)\).
* It includes regular zero-energy, zero-charge points with generic rank-five perpendicular position.
* The perpendicular data may lie in the selected stable-plus-middle bundle, with no classical selected expanding component.

Let \(\mathcal T_{\mathrm{rest},h}\) be its actual flux-normalized Poisson transfer, and let \(\Pi_{\mathrm{in}},\Pi_{\mathrm{out}}\) be smooth cutoffs equal to one on smaller compatible caps. The two sections have all 44 tangential configuration variables. Then

$$
\boxed{
\|\Pi_{\mathrm{out}}\mathcal T_{\mathrm{rest},h}
          \Pi_{\mathrm{in}}\|\ge1-o(1).
}
\tag{4}
$$

The norm convention uses the full positive flux at both ends; a fixed rescaling of cutoffs would instead give a fixed positive lower bound.

One can choose normalized input packets \(a_h\) realizing (4) whose output satisfies

$$
\boxed{
\langle \mathcal T_{\mathrm{rest},h}a_h,\,
       (-A_\Sigma)\mathcal T_{\mathrm{rest},h}a_h\rangle
\ge 1-\frac C L-o(1/L).
}
\tag{5}
$$

Here \(A_\Sigma\) is the inherited logarithmic weighted section current. Thus this is actual rest entry into the strongly weighted selected incoming orientation. It is not restricted to the weak incoming corner treated by the new [corner response estimate](spectator-incoming-corner-response.md).

If a proposed complete incoming factorization covers these caps, it must contain this order-one transfer. If it has not covered them, they remain an explicit unaccounted incoming source. Formula (4) alone does not identify them with \(EUF\) for an arbitrary prechosen retained mask; that requires the actual section and preimage identification described below.

## The actual scalar entry

The companion geometry uses the tetrahedral unit cubic \(e\), a unit cubic shape \(z_0\) orthogonal to its radial and physical-rotation tangent directions, and the mass-normalized decomposition

$$
a=\sqrt{\frac{3\mu}{2}}\,w n,\qquad
c=\sqrt\mu\,(v e+z).
\tag{6}
$$

The shear and its momentum are initially diagonal. The spin-one direction \(n\) is radial, so this occupied core has zero physical charge. A direction with a nonzero appropriate off-diagonal component in \(nn^{\mathsf T}\) gives the actual projected equation

$$
\ddot v=-g w^2v+w^2\ell_n(z)+O(|y|^3),
\qquad
g=\frac{12\mu^2}{35},
\qquad
\ell_n(z_0)>0.
\tag{7}
$$

For example, for \(n=(e_1+e_2)/\sqrt2\), the fixed shape in the companion note gives

$$
\ell_n(z_0)=\frac{36\mu^2}{35\sqrt{15}}>0.
\tag{8}
$$

The construction also works for a fixed direction arbitrarily close to \(e_3\), with a smaller but fixed positive coefficient. This permits the output to lie in the established finite first-return neighborhood when that additional continuation is desired.

Choose a regular occupied phase with \(w\ne0\). At the output point set

$$
v=0,\qquad \dot v=r,\qquad
z=-\eta r z_0,\qquad \dot z=0,
\tag{9}
$$

with \(\eta>0\) fixed and small. Then \(p_v=-r<0\). Equation (7) gives a strictly negative derivative of the squared full normal radius, of size \(c_{\eta,n}r^2\), up to \(O(r^4)\). The actual action derivative is also negative at order \(r^2\). Small perpendicular data are chosen after this margin, so their \(O(\delta_b^2r^2)\) radius contribution does not change the sign.

Integrate backward for a fixed sufficiently small time. The monotone segment starts on a larger normal-radius section and ends at (3), after crossing a smaller radius. Smooth dependence in the scaled variables \(y=rY\) supplies open full phase caps and uniform positive lower bounds for the inward scaled normal speed. The constants, including the fixed radius ratio, may depend on \(n,\eta\); they do not deteriorate as \(h\to0\).

The spin-three moment vanishes at (9): \(z_0\) is orthogonal to every rotation tangent \(J_i e\), while its velocity is along \(e\). The companion note constructs the remaining \(H=J=0\) correction and regular generic perpendicular data explicitly. Hence the incoming branch is not an off-characteristic or nonphysical artifact.

## A selected incoming packet center

The complete perpendicular equation has the accepted exact homogeneous form

$$
\dot\zeta_b
=[A_b(z)+R_b(z,y)]\zeta_b,\qquad
\|R_b(z,y)\|\le C|y|^2,
\qquad \zeta_b=(b,p_b).
\tag{10}
$$

The occupied equation differs from its restriction by \(O(|y|^2)\). On a fixed time interval, the actual occupied path differs from the corresponding occupied reference by \(O(r^2)\).

At a generic phase of the Cartan shear orbit, the three selected stable lines have nonzero position projections. Their slopes, together with zero momentum on the two middle color coordinates, define a symmetric five-dimensional color matrix \(K_s\). For a generic rank-five perpendicular matrix \(B\), choose

$$
b=\delta_b r B,\qquad p_b=bK_s,
\tag{11}
$$

with fixed sufficiently small \(\delta_b>0\). Symmetry of \(K_s\) gives zero \(\operatorname{SO}(6)\) charge exactly. The occupied momentum correction cancels the perpendicular \(\operatorname{SO}(3)\) charge and adjusts the scalar energy; these corrections are \(O(r^2)\).

To leading order, (11) lies in \(E^s\oplus E^0\), with a nonzero selected stable component. Compare its actual finite-time propagation with the occupied reference cocycle. Equation (10), variation of the occupied frame, and variation of the actual occupied path give

$$
\Pi_u(z(t))\zeta_b(t)=O(r^3),\qquad
|\Pi_s(z(t))\zeta_b(t)|\asymp\delta_b r,
\qquad
|\zeta_b(t)|=O(r).
\tag{12}
$$

The lower selected-stable bound follows from invertibility of the stable cocycle on a fixed interval and from the chosen nonzero stable component. The \(O(r^2)\) coefficient perturbation multiplies a vector of size \(O(r)\); there is no additive perpendicular source. The \(O(r^2)\) constraint correction changes the adapted projection by the same \(O(r^3)\) size.

The same estimate holds under the higher-order canonical normal-coordinate change used for the logarithmic observable. Therefore, on the actual output section,

$$
|X_{\mathrm{cent}}|=O(r^3)=O(\sqrt h),\qquad
|\Xi_{\mathrm{cent}}|\asymp\delta_b r.
\tag{13}
$$

This is a classical stable incoming center with a quantum-scale expanding displacement. It lies in the negative weighted cone, not in the positive outgoing cone. The actual center does not change orientation by a positive-to-negative cone crossing during this finite entry.

## Full Poisson quantization

The outer boundary is a phase-space section of the characteristic hypersurface, for example

$$
\Sigma_{\mathrm{ann}}
=\{\rho(y)=R_+r,\ p=0,\ H_p\rho<0\}.
\tag{14}
$$

Its incoming flux is defined by the positive orientation of
\(-i[P,\chi(\rho/r-R_+)]/h\). This is a phase-space current, not a configuration-space normal derivative. The common output section (3) uses the actual Dirichlet Poisson operator and the normalization

$$
\mathcal N=-\operatorname{tr}(hD_vK_D),\qquad
\mathcal G=\frac{\mathcal N+\mathcal N^*}{2},\qquad
K=K_D\mathcal G^{-1/2}.
\tag{15}
$$

On that output cap, \(\mathcal G\asymp r\). Thus the \(|p_v|^{1/2}\) factor is included explicitly.

Use local canonical flow boxes and the accepted uniform scaling: all normal pairs scale by \(r\), occupied momenta relative to the occupied reference scale by \(r^2\), and occupied positions retain fixed scales. The semiclassical parameter is \(\theta=h/r^2\). The complete rescaled symbol has the form

$$
\frac p{r^2}
=I+Q_2(z,Y)+r^2R_4(z,Y).
\tag{16}
$$

Its coefficients and derivatives are uniform on the fixed compact scaled entry tube. The flow and its actual Poisson transfer are used with the \(r^2R_4\) term retained. Replacing the evolution by its quadratic propagator would introduce a physical phase error \(Tr^4/h\), which need not be small at (2).

The actual real principal flow defines a smooth symplectic map between the full eighty-eight-dimensional sections. Its quantization gives

$$
\mathcal T_{\mathrm{rest},h}^*
\mathcal T_{\mathrm{rest},h}
=I+O(\theta^N)
\tag{17}
$$

on a smaller input cap, for arbitrary fixed \(N\). The matrix transport is unitary because the full Clifford/subprincipal symbol is Hermitian. No instantaneous fermion eigenspace is selected.

Choose a normalized coherent section packet in all 44 tangent variables, centered on the input described above. Fixed-time propagation puts its output in the prescribed output plateau. Normal widths are \(O(\sqrt h)\); the corresponding occupied widths are those of the uniform scaled calculus. Equation (17) proves (4).

These packets can be taken in the inherited physical coefficient space. At the regular zero-charge seed, use compatible orbit-translated Poisson section charts and form the equivariant packet with a compatible nonzero intertwiner coefficient. The fixed-coordinate hyperplane \(v=0\) is not asserted to be invariant under every physical rotation; the section action is inherited through the Poisson identifications. The generic perpendicular rank makes this phase-orbit construction regular. Normalize after averaging. All orbit-related packets obey the same invariant estimates, and the equivariant transfer preserves their flux norm. The prescribed canonical-conjugation sign is imposed by pairing the corresponding caps. This retains the complete physical section space and its internal fiber rather than substituting a scalar reduced model.

## Incoming logarithmic weight

The accepted bounded observable and positive radial weight are

$$
A=w(Q_\Xi)-w(Q_X),\qquad
w(t)=\frac1L\log\frac{t+K^2r^2}{t+h},
\qquad Q_X=|X|^2,\quad Q_\Xi=|\Xi|^2.
\tag{18}
$$

For the propagated packets, (13) and the fixed-time width estimate give bounded moments of \(Q_X/h\). Consequently

$$
\langle w(Q_X)\rangle=1-O(1/L).
\tag{19}
$$

The selected stable center has size \(\delta_b r\), while its width is \(O(\sqrt h)=o(r)\). Functional calculus and separated-support localization give

$$
\langle w(Q_\Xi)\rangle=O_{\delta_b}(1/L).
\tag{20}
$$

Combining (19) and (20) yields \(\langle-A\rangle\ge1-C/L\). The actual inherited section current satisfies

$$
A_\Sigma=A|_{\Sigma^+}
+O\!\left(\frac{\sqrt\theta}{L}+\theta\right).
\tag{21}
$$

This proves (5). The expectation refers to the same physical weighted Green current as the positive commutator, with the output flux normalization already included.

These packets have small expanding occupation, but not small total selected occupation. In fact,

$$
N_{\mathrm{sel}}
=\frac{Q_X+Q_\Xi}{h}
\asymp \frac{\delta_b^2r^2}{h}
\tag{22}
$$

on their main phase-space support. Therefore

$$
\frac1L\langle\log(1+N_{\mathrm{sel}})\rangle
=1+O_{\delta_b}(1/L)+o(1).
\tag{23}
$$

The commuting-rest logarithmic bound is consequently of its full allowed size on this family. Neither a low-total-occupation metaplectic estimate nor the weak-corner estimate applies to it. This is a property of the actual incoming packets, not a counterexample built from an unrelated quadratic Hamiltonian.

## Meaning for the complete incoming row

There are two compatible uses of this branch.

First, use the outer annular section as an actual incoming side channel and the common section cap as its output. Any complete Poisson cover containing this branch has the order-one column (4), with the incoming weighted current (5). The cover cannot make this column small merely by relabeling it as complementary-normal data.

Second, if the chosen near-axis configuration lies in the full first positive-\(c\)-return neighborhood, continue backward to the previous common section. The actual canonical preimage must then be compared with the chosen retained cutoff \(E\). Where that preimage is outside \(E\), this flight is part of the genuine discarded input \(EUF^2b\), with \(F^2+E^2=I\). Where it is inside \(E\), it is part of the retained return. The latter possibility is not discarded: a radius crossing by itself does not determine membership in a particular common-section mask.

For admissible masks which retain the output cap and exclude its covered previous input cap, the corresponding genuine incoming column has the lower bound (4). If a fixed mask already retains both caps, the same construction instead supplies a nontrivial internal rest crossing. A global argument must identify which case applies; neither case justifies assuming that all stable incoming data previously crossed the selected outgoing cone.

The [complete flux estimate](spectator-incoming-flux-gain.md) still gives at most \(C\sqrt L\) amplification of a genuine incoming column. The new [corner estimate](spectator-incoming-corner-response.md) gives \(O(1)\) for the covered part with \(|X|\ge d r\). Our packets have \(X=O(\sqrt h)\), so they remain in the independent rest part of that complete source decomposition.

## Domain and stationary limitation

All local Green identities and flux transfers above are obtained with proper phase cutoffs on the inherited compact smooth core. A compactly supported time cutoff of the actual Poisson solution gives an element of the minimal graph domain after the usual proper physical cutoff. No global Schrödinger group or self-adjoint extension at normal infinity is used.

This also makes the limitation quantitative. Let \(\chi\) be a nonzero fixed smooth cutoff in a bounded flow interval, and set

$$
u_h=\chi(t)K a_h.
\tag{24}
$$

The homogeneous Poisson equation holds to arbitrarily high microlocal order. In the first-order flow model,

$$
P_{h,\zeta}u_h
=\frac h i\,\chi'(t)K a_h
+\text{microlocal remainder}.
\tag{25}
$$

The full flux normalization gives \(\|u_h\|\asymp1\), and for this fixed cutoff the residual is of order \(h\). It is not \(o(h^{4/3})\). The endpoint source in (25) is exactly what a global stationary construction would have to match or remove.

Thus the new actual finite-time family establishes an order-one independent rest-entry mechanism and an obstruction to the proposed universal selected-outgoing factorization. It does not settle the real approximate spectrum. The remaining problem is the global source balance of these genuine stable incoming packets, including their previous and future passages beyond the covered normal region.
