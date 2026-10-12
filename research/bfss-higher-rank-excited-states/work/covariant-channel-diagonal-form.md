# Covariant channel diagonal form

Date: 2026-10-12. Status: new commuting-locus cancellation and retained-channel form estimate, using the accepted fast-slice formulas. The deduction has not been independently reviewed. It proves the diagonal part of the Schur target in [high-spin-exterior-barrier.md](high-spin-exterior-barrier.md), allowing a relative $O(R^{-3})$ loss of center kinetic energy. It also bounds the off-diagonal charge block. It does not by itself establish the complementary Hamiltonian resolvent or its full Schur correction.

Subsequent result: the [actual ordinary complementary gap](actual-threshold-complement-gap.md) and [restricted-input charge-map Schur identity](supersymmetric-schur-identity.md#restricted-input-and-unrestricted-output) complete the remaining ingredients of the [global ordinary rectangular exclusion](rectangular-global-gluing.md). This note supplies its retained-side estimates.

## Result

Work in a fixed sufficiently small SU(3) $2+1$ tube, with physical internal coordinate $B$, relative center separation $r\asymp R\ge R_0$, and fast coordinate $Y=R^{-1/2}t$. Let $Jf=\chi_B(Y)f$ be the isometric embedding through the covariant fast section, with the exact positive slice density understood. A compact fast cutoff and renormalization, described below, can be included in $J$.

Let $S_\alpha$ be the exact physical SU(2)-plus-center charges and $q_s=16^{-1}\sum_\alpha\|S_\alpha f\|^2$. Put

$$
\mathcal C(B)^*\mathcal C(B)
=\sum_{i<j}|[B_i,B_j]|^2.
$$

For smooth physical slow coefficients supported in the indicated annulus and tube,

$$
\boxed{
\|J^*Q_\alpha Jf-S_\alpha f\|
\le CR^{-3}\bigl(\|\mathcal C(B)f\|+\|\nabla_{B,y}f\|\bigr)
+CR^{-5/2}\|f\|.
}
\tag{1}
$$

The estimate is uniform in $\alpha$. Its improvement over the earlier diagonal bound comes from replacing $|B|R^{-2}$ by $R^{-3}\mathcal C(B)$.

Suppose the coefficient lies in the original internal reducing sum $\Pi_9$, on which the established coercivity gives $T_B+V_{4,\mathrm{int}}\le33H_2$. Then

$$
\boxed{
q_3[Jf]\ge(1-CR^{-3})q_s[f]-CR^{-2}\|f\|^2.
}
\tag{2}
$$

The constant depends on the fixed tube and the fixed $\Pi_9$ coercivity bound, not on a larger ordinary angular label. In particular no internal spectral-window projection, compact support in an internal eigenbasis, or higher internal moment is required.

For $P=JJ^*$, the off-diagonal charge block satisfies

$$
\boxed{
\|(1-P)Q_\alpha Jf\|^2
\le CR^{-3}\bigl(\|\mathcal C(B)f\|^2+\|\nabla_{B,y}f\|^2\bigr)
+CR^{-2}\|f\|^2.
}
\tag{3}
$$

On $\Pi_9$ this is at most $CR^{-3}q_s[f]+CR^{-2}\|f\|^2$. Equation (3) concerns a charge block, not the Hamiltonian Schur term.

## Leading diagonal coefficient

Use $X=Rx$, $h=R^3$, and $x=b+t/\sqrt h$. The accepted [fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex) gives

$$
Q_\alpha
=R^{-1}\bigl(\sqrt h E_\alpha(b)+D^s_\alpha(h)+\mathcal R_\alpha\bigr)
$$

in the flat slice representation. The intrinsic slice and its exact differential are those of [positive-energy-projection.md](positive-energy-projection.md#intrinsic-su3-slice). All fast moments and the required finite parameter derivatives of the covariant section are available from [covariant-fast-moment.md](covariant-fast-moment.md).

The section is even in fast fermions. Thus the frozen charge, which is fast-fermion odd, has zero diagonal exactly:

$$
J^*E_\alpha J=0.
\tag{4}
$$

For this splitting $[\mathfrak n,\mathfrak n]\subset\mathfrak k_0$. Consequently the source's $\Pi_\perp[w_A,t_r]p_{t_r}$ term vanishes identically. The source's leading quadratic-fast term, its surviving mixed orbit-spin term, and the density term are fast-fermion even. The slow derivative of the section adds its Berry coefficient. On the moving slice there is also a leading linear fast vector field contracted against $p_t$.

Group these order-one dimensionless terms, including their density correction and Berry coefficient, into the finite slow-Clifford endomorphism $\mathcal A_\alpha(b)$. Thus its physical contribution is $R^{-1}\mathcal A_\alpha(b)$. This definition groups the full leading diagonal; its individual summands need not vanish away from scalar blocks.

The key claim is

$$
\mathcal A_\alpha(c+W)=0
\qquad\text{whenever the internal SU(2) tuple }W\text{ commutes}.
\tag{5}
$$

The following sections prove (5), including the moving-slice term.

## Phase and Berry form on the commuting locus

A nonzero commuting internal tuple has the form $W_i=u_i h$, with a fixed internal Cartan color $h$. After a constant internal gauge rotation, the two cross-block real color planes have separation vectors $\lambda_1,\lambda_2$, both close to the outer center vector. Their common fast vacuum is the product of two normalized positive real Gaussians and the two even fermion ground vectors.

The covariant section is defined by projection of the scalar reference, followed by positive normalization. This convention agrees with the parallel product section on the commuting locus. To see the phase explicitly, let $\Omega(n)$ be the accepted Spin(9)-equivariant unit fermion ground vector for one oriented color plane. Its overlap kernel

$$
K(n,m)=\langle\Omega(n),\Omega(m)\rangle
$$

is invariant under simultaneous rotations. A spatial rotation exchanges any two sufficiently close unit vectors $n,m$, and hence $K(n,m)=K(m,n)=\overline{K(n,m)}$. Since $K(n,n)=1$, this overlap is positive for sufficiently close directions. The Gaussian overlap is positive as well. Multiplying the two root-plane overlaps proves positivity of the overlap with the scalar reference. Internal diagonalization does not change it, because that reference is block-gauge invariant; exchanging the two even factors introduces no sign.

The product section has zero Berry form for changes of root separations, by the accepted one-plane Berry calculation. A change of internal diagonalizing frame also has zero Berry expectation. The bosonic Gaussian is real; the fermion expectation of a diagonal color generator vanishes because each root vacuum has zero color charge, and an off-diagonal generator mixes the two root factors and has zero expectation.

This proves Berry vanishing on every tangent direction to the commuting locus. It also gives vanishing in every normal direction. At $W=u\otimes h\ne0$, the internal U(1) stabilizer rotating $h^\perp$ fixes the base point. The Berry one-form of an equivariant section is invariant under that stabilizer. The normal space to the rank-one locus is $u^\perp\otimes h^\perp$, which has no invariant covector. The Berry form must therefore vanish on the normal space. At $W=0$, the corresponding vanishing is already part of the scalar-center construction.

Thus the Berry coefficient vanishes in all slow directions at every commuting tuple, not only along paths that remain commuting.

## Fixed-slice cancellation

Evaluate at a commuting tuple in a spatial frame with fixed first axis $e$. On each root plane $\ell$,

$$
K_e=\lambda_{\ell,e}J_\ell,
\qquad J_\ell^2=-1.
$$

The covariance of its real Gaussian is a symmetric spatial matrix times the color identity. Different root planes have no cross covariance. Contraction with the antisymmetric color bracket therefore gives

$$
\langle[t_i,t_j]\rangle_f=0.
\tag{6}
$$

For a slow color $q$, let $K_q=\operatorname{ad}(q)|_{\mathfrak n}$. The real scalar part of the source's mixed orbit-spin contraction is

$$
-\frac i2\operatorname{Tr}_{\mathfrak n}(K_e^{-1}K_q)
\,\theta_s^q(\gamma^ev_\alpha).
\tag{7}
$$

It is cancelled by the fixed-$e$ derivative of $\log|\det K_e|$ in the density term. The imaginary part also vanishes. If $q$ is diagonal in the chosen internal frame, then on each root plane $K_q=q_\ell J_\ell$, and

$$
\operatorname{Tr}_{\ell}(J_\ell K_qK_e^{-1})
=\frac{q_\ell}{\lambda_{\ell,e}}\operatorname{Tr}_{\ell}J_\ell=0.
\tag{8}
$$

An off-diagonal internal $q$ mixes the two planes; each diagonal-plane trace is then zero. These statements exhaust the slow colors. This is the source's orbit-spin/density cancellation applied root by root, with no assumption that the two root separations coincide.

Every remaining leading fixed-slice term has odd fast fermion degree and zero diagonal. Together with the Berry calculation, this proves (5) for a fixed spectral axis.

## Moving-slice cancellation

The intrinsic choice is $e=c/|c|$. Let $L(c)$ be a local orthonormal frame of $e^\perp$, and write the fast variable as $z=L(c)u$. For a slow coordinate index $a$, put $\omega_a=L^t\partial_aL$; this matrix is skew. The exact orbit-slice differential has rows $(\mathrm{slow},\mathrm{fast\ transverse},\mathrm{fast\ longitudinal})$ and columns $(\delta b,\delta u,w)$:

$$
\begin{pmatrix}
I&0&B_z\\
C_t&I&D\\
C_\ell&0&K_e
\end{pmatrix}.
\tag{9}
$$

Here $B_zw=[w,z]$, $C_t,C_\ell=O(z)$, and $D w=\Pi_{e^\perp}[w,b]$. To first order in the fast displacement, inversion adds to the slow derivative the fast vector field

$$
V_a=-C_{t,a}+DK_e^{-1}C_{\ell,a}.
\tag{10}
$$

The second term matters at a commuting but nonscalar internal tuple: it is not in general an antisymmetric frame rotation. Since $C_{\ell,a}u=-(\partial_ae)\cdot L u$, its restriction to root plane $\ell$ is

$$
V_{a,\ell}(t)
=-\omega_a t
-\frac{\lambda_{\ell,T}}{\lambda_{\ell,e}}
\bigl((\partial_ae)\cdot t\bigr).
\tag{11}
$$

The second expression is applied to both real color components. Therefore

$$
\operatorname{div}_tV_{a,\ell}
=-2\frac{\lambda_{\ell,T}\cdot\partial_ae}{\lambda_{\ell,e}}.
\tag{12}
$$

For any normalized real Gaussian $\phi$, integration by parts gives $\langle\phi,V_a\cdot p_t\phi\rangle=(i/2)\operatorname{div}V_a$. The commuting fast fermion factor is independent of $t$, so the same identity holds in the full vacuum.

The leading density is

$$
j_0(b)=|\det K_e|
=\prod_{\ell=1}^2|\lambda_{\ell,e}|^2.
$$

The part of its derivative caused by moving $e$ is

$$
\bigl[\partial_a\log j_0\bigr]_{\mathrm{frame}}
=2\sum_{\ell=1}^2
\frac{\lambda_{\ell,T}\cdot\partial_ae}{\lambda_{\ell,e}}.
\tag{13}
$$

Equations (12)–(13) show that the moving fast-vector-field expectation cancels the extra $(i/2)\partial_a\log j_0$ density contribution exactly. The derivative at fixed $e$ was already cancelled by (7). This is a half-density cancellation; considering only the skew frame connection would miss the second term of (11).

The additional slow-row gauge-spin term from the inverse differential has odd fast fermion degree and zero diagonal. The exact density differs from $j_0$ by $1+O(z^2)$, and the remaining inverse-differential terms have the smaller classes already established in the intrinsic-slice derivation. They do not contribute to the leading dimensionless coefficient $\mathcal A_\alpha$.

This proves (5) on the intrinsic slice.

## Commutator-sized diagonal

In an orthonormal SU(2) basis identify $W$ with a real $9$-by-$3$ matrix. Then $W$ commutes exactly when $\operatorname{rank}W\le1$, and

$$
\kappa(W)^2:=\sum_{i<j}|[W_i,W_j]|^2
=2\|\Lambda^2W\|_{\mathrm{HS}}^2.
$$

For fixed normalized centers, $\mathcal A_\alpha(c+W)$ is a $C^2$ map into the finite slow-Clifford endomorphisms, with a uniform Hessian bound. This follows from the accepted finite parameter-derivative and oscillator-moment estimates, taking sufficiently many of them before forming the diagonal coefficient.

The elementary rank-one-minors estimate proved in the covariant-line note applies to any such Banach-valued map vanishing on rank-one matrices. Equation (5) therefore gives

$$
\|\mathcal A_\alpha(c+W)\|\le C\kappa(W).
\tag{14}
$$

In physical variables $W=B/R$, so its physical contribution satisfies

$$
\|R^{-1}\mathcal A_\alpha(b)f\|
\le CR^{-3}\|\mathcal C(B)f\|.
\tag{15}
$$

The original longitudinal term $h^{-1/2}\theta_f t p_b$ has zero retained diagonal by fast fermion parity, also when its derivative hits the even section. The additional moving-slice slow-derivative class $h^{-1}t^2p_b$ has physical coefficient $O(R^{-3})$ multiplying a physical slow derivative. Its derivative on the section costs another $R^{-1}$. After fast derivatives are transferred to the section, all other smaller classes have physical size at most $CR^{-5/2}$ in fast-bra norm. These facts and (15) prove (1).

## Charge block and form comparison

The exact retained block is $A_\alpha=J^*Q_\alpha J$. Since $J$ is isometric,

$$
q_3[Jf]
=\frac1{16}\sum_\alpha
\left(\|A_\alpha f\|^2+
\|(1-P)Q_\alpha Jf\|^2\right).
\tag{16}
$$

For the complementary charge output, the frozen term is bounded by $CR^{-3/2}\|\mathcal C(B)f\|$. This uses the known smoothing estimate $\|E_\alpha P_{\mathrm{cov}}\|\le C\kappa(B/R)$ and the physical factor $R^{1/2}$. Differentiating the section, or applying the leading quadratic-fast, orbit-spin, density, and connection terms, costs $CR^{-1}\|f\|$. The longitudinal slow-derivative term has physical size $CR^{-3/2}\|\nabla_{B,y}f\|$; the remaining classes are smaller. These estimates prove (3). All required fast moments concern the known section, not a general complementary vector.

On $\Pi_9$, internal coercivity and the free center kinetic form imply

$$
\|\mathcal C(B)f\|+\|\nabla_{B,y}f\|
\le Cq_s[f]^{1/2}.
$$

Thus (1), in the direct sum of charge spaces, has the bound

$$
\left(\frac1{16}\sum_\alpha
\|(A_\alpha-S_\alpha)f\|^2\right)^{1/2}
\le CR^{-3}q_s[f]^{1/2}+CR^{-5/2}\|f\|.
$$

Expand the retained square in (16), discard the nonnegative complementary square, and use

$$
R^{-5/2}q_s[f]^{1/2}\|f\|
\le\varepsilon R^{-3}q_s[f]
+C_\varepsilon R^{-2}\|f\|^2.
$$

This proves (2), first on the smooth slow core and then by form closure.

## Fast cutoff and domain

The intrinsic coordinate chart is only used inside its fixed tube. To make the embedding an actual physical form-domain map, choose a smooth real even fast cutoff $\beta(Y/r)$, equal to one on a smaller tube and zero in a collar of the outer fast boundary, and replace the section by

$$
\chi_B^{\mathrm{cut}}(Y)
=\frac{\beta(Y/r)\chi_B(Y)}
{\|\beta(Y/r)\chi_B\|_f}.
\tag{17}
$$

The denominator is uniformly bounded away from zero for large $R$. The cutoff preserves gauge covariance, ordinary rotations, and fast fermion parity. Its discarded tail lies at $|t|\gtrsim R^{3/2}$. The available oscillator moments of every prescribed finite order therefore make the change in the section, its required derivatives, and its charge images smaller than any chosen inverse power of $R$, with the corresponding first slow graph norm. Choosing that finite order sufficiently high absorbs these changes into (1)–(3).

For compactly supported smooth slow $f$ in the annular base, (17), the exact density pullback, and gauge reconstruction give a smooth physical vector supported strictly inside the actual tube. There is no fast boundary trace. The upper bounds used for (3), together with the retained bound (1), control its full charge form by the slow form and extend the embedding to the relevant slow form domain. This construction suffices for the retained comparison and its orthogonal charge block; a Hamiltonian Feshbach construction must additionally specify its complementary operator domain.

## Remaining Schur issue

If a self-adjoint charge is written abstractly as

$$
Q_\alpha=\begin{pmatrix}A_\alpha&B_\alpha^*\\
B_\alpha&C_\alpha\end{pmatrix},
$$

then the off-diagonal Hamiltonian block is $B_\alpha A_\alpha+C_\alpha B_\alpha$, not merely $B_\alpha$. Equation (3) alone therefore does not justify the second inequality in the Schur target. Controlling that term requires the actual complementary resolvent and its domains, or an additional cancellation that handles the slow derivative in $B_\alpha A_\alpha$.

This note proves the full retained diagonal estimate (2), with a constant uniform over the higher ordinary internal types, and the quantitative complementary charge estimate (3). The $|B|R^{-2}$ retained obstruction is removed without internal spectral truncation. The subsequent [actual complementary gap](actual-threshold-complement-gap.md) and [global Schur comparison](rectangular-global-gluing.md) supply the separate remaining steps for the ordinary rectangle.
