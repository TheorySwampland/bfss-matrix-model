# Higher-pair local comparison

Date: 2026-10-14. Batch: 034. Status: a new finite-order interior reconstruction and order bookkeeping for the normalized prepared double-short coefficient. The construction gives an actual full-space local comparison at a precision smaller than the $h^3$ selected transfer. It also supplies the missing equilateral Weyl saturation. The deductions use the accepted coefficients below and await independent review; no old certificate was rerun. The unit [ENTRY](../ENTRY.md) was read in full.

The statement is about a prepared $D=(2,2,0)$ coefficient near the equilateral event. The transported contact vector fixes its polarization. It is not an assertion that the entire state produced by the earlier contact passage has this preparation.

The batch-035 [asymptotic continuation](higher-pair-asymptotic-observation.md) gives an invariant separation from the five principal equilateral backgrounds and identifies two later resonance radii. It records the fourth-order binary comparison still required to resolve this local $h^3$ amplitude in an absolutely continuous detector. The existing $O(h^2)$ Cook estimate does not suffice.

## Result

Let $h=L^{-3/2}$ and let $\mathbb H_h=H_3/L$ be the actual scaled physical SU(3) BFSS Hamiltonian. Put the symmetric equilateral event at time zero. Use the horizontal root frames, off-energy-only canonical convention, and vectors $d,e,p$ of [complete equilateral transfer](complete-equilateral-transfer.md). All Cartan Clifford factors are retained. Fix a sufficiently large bend speed $v$, independently of $h$, and set

$$
\psi_v=U_v\frac{\beta(a)}{\|\beta(a)\|},\qquad
c_v=\langle d+\sqrt3e,\psi_v\rangle,
\qquad \|\beta(a)\|=2\sqrt6\,a^{-2}.
\tag{1}
$$

Here $U_v$ is the exact finite internal transport in [planar double-pair transport](planar-double-pair-transport.md); its role in this note is to specify the incoming polarization. The accepted complete contraction gives

$$
c_v=i\frac{9(\sqrt6-2)}{4\sqrt2}\frac{\sqrt a}{v}+O(v^{-3}),
\qquad c_v\ne0
\tag{2}
$$

for sufficiently large fixed $v$. The event has root length $s_*$ and common elementary gap slope $\alpha\ne0$.

Choose a normalized shape envelope with the required odd asymmetry factor, for example

$$
g(A,X,Z)=\sqrt2X\,\pi^{-3/4}
e^{-(A^2+X^2+Z^2)/2}.
\tag{3}
$$

The variables are the $\sqrt h$ half-density shape offsets used in the coefficient note. Additional rescaled coordinates, if a Cartesian lift is used, carry normalized spectator factors. Let $\mathcal M_\alpha$ be the unitary multiplication

$$
(\mathcal M_\alpha g)(A,X,Z)
=e^{-i((3A-\sqrt3Z)^2+X^2)/\alpha}g(A,X,Z).
\tag{4}
$$

There is a normalized physical preparation with ordinary type $\Lambda=(6,6,6,0)$ and physical conjugation sign $-1$, a matched physical output extraction, and a fixed sufficiently short interval $[-T,T]$ such that its selected local scattering coefficient is

$$
\boxed{
\mathscr S^{\mathrm{phys}}_{pD,h}[\psi_v g]
=-\frac{8i\pi}{\alpha s_*^4}\,c_v h^3\mathcal M_\alpha g
+O_{L^2}(h^{7/2}).
}
\tag{5}
$$

Ordinary diagonal propagation and a convention-dependent common scalar action have been removed in (5). The input and output include the same fourth-order interior reconstruction and the third-order retained endpoint identification described below. The estimate holds for every normalized column of the physical $V_\Lambda$ multiplet, with the natural equivariant target measurement. Its norm consequence is

$$
\|\mathscr S^{\mathrm{phys}}_{pD,h}[\psi_v g]\|
=\frac{8\pi |c_v|}{|\alpha|s_*^4}h^3+O(h^{7/2}),
\tag{6}
$$

and the selected probability is the square of this coefficient times $h^6$, with error $O(h^{13/2})$.

The proof below reduces (5) to the exact finite tensor identities already established, a constructive local normal form, and a finite-matrix stationary-phase estimate. No full-space spectral gap, resolvent comparison for an unrestricted harmonic complement, or inverse of a retained crossing gap is used. The physical preparation is specified by that construction; a bare oscillator preparation does not satisfy the stated comparison.

## Retained cluster

Write the six neutral total-occupation-four levels as

$$
A=(4,0,0),\quad B=(0,4,0),\quad D=(2,2,0),
\quad M_2=(2,0,2),\quad M_1=(0,2,2),\quad P=(0,0,4).
\tag{7}
$$

Every Bose/Fermi decoration and the entire two-Cartan Clifford module is included in each level. Neutrality at total occupation four forces all three root totals to be even: the alternative has all three odd and therefore odd total. Thus (7) is the entire neutral level, not a selected six-vector model.

Let $P_4(b)$ project onto this full level. Near an event of root length $s_*$ choose

$$
(1-\epsilon)s_*<r_i<(1+\epsilon)s_*,\qquad 0<\epsilon<1/9.
\tag{8}
$$

The cluster energies lie between $4(1-\epsilon)s_*$ and $4(1+\epsilon)s_*$. A complementary occupation of total at most three lies below $3(1+\epsilon)s_*$, and one of total at least five lies above $5(1-\epsilon)s_*$. Consequently the fiber gap between $P_4$ and its entire complement is at least

$$
g_*=(1-9\epsilon)s_*>0.
\tag{9}
$$

The common scalar slow kinetic energy cancels from these differences. Complementary levels below the cluster are allowed; positivity of a complementary inverse is unnecessary. Inside $P_4$, all six levels remain retained even off the symmetric ray.

This neighborhood need not extend back to the original collinear contact. In particular, the total-occupation-four cluster alone is not uniformly isolated all the way back to that contact. Formula (1) therefore supplies a prepared local polarization, rather than a new proof of contact-to-equilateral full-state propagation.

## Interior reconstruction

The [exact tubular form](regular-occupation-chart-gluing.md#exact-tubular-form) has metric $(1-hS_t)^{-2}$, positive density $\det(1-hS_t)$, and potential

$$
H_f+h[V_3+V_F(t)]+h^2V_4(t).
\tag{10}
$$

Its gauge-orbit derivatives retain the constrained orbital and Clifford terms. Work in a compact noncollinear regular chart, with the exact density unitary and physical neutral fiber. This avoids a singular radial angular coordinate. After a smooth oscillator trivialization, its local semiclassical symbol is

$$
\mathcal H(b,\xi;h)
\sim\mathcal H_0+\sum_{j\ge1}h^j\mathcal H_j,
\qquad \mathcal H_0=k(b,\xi)+H_f(b).
\tag{11}
$$

For each fixed order and every finite oscillator source, all required derivatives of (11) are well defined and take values in a fixed finite oscillator enlargement. This assertion concerns finite sources only.

Here is the actual remainder argument. On $|ht|<\varepsilon_0$ the metric and density are smooth with uniformly bounded normalized-base derivatives. Taylor's formula through order $N$ bounds the differentiated remainder by $C_Nh^{N+1}\langle t\rangle^{m_N}$, multiplying at most two semiclassical slow derivatives and finitely many fast derivatives. A fixed finite oscillator source has every such moment uniformly bounded. An actual smooth fast cutoff at $|ht|<\varepsilon_0$, equal to one on a smaller tube, changes these estimates by $O(h^K)$ for every fixed $K$, because the finite oscillator functions and their derivatives have Gaussian tails there. This proves an actual operator residual on those sources. It does not compare the exact operator with a harmonic complement on arbitrary high occupation.

We construct symbols

$$
j^{(N)}=i_4+\sum_{r=1}^Nh^rj_r,
\qquad b^{(N)}=b_0+\sum_{r=1}^Nh^rb_r,
\qquad b_0=k+H_f|_{P_4},
\tag{12}
$$

satisfying, with the Weyl product $\#$,

$$
\mathcal H\#j^{(N)}-j^{(N)}\#b^{(N)}=O(h^{N+1}),
\qquad (j^{(N)})^*\#j^{(N)}=1+O(h^{N+1}).
\tag{13}
$$

The retained coefficients are Hermitian. The following induction supplies these symbols without an unbounded-complement perturbation estimate.

Suppose the preceding orders have been constructed. The coefficient of the next intertwining defect is a finite-occupation map $R_r$. Its complementary entries are removed by

$$
(j_r)_{\mu a}=-\frac{(R_r)_{\mu a}}{E_\mu-E_a},
\qquad \mu\notin P_4,\quad a\in P_4,
\tag{14}
$$

with the evident adjustment if $R_r$ is defined with the opposite defect sign. Only the gaps (9) occur. Differentiating their inverses is harmless on the fixed neighborhood. The required retained Hermitian coefficient is the retained defect after the lower-order normalization terms have been included. The Hermitian part of the retained component of $j_r$ removes the order-$r$ Gram defect; its skew-Hermitian part is set to zero. Hermiticity of $\mathcal H$ then makes the remaining retained defect Hermitian. Equivalently, one may perform successive skew-Hermitian off-cluster conjugations and take the normalized retained column. These are the same canonical construction once the retained unitary freedom is fixed.

At each induction step only finitely many $\mathcal H_j$, derivatives, and previously finite-range symbols occur. Hence a fixed finite enlargement contains the range through order $N$. Formula (14) preserves that range. This proves both the finite-source claim and the induction. Choose the canonical retained frame to agree with [the pair coefficient](equilateral-pair-transfer.md); in particular, no new order-$h$ unitary inside the retained cluster is inserted. Otherwise the endpoint references and the displayed coefficients would have to be transformed together.

Insert compact slow phase-space cutoffs, with larger cutoffs equal to one around the entire local trajectory family. Use properly supported quantization and the actual compact fast realization. Denote the resulting map to the full physical Hilbert space by $J_N$, and a self-adjoint finite-matrix realization of $b^{(N)}$ by $B_N$. Outside the smaller chart its coefficients may be smoothly extended; only the region where they agree is used. On microlocal families supported in that region,

$$
\boxed{
\begin{aligned}
\|(\mathbb H_hJ_N-J_NB_N)f_h\|&\le C_Nh^{N+1}\|f_h\|_{\mathcal G_N},\\
\|(J_N^*J_N-1)f_h\|&\le C_Nh^{N+1}\|f_h\|_{\mathcal G_N}.
\end{aligned}
}
\tag{15}
$$

Here $\mathcal G_N$ is a fixed finite collection of semiclassical slow graph and oscillator moment norms; coherent or Hermite packets and every finitely inserted family below have bounded norms. Terms where a cutoff is differentiated are supported away from that microlocal family and are $O(h^K)$ for arbitrarily large fixed $K$.

Unlike the exact global Sylvester graph of [second-order band dressing](second-order-band-dressing.md), $J_N$ has interior compact output support and finite fast realization. Its range on the localized inputs consists of smooth compactly supported physical vectors, so it lies in the actual full-space operator domain. Thus the first line of (15) is a Hilbert-space defect against $\mathbb H_h$ itself. An energy filter or a Dirichlet boundary comparison is not needed to give these particular vectors an operator domain. This is the finite-order extension of the finite-source domain argument in [local virtual band coefficient](local-virtual-band-coefficient.md#finite-complementary-realization).

For completeness, choose $T$ small enough that every broken principal trajectory of the six scalar levels, starting in the packet phase neighborhood and switching levels at arbitrary times in $[-T,T]$, remains in the larger chart and in a bounded momentum set. Such a common choice exists because the six vector fields are smooth and bounded on a compact neighborhood. The order-$h$ coefficient preserves occupations, and all interoccupation terms start at $h^2$. In the interaction picture, their localized generator is bounded $O(h)$. A Dyson expansion through any fixed number of switches, with a norm remainder $O(h^K)$ after sufficiently many switches, reduces collar localization to the six smooth scalar propagations with finite matrix internal transport. Their finite-time microlocal parametrices give arbitrarily high order tails outside the larger chart. This proves the cutoff condition used in (15) for the actual finite model, rather than substituting one scalar trajectory for the coupled system.

Actual full-space Duhamel therefore gives

$$
\boxed{
\sup_{|t|\le 2T}
\|e^{-it\mathbb H_h/h}J_Nf_h-J_Ne^{-itB_N/h}f_h\|
\le C_T h^N.
}
\tag{16}
$$

This is a comparison for explicitly prepared local packets. It is not an operator-norm comparison for arbitrary full-space BFSS states. At $N=4$ the error is $O(h^4)$ and the Gram error is $O(h^5)$, both below the $h^{7/2}$ remainder in (5). Exact normalization of each physical input changes it by $O(h^5)$.

## Preparation order

In the convention (12), construction through order $N$ has generator defect $O(h^{N+1})$. On a fixed interval, semiclassical Duhamel loses one power of $h$. Consequently a generic comparison accurate to $o(h^3)$ needs $N\ge4$. The existing second-order preparation gives only $O(h^2)$ and cannot be reused at the present precision. Third order on fixed time would give $O(h^3)$, which can alter the leading coefficient.

There is a weaker minimal-order alternative for a shrinking local interval. If $\rho=h^\gamma$ with $0<\gamma<1/2$, an order-three reconstruction has comparison error $O(h^{3+\gamma})$. It can therefore resolve the leading $h^3$ coefficient, though it does not by itself give the $O(h^{7/2})$ rate.

The retained endpoint correction must be counted separately. At fixed $\pm T$ divide the six levels into the short group $\{A,B,D\}$, the middle group $\{M_1,M_2\}$ and the singleton $P$. The gaps between these groups on the packet support are bounded below; all gaps within each group remain uninverted. The endpoint unitary has the form

$$
W_\pm=\exp\bigl(h^2S_{2,\pm}+h^3S_{3,\pm}\bigr).
\tag{17}
$$

The skew-Hermitian $S_2$ solves the endpoint off-group Sylvester equation for $b_2$. The coefficient $S_3$ includes $b_3$, the first Weyl derivative of $S_2$, and its commutator with the complete order-$h$ internal generator. All these terms are needed for a matched third-order endpoint identification. The residual endpoint error is $O(h^4)$.

Keeping only $S_2$ is insufficient in a generic fixed interval: a third-order direct off-group term has an integration-by-parts boundary contribution of size $h^3$. The pointwise selected-row zero does not eliminate every such boundary term after finite internal target rotation. The inclusion of $S_3$ removes it without modifying the resonant calculation.

If shrinking endpoints are preferred, the gap there is $\asymp\rho$. The conservative endpoint derivative bounds are

$$
S_2=O(\rho^{-1}),\qquad S_3=O(\rho^{-3}),
\qquad \text{next endpoint error}=O(h^4\rho^{-5}).
\tag{18}
$$

Each additional transport correction differentiates the previous inverse gap and divides by the gap once more. The momentum and packet derivatives obey the same bounds on the endpoint support; the expansion parameter is $h/\rho^2$. Endpoint masks may have derivatives $O(\rho^{-k})$, and these losses are included in (18); the packet width satisfies $\sqrt h/\rho\to0$. The exterior reconstruction and physical tube collar retain fixed supports, so their constants acquire no inverse power of $\rho$. Separated-support tails of the endpoint quantization can be made smaller than any prescribed power by increasing the fixed number of integrations by parts, since $h/\rho^2\to0$.

Thus order three in both the exterior reconstruction and retained endpoint identification already gives an $o(h^3)$ local result if $0<\gamma<1/5$. For example $\gamma=1/6$ balances $h^3\rho$ and $h^4\rho^{-5}$ at $h^{19/6}$. This is a sufficient minimal-order scheme, with the conservative norm remainder $O(h^{19/6})$. The fixed-time fourth-order scheme is simpler when retaining the sharper remainder in (5).

Neither scheme discards the lower-order terms in the physical reconstruction. In particular, specifying a normalized bare $D$ oscillator vector while omitting its order-$h$, order-$h^2$ or order-$h^3$ dressing is a different preparation.

## Resonant path

At first order the complete retained coefficient preserves every oriented-root total: a triangular cubic or three-root Yukawa has odd total change, and a rootwise quadratic changing occupation changes the total by two. The surviving rootwise number-preserving Cartan–root term and Berry compression stay inside one occupation. Hence the order-$h$ retained operator is occupation diagonal, with its full finite internal dynamics retained exactly.

The degree-four part of the order-$h^2$ coefficient can move precisely one neutral pair between two roots. Its possible interoccupation edges in (7) are

$$
A\!\leftrightarrow\!D,\quad A\!\leftrightarrow\!M_2,\quad
B\!\leftrightarrow\!D,\quad B\!\leftrightarrow\!M_1,\quad
D\!\leftrightarrow\!M_1,\quad D\!\leftrightarrow\!M_2,\quad
M_1\!\leftrightarrow\!M_2,\quad
M_1\!\leftrightarrow\!P,\quad M_2\!\leftrightarrow\!P.
\tag{19}
$$

Some decorated entries may vanish, but none of these levels is discarded. The short-to-short edges may be exactly resonant on the symmetric ray. Their propagation size on a fixed interval is at most $O(h)$; no inverse short-to-short gap is used.

Only two length-two paths from $D$ to $P$ occur:

$$
D\longrightarrow M_1\longrightarrow P,
\qquad D\longrightarrow M_2\longrightarrow P.
\tag{20}
$$

They have complete selected tensor row

$$
\langle p,(B_{PM_1}B_{M_1D}+B_{PM_2}B_{M_2D})\,\cdot\rangle
=\frac8{s_*^4}\langle d+\sqrt3e,\,\cdot\rangle.
\tag{21}
$$

This is the full decorated row proved in [complete equilateral transfer](complete-equilateral-transfer.md#completeness-of-the-product). It is not restricted to a bosonic incoming state. In particular, its fermionic $e$ contribution is essential for (2).

There is a further precision issue involving the direct third-order coefficient. Two separate accepted identities are used:

$$
\begin{aligned}
\langle p(b),b_j(b,\xi)\Pi_D\rangle&=0,
&&j=1,2,3,\quad\text{throughout the regular planar neighborhood},\\
\Pi_Pb_3(b_*,\xi_*)\Pi_D&=0,
&&\text{on the entire decorated block at the event}.
\end{aligned}
\tag{22}
$$

The first is the stronger selected-row result in [the complete coefficient](complete-equilateral-transfer.md#lower-order-exclusion); the second is [the complete equal-frequency third-order cancellation](higher-pair-crossing.md#spectator-lift), whose statement precedes that section. Both are needed. A selected pointwise zero alone would not control a rotating target bra.

To see the gain explicitly, remove diagonal scalar and internal propagation, and write the direct third-order selected amplitude in that interaction picture. The target internal row differs from its instantaneously continued $p$ row by $O(|t|)$, while the full direct block in the second line of (22) is $O(|t|+\sqrt h\langle y\rangle)$ on a width-$\sqrt h$ packet. The first line kills the unrotated row for every nearby shape. Thus the remaining coefficient is

$$
O\bigl(|t|(|t|+\sqrt h\langle y\rangle)\bigr)+O(h)
\tag{23}
$$

in a fixed weighted packet graph. The $O(h)$ allows the first Weyl-product correction in the moving row extraction. At $t=\sqrt h\tau$ this is $O(h\langle\tau,y\rangle^2)$. A simple-crossing integral of an order-$h^3$ Hamiltonian coefficient has prefactor $h^2\sqrt h$, so (23) makes the direct contribution $O(h^{7/2})$. There is no hidden order-$h^3$ path consisting of a third-order transfer and a first-order target internal rotation.

The remaining power count is as follows.

| Contribution | Size in the selected propagation |
| --- | --- |
| The two paths (20), each with two order-$h^2$ transfers | $h^3$ |
| One transverse, time, internal-transport or scalar-propagator correction to those paths | $O(h^{7/2})$ |
| Direct order-$h^3$ transfer with (22) and target rotation | $O(h^{7/2})$ |
| Direct order-$h^4$ transfer | $O(h^{7/2})$ |
| One extra short-to-short order-$h^2$ transfer before a path to $P$ | $O(h^4)$ or smaller |
| A two-action path with orders $h^2$ and $h^3$ | $O(h^4)$ |
| Three simple-crossing order-$h^2$ transfers | $O(h^{9/2})$ |
| Fourth-order physical reconstruction on fixed time | $O(h^4)$ |

This table uses exact diagonal internal propagation, not a smallness assertion for the order-$h$ internal Hamiltonian on fixed time. The local $\sqrt h$ variation of that propagation supplies the half-power in its second line. The two extra levels $A,B$ can first affect the selected row only after an additional pair transfer, so their retained dynamics cannot supply another order-$h^3$ route.

## Packet estimate

The event shape coordinates and gap differentials are

$$
c_1=-ae,\quad c_2=xe+zu,\quad c_3=ae,
\qquad d\delta_{12}=3\,da-dx-\sqrt3\,dz,
\quad d\delta_{23}=3\,da+dx-\sqrt3\,dz.
\tag{24}
$$

On the rescaled packet, the two leading phases are

$$
\exp i\left(\frac\alpha2\tau^2+b_i\tau\right),
\qquad b_{12}=3A-\sqrt3Z-X,\quad
b_{23}=3A-\sqrt3Z+X.
\tag{25}
$$

The principal scalar propagators must be kept when deriving (25). In their interaction picture the difference of principal potentials is $\alpha t+\sqrt h\,b_i+O(t^2+\sqrt h|t|+h\langle y\rangle^2)$. Integrating and dividing by $h$ gives (25), with the first correction of size $\sqrt h$ in the crossing layer. The branch force changes the rescaled momentum by an order-one amount there; that change is precisely encoded by the phase multiplication. Its displacement of the rescaled position is one half-power smaller. It is not valid to discard the scalar kinetic propagation before doing this calculation.

For fixed endpoints, use (17) to subtract the off-group boundary expansions through order three. On the remaining nonstationary region, repeated integration by parts uses only the two simple gaps, bounded away from zero there. The short-to-short interactions are left in the retained equation and bounded by their $O(h)$ integrated size. In the crossing region, stationary phase after $t=\sqrt h\tau$ is uniform in fixed Schwartz seminorms of $g$: the Hessian of the two-time phase is $\operatorname{diag}(\alpha,\alpha)$, and its linear parameters are (25). Polynomially growing offset errors are controlled by a fixed number of Schwartz moments. This proves the half-power error in the second line of the table, including the Taylor remainder of the scalar action.

The two time-ordering domains meet at the simultaneous crossing. Their leading tensors commute at the external degree needed to reach $p$, as proved in the coefficient note. Adding the two orders therefore gives the full two-time plane. The leading scalar integral is

$$
\frac{2\pi i h}{\alpha}
\exp\left[-\frac{i(b_{12}^2+b_{23}^2)}{2\alpha}\right].
\tag{26}
$$

Errors in replacing either ordered tensor by its common value are one half-power smaller, and the corresponding half-plane Fresnel integrals have bounded weighted packet norms. There is no missing factor of two from retaining only one of the paths (20). Combining (26), the two interaction factors $(-ih)^2$, and either one of the two equal tensor products in (21) gives exactly (5) for the finite model, with error $O(h^{7/2})$.

The selected-row bound (23), the higher-order bounds in the table, and the finite Dyson remainder control the entire local model rather than only the displayed second Born term. Equation (16) with $N=4$, matched endpoint extraction, and the Gram estimate then transfer that finite-model result to the actual full-space Hamiltonian.

## Physical Weyl saturation

The odd envelope repairs one disconnected normalizer component, but at equilateral shape there are additional root permutations. Position-space disjointness of the three long-root charts is unavailable there. The nonzero crossing speed supplies the missing separation in phase space.

On the symmetric ray the three root-length velocities are

$$
(\dot r_{12},\dot r_{23},\dot r_{13})
=(\dot r,\dot r,\dot s),\qquad
2(\dot s-\dot r)=\alpha\ne0.
\tag{27}
$$

Thus the configuration stabilizer is enlarged at the equilateral point, but its incoming phase-point stabilizer inside the Weyl normalizer is only the twofold subgroup exchanging the equal short roots. The three cosets have distinct shape momenta. Their separation is fixed and nonzero for fixed $v$. Two coherent or Hermite packets centered on different such momenta have $O(h^K)$ inner product for every fixed $K$, including after any fixed finite number of graph insertions: in local shape coordinates this is integration by parts against the nonzero carrier-momentum difference. A sufficiently short common interval preserves the separation of the three microlocal neighborhoods.

The remaining twofold action sends $X$ to $-X$ and fixes the central shape momentum. The established body coefficient of the selected $\sigma=(6,0,0)$ copy has the opposite normalizer sign from its angular embedding. The actual source $\beta$ has this same compensated character: its splitting and Yukawa construction is equivariant, and the symmetric internal transport preserves it. Therefore (3) imposes the twofold physical condition exactly. The phase (4) is even in $X$, so the output has the same repaired condition.

Here is the fixed-type normalization. Let $i_\psi:V_\sigma\to\mathcal F_D$ be the isometric $H=\operatorname{Spin}(7)$ embedding determined by the normalized highest vector $\psi_v$, and let $I:V_\sigma\to V_\Lambda$ be the accepted isometric angular embedding. Set

$$
T_\psi=d_\sigma^{-1/2}i_\psi I^*,
\qquad d_\sigma=714,
\qquad \|T_\psi\|_{\mathrm{HS}}=1.
\tag{28}
$$

Use the analogous $T_p$ in the target. If $q$ denotes shape and $d\mu=J(q)dq\,dg_H$, with invariant orbit measure normalized to one, the local lift of a multiplicity coefficient $F_h(q)$ is

$$
(\mathcal A_h v)(q,gH)
=\sqrt{d_\Lambda}\,J(q)^{-1/2}
U(g)F_h(q)D_\Lambda(g)^{-1}v.
\tag{29}
$$

For $F_h=f_hT_\psi$ of Hilbert–Schmidt norm one in $L^2(dq)$, Schur orthogonality gives $\mathcal A_h^*\mathcal A_h=1$. This is the same direct multiplicity normalization as [the fixed-type contact packet](fixed-type-crossing-packet.md#normalized-multiplicity), now on a regular noncollinear orbit. There is no division by a shrinking compact-group projection norm. Equivariance makes the complete selected row (21) act on (28) with precisely the scalar $8\langle d+\sqrt3e,\psi_v\rangle/s_*^4$.

Finally sum the three physical Weyl translates of this twofold-compatible seed and multiply by $1/\sqrt3$ on the labeled cover. Their cross terms are $O(h^K)$ for every fixed $K$ by the phase-space separation just proved. Exact renormalization changes the packet by $O(h^\infty)$. The corresponding output measurement is the Weyl sum of the three translated selected rows; their norms add with the same factor, preserving (6). This implements every equilateral Weyl component and leaves the ordinary type unchanged. The known physical conjugation sign is preserved because the source, root construction, scalar envelope, and Weyl action have the same equivariance as in the accepted fixed-type packet.

Choose the metric connection, cutoffs and finite symbol recursion equivariantly. The equations (13)–(14) are covariant and their off-cluster solution is unique after fixing the retained gauge. Hence the reconstruction, endpoint preparation and output extraction preserve gauge equivariance, Weyl compatibility, $\Lambda$, and conjugation sign. Applying the actual Hamiltonian preserves the same symmetries exactly.

## Scope

The new result supplies a constructive high-order regular-tube comparison for the specified prepared local input, the minimum generic preparation order, the full retained path count, and a physical equilateral Weyl packet without a small normalization loss. Together with the accepted finite coefficients it yields (5)–(6). Its fourth-order symbols are defined by the recursion; no explicit fourth-order transfer coefficient is needed because its possible contribution is inside the $h^{7/2}$ remainder.

The hypotheses are fixed regular geometry, a fixed sufficiently short local time, fixed sufficiently large $v$, the canonical selected coefficients and cancellations (21)–(22), and the stated reconstructed preparation. Constants are not claimed uniform in a collision limit, $v\to\infty$ simultaneously with $h\to0$, a growing occupation cutoff, or long time.

The note does not identify the entire physical output of the earlier contact passage with (1), propagate the selected four-long output to an asymptotic escaping channel, or exclude cancellation with other components of an unprepared full source. It proves no radiation width or BFSS point-spectrum statement. Those tasks require further coherent matching and global propagation.
