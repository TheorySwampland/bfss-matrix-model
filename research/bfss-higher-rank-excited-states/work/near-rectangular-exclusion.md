# Near-rectangular subthreshold exclusion

Date: 2026-10-12. Status: a new extension of the established ordinary rectangular comparison, pending independent review. This note supplies the changed uniform inputs and applies the existing full geometric and Schur estimates. It includes bounded displacements from a rectangle, both weight lattices, and either prescribed color-conjugation sign. It does not transfer the conclusion to the larger threshold of an arbitrary exact superspin sector.

## Result

Fix $D<\infty$. Let $\lambda$ be any dominant Spin(9) weight with

$$
|\lambda_i-k|\le D\quad(1\le i\le4),
$$

and let $\chi=\pm1$. Write $H^J_{\lambda,\chi}$ for the physical SU(3) Hamiltonian in that joint **ordinary** rotation/conjugation sector and $\tau^J_{\lambda,\chi}$ for its actual essential threshold. For all sufficiently large $k$, uniformly over this family,

$$
\boxed{
\inf\sigma(H^J_{\lambda,\chi})=\tau^J_{\lambda,\chi},
\qquad
\sigma(H^J_{\lambda,\chi})\cap(-\infty,\tau^J_{\lambda,\chi})=\varnothing,
\qquad
\ker(H^J_{\lambda,\chi}-\tau^J_{\lambda,\chi})=\{0\}.
}
\tag{1}
$$

The corresponding unsigned ordinary statement follows by the orthogonal sum over the two signs. In particular, this includes all ordinary constituents of a sufficiently large rectangular exact superspin multiplet. The size of the neighborhood is fixed in the weight lattice; it is not an open neighborhood of limiting anisotropic rays.

## Threshold and occupied internal input

The [bounded-polynomial Gaussian calculation](near-rectangular-threshold.md) gives

$$
\tau:=\tau^J_{\lambda,\chi}
=C_*k^{4/3}+O_D(k^{1/3}),
\qquad C_*=9\,2^{-4/3}.
\tag{2}
$$

The sign-resolved actual essential threshold is identified by the [finite ordinary/superspin decomposition](ordinary-superspin-threshold-relation.md). At these high labels every superspin term in that decomposition is covered by the existing exterior-threshold theorem.

In the scalar $2+1$ oscillator, let $N=N_b+N_f$ be the neutral fast number. Its occupied levels have even $N\ge2$. The ordinary stabilizer branching proof in [occupied-channel-label.md](occupied-channel-label.md) gives

$$
\mu_3\ge(\lambda_3-N-2)_+
\ge(k-D-N-2)_+
\tag{3}
$$

for each internal type on level $N$, including every internal color. Set $a_D=1+(D+2)/2$. For $N\ge2$, (3) implies $\mu_3\ge(k-a_DN)_+$. Combine it with the uniform ungauged internal estimate

$$
H_2^{\rm ung}|_\mu
\ge C_*\left(\mu_3^{4/3}-\frac{40}{3}\mu_3^{1/3}\right),
\qquad H_2^{\rm ung}\ge0.
\tag{4}
$$

For $2\le N\le k/(2a_D)$, put $b=k-a_DN\ge k/2$. The function in (4) is increasing in this range when $k$ is large. If $C_D$ is an upper remainder constant in (2), then

$$
\tau-\inf\sigma(H_2^{\rm ung}|_{N,\lambda})
\le k^{1/3}\left[\frac43 C_*a_DN+C_D+\frac{40}{3}C_*\right].
\tag{5}
$$

Here $k^{4/3}-b^{4/3}\le\frac43a_DNk^{1/3}$. Since $N\ge2$, the constant term in brackets can be absorbed into a constant times $N$. When $N>k/(2a_D)$, use positivity in (4) and the upper bound $\tau\le\widetilde C_D k^{4/3}$. Thus there is a constant $M_D$ such that, on every occupied level,

$$
\boxed{
e^{\rm enl}_{\lambda,N}\ge\tau-M_D k^{1/3}N.
}
\tag{6}
$$

No upper restriction on $N$ or on the internal first row is imposed.

At $N=0$, the scalar fast vacuum is a color scalar, and residual gauge invariance makes the internal coefficient physical. The scalar vacuum and its number operator are covariant under ordinary Spin(9) and the canonical color-conjugation action. The extracted coefficient therefore lies in the exact ordinary slow channel with the same $(\lambda,\chi)$, giving the lossless inequality

$$
q_2[P_0u]\ge\tau\|P_0u\|^2.
\tag{7}
$$

For the sign assertion, the scalar fast Hamiltonian is conjugation covariant, its frequency depends only on the center radius, and its normalized even vacuum has the fixed positive phase described in [superspin-exterior-threshold.md](superspin-exterior-threshold.md#color-conjugation-convention). Thus its spectral number projections preserve the global conjugation action, including the reversal of the center. This is an ordinary symmetry assertion and needs no normalized-charge projection.

As the number projections commute with the internal form, (6)--(7) sum to

$$
\boxed{
q_2[u]\ge\tau\|u\|^2-M_D k^{1/3}\langle u,Nu\rangle.
}
\tag{8}
$$

This is exactly the internal input used in the actual complementary-gap proof, with its former numerical coefficient replaced by a constant depending only on $D$.

## Uniform core and angular margin

The [angular matching theorem](angular-matching-core.md) already includes bounded ordinary-to-orbital fermion shifts. For the present family, every relevant orbital label is within a fixed distance, depending only on $D$, from $(k,k,k,k)$. Its explicit parameter therefore satisfies

$$
\gamma=k^2-O_D(k),
\qquad
T+V_4\ge C_*\gamma^{2/3}+\frac{\gamma}{11|X|^2}.
\tag{9}
$$

The Yukawa norm is at most $B_3|X|$. Equations (2) and (9) give constants $c_D,d_D>0$ such that every vector in the joint sector supported in $|X|\le c_D k^{2/3}$ obeys

$$
q_H[u]-\tau\|u\|^2\ge d_D k^{2/3}\|u\|^2.
\tag{10}
$$

Indeed, choose $c_D$ small so that the positive $k^2/(11|X|^2)$ term dominates $B_3|X|$ throughout that ball; the remaining $O_D(k^{1/3})$ loss is lower order. The sign restriction causes no change to this inequality.

The physical internal SU(2) coordinate has only three spatial color columns. After including its finite fermion module and the relative-center Clifford factor, the ordinary angular channel argument in [high-spin-exterior-barrier.md](high-spin-exterior-barrier.md) gives

$$
\ell\ge\lambda_4-8\ge k-D-8.
$$

Consequently, on a slow-center annulus $r\asymp R$, the retained slow form has

$$
q_s[f]\ge\tau\|f\|^2+b_D k^2R^{-2}\|f\|^2
\tag{11}
$$

for all sufficiently large $k$. Keeping a prescribed sign can remove some angular degrees but cannot weaken this lower bound.

## Actual complementary gap and Schur form

Use the same invariant intrinsic product tubes and slow-center Dirichlet annuli as in [actual-threshold-complement-gap.md](actual-threshold-complement-gap.md). Its proof depends on the angular sector only through (8), the nonnegative internal form, and the size of $\tau$. Every other constant is geometric and fixed at rank three. It therefore gives

$$
QH^J_{\lambda,\chi}Q\ge\tau+cR
\tag{12}
$$

whenever

$$
R\ge K_D k^{1/3},\qquad R^5\ge K_D(\tau+R)^2,
\tag{13}
$$

with a fixed lower bound on $R$ understood. The compactly cut covariant fast projection is exactly conjugation covariant by [covariant-fast-moment.md](covariant-fast-moment.md); choose its scalar cutoff and the spatial partitions invariant under that finite symmetry. They then preserve the joint ordinary/sign form domain. On a pair of conjugate local charts the estimates are summed before selecting the sign, just as noninvariant frame pieces are summed before imposing the angular support.

The [retained charge and diagonal estimates](covariant-channel-diagonal-form.md) and [restricted-input charge-map Schur identity](supersymmetric-schur-identity.md#restricted-input-and-unrestricted-output) have no additional dependence on the large label. One charge is restricted on its input joint sector, with its output left unrestricted. No inverse on a neighboring ordinary sector is introduced. With $h=1+\tau/(cR)$, they give

$$
\mathfrak f_{\lambda,\chi,\tau}[f]
\ge(1-CR^{-3}h)q_s[f]-\tau\|f\|^2-ChR^{-2}\|f\|^2,
\tag{14}
$$

and, for the minimizing complementary vector,

$$
\|g_*(f)\|^2
\le Ch\left(R^{-4}q_s[f]+R^{-3}\|f\|^2\right).
\tag{15}
$$

Set $R_k=k^{3/5}$. Equations (2), (11), and (13)--(15) satisfy the same uniform absorption inequalities as the rectangular proof: the scalar Schur loss is $O_D(R^{-2}+\tau/R^3+\tau^2/R^4)$, and the full-norm recovery has the additional small factor $O_D(\tau^2/R^5)$. For all $R\ge aR_k$, the latter is at most $O_D(k^{-1/3})$ and all losses are absorbed by the slow angular margin. Thus

$$
q_H[u]-\tau\|u\|^2
\ge c_D\min\{R,k^2/R^2\}\|u\|^2
\tag{16}
$$

on every such actual $2+1$ annulus.

## Global conclusion

For the regular three-singleton region, the actual number bound is now

$$
q_H[u]\ge R\left[\frac{k-D-16}{C_\delta}-1\right]\|u\|^2.
$$

It exceeds $\tau$ by order $kR$ for $R\ge aR_k$. The noncommuting-region bound $c_\delta R^4-CR$ is unchanged. The invariant radial and shape partitions of [rectangular-global-gluing.md](rectangular-global-gluing.md#invariant-gluing) can also be chosen conjugation invariant. Their IMS cost is $O(R^{-2})$ on exterior annuli and $O(R_k^{-2})$ at the core transition. Equations (10) and (16) absorb these costs, because $R_k=o(k^{2/3})$ and

$$
\min\{R,k^2/R^2\}/R^{-2}
=\min\{R^3,k^2\}\longrightarrow\infty
$$

uniformly for $R\ge aR_k$.

Closure of the resulting form inequality gives a bounded, everywhere positive invariant weight $w_{k,D}$ such that

$$
q_H[u]-\tau\|u\|^2
\ge\langle u,w_{k,D}u\rangle>0
\qquad(u\ne0)
\tag{17}
$$

in the joint form domain. This proves the absence of subthreshold spectrum and of an eigenvalue at $\tau$. The established essential spectrum contains $\tau$, so (1) follows.

The [exact ordinary/superspin relation](ordinary-superspin-threshold-relation.md) consequently confines any rectangular superspin subthreshold eigenvalue to a possible interval of width $O(k^{1/3})$ between the largest constituent ordinary threshold and its own superspin threshold. The ordinary argument alone does not make this interval empty. The subsequent [exact superspin gluing theorem](superspin-threshold-gluing.md) closes it by a uniform Clifford transfer and a complete eigencharge-orbit estimate; it also excludes an eigenvalue at the exact superspin threshold. Energies above that threshold remain open.
