# SU(4) cluster overlap

Date: 2026-10-14. Batch: 043. Status: an explicit coarse $2+1+1$ overlap comparison for the existing $3+1$ and $2+2$ coordinate prescriptions, with an unrestricted surviving SU(2) child, and the subsequent regular four-singleton collar. The new deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full. This note supplies overlap geometry and its weighted form cost; it does not independently construct the direct $2+1+1$ fast-form realization or a global spectral parametrix.

## Result

Fix a labeled coarse partition with a double block $A$ and singleton blocks $3,4$. Write a point on its gauge-saturated block-diagonal manifold as

$$
b_i=\operatorname{diag}(x_{A,i}I_2+B_i,x_{3,i},x_{4,i}),
\qquad 2x_A+x_3+x_4=0,
\tag{1}
$$

where $B$ is the complete traceless SU(2) child. Put $\rho=|b|$ on the zero section and assume

$$
\min\{|x_A-x_3|,|x_A-x_4|,|x_3-x_4|\}\ge\delta\rho,
\qquad |B|\le\epsilon_c\delta\rho.
\tag{2}
$$

Here $\delta>0$ is fixed, and $\epsilon_c$ is chosen below the actual inner binary plateau margin of the given SU(3) child map. Constants below may depend on $\delta$ and the fixed widths, but not on $\rho$ or the child size inside (2). No child commuting condition is imposed.

Use the true coarse normal coordinate $X=b+Y$, $Y\in N_b$, with the equivariant gauge reconstruction understood and $|Y|<K$. The direct normal prescription is

$$
F_{N,s}(b+Y)=b_s+\mu W_s(b)Y,
\qquad
b_s=\lambda b+\delta_s(B),\quad
\lambda=e^s,\quad\mu=e^{-s/2},
\tag{3}
$$

where $\delta_s(B)=\Phi_s^{(2)}B-\lambda B$ is embedded only in block $A$. Let $C=b-B$ be the scalar coarse center and let $T_b:N_C\to N_b$ be the polar factor of $\Pi_b|_{N_C}$. The prescribed transport is $W_s=T_{b_s}T_b^*$, with $N_{\lambda C}=N_C$. Thus, writing $Y=T_by$, (3) is precisely the direct product map $(C,B,y)\mapsto(\lambda C,\Phi_s^{(2)}B,\mu y)$ in the scalar-normal trivialization. This choice is part of the actual direct-channel form construction: the raw moving fiber $N_b$ cannot be treated as a product when differentiating in the child variables.

On the respective hierarchical collars specified below, let $F_{h,s}$ be either the actual [SU(4) $3+1$ map](su4-three-plus-one-reduction.md) or the actual [SU(4) $2+2$ map](su4-two-child-binary-reduction.md). There is an equivariant analytic gauge alignment $g_{h,s}(X)$ such that $\widetilde F_{h,s}=\operatorname{Ad}_{g_{h,s}}F_{h,s}$ satisfies

$$
\boxed{
\begin{aligned}
|\widetilde F_{h,s}-F_{N,s}|
&\le C_{\delta,K}|s|\frac{|Y|+|Y|^2}{\rho},\\
\|D\widetilde F_{h,s}-DF_{N,s}\|
&\le C_{\delta,K}|s|\frac{1+|Y|}{\rho},\\
\|D^2\widetilde F_{h,s}-D^2F_{N,s}\|
&\le C_{\delta,K}|s|\rho^{-1}.
\end{aligned}
}
\tag{4}
$$

These are ambient derivative bounds at the real source point, with holomorphic continuation in $s$. The maps agree exactly at $Y=0$ and on all tangent directions to the coarse base. The normal first-jet difference is generally nonzero, of order $|s|/\rho$. It is caused by the bounded child correction $\delta_s(B)$, and vanishes when that correction vanishes.

## Collar and exact child branch

The narrow $3+1$ and $2+2$ descriptions need not intersect one another. They meet different portions of the direct coarse chart.

On the $3+1$ collar group $A\cup\{3\}$ against singleton $4$. Its triple center is $x_T=(2x_A+x_3)/3$. Require

$$
\delta\rho\le |x_A-x_3|\le c\epsilon_{31}|x_T-x_4|,
\qquad |x_T-x_4|\asymp\rho,
\tag{5}
$$

with strict margins inside the actual $3+1$ cone. The SU(3) child in that triple has a $2+1$ splitting with external radius comparable to $|x_A-x_3|$ and residual child $B$. Choose $\epsilon_c$ in (2) sufficiently small that $B$ lies strictly in the inner relative plateau of the fixed [SU(3) global map](su3-cluster-compatible-deformation.md). Choose $K$ below its fixed inner binary fast width, after allowing the uniform coordinate comparison constants. Finally increase the total starting radius so that $\delta\rho$ exceeds the fixed child radial cutoff.

Then the SU(3) child map is its **exact binary prescription** throughout this coarse collar. Its regular-overlap gauge alignment and its partition transition are inactive. This remains true for every noncommuting $B$ satisfying (2): the binary plateau places no commutativity requirement on its small relative child. The coarse fast coordinate changes the child hierarchy coordinates by $O(K)$ in the fast component and $O(K^2/(\delta\rho))$ in the base, which are absorbed by the chosen strict margins.

On the $2+2$ collar group $A$ against the singleton pair $\{3,4\}$. Require

$$
\delta\rho\le |x_3-x_4|
\le c\epsilon_{22}\left|x_A-\frac{x_3+x_4}{2}\right|,
\qquad \left|x_A-\frac{x_3+x_4}{2}\right|\asymp\rho.
\tag{6}
$$

The second SU(2) child is the separated singleton pair. On the coarse zero section it is commuting, and on the fixed normal width it lies in the exact balanced principal-axis plateau of its SU(2) map. The same choice of a sufficiently small $K$ and a sufficiently large starting radius ensures this on the whole collar. The first child is precisely the unrestricted $B$ in (1).

The constants in (5) and (6) can be chosen independently. In a sufficiently narrow construction these collars are disjoint: making both $|x_A-x_3|$ and $|x_3-x_4|$ tiny compared with $\rho$ would make all three coarse centers close, contrary to the definition of $\rho$ and (2). A direct coarse chart interpolates between their descriptions; no simultaneous tight $3+1$/$2+2$ configuration is assumed.

## Coarse normal geometry

Let $\mathfrak m$ be the off-block color space for the coarse partition $2+1+1$, and define

$$
L_bw=([w,b_i])_{i=1}^9,
\quad S_b=L_b^*L_b,
\quad \Pi_b=I-L_bS_b^{-1}L_b^*,
\quad N_b=\ker L_b^*.
\tag{7}
$$

The operators in (7) act on the off-block tuple space; the block-diagonal tangent directions are excluded from this definition of $N_b$. There are ten real coarse orbit directions and eighty real normal directions. The coarse base has the complete 27-dimensional child, eighteen center coordinates, and ten orbit coordinates. The total dimension is $27+18+10+80=135$.

The scalar coarse gaps in (2), together with the small child margin, give

$$
c_\delta\rho^2I\le S_b\le C\rho^2I,
\qquad \|S_b^{-1}\|\le C_\delta\rho^{-2}.
\tag{8}
$$

Every inverse used here is an external coarse inverse. Child eigenvalues are never separated or inverted. The normal projector has first and second base derivatives $O_\delta(\rho^{-1})$ and $O_\delta(\rho^{-2})$. The coarse gauge-saturated block manifold has second fundamental form $O_\delta(\rho^{-1})$, so it has a uniform fixed-width normal neighborhood after increasing the radius.

The scalar normal space $N_C$ is close to $N_b$ by the relative child bound in (2), so $T_b$ is well-defined. Its ordinary-transpose square-root formula gives the holomorphic continuation in the deformed base, fixed at $s=0$. For real $s$, $W_s$ is an isometry between the two real normal spaces. Since $T_{\lambda b}=T_b$ and $b_s=\lambda b+\delta_s$, boundedness of the child correction gives $W_s-I=O_\delta(|s|/\rho)$ as an ambient map on $N_b$.

For comparison only, let $U_s:N_b\to N_{b_s}$ be the polar factor of $\Pi_{b_s}|_{N_b}$. Because $\Pi_{b_s}-\Pi_b=O_\delta(|s|/\rho)$,

$$
\begin{aligned}
\|\Pi_{b_s}|_{N_b}-U_s\|&\le C_\delta |s|^2\rho^{-2},\\
\|W_s-U_s\|&\le C_\delta |s|\rho^{-1}.
\end{aligned}
\tag{9}
$$

The first, quadratic estimate follows because the Gram matrix of an orthogonal projection between nearby subspaces differs from the identity only to second order in their angle. The second allows the within-normal rotation introduced by the scalar-normal trivialization. Its first two child derivatives have the same $O_\delta(|s|/\rho)$ bound: derivatives of the bounded child correction need not decay, but each is accompanied by one external inverse radius. Both transports are exactly the identity if $\delta_s=0$.

## Base value and tangent derivative

On either collar the hierarchical formula at zero coarse fast coordinate is exactly

$$
F_{h,s}(b)=b_s.
\tag{10}
$$

For the $3+1$ hierarchy this follows from its exact SU(3) binary child branch: both levels multiply the coarse centers by $\lambda$, and the remaining child is $\Phi_s^{(2)}B$. For the $2+2$ hierarchy the separated singleton-pair child is dilated on its commuting zero section, while the remaining child again receives $\Phi_s^{(2)}$.

Equation (10) holds identically on an open portion of the full coarse base, including all allowed noncommuting child directions. Differentiating it proves exact equality of the tangent first jets. In particular the child tangent is the same full $D_B\Phi_s^{(2)}$, the center tangent is $\lambda$, and equivariance gives

$$
DF_{h,s}(b)L_bw=L_{b_s}w.
\tag{11}
$$

There is no approximation of the child tangent by ordinary dilation.

## Normal first jet

At the zero section let $E_h$ denote the hierarchical fast transversal. On the $3+1$ collar its pair components are the $A$–$3$ scalar-center slice and the two slices joining $A,3$ to $4$ with the outer center direction. On the $2+2$ collar its $A$–$3$ and $A$–$4$ components use the outer center direction, while its $3$–$4$ component is the normal plane of that singleton-pair child.

These spaces depend on the coarse center directions and are preserved when those centers are uniformly scaled. Their transversality to $\operatorname{Ran}L_b$ follows from the projected external gaps in the respective hierarchical cones. Every $Z\in N_b$ therefore has a unique decomposition

$$
Z=Y_h+L_bw_h,\qquad Y_h\in E_h,
\qquad |Y_h|\le C_\delta|Z|,
\quad |w_h|\le C_\delta|Z|/\rho.
\tag{12}
$$

All hierarchical fast coordinates have weight $\mu$. Combining (11) and (12) gives the exact first-jet formula

$$
DF_{h,s}(b)Z=\mu Y_h+L_{b_s}w_h.
\tag{13}
$$

After removal of its target vertical component, its normal part is $\mu\Pi_{b_s}Y_h$. Since

$$
L_{b_s}=\lambda L_b+L_{\delta_s},
\qquad \Pi_{b_s}L_b=-\lambda^{-1}\Pi_{b_s}L_{\delta_s},
\tag{14}
$$

the difference from the direct normal jet is exactly

$$
\boxed{
\mu\Pi_{b_s}Y_h-\mu W_sZ
=\mu(\Pi_{b_s}-W_s)Z
+\frac\mu\lambda\Pi_{b_s}L_{\delta_s}w_h.
}
\tag{15}
$$

Equations (9), (12), and boundedness of $\delta_s$ prove the $O_\delta(|s|/\rho)$ normal-jet bound. The second term in (15) need not vanish for a noncommuting child in its balanced cutoff region; the first term also includes the allowed within-normal transport difference. If $\delta_s=0$, then $N_{b_s}=N_b$, $W_s=I$, and both terms vanish exactly. Thus the exact aligned normal jet is recovered for a commuting child or wherever its map is ordinary dilation.

## Analytic alignment and second derivative

In the real source normal chart solve, with $\Omega_{h,s}(X)\in\mathfrak m_{\mathbb C}$,

$$
L_{b_s}^*\left(
\operatorname{Ad}_{\exp(i\Omega_{h,s}(X))}F_{h,s}(X)-b_s
\right)=0.
\tag{16}
$$

All transposes and pairings in the complex equation are bilinear continuations. At $s=0$, $\Omega_{h,0}=0$ because $Y\in N_b$. At $Y=0$, the solution is zero for every small $s$. Its derivative with respect to $\Omega$ is $S_{b_s}$ at the zero section, up to the fixed bracket convention. Equation (8) and the implicit-function theorem give a unique small solution, holomorphic in $s$ and real Hermitian for real $s$. It obeys

$$
|\Omega_{h,s}|\le C_{\delta,K}|s||Y|/\rho,
\quad |D\Omega_{h,s}|\le C_{\delta,K}|s|/\rho,
\quad |D^2\Omega_{h,s}|\le C_{\delta,K}|s|/\rho^2.
\tag{17}
$$

The source block projector and normal foot are real smooth functions of $X$. Equation (16) does not evaluate a spatial cutoff at a complex point. Its invariant definition and uniqueness ensure gauge, spatial, and compatible block-label covariance.

The derivative of (16) in a normal direction removes precisely the target vertical component of (13), so (15) is the normal jet of $\widetilde F_{h,s}-F_{N,s}$. Its coefficient and its first two child derivatives are bounded by $C_{\delta}|s|/\rho$. The differentiated child correction may have bounded nondecaying derivatives; they are multiplied by the factor $w_h=O_\delta(\rho^{-1})$ in (15).

Away from the zero section, the coordinate change between the hierarchy and the coarse normal chart has base displacement $O_\delta(|Y|^2/\rho)$ and gauge displacement $O_\delta(|Y|/\rho)$. Its shape derivatives have scale $\rho^{-1}$. Substituting the same $\Phi_s^{(2)}$ into the two base expressions leaves a difference of the following two types:

* The linear normal defect in (15), with coefficient $O_\delta(|s|/\rho)$.
* A normal Taylor remainder $O_{\delta,K}(|s||Y|^2/\rho)$, including the child evaluation at base arguments separated by $O_\delta(|Y|^2/\rho)$.

The bounded third spatial derivative of the SU(2) map controls the twice-differentiated child evaluation difference. All other chart derivatives are scaled geometric derivatives. Thus differentiating these two terms in the actual ambient metric proves (4). No derivative of the child correction is assumed to gain an extra inverse radius.

## Gauge momentum and form comparison

The alignment is a coordinate-dependent gauge rotation. Its leading Maurer–Cartan coefficient is off block and has size $O_\delta(|s|/\rho)$. Its residual block coefficient is $O_{\delta,K}(|s|/\rho^2)$: it contains a derivative of the moving block projector or a product of the gauge parameter with its derivative. The coarse Gram estimate (8) supplies the positive kinetic form for the complete off-block gauge covector. The residual SU(2) orbital derivative remains in the full child form.

Consequently the ungauged charge-chain-rule argument of [ungauged SU(3) balanced form](su3-ungauged-balanced-form.md#the-gauge-shear-on-the-ungauged-domain) applies verbatim to this coarse bundle. The exact extra first-order expression is the principal Clifford coefficient contracted with $(g^{-1}dg)^AG_A$, using the full orbital-plus-fermionic generator. The off-block part is controlled by its positive coarse orbit kinetic form; the residual part uses the additional inverse radius and weighted child/fast derivatives. No unbounded gauge generator is replaced by finite spin. At complex $s$, only the finite differential coefficient identity is continued; no bounded complex gauge-flow exponential is assumed.

The remaining comparison in (4) is directly between differential pullback coefficients. Its charge difference has the bounds

$$
\delta Q_\alpha
=a_{\alpha,s}(X)\nabla+v_{\alpha,s}(X),
\quad |a_{\alpha,s}|\le C|s|/\rho,
\quad |v_{\alpha,s}|\le C|s|(|Y|+|Y|^2+\rho^{-1}).
\tag{18}
$$

The first two derivative estimates in (4) control the inverse differential and half-density derivative. The charge potential is quadratic in $X$, so its change is bounded by $C|X|\,|\widetilde F_{h,s}-F_{N,s}|$ plus its square, giving the displayed normal-coordinate factors.

Suppose the direct coarse form has been realized with its actual shifted norm equivalent to

$$
q_{\mathrm{ref}}
=q_2^{\mathrm{ung}}+t_{\mathrm{center}}+t_{\mathrm{orbit}}+q_{\mathrm{ext}},
\qquad q_{\mathrm{ext}}\ge0,
\tag{19}
$$

and with the usual external oscillator control

$$
T_Y+\rho^2|Y|^2\le C(H_{\mathrm{ext}}+\rho).
\tag{20}
$$

These are the separate direct-channel form inputs; this overlap argument does not infer them from matching weights. On an annulus $\rho\asymp R$, the exact charge positivity and $\|V_F(X)\|\le CR$ give

$$
\|R^{-1}\nabla u\|\le CR^{-1/2}\|u\|_{\mathcal V},
\qquad
\|Yu\|+\|Y^2u\|\le C_KR^{-1/2}\|u\|_{\mathcal V},
\tag{21}
$$

where $\mathcal V$ is the shifted common actual form space. The first estimate uses $T+V=q_0-V_F$ on the core, and the second uses (19)–(20) and the fixed width. Thus (18) implies

$$
\boxed{
\|\delta Q_\alpha u\|
\le C|s|R^{-1/2}\|u\|_{\mathcal V}.
}
\tag{22}
$$

Provided the reference pulled-back charges are uniformly bounded $\mathcal V\to L^2$ on the parameter disk, as in the corresponding normal common-form construction, expansion of the averaged charge pairing yields

$$
|q_{h,s}^{\mathrm{aligned}}[u,v]-q_{N,s}[u,v]|
\le C|s|R^{-1/2}\|u\|_{\mathcal V}\|v\|_{\mathcal V}.
\tag{23}
$$

This also gives the fixed-vacuum $PP$ and both mixed form bounds once the fixed injection and complementary projection preserve $\mathcal V$. Alternatively, applying (18) directly to the known Gaussian section uses $Y\sim R^{-1/2}$ and $p_Y\sim R^{1/2}$, while the complementary gap controls the separate bosonic graph on the fixed complement. Both versions retain derivatives of the section and require no small operator norm for a slow coordinate translation.

## Regular four-singleton collar

The last overlap has a different zero section: all four blocks now commute separately. Write

$$
c_i=\operatorname{diag}(x_{A,i}+\beta_i,x_{A,i}-\beta_i,x_{3,i},x_{4,i}),
\qquad
\kappa_-\rho\le |\beta|\le\kappa_+\rho,
\tag{24}
$$

where $0<\kappa_-<\kappa_+\ll\epsilon_c\delta$ are fixed collar constants. Retain the coarse center gap in (2). All six full root separations are then bounded below by $c_{\delta,\kappa}\rho$. The constants may depend on the fixed ratio $\kappa_-/\delta$; no estimate as that ratio tends to zero is asserted. This is the boundary of a smaller $2+1+1$ child cone, with the larger direct cone still available on both sides.

Use the full regular normal coordinates $X=c+Z$, $Z\in N_c^{\mathrm{reg}}$, on a fixed width $|Z|<K_r$. Choose $K_r$ sufficiently smaller than both the coarse normal width and the exact SU(2) balanced plateau width. At a sufficiently large starting radius, every induced child coordinate has principal radius comparable to $|\beta|$ and child normal size strictly inside that plateau. The child prescription is therefore exactly its principal-axis balanced map throughout the collar. The comparison is not extended through its fixed fast cutoff transition.

The full regular normal space at $c$ splits orthogonally as

$$
N_c^{\mathrm{reg}}=N_{B_0}^{(2)}\oplus N_c^{\mathrm{coarse}},
\qquad
B_0=\operatorname{diag}(\beta,-\beta),
\qquad
\dim N_{B_0}^{(2)}=16,\quad \dim N_c^{\mathrm{coarse}}=80.
\tag{25}
$$

Here $N_{B_0}^{(2)}$ is the true normal to the SU(2) commuting manifold, precisely the fiber used by the principal-axis map. The other summand is the true coarse normal $N_b$ at $b=c$. On the first summand $D\Phi_s^{(2)}$ is $\mu I$. On the second, $\delta_s(B_0)=0$, so $W_s=T_{\lambda c}T_c^*=I$ and the direct normal derivative is also $\mu I$. The full tangent derivative is $\lambda I$, including the two child color-orbit directions. Consequently the direct map and

$$
F_{r,s}(c+Z)=\lambda c+\mu Z
\tag{26}
$$

have exactly the same value and full first jet at every point of the regular zero section. In particular the $O(|s|/\rho)$ defect allowed in (4) is absent there. This conclusion uses the scalar-normal transport from (3), not a substitution of the scalar slice $N_C$ for the physical normal $N_c^{\mathrm{coarse}}$.

On this collar all child and coarse geometric second derivatives have size $O_{\delta,\kappa}(\rho^{-1})$: the child radius is itself comparable to $\rho$, and its cutoff is constant. Taylor expansion of the two actual ambient maps therefore gives the stronger comparison

$$
\begin{aligned}
|F_{N,s}-F_{r,s}|&\le C|s||Z|^2/\rho,\\
\|DF_{N,s}-DF_{r,s}\|&\le C|s||Z|/\rho,\\
\|D^2F_{N,s}-D^2F_{r,s}\|&\le C|s|/\rho.
\end{aligned}
\tag{27}
$$

An additional regular gauge alignment can be imposed when convenient for the global assembly. With $J_cw=([w,c_i])_i$ on the full twelve-dimensional off-Cartan color space, solve

$$
J_c^*\left(\operatorname{Ad}_{\exp(i\Omega_{r,s})}F_{N,s}(X)-\lambda c\right)=0.
\tag{28}
$$

The Gram inverse is $O_{\delta,\kappa}(\rho^{-2})$. Since the unaligned first normal jet is already correct, the solution satisfies $\Omega_{r,s}=O(|s||Z|^2/\rho^2)$, $D\Omega_{r,s}=O(|s||Z|/\rho^2)$, and $D^2\Omega_{r,s}=O(|s|/\rho^2)$. The aligned map still obeys (27). As before, the source projection and cutoffs are real smooth functions, the finite equation is holomorphic in the parameter, and uniqueness supplies every gauge, spatial and Weyl identification.

The regular oscillator contains six positive root oscillators with frequencies comparable to $\rho$ and their cancelling fermion contribution. Its shifted full form gives the analogues of (20)–(21) with $Z$ replacing $Y$. Applying the charge comparison to (27) gives (22)–(23), with the regular actual shifted form norm. The optional alignment has an even smaller gauge coefficient than (17). Thus the direct-to-regular blend has the same decaying weighted form cost as the hierarchical-to-direct blend. No unbounded nonsinglet child is omitted on the latter overlap; on the present collar it has simply reached its exact regular plateau.

## Direct binary-to-regular collar

A $3+1$ or $2+2$ tube may also meet the regular four-singleton tube directly. On such a collar assume all six full root gaps at the commuting source $c$ are at least $g\rho$, with $g>0$ fixed. Then every separated child radius is comparable to $\rho$, with constants depending on the selected collar, and each child has a fixed normalized regular gap margin. Choose the full normal width sufficiently small that all relevant child fast cutoffs are in their inner plateaux. In $2+2$ both SU(2) maps are then exactly balanced. In $3+1$ the actual SU(3) map can still lie in its binary-to-regular **slow partition transition**; it is not replaced by the pure regular prescription.

That transition preserves the needed child first jet. At a regular commuting child tuple $c_3$, every active local SU(3) map $F_{a,s}$ has value $\lambda c_3$, tangent derivative $\lambda I$, and normal derivative $\mu Z_3$ modulo the child gauge orbit. Partial gauge alignment only changes that orbit term. For the actual parameter-independent partition $\chi_a$,

$$
\begin{aligned}
D\Phi_s^{(3)}(c_3)Z_3
&=\sum_a\chi_a(c_3)DF_{a,s}(c_3)Z_3
 +\lambda c_3\sum_a D\chi_a(c_3)Z_3\\
&=\mu Z_3+J_{c_3}\mathcal A_{3,s}Z_3,
\qquad
\|\mathcal A_{3,s}\|\le C_g|s|/|c_3|.
\end{aligned}
\tag{29}
$$

The differentiated partition term vanishes because $\sum_a\chi_a=1$. The second derivatives of the actual child map minus the identity are $O_g(|s|/|c_3|)$ on this collar: the active geometric derivatives have that scale, slow partition derivatives cost inverse child radius, and the inner normal cutoffs are constant. This uses the actual construction in [SU(3) cluster-compatible deformation](su3-cluster-compatible-deformation.md#analytic-gauge-alignment), including its partial alignment and blending, rather than assuming an absent exact regular plateau.

For either binary SU(4) map $F_{h,s}$, decompose a full regular normal vector into its binary slice components and a full gauge-orbit tangent. The outer slice components have weight $\mu$, and (29), or the two exact SU(2) jets, gives the same weight on the child normal components modulo gauge. Equivariance gives weight $\lambda$ on every gauge tangent. Therefore

$$
F_{h,s}(c)=\lambda c,\qquad
DF_{h,s}(c)|_{T_c\mathcal C}=\lambda I,\qquad
DF_{h,s}(c)Z=\mu Z+J_c\mathcal A_{h,s}Z,
\quad \|\mathcal A_{h,s}\|\le C_g|s|/\rho.
\tag{30}
$$

Use the full SU(4) equation (28) with $F_{h,s}$ in place of $F_{N,s}$. Its $O_g(\rho^{-2})$ Gram inverse removes the entire vertical term in (30), including the inherited child partition contribution. The alignment has the general bounds (17), and the aligned map has exactly the regular full first jet. Its second derivatives minus the identity remain $O_g(|s|/\rho)$, so Taylor expansion proves all three estimates (27) for $\widetilde F_{h,s}-F_{r,s}$. Thus (22)–(23) apply to these direct collars as well. The argument requires a fixed full regular gap margin and an inner fast width; it makes no claim about a child cutoff transition outside that width or an unbounded approach to a further collision.

## Blending and scope

Choose the overlap partition using the normalized coarse center ratios and $|B|/\rho$, with derivatives $O(\rho^{-1})$ and second derivatives $O(\rho^{-2})$. Keep its normal cutoff constant on the smaller fixed-width tube. Blend the aligned hierarchical maps with the direct map there, and blend with the regular map on the final or direct binary-to-regular collar. Each hierarchical-to-direct value difference vanishes at $Y=0$; every aligned regular-collar difference has the stronger quadratic vanishing in (27). Differentiating the partition only adds smaller terms to their estimates. The blended map therefore obeys (18)–(23) on every such collar. On the outer normal-cutoff transition one instead uses the coercive potential region of the global construction.

All maps coincide with the identity at $s=0$, preserve the trace constraint, and use the same child map. Label changes preserve the comparison: the direct prescription is symmetric in the two singleton labels, and the original $2+2$ prescription already uses identical maps in its two equal blocks. Gauge alignment is unique and hence compatible with those identifications. No new scalar fast-vacuum character is introduced by this coordinate argument.

The established geometric statements are (4), with exact tangent agreement and explicit nonzero normal defect (15), and (27), with exact full first-jet agreement at the regular zero section after any required alignment. Given the direct coarse form and charge graph in (19)–(20), together with their regular counterpart, they supply the required decaying weighted blend estimates. The hierarchical-to-$2+1+1$ argument uses the exact child branches specified above. The direct $3+1$-to-regular argument instead includes the actual SU(3) slow partition transition through (29)–(30). Neither argument crosses an uncontrolled child fast cutoff transition. Global SU(4) assembly must choose its collar margins and fixed widths accordingly.
