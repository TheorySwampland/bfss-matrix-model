# A strict forbidden region for the actual vacuum source

## Result

The actual negative-endpoint vacuum has a strictly stronger configuration constraint than the centrifugal threshold alone. Put

$$
\tau=\frac{81}{4},\qquad t(y)=2U(y)x^2,\qquad
a(y)=s^2\|\Lambda_\omega\|,\qquad
\Lambda_\omega=\sum_i\operatorname{ad}_{\omega_i}^{*}
\operatorname{ad}_{\omega_i},\quad \omega=y/x,
$$

and define the real scalar defect

$$
\mathfrak d(y)=t(y)-\tau-
\frac{t(y)^2}{240x^6a(y)^2}.
\tag{1}
$$

On the existing compact balanced positive-potential support, $a$ is bounded above and below. For every fixed $\epsilon>0$, the actual vacuum representative $\psi$ satisfies

$$
\boxed{\quad
\|\mathbf1_{\{\mathfrak d\le-\epsilon\}}\psi\|\longrightarrow0.
\quad}
\tag{2}
$$

The same region has no actual raw or normalized Jacobian response, after any fixed interior scalar cutoff whose support stays a fixed distance inside it. The full higher source vanishes there in its established native form dual, and hence after every fixed bounded physical-energy filter. These conclusions retain its cubic Gauss term.

For an explicit constant, choose $\rho$ and $M$ from the already existing support bounds $x\le\rho$ and $s\|\mathcal A(\omega)\|\le M$. They are not additional observations. Set

$$
C_*=240\rho^6M^4,\qquad
\delta_0=\min\left\{\frac\tau2,\frac{\tau^2}{8C_*}\right\}>0.
\tag{3}
$$

Then $t\le\tau+\delta_0$ lies strictly inside the forbidden region in (2). Thus the actual mass is forced a fixed distance above $81/4$ on this support. This is a necessary property of the actual packet. It is not a uniform gap on every vacuum section, a concentration assertion near $81/4$, or fixed-scale tightness of the full raw response in the remaining region. This sixty-eighth-batch derivation is pending independent review.

## Actual interface

Use the original global physical Hamiltonian or its original native full Dirichlet realization, with the complete fermion space. The parameters and operators are

$$
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},\quad hNs^2=1,
\qquad L=-h^2\Delta+2\Phi+2U,\quad \mathsf A=L/h,
\quad B=\Phi+2U.
\tag{4}
$$

The accepted negative-endpoint representative $\psi=P_0\psi$ is physical, is supported in the same fixed interior balanced annulus as the actual observation $w$, and obeys

$$
\|\psi-w\|_{\mathcal H_{\mathsf A}}=o(1),\qquad
q_L[\psi]=o(h),\qquad \|B\psi\|=o(1),\qquad
\|\psi\|\le C.
\tag{5}
$$

Here $\|z\|_{\mathcal H_{\mathsf A}}^2=\|z\|^2+q_{\mathsf A}[z]$. The full $B\psi$ in (5) is small; no replacement of the full Yukawa multiplier by its vacuum compression is made in the Gauss argument below. The support has

$$
0<x_-\le x\le\rho,\qquad U\ge u_->0,\qquad
s\|\mathcal A(\omega)\|\le M.
\tag{6}
$$

The fixed vacuum-frame gap and all existing scalar buffers are retained. These are the accepted support conditions for this branch, with constants enlarged once if necessary to cover its fixed buffer.

The accepted angular identity is used as a stated theorem. With $r=\log x$, $\widehat z=x^{9d/2}z$, $\eta=\sqrt{2U}/x^2$, and $q^0=P_0(\Phi/x)P_0/\eta$, it gives

$$
J_h=h^2P_0(-\Delta_S)P_0+
\left(\frac92-h\right)^2P_0-
\left(q^0+\frac32h\right)^2\ge0,
\tag{7}
$$

and

$$
q_L[z]=\|x^{-1}A_0\widehat z\|^2+
\int e^{-2r}j_h[\widehat z(r)]\,dr,
\qquad A_0=h\partial_r+q^0+\eta e^{3r}+h/2.
\tag{8}
$$

The angular kinetic term differentiates the full section, including $P_0$. Its connection and all inactive fermion modes remain. Formula (8) uses the native angular form and does not introduce a self-adjoint Dirichlet supercharge.

For every gauge-invariant real scalar cutoff $f$ with $|f|\le C$ and $|\nabla f|\le Cs$ on (6), the charge product rule gives

$$
q_L[f\psi]\le Cq_L[\psi]+Ch^2s^2\|\psi\|^2=o(h),
\qquad \|Bf\psi\|=o(1),
\tag{9}
$$

because $h^2s^2=o(h)$. Only first weak derivatives are required. Thus $z=f\psi$ is a physical vacuum section to which (7)--(8) apply. Since $x$ is bounded above and below, (8) implies $\int j_h[\widehat z(r)]\,dr=o(h)$. Moreover,

$$
(q^0+\eta x^3)\widehat z=o_{L^2}(1),
\qquad (\eta x^3)^2=t.
\tag{10}
$$

All coefficients in (10) are uniformly bounded on the retained patch. Consequently (7) yields the actual angular balance

$$
\boxed{\quad
K_S[z]^2:=\|h\nabla_S\widehat z\|^2
=\int(t-\tau)|\widehat z|^2\,dr\,d\omega+o(1).
\quad}
\tag{11}
$$

No angular derivative of a norm-small radial profile is used.

## Physical Gauss coercivity

The accepted pointwise Yukawa--Casimir inequality says that, at a regular configuration and for a stabilizer-invariant fiber vector $v$,

$$
\sum_a\|G_av\|^2\ge
\frac{N^2|\langle v,\Phi(y)v\rangle|^2}
{240\lambda_*(y)\|v\|^2},
\qquad \lambda_*(y)=\|\Lambda_y\|.
\tag{12}
$$

This is the stated fiber inequality from the accepted orbital-energy result; its representation proof is not repeated. Physical Gauss identifies $G_az$ with the gauge-orbit derivative of $z$, up to a factor of modulus one. Gauge orbits are tangent to the sphere and their coefficient map has squared norm $\lambda_*(y)$. Therefore, pointwise,

$$
\sum_a\|G_az\|^2\le
\frac{\lambda_*(y)}{x^2}\,|\nabla_S z|^2,
\qquad \lambda_*(y)=\frac{x^2a(y)}{s^2}.
\tag{13}
$$

Combining (12)--(13), and using $hNs^2=1$, gives

$$
|\langle z,\Phi z\rangle|
\le\sqrt{240}\,x a(y)\,|z|\,|h\nabla_S z|.
\tag{14}
$$

This estimates the same angular kinetic energy as in (11). No independent orbit energy is added to it. Since $B=\Phi+2U$ and $U\ge0$, (14) implies

$$
\frac{2U}{xa}|z|
\le\sqrt{240}|h\nabla_S z|+\frac{|Bz|}{xa}.
\tag{15}
$$

The same inequality holds after the radial half-density transformation. Integrating it gives the useful finite inequality

$$
\boxed{\quad
\left\|\frac{t}{x^3a}\widehat z\right\|
\le\sqrt{240}\,K_S[z]+\left\|\frac{Bz}{xa}\right\|.
\quad}
\tag{16}
$$

All divisions here are uniformly bounded. Indeed the commutator energy obeys $2U\le s^2\lambda_*(y)x^2=x^4a$, so (6) gives $a\ge2u_-/\rho^4>0$. Also $a\le s^2\|\mathcal A(\omega)\|^2\le M^2$. For $z=f\psi$, equations (9), (11) and (16) consequently imply

$$
K_S[z]^2\ge
\int\frac{t^2}{240x^6a^2}|\widehat z|^2\,dr\,d\omega-o(1),
\qquad
\int\mathfrak d\,|\widehat z|^2\,dr\,d\omega\ge-o(1).
\tag{17}
$$

This is the new actual coercive constraint.

## Localization and the strict threshold

The scalar $a=s^2\|\Lambda_\omega\|$ is gauge-invariant and Lipschitz. On the fixed cap (6), differentiating the quadratic inertia before taking its operator norm gives

$$
|\nabla a|\le Cs,\qquad |\nabla t|\le C,
\qquad |\nabla\mathfrak d|\le Cs
\tag{18}
$$

almost everywhere. For the first estimate, the differential of $\Lambda_\omega$ has norm at most $C\|\Lambda_\omega\|^{1/2}|d\omega|$, and $\|\Lambda_\omega\|^{1/2}\le M/s$. The inverse powers of $x$ and $a$ in (1) are bounded. This is a first-derivative estimate and requires no differentiability of the largest eigenvalue at a crossing.

Choose a fixed smooth $F$ with $F=1$ on $(-\infty,-\epsilon]$ and $F=0$ on $[-\epsilon/2,\infty)$, and put $f=F(\mathfrak d)$ on the retained patch. Extend it using its fixed gauge-invariant buffer; no inverse inertia is continued to $a=0$. This Lipschitz scalar has precisely the derivative size allowed in (9). Since the support of $f\psi$ has $\mathfrak d\le-\epsilon/2$, (17) gives $\|f\psi\|=o(1)$ and proves (2). Smooth gauge-invariant approximation, or directly the weak charge product rule, gives the same conclusion. Its localization cost is $O(h^2s^2)=o(h)$ in $q_L$ and $O(hs^2)=o(1)$ in $q_{\mathsf A}$.

For the explicit constant in (3),

$$
\mathfrak d(y)\le p(t):=t-\tau-t^2/C_*.
\tag{19}
$$

If $0\le t\le\tau-\delta_0$, then $p(t)\le-\delta_0$. For $\tau-\delta_0\le t\le\tau+\delta_0$, one has
$p(t)\le\delta_0-(\tau-\delta_0)^2/C_*\le-\delta_0$. Hence (2) excludes the entire stated strip.

More generally, if $C_*\ge4\tau$, the scalar necessary interval is

$$
t_-\le t\le t_+,\qquad
t_\pm=\frac{C_*\pm\sqrt{C_*^2-4C_*\tau}}2,
\qquad t_->\tau.
\tag{20}
$$

Actual mass vanishes in every closed region a fixed distance outside this interval. If $C_*<4\tau$, then $p$ is uniformly negative and the whole observed vacuum norm vanishes. The sharper pointwise necessary region remains $\mathfrak d\ge0$. Neither statement places all surviving mass near the lower endpoint of its allowed region.

## Raw response and the full zero-occupation source

Let $f$ be one of the scalar cutoffs just constructed, supported where $\mathfrak d\le-\epsilon$. Equations (2) and (9) imply the stronger native conclusion

$$
\|f\psi\|_{\mathcal H_{\mathsf A}}=o(1).
\tag{21}
$$

Use the accepted actual raw representation
$k_\alpha=P_0K_\alpha^\perp\psi+o_{L^2}(1)$, where the full local operator $K_\alpha^\perp:\mathcal H_{\mathsf A}\to L^2$ is uniformly bounded. Its first-order coefficient is the complete harmonic Jacobian coefficient $-h\,c(DB_\alpha)$, where $B_\alpha=s b(y)e_\alpha$ and $\|DB_\alpha\|\le C$; all force and position terms remain. Thus

$$
\|[K_\alpha^\perp,f]\|\le Ch\|\nabla f\|_\infty
\le Chs=o(1),\qquad \boxed{\ \|f k_\alpha\|=o(1).\ }
\tag{22}
$$

For the actual normalized Jacobian $r_\alpha$, the accepted relation is
$k_\alpha=-r_\alpha-iW_\alpha w+ia_0R_\alpha w+o_{L^2}(1)$; the coefficient $a_0$ here is the earlier radial scalar and is distinct from the inertia $a$ in (1). The force and position multipliers are bounded on the patch. Since $\|fw\|=o(1)$ by (5),

$$
\boxed{\quad \|f r_\alpha\|=o(1).\quad}
\tag{23}
$$

In particular every physical $\mathsf A$ tail of these localized vectors vanishes, even with a varying tail threshold, because its norm is bounded by (22)--(23). The order is localization followed by spectral projection; no commutation of these operations is asserted.

Finally retain the complete skew source from the preceding theorem:

$$
\mathsf D_h=h^{1/8}\mathsf A,\qquad
\|\mathscr R_h\|_{\mathcal H_{\mathsf D_h}\to
\mathcal H_{\mathsf D_h}'}\le C,
\qquad \rho_h-\mathscr R_h\psi=o_{\mathcal H_{\mathsf D_h}'}(1).
\tag{24}
$$

Its established divergence-form second-order coefficient has norm $O(h^{-1/4})$ in the semiclassical derivatives; its remaining first-order coefficient is bounded. The first-derivative form commutator therefore gives

$$
\|[\mathscr R_h,f]\|_{\mathcal H_{\mathsf D_h}\to
\mathcal H_{\mathsf D_h}'}
\le C(h^{3/4}+h)\|\nabla f\|_\infty
\le Ch^{1/2}=o(1).
\tag{25}
$$

The scalar $f$ and the buffered vacuum projection are uniformly bounded multipliers of this form space and its dual. Equations (21), (24)--(25) consequently prove

$$
\boxed{\quad
f\rho_h=o_{\mathcal H_{\mathsf D_h}'}(1),\qquad
P_0f\rho_h=o_{\mathcal H_{\mathsf D_h}'}(1).
\quad}
\tag{26}
$$

For any fixed continuous compactly supported $F$, both $F(\mathsf D_h)$ and $F(\mathsf A)$ map this dual uniformly to $L^2$. Applying either filter to either vector in (26) therefore gives norm convergence to zero. This is a vanishing statement for the complete zero-occupation source in the forbidden region. It does not assert unfiltered $L^2$ convergence of that higher source.

## Domain and remaining gap

All Gauss statements are on physical sections and follow first on the smooth physical core, then by native form approximation. The fiber inequality is needed only almost everywhere on the regular orbit stratum. Scalar cutoff localization preserves physicality and the original boundary realization. Its costs were quantified in (9), (18), (22) and (25); no second derivative of the original observation cutoff is requested. The projection and the full Clifford space are retained, as are the already established form-dual source errors and the cubic Gauss contribution to $\mathscr R_h$.

The attempted direct angular CAR estimate for the compressed Jacobian is not used. Its projected divergence is bounded, but that alone does not control the complete contracted vacuum curvature. In particular the proof does not replace that curvature by a vanishing scalar error. The actual Gauss inequality instead supplies the positive lower bound for the same ordinary angular derivative appearing in $J_h$.

The remaining region $\mathfrak d\ge0$ can carry positive ordinary angular kinetic energy. No fixed physical $\mathsf A$ tail bound for the complete raw/Jacobian response there has been proved. The zero-occupation compression $P_0\mathscr R_hP_0$ is still skew and has no supplied positive coercive identity on that region. The five nonvacuum compatibility equations and the newer angular second-moment information do not by themselves supply such an identity. The original point-spectrum question remains open.

## Provenance

The new derivation is the combination (14)--(17), its legal scalar localization and strict threshold (18)--(20), and the actual raw/Jacobian and full-source consequences (21)--(26). The existing helper checked the pointwise Gauss constants, the radius powers and the strict scalar strip. The accepted fiber inequality, angular identity and source mapping were used as interfaces without a new audit of unchanged proofs. Only this new note was written. No external source, numerical research calculation, other research unit, excluded partner material, additional helper, old-note edit, index edit, git action or forum action was used.

## Forward interface

The sixty-ninth batch retains the full inertia, the Casimir contribution and radial-column removal. Two quartic debits strictly enlarge the actual forbidden region, with transverse kinetic and inertia remainders and localized full-source consequences. The surviving vertical current remains distinct. See the [new derivation](core-vacuum-inertia-source.md).
