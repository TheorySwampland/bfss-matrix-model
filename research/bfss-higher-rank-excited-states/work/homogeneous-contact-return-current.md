# Homogeneous contact return current

Date: 2026-10-16. Batch: 046. Status: an exact current identity and a quantitative necessary completion bound for the actual homogeneous conservative core. The identity uses the original current-Gram coefficient extractor, retains every other part of a closed interior cut, and has no unknown Gram-positivity premise. It does not exclude the selected original local source realization or establish global radiation. The unit [ENTRY](../ENTRY.md) was reread in full.

The source convention is that of [the connected source realization](stationary-connected-source-realization.md) and [the original higher-pair observation](stationary-original-higher-pair-observation.md): ordinary type $\Lambda=(6,6,6,0)$, physical conjugation sign $-1$, the original complete order-two physical incoming column $S_{2,h}$, and its exact current-Gram left inverse $\Gamma_{2,h}$. Neither the source nor its endpoint, fast, angular, density or conormal reconstruction is replaced.

## Closed cut and current

Use the exact dilation and physical conormal of [global transmission](stationary-contact-global-transmission.md#scale):

$$
P_h=-\frac{h^2}{2}\Delta_x+h^{-2}V_4(x)+V_F(x)-E,
\qquad
d_{h,n}=\frac{h^2}{2}\partial_n,
\qquad
p_n=\frac{2}{ih}d_{h,n}=-ih\partial_n.
\tag{1}
$$

The matrix potential is Hermitian. In a body or gauge chart, (1) denotes the actual metric conormal with its connection and density factors restored. The computation may always be made after the physical Cartesian lift; no scalar replacement of the second Cauchy row is made.

Let $\Gamma_c$ be the complete incoming contact trace domain used in the definition of $S_{2,h}$ and $\Gamma_{2,h}$. Close it by a piecewise smooth cut

$$
\partial D_h=\Gamma_c\cup\Gamma_r,
\qquad \overline{D_h}\subset\Omega_i.
\tag{2}
$$

Choose the side of the cut so that its outward normal on $\Gamma_c$ agrees with the reference positive-current normal. For a planar incoming section this may be the upstream side. If the opposite side is used, the cap sign in every subsequent formula must be reversed. An invariant saturation can be used in the fixed physical sector. The rest $\Gamma_r$ includes the other normal face, every lateral and physical fast face, and any rounding of the junction. It is not assigned zero trace.

The displayed geometric partition has disjoint interiors and junctions of surface measure zero. A smooth implementation instead uses real trace weights $\chi_j$ with $\sum_j\chi_j^2=1$ on the entire closed cut, multiplying both Cauchy rows by the same weight. Every transition patch is retained. If the actual reference cap trace already contains a smooth localization, use that weight as $\chi_c$ and complete its square to this partition. A single cutoff cannot be inserted into the flux sum without the remaining weights. In that implementation, $B_r$ below is the direct sum of all remaining weighted traces.

After the exact boundary density identification, write the complete pair as $b=(\gamma u,p_nu)$. Its unit-current form is

$$
q(b)=\operatorname{Re}\langle\gamma u,p_nu\rangle
=\langle b,J_0b\rangle,
\qquad
J_0=\frac12\begin{pmatrix}0&I\\ I&0\end{pmatrix}.
\tag{3}
$$

All fast components and both normal signs are included. Let $J_c,J_r$ denote this same form in the actual cap and rest-cut trace coordinates. They need not be written as constant matrices in an unnormalized coordinate representation. The original reference Gram is

$$
G_{2,h}=S_{2,h}^*J_cS_{2,h}\ge c_0I,
\qquad
\Gamma_{2,h}=G_{2,h}^{-1}S_{2,h}^*J_c,
\qquad \Gamma_{2,h}S_{2,h}=I.
\tag{4}
$$

The uniform positivity in (4) is the established [incoming coefficient normalization](incoming-coefficient-schur-normalization.md#exact-coefficient), on its stated source space. It is not a claim that $J_c$ is positive on all Cauchy pairs. Every change from physical conormal to unit-current coordinates is applied to $S_{2,h}$ and the complete actual field together, preserving (4).

For a homogeneous physical field on a neighborhood of $\overline{D_h}$, Green's identity gives

$$
0=\operatorname{Im}\langle u,P_hu\rangle_{D_h}
=-\frac h2\left(
\langle b_c,J_cb_c\rangle+
\langle b_r,J_rb_r\rangle\right).
\tag{5}
$$

This is a closed-cut statement. The current on the contact cap alone need not vanish.

## Actual conservative field

Use the augmented matching notation of [the reachable Gram](contact-core-reachable-gram.md#matching-chart):

$$
\widehat H=\begin{pmatrix}H_b&C^*\\ C&0\end{pmatrix},
\qquad
\mathcal L_H=\Pi-G^{-1}Q\widehat H\Pi,
\qquad
S=\mathcal L_H^*\widehat H\mathcal L_H,
\qquad \mathcal K=\ker S.
\tag{6}
$$

For $y\in\mathcal K$, write $\mathcal L_Hy=(b,z)$. The high equation gives $Q\widehat H\mathcal L_Hy=0$; the remaining finite equation is $Sy=0$. Consequently

$$
\widehat H\mathcal L_Hy=0,
\qquad Cb=0.
\tag{7}
$$

The actual interior field is

$$
u_y=\mathcal U_i\mathcal L_Hy=P_i^{\rm reg}b+z.
\tag{8}
$$

Its regular reconstruction obeys $P_hP_i^{\rm reg}b=Cb$, and its pole component obeys $P_hz=0$. Thus (7) proves $P_hu_y=0$ on the whole interior. This retains the full Dirichlet pole coordinate; no inverse through a possible global matching zero has been taken.

Define the actual finite-column trace maps

$$
B_cy=\mathcal C_{\Gamma_c}u_y,
\qquad B_ry=\mathcal C_{\Gamma_r}u_y,
\qquad y\in\mathcal K.
\tag{9}
$$

These are complete Cauchy traces. The cap extractor of [the reachable Gram](contact-core-reachable-gram.md#adjoint-contact-row) can assemble their finite rows with its actual adjoint solve and pole-column correction. No arbitrary compact forcing column is introduced here. Polarizing (5) on the homogeneous field space gives the exact finite matrix identity

$$
\boxed{B_c^*J_cB_c+B_r^*J_rB_r=0\quad\text{on }\mathcal K.}
\tag{10}
$$

## Original coefficient and omitted current

Extract the original coefficient and retain its entire unmeasured pair:

$$
\mathsf C=\Gamma_{2,h}B_c,
\qquad
\mathsf E=(I-S_{2,h}\Gamma_{2,h})B_c,
\qquad
B_c=S_{2,h}\mathsf C+\mathsf E.
\tag{11}
$$

Unlike Euclidean least-squares extraction, the actual current-Gram convention supplies the exact orthogonality

$$
S_{2,h}^*J_c\mathsf E
=G_{2,h}\Gamma_{2,h}\mathsf E=0.
\tag{12}
$$

Both cross terms therefore vanish in the current form, even though $S_{2,h}\Gamma_{2,h}$ is generally not an orthogonal projection in the positive trace norm. Substitution in (10) gives

$$
\boxed{
\mathsf C^*G_{2,h}\mathsf C
+\mathsf E^*J_c\mathsf E
+B_r^*J_rB_r=0.
}
\tag{13}
$$

For a bounded self-adjoint current matrix put

$$
J_+=\frac{|J|+J}{2},
\qquad
J_-=\frac{|J|-J}{2}.
\tag{14}
$$

Define the omitted positive- and negative-current maps by retaining both regions:

$$
\mathsf D_\pm y=
\begin{pmatrix}
J_{c,\pm}^{1/2}\mathsf E y\\
J_{r,\pm}^{1/2}B_ry
\end{pmatrix}.
\tag{15}
$$

The sharp sign decomposition of (13) is

$$
\boxed{
\mathsf D_-^*\mathsf D_-
=\mathsf C^*G_{2,h}\mathsf C
+\mathsf D_+^*\mathsf D_+.
}
\tag{16}
$$

In particular,

$$
\|\mathsf D_-y\|^2
\ge\|G_{2,h}^{1/2}\mathsf Cy\|^2
\ge c_0\|\mathsf Cy\|^2,
\qquad
\ker\mathsf D_-\subset\ker\mathsf C,
\qquad
\operatorname{rank}\mathsf D_-\ge\operatorname{rank}\mathsf C.
\tag{17}
$$

The coefficient in front of the prepared current in (16) is exactly one. This is a derived inequality between actual finite matrices, rather than a condition requiring an uncomputed Gram to be positive. Equality in the first inequality of (17) holds precisely when the omitted positive-current part $\mathsf D_+y$ vanishes.

In the density-normalized physical pair (3), set $b_\pm=(\gamma u\pm p_nu)/\sqrt2$. Formula (16) becomes

$$
\|\mathsf E_-y\|^2+\|(B_ry)_-\|^2
=2\langle\mathsf Cy,G_{2,h}\mathsf Cy\rangle
+\|\mathsf E_+y\|^2+\|(B_ry)_+\|^2.
\tag{18}
$$

Consequently the full omitted pair satisfies the explicit norm bound

$$
\boxed{
\|\mathsf Ey\|^2+\|B_ry\|^2
\ge2\langle\mathsf Cy,G_{2,h}\mathsf Cy\rangle
\ge2c_0\|\mathsf Cy\|^2.
}
\tag{19}
$$

The sign spaces in (18) are the spectral spaces of the boundary current form. They are not an assertion that arbitrary Cauchy pairs lie on a propagating positive- or negative-root solution branch. In other trace coordinates, the invariant form (16) applies directly; the simpler bound is $\|J_c\|\|\mathsf Ey\|^2+\|J_r\|\|B_ry\|^2\ge\langle\mathsf Cy,G_{2,h}\mathsf Cy\rangle$.

## Selected exact realization

The actual selected realization from [the connected construction](stationary-connected-source-realization.md#exact-original-coefficient) has incoming pair

$$
\widehat S_{5,h}a
=S_{2,h}a+e_ha,
\qquad \Gamma_{2,h}e_h=0,
\qquad
e_h=e_h^{\rm src}+e_h^{\rm rem},
\qquad
\|e_h^{\rm src}\|\le Ch^3,
\quad \|e_h^{\rm rem}\|\le Ch^{9/2}.
\tag{20}
$$

For this family, (12) yields an exact quadratic current correction:

$$
\boxed{
\widehat S_{5,h}^*J_c\widehat S_{5,h}
=G_{2,h}+e_h^*J_ce_h
=G_{2,h}+O(h^6).
}
\tag{21}
$$

In particular the error is $O(h^6)$, rather than $O(h^3)$: the terms linear in the complete Cauchy defect vanish exactly. No wavefront condition on $e_h^{\rm rem}$ is needed for this statement.

Suppose an actual conservative field realizes this complete cap pair, $B_cy=\widehat S_{5,h}a$. Then $\mathsf Cy=a$ and $\mathsf Ey=e_ha$. Its other cut pieces necessarily satisfy

$$
\begin{aligned}
\langle B_ry,J_rB_ry\rangle
&=-\langle a,G_{2,h}a\rangle-\langle e_ha,J_ce_ha\rangle,\\
\|J_{r,-}^{1/2}B_ry\|^2
&\ge\langle a,G_{2,h}a\rangle-Ch^6\|a\|^2
\ge(c_0-Ch^6)\|a\|^2.
\end{aligned}
\tag{22}
$$

In the canonical norm (3), this also gives

$$
\boxed{
\|B_ry\|^2\ge2(c_0-Ch^6)\|a\|^2.
}
\tag{23}
$$

More generally, fixing only the original coefficient allows the required negative current to be carried partly by the unmeasured cap pair $\mathsf Ey$; (16) quantifies that alternative without dropping either region. A family with a coefficient bounded away from zero cannot have both its omitted cap negative current and its rest-cut negative current tending to zero.

## Scope

The same closed-cut identities apply to any homogeneous local field on a neighborhood of $\overline{D_h}$. Their use on $\mathcal K$ is justified by (7), including every pole. They do not require or impose the global outgoing condition.

The rest-cut current in (22) can be carried by the ordinary transmitted $T$ component, whose amplitude is already of order one. Thus (22) is compatible with the selected exact local realization and its much smaller $h^{13/3}$ higher-pair observation. It does not force the compensating component to be a newly generated occupation, a reflected wave, or radiation at infinity. Reversing the chosen side of $D_h$ exchanges the sign terminology while leaving the conservation statement unchanged.

No cap-only prepared reach rank, nonzero global transmission minor, or positive radiation Gram follows. The new result is the exact original-coefficient decomposition (13), its sharp negative-current identity (16), and the quadratic $O(h^6)$ flux error and necessary rest-cut bound (21)--(23). All other caps and collars are present throughout.

The companion [prepared-angle calculation](stationary-core-prepared-angle.md) converts closed-cut current neutrality into a sharp positive-norm angle bound for a one-sign prepared column extended by zero on the rest cut. That stronger whole-cut preparation is distinct from the actual two-ended local field considered in (20)--(23).

Interior Cauchy uniqueness also gives injectivity of the complete trace on any open cap and strictly positive tail norms on each fixed finite-dimensional homogeneous core space. Those qualitative facts supply no uniform lower bound as $h$ varies. The exact physical field is analytic in interior Cartesian coordinates, but its normalized trace is the sum $S_{2,h}+e_h$, with $\|e_h\|=O(h^3)$ and no asserted exact support restriction on the defect. On an analytic section, analyticity concerns that sum, not $e_h$ separately. The old literal compact-support obstruction therefore does not apply to this exact realization. Even elementary elliptic Cauchy continuation can incur exponential costs in $h^{-1}$, as the [fixed-slab obstruction](stationary-cauchy-pair-obstruction.md#fixed-slab-counterexample) demonstrates; qualitative continuation alone does not compare a required tail with this $O(h^3)$ bound.
