# Growing child window word bound

Date: 2026-10-16. Batch: 047. Status: a new polynomial bound for every fixed finite child coordinate and derivative word on the complete actual retained window. Constants are independent of its rank, angular multiplicity, and spacing between its eigenvalues. The deduction uses the already established uniform closed-channel form coercivity; its numerical constants remain unevaluated. The unit [entry](../ENTRY.md) was read in full.

## Result

Let $A$ be the physical SU(2) Hamiltonian restricted to the complete ordinary reducing sum $\Pi_{>2}$, and set

$$
h(B)=\langle B\rangle,\qquad
P_\Lambda=\mathbf1_{[0,\Lambda]}(A),\qquad L=1+\Lambda.
\tag{1}
$$

Every smaller complete reducing window may be substituted for $P_\Lambda$. For each fixed real $q\ge0$ and integer $m\ge0$,

$$
\boxed{
\|h^qP_\Lambda\|\le C_qL^q,\qquad
\|h^q\nabla_BP_\Lambda\|\le C_qL^{q+1/2},\qquad
\|h^q\nabla_B^mP_\Lambda\|\le C_{q,m}L^{q+2m}.
}
\tag{2}
$$

The last estimate is deliberately coarse for $m\ge1$. All norms are operator norms from the physical child Hilbert space into the indicated ambient tensor-valued $L^2$ space. In particular, a fixed polynomial differential word $\mathcal W$, with maximal coordinate degree $d$ and derivative order $m$, satisfies

$$
\boxed{\|\mathcal W P_\Lambda\|\le C_{\mathcal W}L^{d+2m}.}
\tag{3}
$$

Finite sums and products are first put in differential normal order; commuting a derivative through a polynomial coefficient only reduces its degree. The estimate does not insert spectral projections between the factors of $\mathcal W$. It therefore also bounds the full intermediate child words that occur in the fast-source calculation.

These estimates apply on the actual sum $\mu_2>2$, including $2<\mu_2<9$. The sharper explicit constants of [internal window graph bound](internal-window-graph-bound.md) on $\mu_2\ge9$ are unnecessary here. A complete child window does not incur a dimension factor.

## Coordinate induction

The established [internal valley coercivity](internal-valley-coercivity.md), equation (1), gives fixed constants such that, on the entire reducing sum,

$$
h\le C(A+1),\qquad T_B+V_4\le C(A+1)
\tag{4}
$$

as forms. The constants do not depend on the ordinary type, spectral window, or parent energy. Their lack of a numerical evaluation is distinct from unknown growth with $\Lambda$.

For $u=P_\Lambda u$ and a bounded smooth radial scalar weight $w$, the exact physical IMS identity is

$$
q_A[wu]=\operatorname{Re}\langle wAu,wu\rangle
+\frac12\|\nabla w\,u\|^2.
\tag{5}
$$

Radial multiplication preserves the physical constraint and the whole reducing sum. Define $M_p=\|h^{p/2}P_\Lambda\|$, with $M_p\le1$ when $p\le0$. Approximate $h^{p/2}$ by bounded radial weights whose gradients obey $|\nabla w|\le C_ph^{p/2-1}$. Since $Au$ remains in the same spectral window,

$$
\|wAu\|\le \Lambda M_p\|u\|.
$$

Combining (4) and (5), and removing the bounded weight cutoff, yields

$$
M_{p+1}^2\le C L M_p^2+C_pM_{p-2}^2.
\tag{6}
$$

The induction starting at $M_0=1$ proves $M_p\le C_pL^{p/2}$. Weighted interpolation proves the first assertion of (2) for every real $q\ge0$. This is an operator-norm induction; it does not sum separate eigenfunction estimates.

Using $w=h^q$ in (5), with bounded approximants, now gives

$$
q_A[h^qu]+\|h^qu\|^2\le C_qL^{2q+1}\|u\|^2.
\tag{7}
$$

The second part of (4) controls $\nabla_B(h^qu)$. Expanding this derivative proves the first-derivative bound in (2), and also

$$
\|h^q V_4^{1/2}P_\Lambda\|\le C_qL^{q+1/2}.
\tag{8}
$$

All limits use closedness and nonnegative form lower semicontinuity. No moments of an individual eigenbasis are assumed beforehand.

## Arbitrary fixed derivative

The ambient weak equation on physical vectors is

$$
\Delta_Bu=2(V_4I+V_F)u-2Au.
\tag{9}
$$

Gauge averaging of tests justifies this ambient equation. The matrix coefficient in parentheses is polynomial of degree at most four; its derivative of order $j$ is bounded by $C_jh^{\max(4-j,0)}$. Each $A^ku$ remains in the same window and satisfies $\|A^ku\|\le\Lambda^k\|u\|$.

Here is a convenient weighted elliptic recurrence. Put

$$
T_{m,q}=\sum_{j=0}^m\|h^q\nabla_B^jP_\Lambda\|.
$$

Translation-uniform interior estimates for the scalar Laplacian on nested unit balls, followed by a bounded-overlap ball cover, imply

$$
T_{m+2,q}
\le C_{m,q}\bigl[L T_{m,q}+T_{m,q+4}\bigr].
\tag{10}
$$

To see the terms explicitly, apply the local estimate
$\|u\|_{H^{m+2}(B_1)}\le C_m(\|\Delta u\|_{H^m(B_2)}+\|u\|_{L^2(B_2)})$
to (9). Leibniz expansion bounds the potential term by the derivatives through order $m$ of $u$ with four extra coordinate weights. The term $Au$ is bounded by $\Lambda T_{m,q}\|u\|$, because $Au=P_\Lambda Au$. On a unit ball $h^q$ is comparable with its value at the center, with constants depending only on $q$. Summation gives (10). One may first use finite ball sums and smooth outer cutoffs; local regularity and the previously obtained right-hand bounds permit their removal. This avoids assuming global higher-derivative domains before proving them.

The cases $m=0$ and $m=1$ supplied above, followed separately along the even and odd recurrences (10), give

$$
T_{m,q}\le C_{m,q}L^{q+2m}.
\tag{11}
$$

Indeed the potential term has exponent $q+4+2m=q+2(m+2)$, and the $Au$ term is smaller. This proves (2) and (3). The coefficient degree is fixed, so the exponent is fixed for each finite source calculation, independently of the size of the complete retained window.

The same argument, with a fixed number of extra derivatives and local Sobolev embedding, bounds any required weighted supremum seminorm by another fixed polynomial in $L$. Thus the qualitative Schwartz seminorms used in the finite-source construction can be replaced by polynomial window budgets. There is no dependence on the gap between two retained levels.

## Cutoff and angular consequence

For a fixed smooth radial cutoff $\theta(B/r)$, equal to one on a smaller tube, (2) gives, for every fixed integer $N$,

$$
\|(1-\theta(B/r))P_\Lambda\|
\le C_N(L/r)^N.
\tag{12}
$$

The corresponding finite derivative-word tail is obtained by inserting $h^N$ in (3). In particular the Gram matrix of the cut child embedding satisfies

$$
\|I-P_\Lambda\theta(B/r)^2P_\Lambda\|
\le C_N(L/r)^{2N}.
\tag{13}
$$

For $r\ge C_N' L$ it is uniformly invertible. Its inverse square root and any fixed finite family of radial and angular parameter derivatives have polynomial window budgets by differentiating the bounded functional calculus, using (2) and the cutoff derivative factors. Choosing one sufficiently large fixed $N$ is enough for any fixed-order construction; no limit $N\to\infty$ is taken with $\Lambda$.

For a normalized child type, its total angular generator is a sum of $B_i\partial_j-B_j\partial_i$ and a fixed fermion matrix. The first-derivative estimate at $q=1$ gives

$$
\|\mathsf L P_\Lambda\|\le C L^{3/2}.
\tag{14}
$$

Consequently each admitted ordinary child label has size at most $CL^{3/2}$, in agreement with [closed-channel coercivity](su2-closed-channel-coercivity.md). At fixed parent ordinary type $\lambda$, tensor-product angular selection bounds each admitted relative degree by

$$
\ell\le C(1+|\lambda|+L^{3/2}).
\tag{15}
$$

This bound controls finite angular coefficient words when needed. It is not needed merely to take a direct sum of an angular-uniform free resolvent bound. The direct-sum norm is a supremum and carries no multiplicity factor.

## Quantitative use

Every fixed finite source word in the order-four annular expansion now has a polynomial complete-window norm. This removes unspecified child Schwartz growth as a possible obstruction to a growing-window exterior estimate. A buffered complete spectral cutoff can provide the complementary spectral separation independently of spacings within that window.

This note does not by itself bound the full actual complementary inverse, establish its onset radius as a polynomial in energy, or make the complete center derivative calculation uniform in an unbounded parent angular label. Those are separate factors in the actual response. Nor does a polynomial upper bound for its height constant alone make the error at height $E^{-1/2}$ tend to zero: that requires comparing the resulting power with the source normalization and the desired error scale.
