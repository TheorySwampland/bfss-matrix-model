# Low-third-row threshold gluing

Date: 2026-10-12. Status: new actual SU(3) global deduction, pending independent review. The proof uses the fully anisotropic internal remainder, the combined adaptive/Casimir core, and a uniform low-relative-degree channel gap. The established actual complementary compression, restricted-input Schur comparison, and finite Clifford-orbit reconstruction are applied with their explicit scale parameters.


Subsequent result in the same batch: [fixed third-row threshold gluing](fixed-third-row-threshold-gluing.md) supersedes the ratio condition below by a fixed sufficiently large third-row cutoff. This complete intermediate proof is retained independently.

## Result

For a dominant angular label set

$$
n=\lambda_1,\qquad b=\lambda_2,\qquad m=\lambda_3,
\qquad 0\le\lambda_4\le m.
$$

Consider any family on either Spin(9) weight lattice satisfying

$$
\boxed{m\longrightarrow\infty,\qquad
\frac{b^2}{n^2+n^{3/2}m}\longrightarrow0.}
\tag{1}
$$

For either color-conjugation sign and for all sufficiently late labels, both the ordinary signed restriction and the exact positive-superspin signed restriction have their own exact thresholds as spectral bottoms, no subthreshold spectrum, and no threshold eigenvector:

$$
\boxed{\inf\sigma(H)=\tau,\qquad
\sigma(H)\cap(-\infty,\tau)=\varnothing,\qquad
\ker(H-\tau)=\{0\}.}
\tag{2}
$$

No equality of the two thresholds is assumed. Constants in the inputs below are uniform in the angular ratios. The conclusion includes all compact angular cones with positive third scaled row, every family $b=o(n)$ with $m\to\infty$, and every family with $m\gg\sqrt n$. The sequential condition (1) also allows alternation between these regimes. If $b\asymp n$, it reduces to $m\gg\sqrt n$.

The separate [strongly separated first-row theorem](separated-first-row-gluing.md) also covers bounded $m$ above its fixed cutoff when $n\gg(1+b)(1+m)$. Neither theorem excludes eigenvalues above the relevant sector threshold or determines the original all-rank assertion.

## Internal scale

Put

$$
E_0=(bm)^{2/3},\qquad \Omega=b^{2/3}m^{-1/3}.
\tag{3}
$$

Replacing $\Omega$ by $(1+b)^{2/3}(1+m+\lambda_4)^{-1/3}$ changes it only by absolute comparable constants in this regime. The [fully anisotropic internal theorem](full-anisotropic-su2-remainder.md) gives, on both lattices and with either sign,

$$
\tau=F(b,m,\lambda_4)+O(\Omega),\qquad
\tau\asymp E_0,\qquad \Omega/E_0=1/m\longrightarrow0.
\tag{4}
$$

For every neutral positive fast occupation $N\ge2$, its actual admitted internal labels, allowing every color representation, obey

$$
e^{\rm enl}_{\lambda,N}\ge\tau-C\Omega N.
\tag{5}
$$

The $N+1$ in the internal theorem is absorbed because $N\ge2$. The physical scalar vacuum retains the exact ordinary threshold without loss. Summing the occupation spaces proves the ordinary coefficient form bound

$$
q_2[u]\ge\tau^J_{\lambda,\chi}\|u\|^2
-C\Omega\langle u,Nu\rangle.
\tag{6}
$$

For small occupation, the color-uniform lower remainder and coarse confinement control every admitted internal first row, including unbounded labels. Large occupation is covered by the exact ungauged nonnegativity and $\tau\le C m\Omega$. Thus (6) has no unstated internal energy cutoff.

## Uniform retained barrier

The [anisotropic low-orbit gap](low-orbit-anisotropic-gap.md) proves absolute $c,g>0$ such that, for all $n\ge b\ge m\to\infty$, every admitted channel with $\ell<cn$ has internal energy at least

$$
e_2\ge\tau_0+gE_0.
\tag{7}
$$

Here $\tau_0$ may be the minimum threshold in any fixed bounded ordinary neighborhood of the target. This statement requires no overlap condition (1). Its proof uses the exact harmonic lower degree $\ell\ge\|\eta-\mu\|_1$, the interlacing bound $\mu_2\ge m-O(1)$, coarse ratio-independent confinement when $m/n$ is small, and the previous compact-cone energy rigidity in the remaining region.

On $\ell\ge cn$, the center angular kinetic form pays $c'n^2/R^2$ on a compatible center annulus $r\asymp R$. Choose a small fixed $\beta>0$ and set

$$
B_R=\beta\min\{E_0,n^2/R^2\},\qquad
\theta_R=B_R/(gE_0)\le1/2.
\tag{8}
$$

Orthogonal internal-energy and harmonic decomposition gives

$$
\boxed{q_s[f]\ge(1-\theta_R)q_2[f]
+\theta_R\tau_0\|f\|^2+B_R\|f\|^2.}
\tag{9}
$$

In particular, on one ordinary signed target this is $q_s\ge\tau+B_R$. The estimate is for arbitrary raw slow coefficients in the indicated ordinary support. It neither diagonalizes the interacting Hamiltonian into fixed channels nor attributes annular support to a nonlocal superspin projection.

## Joining radius and core

Define the available radius representatives

$$
\mathcal R_A=\min\{n^{2/3},n^{3/4}\Omega^{-1/2}\},\qquad
\mathcal R_C=\min\{n^{2/3},nE_0^{-1/2}\},\qquad
\mathcal R=\max\{\mathcal R_A,\mathcal R_C\}.
\tag{10}
$$

The [low-third-row core](low-third-row-angular-core.md#combined-overlap-condition) proves that (1) is exactly the wide-overlap condition for these radius scales:

$$
L:=\max\{\Omega,E_0^{2/5}\}=o(\mathcal R).
\tag{11}
$$

The geometric part is uniformly smaller already: $E_0^{2/5}/\mathcal R_A\le Cn^{-1/20}$. Set

$$
R_*=\sqrt{\mathcal R L}.
\tag{12}
$$

Then $R_*/L\to\infty$ and $R_*/\mathcal R\to0$. The doubled radius $2R_*$ fits either the exact-threshold adaptive core or the Casimir core, with all their fixed constants, for every sufficiently late label. The choice may change along the family. Both give

$$
\boxed{q_H[u]\ge
\left[\tau+c\frac{n^2}{R_*^2}\right]\|u\|^2,
\qquad \operatorname{supp}u\subset\{|X|\le2R_*\}.}
\tag{13}
$$

The finite ordinary support of an exact superspin multiplet obeys the same estimate with its target threshold on the right. This uses the uniform upper error in (4) and the bounded fermion/Clifford shifts, as detailed in that core note.

## Actual ordinary exterior

The [actual complementary-gap proof](actual-threshold-complement-gap.md), with (6) replacing its rectangular occupation slope, gives

$$
QH Q\ge\tau+cR
\tag{14}
$$

whenever

$$
R\ge C\Omega,\qquad R^5\ge C(\tau+R)^2.
\tag{15}
$$

These conditions hold uniformly over $R\ge c_0R_*$ by (11)–(12). The same compactly cut covariant projection, actual density, compatible slow-center Dirichlet support, and projection-domain preservation are retained. Equation (14) is an estimate on the true complementary compression.

Write $h_R=1+\tau/(cR)\le C(1+E_0/R)$. The unchanged restricted-input Schur estimate is

$$
\mathfrak f_\tau[f]\ge(1-Ch_RR^{-3})q_s[f]
-\tau\|f\|^2-Ch_RR^{-2}\|f\|^2.
\tag{16}
$$

Its small relative coefficient and scalar error satisfy

$$
h_RR^{-3}\longrightarrow0,\qquad
\frac{h_R\tau R^{-3}+h_RR^{-2}}{B_R}\longrightarrow0
\tag{17}
$$

uniformly on all exterior annuli. To see the second limit, when $B_R\asymp E_0$, it follows from $R\gg E_0^{2/5}$ and $E_0\to\infty$. When $B_R\asymp n^2/R^2$, the ratio is bounded by

$$
\frac C{n^2}\left(1+\frac{E_0}{R}+\frac{E_0^2}{R^2}\right).
$$

Since $E_0\le n^{4/3}$ and $R\gg E_0^{2/5}$, its largest term is bounded by $CE_0^{6/5}/n^2\le Cn^{-2/5}$, and the other terms are smaller. No fixed angular ratio enters this estimate.

Apply (9) to (16), retain the same small positive fraction of the full slow energy, and use the established complementary-minimizer norm estimate. The resulting full-norm bound is

$$
q_H[u]-\tau\|u\|^2
\ge c\omega(R)\|u\|^2,
\qquad
\omega(R)=\min\{R,E_0,n^2/R^2\}.
\tag{18}
$$

## Ordinary global gluing

On regular three-singleton annuli the [actual occupation comparison](regular-singleton-occupation.md) gives a lower energy of order $mR$ once $m$ exceeds its fixed fermion and geometric cutoff. Since $\tau\asymp E_0=m\Omega$ and $R\gg\Omega$, it leaves a positive margin above $\tau$. The noncommuting part has lower bound $cR^4-CR$ and likewise dominates $\tau$ by $R\gg E_0^{2/5}$.

Use the existing invariant shape partition and bounded-overlap radial IMS partition joined at $R_*$. Its exterior errors are $O(R^{-2})$; (18) absorbs them because

$$
\omega(R)R^2=\min\{R^3,E_0R^2,n^2\}\longrightarrow\infty
\tag{19}
$$

uniformly for $R\ge c_0R_*$. The transition error is absorbed by (13). The resulting strictly positive weighted form above the exact threshold excludes subthreshold spectrum and a threshold eigenvector. The established essential threshold identifies the ordinary spectral bottom. This proves the ordinary part of (2).

## Exact superspin restoration

For an exact positive-superspin label $\kappa$, let $\mathcal B_\kappa$ be its ordinary support, let $\tau_0$ and $B$ be the minimum and maximum ordinary signed thresholds in that support, and let $\tau$ be its own exact signed threshold. The exact threshold relation and (4) give

$$
\tau_0\le B\le\tau,\qquad
\Delta:=\tau-\tau_0=O(\Omega).
\tag{20}
$$

The ordinary conclusion excludes any exact superspin eigenvalue $E\le B$. Suppose $B<E\le\tau$. Then

$$
E\asymp E_0,\qquad
\delta_E:=\Delta/E=O(1/m)=o(1),\qquad
\Delta=o(R_*).
\tag{21}
$$

The ordinary complementary bound (14) on the whole finite ordinary support therefore remains a gap of order $R$ above $E$. Its Schur factor now obeys $h_R=1+E/(cR)\le C(1+E_0/R)$.

Insert the exact internal threshold-restoration identity into (9). For a raw coefficient $f$ and the exact slow-superspin projector $\Pi$,

$$
q_s[f]\ge[\tau+B_R-\theta_R\Delta]\|f\|^2
-(1-\theta_R)\Delta\|(1-\Pi)f\|^2.
\tag{22}
$$

The scalar loss is negligible uniformly, because

$$
\theta_R\Delta/B_R=\Delta/(gE_0)=O(1/m)\longrightarrow0.
\tag{23}
$$

The [finite Clifford-orbit estimate and exact square completion](superspin-threshold-gluing.md) apply with this barrier. Their coefficients have the forms

$$
a_R=Ch_RR^{-3},\quad
\beta_R=C\delta_Eh_R^2R^{-6},\quad
c_R^0=Ch_RR^{-2},\quad
c_R^1=C\delta_Eh_R^2R^{-5},\quad
d_R=C\delta_Eh_RR^{-3}.
\tag{24}
$$

Every absorption follows from (17). Indeed $a_R\to0$, $\beta_R=O(\delta_Ea_R^2)$, $d_R=O(\delta_Ea_R)$, and $c_R^1=O(\delta_Ea_Rc_R^0)$. Thus

$$
a_R+\beta_R+d_R=o(1),\qquad
\frac{(a_R+\beta_R)E+c_R^0+c_R^1}{B_R}=o(1).
\tag{25}
$$

Retaining the positive slow-energy fraction in the square completion, rather than substituting a lower bound into its negative coefficient, gives the full localized norm estimate

$$
D_R\ge c\omega(R)\,\mathbb E_I\|\eta_R\zeta_I\|^2
-C\delta_EJ_R^{\rm loc}.
\tag{26}
$$

Here $\zeta_I$ are the finite normalized eigencharge orbit, and $J_R^{\rm loc}$ is the actual cutoff-commutator density. No spatial cutoff is asserted to preserve exact superspin. The projector $\Pi$ is used only for the internal threshold; the angular bound remains on the localized raw coefficient.

The exact orbit-averaged IMS identity now combines (13), (26), the singleton margin, and the noncommuting margin. The extra localization loss is bounded by $C\delta_E$ times the ordinary IMS density. It is absorbed by (19), since $\delta_E$ is bounded and even tends to zero. A nonzero eigenvector would have a strictly positive weighted norm bounded above by zero, which is impossible.

The exact superspin essential spectrum is $[\tau,\infty)$; the ordinary lower bound also excludes the zero edge. Therefore any remaining subthreshold spectrum would be an eigenvalue. The contradiction above proves its absence and excludes the threshold eigenvector, completing (2).

## Remaining region

Condition (1) describes sufficient overlap of the available core and exterior estimates, rather than a necessary spectral condition. For comparable first two rows and $m\lesssim\sqrt n$, it does not provide a wide joining region. Small fixed third rows are not covered except in the separate strongly separated-first-row theorem. The spectral dynamics above each exact sector threshold remains open even where (2) is proved. The assertion of unbounded positive point spectrum at every fixed rank $N\ge3$ is still unresolved.
