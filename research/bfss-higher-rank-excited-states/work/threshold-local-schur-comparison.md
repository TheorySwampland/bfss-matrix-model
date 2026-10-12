# Threshold local Schur comparison

Date: 2026-10-12. Status: new local derivation, not independently reviewed. The result uses the actual fixed-energy complementary gap and charge-block estimates already established in this unit. It improves the earlier one-sided annular Schur bound to a two-sided comparison for tests supported inside a larger annular tube. It does not construct a global exterior Schur operator or an exact distorted polynomial solution.

## Result

Fix $E>0$, one physical charge $Q=Q_\alpha$, and a sufficiently large slow-center scale $R$. Work on an enlarged physical annular product tube $\Omega_R$, with $r\asymp R$, the minimal physical charge $Q_{\min,R}$, and the actual isometric fast embedding $J$. The exact slice density and compact fast cutoff are included in $J$. Write

$$
P_f=JJ^*,\qquad Q_f=1-P_f,\qquad
Q_{\min,R}=\begin{pmatrix}A&U\\B&C\end{pmatrix}.
\tag{1}
$$

The input and output spaces in (1) are the whole physical annular space. In particular the complementary output is the same Hilbert space as the complementary input. No ordinary rotation restriction is imposed on a single charge.

Let $f$ be a smooth retained test for which $Jf$ is supported in a smaller tube separated from every boundary of $\Omega_R$ by a collar of width comparable with $R$. The fast support of $J$ lies inside that smaller tube. Assume the actual retained bounds below, for example on the high internal support $\Pi_{>2}$ of the existing extraction theorem. Put

$$
K=H_2-\Delta_y/2,\qquad m(f)=q_K[f]^{1/2},\qquad n(f)=\|f\|.
\tag{2}
$$

Let $L_0$ be the closed complementary form compression of the actual Hamiltonian, and define the exact energy Schur form by

$$
\mathfrak f_{E,R}[f]
=\inf_{g\in Q_fD(Q_{\min,R})}
\left(\|Q_{\min,R}(Jf+g)\|^2-E\|f\|^2-E\|g\|^2\right).
\tag{3}
$$

For $R\ge R_0(E)$,

$$
\boxed{
\left|\mathfrak f_{E,R}[f]-q_K[f]+E\|f\|^2\right|
\le C_E\left(
R^{-3}m(f)^2+R^{-5/2}m(f)n(f)+R^{-3}n(f)^2
\right).
}
\tag{4}
$$

Consequently,

$$
\boxed{
\left|\mathfrak f_{E,R}[f]-\bigl(q_K[f]-E\|f\|^2\bigr)\right|
\le C_E R^{-5/2}\bigl(q_K[f]+\|f\|^2\bigr).
}
\tag{5}
$$

The constants are uniform on compact fixed energy intervals after choosing the inner radius using their upper endpoint. The same result extends by the corresponding retained graph norm to tests supported in the fixed smaller tube. Polarization gives the associated sesquilinear estimate.

The interior support condition is substantive. For a minimal first-order charge, its adjoint can have boundary-supported null vectors. The proof below shows that their overlap with the actual interior source $Bf$ is smaller than any prescribed inverse power of $R$. An arbitrary rectangular block model does not have this property.

## Actual input

The [fixed-energy complementary gap](threshold-complement-reconstruction.md#fixed-energy-complementary-gap) holds on the whole physical annular input space:

$$
\|Q_{\min,R}g\|^2\ge cR\|g\|^2,
\qquad P_fg=0.
\tag{6}
$$

The domain preservation and compact support of the actual projection are those used in that theorem. The raw complementary estimate and the [retained diagonal estimate](covariant-channel-diagonal-form.md), including its extension to $\Pi_{>2}$, give

$$
\begin{aligned}
\|Ug\|^2
&\le C R^{-3}\|Q_{\min,R}g\|^2+C R^{-2}\|g\|^2,\\
\|(A-S)f\|
&\le C R^{-3}m(f)+C R^{-5/2}n(f),\\
\|Bf\|
&\le C R^{-3/2}m(f)+C R^{-1}n(f),
\qquad S^2=K.
\end{aligned}
\tag{7}
$$

The harmless extra $R^{-3}n(f)$ from the lowered internal cutoff is absorbed in the displayed terms. The constants in (6)--(7) depend on the fixed tube and its chosen finite section orders. No test-dependent oscillator estimate is used.

## Complementary charge domain

Let

$$
\mathcal Y_R=Q_f\mathscr H(\Omega_R),\qquad
\mathcal D_R=Q_fD(Q_{\min,R}),\qquad
Cg=Q_fQ_{\min,R}g\quad(g\in\mathcal D_R).
\tag{8}
$$

For such $g$,

$$
\|Q_{\min,R}g\|^2=\|Ug\|^2+\|Cg\|^2.
\tag{9}
$$

The first line of (7), after increasing the fixed inner radius, implies

$$
\|Q_{\min,R}g\|^2
\le 2\|Cg\|^2+C R^{-2}\|g\|^2.
\tag{10}
$$

Thus the $C$-graph norm and the physical charge graph norm are equivalent on $\mathcal D_R$. Since $Q_f$ preserves the minimal charge domain, that domain intersected with $\mathcal Y_R$ is closed in the charge graph norm. Therefore $C$ is densely defined, closed, and symmetric on $\mathcal Y_R$. Combining (6), (7), and (9) also gives

$$
\boxed{\|Cg\|^2\ge c_1R\|g\|^2.}
\tag{11}
$$

This is a gap for the minimal complementary charge graph. It does not assert that $C$ is self-adjoint or onto. In particular, $\ker C^*$ need not vanish.

The complementary Hamiltonian form is, on the same domain,

$$
L_0=C^*C+U^*U
\quad\text{as a form sum}.
\tag{12}
$$

Neither product involving $U$ in (12) requires an extra operator-product domain: $U$ is bounded from the $C$-graph domain into the retained output space by (7) and (10).

## Local graph approximation

The following local domain fact is used before applying (11) to an adjoint null vector. If $v\in D(C^*)$, and a real smooth scalar cutoff $\xi$ has compact support strictly inside every boundary of $\Omega_R$ and commutes with $P_f$, then

$$
\xi v\in D(C),\qquad
C(\xi v)=\xi C^*v+[C,\xi]v,
\qquad
[C,\xi]=Q_f[Q,\xi]Q_f.
\tag{13}
$$

Here is the local graph approximation argument for the actual compressed operator. In a smooth intrinsic slice chart the physical charge is a first-order differential operator with smooth coefficients. The projection $P_f$ has a smooth finite-rank fast kernel, with compact support in both fast variables. After transferring a fast derivative onto that kernel, every term involving $P_f$ in the formal compression $Q_fQQ_f$ is either a smooth integral-kernel term of order zero or such a kernel coefficient multiplying one slow derivative. Thus ordinary Friedrichs mollification, in the slow variable and the fast variable, applies to this compression as well as to the differential part: the commutator with a mollifier is uniformly graph bounded on a compact chart and converges to the coefficient-derivative commutator. The required kernel derivatives are among the fixed finite section derivatives already used in (7).

Consequently an $L^2$ complementary vector with compact interior support and formal compressed charge in $L^2$ is a graph limit of smooth complementary vectors. One may project each mollified approximant by $Q_f$; the projection preserves smoothness, and its additional fast support stays inside the compact support of $J$. The slow support enlarges only by the mollifier radius. A chart partition and the physical compact-group averaging preserve the equivariance conditions. Hence these approximants lie in the minimal domain, not merely the maximal domain.

For $v\in D(C^*)$, testing against smooth complementary vectors gives the formal Leibniz identity in (13) distributionally. Its right side is $L^2$, because $[Q,\xi]$ is a bounded multiplier. The preceding compact-interior approximation then proves membership in $D(C)$ and the equality in (13). This resolves the minimal/maximal domain issue locally; no global self-adjoint extension of $C$ is chosen.

## Collar suppression

Choose any prescribed finite number of nested cutoffs $\xi_0,\ldots,\xi_N$, all compactly supported inside $\Omega_R$, with $\xi_0=1$ on the support of $Bf$. Each later cutoff is one on the support and derivative support of the preceding cutoff. Their ambient gradients satisfy

$$
|\nabla\xi_j|\le C_N R^{-1}.
\tag{14}
$$

All boundaries must be included. Internal-tube cutoffs are functions of the slow base and commute with $P_f$. Fast collars can be chosen identically one on the entire compact fast support of $J$; their multiplication therefore also commutes with $P_f$ exactly. Products with the slow radial and internal cutoffs retain that commutation. The fixed collar width accommodates any prescribed finite $N$, with constants depending on $N$.

If $v\in\ker C^*$, (11)--(14) give

$$
\|\xi_jv\|
\le C R^{-1/2}\|C(\xi_jv)\|
=C R^{-1/2}\|[C,\xi_j]v\|
\le C_NR^{-3/2}\|\xi_{j+1}v\|.
\tag{15}
$$

Iterating, and bounding the final derivative support by the full norm, gives

$$
\|\xi_0v\|\le C_N R^{-3N/2}\|v\|.
\tag{16}
$$

Let $\Pi_{\mathrm{bd}}$ denote the orthogonal projection onto $\ker C^*$. Since $Bf=\xi_0Bf$, duality proves

$$
\boxed{
\|\Pi_{\mathrm{bd}}Bf\|
\le C_N R^{-3N/2}\|Bf\|.
}
\tag{17}
$$

The support of $Bf=Q_fQJf$ is contained in the slow support of $f$ and the compact fast support of $J$ and its derivatives. Thus the collar required in (17) is available for the stated interior tests. It would not be available for arbitrary data touching a Dirichlet boundary.

## Near-isometry

Define

$$
G=(C^*C)^{-1},\qquad R_E=(L_0-E)^{-1},\qquad
V_E=(CR_E^{1/2})^*.
\tag{18}
$$

Equation (11) gives $\|G\|\le C/R$. Equations (7) and (10) imply

$$
\|UG^{1/2}\|^2\le CR^{-3}.
\tag{19}
$$

The form perturbation

$$
Z_R=(UG^{1/2})^*(UG^{1/2})-EG
\tag{20}
$$

therefore satisfies $\|Z_R\|\le C_E/R$. For large $R$,

$$
R_E=G^{1/2}(I+Z_R)^{-1}G^{1/2}.
\tag{21}
$$

The bounded operator $\mathcal K_C=CG^{1/2}$ is an isometry from $\mathcal Y_R$ onto $\operatorname{Ran}C$. The range is closed by (11), and

$$
\mathcal K_C^*\mathcal K_C=I,
\qquad
\mathcal K_C\mathcal K_C^*=I-\Pi_{\mathrm{bd}}.
\tag{22}
$$

Consequently, with every composition understood through (21),

$$
V_E^*V_E
=CR_EC^*
=\mathcal K_C(I+Z_R)^{-1}\mathcal K_C^*
=I-\Pi_{\mathrm{bd}}+O_E(R^{-1})
\tag{23}
$$

in bounded operator norm on the complementary output. Applying (17) to $b=Bf$ yields the missing two-sided cancellation estimate:

$$
\boxed{
\left|\|V_EBf\|^2-\|Bf\|^2\right|
\le\left(C_E R^{-1}+C_NR^{-3N}\right)\|Bf\|^2.
}
\tag{24}
$$

The earlier bound $\|V_E\|^2\le1+C_E/R$ controls only the lower side of the Schur correction. Equation (24) supplies its upper side using the local differential structure and the interior support, rather than assuming surjectivity of the minimal charge.

## Absolute Schur estimate

Put $T_E=(UR_E^{1/2})^*$. The raw estimate gives $\|T_E\|\le C_ER^{-3/2}$. The exact [Schur identity](supersymmetric-schur-identity.md#exact-minimization) is

$$
\begin{aligned}
\mathfrak f_{E,R}[f]
={}&\|Af\|^2-E\|f\|^2+\|Bf\|^2
-\|T_EAf+V_EBf\|^2.
\end{aligned}
\tag{25}
$$

Write $m=m(f)$, $n=n(f)$, $t=T_EAf$, and $b=Bf$. The retained diagonal estimate gives

$$
\begin{aligned}
\left|\|Af\|^2-q_K[f]\right|
&\le C\left(R^{-3}m^2+R^{-5/2}mn+R^{-5}n^2\right),\\
\|t\|&\le C_E\left(R^{-3/2}m+R^{-4}n\right),\\
\|b\|&\le C\left(R^{-3/2}m+R^{-1}n\right).
\end{aligned}
\tag{26}
$$

Subtract $q_K[f]-E\|f\|^2$ from (25), expand the final square, and take an absolute value. The four contributions are the first line of (26), $\|t\|^2$, $2\|t\|\|V_Eb\|$, and $\left|\|b\|^2-\|V_Eb\|^2\right|$. Equations (23)--(26), with any fixed $N\ge1$, bound their sum by

$$
C_E\left(R^{-3}m^2+R^{-5/2}mn+R^{-3}n^2\right).
\tag{27}
$$

This proves (4). In particular the $R^{-5/2}mn$ term is retained at its actual size; replacing it by the earlier choice of Young inequality would unnecessarily recover an $R^{-2}n^2$ loss. The elementary inequality $mn\le(m^2+n^2)/2$ now proves (5).

Although the proof used the whole physical annular charge, the resulting Hamiltonian Schur form can be restricted to any ordinary reducing sum preserved by $P_f$. Both the Hamiltonian and its complementary form compression preserve that sum, so its minimizing complementary vector belongs to the same sum as the retained input. No ordinary representation is assigned to an individual charge output.

## Exterior implication

For a fixed internal spectral window, (5) is a local two-sided form perturbation of size $R^{-5/2}$, rather than an uncontrolled possible inverse-square perturbation. This is the decay needed for a growing degree-$\ell$ threshold comparison to acquire a smaller correction: the free nine-dimensional radial inverse sends an annular source of size $r^{\ell-5/2}$ to size $r^{\ell-1/2}$, away from the integral indicial roots.

Equation (5) alone is not that exterior construction. Each $\mathfrak f_{E,R}$ uses its own enlarged Dirichlet annulus. A single exterior reduction still needs compatible off-annulus bounds for the massive complementary inverse, weighted control of the retained effective operator, and treatment of the lower open internal channels. No compatibility between independent annular minimizers is asserted here. The completed result is the local two-sided Schur estimate and the collar mechanism that removes its previously uncontrolled positive inverse-square term.
