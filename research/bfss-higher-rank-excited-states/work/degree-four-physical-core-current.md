# Degree-four physical core current

Date: 2026-10-20. Batch: 070. Status: a degree-four extension of the actual current construction and its physical source bookkeeping, yielding direct core capture in named finite constants. No numerical value of the final physical capture constant has been evaluated.

The research [ENTRY](../ENTRY.md) was read fully. Inputs are the [fixed-rank Mellin plateau current](fixed-rank-mellin-plateau-current.md), [fixed-rank cluster geometry](fixed-rank-cluster-plateau-current.md), and the actual retained-row source and complementary reconstruction used in the [inherited-threshold moment argument](fixed-rank-inherited-threshold-moment.md). The argument below is specialized to rank three when a physical core is identified.

## Statement

Fix a band \(a\le E\le M\), with \(a>0\). The existing actual channel construction can be used with potential degree \(p=4\). It gives a direct physical core estimate without first proving or quantifying a positive position moment.

More precisely, after fixing the finite geometry and cutoff profiles, there are positive constants \(\gamma,A_M,D_M,c_M\), an admissible onset \(R_{\mathrm{ad}}(M)\), a finite integer \(j\ge0\), and a finite local coefficient budget \(B_M(R)\) such that, for \(R\ge R_{\mathrm{ad}}(M)\),

$$
\gamma\sum_I\|\mathbf1_{\rho>C_0R}\zeta_I\|^2
\le
\epsilon_M(R)\sum_I\|\zeta_I\|^2
+B_M(R)\sum_I\|\chi_R\zeta_I\|^2,
\qquad
\epsilon_M(R)\le \frac{A_M}{R}+D_MR^j e^{-c_MR}.
\tag{1}
$$

Here \(\rho=\langle X\rangle\), \(\chi_R\) is a gauge-invariant physical-ball cutoff equal to one on \(\rho\le C_0R\), and
\(\zeta_I=c_I\psi\) runs over the \(2^{16}\) normalized charge words of the actual eigenspace. The cutoff may have larger fixed padding, absorbed in \(C_0\) and its support radius.

The quantities in (1) are geometric, source and local cutoff budgets. They do not involve a parent projection, a child threshold gap, a limiting absorption constant, or the unknown first moment. Their numerical values still have to be retained in the underlying local estimates. The starting radial constant \(45/4\) below is not the final \(\gamma\).

The constants have distinct tasks. The mass constant \(\gamma\) is the final degree-four plateau constant times the physical frame reconstruction lower bound, after reserving the fixed absorption fraction. The constant \(A_M\) is the finite sum of the bulk dual-source, row mismatch, genuine projection-switch and extension budgets in (9)–(12), including the bounded-overlap and charge-orbit factors. The constants \(D_M,c_M,j\) are the transverse exceptional-collar tail budget. The onset \(R_{\mathrm{ad}}(M)\) enforces the actual fast-complement and coordinate assumptions. Finally \(B_M(R)\) is the finite norm budget of the physical inner-cutoff columns after local IMS; its input is restricted to the padded physical ball. It is not a resolvent or eigenstate norm.

Taking \(R\) so that \(\epsilon_M(R)\le\gamma/2\) gives

$$
\sum_I\|\chi_R\zeta_I\|^2
\ge
\kappa_{\mathrm{orb}}\sum_I\|\zeta_I\|^2,
\qquad
\kappa_{\mathrm{orb}}
=\frac{\gamma}{2(\gamma+B_M(R))}.
\tag{2}
$$

The last section converts (2) to a core estimate for \(\psi\) itself, with explicit dependence on \(a\). The separate [physical core-to-Hermite argument](physical-core-hermite-capture.md) can then supply an exhaustive Gaussian observation.

There is an explicit sufficient onset in these named constants. Put \(J_0=1\), and for \(j>0\) put \(J_j=(2j/(e c_M))^j\). Since \(R^j e^{-c_MR/2}\le J_j\), it suffices to take
\[
R\ge R_*:=
\max\left\{
1,\ R_{\mathrm{ad}}(M),\
\frac{4A_M}{\gamma},\
\frac2{c_M}\log_+\!\left(\frac{4D_MJ_j}{\gamma}\right)
\right\},
\qquad \log_+x=\max(0,\log x).
\]
This makes each term of \(\epsilon_M(R)\) at most \(\gamma/4\).

## Actual degree-four geometry

Set
\(p=4\), \(m=p-1=3\), and \(\alpha_p=(p+5)/2=9/2\).
Use the same coefficient-one tree sum, with root exponent \(-9/2\), and the same critical \(-9/2\) exponent on every proper internal node. For a homogeneous convex potential \(\Phi_4\), define

$$
q=(4\Phi_4)^{1/4},\qquad
h_L=(1+q/L)^{-3},\qquad
\Psi_L'(q)=q^3(1+q/L)^{-3},\qquad
U_L=\Psi_L(q),\qquad
W_L=w_4h_L^{-1/2}.
\tag{3}
$$

The actual adaptive radial calculation gives, with \(u=L/(L+r)\),

$$
Q_3(u)=12+\frac32u-3u^2+\frac34u^3,
\qquad
Q_3(u)-\frac{45}{4}
=\frac34(1-u)(1+3u-u^2)\ge0.
\tag{4}
$$

Thus the isotropic starting field has a uniform positive mass remainder \(45h_L/4\), with the complete positive internal-tree contribution retained. This is the bounded-current calculation, not just the unbounded homogeneous endpoint.

The original scalar-floor proof extends to this parameter. Its normal critical factor still has degree \(-d_{\mathrm{normal}}/2\) and normal Laplacian constant at least \(45/4\). The identity
\(L_AQ=4\sum_i v_iQ_{v_iv_i}\)
still cancels the complete anisotropic quadratic correction. The cutoff-jet recurrence contains only \(1/p\) and \(m/p\), now \(1/4\) and \(3/4\); it has no denominator \(p-5\). The adaptive ratio uses positive powers \(1/4\) and \(3/2\) of smooth positive profiles. Its finite derivatives remain bounded on the same compact normalized parameter sets.

Consequently the complete compatible and incompatible losses have the actual degree-four scale

$$
C h_{0,L}
\bigl(\kappa+\delta^2+\beta\eta+\beta\eta^3
+\delta^{5/2}+\delta^{9/2}\bigr).
\tag{5}
$$

Choosing the logarithmic length, outer width and flat-start width in the established order preserves a positive final constant. Convex radius-floor composition and exact protected plateaus are unchanged. At rank three only the binary floor stage is needed. In particular there is a fixed \(\Phi_4\) for which

$$
\operatorname{Hess}U_L\ge0,\qquad
\mathcal R_{W_L}[U_L]\ge c_4h_L
\tag{6}
$$

on every required center space and actual macro plateau, uniformly in \(L\).

For completeness, the radial positivity also extends uniformly to \(4\le p\le p_1<9\). The polynomial is concave in \(m\); interpolation between \(Q_3\ge45/4\) and \(Q_8\ge0\) gives
\(Q_m\ge(9/4)(8-m)\) for \(3\le m<8\).
Only \(p=4\) is needed here.

## No noncompact macro-core error

Do not insert an artificial modification on a fixed macro ball. Such a ball would leave the child coordinates unrestricted.

The homogeneous potential is smooth on the center sphere and positive there. At the total center origin, set \(U_L(0)=0\). Direct differentiation gives
\(|D^kU_L|\le C r^{4-k}\) for \(k\le4\), with constants uniform in \(L\). Thus
\(U_L\in C^{3,1}_{\mathrm{loc}}\),
\(\nabla U_L\in W^{3,\infty}_{\mathrm{loc}}\), and
\(\Delta^2U_L\) is a locally bounded function, with no delta distribution at the origin.

Let \(\eta_\varepsilon\) vanish on \(r\le\varepsilon\) and equal one on \(r\ge2\varepsilon\). The current quadratic form satisfies

$$
\left|\mathcal C_L[\eta_\varepsilon f]-\mathcal C_L[f]\right|
\le C\int_{r<2\varepsilon}
\left(r^2|\nabla_y f|^2+|f|^2\right)
\longrightarrow0.
\tag{7}
$$

The complete product graph controls the free-center \(H^1\) norm. Hilbert-valued Hardy in center dimension at least nine also gives graph convergence of this cutoff approximation. The coefficients of the current vanish sufficiently rapidly at the origin, while its fourth-order scalar coefficient stays bounded. Therefore the punctured-core current identity and positive lower bound extend as quadratic-form identities. No compactness of the retained child is used.

Protected cluster collisions are handled by the same exact normal inactivity as before. Equation (7) removes only the total center origin. It produces no error supported on “small macro center, arbitrary child.”

The source dual estimates can be used with the inhomogeneous weight \(r_+=\langle y\rangle\):

$$
\|r_+^{-2}A_Lf\|^2
+\|r_+^{-2}i[S,A_L]f\|^2
\le C\mathcal E_L[f].
\tag{8}
$$

Near the origin this follows from
\(\nabla U_L=O(r^3)\), \(\operatorname{Hess}U_L=O(r^2)\), and the mass term in (6). Away from it the scalar radial ratio is
\(q^{-4}(\Psi_L')^2/\Psi_L''=(1+q/L)^{-2}/3\).
No globally small \(R^{-2}\) factor is claimed for the second term in (8).

## Actual source and switch budget

Work first with actual physical exterior onset \(\rho\ge R\). The old \(a=0\) shell estimates give charge defects \(F_s,G_s,\kappa_s,\kappa'_s\) of size \(Cs^{-5/2}n_s\), with
\(\sum_s n_s^2\le C_M\sum_I\|\zeta_I\|^2\).
On original physical shells and genuine comparable-scale interfaces, the complete center radius is comparable to \(s\). Hence the degree-four source norm is

$$
\sum_{s\gtrsim R}s^4
\bigl(\|F_s\|^2+\|G_s\|^2
+\|\kappa_s\|^2+\|\kappa'_s\|^2\bigr)
\le \frac{C_M}{R}\sum_I\|\zeta_I\|^2.
\tag{9}
$$

There is no need to assert the old weighted-source theorem at \(a=-1/2\). In particular its weighted full-graph bound for an abstract correction would fail when the macro radius is much smaller than the active input scale. The following direct estimates are the appropriate replacement.

On a common retained row, covariance is exact before estimates. The ordinary squared-partition and signed IMS terms therefore cancel exactly as in the established construction. The remaining retained mismatch has graph norm \(Cs^{-3/2}n_s\). Since the degree-four current has kinetic coefficient of order \(s^2\), its mismatch cost is

$$
C s^2\|e_s\|_{\mathcal V}^2
\le C s^{-1}n_s^2.
\tag{10}
$$

For a true coarse/fine projection switch, retain both charge columns before subtracting the coarse and fine identities. The existing free-macro improvement gives
\(\|g_s\|+\|p_y g_s\|\le Cs^{-3/2}n_s\).
The actual complementary current is consequently bounded by

$$
C\left(s^2\|p_y g_s\|^2+\|g_s\|^2\right)
\le C s^{-1}n_s^2.
\tag{11}
$$

Thus the coarse/fine switch is not being identified with a pure scalar row frame. Its genuine complement is retained and estimated in (11). The leading ordinary source columns themselves are never estimated separately in the \(r_+^2\) norm.

For an abstract completed extension, let \(\ell\) be the active physical input scale. Its macro output only satisfies \(r_+\le C\ell\). The established local correction supplies
\(\|\mathcal D_\ell v\|\le C\ell^{-5/2}n_\ell\) and
\(\|Z_\ell v\|+\|p_yZ_\ell v\|\le C\ell^{-3/2}n_\ell\).
Therefore

$$
\|r_+^2\mathcal D_\ell v\|^2
\le C\ell^{-1}n_\ell^2,\qquad
|\mathcal C_L[Z_\ell v]|
\le C\ell^{-1}n_\ell^2.
\tag{12}
$$

This remains true when \(r_+\ll\ell\), including the macro origin. The current estimate uses the improved macro derivative and does not replace it by the larger complete child graph norm. Bulk-current pairings with this correction have the same bound: \(A_LZ_\ell v=O(\ell^{3/2})n_\ell\), paired with a bulk source \(O(\ell^{-5/2})n_\ell\).

In the exterior construction, these active inputs have \(\ell\gtrsim R\). Equations (9)–(12), finite overlap and Young's inequality give
\(\varepsilon\mathcal E_L+C_{\varepsilon,M}R^{-1}\sum_I\|\zeta_I\|^2\).
The complementary reconstruction mass costs the still smaller sum
\(\sum_{s\gtrsim R}s^{-3}n_s^2\).

Exceptional fast and potential collars are paid before projection. The existing transverse localization gives their remaining tail as
\(C_MR^j e^{-cR}\sum_I\|\zeta_I\|^2\), after increasing \(R\) past the energy-dependent onset.

The remaining inner-source derivatives come from the actual physical extraction cutoff. They are supported on a bounded physical annulus before extraction. Their local charge graphs are bounded by the localized eigenvalue identity. Transport or correction need not preserve their support: its norm is still bounded by the physical input on that annulus. These finitely many terms define \(B_M(R)\sum_I\|\chi_R\zeta_I\|^2\). There is no additional macro-ball error, by (7).

Absorb the small current fraction, use physical reconstruction, and let the bounded-current parameter \(L\) tend to infinity. Only its scalar mass lower bound is used in that limit. This proves (1). No positive position moment is invoked in this derivation.

## Charge-orbit core to physical core

For a normalized same-energy eigenvector \(\zeta\), a gauge-invariant scalar cutoff \(\chi\), and \(c_\alpha=Q_\alpha/\sqrt E\), local IMS and the exact principal Clifford symbol give

$$
\|Q_\alpha(\chi\zeta)\|^2
=E\|\chi\zeta\|^2+\frac12\||\nabla\chi|\zeta\|^2,
\qquad
\|[Q_\alpha,\chi]\zeta\|
=\frac1{\sqrt2}\||\nabla\chi|\zeta\|.
\tag{13}
$$

Consequently, for \(E\ge a\),

$$
\|\chi c_\alpha\zeta\|
\le \|\chi\zeta\|
+\sqrt{2/a}\,\||\nabla\chi|\zeta\|.
\tag{14}
$$

Choose a nested family of seventeen gauge-invariant physical cutoffs
\(\chi_0=\chi_R,\chi_1,\ldots,\chi_{16}\), each between zero and one, with
\(\chi_{j+1}=1\) on \(\operatorname{supp}\chi_j\) and
\(|\nabla\chi_j|\le\ell_0\).
Let \(K_0=1+\sqrt{2/a}\,\ell_0\).
Iterating (14) over a charge word of length \(k\), and summing all words, gives

$$
\sum_{I\subset\{1,\ldots,16\}}
\|\chi_0c_I\psi\|^2
\le (1+K_0^2)^{16}\|\chi_{16}\psi\|^2.
\tag{15}
$$

Since every charge word is unitary on the positive-energy eigenspace, their uncut squared norms sum to \(2^{16}\|\psi\|^2\). Combining (2) and (15) yields the actual physical core bound

$$
\boxed{
\|\chi_{16}\psi\|^2
\ge
\kappa_0\|\psi\|^2,\qquad
\kappa_0=
\frac{2^{16}\kappa_{\mathrm{orb}}}{(1+K_0^2)^{16}}>0.
}
\tag{16}
$$

The lower band endpoint is explicit in \(K_0\). No commutation of position cutoffs with normalized charges is assumed. This is the form of core capture required by the separate heat-semigroup conversion to a complete physical Hermite frame.

For an entirely specified padding rule, choose a scalar radial profile with derivative bound \(b_0\), and give each of the seventeen cutoff transitions width \(h=16b_0\sqrt{2/a}\). Start the first plateau outside the support needed by \(\chi_R\). Then \(\ell_0=b_0/h\), \(K_0=17/16\), and
\[
\kappa_0=
\frac{\gamma}{2(\gamma+B_M(R))}
\left(\frac{512}{545}\right)^{16}.
\]
If the first plateau ends at radius \(R_{\mathrm{core}}\), the final cutoff is supported in the physical ball of radius \(R_{\mathrm{core}}+17h\) and has Lipschitz constant at most \(b_0/h\). These are the radius and cutoff derivative needed by the heat conversion. A larger first cutoff can replace the original \(\chi_R\), since enlarging it preserves the core lower bound.

The new analytic conclusion is a direct degree-four route to (16), with the exact mixed-channel cancellation retained. A numerical certificate still requires evaluating the fixed profile, source, onset and local cutoff budgets in (1).

## First numerical target

One concrete next constant for the actual rank-three band \([1/2,1]\) is the scalar plateau margin \(c_4\). It is independent of the energy band and can be isolated before evaluating the physical source constants. At rank three this is a finite scalar optimization, with no retained-child spectral variable.

Use the explicit normal floor of [convex normal radius floor](convex-normal-radius-floor.md), equations (5)–(8), with logarithmic length \(\ell\), outer width \(0<\delta\le1/8\), and flat-start width \(0<2\eta<\delta e^{-\ell}\). Its fixed switch can be the explicit bump integral in [positive cluster plateau current](positive-cluster-plateau-current.md): \(b(v)=\exp[-1/(v(1-v))]\) on \((0,1)\), zero elsewhere, \(\theta(z)=\int_{-\infty}^{z-1}b/\int_0^1b\), and \(\chi(v)=1-\theta(v+1)\). This specifies the profile \(H_{\ell,\delta,\eta}(t)\) without an unknown function.

In the \(12\mid3\) tube take normalized Jacobi vectors
\(x=(z_1-z_2)/\sqrt2\) and
\(y=(z_1+z_2-2z_3)/\sqrt6\).
Write \(r=|y|\), \(s=|x|\), \(t=s/r\), and \(z=\widehat x\cdot\widehat y\). The three exact pair radii are

$$
\rho_{12}^2=s^2,\qquad
\rho_{13}^2=\frac{3r^2+s^2+2\sqrt3\,rsz}{4},\qquad
\rho_{23}^2=\frac{3r^2+s^2-2\sqrt3\,rsz}{4}.
\tag{17}
$$

Thus the actual coefficient-one tree sum and modified potential in this tube are

$$
w_4=(r^2+s^2)^{-9/4}
\left(\rho_{12}^{-9/2}+\rho_{13}^{-9/2}+\rho_{23}^{-9/2}\right),
\qquad
\Phi_4=\frac{r^4}{4}\bigl(1+2H_{\ell,\delta,\eta}(t)\bigr)^2,
\qquad
q=r\sqrt{1+2H_{\ell,\delta,\eta}(t)}.
\tag{18}
$$

The other two tubes are permutations. Outside them the potential is isotropic. Let \(\mathscr R_{\ell,\delta,\eta}(t,z,u)\) be
\(h_L^{-1}\mathcal R_{w_4h_L^{-1/2}}[\Psi_L(q)]\)
computed with the full eighteen-dimensional derivatives, then evaluated at \(r=1\) and \(u=L/(L+q)\). Differentiation is at fixed \(L\), before substituting \(u\). A sufficient global plateau constant is the explicit number

$$
c_4(\ell,\delta,\eta)
=\min\left\{\frac{45}{4},\
\inf_{\substack{0\le t\le\delta\\-1\le z\le1\\0\le u\le1}}
\mathscr R_{\ell,\delta,\eta}(t,z,u)\right\}.
\tag{19}
$$

The endpoint values are limits of the factored expression. At \(t=0\), factor \(s^{-9/2}\) out of the tree sum before evaluation; the field is exactly independent of \(x\) there, and the two incompatible-tree ratios vanish as \(t^{9/2}\). The normalized current has a continuous finite extension. The \(u=0,1\) limits follow from the finite cutoff-jet recurrence. The exterior isotropic margin is at least \(45/4\), and the actual two-center plateau is \(q=\sqrt{1+2H(0)}\,r\), whose margin is at least the same number. Thus (19) includes every rank-three scalar region.

The subsequent [scalar margin calculation](degree-four-scalar-margin.md) completes this finite task. It chooses \(\ell=64\), \(\delta=10^{-12}\), and \(\eta=10^{-56}e^{-96}\), and proves \(c_4\ge11\) with the full three-tree sum. The exact polynomial enclosure and the [incompatible-tree derivative bound](degree-four-incompatible-tree-bound.md) are separate artifacts. The source, onset and local core budgets in (1) remain unevaluated.

## Physical mass normalization

There is no additional unknown geometry-overlap factor in the degree-zero mass. The actual [cluster cover](fixed-rank-cluster-cover.md) divides its preliminary cutoffs by their squared-sum denominator. Its channel and coercive pieces therefore satisfy a literal squared partition. The compactly cut [fast embedding](fixed-partition-fast-vacuum.md) is normalized, the coordinate and density identifications are unitary, and the common row map in [hybrid source](fixed-rank-hybrid-current-source.md), equation (28), is isometric:

$$
\sum_j\chi_j^2+\chi_{\mathrm{coer}}^2=1,\qquad
J_j^*J_j=1,\qquad
If=(\theta_af)_a,\qquad
I^*I=\sum_a\theta_a^2=1.
\tag{20}
$$

The first identity is on the exterior region; the compact interior piece is already assigned to the core budget. Unlike a positive-degree moment, the degree-four current's mass has no radius-comparison factor. Coercive pieces and fast complements are paid by the existing tail bounds. Comparing the coherent hybrid rows with the exact normalized retained rows uses
\(\|v+w\|^2\ge\frac12\|v\|^2-\|w\|^2\).
The squared difference has the established \(O(R^{-3})\) mass budget, and the remaining exceptional and inner terms have their named tail and core budgets. Thus, writing \(\mathsf F\) for the summed coherent-row mass, \(\mathsf T\) for the physical tail mass on the left of (1), \(\mathsf G=\sum_I\|\zeta_I\|^2\), and \(\mathsf C=\sum_I\|\chi_R\zeta_I\|^2\), reconstruction gives

$$
\mathsf F\ge\frac12\mathsf T
-\epsilon_{\mathrm{rec}}(R)\mathsf G
-B_{\mathrm{rec}}(R)\mathsf C.
\tag{21}
$$

Finite overlap and coordinate derivative constants occur in \(\epsilon_{\mathrm{rec}}\), \(B_{\mathrm{rec}}\), and the admissible onset, rather than in the displayed factor \(1/2\). On completed extensions the retained part is the exact direct-fine row, as in weighted-source equation (25); no unsupported global comparison with the original coarse extraction is used.

The charge-sign decomposition also has no mass loss after summing the complete normalized orbit. For \(c_1=Q_1/\sqrt E\) and \(\Pi_\pm=(1\pm c_1)/2\), multiplication by \(c_1\) permutes the orbit up to signs. For every scalar multiplier \(\chi\), including a physical tail indicator,

$$
\sum_{I,\pm}\|\chi\Pi_\pm\zeta_I\|^2
=\frac12\sum_I
\left(\|\chi\zeta_I\|^2+\|\chi c_1\zeta_I\|^2\right)
=\sum_I\|\chi\zeta_I\|^2.
\tag{22}
$$

This identity does not commute \(\chi\) with a normalized charge. Extra repetitions of orbit members in the source estimates enlarge only their finite budgets.

Finally reserve exactly one half of the positive current for the Young-inequality source absorption. With \(c_4\ge11\), the remaining current controls \((11/2)\mathsf F\). Substituting (21) shows that (1) may use the explicit choice
\(\boxed{\gamma=11/4}\).
Its right-hand budgets become the source budgets plus \(11/2\) times the reconstruction budgets. Increasing the admissible onset and enlarging \(A_M,D_M,B_M\) accommodates these terms in the already stated form of (1).

The value \(\gamma=11/4\) is therefore fixed by the normalized mass identities and the scalar certificate. The numbers \(A_M,D_M,c_M,j,R_{\mathrm{ad}}(M)\), and \(B_M(R)\) still have not been evaluated. Accordingly neither a numerical \(R_*\) nor a numerical physical \(\kappa_0\) is claimed.
