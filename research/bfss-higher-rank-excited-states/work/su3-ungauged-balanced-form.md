# Ungauged SU(3) balanced form

Date: 2026-10-14. Batch: 042. Status: a representation-independent extension of the established global SU(3) coordinate deformation to the ungauged form, with a true-normal comparison and a charge-level treatment of its gauge shear. The new deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full. No spectral conclusion is asserted.

## Result

Let $\Phi_s^{(3)}$ be the **same global coordinate map** constructed in [SU(3) cluster-compatible deformation](su3-cluster-compatible-deformation.md), including its binary prescription, regular-overlap gauge alignment, and fixed partition. Let

$$
\mathscr H_3=L^2(\mathfrak{su}(3)^9;\mathcal F_3),
\qquad q_3^{\mathrm{ung}}=T+V_4+V_F
\tag{1}
$$

retain the full Clifford module and impose no Gauss constraint. For any spectator Hilbert space $\mathscr K$, the exact real half-density pullback by $\Phi_s^{(3)}$, tensored with $1_{\mathscr K}$, has a holomorphic common-form continuation satisfying

$$
\boxed{
|q_{3,s}^{\mathrm{ung}}[u]-q_3^{\mathrm{ung}}[u]|
\le C|s|\bigl(q_3^{\mathrm{ung}}[u]+C_0\|u\|^2\bigr).
}
\tag{2}
$$

The disk and constants are independent of the dimension of $\mathscr K$, its unitary color representation, and any spectator orbital or oscillator occupation. The domain is exactly the original closed ungauged form domain tensored with $\mathscr K$. The statement restricts to diagonal SU(3)-invariant vectors for any strongly continuous unitary spectator representation.

The auxiliary normal-coordinate map below is a comparison device. It does not replace the given global map. The comparison must retain the full gauge-orbit momentum: simply inserting an unbounded gauge generator in the physical binary estimate would leave a leading slow–fast cross term uncontrolled.

## Positivity and a weighted estimate

On the compact smooth Cartesian core, the spinor trace of the sixteen square identities cancels the Gauss term. With the convention that an individual physical charge square equals the Hamiltonian,

$$
q_3^{\mathrm{ung}}[u]
=\frac1{16}\sum_{\alpha=1}^{16}\|Q_\alpha u\|^2\ge0.
\tag{3}
$$

As in the [ungauged SU(2) construction](su2-ungauged-balanced-form.md#ungauged-positivity), this defines the canonical nonnegative closed form. No individual charged square is identified with the Hamiltonian.

On a binary cone let $R$ be the external radius, with $|X|\le CR$, $R\ge R_0$, and bounded $|\nabla R|$. Scalar multiplication by $R^{-1}$ gives

$$
q_3^{\mathrm{ung}}[R^{-1}u]
\le CR_0^{-2}q_3^{\mathrm{ung}}[u]+CR_0^{-4}\|u\|^2
\tag{4}
$$

by the charge Leibniz rule. Since $\|V_F(X)\|\le CR$, recovering the positive Cartesian kinetic and potential terms in the left side yields

$$
\boxed{
\|R^{-1}\nabla u\|^2
+\|R^{-1}\mathcal F(X)u\|^2
\le C\bigl(q_3^{\mathrm{ung}}[u]+\|u\|^2\bigr),
}
\tag{5}
$$

where $\mathcal F(X)$ denotes the tuple of commutators and its squared norm is a fixed multiple of $V_4$. Fixed interior cutoffs in (4) only add bounded derivative terms. This is a weighted Cartesian estimate, not control of the separate unweighted cancelling terms.

## The binary issue

Write $b=C+B$ in a $2+1$ cone, with $|B|<\epsilon R$. Let $\mathfrak n$ be the off-block color space. The intrinsic scalar-center slice sets $Y_e=0$, where $e=C/R$. Its exact physical momentum formula includes

$$
\xi_\ell=\mathsf H^{-*}
(S-\mathcal A^*p_{\mathrm h}-\mathsf D^*p_Y).
\tag{6}
$$

On the ungauged space $S$ must be replaced by the full coset momentum. The cross term between $\mathsf H^{-*}S$ and $\mathsf H^{-*}\mathsf D^*p_Y$ then has relative size $|B|/R$. It is not one of the decaying errors in the physical [nested binary form](nested-binary-balanced-form.md). Charging it to the separate fast kinetic energy would lose the cancellation.

The following normal chart makes its origin explicit and supplies the missing positive gauge energy.

## True normal bundle

Consider the smooth gauge saturation of all block-diagonal tuples $b=C+B$ in a slightly larger fixed binary cone. Denote this manifold by $\mathcal M_b$. Its tangent has the orthogonal splitting into block-diagonal variations and off-block orbit variations

$$
L_bw=([w,b_i])_{i=1}^9,\qquad w\in\mathfrak n.
\tag{7}
$$

Put

$$
S_b=L_b^*L_b,\qquad
\Pi_b=I-L_bS_b^{-1}L_b^*,\qquad
N_b=\ker L_b^*.
\tag{8}
$$

The external gap gives $cR^2\le S_b\le CR^2$, and $N_b$ has dimension $32$. The true normal-coordinate map is

$$
(g,b,Z)\longmapsto\operatorname{Ad}_g(b+Z),
\qquad Z\in N_b.
\tag{9}
$$

Here the coset coordinate $g\in SU(3)/S(U(2)\times U(1))$ is retained, with its usual associated-bundle identifications. The child coordinate and Clifford module remain unreduced. The intrinsic separated block projector gives uniform local uniqueness of (9) on a fixed normal width, after increasing $R_0$.

The projector in (8) is homogeneous of degree zero in $b$. Its first and second block-coordinate derivatives are $O(R^{-1})$ and $O(R^{-2})$. The second fundamental form of $\mathcal M_b$ is $O(R^{-1})$: its block-diagonal directions are affine, while differentiating an orbit direction uses the inverse orbit Gram matrix in (8). All assertions are uniform through child collisions; only the external gap is inverted.

Use the normal-bundle connection to separate horizontal and normal velocities. The Euclidean normal metric is exactly flat. The horizontal metric is the metric of $\mathcal M_b$ composed with $(1-\mathcal S_Z)^2$, where $\mathcal S_Z$ is its shape operator and $\|\mathcal S_Z\|\le C|Z|/R$. At $Z=0$, the positive horizontal kinetic form is

$$
T_B+t_C+t_{\mathrm{orb}},\qquad
t_{\mathrm{orb}}[u]
=\frac12\int\langle\eta u,S_b^{-1}\eta u\rangle,
\tag{10}
$$

where $\eta$ is the complete horizontal coset covector, including its bundle connection. It is not replaced by finite spin. In particular $t_{\mathrm{orb}}$ retains arbitrary color-angular occupation.

The leading orbit density is $(\det S_b)^{1/2}$. Its logarithmic block derivatives are $O(R^{-1})$, with second derivatives $O(R^{-2})$. The normal density factor is $\det(1-\mathcal S_Z)$. Flattening both factors gives only bounded inverse-radius scalar terms. A local normal-frame derivative contributes a normal rotation with coefficient $O(R^{-1})$; on $|Z|<K$ its differential action is bounded by $CKR^{-1}|p_Z|$. Thus the difference between Cartesian child/center derivatives and their normal-horizontal versions is estimated using $R^{-1}T_B$, $R^{-1}t_C$, and $R^{-1}T_Z$. The coset horizontal derivative itself stays in (10).

## Normal frozen form

The relation to the scalar-center slice is exact at fixed $b$. For $Y_e=0$, put $Z=\Pi_bY$. Its inverse is

$$
Y=Z+L_bw(Z),\qquad
w(Z)=-K_e^{-1}Z_e,
\tag{11}
$$

with $K_e=\operatorname{ad}(b_e)|_{\mathfrak n}$ and consistent bracket signs. Indeed $(Z+L_bw)_e=0$, while $\Pi_bL_bw=0$. The normal momentum is precisely the orthogonal projection of the Gauss-constrained scalar-slice momentum. After its positive linear density transformation, the fast kinetic form is $\tfrac12|p_Z|^2$.

For the linear bracket map $(J_bZ)_{ij}=[b_i,Z_j]-[b_j,Z_i]$,

$$
(J_bL_bw)_{ij}=[[b_i,b_j],w].
\tag{12}
$$

If $\kappa(B)^2=\sum_{i<j}|[B_i,B_j]|^2$, (11)–(12) show that changing between these fast slices changes the linear charge potential by at most $C\kappa(B)|Z|/R$. The quadratic potential difference is bounded by $C\kappa(B)|Z|^2$, and the resulting fermion contraction changes by $C\kappa(B)/R$.

Define the normal frozen charge $E_\alpha^N(b)$ directly from the normal momentum and the linear bracket potential. Its nonnegative spinor-averaged square is

$$
H_f^N(b)=\frac1{16}\sum_\alpha(E_\alpha^N(b))^2
=\frac12p_Z^2+\frac12\|J_bZ\|^2+M_N(b)\ge0.
\tag{13}
$$

The scalar mixed momentum-position term vanishes under the spinor trace. On a commuting child, the two root-normal oscillators give $M_N=V_{F,f}(b)$ exactly. The finite difference is smooth, homogeneous of degree one, and vanishes on the rank-at-most-one child locus. The SU(2) rank-one-minors estimate therefore gives

$$
\|M_N(b)-V_{F,f}(b)\|\le C\kappa(B)/R.
\tag{14}
$$

Equivalently this follows from the Clifford contraction in (12). Normal oscillator coercivity yields

$$
T_Z+R^2|Z|^2\le C(H_f^N+R).
\tag{15}
$$

Let $q_2^{\mathrm{ung}}$ be the complete ungauged child form and put

$$
q_*=q_2^{\mathrm{ung}}+t_C+t_{\mathrm{orb}}+q_f^N.
\tag{16}
$$

All four terms are nonnegative. No commutation between the child kinetic operator and the fast family is required. On the compact core,

$$
\int R^{-1}(T_B+V_B)
\le R_0^{-1}q_2^{\mathrm{ung}}+C\epsilon\|u\|^2.
\tag{17}
$$

The proof is the child form identity and $|V_{F,2}(B)|\le C\epsilon R$, with $R$ an external variable. It also controls $\kappa(B)/R$. Combining (15), (17), the metric comparison after (10), and the actual quartic remainder $\langle\mathcal F(B),\mathcal F(Z)\rangle$ gives

$$
\boxed{
|q_3^{\mathrm{ung}}[u]-q_*[u]|
\le \left(C\epsilon^2+\frac{C_K}{R_0}\right)q_*[u]
+C\|u\|^2.
}
\tag{18}
$$

For example $\kappa|Z|^2$ is bounded using (15) by $C\epsilon^2q_f^N+C\kappa/R$, and the last term is handled by (17). The normal-frame cross terms use $R^{-1}T_B$ and $R^{-1}T_Z$, not an unweighted fast kinetic estimate. Choose $\epsilon$ small and $R_0$ large. Then $q_3^{\mathrm{ung}}+C$ and $q_*+1$ define equivalent norms on the whole binary tube.

## The retained gauge graph

Write $G_{\mathfrak n}$ and $G_{\mathfrak k_0}$ for the full orbital-plus-fermionic gauge generators in a local moving block frame. The off-block generator differs from the covector in (10) by a normal rotation acting on $Z$ and bounded spin. Its contribution after division by $R$ is bounded by $CKR^{-1}|p_Z|+C/R$. The residual generator is the sum of child orbital action, fast orbital action, and finite spin. Consequently (15), (17), and (18) imply

$$
\boxed{
\|R^{-1}G_{\mathfrak n}u\|^2
+\|R^{-2}G_{\mathfrak k_0}u\|^2
\le C\bigl(q_3^{\mathrm{ung}}[u]+\|u\|^2\bigr).
}
\tag{19}
$$

For the residual term one uses $|B|\le\epsilon R$ and $|Z|\le K$ before (17). The extra inverse radius in that term is essential. No representation bound on either generator is asserted.

The construction may be carried out with a fixed spectator trivialization. Then the generators in (19) act only on the child configuration and its finite Clifford module. After restriction to diagonal invariants they equal the appropriate negative spectator generators, so the same estimate controls the unbounded spectator action without introducing a representation-dependent constant.

## A normal balanced comparison

Put $\lambda=e^s$, $\mu=e^{-s/2}$ and

$$
b_s=\lambda C+\Phi_s^{(2)}(B)=\lambda b+\delta_s(B).
\tag{20}
$$

The child correction and its first two derivatives are uniformly $O(|s|)$, with $\delta_s$ bounded. The full child map has the finite third derivative bound needed when differentiating compositions. Since $\Pi_{\lambda b}=\Pi_b$, the near-identity orthogonal transport $A_s(b):N_b\to N_{b_s}$ obtained from the polar factor of $\Pi_{b_s}|_{N_b}$ satisfies

$$
A_s-I=O(|s|/R),\qquad
D_bA_s=O(|s|/R),\qquad
D_b^2A_s=O(|s|/R).
\tag{21}
$$

The weaker derivative orders displayed here allow the bounded, nondecaying derivatives of $\delta_s$. For complex $s$ use the ordinary-transpose polar formula and its near-identity square-root branch. This gives holomorphic finite-dimensional coefficients; only the real family is called orthogonal.

Define the auxiliary normal map by

$$
\Psi_{N,s}(g,b,Z)
=\operatorname{Ad}_g\bigl(b_s+\mu A_s(b)Z\bigr).
\tag{22}
$$

At uniform slow scaling, its normal fast charge has factor $\lambda^{1/2}$ and its coset kinetic form has factor $\lambda^{-2}$. The bounded $\delta_s$ changes the fast quadratic coefficients by $O(|s|R)$, the fast kinetic coefficients by $O(|s|/R)$, and the fast fermion matrix by $O(|s|)$. Equation (15) controls these changes. Derivatives of $A_s$ introduce the same $O(|s|K/R)$ slow–normal coefficients controlled by (15) and (17). The orbit Gram matrix changes from $\lambda^2S_b$ by $O(|s|R)$, so its inverse-metric error is $O(|s|/R)$ relative to the positive term in (10).

The child part is the complete deformed ungauged SU(2) form. Equivariance makes its pullback commute with the residual bundle transport. The remaining density and shape terms have the anchored versions of the preceding weighted bounds. Hence the real and complex normal comparison form satisfies

$$
|q_{N,s}[u]-q_3^{\mathrm{ung}}[u]|
\le C|s|\bigl(q_3^{\mathrm{ung}}[u]+C\|u\|^2\bigr).
\tag{23}
$$

It is useful to retain a charge-level version. The SU(2) proof also gives uniformly bounded holomorphic differential maps $Q_{2,\alpha}(s)$ from its common form domain to $L^2$: in its inner chart the fast term is $\lambda^{1/2}E_{2,\alpha}$, the remaining first-order terms are the retained positive base momenta, and the quadratic normal and density terms are bounded. The averaged fast square controls every $E_{2,\alpha}$. On its outer support the separate bosonic form is coercive. This proves the charge-graph assertion using the same partition as the form proof.

In (22), the pulled-back charge has the analogous decomposition into this child charge, the center derivative, the full coset derivative, $\lambda^{1/2}E_\alpha^N$, and the weighted or bounded remainders just estimated. Thus

$$
\boxed{
\|Q_{N,\alpha}(s)u\|
\le C\bigl(q_3^{\mathrm{ung}}[u]+C\|u\|^2\bigr)^{1/2}
}
\tag{24}
$$

uniformly on a small complex disk. This bound concerns actual differential charge coefficients. It does not follow merely by taking square roots of a complex sectorial form.

## Comparison with the given binary map

Let $\Psi_{b,s}$ be the scalar-center binary prescription used in the fixed global map. Express it in the source coordinates (9). At the zero section its value is $b_s$. Its normal derivative has a vertical component because the scalar-center fast slice is tilted relative to $N_b$. Use (8) and the implicit equation for a small target gauge rotation to remove this component. The resulting equivariant gauge parameter $\Omega_s(X)$ vanishes at $s=0$ and at $Z=0$ and obeys

$$
|\Omega_s|\le C|s||Z|/R,\qquad
|(g_s^{-1}dg_s)_{\mathfrak n}|\le C|s|/R,
\qquad
|(g_s^{-1}dg_s)_{\mathfrak k_0}|\le C_K|s|/R^2,
\tag{25}
$$

where $g_s=\exp(i\Omega_s)$. The residual estimate follows because the leading parameter is off block: residual Maurer–Cartan components contain either a product of the parameter and its derivative or differentiation of the moving off-block projector. Both give the additional inverse radius. All estimates hold for a finite number of derivatives and their holomorphic parameter continuations.

For completeness, the local coordinate comparison behind this statement uses (11). Passing between scalar-slice and normal coordinates shifts the orbit by $O(|Z|/R)$ and the block-diagonal base by $O(|Z|^2/R)$. Uniform slow dilation and normal scaling leave only the corresponding vertical first-jet discrepancy. The bounded child correction changes the normal first jet by $O(|s|/R)$. The inverse of the implicit orbit derivative is $S_{b_s}^{-1}=O(R^{-2})$, which gives (25). No internal eigenvalue gap is used.

After this gauge alignment, write the map as $\widetilde\Psi_{b,s}$. On every fixed normal width,

$$
\boxed{
|\widetilde\Psi_{b,s}-\Psi_{N,s}|
+\|D\widetilde\Psi_{b,s}-D\Psi_{N,s}\|
+\|D^2\widetilde\Psi_{b,s}-D^2\Psi_{N,s}\|
\le C_K|s|/R.
}
\tag{26}
$$

These are ambient metric estimates. In particular an orbit displacement is counted with its physical factor $R$. The base displacement is $O(|s||Z|^2/R)$, the normal linear discrepancy is $O(|s||Z|/R)$, and the other normal Taylor terms are $O(|s||Z|^2/R)$. Differentiating these coordinate identities proves (26); bounded second and third child-map derivatives handle the child cutoff transition. The displayed common bound is intentionally weaker than the separate normal Taylor orders.

The differential pullback charge difference caused by (26) has first-order coefficient $O(|s|/R)$ and bounded zero-order coefficient $O(|s|)$. The latter uses the quadratic degree of the charge potential: its change is bounded by $C|X|\,|\widetilde\Psi_{b,s}-\Psi_{N,s}|+C|\widetilde\Psi_{b,s}-\Psi_{N,s}|^2$. The half-density derivative difference is $O(|s|/R)$ by the second-derivative estimate. Equations (5) and (24) therefore give the same anchored form bound for the aligned map. This argument avoids estimating a child quartic increment separately after cancellation.

## The gauge shear on the ungauged domain

Here is the exact reason the alignment may also be removed. For any small equivariant real gauge field $g(X)=\exp(i\Omega(X))$, let

$$
F(X)=\operatorname{Ad}_{g(X)}X.
\tag{27}
$$

Equivariance implies $\Omega(F(X))=\Omega(X)$. Hence its inverse is $X\mapsto\operatorname{Ad}_{g(X)^{-1}}X$, with the same source field. The map preserves ambient volume. One way to see this is to use the flow $X\mapsto\operatorname{Ad}_{\exp(it\Omega(X))}X$: its field is $\Omega^AG_A^{\mathrm{orb}}$, whose divergence is zero by infinitesimal equivariance and antisymmetry of the structure constants.

Include the finite fermion rotation and define

$$
(K_gu)(X)=\mathcal R_F(g(X))^{-1}u(F(X)).
\tag{28}
$$

For real $g$ this is unitary and commutes with the global gauge action. The chain rule and constant-gauge covariance give

$$
Q_\alpha K_g-K_gQ_\alpha
=\sum_{j,A}\Theta_{\alpha,j}(X)
(g^{-1}\partial_jg)^A\,K_gG_A,
\tag{29}
$$

up to the fixed factors of $i$ dictated by Hermitian generator conventions. The matrices $\Theta_{\alpha,j}$ are the bounded principal Clifford coefficients. Differentiating the fermion rotation supplies precisely the spin part completing the orbital generator to the full $G_A$. The same identity holds for a gauge-equivariant pulled-back charge, with its uniformly bounded principal symbol replacing $\Theta$.

Insert (25) in (29) and use (19). The charge error is bounded by

$$
C|s|\bigl(q_3^{\mathrm{ung}}[u]+C\|u\|^2\bigr)^{1/2}.
\tag{30}
$$

Expanding the sixteen squared charges, using (24), proves the anchored form bound for this gauge shear. The finite fermion rotation in (28) can then be removed: its derivative is $O(|s|/R)$, so its kinetic cross term is controlled by (5), while its change of the linear Yukawa matrix is bounded by $C|\Omega_s||X|\le C_K|s|$. Thus the plain coordinate gauge pullback obeys the same bound.

For complex $s$, this proof does **not** use a bounded exponential of a complex unbounded gauge generator. Continue the finite differential coefficient identity obtained from (29). The explicit inverse in (27), the matrix exponential of the finite color parameter, and their derivatives express the coefficients at the original real source point. They are holomorphic with the bounds in (25). Pair $Q_\alpha(\bar s)$ in the first slot with $Q_\alpha(s)$ in the second slot and use (19), (24), and (30). This proves the same complex form estimate without defining $K_g$ as a complex bounded operator.

Because the binary prescription is equivariant, target alignment by $g_s(X)$ is also source composition with the orbit map (27). Removing that alignment therefore recovers exactly the original $\Psi_{b,s}$. Together with (26), this proves the required ungauged local estimate for the given binary map, not merely for its normal comparison.

## Global completion

The remaining parts of the established global map require no further cancellation mechanism. In a regular commuting tube use the true normal bundle to the full commuting manifold and keep all its tangent derivatives, including the complete color-orbit covectors, in the positive slow kinetic form. The three normal root oscillators give the nonnegative full fast form. The shape and density errors have the same $O(\rho^{-1})$ weighted bound as in the physical construction. Thus its regular, aligned-overlap, and blending estimates remain valid on the full ambient space with this enlarged slow form.

On the coercive complement and the compact transition, $V_F$ is controlled by $V_4$ up to a bounded shift. Those ambient estimates never used a Gauss constraint. The fixed global map, its bounded correction to ordinary dilation, its real diffeomorphism property, and its holomorphic inverse-differential and half-density coefficients are unchanged.

Apply the same invariant squared IMS partition to an ungauged compact-core vector. The new binary estimate, the regular normal estimate with retained orbit momentum, and the original coercive estimates give (2). The IMS difference is a bounded scalar form of size $O(|s|)$. Tensor-valued norms satisfy every estimate with the same constant.

Polarization of (2) gives a bounded holomorphic perturbation on the original form space. On a sufficiently small disk its relative norm is below one, proving closedness and sectoriality with exactly the common domain. For real $s$, uniqueness of closure identifies it with the actual unitary half-density pullback by the fixed global $\Phi_s^{(3)}$. The real pullback preserves that domain.

Finally equivariance makes the real pullback commute with any diagonal child-plus-spectator SU(3) action. The continued forms are invariant by holomorphy. Compact group averaging preserves the common form domain, so restriction to diagonal invariants retains (2) with the same constants. The spectator representation may have arbitrarily large color and orbital generators.

This supplies the ungauged SU(3) child form required inside a larger block decomposition. It does not by itself establish the separate external fast estimate for an SU(4) $3+1$ tube, or any essential-spectrum or point-spectrum assertion.
