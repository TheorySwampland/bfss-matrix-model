# Low-third-row separated gluing

Date: 2026-10-12. Status: new actual SU(3) nonbinding deduction, pending independent review. This sharpens the third-row requirement in the earlier separated-first-row theorem. The new ingredients are the physical internal coercivity on the whole sum $\mu_2>2$ and the exact disappearance of the regular singleton vacuum. The existing covariant complementary inverse, Schur cancellation, and finite Clifford-orbit reconstruction are retained.

## Result

There are finite constants $C_{\mathrm{sep}}$ and $n_0$ with the following property. Put

$$
\lambda=(n,b,m,r),\qquad n\ge b\ge m\ge r\ge0,
$$

on either Spin(9) weight lattice. For an ordinary signed restriction assume $m>4$; for an exact positive-superspin signed restriction assume $m>6$. If

$$
\boxed{n\ge n_0,\qquad
n\ge C_{\mathrm{sep}}(1+b)(1+m),}
\tag{1}
$$

then the restriction $H$, with its own exact essential threshold $\tau$, satisfies

$$
\boxed{
\inf\sigma(H)=\tau,\qquad
\sigma(H)\cap(-\infty,\tau)=\varnothing,\qquad
\ker(H-\tau)=\{0\}.}
\tag{2}
$$

Both conjugation signs are covered, and the fourth row is arbitrary. The constants can be enlarged once to cover the bounded ordinary constituent shifts of an exact superspin representation. Ordinary and exact superspin thresholds are not identified.

In particular, every fixed tail $(b,m,r)$ in the stated range is eventually nonbinding as its first row tends to infinity. More generally, (2) holds along every family with the stated third-row cutoff and $n/[(1+b)(1+m)]\to\infty$.

This improves the earlier [separated first-row theorem](separated-first-row-gluing.md), which required a larger unspecified third-row cutoff. It addresses energies at or below the sector threshold. It neither excludes point spectrum above that threshold nor determines the Atlas assertion.

## Physical internal estimate

Let $\Pi_{>2}$ be the physical SU(2) reducing sum of all ordinary types with $\mu_2>2$. The completed [internal valley coercivity theorem](internal-valley-coercivity.md) gives

$$
T_B[u]+\int\rho_B|u|^2
\le C q_2[u],
\qquad u\in\operatorname{Ran}\Pi_{>2},
\tag{3}
$$

with one constant over the whole reducing sum. It also gives a positive spectral gap $g_*>0$ there. These statements are stronger for the present purpose than a separate compactness assertion in each internal angular type.

On an internal ordinary type $\mu$, the bounded fermionic angular shift and the ambient angular Casimir imply

$$
T_B[u]\ge
\frac{(\mu_1-D)_+^2}{2}
\int|B|^{-2}|u|^2.
\tag{4}
$$

Combining (3) and (4), and minimizing $c(\mu_1-D)_+^2/t^2+ct$ over $t>0$, proves

$$
\boxed{
H_2|_\mu\ge c\mu_1^{2/3}-C,
\qquad \mu_2>2,}
\tag{5}
$$

uniformly over every physical internal type. This use of the physical Gauss constraint is legitimate: the scalar-vacuum coefficient is a physical internal singlet. No color-uniform version of (5) is claimed or needed. The occupied complementary form will use the separate ungauged nonnegativity only.

For an ordinary SU(3) type $(n,b,m,r)$, the actual unprojected scalar coefficient obeys

$$
\mu_2\ge m-2,
\qquad \mu_1+\ell\ge n-2,
\tag{6}
$$

where $\ell$ is relative harmonic degree. Thus $m>4$ puts the entire raw coefficient in $\Pi_{>2}$. For a superspin label $\kappa$, every ordinary constituent has $\lambda_3\ge\kappa_3-2$, so $\kappa_3>6$ gives the same statement before any nonlocal superspin projection. Equation (6) follows from the [exact harmonic tensor rule](minimal-channel-orbit.md) and the fixed center Clifford weight bound.

## Uniform threshold envelope

The [fully anisotropic physical SU(2) upper trial](full-anisotropic-su2-remainder.md) and [physical parity seed](superspin-parity-seed.md) give

$$
g_*\le\tau\le A,
\qquad
A=C_A[(1+b)(1+m)]^{2/3}.
\tag{7}
$$

Increase $C_A$ once to cover every bounded ordinary support needed for a superspin label. The lower bound follows because every admitted raw internal type satisfies $\mu_2>2$ in the stated range. The upper construction uses internal rows within fixed distance of the dropped tail and a relative harmonic of the required sign. It requires no large lower-row asymptotic and is valid once the first row is separated as in (1).

Set

$$
G=n^{2/3},\qquad R_n=(AG)^{1/2}.
\tag{8}
$$

The separation constant in (1) makes $A/G$ as small as any prescribed fixed number. Consequently

$$
\frac{R_n}{G}=\sqrt{A/G}\ll1,
\qquad
\frac A{R_n}=\sqrt{A/G}\ll1.
\tag{9}
$$

The small fixed number in (9) is selected after the invariant tube geometry and before $n_0$. No limit with a fixed small third row is treated as a large-third-row limit.

## Core and regular region

The ambient centrifugal estimate and the linear Yukawa bound give

$$
q_3[u]\ge
\left[\frac{(n-D)^2}{8R_n^2}-2C_FR_n\right]\|u\|^2,
\qquad \operatorname{supp}u\subset\{|X|\le2R_n\}.
\tag{10}
$$

Since $R_n^3/n^2=(A/G)^{3/2}$ and $A R_n^2/n^2=(A/G)^2$, choose $C_{\mathrm{sep}}$ so that (10) exceeds $A$ by $c n^2/R_n^2$. Bounded fermionic and ordinary-constituent shifts are absorbed by increasing $n_0$.

The regular three-singleton region needs a sharper observation than the older coarse bosonic occupation bound. Its scalar fast coefficient is a section over two Cartan center vectors with fermion fiber $F_{16}^{\otimes2}$. Every ordinary Spin(9) type in this scalar bundle has third row at most four. This is the same exact representation exclusion used in [internal valley coercivity](internal-valley-coercivity.md#lower-superspin-cutoff) and the [actual SU(3) exterior threshold proof](su3-exterior-threshold.md).

Hence the invariant scalar extraction of every ordinary type with $\lambda_3>4$ vanishes. On a fixed regular annular tube, its quantitative actual fast projection estimate is

$$
\|(1-P_0)u\|
\le C_\delta R^{-1/2}\bigl(q_3[u]^{1/2}+\|u\|\bigr).
\tag{11}
$$

Here $\delta>0$ fixes separation from the pair-collision stratum. Since $P_0u=0$, absorption in (11) gives

$$
\boxed{q_3[u]\ge c_\delta R\|u\|^2}
\tag{12}
$$

for sufficiently large $R$, uniformly in every such angular type. Slow-only local frame partitions preserve the vanishing scalar contraction; no individual noninvariant chart is assigned a full angular type. Their summed localization cost is $O_\delta(R^{-2})$.

This is the second change from the earlier proof: it replaces its requirement that $[(m-16)_+/C_\delta-1]$ be positive. An ordinary cutoff strictly above four suffices. For the superspin statement, every ordinary constituent is above four because the superspin third row is above six.

For $R\ge c_0R_n$, (9) makes the lower bound in (12) exceed $A$ with a fixed margin. Off the commuting tube, $V_4\ge c_\delta R^4$ and $V_F\ge-C_FR$ give a larger margin. The geometry is chosen first, so its fixed constants do not depend on $n,b,m,r$.

## Pair channel and angular trade

When $\ell<n/4$, (6) and (5) give $H_2\ge cG-C$. By taking $A/G$ sufficiently small and then increasing $n_0$, this lies above every threshold in (7) by $gG$ for one fixed $g>0$. For $\ell\ge n/4$, the center angular form on $r_{\mathrm{center}}\asymp R$ is at least $c n^2/R^2$.

Let $\tau_0$ be the minimum exact ordinary threshold on the relevant finite ordinary support. For sufficiently small fixed $\beta>0$, put

$$
B_R=\beta\min\{G,n^2/R^2\},\qquad
\theta_R=B_R/(gG)\le\tfrac12.
\tag{13}
$$

The commuting internal-energy and relative-angular decomposition then gives the full slow-form inequality

$$
q_s[f]\ge
(1-\theta_R)q_2[f]
+\theta_R\tau_0\|f\|^2+B_R\|f\|^2.
\tag{14}
$$

No internal-energy cutoff is applied to a full interacting vector. For a single ordinary target, $q_2\ge\tau\|f\|^2$ gives $q_s\ge(\tau+B_R)\|f\|^2$.

The actual complementary compression satisfies

$$
QHQ\ge cR
\tag{15}
$$

on the compatible slow-center Dirichlet annuli, independently of angular label. This is the zero-reference specialization proved in [separated first-row gluing](separated-first-row-gluing.md#actual-exterior-complement), using $H_2^{\mathrm{ung}}\ge0$ in the actual kinetic/potential comparison. It does not use the physical estimate (5) on occupied color-charged coefficients.

Choose the constant in (9) so that $R\ge c_0R_n$ implies $cR>2A$. Then the actual complement has a gap of order $R$ above every $E\le A$, and the established Schur estimate reads

$$
\mathfrak f_E[f]\ge
(1-CR^{-3})q_s[f]-E\|f\|^2-CR^{-2}\|f\|^2.
\tag{16}
$$

Uniformly for $R\ge c_0R_n$, the error $AR^{-3}+R^{-2}$ is $o(B_R)$ as $n\to\infty$, under the fixed small ratio bound $A/G\le\varepsilon_0$. For $R\le G$, divide by $B_R\asymp G$; for $R\ge G$, divide by $n^2/R^2$. The complementary-minimizer norm estimate therefore gives, for the ordinary restriction,

$$
q_3[u]-\tau\|u\|^2
\ge c\min\{R,G,n^2/R^2\}\,\|u\|^2.
\tag{17}
$$

## Exact superspin restoration

Let $\tau$ be the exact superspin threshold and write

$$
B=\max_{\lambda\subset F_{256}\otimes V_\kappa}
\tau^J_{\lambda,\chi},\qquad
\Delta=\tau-\tau_0.
\tag{18}
$$

The actual threshold relation gives $g_*\le\tau_0\le B\le\tau\le A$. The ordinary result, on each ordinary constituent and the complete Clifford multiplet, excludes a candidate eigenvalue $E\le B$. Any remaining candidate has

$$
B<E\le\tau,\qquad
\delta_E:=\Delta/E\le A/g_*.
\tag{19}
$$

Apply the exact internal superspin projector $\Pi$ only to the internal-threshold term of (14), as in the established [superspin gluing proof](superspin-threshold-gluing.md). This yields

$$
q_s[f]\ge
[\tau+B_R-\theta_R\Delta]\|f\|^2
-(1-\theta_R)\Delta\|(1-\Pi)f\|^2.
\tag{20}
$$

Since $\theta_R\Delta/B_R\le A/(gG)$, choosing (9) small retains a fixed fraction of the barrier. The complete normalized eigencharge orbit and Clifford average control the remaining leakage by the actual squared charge defect divided by $E$. The coefficients in the existing exact square completion are

$$
a_R=CR^{-3},\quad
\beta_R=C\delta_E R^{-6},\quad
c_R^0=CR^{-2},\quad
c_R^1=C\delta_E R^{-5},\quad
d_R=C\delta_E R^{-3}.
\tag{21}
$$

They obey $a_R+\beta_R+d_R=o(1)$ and

$$
\frac{(a_R+\beta_R)E+c_R^0+c_R^1}{B_R}=o(1)
\tag{22}
$$

uniformly on the present region. In the term $\beta_RE$, use the exact identity $\delta_EE=\Delta\le A$. No smallness of $\delta_E$ itself and no equality of ordinary and superspin thresholds are used.

The output is the same full-norm averaged exterior comparison as (17), up to the established extra scalar-cutoff cost $C\delta_E R^{-2}$. The angular barrier remains on the raw localized coefficient; no physical support is assigned after the nonlocal exact-label projection.

## Global conclusion

Use the invariant bounded-overlap IMS partition from the existing SU(3) gluing. Its exterior cost is $C R^{-2}$ in the ordinary case and $C(1+\delta_E)R^{-2}$ for the finite superspin orbit. With

$$
\omega_n(R)=\min\{R,G,n^2/R^2\},
$$

one has

$$
\frac{(1+\delta_E)R^{-2}}{\omega_n(R)}
\le
\frac{C(1+A)}{\min\{R^3,GR^2,n^2\}}
\longrightarrow0
\tag{23}
$$

uniformly for $R\ge c_0R_n$. Indeed $R_n^2=AG$, $A$ is bounded below by a positive constant, and $A\le\varepsilon_0G$. The core margin (10) and regular margins (12) also absorb their localization costs. The resulting comparison has a strictly positive weight at every finite radius, so it excludes ordinary spectrum below $\tau$ and an ordinary threshold eigenvector, and contradicts every remaining superspin candidate in (19).

The established actual essential spectrum starts at each restriction's own $\tau$. Every point below it would be a discrete eigenvalue; these have just been excluded. This proves (2).

## Consequence for a possible binding sequence

Combine (2) with the [fixed third-row nonbinding theorem](fixed-third-row-threshold-gluing.md). In the ordinary range $m>4$, any sequence of subthreshold or threshold eigenstates whose labels have unbounded first row must, after a subsequence, have one fixed third row below the earlier cutoff and one fixed fourth row, and must satisfy

$$
b\longrightarrow\infty,\qquad
1\le n/b\le M
\tag{24}
$$

for some finite $M$. There are only finitely many possible tails on each of the two weight lattices. The analogous statement holds in the exact superspin range $m>6$. This is a reduction of a hypothetical at-or-below-threshold sequence, not an exclusion of above-threshold eigenvalues or of the remaining lowest angular rows.

The compact-ratio fixed-tail regime in (24), including its pair-collision and high-occupation limits, is the part left by this separated-row argument. It is now closed by the separate [integral ordinary theorem](su3-fixed-tail-global-exclusion.md), [half-integral ordinary extension](su3-half-integral-fixed-tail.md), and [exact superspin theorem](su3-fixed-tail-superspin-exclusion.md). Together they give [finite at-or-below-own-threshold angular support and total multiplicity](su3-finite-binding-sector.md) on both lattices in the stated third-row ranges. The separate fixed-tail arguments, including restoration of the superspin's own threshold, are essential to that conclusion.
