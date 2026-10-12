# Growing-radius eigenstate escape

Date: 2026-10-12. Status: a new consequence for the actual full SU(3) operator, pending independent review. The unit [ENTRY.md](../ENTRY.md) and current [STATUS.md](../STATUS.md) were read in full. This note combines the new [quantitative radius gap](classical-radius-gap.md) with the [explicit rectangular threshold bound](rectangular-threshold-remainder.md). No long-range interaction expansion is assumed.

Subsequent result: the [exact angular matching estimate](angular-matching-core.md) strengthens the rectangular subthreshold exclusion core to $c k^{2/3}$, for ordinary sectors and both superspin conjugation signs. The $k^{8/15}$ derivation below remains valid.

## Result

Let $H=h_3$ be the specified physical SU(3) BFSS Hamiltonian, and put

$$
C_*=F(1,1,1)=9\,2^{-4/3}.
$$

There is a constant $c_*>0$ with the following property. Suppose $\Psi_k$ is a normalized eigenvector of positive energy in the exact superspin sector

$$
\kappa^{(k)}=(k,k,k,k),
$$

with either prescribed canonical color-conjugation sign $\chi_k$. If its energy is below the essential threshold of that exact sector, then, for every fixed $M<\infty$,

$$
\boxed{
\left\|\mathbf1_{\{|X|\le c_*k^{8/15}\}}\Psi_k\right\|
\le C_M k^{-M}
\quad\text{for all sufficiently large }k.
}
\tag{1}
$$

The constant $c_*$ is independent of $k$, $M$, the magnetic component, and the sign. The constant $C_M$ and starting index may depend on $M$. The sign may vary with $k$.

The same statement holds for ordinary types $\lambda^{(k)}=(k,k,k,k)+O(1)$ whenever their eigenvalues satisfy the explicit bound

$$
E_k\le C_*k^{4/3}+C_E k^{1/3}
\tag{2}
$$

for one fixed $C_E$. In particular the ordinary four-row rectangle without a prescribed conjugation sign satisfies this hypothesis for every subthreshold sequence, by the scalar determinant trial.

The exponent $8/15$ is larger than the classical coordinate exponent $1/3$. Equation (1) is therefore a quantitative extension of [fixed-scale eigenstate escape](high-spin-eigenstate-escape.md). It does not prove that these eigenvectors exist or that they are absent. Their possible probability distribution at still larger separations remains uncontrolled.

## Explicit threshold input

The [determinant-Gaussian calculation](rectangular-threshold-remainder.md) proves, for both signs and every integer $k\ge3$,

$$
\tau^W_{(k,k,k,k),\chi}
\le C_*(k+\tfrac72)(k+3)^{1/3}
=C_*k^{4/3}+\frac92C_*k^{1/3}+O(k^{-2/3}).
\tag{3}
$$

Its internal physical trial has exact type $(k+1,k,k,1)$. The exact harmonic multiplicity polynomial is

$$
t^k(1+t+t^2),
$$

so the same internal type supplies both conjugation signs. The trial retains the full fermionic Hamiltonian; its Yukawa expectation vanishes because its constant fermion seed is gauge invariant.

Thus every exact superspin/conjugation subthreshold eigenvalue satisfies (2), with a fixed $C_E$. This is an upper remainder estimate, not a matching two-sided asymptotic expansion of the internal spectrum.

For the ordinary four-row rectangle, the scalar determinant seed yields

$$
\tau_{(k,k,k,k)}
\le C_*(k+\tfrac92)(k+4)^{1/3}
=C_*k^{4/3}+O(k^{1/3}),
$$

which is enough for the ordinary version of (1).

## Quantum core excess

The new classical inequality is

$$
H_{\rm cl}(X,P)
\ge F(\lambda_2,\lambda_3,\lambda_4)
+\frac{\lambda_1^2}{11\sum_i\operatorname{Tr}X_i^2}.
\tag{4}
$$

It holds at every classical configuration, without imposing Gauss law. Its [coherent-state consequence](classical-radius-gap.md) uses $h=k^{-1}$, $X=k^{1/3}Y$, and $H_h=k^{-4/3}H$. There are fixed $\varepsilon>0$ and $k_0$ such that, for an ordinary type with $\nu=\lambda/k$ in a fixed neighborhood of $(1,1,1,1)$ and any normalized vector supported in $|Y|\le R$,

$$
\langle H_h\rangle
\ge F(\nu_2,\nu_3,\nu_4)
+\frac{\nu_1^2}{176R^2},
\qquad
1\le R\le\varepsilon k^{1/5},
\quad k\ge k_0.
\tag{5}
$$

For clarity, the scale in (5) is obtained by choosing the coherent position variance $\delta^2=hR$. The angular variance is then $O(hR)$, and the adverse form errors are bounded by

$$
C_1\sqrt{hR}+C_2hR^3.
$$

The positive inverse-radius term dominates both when $R\le\varepsilon h^{-1/5}$ with sufficiently small fixed $\varepsilon$. No expansion of the Hamiltonian along a separating channel is used in this step.

Fix a bound on the $O(1)$ highest-weight shifts in (2). Local Lipschitz continuity of $F$ near $(1,1,1)$ gives

$$
k^{4/3}F(\lambda_2/k,\lambda_3/k,\lambda_4/k)
\ge C_*k^{4/3}-C_\lambda k^{1/3}.
\tag{6}
$$

Choose, for example, $c_*<\varepsilon/4$ and set

$$
L_k=c_*k^{8/15}.
$$

The ball $|X|\le2L_k$ has scaled radius $R=2c_*k^{1/5}$ and lies in the range of (5). Since $\nu_1\ge1/2$ for large $k$, the positive term in physical units is bounded below by a constant times $k^{14/15}$. Combining (2), (5), and (6), and increasing $k_0$ if necessary, proves the uniform localized form gap

$$
\boxed{
q_H[v]-E_k\|v\|^2
\ge d_*k^{14/15}\|v\|^2
}
\tag{7}
$$

for every ordinary-type vector $v$ supported in $|X|\le2L_k$, with one $d_*>0$ independent of $k$ and of the allowed bounded weight shift. The threshold error of order $k^{1/3}$ is strictly smaller than this gap.

## Iterated localization

Let $\psi_k$ be any eigenvector in one of the ordinary types covered by (7), without imposing normalization yet. For every smooth real radial cutoff $\zeta$ supported in $|X|\le2L_k$, the eigenvalue equation and the physical quadratic form give the exact identity

$$
q_H[\zeta\psi_k]-E_k\|\zeta\psi_k\|^2
=\frac12\int|\nabla\zeta|^2|\psi_k|^2.
\tag{8}
$$

All matrix multiplication terms commute with $\zeta$. Gauge invariance and ordinary rotation type are preserved by this radial multiplier. The identity first holds on local smooth representatives and extends to the physical form domain by the usual cutoff approximation; it requires no separate global kinetic or potential moment.

Fix an integer $m\ge1$. Choose radii

$$
L_k=r_0<r_1<\cdots<r_m=2L_k
$$

spaced by $L_k/m$, and radial cutoffs $\zeta_j$ equal to one for $|X|\le r_j$, supported in $|X|<r_{j+1}$, with

$$
|\nabla\zeta_j|\le C m/L_k.
$$

Equations (7)–(8) imply

$$
\left\|\mathbf1_{\{|X|\le r_j\}}\psi_k\right\|^2
\le C_m\frac{L_k^{-2}}{k^{14/15}}
\left\|\mathbf1_{\{|X|\le r_{j+1}\}}\psi_k\right\|^2
=C_m k^{-2}
\left\|\mathbf1_{\{|X|\le r_{j+1}\}}\psi_k\right\|^2.
\tag{9}
$$

The powers match because $L_k^2\asymp k^{16/15}$. Iterating the $m$ inequalities and bounding the outer norm by $\|\psi_k\|$ gives

$$
\left\|\mathbf1_{\{|X|\le L_k\}}\psi_k\right\|
\le C'_m k^{-m}\|\psi_k\|.
\tag{10}
$$

The same $c_*$ works for every fixed $m$; only the cutoff derivative constants depend on $m$. Taking an integer $m\ge M$ proves the ordinary statement in (1).

## Exact superspin and conjugation

On positive energy, the exact normalized-charge factorization gives

$$
U_{\rm ordinary}=V_{256}\otimes W_{\rm superspin}.
$$

Every ordinary constituent of a superspin eigenvector with $\kappa=(k,k,k,k)$ differs from that rectangle by a bounded highest-weight shift independent of $k$. Its ordinary projections commute with the Hamiltonian and with canonical conjugation, and all nonzero components are eigenvectors with the same energy $E_k$.

Apply (10) to each ordinary component. Its constants are uniform over the bounded shifts. Radial multiplication commutes with the ordinary projections, so squared localized norms sum orthogonally, giving

$$
\left\|\mathbf1_{\{|X|\le L_k\}}\Psi_k\right\|^2
\le (C'_m)^2k^{-2m}\sum_\lambda\|\Psi_{k,\lambda}\|^2
=(C'_m)^2k^{-2m}.
$$

This proves (1) in either sign. The proof does not require the radial cutoff to commute with nonlocal superspin generators; it is applied after passing to the ordinary constituents.

## Consequence and boundary

For every fixed $\eta>0$ and $A<\infty$, (1) also implies

$$
\left\|\mathbf1_{\{|X|\le A k^{8/15-\eta}\}}\Psi_k\right\|
=O(k^{-\infty}),
$$

because those balls eventually lie in $|X|\le c_*k^{8/15}$. At the endpoint exponent, the proof gives the one sufficiently small constant $c_*$, not every fixed prefactor.

For any $p>0$, the same localization implies the unconditional extended-moment lower bound

$$
\int |X|^p|\Psi_k(X)|^2\,dX
\ge c_*^p k^{8p/15}(1-o(1)),
$$

with $+\infty$ allowed. No finite-moment assumption is used.

The estimate concerns genuine eigenvectors. It is stronger than the leading global spectral-bottom equality, but it still allows an eigenvector at a substantially larger separation with a small subthreshold binding energy. The [exact channel orbital relation](channel-orbit-energy.md) shows that minimum-threshold channels have relative degree of order $k$, while the [full exterior comparison](high-spin-exterior-barrier.md) identifies the threshold-relative complement estimate missing from a proof of an exterior barrier. The present result neither supplies that missing comparison nor determines the sign of the subleading interaction.
