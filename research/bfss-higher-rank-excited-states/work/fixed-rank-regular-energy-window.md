# Fixed-rank regular energy window

Date: 2026-10-20. Batch: 063. Status: polynomial counting of the actual cluster thresholds, a smooth complete-child speed construction independent of the smallest spectral spacing, and polynomially wide regular energy windows. The quantitative statements concern the scalar speed and spectral geometry. They do not provide a quantitative time-averaging theorem or a polynomial bound for the physical resolvent. The unit [ENTRY](../ENTRY.md) was reread in full. New deductions await independent review.

The inputs are the [polynomial complete point-band bound](fixed-rank-polynomial-energy-bound.md), the actual [complete-child current construction](fixed-rank-complete-child-current.md), and [exact threshold point compression](fixed-rank-threshold-current-reduction.md). The original all-rank positive-point-spectrum assertion remains unresolved.

## Result

Let \(H_n\) be the complete physical rank-\(n\) Hamiltonian. Write
\(\mathcal P_n=\sigma_{\mathrm p}(H_n)\cap(0,\infty)\),
\(\mathcal E_n=\{0\}\cup\mathcal P_n\), and
\(\mathcal E_1=\{0\}\). The geometric cluster threshold set is

$$
\Theta_n=
\bigcup_{\substack{a=(n_1,\ldots,n_k)\\k\ge2,\ \sum_jn_j=n}}
\left(\mathcal E_{n_1}+\cdots+\mathcal E_{n_k}\right),
\qquad
Z_n=\Theta_n\cup\mathcal P_n.
\tag{1}
$$

Zero in \(\mathcal E_n\) is retained as a possible zero-speed root; its inclusion is not a ground-state existence assertion. The complete singleton partition puts zero in every \(\Theta_n\).

At each fixed rank there are finite constants and exponents \(q_n,r_n^{\mathrm{cnt}}\ge0\) such that

$$
\boxed{
\#(\Theta_n\cap[0,M])\le C_n(1+M)^{q_n},
\qquad
\#(Z_n\cap[0,M])\le C_n(1+M)^{r_n^{\mathrm{cnt}}}.
}
\tag{2}
$$

Every sufficiently large dyadic energy band \([M,2M]\) contains a closed interval \(I_M\) satisfying

$$
\boxed{
|I_M|\ge c_n M^{1-q_n},
\qquad
\operatorname{dist}(I_M,\Theta_n)\ge c_nM^{1-q_n}.
}
\tag{3}
$$

The analogous statement with \(Z_n,r_n^{\mathrm{cnt}}\) gives an interval avoiding actual parent point energies as well. These are existence statements about the exact spectral sets, not numerical locations of the intervals.

At rank three there is an explicit, though coarse, choice: for every \(\eta>0\), the threshold exponent can be taken as \(q_3=81/2+\eta\). This follows from the stronger all-order positive SU(2) moments, as detailed below.

There is also a new scalar speed choice for the actual complete-child induction. For a finite working band below a common ceiling \(L\ge1\), and any \(0<\delta\le1\), one can choose smooth profiles \(g_{n,L,\delta}\) and \(h_{n,L,\delta}\) with fixed rank-dependent constants \(\alpha_n>0\), \(R_n\ge1\), such that on that band

$$
\boxed{
\begin{aligned}
g_{n,L,\delta}(e)&\ge
\frac{\alpha_n}{L}
\bigl(\operatorname{dist}(e,\Theta_n)-3R_n\delta\bigr)_+^2,\\
h_{n,L,\delta}(e)&\ge
\frac{\alpha_n}{L}
\bigl(\operatorname{dist}(e,Z_n)-3R_n\delta\bigr)_+^2.
\end{aligned}
}
\tag{4}
$$

The child principal currents dominate the parent \(g_{n,L,\delta}\) exactly, before the independently prescribed small averaging errors. The profiles vanish on neighborhoods of their root sets. Their finitely many required derivatives have polynomial bounds in \(L,\delta^{-1}\), with no dependence on the smallest gap between distinct roots.

The corresponding actual reduced current can be made at least \(g_{n,L,\delta}(H_n)q-\varepsilon q\) on the working band, for any chosen \(\varepsilon>0\). Its bounded correction and its regularity constants need not be polynomial in \(L,\delta^{-1},\varepsilon^{-1}\): the compact averaging time remains uncontrolled.

## Threshold count

Choose exponents \(p_m\) from the polynomial point-band theorem so that

$$
N_m(M):=\dim\mathbf1_{[0,M]}(H_m)\mathcal H_{\mathrm p}(H_m)
\le C_m(1+M)^{p_m},
\qquad p_1=0.
\tag{5}
$$

For example, that theorem permits
\(p_m=3d_mk_m/8\), with \(d_m=9(m^2-1)\) and a finite unevaluated \(k_m\ge4\). Counting distinct energies never exceeds their total multiplicity.

Every summand contributing to a nonnegative sum below \(M\) is itself below \(M\). A fixed proper partition therefore contributes at most

$$
\prod_{j=1}^k
\#(\mathcal E_{n_j}\cap[0,M])
\le C_a(1+M)^{\sum_jp_{n_j}}
\tag{6}
$$

distinct sums. Coincident sums only decrease the count. There are finitely many partitions at fixed rank. Thus one may take

$$
q_n=\max_{a\ {\rm proper}}\sum_jp_{n_j},
\qquad
r_n^{\mathrm{cnt}}=\max\{p_n,q_n\}.
\tag{7}
$$

This proves (2). In particular both sets in (1) are closed and locally finite. No relation between distinct child energies is required.

For rank two one can sharpen the available counting exponent without new eigenfunction estimates. The accepted [SU(2) point-band budget](su2-point-band-energy-budget.md) gives
\(\|\rho^q\psi\|\le C_q(1+E)^{q+1}\|\psi\|\)
for every fixed \(q>0\) and positive eigenvector. At ceiling \(M\), choose a spatial radius
\(R=C_q(1+M)^{1+1/q}\).
Its fixed tail mass is small. The localized kinetic bound is \(C(M+R)\), so the spatial-and-Fourier trace argument in dimension \(27\) gives

$$
N_2(M)\le C_q(1+M)^{(81/2)(1+1/q)}.
\tag{7a}
$$

The finite zero eigenspace changes only the constant. Given any \(\eta>0\), a fixed \(q\ge81/(2\eta)\) therefore gives \(p_2=81/2+\eta\). Since the only nontrivial proper rank-three child is rank two,
\(\Theta_3=\mathcal E_2\),
this is also a valid \(q_3\). The endpoint exponent \(81/2\) is not asserted: the constants of the all-order moment theorem are not uniform as \(q\to\infty\).

The complete-child zero-set identity remains exact:

$$
\bigcup_{a\ {\rm proper}}
\left(Z_{n_1}+\cdots+Z_{n_k}\right)=\Theta_n,
\qquad Z_1=\{0\}.
\tag{8}
$$

Each inherited root in a child can be replaced by its proper refinement. Rank decreases at every replacement, so the process terminates in actual point energies and singleton zeros. This proves (8) without removing any child continuum.

## Smooth distance profile

Fix once and for all a nonnegative \(\kappa\in C_c^\infty((-1,1))\) with integral one, and put \(\kappa_r(t)=r^{-1}\kappa(t/r)\). For a closed nonempty set \(Z\subset[0,\infty)\) containing zero, let

$$
d_Z(e)=\operatorname{dist}(e,Z),
\qquad
\Phi_{Z,r}(e)
=\int\kappa_r(t)\bigl(d_Z(e-t)-2r\bigr)_+^2\,dt.
\tag{9}
$$

The distance is one-Lipschitz. Hence, for every real \(e\),

$$
\boxed{
\bigl(d_Z(e)-3r\bigr)_+^2
\le\Phi_{Z,r}(e)
\le\bigl(d_Z(e)-r\bigr)_+^2
\le d_Z(e)^2.
}
\tag{10}
$$

In particular, \(\Phi_{Z,r}=0\) whenever \(d_Z\le r\). The convolution is smooth despite the corners in the distance function. If \(Z\subset Z'\), then

$$
0\le\Phi_{Z',r}\le\Phi_{Z,r}.
\tag{11}
$$

This monotonicity is useful when actual parent point energies are added to the inherited roots.

Only finitely many roots are needed on any finite energy support. For \(0\le e\le L\), the nearest root can be chosen in \([0,2L]\), because zero is already a root. The convolution merely enlarges this interval by \(O(r)\).

For every fixed derivative order \(j\), on \(|e|\le CL\) and \(0<r\le C'L\),

$$
|\partial_e^j\Phi_{Z,r}(e)|
\le C_{j,C,C'}L^2r^{-j}.
\tag{12}
$$

Indeed \(d_Z(e-t)\le|e-t|\), and one differentiates the smooth convolution kernel. There is no factor involving the cardinality of \(Z\), and no inverse nearest-neighbor spacing.

A common nonnegative smooth energy cutoff, equal to one on the required band and supported in a larger band of size \(O(L)\), can multiply the profiles. It preserves (11), and its finite derivative bounds have the same polynomial form. All lower bounds below are on its plateau.

## Exact child recursion

The complete current construction uses a finite tree of spectral supports. Fix that tree first. Choose \(L\) larger than every energy entering the positivity simplices on that tree. At fixed rank the supports can be chosen to be fixed multiples of the original ceiling, so this replacement of the ceiling changes only rank-dependent constants.

Choose constants recursively, independently of \(L,\delta\). Put \(\alpha_1=1\), \(R_1=0\). For \(n\ge2\), choose

$$
\begin{aligned}
0<\alpha_n
&\le \frac1n\min\{1,\alpha_2,\ldots,\alpha_{n-1}\},\\
R_n
&\ge \max\left\{1,\,
3\max_{a\ {\rm proper}}\sum_{j:n_j\ge2}R_{n_j}\right\}.
\end{aligned}
\tag{13}
$$

The empty minimum is one. Define, on the appropriate plateau,

$$
g_n(e)=\frac{\alpha_n}{L}\Phi_{\Theta_n,R_n\delta}(e),
\qquad
h_n(e)=\frac{\alpha_n}{L}\Phi_{Z_n,R_n\delta}(e).
\tag{14}
$$

The constants \(R_n\) in this construction are profile radii and are unrelated to the counting exponent \(r_n^{\mathrm{cnt}}\).

Consider a proper channel with internal energies \(\lambda_j\ge0\), center kinetic energy \(t\ge0\), and
\(\sum_j\lambda_j+t=e\le L\). Singleton factors have no internal energy. For each nonsingleton child set

$$
d_j=\operatorname{dist}(\lambda_j,Z_{n_j}),
\qquad
a_j=(d_j-3R_{n_j}\delta)_+.
\tag{15}
$$

Its principal complete current is bounded below by

$$
S_a=\sum_{j:n_j\ge2}h_{n_j}(\lambda_j)+2t.
\tag{16}
$$

Let \(m_a\) be the number of nonsingleton children and
\(\alpha_*=\min(\{1\}\cup\{\alpha_{n_j}:n_j\ge2\})\).
By (10), \(t^2\le Lt\), and Cauchy–Schwarz,

$$
\begin{aligned}
S_a
&\ge\frac{\alpha_*}{L}
\left(t^2+\sum_j a_j^2\right)\\
&\ge\frac{\alpha_*}{(m_a+1)L}
\left(t+\sum_j a_j\right)^2.
\end{aligned}
\tag{17}
$$

Choose a nearest root for each child. Their sum belongs to \(\Theta_n\) by (8), and therefore

$$
\operatorname{dist}(e,\Theta_n)
\le t+\sum_jd_j
\le t+\sum_ja_j+
3\delta\sum_jR_{n_j}.
\tag{18}
$$

Since \(m_a+1\le n\), equations (13), (17), (18), and the upper bound in (10) give

$$
\boxed{
S_a\ge
\frac{\alpha_n}{L}
\bigl(\operatorname{dist}(e,\Theta_n)-R_n\delta\bigr)_+^2
\ge g_n(e).
}
\tag{19}
$$

This is an exact scalar inequality. It does not accumulate a fixed \(O(\delta^2)\) error at each rank. A finite expansion of the zero-speed neighborhoods, represented by \(R_n\), replaces that error.

At rank two the sole proper model is \(2t=2e\). Since \(\Theta_2=\{0\}\), \(g_2(e)\le\alpha_2e^2/L\le2e\) on the chosen band. This initializes the recursion.

After constructing the preliminary actual rank-\(n\) current, let \(P_n\) contain every complete point space on its larger averaging support and \(q_n=1-P_n\). Equations (11), (14), and vanishing of \(h_n\) on \(\mathcal P_n\) give

$$
h_n(H_n)\le g_n(H_n)q_n
\tag{20}
$$

on the working band. Thus the same exact point-removal and compact-average step supplies the complete child current for the next rank.

No child spectral projection is substituted for the complete product in (16). The functions are evaluated by full joint spectral calculus, so continuous internal energies, zero modes, inherited atoms, and center spectators all remain.

## Actual current and quantitative scope

The actual geometric extraction, first-form estimates, bounded lift, and localized Hölder regularity in the complete-child proof do not require its old products of root factors. They require smooth scalar lower profiles on the fixed bands, the model inequality, and the point-space inequality. Equations (12), (19), and (20) provide precisely these inputs.

For any prescribed final error \(\varepsilon>0\), distribute smaller errors among the finitely many child currents and average the canonical compact negative part on each continuous complement. The threshold-domain theorem makes the point compression exact. The resulting self-adjoint current has the usual form

$$
A_{n,*}=F_n(H_n)G_nF_n(H_n)+D_{n,*},
\qquad
A_{n,*}P_n=0,
\tag{21}
$$

with \(D_{n,*}\) bounded and with compact Hamiltonian-energy support. On the admitted band,

$$
\boxed{
i[H_n,A_{n,*}]
\ge g_n(H_n)q_n-\varepsilon q_n
\ge h_n(H_n)-\varepsilon.
}
\tag{22}
$$

Its actual localized current has the Hölder/Dini regularity from the same physical construction. The finite-rank compression and compact correction remain eligible for lifting. Spatial weight comparison also remains valid.

For \(d(e,\Theta_n)\ge6R_n\delta\), (4) yields

$$
g_n(e)\ge\frac{\alpha_n}{4L}
\operatorname{dist}(e,\Theta_n)^2.
\tag{23}
$$

All derivatives of the scalar profiles have finite powers of \(L,\delta^{-1}\). In particular no badly conditioned product
\(\prod_{\tau\in\Theta_n}(e-\tau)^2\)
is needed when many roots are close.

The quantitative conclusion stops there. Removing a compact remainder requires a time \(T\) for which its continuous Hamiltonian average has sufficiently small norm. Neither (2) nor point-projection regularity supplies a modulus for that continuous-spectrum convergence. The norm of \(D_{n,*}\), its geometric Hölder constant, and the eventual spatial LAP constant may depend on this uncontrolled time. No polynomial estimate for those objects follows from (23).

## Regular interval

There are at most \(C_nM^{q_n}\) roots of \(\Theta_n\) in \([M,2M]\) for \(M\ge1\). Cutting that interval at those roots produces at most \(C_nM^{q_n}+1\) components with total length \(M\). One component has length at least

$$
\ell_M\ge c_nM^{1-q_n}.
\tag{24}
$$

Take its middle half as \(I_M\). Every root inside \([M,2M]\) is at distance at least \(\ell_M/4\) from \(I_M\). A root outside that band is no closer than the relevant band endpoint, so the same lower bound holds there. This proves (3), after changing \(c_n\).

Choose \(L=C_n'M\), \(\delta\le c_n'\ell_M/R_n\), and
\(\varepsilon\le c_n''\ell_M^2/L\).
The actual reduced current (22) then has on \(I_M\) a strict scalar margin at least

$$
c_n\frac{\ell_M^2}{L}
\ge c_n'M^{1-2q_n}.
\tag{25}
$$

The physical reduced LAP consequently exists on that interval by the accepted local criterion. Equation (25) quantifies its positive current margin, not its resolvent norm. Any actual parent atoms in \(I_M\) are subtracted exactly.

Replacing \(\Theta_n,q_n\) by \(Z_n,r_n^{\mathrm{cnt}}\) in (24) gives intervals avoiding both thresholds and parent point energies. Their unprojected physical LAP exists, again with no claimed polynomial norm constant.

In particular, for every fixed \(\eta>0\), rank three has regular intervals of length and threshold distance at least
\(c_\eta M^{-79/2-\eta}\).
The scalar margin in (25) can be at least \(c_\eta M^{-80-2\eta}\).
These powers are intentionally coarse. They quantify an available interval without a child level-spacing hypothesis; they do not locate a threshold or evaluate a resolvent.

## Small exceptional energy set

The same count gives a measure version. Fix \(\eta>0\). In the dyadic band \(B_j=[2^j,2^{j+1}]\), put

$$
\delta_j=2^{-j(q_n+\eta)},
\qquad
\mathcal B_j=
\{e\in B_j:\operatorname{dist}(e,\Theta_n)<\delta_j\}.
\tag{26}
$$

Only roots in \([2^j-\delta_j,2^{j+1}+\delta_j]\) matter, and (2) bounds their number by \(C_n2^{jq_n}\). Thus

$$
|\mathcal B_j|\le C_{n,\eta}2^{-j\eta},
\qquad
\sum_{j\ge0}|\mathcal B_j|<\infty.
\tag{27}
$$

Outside these threshold tubes, the scalar current can be chosen with polynomially bounded profile derivatives and a polynomially small positive margin, after taking its smoothing radius to be a sufficiently small fixed fraction of \(\delta_j\). A separate actual current may be used on each band; this does not construct one globally bounded correction over all energies.

The complement has asymptotic Lebesgue density one. The analogous finite-measure exceptional set for \(Z_n\) also removes the true parent point energies. These measure statements do not constrain where an unbounded discrete sequence of point energies might lie.

## Consequence

There is now a finite-power spectral search geometry at every fixed rank: polynomially many actual thresholds, polynomially wide regular intervals at arbitrarily high energy, and smooth complete-child speed profiles that do not require resolving the smallest spectral spacing. Dense local clusters of point energies no longer force a product-of-roots loss in the scalar part of the current construction.

A quantitative physical resolvent estimate still requires control of the compact continuous-spectrum correction or another method replacing its time average. The regular intervals contain no evidence of a positive eigenvalue; the parent-free version excludes those energies by its definition. Neither construction establishes boundedness or unboundedness of the positive point spectrum.
