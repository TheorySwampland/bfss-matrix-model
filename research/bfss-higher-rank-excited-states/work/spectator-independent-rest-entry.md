# Spectator independent rest entry

Date: 2026-10-20. Batch: 067. Status: a new actual rest-incoming branch with a fixed-time full-normal section map, exact zero charge and zero energy, and a selected incoming graph; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the complete [spin-three coefficient](spectator-confined-quantum-route.md#complete-transverse-coefficient), the [tetrahedral feedback map](spectator-tetrahedral-feedback.md), the [scalar positive action](spectator-thin-channel-action.md), the [open occupied splitting](spectator-open-occupied-region.md), and the [uniform thin return branch](spectator-uniform-thin-return-branch.md). No earlier certificate or coefficient computation is rerun.

## Result

There are actual full scalar trajectories entering a retained normal tube from a rest-only outer annulus in a fixed positive time. They lie on \(H=J=0\), can have a generic rank-five perpendicular configuration, and form a relatively open incoming cap in the regular joint constraint surface. Every normal mode remains available in a neighborhood of the cap.

The mechanism is linear coupling between the tetrahedral spin-three coordinate and a complementary shape coordinate when the radial spin-one axis is oblique to the Cartan shear frame. Both the tetrahedral action and the full normal phase radius decrease at order \(r^2\), rather than \(r^4\). Consequently the relative action and radius can change by a fixed amount in time independent of \(r\).

The outgoing endpoint of this entry map lies on the common positive section

$$
\Sigma_+=\{H=0,\ v=0,\ p_v<0\}.
\tag{1}
$$

The outer input can be chosen on a smooth selected stable-plus-middle Lagrangian graph. It then has exactly zero selected unstable component at entry, and the actual output satisfies

$$
|P^u\zeta_{\mathrm{out}}|\le C\epsilon_b r^3,
\qquad
|P^s\zeta_{\mathrm{out}}|\asymp\epsilon_b r,
\tag{2}
$$

for a fixed sufficiently small \(\epsilon_b>0\). This is incoming rest transport without a prescribed earlier selected outgoing history. It does not contradict the selected outgoing cone theorem.

The construction is finite-time entry. It proves neither long-time capture nor a global approximate eigenvector. It also does not rule out a different positive quadratic action for the complete fourteen-dimensional spin-three phase block.

## Oblique coupling

Fix a tetrahedral frame. Let \(e\) be the unit harmonic tensor with \(e_{123}=1/\sqrt6\) and its symmetric permutations, and let

$$
O_{ij}=\frac{E_{ij}+E_{ji}}{\sqrt2}.
$$

For \(i,j,k\) distinct, define the unit harmonic shape tensor \(f_i\) by

$$
(f_i)_{iii}=-\frac2{\sqrt{10}},\qquad
(f_i)_{ijj}=(f_i)_{ikk}=\frac1{\sqrt{10}},
\tag{3}
$$

with symmetric permutations and all other entries zero. The three tensors \(f_i\) are orthonormal.

Let \(L_e=DQ_0(e)\), where \(Q_0(c)=Q_c-|c|^2I/3\). Directly evaluating this derivative on (3) gives

$$
L_ef_1=\sqrt{\frac8{15}}\,O_{23},\qquad
L_ef_2=\sqrt{\frac8{15}}\,O_{13},\qquad
L_ef_3=\sqrt{\frac8{15}}\,O_{12}.
\tag{4}
$$

These are the three shape directions normal to the tetrahedral cone. If \(T_j\) are the infinitesimal physical rotations, then

$$
\langle f_i,T_je\rangle=0,\qquad
\langle T_ie,T_je\rangle=4\delta_{ij}.
\tag{5}
$$

For a unit spin axis \(n=(n_1,n_2,n_3)\), put

$$
\sigma(n)=
\sqrt{n_1^2n_2^2+n_1^2n_3^2+n_2^2n_3^2}.
\tag{6}
$$

Whenever \(\sigma(n)>0\), define

$$
z_0(n)=
\frac{n_2n_3f_1+n_1n_3f_2+n_1n_2f_3}{\sigma(n)}.
\tag{7}
$$

It has unit norm, is orthogonal to the rotational tangent space at \(e\), and satisfies

$$
n^{\mathsf T}L_ez_0(n)n
=\frac4{\sqrt{15}}\sigma(n)>0.
\tag{8}
$$

Thus this coupling is present for every spin axis other than the three unoriented coordinate axes. Uniform constants can be chosen on compact axis sets with \(\sigma(n)\) bounded below.

Take an aligned Cartan shear circle and a radial spin-one orbit with this oblique axis:

$$
S(t)=\frac{R}{\sqrt2}
\left(E_0\cos\theta(t)+E_{2c}\sin\theta(t)\right),
\qquad
\dot\theta=\sqrt\kappa R,
\qquad
a(t)=\sqrt{\frac{3\mu}{2}}\,w(t)n,
\tag{9}
$$

where

$$
E_0=\frac{\operatorname{diag}(1,1,-2)}{\sqrt6},
\qquad
E_{2c}=\frac{\operatorname{diag}(1,-1,0)}{\sqrt2},
\qquad
\ddot w=-kw^3,\qquad k=\frac{12\mu^2}{25}.
$$

Choose the two positive occupied factor energies equal and positive. This occupied orbit has \(H=J=0\), and belongs to the accepted occupied region: that region does not restrict the radial spin axis relative to the Cartan plane.

Write the full spin-three variables in canonical mass normalization,

$$
c=\sqrt\mu\,\gamma,\qquad
\pi=\sqrt\mu\,p_c=-\dot\gamma,\qquad
\gamma=ve+z,\quad z\perp e,\qquad
q=(v,-p_v)=(v,\dot v).
\tag{10}
$$

At diagonal shear, the linear spin-three shear operator annihilates \(e\). Its symmetry therefore makes its \(e\)-row vanish on all of \(e^\perp\), not only on (7). The accepted spin-one coefficient is

$$
V_{a^2c^2}=\frac4{35}
\left(3a^{\mathsf T}Q_ca-2|a|^2|c|^2\right).
\tag{11}
$$

Substituting (10) into (11), using \(Q_e=I/3\), gives the projected equation

$$
\boxed{
\ddot v=-gw^2v+w^2\ell_n(z)+O(|y|^3),
\qquad
g=\frac{12\mu^2}{35},
\qquad
\ell_n(z)=\frac{18\mu^2}{35}n^{\mathsf T}L_ezn.
}
\tag{12}
$$

Here \(y\) is the complete normal phase vector. The cubic remainder includes the full spin-three quartic and the \(b^2c^2\) coefficient. The formula at an occupied point displaced by \(O(r^2)\) from (9) has an additional \(O(r^3)\) error when \(|y|=O(r)\).

In particular,

$$
\ell_*:=\ell_n(z_0(n))
=\frac{72\mu^2}{35\sqrt{15}}\sigma(n)>0.
\tag{13}
$$

For \(n=(1,1,0)/\sqrt2\), this is \(36\mu^2/(35\sqrt{15})\). The coupling is largest when all \(|n_i|=1/\sqrt3\).

## Strict inward point

Choose a point of (9) with \(w\ne0\) and three distinct eigenvalues of \(S\). Let \(r>0\) be the normal scale, and fix \(0<\eta\ll1\). Start with

$$
v=0,\qquad p_v=-r,\qquad
z=-\eta r z_0(n),\qquad
\pi_{e^\perp}=0,\qquad
b=p_b=0.
\tag{14}
$$

The spin-three angular momentum is exactly zero, because (5) gives

$$
J_{c,j}=\langle\pi,T_j\gamma\rangle
=\eta r^2\langle e,T_jz_0(n)\rangle=0.
\tag{15}
$$

The other initial angular momenta vanish as well. Correct \(w\) by \(O(r^2)\) to impose \(H=0\). This is possible because the derivative of the occupied Hamiltonian with respect to \(w\) is \(-kw^3\ne0\). The correction preserves radial spin motion at the initial point and preserves all initial angular momenta.

Let \(G(w,p_w)\) be the accepted positive scalar Floquet metric and \(I=q^{\mathsf T}Gq\). Its defining transport equation cancels the radial-spin part of (12). At (14), therefore,

$$
\boxed{
\dot I=-2\eta\,G_{22}(w,p_w)w^2\ell_*\,r^2+O(r^4).
}
\tag{16}
$$

The metric is evaluated at the corrected actual radial-spin state. The occupied feedback contributes only \(O(r^4)\) to this identity.

Use the full invariant normal phase radius

$$
\rho^2=|\gamma|^2+|\pi|^2+|b|^2+|p_b|^2.
\tag{17}
$$

At (14), \(\langle\gamma,\dot\gamma\rangle=0\), and only the tetrahedral component of the acceleration pairs with \(\dot\gamma=re\). Equation (12) gives

$$
\boxed{
\frac{d}{dt}\rho^2
=-2\eta w^2\ell_*\,r^2+O(r^4)<0
}
\tag{18}
$$

for all sufficiently small \(r\). Thus the inward sign belongs to the full normal radius, not just a chosen two-dimensional coordinate.

The reference point lies on \(\Sigma_+\), with

$$
H(v/r)=-p_v/r=1.
\tag{19}
$$

Its backward orbit for a sufficiently short fixed time lies at a strictly larger normal radius. Both (16) and (18) remain strictly negative on this connecting segment. This is an actual incoming rest segment whose output is already on the common section.

## Fixed-time section map

The uniformity follows by writing \(y=rY\). On a compact occupied neighborhood, the exact scalar equations have the smooth form

$$
\dot z_{\mathrm{occ}}
=X_\Sigma(z_{\mathrm{occ}})+r^2R_{\mathrm{occ}}(z_{\mathrm{occ}},Y,r^2),
\qquad
\dot Y=A(z_{\mathrm{occ}})Y+r^2R_Y(z_{\mathrm{occ}},Y,r^2).
\tag{20}
$$

All normal modes occur in \(Y\). At \(r=0\), the normalized derivatives in (16) and (18) are strictly negative at the chosen reference point. Smooth finite-time dependence supplies a fixed \(\tau>0\), a fixed neighborhood of the rescaled reference data, and \(c>0\) such that on the corresponding segment

$$
H(I/r^2)\le-c,\qquad
H(\rho^2/r^2)\le-c.
\tag{21}
$$

These inequalities hold for every sufficiently small \(r\). They give a fixed relative decrease in action and normal radius in bounded time.

A constant rescaling of the normal reference amplitude places the final radius at \(R_-r\) and an earlier radius at \(R_+r\), with fixed

$$
0<R_-<1<R_+.
\tag{22}
$$

The ratios can be close to one; their positive gap does not shrink with \(r\). Small \(O(r^2)\) changes of the rescaled data or hitting times accommodate the exact nonlinear energy correction.

Let the outer input section be

$$
\Sigma_{\mathrm{rest},r}
=\{H=0,\ \rho^2/r^2=R_+^2\}
\tag{23}
$$

near the backward reference point. It is strictly inward oriented by (21). The output is the nearby cap on \(\Sigma_+\) around (14), with \(\rho<r\). The forward hitting time lies in a fixed interval \([\tau_-,\tau_+]\subset(0,\infty)\), and the map

$$
\mathcal P_r:\Sigma_{\mathrm{rest},r}\longrightarrow\Sigma_+
\tag{24}
$$

is smooth and transverse. The hitting-time construction is uniform in the variables \(Y=y/r\); the energy correction is smooth after the usual occupied energy displacement is divided by \(r^2\).

On the full scalar energy surface, both sections have dimension eighty-eight, and (24) is a local symplectic map for their induced symplectic forms. It therefore retains all forty-four transverse canonical pairs. Its intersection with \(J=0\) supplies the physical classical cap described below.

## Regular zero-charge cap

The strict inequalities above persist under all sufficiently small perturbations of the rescaled normal data. The charge constraints can be imposed without restricting the spin-three variables to the special line and shape used in (14).

At a regular diagonal shear, the physical rotational orbit has dimension three. If \(s\) denotes its actual canonical configuration coordinate, the matrix

$$
\mathcal G_{ij}=\langle T_is,T_js\rangle
\tag{25}
$$

is positive definite. An arbitrary normal physical angular momentum \(j_{\mathrm{rest}}=O(r^2)\) is cancelled exactly by

$$
\delta p_s
=-\sum_{i,j}
(\mathcal G^{-1})_{ij}(j_{\mathrm{rest}})_j\,T_is.
\tag{26}
$$

The correction is \(O(r^2)\). The original diagonal shear momentum is orthogonal to these three correction directions, so its direct kinetic-energy change is \(O(r^4)\). A further \(O(r^2)\) radial-spin correction imposes \(H=0\) and does not alter the angular momentum.

For the perpendicular spatial moment, represent \(b,p_b\) by real \(6\times5\) matrices \(B,P\). Up to the fixed common normalization,

$$
J_6=BP^{\mathsf T}-PB^{\mathsf T}.
\tag{27}
$$

If \(B\) has rank five, its \(\operatorname{SO}(6)\) stabilizer is trivial, and the derivative of (27) with respect to \(P\) is onto \(\mathfrak{so}(6)^*\). Hence the zero spatial-charge set is regular there. In the rescaled variables \(B/r,P/r\), its local description is independent of \(r\).

Choose a generic rank-five \(B=\epsilon_b r B_0\), with \(\epsilon_b>0\) fixed and sufficiently small. The next section gives momenta with \(J_6=0\) and negative selected cone form. Equations (26) and the energy correction then impose all remaining constraints. The implicit-function argument, also allowing a small normal amplitude adjustment to preserve (23), gives a relatively open cap in the regular \(H=J=0\) input section.

All fourteen spin-three phase variables and all sixty perpendicular phase variables can vary in a neighborhood, subject to the actual moment constraints. The cap is not confined to \(b=0\), a fixed spatial polarization, or a single spin-three mode. Taking \(\epsilon_b^2\) sufficiently small compared with the inward margin \(\eta\ell_*\) preserves (18), while the full selected perpendicular norm stays \(O(\epsilon_b r)\) throughout the fixed flight.

## Selected incoming graph

At the Cartan occupied core, the perpendicular configuration splits into the diagonal two-plane and three scalar off-diagonal lines. The latter are the selected hyperbolic blocks. Choose a base phase where the stable vector in each of these scalar blocks has nonzero position component. Such phases exist: along any fixed occupied orbit, a nonzero stable solution has isolated position zeros, since position and momentum cannot vanish together. The conditions \(w\ne0\) and regularity of \(S\) exclude only further isolated phases.

At this point, take the three stable graphs on the off-diagonal lines and the zero-momentum graph in the diagonal middle block. Their direct sum is a Lagrangian subspace contained in

$$
F=E^s\oplus E^0.
\tag{28}
$$

It projects isomorphically onto the five-dimensional perpendicular configuration space. The smooth symplectic splitting extends it locally to a smooth Lagrangian graph

$$
\mathcal L(z_{\mathrm{occ}})
=\{p_b=K(z_{\mathrm{occ}})b\}\subset F(z_{\mathrm{occ}}),
\qquad K=K^{\mathsf T}.
\tag{29}
$$

One construction extends a chosen middle Lagrangian inside \(E^0\) and adds \(E^s\); the graph property persists by openness.

Apply the same symmetric matrix \(K\) to each spatial copy:

$$
P=BK(z_{\mathrm{occ}}).
\tag{30}
$$

Then (27) vanishes identically. Choose \(B_0\) of rank five with a nonzero selected stable component. The actual perpendicular vector lies in \(F\), so the complete accepted cone form is strictly negative there.

Equations (26), (30), and \(H=0\) can be solved jointly: the occupied corrections are \(O(r^2)\), whereas the dependence of the normal moments and energy on those corrections is also \(O(r^2)\). The leading occupied charge and energy Jacobians are invertible. The outer-radius condition is imposed by the additional normal amplitude variable. Thus (29) can hold at the corrected actual occupied input point, not merely at the uncorrected core.

Along the bounded flight, the actual perpendicular equation and the occupied feedback have the accepted sizes

$$
\dot\zeta=(A_b(z_{\mathrm{occ}})+O(r^2))\zeta,
\qquad
\dot z_{\mathrm{occ}}=X_\Sigma(z_{\mathrm{occ}})+O(r^2).
\tag{31}
$$

Differentiate the smooth occupied unstable projection along this flow. Its occupied intertwining equation cancels the unperturbed terms, leaving

$$
\frac{d}{dt}\zeta_u
=A_u(t)\zeta_u+O(r^2)|\zeta|,
\qquad \zeta_u(0)=0.
\tag{32}
$$

Since the flight time is bounded and \(|\zeta|\le C\epsilon_b r\), variation of constants proves the first bound in (2). The chosen stable component is bounded below by \(c\epsilon_b r\) over a fixed finite interval; the \(O(\epsilon_b r^3)\) perturbation preserves this lower bound. This proves the second bound in (2).

The negative cone condition also persists after shortening the fixed flight and cap if necessary. Small perturbations of the exact graph give an open selected incoming or low-unstable cap. No earlier selected outgoing point is prescribed.

At \(r=h^{1/6}\), the selected unstable output in (2) is \(O(\epsilon_b\sqrt h)\), while its stable component is of order \(\epsilon_b h^{1/6}\). This is a classical phase-space statement for a subsequent full-fiber analysis.

## Trace cutoff

Choose smooth cutoffs on the input and output sections supported in the caps of (24), equal to one on a smaller corresponding graph. Choose an occupied cutoff equal to one on the entire compact reference flight and a selected cutoff equal to one for \(|\zeta|\le C\epsilon_b r\).

The normal-radius cutoff changes across this flight: the input lies at \(\rho=R_+r>r\), while the common-section output has \(\rho<r\). By contrast, the occupied and selected cutoffs can remain identically one. Thus the branch enters through a genuine rest boundary.

For a radius defining function

$$
F_r=\rho^2/r^2-R_+^2,
\tag{33}
$$

one has \(HF_r\le-c<0\) on the input cap. At the common output section, \(H(v/r)\ge c'>0\). These are uniform orientations in the rescaled coordinates. The graph of (24) is nonempty and open in the full section phase space; the construction above supplies its regular zero-charge part.

Rotating the complete construction by the physical compact symmetry preserves \(H\), \(J=0\), the radius (17), and the incoming sign. The cap may therefore be saturated and its cutoffs averaged over those symmetries. No normal derivative or Clifford component has been removed in producing this classical section map.

This specifies a local canonical graph and suitable noncharacteristic section cutoffs. It does not claim a norm estimate for its quantization, identify it automatically with a column of a particular return operator, or determine which prescribed input cover contains its backward preimage.

## Near-axis continuation

If a later construction requires a common output close to the accepted tetrahedral first-return branch, take

$$
n=(\delta,\delta,\sqrt{1-2\delta^2}),
\qquad 0<\delta\ll1
\tag{34}
$$

with \(\delta\) fixed independently of \(r\). The adaptive shape (7) has

$$
\sigma(n)=\sqrt{2\delta^2-3\delta^4},
\tag{35}
$$

so the inward margin is positive and of order \(\eta\delta\). Alternatively, the fixed shape \(f_3\) gives a positive margin of order \(\eta\delta^2\). Choose \(\eta,\delta,\epsilon_b\) sufficiently small, in that order as required by the fixed incoming margin.

The common output is then in the uniform rescaled neighborhood of the previously established transverse first positive \(v=0\) return. Smooth finite-time dependence preserves that later return, with all normal variables \(O(r)\). This continuation does not assert that the orbit stays within any particular radius-\(r\) cutoff throughout the later flight, or that it belongs to a specified matched return column.

## Scope

The construction supplies a true fixed-time rest-incoming branch into the common retained section, for an open set of spin axes and a relatively open full-normal zero-charge cap. It shows that the earlier scalar tetrahedral action is not globally slow over the occupied region. The coordinate-axis case used in the earlier action estimate is exceptional because the coupling (13) vanishes there.

The selected cone prevents a controlled selected outgoing history from reversing inside its certified region. It does not exclude the present independent rest input, whose selected data are incoming or have low unstable component.

A positive conserved metric for the complete fourteen-dimensional spin-three block remains unproved. The present result needs no such metric and supplies no global return, long-time retention, or minimal-domain spectral conclusion.
