# Fixed-rank eigenvector complement

Date: 2026-10-16. Batch: 048. Status: a threshold-uniform weighted estimate for the actual fast complementary component of a positive eigenvector at every fixed rank. The [ENTRY](../ENTRY.md) was read in full. The proof uses the previously established real mixed form bound and complementary gap, together with the actual localized eigenvalue equation. It proves no new retained-component moment or point-spectrum theorem. The new deduction awaits independent review.

## Fixed channel and domain

Fix $N<\infty$, a proper partition $\mathcal P=(n_1,\ldots,n_k)$, and a separated center-shape cone with strict surrounding margins. Write

$$
b=C+\bigoplus_aB_a,\qquad
r=|C|,\qquad
\min_{a\ne d}|c_a-c_d|\ge\delta r,\qquad
\sum_a|B_a|\le\epsilon r .
\tag{1}
$$

Use the true normal coordinate $Y\in N_b$ with fixed width $|Y|<K$, its scalar-normal trivialization, and the exact orbit, density and Clifford identifications. The fixed widths and margins are chosen so the [multi-child normal form](multi-child-ungauged-normal-form.md) and [real vacuum reduction](fixed-rank-vacuum-reduction.md) hold. The full physical radius $\rho=\langle X\rangle$ is comparable to $r$ on the exterior tube, and the normal-foot geometry gives $|\nabla_Xr|\le C$ there. Every child is retained throughout its relative cone, without an energy, angular, occupation or absolute-position restriction.

Choose once on this entire noncompact channel tube the normalized, compactly cut covariant fast section of [fixed-partition fast vacuum](fixed-partition-fast-vacuum.md). Set

$$
Jf=\chi_bf,\qquad P=JJ^*,\qquad Q=I-P .
\tag{2}
$$

This is one fixed projection throughout the tube, not a separately chosen annular projection. It preserves the complete physical form domain, including connected Gauss constraints and finite equal-block exchange. It acts only in the fast fiber, and hence commutes exactly with every function of the center radius $r$. The section vanishes near the fixed fast boundary.

Let $\tau$ be a real smooth physical cutoff supported inside the padded channel tube, with an inner radial cutoff. Its slow relative-cone and shape derivatives are $O(r^{-1})$. A fixed fast cutoff or a potential gate may also be included, subject to the following established geometry: each derivative term not bounded by $C/r$ is supported where

$$
V_N(X)\ge c r^2,\qquad \rho\asymp r,
\tag{3}
$$

and has at most polynomial growth. The fixed fast derivative collar has (3) by the exterior normal coercivity with sufficiently small relative child width; a gate in $V_N/r^2$ has (3) on its transition by definition. Compact inner derivatives cause only bounded interior errors.

All quantities below are first defined on this fixed channel tube with zero boundary trace and then transported back to the physical configuration space. A component extended by zero is understood in that trace sense. The theorem does not define a single vacuum projection across different cluster partitions.

## Result

Let $H_N\psi=E\psi$ with $0<E\le M$, and take a finite normalized-charge orbit $\{\zeta_I\}_{I\in\mathcal I}$ containing $\psi$. For example use the ordered products of $E^{-1/2}Q_\alpha$ on $\psi$. The physical supercharge algebra gives

$$
H_N\zeta_I=E\zeta_I,\qquad
Q_\alpha\zeta_I=\pm\sqrt E\,\zeta_{I'},\qquad
\|\zeta_I\|=\|\psi\|.
\tag{4}
$$

The index family is fixed and finite; independence of its vectors is unnecessary. For $a\ge0$ put

$$
M_a^2=\sum_{I\in\mathcal I}\|\rho^a\zeta_I\|^2,\qquad
u_I=\tau\zeta_I,\qquad f_I=J^*u_I,\qquad
g_I=Qu_I .
\tag{5}
$$

Assume $M_a<\infty$. After choosing the exterior onset using only $M$ and the fixed channel geometry,

$$
\boxed{\qquad
\sum_I\left(
\|r^{a+3/2}g_I\|^2+
\|r^{a+1}g_I\|_{\mathcal Q_N}^2
\right)
\le C_{a,M,\mathcal P}M_a^2,
\qquad}
\tag{6}
$$

where $\|v\|_{\mathcal Q_N}^2=q_N[v]+\|v\|^2$ is the actual physical Hamiltonian form norm. In the second term the weighted component, reconstructed with the exact coordinate unitary and extended by zero, belongs to that closed form domain.

At $a=0$, $M_0^2=|\mathcal I|\|\psi\|^2$, so the estimate is uniform over all $0<E\le M$ with no positive lower-energy bound. Its constants have no dependence on child angular or spectral labels.

## Real annular input

Take a smooth center partition $\sum_R\beta_R(r)^2=1$ on the exterior support, with bounded overlap, $\beta_R$ supported where $r\asymp R$, and $|\nabla\beta_R|\le C/R$. Use slightly larger annular domains with separate slow and fast Dirichlet boundaries. Since $P$ commutes with $\beta_R$,

$$
u_{I,R}=\beta_Ru_I,\qquad
f_{I,R}=\beta_Rf_I,\qquad
g_{I,R}=\beta_Rg_I=Qu_{I,R}.
\tag{7}
$$

These identities are exact. Projection-domain preservation puts all three vectors in the corresponding actual annular form spaces.

Write $\mathcal V_R$ for the local actual physical form space, $\mathcal V_{Q,R}=Q\mathcal V_R$, and $\mathcal V_{K,R}$ for the complete physical child-plus-center reference form. The previously proved real estimates give

$$
\begin{aligned}
q_N[w]&\ge cR\|w\|^2,
&&w\in\mathcal V_{Q,R},\\
|q_N[w,Jf]|&\le CR^{-1}
\|w\|_{\mathcal V_{Q,R}}\|f\|_{\mathcal V_{K,R}},\\
\|J^*v\|_{\mathcal V_{K,R}}^2
&\le C\bigl(q_N[v]+\|v\|^2\bigr).
\end{aligned}
\tag{8}
$$

Here $\|w\|_{\mathcal V_{Q,R}}^2$ can be taken as $q_N[w]+\|w\|^2$, uniformly equivalent to the positive normal reference graph. The first two lines are the real part of [fixed-rank complement and Schur form](fixed-rank-complement-schur.md) and equation (12) of the vacuum reduction. They hold on the complete narrow cone. No comparison of a nonzero global deformation with a product map is used.

Increase the fixed onset until $E\le M\le cR/2$. The closed compressed form

$$
\ell_{E,R}[w,v]=q_N[w,v]-E\langle w,v\rangle
\quad\text{on }\mathcal V_{Q,R}
\tag{9}
$$

has a positive self-adjoint operator $L_{E,R}=D_R-E$, with
$\ell_{E,R}[w]\asymp\|w\|_{\mathcal V_{Q,R}}^2$ and
$L_{E,R}\ge c'R$. Its inverse and inverse square root are actual form realizations. No domain is assigned to a formal product $QH_NQ$.

## Coercive derivative collar

The existing [transverse eigenfunction localization](transverse-eigenfunction-localization.md) gives, uniformly for $0<E\le M$ and for every orbit member,

$$
\int (1+U)e^{2a_NU}|\zeta_I|^2
\le C_{N,M}\|\zeta_I\|^2,
\qquad
U=\frac{V_N}{\rho}.
\tag{10}
$$

The uniformity follows directly from the source estimate's dependence on its energy upper bound. On (3), $U\ge c'R$. Consequently every polynomially growing cutoff coefficient on such an annular collar gives an error smaller than $C_{L,M}R^{-L}\|\zeta_I\|$ for each prescribed finite $L$. The same holds with $Q_\alpha\zeta_I$ by (4).

This estimate is applied to the physical eigenvector before fast projection. No coercive support is assigned to the output of $P$ or to a complementary inverse. The latter outputs are controlled by their form norms.

## Retained graph summation

The actual eigenvalue localization identity for a real scalar physical cutoff $\eta$ is

$$
q_N[\eta\zeta_I]
=E\|\eta\zeta_I\|^2
+\tfrac12\||\nabla\eta|\zeta_I\|^2 .
\tag{11}
$$

Apply it to $\eta=\beta_R\tau$. The $O(R^{-1})$ derivative terms have bounded-overlap support, while (10) controls the remaining derivative collars with arbitrary polynomial weights. Equation (8) then gives

$$
\sum_{I,R}R^{2a}
\|f_{I,R}\|_{\mathcal V_{K,R}}^2
\le C_{a,M}M_a^2 .
\tag{12}
$$

This estimate retains the full cancelling child graph. It does not require a separate unweighted child kinetic or quartic moment.

Let $n_{I,R}$ be the $L^2$ norm of $\zeta_I$ on a fixed enlargement of the annular cutoff support, and set
$d_{I,R}^2=16^{-1}\sum_\alpha
\|\mathbf1_{\Omega_R^+}Q_\alpha\zeta_I\|^2$.
The enlargements have bounded overlap, so (4) gives

$$
\sum_{I,R}R^{2a}
\left(n_{I,R}^2+d_{I,R}^2\right)
\le C(1+M)M_a^2 .
\tag{13}
$$

Keeping the complete finite charge orbit makes this estimate uniform as $E$ approaches zero.

## Minimizer and actual cutoff source

For a given $f=f_{I,R}$, define $g_{*,I,R}\in\mathcal V_{Q,R}$ by

$$
\ell_{E,R}[w,g_{*,I,R}]
=-q_N[w,Jf_{I,R}],
\qquad w\in\mathcal V_{Q,R}.
\tag{14}
$$

This is the unique complementary form solution. Since $w\perp Jf$, the mixed $-E$ term is exactly zero. Equations (8)–(9) imply

$$
\|g_{*,I,R}\|_{\mathcal V_{Q,R}}
\le CR^{-1}\|f_{I,R}\|_{\mathcal V_{K,R}},
\qquad
\|g_{*,I,R}\|
\le CR^{-3/2}\|f_{I,R}\|_{\mathcal V_{K,R}} .
\tag{15}
$$

The actual $g_{I,R}$ has a cutoff source and is not identified with this minimizer. Use the convention that forms are conjugate-linear in their first entry. With $\eta_R=\beta_R\tau$, the localized eigenvalue equation is

$$
\begin{aligned}
q_N[w,u_{I,R}]-E\langle w,u_{I,R}\rangle
=F_{I,R}(w)
=\frac1{16}\sum_\alpha\Bigl(
&\langle Q_\alpha w,[Q_\alpha,\eta_R]\zeta_I\rangle\\
-&\langle[Q_\alpha,\eta_R]w,Q_\alpha\zeta_I\rangle
\Bigr).
\end{aligned}
\tag{16}
$$

It follows first for compact physical form tests and extends by continuity. The scalar commutators are Clifford multiplication by the physical cutoff gradient. On the ordinary derivative support they are $O(R^{-1})$. The complement gap pays $\|w\|\le CR^{-1/2}\|w\|_{\mathcal V_{Q,R}}$ in the second term. Equation (10) pays the exceptional collars. Thus

$$
|F_{I,R}(w)|
\le C\left(R^{-1}n_{I,R}
+R^{-3/2}d_{I,R}+e_{I,R}\right)
\|w\|_{\mathcal V_{Q,R}},
\tag{17}
$$

where for every prescribed $L$,
$\sum_Ie_{I,R}^2\le C_{L,M}R^{-2L}M_0^2$.

Subtracting (14) from (16) gives the exact inhomogeneous equation for $g_{I,R}-g_{*,I,R}$. Test against $L_{E,R}^{-1/2}v$ and use Riesz representation. There is an actual $b_{I,R}\in Q\mathscr H_R$ with

$$
\begin{aligned}
g_{I,R}-g_{*,I,R}
&=L_{E,R}^{-1/2}b_{I,R},\\
\|b_{I,R}\|
&\le C\left(R^{-1}n_{I,R}
+R^{-3/2}d_{I,R}+e_{I,R}\right).
\end{aligned}
\tag{18}
$$

This is the complementary inverse-square-root source formula. It uses the compactly localized eigenvector and the true weak equation; no homogeneous boundary condition is imposed on the original eigenvector.

Combining (15), (18), and the gap gives

$$
\boxed{\qquad
R^3\|g_{I,R}\|^2+
R^2q_N[g_{I,R}]
\le C\left(
\|f_{I,R}\|_{\mathcal V_{K,R}}^2
+n_{I,R}^2+R^{-1}d_{I,R}^2
+R^2e_{I,R}^2\right).
\qquad}
\tag{19}
$$

The extra mass term in the local graph norm is absorbed by the gap. All constants depend on $M$ rather than a lower bound for $E$.

## Weighted reconstruction

Multiply (19) by $R^{2a}$ and sum. Equations (12)–(13), with $L$ sufficiently large in (17), give

$$
\sum_{I,R}
\left(R^{2a+3}\|g_{I,R}\|^2+
R^{2a+2}q_N[g_{I,R}]\right)
\le C_{a,M}M_a^2 .
\tag{20}
$$

The first term is equivalent to the squared $r^{a+3/2}$ norm because (7) uses one fixed projection and a squared scalar partition.

For the form statement, first multiply $g_I$ by a compact outer cutoff and the bounded-on-support weight $r^{a+1}$. The charge product rule on an annulus costs at most
$C_ar^a|g_I|$ when differentiating this weight; differentiation of the outer cutoff has the same bound on its outer annulus. Consequently its total form norm is bounded by the second sum in (20) plus
$C_a\sum_RR^{2a}\|g_{I,R}\|^2$.
The latter is controlled by the first sum in (20).

The same estimate on successive outer-cutoff differences tends to zero by summability. Thus these compactly supported weighted components are Cauchy in the actual closed physical form norm. Their limit is $r^{a+1}g_I$, proving membership in that domain and the second term of (6). Slow and fast zero traces are preserved because the initial projection and every radial multiplication preserve them. This completes the proof.

## Scope

The estimate is an actual eigenvector theorem at every fixed rank, valid uniformly across all child thresholds and down to zero positive energy at $a=0$. It requires no retained-channel resolvent, no distance from a threshold, and no child spectral projection.

It gains moments only for the fast complement of a fixed localized channel coefficient. It does not gain a moment for $f_I$ or for the whole eigenvector. In particular it does not remove the general retained-block $O(R^{-1/2})$ form error, settle interacting child-neck sources, or prove finite positive point spectrum at higher rank. Those retained-component questions remain separate.

