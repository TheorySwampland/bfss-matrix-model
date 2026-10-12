# Fixed third-row threshold gluing

Date: 2026-10-12. Status: new complete global SU(3) deduction, pending independent review. The proof combines the root-weighted core, the fully anisotropic internal remainder, and the exact low-orbit energy gap with the previously established actual exterior Schur and finite Clifford-orbit machinery.

## Result

There is a finite constant $K_0$ such that every dominant Spin(9) label

$$
\boxed{\lambda_3\ge K_0}
\tag{1}
$$

has the following property, on either weight lattice and for either prescribed color-conjugation sign. Let $H$ be its ordinary signed restriction or its exact positive-superspin signed restriction, and let $\tau$ be that restriction's own exact essential threshold. Then

$$
\boxed{
\inf\sigma(H)=\tau,\qquad
\sigma(H)\cap(-\infty,\tau)=\varnothing,\qquad
\ker(H-\tau)=\{0\}.
}
\tag{2}
$$

There is no restriction on a ratio or gap between rows. The fourth row may be zero, bounded, or arbitrarily close to any preceding row. Ordinary and exact superspin thresholds need not coincide.

A slightly more precise formulation uses separate constants $m_0,n_0$: it suffices that $\lambda_3\ge m_0$ and $\lambda_1\ge n_0$. Taking $K_0=\max\{m_0,n_0\}$ gives (1). The constants are finite but are not numerically optimized.

This supersedes the compact-cone and intermediate low-third-row nonbinding regions. It leaves point eigenvalues strictly above each sector threshold, labels below the fixed third-row cutoff, and the original all-rank assertion unresolved. No higher-rank positive eigenstate is constructed.

## Quantitative input

Write

$$
n=\lambda_1,\qquad b=\lambda_2,\qquad m=\lambda_3,
\qquad r=\lambda_4,
\qquad E_0=(bm)^{2/3},\qquad \Omega=b^{2/3}m^{-1/3}.
\tag{3}
$$

For $m$ above a fixed cutoff, the following estimates have constants independent of all row ratios and ties.

The [fully anisotropic SU(2) theorem](full-anisotropic-su2-remainder.md) gives

$$
\tau=F(b,m,r)+O(\Omega),\qquad
cE_0\le\tau\le CE_0,
\qquad
\Omega/E_0=1/m.
\tag{4}
$$

For every occupied neutral fast level $N\ge2$, the actual admitted internal form, in every color type, obeys $e_{\lambda,N}^{\rm enl}\ge\tau-C\Omega N$. The vacuum retains the exact ordinary threshold. Thus the actual ordinary coefficient form has

$$
q_2[u]\ge\tau^J_{\lambda,\chi}\|u\|^2
-C\Omega\langle u,Nu\rangle.
\tag{5}
$$

The [root-weighted core](su3-root-weighted-core.md) supplies fixed $\delta,n_c>0$ such that

$$
q_H[u]\ge\tau\|u\|^2+\frac{n^2}{88}\int|X|^{-2}|u|^2,
\qquad n\ge n_c,
\quad\operatorname{supp}u\subset\{|X|\le\delta n^{2/3}\}.
\tag{6}
$$

In (6), $\tau$ may be the exact ordinary threshold or the exact superspin threshold on the latter's finite ordinary constituent support. The proof uses a global quadratic support at a fixed shifted angular weight, the exact variance of every root generator, and pointwise positivity of a real momentum-quadratic matrix. It does not incur the former $\sqrt n\,\Omega$ error or impose a Gram shape condition.

The [uniform low-orbit gap](low-orbit-anisotropic-gap.md) gives a fixed $g>0$ such that every admitted channel of degree $\ell\le n/2$ has internal energy at least $\tau_0+gE_0$, where $\tau_0$ is the minimum exact threshold in the bounded ordinary support under consideration. On the other degrees the center angular form is at least $a_0n^2/R^2$ on $r_{\rm center}\asymp R$. Hence, for a small fixed $a>0$,

$$
B_R=a\min\{E_0,n^2/R^2\},\qquad
\theta_R=B_R/(gE_0)\le1/2,
$$

$$
\boxed{
q_s[f]\ge(1-\theta_R)q_2[f]
+\theta_R\tau_0\|f\|^2+B_R\|f\|^2.
}
\tag{7}
$$

These are full coefficient-form estimates; no internal-energy or angular truncation is applied to an interacting eigenvector.

## Order of constants and joining radius

Fix the invariant tube geometry and shape partition used by the established global gluing. Choose a fixed $\varepsilon>0$ so small that the doubled core radius fits (6), including the annular comparability constants. Set

$$
R_n=\varepsilon n^{2/3}.
\tag{8}
$$

For every exterior annulus $R\ge c_0R_n$, one has

$$
\frac\Omega R\le\frac C{\varepsilon m^{1/3}},\qquad
\frac{(\tau+R)^2}{R^5}
\le C_\varepsilon(n^{-2/3}+n^{-2}),\qquad
\frac\Omega{E_0}=\frac1m.
\tag{9}
$$

The first estimate uses $b\le n$; the second uses $\tau\le Cn^{4/3}$. Choose $m_0$ sufficiently large after $\varepsilon$, so the first and third ratios are below every fixed small constant required by the occupation, singleton, threshold-difference, and angular-restoration estimates. Then choose $n_0$ sufficiently large so the second ratio and the Schur/IMS errors below are small. Bounded fermion and superspin shifts are included by enlarging these constants once.

This order is the reason a fixed third-row cutoff suffices. The argument requires a sufficiently large fixed separation of the frequency and joining scales; it does not require $m\to\infty$ along each label sequence.

## Ordinary exterior comparison

The [actual complementary compression](actual-threshold-complement-gap.md), applied with (5), gives

$$
QHQ\ge\tau+cR
\tag{10}
$$

when $R\ge C\Omega$ and $R^5\ge C(\tau+R)^2$. Both follow from (9) and the chosen constants. The physical compactly cut covariant projection, exact slice density, compatible slow-center Dirichlet annuli, and projection-domain preservation are the same as in that proof. The estimate is for the actual complementary compression.

Put $h_R=1+\tau/(cR)$. The [restricted-input Schur estimate](supersymmetric-schur-identity.md#restricted-input-and-unrestricted-output) is

$$
\mathfrak f_\tau[f]\ge(1-Ch_RR^{-3})q_s[f]
-\tau\|f\|^2-Ch_RR^{-2}\|f\|^2.
\tag{11}
$$

For one ordinary target, (7) gives $q_s\ge(\tau+B_R)\|f\|^2$. Uniformly for all $R\ge c_0R_n$ and $n\ge b\ge m\ge m_0$,

$$
h_RR^{-3}=o(1),\qquad
\frac{h_R\tau R^{-3}+h_RR^{-2}}{B_R}=o(1)
\quad(n\to\infty).
\tag{12}
$$

When $B_R\asymp E_0$, divide directly by $E_0$ and use $h_R\le C(1+E_0/R)$; this gives sums of $R^{-3}$, $E_0R^{-4}$, and $R^{-2}/E_0$, all uniformly vanishing. When $B_R\asymp n^2/R^2$, the ratio is bounded by

$$
\frac C{n^2}\left(1+\frac{E_0}{R}+\frac{E_0^2}{R^2}\right)
\le C_\varepsilon(n^{-2}+n^{-4/3}+n^{-2/3}).
$$

The estimates improve on larger annuli. In particular fixed $b,m$ with growing $n$ are included.

Retaining the same small positive fraction of the slow energy in the exact square completion and using the established complementary-minimizer norm estimate therefore gives

$$
\boxed{
q_H[u]-\tau\|u\|^2
\ge c\omega_n(R)\|u\|^2,
\qquad
\omega_n(R)=\min\{R,E_0,n^2/R^2\}.
}
\tag{13}
$$

## Ordinary global form

The regular three-singleton estimate gives energy at least $c mR$ once $m_0$ exceeds its fixed geometric and fermion cutoff. Since $\tau\le Cm\Omega$, the smallness of $\Omega/R$ in (9) leaves a positive margin above $\tau$. Off the commuting tube, the lower bound $cR^4-CR$ likewise dominates $\tau$ at and beyond (8). On the core, (6) gives an excess at least $c n^2/R_n^2$.

Glue these estimates with the established invariant bounded-overlap IMS partition. The exterior cutoff cost is $O(R^{-2})$, and

$$
\omega_n(R)R^2
=\min\{R^3,E_0R^2,n^2\}\longrightarrow\infty
\tag{14}
$$

uniformly for $R\ge c_0R_n$ and $m\ge m_0$. Indeed $E_0\ge m_0^{4/3}$ and $R_n\to\infty$. The core transition cost is absorbed by (6). The resulting lower comparison above $\tau$ has a strictly positive weight at every finite radius. It excludes subthreshold spectrum and an eigenvector at threshold. The known exact essential threshold then proves the ordinary part of (2).

## Exact superspin

Let $\mathcal B_\kappa$ be the ordinary support of $F_{256}\otimes V_\kappa$, and define

$$
\tau_0=\min_{\lambda\in\mathcal B_\kappa}\tau^J_{\lambda,\chi},\qquad
B=\max_{\lambda\in\mathcal B_\kappa}\tau^J_{\lambda,\chi},\qquad
\Delta=\tau^W_{\kappa,\chi}-\tau_0.
\tag{15}
$$

The exact threshold relation and (4) imply

$$
\tau_0\le B\le\tau^W_{\kappa,\chi},\qquad
0\le\Delta\le C\Omega.
\tag{16}
$$

The ordinary conclusion and complete Clifford decomposition already exclude an exact superspin eigenvalue $E\le B$. A remaining candidate would obey

$$
B<E\le\tau:=\tau^W_{\kappa,\chi},\qquad
E\asymp E_0,\qquad
\delta_E:=\Delta/E\le C/m_0.
\tag{17}
$$

Equation (9), with $m_0$ chosen as above, ensures $\Delta\le cR/2$ on every exterior annulus. Thus (10), on the finite ordinary support, remains a gap of order $R$ above this $E$.

The exact slow-superspin projector $\Pi$ commutes with the internal Hamiltonian. Apply its internal threshold-restoration identity inside (7), before any spatial projection. The localized raw coefficient then satisfies

$$
q_s[f]\ge[\tau+B_R-\theta_R\Delta]\|f\|^2
-(1-\theta_R)\Delta\|(1-\Pi)f\|^2.
\tag{18}
$$

The scalar loss obeys

$$
\theta_R\Delta/B_R=\Delta/(gE_0)\le C/m_0.
\tag{19}
$$

Choose $m_0$ so this costs less than one fixed fraction of the barrier. No small limit of a fixed $m$ is being presumed.

The [finite normalized eigencharge orbit and Clifford average](superspin-threshold-gluing.md) control the averaged leakage in (18) by the squared actual charge defect divided by $E$. For $h_R=1+E/(cR)$, its exact Schur/defect coefficients are

$$
a_R=Ch_RR^{-3},\quad
\beta_R=C\delta_Eh_R^2R^{-6},\quad
c_R^0=Ch_RR^{-2},\quad
c_R^1=C\delta_Eh_R^2R^{-5},\quad
d_R=C\delta_Eh_RR^{-3}.
\tag{20}
$$

Equations (12) and (17) give every required absorption, uniformly for $m\ge m_0$:

$$
a_R+\beta_R+d_R=o(1),\qquad
\frac{(a_R+\beta_R)E+c_R^0+c_R^1}{B_R}=o(1).
\tag{21}
$$

For clarity, $\beta_R=O(\delta_Ea_R^2)$, $d_R=O(\delta_Ea_R)$, and $c_R^1=O(\delta_Ea_Rc_R^0)$. Thus no additional growth factor appears when $m$ remains fixed. The exact square completion retains a positive slow-energy term and controls the complementary minimizing vector. It yields

$$
D_R\ge c\omega_n(R)\,\mathbb E_I\|\eta_R\zeta_I\|^2
-C\delta_EJ_R^{\rm loc}.
\tag{22}
$$

The notation is that of the existing proof: $\zeta_I$ is the finite normalized eigencharge orbit, $D_R$ its averaged localized energy excess, and $J_R^{\rm loc}$ the actual scalar-cutoff commutator density. The nonlocal exact-label projector is used only for the internal threshold; the radius and angular barrier remain on the raw localized coefficient.

Apply the finite-orbit IMS identity to the core, singleton, noncommuting, and $2+1$ pieces. The extra loss in (22) is bounded by $C\delta_E$ times the ordinary IMS density. Equation (14) absorbs it because $\delta_E$ is uniformly bounded. All other margins are those already proved, with (6) compared to the exact superspin threshold. A nonzero eigenvector would then have a strictly positive weighted norm bounded above by zero, a contradiction.

This excludes (17), including $E=\tau$. The known exact essential spectrum is $[\tau,\infty)$, and the ordinary bounds exclude the zero edge of the positive restriction. Every subthreshold spectral point would therefore be a discrete eigenvalue, already excluded. This proves the exact superspin part of (2).

## Consequence and remaining problem

The fixed cutoff (1) covers all sufficiently large third rows, including bounded third rows above the cutoff while the first two rows diverge at arbitrary relative rates. The earlier cone, adaptive-overlap, and strongly separated-first-row results remain valid as independent intermediate arguments; the present theorem removes their ratio restrictions.

It does not bound the whole positive point spectrum at any rank. A positive eigenvalue in a covered sector can still lie strictly above its threshold; unbounded sequences of such embedded eigenvalues would remain compatible with every result here. The task of determining their existence, or obtaining a counterexample rank with bounded positive point spectrum, therefore remains open.
