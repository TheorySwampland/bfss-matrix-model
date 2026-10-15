# Comparable multicenter gap

Date: 2026-10-16. Batch: 045. The unit [ENTRY](../ENTRY.md) was reread fully. This note combines the new [common slice](comparable-common-slice.md) and [finite cluster](comparable-finite-cluster.md) constructions. The orientation-uniform growing mode and logarithmic commutator from batch 044 are inputs; their proofs and certificates are not repeated.

## Result

The injective-tube restriction for an individual comparable orbit can be removed for profiles with strict configuration support and controlled momentum moments. The construction uses the fixed perpendicular orbit as its base and treats the finitely many relative-orientation centers inside one common slice. It applies uniformly when the center approaches an enhanced finite stabilizer arbitrarily rapidly.

Normalize the perpendicular tripod to amplitude one and write it as $b_0$. Any comparable amplitude parameter $t$ in a fixed positive compact interval can be absorbed into the large scale $R$. Let $\mathcal C_c$ be the nonzero tetrahedral spin-three cone, and let

$$
c_R\in\mathcal A\Subset\mathcal C_c,
\qquad
\omega_R=(s=0,b=b_0,c=c_R,a=0),
\tag{1}
$$

where the compact annulus $\mathcal A$ allows every relative color orientation and an amplitude ratio bounded away from zero and infinity.

Put $K_0=\operatorname{Spin}(3)\times\operatorname{Spin}(6)$ and $H_b=\operatorname{Stab}_{K_0}(b_0)$. Enlarge $H_b$ to the extended stabilizer $\widehat H_b$, including the prescribed conjugation and half-return actions compensated to fix $b_0$. Its identity component acts trivially on the spin-three variable; the effective image on that variable is a finite orthogonal group $\Gamma$. The proper-color normalizer contributes the octahedral group, but $\Gamma$ here also includes the inherited finite action. No assertion that its order is exactly 24 is needed. The geometric bundle uses $K_0$ and $H_b$; the extended group supplies additional profile covariance.

Let $N_b$ be the 15-dimensional Euclidean normal space to the perpendicular orbit at $b_0$, including its radial direction. The common slice has the 30 coordinates

$$
W=N_b\oplus\mathbb R^5_s\oplus\mathbb R^7_c\oplus\mathbb R^3_a.
$$

For $L=R^{3/2}$, its exact physical isometry is denoted $\mathcal U_R^b$. A profile $\Psi$ on $W$ obeys the full $\widehat H_b$ covariance and takes values in the complete inherited finite Clifford/source fiber. In uncentered slice coordinates $z=(z_b,z_s,z_c,z_a)$ the physical map is

$$
y_b=k(Rb_0+R^{-1/2}z_b),
\qquad
(y_s,y_c,y_a)=R^{-1/2}k(z_s,z_c,z_a).
\tag{2}
$$

Only the perpendicular variable must remain in the fixed tube of the perpendicular orbit. The other variables range over their entire vector space. Thus (2) has a uniform physical domain, independent of the relative spin-three orientation.

Fix $C_0<\infty$. There are $\varepsilon_0>0$, $R_0$, and $c>0$, independent of the moving center $c_R$, with the following property. Let $\Psi_R$ be a normalized compact smooth covariant profile satisfying

$$
\begin{aligned}
\operatorname{supp}\Psi_R\subset
\bigl\{&|(z_b,z_s,z_a)|\le M_R,\\
&\operatorname{dist}(z_c,L\Gamma c_R)\le M_R\bigr\},
\end{aligned}
\tag{3}
$$

and the pure derivative bounds

$$
S_j(\Psi_R):=
\left(\sum_{\ell=0}^j\ \sum_{i_1,\ldots,i_\ell}
\|D_{i_1}\cdots D_{i_\ell}\Psi_R\|^2\right)^{1/2}
\le C_0M_R^j,
\qquad 1\le j\le4.
\tag{4}
$$

If

$$
1\le M_R\le\varepsilon_0R^{3/4},\qquad R\ge R_0,
\tag{5}
$$

then the actual full quartic operator satisfies

$$
\boxed{\quad
\|(K-\lambda)\mathcal U_R^b\Psi_R\|
\ge\frac{cR}{\log(e+C M_R^2)}
\ge\frac{c'R}{\log R},
\qquad \lambda\in\mathbb R.
\quad}
\tag{6}
$$

All constants may depend on the fixed compact annulus, the inherited representation, and $C_0$. They do not depend on how rapidly $c_R$ approaches a finite-isotropy enhancement. There is no condition involving the reach of the complete orbit through $\omega_R$.

The position scale in (3) is $R^{-1/2}M_R$, and (4) controls the corresponding momentum scale $R^{1/2}M_R$. Hence position and momentum divided by $R$ may both have scale $\varepsilon_0R^{1/4}$. The conditions are expressed in an exact common slice, not in a coordinate chart whose radius collapses with the center.

## Uniform physical coordinate

The fixed perpendicular orbit is compact and embedded. Choose once and for all an injective Euclidean tube of relative radius $\rho_b>0$ about it. Attaching the full $(s,c,a)$ fiber gives

$$
K_0\times_{H_b}
\left(N_b^{\rho_b}\oplus\mathbb R^{15}_{s,c,a}\right)
\longrightarrow
\{b\text{ in the fixed tube}\}\times\mathbb R^{15}_{s,c,a}.
\tag{7}
$$

This map is injective because the perpendicular coordinate already determines the orbit point and its normal displacement, up to precisely $H_b$. Arbitrarily large or nearby spin-three coordinates do not create new identifications. The inherited finite extension acts on these coordinates and imposes the additional $\widehat H_b$ covariance; it is not used as a subgroup of $K_0$ in the geometric quotient.

The orbit differential in the free fiber is triangular against the fiber differential. Thus its Jacobian is the perpendicular tube Jacobian $J_b(z_b/L)$ alone. The 15 orbit coordinates scale by $R$ and the 30 fiber coordinates by $R^{-1/2}$, so their volume factors cancel. Including the exact factor $J_b^{-1/2}$ and the fixed orbit-volume normalization makes $\mathcal U_R^b$ an isometry. These statements and the complete gradient pullback are derived in the [common-slice note](comparable-common-slice.md).

For (3)–(5), $|z_b|/L\le\varepsilon_0R^{-3/4}$, so the fixed perpendicular tube condition holds for all large $R$. It is independent of the reach of the full comparable orbit.

The common-slice support condition is also a uniform geometric tube condition. On the stated compact amplitude family, strict support within a sufficiently small multiple of $R^{-1/2}M_R$ of the complete symmetry orbit through $R\omega_R$ implies (3) with a fixed enlarged constant. Conversely, (3) places the physical support within such a geometric neighborhood. This follows from the uniformly smooth perpendicular projection and the bounded spin-three amplitudes; its finite ambiguity is exactly the set $\Gamma c_R$.

## Finite cluster and exact recentering

Set $\delta=M_R/L$. The [finite-group lemma](comparable-finite-cluster.md) gives constants depending only on $\Gamma$ and, for every sufficiently small $\delta$, a scale

$$
\delta\le\sigma\le C_\Gamma\delta
\tag{8}
$$

with the following properties. The finite set $\Gamma c_R$ splits into disjoint clusters. The cluster containing $c_R$ is $Hc_R$ for a subgroup $H\le\Gamma$, and all clusters are its coset translates. Its diameter is $O_\Gamma(\sigma)$, while distinct clusters have a larger fixed-factor separation.

Average $Hc_R$ and project its average onto the smooth tetrahedral cone. The projection is unique and equivariant in a fixed neighborhood of the compact annulus. Equivalently, apply the compact-link lemma on the fixed-amplitude link through $c_R$; its projection radii are uniform because the allowed amplitudes lie in a positive compact interval. Either choice gives

$$
c_0\in\mathcal C_c,
\qquad hc_0=c_0\quad(h\in H),
\qquad
\max_{h\in H}|c_0-hc_R|\le C_\Gamma\sigma.
\tag{9}
$$

The point $c_0$ stays in a fixed, slightly enlarged compact annulus. The image centers $\Gamma c_0$ have disjoint cluster neighborhoods. Smooth radial cutoffs about them can be chosen equal to one on the full $\delta$-neighborhood of the corresponding original cluster, with their derivative supports outside the union of the supports allowed in (3).

Let $\Psi_H$ be the component cut out around $Hc_R$. Since the actual operator is differential and every derivative of these cutoffs vanishes near $\operatorname{supp}\Psi_R$,

$$
[K_R^b,\chi_H]\Psi_R=0.
\tag{10}
$$

The same statement holds for derivatives used in (4). This is an exact consequence of strict support, not a small-tail estimate.

Translate this component by its new center:

$$
\phi_H(w)=\Psi_H(w_b,w_s,w_c+Lc_0,w_a).
\tag{11}
$$

The preimage of $H$ in $\widehat H_b$ acts linearly on $w$, because it fixes $c_0$. The translated profile therefore has the exact subgroup covariance, including the continuous kernel, the finite fiber action, and the prescribed symmetry character. Its support obeys

$$
|w|\le C_\Gamma M_R.
\tag{12}
$$

By the Leibniz rule, (4), (10), and (12) imply all canonical-word bounds through degree four about this center. After normalizing one component,

$$
M_j(\phi_H/\|\phi_H\|)
\le C_{\Gamma,C_0}M_R^j,
\qquad 1\le j\le4.
\tag{13}
$$

The finite induction is exact. Distinct coset translates have disjoint support, and covariance gives equal component norms and residual norms. The common-slice differential expression commutes with that finite action. Consequently the normalized residual of one component equals the residual of the original normalized profile:

$$
\|(K-\lambda)\mathcal U_R^b\Psi_R\|
=\|(K_{R,c_0}^{\rm com}-\lambda)
\phi_H/\|\phi_H\|\|.
\tag{14}
$$

There is no small projection norm and no destructive-interference estimate to assume. The disjoint components are related by the given unitary covariance.

## Oblique quotient and full remainder

The complete reduced expression at $(b_0,c_0)$ is obtained in the common slice itself. It does not require embedding an injective tube around that full orbit.

Let $O_b=T_{b_0}(K_0b_0)$ and let $C_{c_0}:O_b\to\mathbb R^7_c$ send the perpendicular orbit velocity $\xi b_0$ to $\xi c_0$. The zero-moment cotangent lift from the common slice is

$$
T_{c_0}(p_b,p_s,p_c,p_a)
=(-C_{c_0}^*p_c,p_b,p_s,p_c,p_a),
\tag{15}
$$

where the first entry is the perpendicular orbit momentum. The principal kinetic matrix is $G_{\rm com}=T_{c_0}^*GT_{c_0}$. For a tetrahedral spin-three amplitude $\gamma$ and perpendicular amplitude one, the explicit form is

$$
G_{\rm com}
=\operatorname{diag}\!\left(
\frac12 I_{15},\ I_5,
-\mu I_7+3\gamma^2P_{T_{c_0}(\mathrm{SO}(3)c_0)},
-\frac{3\mu}{2}I_3\right).
\tag{16}
$$

Its possible degeneracy is retained. The common slice is an oblique configuration complement to the complete orbit tangent, uniformly transverse because of its perpendicular component. The canonical linear identification with the Euclidean orthogonal quotient has uniformly bounded inverse on the compact amplitude family. Thus the orientation-uniform growing quadratic block descends to this expression as well.

The exact gradient pullback and the scalar/Clifford expansion give

$$
K_{R,c_0}^{\rm com}
=RQ_{c_0}^{\rm com}+R^{-1/2}E_{3,c_0}
+R^{-2}E_{4,R,c_0}.
\tag{17}
$$

Here $Q_{c_0}^{\rm com}$ includes the complete frozen Clifford matrix. The cubic term is a polynomial of total phase-space degree at most three; the curved remainder is a finite sum of degree-at-most-four words times smooth coefficients at scale $L$. All coefficient and Fourier-moment bounds are uniform in $c_0$. Finite orbital generators and every coordinate remain present. The [common-slice derivation](comparable-common-slice.md) verifies this factorization directly.

The uniform logarithmic multiplier can now be averaged over the actual subgroup fixing $c_0$. Its positive commutator persists, and the full-fiber polynomial/smooth-coefficient estimates give

$$
\begin{aligned}
\|(K_{R,c_0}^{\rm com}-\lambda)\phi\|
\ge
\frac{\bigl[cR-C(&R^{-1/2}M_2(\phi)
+R^{-2}M_3(\phi)\\
&+R^{-7/2}M_4(\phi))\bigr]_+}
{C\log(e+C M_1(\phi)^2)}
\end{aligned}
\tag{18}
$$

for normalized compact subgroup-covariant profiles. Only symmetry on the compact test domain and the symmetric coefficient extension are used; no self-adjoint extension of the quartic expression is selected.

Substitute (13) into (18), choose $\varepsilon_0$ small enough to absorb the fixed cluster constants in the cubic term, and then take $R$ large. Equation (14) proves (6).

## Localization cost

The zero cost in (10) relies on (3). For a general profile, an invariant cutoff near the finite center set can be constructed without differentiating a nearest-center map. For example, multiply a cutoff in $(z_b,z_s,z_a)/M$ by

$$
1-\prod_{g\in\Gamma}
\left[1-\chi_0\!\left(\frac{z_c-Lgc_R}{M}\right)\right],
\tag{19}
$$

where $\chi_0$ is a fixed radial bump, equal to one on the desired smaller ball. Coincident or nearly coincident centers cause no singularity in this finite product. Its derivatives through any fixed order are bounded by $C_\Gamma M^{-j}$, uniformly in $c_R$.

On its transition collar $\mathcal A_R$, the exact common-slice differential expression has the uniform bound

$$
\boxed{\quad
\|[K_R^b,\chi]\Psi\|
\le C_\Gamma\left(
\frac R M\|1_{\mathcal A_R}D_z\Psi\|
+\frac R{M^2}\|1_{\mathcal A_R}\Psi\|
\right).
\quad}
\tag{20}
$$

The matrix potential and full Clifford expression commute with the scalar cutoff. The coefficients in the derivative part are bounded uniformly on the fixed common slice and compact amplitude neighborhood.

If the normalized cutoff profile satisfies (4)–(5), then (6) and (20) give

$$
\begin{aligned}
\frac{cR}{\log R}\|\chi\Psi\|
\le{}&\|(K_R^b-\lambda)\Psi\|\\
&+C_\Gamma\left(
\frac R M\|1_{\mathcal A_R}D_z\Psi\|
+\frac R{M^2}\|1_{\mathcal A_R}\Psi\|
\right).
\end{aligned}
\tag{21}
$$

Thus the new construction removes the finite-sheet injectivity obstruction; it does not remove the cost of uncontrolled momentum tails. Small exterior $L^2$ mass alone still cannot justify applying the supported estimate to an arbitrary global approximate eigenvector.

## Scope

The result is uniform over moving comparable centers with arbitrary relative orientation, including both spectral degeneracies and finite-isotropy enhancements. Strict configuration support and derivative moments through degree four are explicit hypotheses. The 45 original configuration directions are represented by the 15 induced orbit directions and all 30 common-slice coordinates, with the complete Clifford fiber and inherited equivariance.

The previous condition involving an individually shrinking complete-orbit tube radius is no longer required for this class of profiles. The remaining obstruction includes profiles with uncontrolled momentum moments, tails with large localization flux, and regions outside the comparable critical family. The real approximate-point spectrum of the full inherited minimal operator remains unresolved.
