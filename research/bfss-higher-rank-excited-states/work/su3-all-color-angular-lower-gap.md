# SU(3) all-color angular lower bound

Date: 2026-10-12. Status: new complete direct-form derivation, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. This note closes the all-color internal gap identified in [the SU(4) channel comparison](su4-quantum-internal-lower.md). It uses the actual Hamiltonian and the unrestricted scalar fast oscillator; it does not extend the physical one-charge Schur argument to charged sectors.

## Result

Let $H_3^{\rm ung}=-\tfrac12\Delta+V_4+V_F$ be the SU(3) Schrödinger expression on the full Cartesian space, with its Friedrichs form before imposing the color Gauss constraint. For an ordinary Spin(9) type $\lambda=(n,b,m,r)$, put

$$
E=F(b,m,r),\qquad
\Omega=\frac{(1+b)^{2/3}}{(1+m+r)^{1/3}}.
\tag{1}
$$

There is an absolute $C$ such that

$$
\boxed{
q_3^{\rm ung}[u]\ge(E-C\Omega)\|u\|^2
}
\tag{2}
$$

on the entire ordinary isotype, uniformly in every total color representation. No color-Casimir bound, Gauss law, or row-ratio assumption occurs. In particular, the estimate holds for a vector-valued coefficient coupled to an arbitrary spectator color representation.

There is also a fixed $M$ such that the corresponding bottom satisfies

$$
\boxed{
e_3(\mu;\tau)\ge
F\bigl(\mu_2,(\mu_3-M)_+,(\mu_4-M)_+\bigr)
}
\tag{3}
$$

for every ordinary type $\mu$ and every color type $\tau$. Thus the previously physical-only shifted internal comparison is now uniform in color. This is an additive angular lower theorem, not a statement that any nonsinglet sector has the same exact threshold or binding behavior as a physical sector.

## Nonnegativity and internal input

The sixteen-charge average gives the ungauged quadratic-form identity

$$
q_3^{\rm ung}[u]=\frac1{16}\sum_{\alpha=1}^{16}\|Q_\alpha u\|^2\ge0
\tag{4}
$$

in the normalization where each physical real charge squares to $H$. On the Cartesian core, each individual square contains the usual term linear in the Gauss generator; averaging cancels it because every spatial gamma matrix has zero spinor trace. This is the same algebraic cancellation used for the ungauged SU(2) operator in [the charged internal estimate](charged-su2-semiclassical-lower.md#averaging-the-slow-charge-square), and it is independent of the color-algebra dimension. Form closure gives the nonnegative realization in (4).

For $m$ above a fixed cutoff, the SU(2) classical frequency estimates give

$$
E\asymp b^{2/3}m^{2/3},\qquad
\Omega\asymp b^{2/3}m^{-1/3},\qquad
E/m\le C\Omega,\qquad \Omega\ge c m^{1/3}.
\tag{5}
$$

The [all-color SU(2) lower theorem](full-anisotropic-su2-remainder.md) and [its downward-shift consequence](su4-quantum-internal-lower.md#downward-shift-of-the-internal-label) imply a color-uniform internal occupation estimate on a scalar $2+1$ channel:

$$
\boxed{
q_2[v]\ge E\|v\|^2-C\Omega\langle v,(N+1)v\rangle.
}
\tag{6}
$$

This includes $N=0$, with an additive error rather than an exact physical threshold. Indeed, at scalar fast occupation $N$, the admitted internal ordinary labels obey $\mu_i\ge(\lambda_{i+1}-A(N+1))_+$ for a fixed $A$. The shifted SU(2) bound and monotonicity therefore give a lower comparator $F((b-h)_+,(m-h)_+,(r-h)_+)$, with $h\le A'(N+1)$. If $h\le\varepsilon m$, the frequency derivative bounds give loss at most $Ch\Omega$. If $h>\varepsilon m$, (5) and ungauged nonnegativity give the same result after increasing $C$. This proof has no upper restriction on an admitted internal first row.

On the vacuum component $P_0v$, branching gives $\mu_2\ge m-A$. The [color-uniform SU(2) confinement inequality](charged-su2-semiclassical-lower.md#coercivity-before-the-gauss-restriction) consequently gives

$$
\boxed{
q_2[P_0v]\ge c m\int|B|\,|P_0v|^2
}
\tag{7}
$$

once $m$ exceeds a fixed constant. The internal Hamiltonian commutes with $P_0$, and $q_2\ge0$ on every remaining occupation.

## Retaining the color orbit

Use the intrinsic scalar $2+1$ slice from [positive-energy projection](positive-energy-projection.md), with internal block $B$, center $a$, $r_c=|a|\asymp R$, and fast variable $Y\in a^\perp\otimes\mathfrak n$. On a fixed small tube,

$$
|B|\le\delta R,\qquad |Y|\le\delta R.
$$

For an unrestricted Cartesian wavefunction, retain the color-orbit variable:

$$
f(g,B,a,Y)=U_g^{-1}\Psi\bigl(g(B+c(a)+Y)g^{-1}\bigr).
\tag{8}
$$

Here $U_g$ acts in the fixed fermionic module. Integrate over normalized Haar measure in $g$, with the usual right stabilizer equivariance and the exact positive slice density $j$. There is no restriction on the left total-color representation of $f$.

The decisive identities in [the intrinsic kinetic comparison](intrinsic-tube-kinetic-comparison.md#lower-comparison) are

$$
p_Bf=\xi_{s,B},\qquad
p_af=\xi_{s,a}+C_t^*\xi_t+C_\ell^*\xi_\ell,
\qquad p_Yf=\xi_t,
\qquad |C_t|+|C_\ell|\le C|Y|/R.
\tag{9}
$$

They hold for the unrestricted pullback (8). The separate identity involving the orbit covector is not needed: the whole longitudinal square $|\xi_\ell|^2$ remains positive in the Cauchy completion. In particular, no unbounded color generator is replaced by a bounded fermionic matrix.

After flattening the exact density, the same proof therefore gives, uniformly over color, on $|Y|\le2L$,

$$
T_X[v]\ge T_B[v]+\tfrac12T_a[v]
+\left(1-\frac{CL^2}{R^2}\right)T_f[v]
-CR^{-2}\|v\|^2.
\tag{10}
$$

The center coefficient $1/2$ is fixed here; a coefficient approaching one is unnecessary. The exact coefficient of $T_B$ is retained. All density and frame errors are $O(R^{-2})$ and do not depend on the color Casimir.

The intrinsic color projector is invariant under spatial rotation, so Spin(9) acts on (8) at fixed $g$. After summing the finite transverse-frame partition, the angular and occupation statements (6)–(7) apply to the original isotypic state and can then be integrated in $g$. The individual noninvariant frame-cut pieces are never assigned the original angular label.

## Scalar fast Hamiltonian without neutrality

The direct scalar fast Hamiltonian is

$$
H_f^0=T_f+V_0+F_0=\omega(r_c)N,
\qquad \omega(r_c)\asymp R,
\qquad N=N_b+N_f\ge0.
\tag{11}
$$

It has a unique vacuum $P_0$ on the unrestricted fast Fock space, and $N\ge1-P_0$. The diagonalization in [the supplied fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex) shows this directly: each real two-dimensional root plane has sixteen transverse bosonic coordinates with zero-point energy $8\omega$ and sixteen fermionic modes with minimum energy $-8\omega$; all excitations cost at least $\omega$. Neutrality strengthens the occupation gap to two, but is not required for (11). It is also unnecessary for

$$
T_f+V_0\le CR(N+1).
\tag{12}
$$

We do not identify (11) with one chosen fast charge square outside the neutral space.

## Direct local comparison

The exact symmetric-pair potential decomposition from [the complementary-gap proof](actual-threshold-complement-gap.md#exact-potential-comparison) is valid before any gauge restriction. Its purely internal square satisfies, for $0<\varepsilon<1/2$,

$$
\frac12\sum|[B_i,B_j]+[Y_i,Y_j]|^2
\ge(1-\varepsilon)V_B-C\varepsilon^{-1}|Y|^4.
\tag{13}
$$

Retain the actual $B$ dependence in the other square. The scalar linear term has size comparable to $R|Y|$, and its internal perturbation has size at most $C|B||Y|$. Thus

$$
V_{\rm linear}\ge\left(1-C\frac{|B|}{R}\right)V_0.
\tag{14}
$$

The Yukawa decomposition has

$$
V_F=F_B+F_0+F_{B,f}+F_Y,
\qquad \|F_{B,f}\|+\|F_B\|\le C|B|,
\qquad \|F_Y\|\le C|Y|.
\tag{15}
$$

Take $\varepsilon=1/m$. On $|Y|\le2L$, use $|Y|^4\le CL^2R^{-2}V_0$, combine (10)–(15), and use (12). If $mL^2/R^2$ is small, this yields the actual ungauged form estimate

$$
\begin{aligned}
q_3^{\rm ung}[v]\ge{}&(1-m^{-1})q_2[v]+c_0R\langle N\rangle_v\\
&-C\langle |B|(N+1)\rangle_v
-C\frac{mL^2}{R}\langle N+1\rangle_v
-C(L+R^{-2})\|v\|^2.
\end{aligned}
\tag{16}
$$

The harmless $m^{-1}|B|$ loss from recombining the internal Yukawa term is included in the displayed $|B|(N+1)$ term. Equation (16) is a lower bound for the full unprojected Hamiltonian form. It requires neither an approximate fast kernel nor a Schur complement.

Since $|B|$ commutes with $N$,

$$
\langle |B|(N+1)\rangle_v
\le2\delta R\langle N\rangle_v
+\int|B|\,|P_0v|^2.
$$

Choose the fixed tube width $\delta$ small, and apply (7) to the last term. Because $q_2[P_0v]\le q_2[v]$, equation (16) becomes

$$
q_3^{\rm ung}[v]\ge
(1-C/m)q_2[v]+c_1R\langle N\rangle_v
-C\frac{mL^2}{R}\langle N+1\rangle_v
-C(L+R^{-2})\|v\|^2.
\tag{17}
$$

This is the needed replacement for a nonexistent higher-rank radial confinement inequality: only the internal radius in the scalar vacuum is absorbed by SU(2) confinement.

## Cutoff scale

Choose the fixed core constant $\varepsilon_0>0$ as below. On every exterior center annulus with $R\ge\varepsilon_0 n^{2/3}$, take

$$
L^2=K\left(\frac{E+R}{R^2}+\Omega^{-1}\right),
\tag{18}
$$

where $K$ is a sufficiently large fixed constant. Uniformly in every row ratio,

$$
\frac{mL^2}{R}\le C_{\varepsilon_0,K}\Omega,
\qquad L\le C_{\varepsilon_0,K}\le C_{\varepsilon_0,K}\Omega,
\qquad L^{-2}\le\Omega/K,
\qquad
\frac\Omega R\le C\varepsilon_0^{-1}m^{-1/3}.
\tag{19}
$$

For the first inequality, divide its three terms by $\Omega$ and use (5):

$$
\frac{mE}{R^3\Omega}\le C\frac{m^2}{R^3}\le C\varepsilon_0^{-3},
\qquad
\frac{m}{R^2\Omega}\le C\varepsilon_0^{-2}n^{-2/3},
\qquad
\frac{m}{\Omega^2R}\le C\varepsilon_0^{-1}n^{-1/3}.
$$

After fixing $\varepsilon_0,K$, choose a sufficiently large fixed cutoff $m_0$. Then $mL^2/R^2$ is small, $2L<\delta R$, and $R$ dominates every constant multiple of $\Omega$ required below whenever $m\ge m_0$. This order of constants is noncircular.

Insert (6) into (17), then use $E/m\le C\Omega$ and (19). The coefficient of $\langle N\rangle$ is $c_1R-C\Omega\ge0$. Therefore

$$
q_3^{\rm ung}[v]\ge(E-C\Omega)\|v\|^2
\qquad (|Y|\le2L).
\tag{20}
$$

Use invariant fast cutoffs with derivatives $O(L^{-1})$. On the outer piece, the exact transverse condition and scalar center gap give $V_4\ge cR^2|Y|^2$, while $\|V_F\|\le CR$ throughout the fixed tube. Equation (18), with $K$ sufficiently large, gives

$$
q_3^{\rm ung}[v_{\rm outer}]\ge E\|v_{\rm outer}\|^2.
$$

The fast IMS cost is at most $CL^{-2}\le C\Omega$. Thus (20) holds on the full intrinsic $2+1$ annular tube, with one enlarged absolute constant. The auxiliary occupation projections act after zero extension in the fast variable and commute with the internal form; they need not preserve the fast Dirichlet boundary.

## Global gluing

Use the invariant bounded-overlap radial and shape partition already employed for SU(3), but apply the following direct Hamiltonian bounds on the unrestricted orbit bundle.

The [Gauss-free root-weighted core](su3-root-weighted-core.md) gives

$$
q_3^{\rm ung}[u]\ge(E-C\Omega)\|u\|^2
+\frac{(n-D)_+^2}{11}\int\rho^{-2}|u|^2
-C_F\int\rho|u|^2.
\tag{21}
$$

Fix $\varepsilon_0$ sufficiently small. For large $n$, on $\rho\le C_0\varepsilon_0 n^{2/3}$ the positive centrifugal term absorbs the Yukawa term and the radial transition cost. The fixed constant $C_0$ includes the tube and annular comparability factors. This proves the desired core bound, uniformly in color.

On the regular three-singleton part of a normalized annulus, all pair gaps are bounded below. Retain the color-orbit coordinate exactly as in (8). The two commuting center vectors leave a spatial Spin(7) stabilizer; a fast level of total occupation $N$ has stabilizer highest coordinate at most $N+C_F$. Restriction of an ordinary label $(n,b,m,r)$ to that stabilizer has first coordinate at least $m$. Therefore levels $N<m-C_F$ vanish. The direct scalar oscillator, without a neutrality assumption, has energy at least $cRN$. The normal-coordinate kinetic and quartic comparisons have fixed small relative fast errors after choosing the tube width, while their scalar errors are at most $CR$. Thus this region has lower bound $cmR$ once $m_0$ is large enough. By (5), $E\le Cm\Omega$, and the last inequality in (19) makes this bound exceed $E$. Frame estimates are summed before imposing the stabilizer/occupation restriction, as in the $2+1$ argument.

Away from the commuting tube, compactness of the normalized shape region gives $V_4\ge cR^4$, and $V_F\ge-CR$. This exceeds $E$ at and beyond the joining radius for sufficiently large $n$, because $E\le Cn^{4/3}$ and $R\ge\varepsilon_0n^{2/3}$.

The remaining shape and radial IMS costs are $O(R^{-2})$, which fit inside $C\Omega$. Summing the localized estimates proves (2) for $m\ge m_0$. All constants are independent of the color representation because orbit derivatives were retained in positive squares throughout.

When $0\le m<m_0$, $0\le r\le m$ and the classical frequency bounds give $E\le C_{m_0}\Omega$. Ungauged nonnegativity (4) proves (2) after enlarging its one absolute constant. There is no uncovered small-row or bounded-$n$ regime.

The derivation starts on smooth compactly supported Cartesian vectors, applies only invariant scalar cutoffs and the exact slice change of variables, and extends to the Friedrichs form by closure. No bound on the representation dimension, internal energy cutoff, or prior position moment is required.

## Consequence for SU(4)

Apply the fixed downward-shift argument from [the internal comparison](su4-quantum-internal-lower.md#downward-shift-of-the-internal-label) to (2), now uniformly in color. For $\mu_3>M$, decreasing $\mu_3,\mu_4$ by a fixed $M$ lowers the classical function by at least its $C\Omega$ remainder; for $\mu_3\le M$ the shifted comparator is zero. This proves (3).

Let $N$ be a retained fast occupation in an SU(4) $3+1$ channel. Its ordinary admitted-label condition has the form $\mu_i\ge(\lambda_{i+1}-A(N+1))_+$, including the fixed fermionic shifts. Equation (3), monotonicity, and the explicit derivative bounds for $F(a,b,0)$ imply

$$
\boxed{
e_{3,\lambda,N}^{\rm enl}
\ge F_4(\lambda)-C\Omega_4(\lambda)(N+1),
}
\tag{22}
$$

uniformly over every retained SU(3) color representation and every occupation. For small $N+1$ compared with $\lambda_4$, integrate the derivative bound; for larger $N+1$, use $F_4\le C\lambda_4\Omega_4$ and nonnegativity. Bounded $\lambda_4$ is covered by $F_4\le C\Omega_4$ after fixing the corresponding cutoff.

Consequently, if the sector's actual SU(4) threshold has the independently supplied upper bound $\tau\le F_4+C\Omega_4$, then every occupied level $N\ge1$ satisfies

$$
e_{3,\lambda,N}^{\rm enl}\ge\tau-C\Omega_4N.
\tag{23}
$$

This supplies the previously missing internal inequality for occupied $3+1$ channels. It does not establish the SU(4) complementary compression, retained-channel remainder, exact threshold identification, or global spectral gluing. The physical one-charge Schur estimates still cannot simply be reused on arbitrary color: an ungauged charge contains an additional $R^{-1}$ times color-generator term, and a single nonneutral fast charge need not have the scalar Hamiltonian gap. The direct Hamiltonian proof above avoids those operations.
