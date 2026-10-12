# Low-orbit energy barrier

Date: 2026-10-12. Status: new actual channel form deduction, pending independent review. The root [ENTRY.md](../ENTRY.md) was read in full. This note replaces the positive-fourth-row centrifugal premise in the established exterior gluing argument. Its proof uses the previously established exact harmonic branching and actual internal spectral lower bounds; it assumes no unmixed-channel description of a full eigenfunction.

## Result

Fix $0<a<M<\infty$ and consider ordinary SU(3) labels satisfying

$$
ak\le\lambda_3\le\lambda_1\le Mk.
\tag{1}
$$

There is no restriction on an adjacent gap or on the fourth row. Let $\tau^J_{\lambda,\chi}$ be the exact ordinary threshold with prescribed conjugation sign. On a center annulus $c_0R\le |y|\le C_0R$, the actual physical free-channel form satisfies

$$
q_s[f]\ge\left(\tau^J_{\lambda,\chi}+b\frac{k^2}{R^2}\right)\|f\|^2,
\qquad R\ge C k^{1/3},
\tag{2}
$$

for sufficiently large $k$, uniformly on (1). The coefficient $f$ may mix every admitted internal energy, angular degree, and multiplicity. Both weight lattices and either sign are allowed. The angular energy of near-minimal internal channels pays (2); channels of small relative angular degree have a positive internal energy gap of order $k^{4/3}$.

A stronger flexible form of (2) retains almost all internal energy. If $\mathcal B$ is a bounded-weight neighborhood of one target label, $f$ has ordinary support in $\mathcal B$, and

$$
\tau_0=\min_{\lambda\in\mathcal B}\tau^J_{\lambda,\chi},
$$

then, with $B_R=bk^2/R^2$ and $\theta_R=C_1 k^{2/3}/R^2\le1/2$,

$$
\boxed{
q_s[f]\ge(1-\theta_R)q_2[f]
+\theta_R\tau_0\|f\|^2+B_R\|f\|^2.
}
\tag{3}
$$

Radial center kinetic energy can additionally be retained on the right. This is the version needed before the nonlocal exact-superspin projection.

## Uniform gap at small relative degree

The [channel energy rigidity theorem](channel-orbit-energy.md#rigidity-at-the-lowest-coefficient) proves the following sequential assertion. If $\lambda/k\to\Lambda$, $\Lambda_3>0$, and an admitted internal channel has energy

$$
e/k^{4/3}\longrightarrow F(\Lambda_2,\Lambda_3,\Lambda_4),
$$

then $\mu/k\to(\Lambda_2,\Lambda_3,\Lambda_4,0)$ and $\ell/k\to\Lambda_1$. For ordinary coefficients, the extra center Clifford factor changes the exact harmonic bounds by only a bounded weight. Thus the same limiting statement applies to their actual admitted internal and angular support. Prescribing a sign only removes possible channels.

The theorem is uniform on the compact normalized label set in (1). More explicitly, there are $c,g>0$ such that every admitted channel with $\ell<ck$ has

$$
e_2(\mu)\ge F(\lambda_2,\lambda_3,\lambda_4)+2gk^{4/3}.
\tag{4}
$$

To prove this, choose $c<a/2$ and suppose no uniform $g$ exists. A violating sequence with $k\to\infty$ has a convergent scaled target subsequence. Its internal first row is bounded after scaling by the existing color-uniform Casimir confinement estimate; the internal fourth row is bounded without scaling. The sharp internal lower bound and coordinatewise strictness of $F$ force its internal limit to be the dropped target rows. The exact harmonic interval then forces $\ell/k\to\Lambda_1\ge a$, contradicting $\ell<ck$. Sectors above a fixed large energy multiple of $k^{4/3}$ already satisfy (4).

The existing threshold leading asymptotic is uniform on the same compact set: otherwise a contradicting sequence would have a convergent scaled subsequence to which that theorem applies. Therefore (4), after reducing $g$ and increasing the lower bound on $k$, gives

$$
e_2(\mu)\ge\tau_0+gk^{4/3}
\quad\text{when}\quad\ell<ck.
\tag{5}
$$

The bounded neighborhoods used in (3) obey the same statement with uniform constants. On all admitted channels, including $\ell\ge ck$, one has $H_2\ge\tau_0$ exactly by the ordinary threshold definition.

## Form comparison

Internal spectral projections commute with scalar center harmonics and the center radius. On $\ell\ge ck$, the canonical angular kinetic form obeys

$$
T_{\rm ang}=\frac{\ell(\ell+7)}{2|y|^2}
\ge A\frac{k^2}{R^2}
\tag{6}
$$

with $A>0$ depending only on the fixed annulus convention and cone. Any alternate fixed center mass normalization changes only $A$. On $\ell<ck$, equation (5) supplies the internal gap. Choose $0<b<A$, put $B_R=bk^2/R^2$, and define

$$
\theta_R=\frac{B_R}{gk^{4/3}}
=\frac bg\frac{k^{2/3}}{R^2}.
\tag{7}
$$

For $R\ge Ck^{1/3}$ with $C$ fixed large enough, $\theta_R\le1/2$. Equations (5) and (6) give on the entire admitted direct sum

$$
\theta_R(H_2-\tau_0)+T_{\rm ang}\ge B_R.
\tag{8}
$$

Adding $(1-\theta_R)H_2+\theta_R\tau_0$ and the nonnegative radial kinetic form proves (3). Equation (2) follows by $q_2\ge\tau^J_{\lambda,\chi}\|f\|^2$ for a single ordinary target. The use of spectral projectors here proves an inequality for the channel form; it does not partition a full BFSS eigenfunction into invariant interacting channels.

## Exact superspin restoration

Let $\kappa$ satisfy (1), let $\mathcal B$ be the ordinary support of $F_{256}\otimes V_\kappa$, and set

$$
\tau=\tau^W_{\kappa,\chi},\qquad
\Delta=\tau-\tau_0\ge0.
$$

For the covariantly extracted raw coefficient $f$ and its exact slow-superspin projector $\Pi$, the existing threshold-restoration identity is

$$
q_2[f]\ge\tau\|f\|^2-\Delta\|(1-\Pi)f\|^2.
\tag{9}
$$

It uses $[H_2,\Pi]=0$ and the exact ordinary lower threshold on the complementary coefficient. Apply (9) inside (3), rather than first projecting $f$ spatially. This gives

$$
\boxed{
q_s[f]\ge
\left[\tau+B_R-\theta_R\Delta\right]\|f\|^2
-(1-\theta_R)\Delta\|(1-\Pi)f\|^2.
}
\tag{10}
$$

Whenever $\Delta=o(k^{4/3})$ uniformly, $\theta_R\Delta=o(B_R)$ uniformly over every $R\ge Ck^{1/3}$. Thus (10) retains a fixed positive fraction of the angular barrier even when $\kappa_4=0$. Its leakage loss is no larger than the existing $\Delta\|(1-\Pi)f\|^2$ loss. In particular an $O(k^{1/3}\log(2+k))$ threshold difference would give

$$
\theta_R\Delta=O\!\left(\frac{k\log(2+k)}{R^2}\right)
=o\!\left(\frac{k^2}{R^2}\right).
\tag{11}
$$

Only the channel leading asymptotic, already established on (1), is needed for (10) and barrier retention. A quantitative remainder is separately needed for the actual fast complementary gap and for gluing the threshold to the supported core.

## Scope

This argument closes the fourth-row restriction on the retained exterior barrier. The [adaptive Gram core](adaptive-gram-angular-core.md) separately supplies a supported ordinary core through radius $\epsilon k^{7/12}$ on the same cone (1), including every angular wall. Once an exact signed threshold upper and occupation comparison have errors smaller than the exterior fast gap at a joining radius between $k^{8/15}$ and $k^{7/12}$, the established full-operator Schur and Clifford-orbit gluing apply with (2) and (10).

The result does not exclude energies above an exact sector threshold and does not establish any new positive point eigenvalue.
