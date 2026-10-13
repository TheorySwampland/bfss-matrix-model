# Simple crossing wavepacket

Date: 2026-10-14. Status: a direct finite-band PDE estimate, an exactly solvable affine comparison, and an occupation-support simplification for the symmetric SU(3) event. The main estimate is an $O(h^{4/5})$ norm bound for deleting simple-crossing entries on a coherent packet over $|t|\le h^{3/10}$; it permits different principal gradients and does not replace the packet by its center. The affine model has an $O(h)$ norm, with an explicit generally nonzero coefficient. For the actual exceptional short-edge occupations, the complete order-$h$ coefficient has an even stronger exact support exclusion. These statements do not prove a radiation width or exclude a BFSS eigenstate. The unit [entry](../ENTRY.md) was read in full.

## Result

Consider finitely many occupation blocks in a regular physical Cartan chart, with

$$
P_h=D_h+hV_h,
\qquad
D_h=\bigoplus_j\left(-\frac{h^2}{2}\Delta+W_j(x)+hV_{jj,h}\right),
\qquad (V_h)_{jj}=0.
\tag{1}
$$

The block dimensions include all polarization and Clifford decorations. The operators $V_{jk,h}$ are smoothly ordered semiclassical differential operators of order at most two, with bounded coefficients and a fixed finite number of bounded derivatives on a fixed regular neighborhood. They have smooth principal symbols $v_{jk}(x,p)$ and uniformly bounded $O(h)$ lower-order corrections in the corresponding semiclassical graphs. The complete Berry and within-occupation transport is retained in $D_h$. A smooth fixed extension outside the chart is understood when writing whole-space propagators; packet cutoffs make that choice irrelevant to the estimates below.

Let $z_0=(q_0,p_0)$ be the event point and assume

$$
W_j(q_0)=E_*,\qquad v_{jk}(z_0)=0\quad(j\ne k).
\tag{2}
$$

The first equality concerns the complete principal resonant block. Any other finite-band occupation with an energy separated from $E_*$ is removed by the ordinary uniformly gapped local normal form, at $O(h)$ state accuracy; alternatively (1) can be considered directly on the complete event block. No scalar isolation of one of the resonant occupations is assumed.

Choose a normalized Schwartz coherent packet $\phi_h$ at $z_0$, in an arbitrary polarization of an incoming block $k$. Write $U_j(t,s)$ for the exact diagonal-block propagator and prescribe the incoming state at $-\rho$ by

$$
\rho=h^{3/10},\qquad \psi_{\rm in}=U_k(-\rho,0)\phi_h.
\tag{3}
$$

Delete a specified set $\mathcal S$ of off-diagonal entries and their adjoints. Suppose that every deleted entry acting directly on the incoming block has a simple principal crossing,

$$
\Delta_{jk}=W_j-W_k,\qquad
\nu_{jk}=\nabla\Delta_{jk}(q_0)\cdot p_0\ne0.
\tag{4}
$$

For a superposition of incoming occupations impose (4) on each relevant input component. Entries in $\mathcal S$ that do not act on that input first enter the remainder estimated below. Denote the full and deleted-entry propagators by $U$ and $U^{\rm keep}$. Then

$$
\boxed{
\left\|(U(\rho,-\rho)-U^{\rm keep}(\rho,-\rho))\psi_{\rm in}\right\|
\le C h^{4/5}=o(h^{2/3}).
}
\tag{5}
$$

The kept system may contain the fully coupled quadratic cluster. The constant depends on finitely many coefficient and packet seminorms, the finite block dimension and a lower bound for the nonzero $|\nu_{jk}|$. It is uniform in the incoming unit polarization. Equation (5) is a state norm estimate, not an expectation estimate. Neither $v_{jk}/\Delta_{jk}$ being smooth through the spatial crossing surface nor coincidence of $\nabla W_j(q_0)$ and $\nabla W_k(q_0)$ is assumed.

## Packet estimate

Let $(q_k(t),p_k(t))$ be the classical trajectory for $|p|^2/2+W_k(x)$ with initial data $z_0$ at $t=0$, and set $\psi_k(t)=U_k(t,0)\phi_h$. For every fixed number of mixed moments required below,

$$
\left\|(x-q_k(t))^\alpha(hD-p_k(t))^\beta\psi_k(t)\right\|
\le C_{\alpha\beta}h^{(|\alpha|+|\beta|)/2},
\qquad |t|\le\rho.
\tag{6}
$$

These estimates also hold with a fixed number of additional uncentered semiclassical derivatives. One elementary proof differentiates the squared norms of centered Weyl monomials. The scalar commutators give $hD-p_k$ and $-\nabla W_k(x)+\nabla W_k(q_k)$; the latter is a bounded smooth matrix times $x-q_k$. Commuting further centered factors produces explicit factors of $h$. The $hV_{kk,h}$ term contributes an additional $h$ to the equations for position and momentum, with uniformly bounded semiclassical graph coefficients. Gronwall on the finite collection of moments therefore preserves the initial coherent bounds. Fixed spatial and momentum cutoffs can first make all coefficient estimates global, and the same high moments show that the cutoff errors are smaller than any prescribed power of $h$. No assertion of finite Schrödinger propagation speed is used.

The symbol vanishing in (2), smoothness, and $z_k(t)-z_0=O(t)$ imply the stronger first-action estimate

$$
\|V_{jk,h}\psi_k(t)\|_{H_h^m}
\le C_m(|t|+\sqrt h)
\tag{7}
$$

for each fixed $m$ needed below. To see this without a symbol-calculus shortcut, express the differential operator in powers of $hD-p_k(t)$ and Taylor-expand its coefficients about $q_k(t)$. Its constant term is $v_{jk}(z_k(t))+O(h)=O(|t|+h)$; every remaining leading term contains a centered position or momentum factor. Applying a bounded number of extra semiclassical derivatives preserves the estimate, because derivatives of coefficients acquire explicit factors of $h$.

The simple gap along this ray satisfies

$$
\Delta_{jk}(q_k(t))=\nu_{jk}t+O(t^2).
\tag{8}
$$

Spatial fluctuations of the gap are $O(\sqrt h)$ in packet norm. The proof below keeps them explicitly.

## First Born integral

It suffices first to bound, for a deleted entry,

$$
I_{jk,h}=\int_{-\rho}^{\rho}
U_j(0,t)V_{jk,h}U_k(t,0)\phi_h\,dt.
\tag{9}
$$

Set $\varepsilon=h^{2/5}$. On $|t|\le\varepsilon$, use only (7) and unitarity:

$$
\left\|\int_{-\varepsilon}^{\varepsilon}
U_j(0,t)V_{jk,h}\psi_k(t)\,dt\right\|
\le C(\varepsilon^2+\sqrt h\,\varepsilon)
=O(h^{4/5}).
\tag{10}
$$

Thus the unresolved neighborhood contains the entire $O(\sqrt h)$ crossing-time uncertainty. Cancellation inside that neighborhood is unnecessary for the claimed bound.

On either outer interval choose $\chi_t(x)$ equal to one for $|x-q_k(t)|\le c_1|t|$ and supported in $|x-q_k(t)|\le c_2|t|$, with fixed sufficiently small $0<c_1<c_2$. Equation (8) and bounded $\nabla\Delta_{jk}$ imply

$$
|\Delta_{jk}(x)|\ge c|t|\quad\hbox{on }\operatorname{supp}\chi_t.
\tag{11}
$$

Define the differential operator

$$
A_{jk}(t)=\frac{\chi_t(x)}{\Delta_{jk}(x)}V_{jk,h}.
\tag{12}
$$

The quotient is never taken on the spatial gap surface. With $H_k^0=-h^2\Delta/2+W_k$, exact differential algebra gives

$$
D_jA_{jk}-A_{jk}D_k
=\chi_tV_{jk,h}+[H_k^0,A_{jk}]
+h(V_{jj,h}A_{jk}-A_{jk}V_{kk,h}).
\tag{13}
$$

Here $D_j=H_j^0+hV_{jj,h}$ denotes the $j$th block of $D_h$. The identity is valid without matching the two principal forces.

The endpoint and commutator bounds on $\psi_k(t)$ are

$$
\begin{aligned}
\|A_{jk}(t)\psi_k(t)\|&\le C(1+\sqrt h/|t|),\\
\|[H_k^0,A_{jk}(t)]\psi_k(t)\|
&\le C\left[
\frac h{|t|}+\frac{h\sqrt h}{t^2}
+\frac{h^2}{t^2}+\frac{h^2\sqrt h}{|t|^3}
\right]+r_N(t),\\
h\|(V_{jj,h}A_{jk}-A_{jk}V_{kk,h})\psi_k(t)\|
&\le C\left(\frac h{|t|}+\frac{h^2}{t^2}+\frac{h^3}{|t|^3}\right)+r_N(t).
\end{aligned}
\tag{14}
$$

The terms containing $\sqrt h/t^2$ and $\sqrt h/|t|^3$ explicitly account for the gap denominator varying across the packet. For example, writing $m_t=\chi_t/\Delta_{jk}$ gives $\partial_xm_t=O(t^{-2})$ and $\partial_x^2m_t=O(|t|^{-3})$. The exact identity

$$
[-h^2\Delta/2,m_tV]
=[-h^2\Delta/2,m_t]V+m_t[-h^2\Delta/2,V]
\tag{15}
$$

together with (7) gives the first commutator estimate in (14); the multiplication-potential commutator contributes $O(h/|t|)$. For the last line, expanding the at-most-second-order differential operators differentiates $m_t$ at most twice. All remaining source graph norms are bounded. These estimates also apply to a common smooth scalar kinetic metric after replacing Euclidean derivatives by local coefficient expressions.

The function $r_N$ collects derivatives of $\chi_t$ and localization tails. From (6), their integrated contributions, as well as

$$
\int_{\varepsilon\le|t|\le\rho}
\|(1-\chi_t)V_{jk,h}\psi_k(t)\|\,dt
\quad\hbox{and}\quad
h\int_{\varepsilon\le|t|\le\rho}
\|A'_{jk}(t)\psi_k(t)\|\,dt,
\tag{16}
$$

are $O(h^K)$ for any prescribed fixed $K$, after taking enough coherent moments. Indeed $\sqrt h/\varepsilon=h^{1/10}$, while all fixed derivative losses are powers of $\varepsilon^{-1}$. This is a finite-order statement: no analyticity or exponential packet-tail claim is needed. The time derivative in (16) falls only on the cutoff; a smoothly time-dependent $V$ would add a harmless $O(h\log(\rho/\varepsilon))$ term.

Differentiate $U_j(0,t)A_{jk}(t)U_k(t,0)$ and insert (13). Integration by parts on each outer interval yields an endpoint term $hA_{jk}/i$, the time-derivative term in (16), and the integrated remainders in (14). Consequently the outer part of (9) is bounded by

$$
C\left[
h\left(1+\log\frac\rho\varepsilon+\frac{\sqrt h}{\varepsilon}\right)
+\frac{h^2}{\varepsilon}
+\frac{h^2\sqrt h+h^3}{\varepsilon^2}
\right]+O(h^K)
=O(h|\log h|).
\tag{17}
$$

Combining (10) and (17) proves $\|I_{jk,h}\|=O(h^{4/5})$. The same proof with $\varepsilon=h^{(1-\eta)/2}$ gives $O(h^{1-\eta})$ for each fixed $0<\eta<2/5$, with enough packet moments. The elementary split proof does not assert the endpoint $O(h)$ bound for general smooth coefficients.

## Coupled evolution

The estimate above remains useful when quadratic entries are kept at their full matrix values. Expand both full and kept propagators once around $D_h$. Duhamel's second-order remainder, applied to the incoming packet, is bounded by

$$
C\rho\int_{-\rho}^{\rho}(|t|+\sqrt h)\,dt
\le C(\rho^3+\sqrt h\,\rho^2)
=O(h^{9/10}).
\tag{18}
$$

This statement does not require treating the differential interaction as a bounded operator on all of $L^2$. In the double Duhamel integral, use unitarity for the leftmost full propagator, uniform preservation of a fixed semiclassical graph by the intermediate diagonal propagator, and the $H_h^2$ version of (7) for the first interaction. The second interaction maps that graph to $L^2$. The smooth finite-band operators in (1) are uniformly elliptic for small $h$, so these finite graph bounds follow from their common elliptic domain. The same argument bounds the kept system's remainder. A fixed energy cutoff equal to one near the packet energy can alternatively be inserted at $O(h)$ state cost for the complete matrix operator, which is also sufficient. Arbitrarily small diagonal-block spectral tails do not imply arbitrarily small full-matrix spectral tails: an $h$-sized coupling to a separated occupation can leave an $O(h)$ tail.

Their first-order terms differ exactly by the sum of (9) for the deleted entries. The number of entries is fixed, so (17), (18) prove (5). In particular, a simple channel followed by a quadratic channel, or the reverse, is included in (18); no multiplication of scalar transition probabilities has been used. The vanishing assumption in (2) is needed for the first-action bound on the whole event block. A generic collection of additional off-energy entries must first be removed by its uniformly gapped normal form, rather than included in this small Dyson remainder without justification.

## Affine comparison

The loss between $O(h)$ and $O(h^{4/5})$ comes from the deliberately crude inner estimate, not from a necessary $h^{3/4}$ norm law. This can be checked directly in the affine model

$$
H_\ell=\frac{|hD|^2}{2}+f_\ell\cdot x,
\qquad V_{jk}=b\cdot x,
\qquad q_0=0,
\tag{19}
$$

with real $b,f_j,f_k,p$, $d=f_j-f_k$ and $\nu=d\cdot p\ne0$. Let

$$
\phi_h(x)=h^{-n/4}e^{ip\cdot x/h}g(x/\sqrt h),
\qquad g(X)=\pi^{-n/4}e^{-|X|^2/2},
\qquad
\alpha=\frac{b\cdot p}{\nu},\quad \beta=b-\alpha d.
\tag{20}
$$

Put $W(t)=U_j(-t)U_k(t)$. Differentiation gives

$$
W'(t)=\frac ihU_j(-t)(d\cdot x)U_k(t),
\tag{21}
$$

so the Born integral over $[-\rho,\rho]$ has the exact decomposition

$$
I_h\phi_h=\frac{h\alpha}{i}[W(\rho)-W(-\rho)]\phi_h
+\int_{-\rho}^{\rho}U_j(-t)(\beta\cdot x)U_k(t)\phi_h\,dt.
\tag{22}
$$

The intertwiner is explicitly

$$
(W(t)\psi)(x)
=\exp\!\left[\frac i h\left(d\cdot x\,t+
\frac{|d|^2-f_k\cdot d}{6}t^3\right)\right]
\psi(x+dt^2/2).
\tag{23}
$$

This follows by differentiating the right-hand side: $W^{-1}W'=(i/h)(d\cdot x+t\,d\cdot hD-f_k\cdot d\,t^2/2)$, which is (21) after the elementary affine Heisenberg evolution of $x$. It includes the force difference exactly.

Writing $x=\sqrt hX$ in (23), the time phase has its unique local critical point at

$$
t_*=-\sqrt h\,d\cdot X/\nu+O(h),
\tag{24}
$$

and its second derivative is $\nu+O(\rho)$. Since $\beta\cdot p=0$, the residual coupling at this point is $\sqrt h\,\beta\cdot X+O(h)$. Elementary one-dimensional stationary phase, with Gaussian tails controlling the $X$ norm, yields

$$
\int_{-\rho}^{\rho}U_j(-t)(\beta\cdot x)U_k(t)\phi_h\,dt
=hC_\nu h^{-n/4}e^{ip\cdot x/h}
(\beta\cdot X)e^{-i(d\cdot X)^2/(2\nu)}g(X)+o_{L^2}(h),
\tag{25}
$$

where $C_\nu=\sqrt{2\pi/|\nu|}\,e^{i\pi\operatorname{sgn}\nu/4}$. To justify the norm remainder directly, first restrict $|X|$ to a slowly growing Gaussian window, use the nonzero time-phase Hessian there, and integrate by parts outside the single stationary neighborhood. The residual endpoint norms are $O(h^{3/2}/\rho+h\rho)=o(h)$; the remaining Gaussian tail can be made smaller than any prescribed power. The quadratic time-phase expansion on the stationary scale has an $O(\sqrt h)$ cubic correction, so its local remainder is also $o(h)$.

For the sharp interval the two endpoint packets in (22) have momentum shifts $\pm d\rho\gg\sqrt h$ and are asymptotically orthogonal both to each other and to (25). Since $\int|\beta\cdot X|^2|g(X)|^2dX=|\beta|^2/2$,

$$
\boxed{
\|I_h\phi_h\|^2
=h^2\left(2|\alpha|^2+\frac{\pi|\beta|^2}{|\nu|}\right)+o(h^2).
}
\tag{26}
$$

A smooth time cutoff removes the endpoint term and leaves the central coefficient. If $b$ and $d$ are linearly independent, $\beta\ne0$ and this coefficient is nonzero. The packet has a random $O(\sqrt h)$ crossing-time displacement and a transverse $O(\sqrt h)$ coupling, but their time integration gives an $O(h)$ packet norm. It does not turn that norm into $h^{3/4}$. Equation (26) is a model statement, not a claimed coefficient for the BFSS simple channels.

## Occupation support

There is a sharper structural simplification for the two exceptional short-edge occupations at the symmetric event. In the natural physical root oscillator frame, let $n=(n_{12},n_{23},n_{31})$ count total boson-plus-fermion occupation on each unoriented root plane. The complete order-$h$ coefficient of [the regular band expansion](regular-band-subprincipal.md), after physical Cartan reduction, has only the following root-number changes:

$$
\boxed{
\Delta n\in\{0\}\ \cup\ \{\pm2e_r:r=12,23,31\}
\ \cup\ \{(\epsilon_{12},\epsilon_{23},\epsilon_{31}):\epsilon_r\in\{-1,1\}\}.
}
\tag{27}
$$

This is a support upper bound; neutrality, chirality or polarization may eliminate more entries. It holds with every fast and Cartan Clifford decoration retained.

The proof is an operator-degree count in the fixed spectral slice used in [the explicit transition calculation](triangle-pair-transition.md#gauge-kinetic-coefficient). The relevant terms are as follows.

* The cubic bosonic potential and three-root Yukawa term contain one field on each of the three distinct root planes. Each such field changes that root's total occupation by one, giving the last set in (27).
* The Cartan–root Yukawa term contains one root bosonic field, one root fermionic field and a Cartan Clifford field. The Cartan factor changes no fast root number; the other two factors give $0$ or $\pm2$ on that one root.
* In the solved Gauss momentum, the leading root momentum is crossed at order $h$ with an off-diagonal orbital commutator, a slow-momentum term, or the Gauss spin term. The first has two other distinct root factors and hence three-root degree three in total. The slow-momentum cross has two factors on the same root. The spin cross has either one factor on each of three roots or two factors on one root with a Cartan Clifford factor. These are again precisely the possibilities in (27).
* The moving oscillator connection is rootwise quadratic, so its number changes are $0$ or $\pm2$ on one root. Scalar ordering and density terms preserve the root count. The Cartan–Cartan shape component vanishes because a commuting tuple varied inside its fixed diagonal basis remains in an affine plane. Contributions using gauge derivatives acquire the extra $h$ from fixed-band equivariance and do not add another order-$h$ number pattern.

Commuting equal-root factors into creation/annihilation order only removes a pair on that same root, producing the already included zero change. Three distinct roots have no such contraction. The Clifford signs therefore affect coefficients but cannot evade the support statement.

At equal short lengths the complete event occupation list from [the resonance classification](resonant-triangle-channel.md) is

$$
\mathcal Q=\{(0,0,2),(1,1,1),(2,2,0)\},
\qquad
\mathcal E=\{(4,0,0),(0,4,0)\}.
\tag{28}
$$

Every difference between an element of $\mathcal E$ and an element of $\mathcal Q$ is excluded by (27): it is a permutation or sign change of $(4,0,-2)$, $(3,-1,-1)$ or $(2,-2,0)$. The difference between the two elements of $\mathcal E$ is also excluded. Therefore

$$
\boxed{(H_1)_{\mathcal E,\mathcal Q}=0}
\tag{29}
$$

identically on the regular neighborhood in this physical root frame, with all decorations present. This is stronger than vanishing only on the spatially collinear locus. For an exceptional integer ratio with single-root occupation $2(k+1)\ge4$, the same count excludes direct order-$h$ coupling to each of the three main occupations.

Thus the simple time gaps $\pm12u\,t+O(t^2)$ at the symmetric event are real principal degeneracies, but they do not give a direct order-$h$ matrix vertex from the quadratic cluster. The generic PDE bound (5) would suffice even without (29). With (29), any influence from those occupations on an incoming quadratic packet starts through higher-order terms or intermediate occupations. The controlled $O(h^2)$ Hamiltonian remainder from [the actual compressed expansion](regular-band-subprincipal.md#remainder) contributes $O(h)$ on a fixed interval, and only $O(h\rho)$ on this shrinking interval under its graph bound. Intermediate off-event occupations belong to the uniformly gapped elimination; they are not silently identified with a resonant first-order vertex.

## Scope

The elementary PDE estimate closes the specific objection that an $O(h)$ scalar simple-crossing formula cannot automatically be imported when principal gradients differ. It establishes the weaker but sufficient $o(h^{2/3})$ perturbation in the actual packet norm. The exact occupation support supplies the stronger BFSS-specific simplification independently of that estimate. The subsequent [quadratic crossing packet theorem](quadratic-crossing-wavepacket.md), equation (41), combines the quadratic cluster coefficient, filtered reconstruction, and [regular tube interior propagation](regular-tube-interior-propagation.md#result) to establish the constructed full-space prepared-packet law with an $O(h^{7/10})$ norm remainder. Subsequent propagation, collision/core matching, and injection into open radiation channels remain separate. No local packet conversion calculation alone decides the higher-rank positive point spectrum.
