# Whole-zero and soft cancellation in the stopped current

Batch-96 update: the [hard-current theorem](stopped-hard-current-energy.md) removes the intrinsic onset radius from the weighted core observation and proves an exponential inner barrier for the entire compact soft space. It transfers that barrier through the noncommuting hard complement and pays the actual natural inner hard current for ranks above a sufficiently large multiple of the square root of $\log N$. The outer hard current, annular flux and unweighted full intrinsic core remain distinct unresolved terms.

## Result

Every stopped-child curvature term with at least one exact whole-zero leg is a bounded charge commutator on the actual canonical product. Its contribution to an actual massive eigenmultiplet is controlled by the complete original forest source. This holds simultaneously for every child rank, after a deterministic enlargement of the original floor.

The same mechanism applies to the physical image of the near-unit compact core cluster from [the preceding batch](core-soft-calibration-separation.md). It retains all soft/complement cross terms. The additional remainder is a bounded odd operator of size $C\sqrt\tau/R_n$ per child, with no intrinsic compact-gap constant. Graded cancellation gives a square-sum over children. On ranks at least $m$, its size relative to the parent charge is at most $C\sqrt\tau\,N m^{-4/3}$.

Thus the entire whole-zero contribution, and the large-child soft contribution when $m\gg N^{3/4}$, are negligible in the original stopped current. The physical coefficient is unchanged; no zero or soft state is deleted.

The remaining current has both legs in the complementary child spaces. Those spaces have a quantitative weighted form gap proportional to $\tau$ and retain the child energy budget. Their compact-core observation still costs $R_n^2/\tau$, so an arbitrary forced child at energy $O(1/N)$ leaves an unresolved $R_n^2/N$ factor. This is the next hard-complement interface, rather than the previously uncontrolled near-unit compact gap.

This is a batch-95 derivation, pending independent review. It uses the actual Ward identity, the published compact-source response, and the complete original canonical source. The finite-mass point-spectrum question remains unresolved.

## Intrinsic physical cluster

For each child rank $n\ge2$, choose once a radius $R_n\ge1$ certifying the accepted weighted exterior estimate for all sixteen charges with coefficient $c=13/(4\sqrt2)$. Set

$$
\begin{gathered}
\gamma=\frac{81}{32},\qquad
\beta=\gamma+\frac{\pi^2}{8},\qquad
V_n=\frac{\beta}{R_n^2}\zeta_n^2,\qquad W_n=H_n+V_n,\\
U_n=W_n^{-1}V_n^{1/2},\qquad
K_n=V_n^{1/2}U_n,\qquad
E_{n,\tau}=\mathbf1_{[1-\tau,1]}(K_n),
\quad 0\le\tau\le\frac12.
\end{gathered}
\tag{1}
$$

Here $\zeta_n=1$ on $r_n\le2R_n$ and vanishes on $r_n\ge3R_n$. The inverse is its actual energy-space realization. Let $P_{n,\tau}$ be the ordinary orthogonal projection onto $\operatorname{Ran}(U_nE_{n,\tau})$. This is a finite-dimensional, parity-invariant space. The endpoint one is retained:

$$
P_{n,0}=P_{0,n},\qquad
\operatorname{Ran}P_{n,\tau}
=\ker H_n\oplus
\operatorname{Ran}(P_{+,n}U_n\mathbf1_{[1-\tau,1)}(K_n)).
\tag{2}
$$

The direct sum in (2) is ordinary orthogonal. Neither $P_{n,\tau}$ nor its complement is assumed to reduce $H_n$.

Write $P=P_{n,\tau}$ and suppress the child index temporarily. For $u=Uf$ with $f\in\operatorname{Ran}E_{n,\tau}$, the actual compact-source identities give

$$
V^{1/2}u=Kf,\qquad
Hu=V^{1/2}(1-K)f,\qquad
\|u\|\ge\frac{(1-\tau)R}{\sqrt\beta}\|f\|.
\tag{3}
$$

The [compact-source moment bound](core-zero-resolvent-certificate.md#a-quantitative-exterior-moment-of-the-response) then yields, uniformly in rank and $0\le\tau\le1/2$,

$$
\boxed{
\|HP\|\le C\tau R^{-2},\qquad
\|QP\|\le C\sqrt\tau R^{-1},\qquad
\|rP\|\le CR.
}
\tag{4}
$$

All sixteen charges have the same form norm because $Q_\alpha^2=H$. At $\tau=0$, the first two rows are exactly zero.

## A stronger response moment for the graph domain

The bounded primitive below needs one graph estimate beyond (4). It follows from a two-step use of the actual charge equation and does not require an intrinsic compact gap.

For arbitrary $f$, let $u=Uf$ and $z=Q_\alpha u$. The published response theorem gives $u\in D(H)$, $\|z\|\le\|f\|$, and

$$
Q_\alpha z=Hu=V^{1/2}(1-K)f,
\qquad
Q_\alpha z=0\quad\text{on }r>3R.
\tag{5}
$$

Apply the weighted exterior charge estimate to an inner cutoff times a bounded truncated power of $z$. The product rule absorbs the differentiated weight whenever $s/\sqrt2<c$. The inner transition is contained in $3R<r<4R$. Consequently

$$
\|r^s z\|\le C_s R^s\|f\|,
\qquad 0\le s<\frac{13}{4}.
\tag{6}
$$

Outer-cutoff errors vanish first at a fixed truncation using $z\in L^2$; Fatou removes the truncation. Apply the same exterior estimate to a truncated $r^pu$, now keeping $Q_\alpha u=z$ as a source. Its right side contains $r^{p+1}z$, which is controlled by (6). The inner norm is controlled by the published $L^2$ response bound. This proves

$$
\boxed{
\|r^pu\|\le C_p R^{p+1}\|f\|,
\qquad 0\le p<\frac94.
}
\tag{7}
$$

The additional step is useful: it provides the $3/2$ position moment needed for a coordinate times a charge-graph column.

For a selected charge define the physical odd coordinate multiplier

$$
B_\alpha=i[Q_\alpha,r^2/2],
\qquad
B_\alpha^2=\frac{r^2}{2}I.
\tag{8}
$$

Equation (3), the support of $Hu$, and (7) give

$$
\boxed{
\|B_\alpha P\|\le CR,\qquad
\|B_\alpha HP\|\le C\tau R^{-1}.
}
\tag{9}
$$

To verify $B_\alpha P\subset D(Q_\alpha)$ with an explicit finite graph cost, use the canonical form $H=-\Delta/2+V_{\rm bos}+F$, where $V_{\rm bos}\ge0$ is scalar and the [physical Yukawa bound](core-separation.md#improved-fermion-bound-and-radial-barrier) is $\|F(X)\|\le b_nr$, $b_n=4\sqrt{2n(n^2-1)}$. Testing the actual equation for $u$ with $(R^2+r^2)u$ through bounded scalar cutoffs gives $q_H[(R^2+r^2)^{1/2}u]\le CR^2\|f\|^2$. The negative Yukawa part costs at most $b_n\int r(R^2+r^2)|u|^2\le Cb_nR^5\|f\|^2$ by (7).

This controls $r\nabla u$ and $rV_{\rm bos}^{1/2}u$. The linear multiplier in (8) satisfies $\sum_j(\partial_jB_\alpha)^*(\partial_jB_\alpha)=9(n^2-1)I/2$. The ordinary physical form of $B_\alpha u$ is therefore finite. Dividing by the lower norm in (3) gives

$$
\boxed{
\|Q_\alpha B_\alpha P\|
\le C\left(1+n+n^{3/4}R^{3/2}\right).
}
\tag{10}
$$

The proof uses the actual kinetic, quartic and Yukawa terms, not an operator estimate for the absolute curvature multiplier. All cutoff limits are controlled by the displayed moments and physical form closure.

## Exact soft-leg Ward decomposition

Use the normalization of [the physical quadratic Ward identity](point-quadratic-ward-resonance.md#closed-physical-identity):

$$
3M_\alpha=Q_\alpha-i[H,B_\alpha].
\tag{11}
$$

It follows from $[H,r^2/2]=-iA$ and $i[Q_\alpha,A]=Q_\alpha-3M_\alpha$. It is first a differential identity on physical compact tests. With a $P$ leg, (4), (9) and (10) extend every term as a charge-graph form.

For any operator or form $X$, write $\mathcal T_P(X)=PX+XP-PXP$, which retains every term with at least one $P$ leg. Define

$$
J_\alpha=\mathcal T_P(B_\alpha),\qquad
F_P=[H,P]B_\alpha(1-P)+(1-P)B_\alpha[H,P].
\tag{12}
$$

$J_\alpha$ is bounded, self-adjoint and odd. The commutator $[H,P]$ is retained because $P$ is not an energy projection. The exact algebra is

$$
\mathcal T_P([H,B_\alpha])=[H,J_\alpha]-F_P.
\tag{13}
$$

Every term in $F_P$ is bounded. For example, $HPB_\alpha=(HP)(PB_\alpha)$ and $PHB_\alpha=(B_\alpha HP)^*$. Equations (4) and (9) give $\|F_P\|\le C\tau/R$. It is anti-self-adjoint and odd. Thus

$$
\boxed{
3\mathcal T_P(M_\alpha)
=-i[H,J_\alpha]+L_\alpha,\qquad
L_\alpha=\mathcal T_P(Q_\alpha)+iF_P,\qquad
\|L_\alpha\|\le C\sqrt\tau/R.
}
\tag{14}
$$

$L_\alpha$ is bounded, self-adjoint and odd. At $\tau=0$ it vanishes exactly, since $HP_0=QP_0=0$. This special case includes all ground-to-positive cross terms, as well as the whole-zero diagonal.

The primitive has the graph regularity needed for an actual source test. Indeed, $Q_\alpha J_\alpha=(Q_\alpha P)(PB_\alpha)+Q_\alpha B_\alpha P-(Q_\alpha P)(PB_\alpha P)$ is bounded by (4), (9) and (10), and $J_\alpha Q_\alpha$ is its adjoint on the charge domain. Consequently

$$
D_{n,\alpha}(\tau):=\{Q_{n,\alpha},J_{n,\alpha}(\tau)\}
\quad\text{is bounded, self-adjoint and even},\qquad
\|D_{n,\alpha}(\tau)\|
\le C(1+n+n^{3/4}R_n^{3/2}).
\tag{15}
$$

This bound is uniform for $0\le\tau\le1/2$. No boundedness of $HJ_\alpha$ or of an $L^2$ curvature column $M_\alpha P$ is asserted or needed.

## Graded product and the complete charge

On one actual terminal pattern retain all ordinary physical children and every free center. Let $Q_{a,\alpha}$ denote the graded embedding of the charge of child $a$, and write

$$
T_\alpha=Q_{c,\alpha}+\sum_a Q_{a,\alpha},
\qquad
T_\alpha^2=H_{\rm tot}
=H_c+\sum_a H_{n_a}.
\tag{16}
$$

The center charge has its full Clifford fiber. Distinct odd child and center operators anticommute on the ordinary product core. Choose parameters $\tau_a\in[0,1/2]$ and use the corresponding child projections. Set $J_{\rm sum,\alpha}=\sum_aJ_{a,\alpha}$ and $L_{\rm sum,\alpha}=\sum_aL_{a,\alpha}$, with their graded embeddings. All cross-child and center anticommutators cancel:

$$
\boxed{
D_{\rm sum,\alpha}:=\{T_\alpha,J_{\rm sum,\alpha}\}
=\sum_a D_{n_a,\alpha}(\tau_a),\qquad
[H_{\rm tot},J_{\rm sum,\alpha}]
=[T_\alpha,D_{\rm sum,\alpha}].
}
\tag{17}
$$

The last equality is an identity of charge-graph forms. Boundedness of the right anticommutator implies that $J_{\rm sum,\alpha}$ preserves $D(T_\alpha)$: distributionally, $T_\alpha J_{\rm sum,\alpha}=-J_{\rm sum,\alpha}T_\alpha+D_{\rm sum,\alpha}$. This justifies the Hamiltonian commutator form without requiring a vector to belong to $D(H_{\rm tot})$.

The odd bounded remainders also anticommute on distinct children. Hence

$$
L_{\rm sum,\alpha}^2=\sum_aL_{a,\alpha}^2
\le C\sum_a\frac{\tau_a}{R_{n_a}^2}I.
\tag{18}
$$

These identities are taken on the full canonical product, before any spectral observation. Direct sums over actual terminal patterns preserve them and do not introduce a label-count factor.

## Insertion on the original forced multiplet

Let $\Psi$ be an actual positive physical eigenmultiplet at energy $q^2$, normalized in the Hilbert--Schmidt column norm, and retain the original forest map:

$$
\eta=F_N\Psi,\qquad
T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha,\qquad
\|\eta\|\le1,\qquad
r_N=\max_\alpha\|e_\alpha\|.
\tag{19}
$$

Here $\Gamma_\alpha$ is a Hermitian right involution. The source is the complete canonical residual $(T_\alpha F_N-F_NQ_{N,\alpha})\Psi$, including inherited corrections, mixed connections and discarded-vector feedback. The original all-form forest theorem puts $\eta$ in the ordinary canonical charge domain.

For every bounded self-adjoint even $D$ appearing in (17), the normalized column trace gives

$$
\begin{aligned}
\langle\eta\Gamma_\alpha,[T_\alpha,D]\eta\rangle
&=\langle(T_\alpha\eta)\Gamma_\alpha,D\eta\rangle
-\langle D\eta\Gamma_\alpha,T_\alpha\eta\rangle,\\
\left|\operatorname{Re}
\langle\eta\Gamma_\alpha,i[T_\alpha,D]\eta\rangle\right|
&\le2\|D\|\,\|\eta\|\,\|e_\alpha\|.
\end{aligned}
\tag{20}
$$

The two $q$ terms cancel exactly: they are $q\operatorname{Tr}(\eta^*D\eta)$ and $q\operatorname{Tr}(\Gamma_\alpha\eta^*D\eta\Gamma_\alpha)$, which agree by $\Gamma_\alpha^2=I$ and cyclicity. Right multiplication is an isometry of the normalized column norm. Thus no multiplet-dimension factor, derivative of $e_\alpha$, or Hamiltonian-domain assertion for $\eta$ enters (20).

For the actual pattern weights define

$$
\mathcal B_{\tau,N}[\eta]
=\sum_\pi\|\eta_\pi\|^2
\sum_{a\in\pi}\frac{\tau_a}{R_{n_a}^2},
\qquad
\mathcal M_{\tau,\alpha}
=\sum_a\mathcal T_{P_{n_a,\tau_a}}(M_{a,\alpha}).
\tag{21}
$$

The pattern sum includes the actual continuous frame-label measures where present. Let $\mathfrak D_N$ dominate the largest pattern sum of the bounds in (15), uniformly in $\alpha$ and the selected parameters. One may take $\mathfrak D_N=CN\max_{2\le n\le N}(1+n+n^{3/4}R_n^{3/2})$. Equations (14), (17)--(20) prove the actual-current estimate

$$
\boxed{
\left|\operatorname{Re}
\langle\eta\Gamma_\alpha,\mathcal M_{\tau,\alpha}\eta\rangle\right|
\le C\|\eta\|\sqrt{\mathcal B_{\tau,N}[\eta]}
+\frac23\mathfrak D_N\|\eta\|r_N.
}
\tag{22}
$$

All soft/complement cross legs are included. This is not an estimate only on a vector projected into the soft subspace.

## Paying the source at all ranks

The intrinsic choices $R_n$, $K_n$ and $P_{n,\tau}$ are made before choosing the external forest floor. They depend only on the canonical child operators. Thus $\mathfrak D_N$ is finite and does not depend on the external floor that will pay it.

Choose

$$
\mathfrak R_N=C_*(N)N^{227/14},
\qquad
C_*(N)=N(1+\mathfrak D_N).
\tag{23}
$$

The established complete original source gives, on a fixed massive window,

$$
r_N\le C_b\left(
C_*^{-7/4}N^{-3/2}+C_*^{-1}N^{-32/7}
\right).
\tag{24}
$$

For $q^2\in[a/(2N),b/(2N)]$, the resulting normalized source term is bounded by

$$
\frac{\mathfrak D_Nr_N}{q}
\le C_{a,b}\left(N^{-11/4}+N^{-71/14}\right)=o(1).
\tag{25}
$$

The original physical fast-and-current error also remains $o(q)$ because $C_*(N)\to\infty$. The floor can be enlarged further to accommodate other already required constants. No upper rank bound for the intrinsic onset is claimed, and the larger floor supplies no norm-capture statement.

Taking $\tau_a=0$ for every child makes $\mathcal B_{\tau,N}=0$. Therefore the entire stopped current with at least one exact whole-child zero leg is $o(q)$ simultaneously at all ranks. The zero states themselves remain in the coefficient and in every other operator identity.

## Explicit large-child soft bound

Fix $0<\tau\le1/2$. Set $\tau_a=\tau$ for $n_a\ge m$ and $\tau_a=0$ otherwise. The necessary intrinsic onset bound gives $R_n\ge c_0n^{5/6}$ for all sufficiently large $n$. Rank conservation then implies

$$
\sum_{n_a\ge m}R_{n_a}^{-2}
\le C\sum_{n_a\ge m}n_a^{-5/3}
\le C m^{-8/3}\sum_a n_a
\le C N m^{-8/3}.
\tag{26}
$$

The same estimate holds after the actual pattern weighting, since $\|\eta\|\le1$. Consequently

$$
\boxed{
\frac1q
\left|\operatorname{Re}
\langle\eta\Gamma_\alpha,\mathcal M_{\tau,\alpha}\eta\rangle\right|
\le C_{a,b}\sqrt\tau\,N m^{-4/3}+o(1).
}
\tag{27}
$$

For fixed $\tau$, this tends to zero when $m/N^{3/4}\to\infty$. More generally the proved criterion is $\sqrt{\tau_N}N m^{-4/3}\to0$, and the primitive graph bound remains uniform for $\tau_N\le1/2$. Thus a sufficiently narrow near-unit cluster can also be treated at smaller ranks; no intrinsic gap is assumed in choosing the cluster.

The complete signed stopped multiplier has the exact form decomposition

$$
M_{{\rm stop},\alpha}
=\mathcal M_{\tau,\alpha}
+\sum_a(1-P_{n_a,\tau_a})M_{a,\alpha}(1-P_{n_a,\tau_a}).
\tag{28}
$$

Since the original massive eigenmultiplet has stopped current $q/3+o(q)$, (27) forces that same leading value into the final term of (28) in the stated range. The coefficient $\eta$ has not been changed.

## The next hard-complement interface

The selected finite space is also exactly the spectral space of the compact energy-space operator for $W_n$ at eigenvalues at least $1-\tau$. Its first moment is uniformly bounded by $CR_n$ by (7) and the lower norm in (3).

Decompose a vector $u\perp\operatorname{Ran}P_{n,\tau}$ into its $W_n$-energy-orthogonal components $u=v+\phi$, where $\phi$ belongs to the selected finite space. Both the $W_n$ and $H_n$ forms are orthogonal under this decomposition, since the compact energy-space operator reduces it. Therefore $q_{H_n}[u]\ge\tau q_{W_n}[v]$. Ordinary orthogonality gives $\phi=-P_{n,\tau}v$. The first moment makes $\|(R_n^2+r_n^2)^{-1/2}P_{n,\tau}(R_n^2+r_n^2)^{1/2}\|\le C$. It follows that

$$
\boxed{
q_{H_n}[u]\ge
c\tau\|(R_n^2+r_n^2)^{-1/2}u\|^2,
\qquad u\perp\operatorname{Ran}P_{n,\tau},
\quad 0<\tau\le\frac12.
}
\tag{29}
$$

The cost of changing the input to its hard part is explicit despite noncommutation:

$$
\begin{aligned}
q_{H_n}[(1-P_{n,\tau})u]
&\le2q_{H_n}[u]+C\tau R_n^{-2}\|u\|^2,\\
\sum_aq_{H_{n_a}}[(1-P_{n_a,\tau_a})\eta]
&\le2\sum_aq_{H_{n_a}}[\eta]
+C\mathcal B_{\tau,N}[\eta]\\
&\le2\|T_\alpha\eta\|^2+C\mathcal B_{\tau,N}[\eta].
\end{aligned}
\tag{30}
$$

For $\tau_a=0$, the corresponding child energy is unchanged exactly. In the large-child regime of (27), the added energy debit is $o(N^{-1})$. Every center and other-child energy remains in $T_\alpha^2$.

Equation (29) supplies a fixed hard compact gap. It still yields only $\|\mathbf1_{\{r_n\le C_0R_n\}}u\|^2\le C_{C_0}R_n^2q_{H_n}[u]/\tau$. At a genuine forced child energy of order $1/N$, this leaves the explicit factor $R_n^2/N$. Even the necessary lower onset scale can make that factor large. The previous own-positive-band pole cancellation applies when that child actually has a positive spectral lower endpoint; total parent energy alone does not provide one.

The next needed estimate is therefore a current or core-capacity bound on these hard complementary child inputs with their actual energy distribution and coherent geometry. The near-unit compact gap and exact whole-zero cross current have been paid in (22)--(28); they need not be reintroduced as separate unresolved targets.

## Provenance

The unit entry was reread in full and the current source, Ward and fixed-rank interfaces were consulted at their stated scope. One focused helper checked the projection commutator, graded product cancellation and complete-source insertion. The route lead derived the stronger two-charge response moment, primitive graph bound, all-rank floor choice, actual weighted count and hard-complement energy interface. The Markdown style skill is applied. Only this new own-unit note is written; no older file, shared metadata, commit, other research unit, forum or AGENTS2.md is changed or consulted. The mathematical conclusions await independent review.
