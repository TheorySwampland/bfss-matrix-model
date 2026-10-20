# SU(4) positive threshold resolvent

Date: 2026-10-20. Batch: 056. Status: the actual binary opening source now has a five-half-power weighted form gain for both $3+1$ and $2+2$, including inherited child eigenvalues and actual child ground states. The opposite slow slot retains the complete child continuum. This is the first opening block needed for a threshold return construction; it is not a full SU(4) threshold limiting absorption principle. These deductions await independent review. The unit [entry](../ENTRY.md) was read in full. The forum is closed and there is no partner unit.

## Result

Write $H=H_4$. In a physical binary product chart let

$$
h_{31}=H_3,\qquad
h_{22}=H_2^{(1)}\otimes1+1\otimes H_2^{(2)},\qquad
K_a=h_a+T_y,\qquad T_y=-\frac12\Delta_y,\quad y\in\mathbb R^9.
\tag{1}
$$

Fix an actual point energy $\tau>0$ of $h_a$, and retain its entire internal eigenspace

$$
\mathscr E_{a,\tau}=\operatorname{Ran}\pi_{a,\tau},
\qquad
\pi_{a,\tau}=\mathbf1_{\{\tau\}}(h_a).
\tag{2}
$$

For $22$ this means

$$
\pi_{22,\tau}
=\sum_{\substack{e_1,e_2\in\sigma_{\rm p}(H_2)\\e_1+e_2=\tau}}
\pi_{2,e_1}\otimes\pi_{2,e_2},
\tag{3}
$$

with the actual graded equal-block exchange imposed. A zero factor in (3) is included only when $\ker H_2$ is nonzero. A continuous child band is not a term in this point projection. The finite point multiplicity and ground-space finiteness make (2) finite dimensional.

There is a normalized physical cut opening embedding $I_{a,\tau}$ and a fast-only dressed column $J_{a,\tau}^{\rm d}(z)$ on a sufficiently distant binary exterior, with $z$ in a fixed bounded complex neighborhood of $\tau$, such that

$$
\begin{aligned}
I_{a,\tau}^*I_{a,\tau}
&=I_{\mathscr E_{a,\tau}},\\
I_{a,\tau}^*J_{a,\tau}^{\rm d}(z)
&=J_{a,\tau}^{\rm d}(\bar z)^*I_{a,\tau}
=I_{\mathscr E_{a,\tau}},\\
(H-z)J_{a,\tau}^{\rm d}(z)
&=I_{a,\tau}(\tau+T_y-z)+\mathcal E_{a,\tau}(z).
\end{aligned}
\tag{4}
$$

The last identity is a physical form identity on the exterior. Its true inner conormal source, or the compact collar source after a smooth inner recut, is retained.

Put $r=\langle y\rangle$, $\rho=\langle X\rangle$, and use the physical charge graph

$$
\mathcal D_b=\{u:\rho^bu\in D(Q)\},\qquad
\mathcal Y_b=(\mathcal D_{-b})^*,\qquad
\mathcal X_b^{a,\tau}=\{f:r^bf\in H^1_y(\mathscr E_{a,\tau})\}.
\tag{5}
$$

For every fixed finite interval of real weights, the actual source satisfies

$$
\boxed{
\mathcal E_{a,\tau}(z):
\mathcal X_b^{a,\tau}\longrightarrow\mathcal Y_{b+5/2}.
}
\tag{6}
$$

The cut output has $\rho\asymp r$. The estimate includes arbitrary physical output tests in (5), rather than only opening-to-opening tests. Its near-diagonal far-tail form is

$$
\boxed{
|\langle v,\mathcal E_{a,\tau}(z)f\rangle|
\le C R^{s+t-5/2}
\|v\|_{\mathcal D_{-t}}\,
\|f\|_{\mathcal X_{-s}^{a,\tau}},
\qquad s+t<\frac52,
}
\tag{7}
$$

when the relevant input and output are beyond radius $R$. Separated radial pieces have faster decay. In particular the ordinary threshold weight $1<s<5/4$ is compatible with a regular-reference weight $1/2<t<1$; an opening-to-opening pairing admits $2s<5/2$.

The constants concern the fixed threshold, tube, cutoffs, and energy neighborhood. There is no angular cutoff, child-energy truncation in the opposite slot, or uniform growing-energy assertion.

## Finite child moment and exact cut

Let $\beta=\langle B\rangle$ for $31$ and $\beta=(1+|B_1|^2+|B_2|^2)^{1/2}$ for $22$. The [SU(3) all-label decay](su3-all-label-polynomial-decay.md), [positive SU(2) decay](su2-positive-eigenfunction-decay.md), and [zero-mode moment](zero-mode-moment.md) give

$$
\|\beta^q\pi_{a,\tau}\|<\infty,\qquad 0\le q<\frac52.
\tag{8}
$$

For $22$, the elementary bound $\beta^q\le C_q(\langle B_1\rangle^q+\langle B_2\rangle^q)$ proves this on every tensor summand, and there are finitely many summands. The positive $22$ factors are Schwartz; no Schwartz claim is made for a ground factor or for an inherited-threshold $31$ eigenvector.

Every complete eigenspace reduces the individual child charges. Their restrictions are bounded because their squares are the fixed child energy. Thus (8) also holds on the full finite child-charge orbit. The scalar product rule

$$
Q_{\rm child}(\beta^q\phi)
=\beta^qQ_{\rm child}\phi+[Q_{\rm child},\beta^q]\phi
\tag{9}
$$

then gives the needed weighted first charge graphs, by bounded truncation and closure. No separate unweighted physical kinetic estimate or higher child differential word is used.

Take a real cutoff $\vartheta(B/r)$ supported in a strictly narrower relative cone than the fast inverse below. It equals one near the child origin. On the finite internal space set

$$
\begin{aligned}
G_\tau(y)&=\pi_{a,\tau}\vartheta(B/r)^2\pi_{a,\tau},\\
T_\tau(y)&=\vartheta(B/r)\pi_{a,\tau}G_\tau(y)^{-1/2},\\
I_{a,\tau}&=JT_\tau,
\end{aligned}
\tag{10}
$$

where $J$ is the actual covariant fast embedding with exact density and compact fast cutoff. For a fixed $q<5/2$,

$$
\|G_\tau-1\|\le C_qr^{-2q},\qquad
\|\partial_y^\alpha(G_\tau-1)\|
\le C_{q,\alpha}r^{-2q-|\alpha|}
\quad(|\alpha|\ge1).
\tag{11}
$$

Indeed each derivative is supported where $\beta\asymp r$ and costs $r^{-|\alpha|}$; the two finite child slots each contribute the tail $r^{-q}$. The same finite-order bounds hold for the inverse square root after increasing the fixed inner radius. Hence $T_\tau^*T_\tau=1$ exactly.

The internal charge need not commute with $G_\tau$. Its actual commutator is

$$
[S_{\tau,\alpha}^{\rm int},G_\tau]
=\pi_{a,\tau}[S_\alpha^{\rm int},\vartheta^2]\pi_{a,\tau}
=O(r^{-1-2q}).
$$

Both finite child slots again supply their tail. Finite-dimensional functional calculus gives the same bound for its commutator with $G_\tau^{-1/2}$. These terms are retained in the charge product rule below.

The construction uses the covariant opening channel with its actual gauge, rotation, and graded exchange identifications. Compatible angular charts describe the same opening field. They are not independent channel copies with uncancelled angular cutoff derivatives; such derivatives alone would have only one inverse radial power.

For the complete product charge $S^2=K_a$, the scalar commutator gives

$$
\|[S,\vartheta]\pi_{a,\tau}\|
+\|\pi_{a,\tau}[S,\vartheta]\|
\le C_q r^{-1-q}.
\tag{12}
$$

The adjoint term is estimated with the finite child vector in the bra, so the opposite input remains arbitrary. The same reasoning on the finite charge orbit, together with the outer product rule, yields the form-dual Hamiltonian neck bound

$$
\boxed{
K_aT_\tau-T_\tau(\tau+T_y):
H^1_y(\mathscr E_{a,\tau})
\longrightarrow\mathcal V_{K_a}^*
\quad\text{with annular norm }O(R^{-1-q}).
}
\tag{13}
$$

Here $\mathcal V_{K_a}$ is the full slow charge form space. One can avoid any presumed charge intertwining of the Gram factor by using the exact Hamiltonian identity

$$
h_aT_\tau-T_\tau\tau
=[h_a,\vartheta]\pi_{a,\tau}G_\tau^{-1/2}.
$$

It holds because the range of $\pi_{a,\tau}G_\tau^{-1/2}$ lies in the $\tau$ eigenspace. Squaring the child charge expresses the right side as a form: one term pairs the charge of the arbitrary test with $[Q_{\rm child},\vartheta]\pi_{a,\tau}G_\tau^{-1/2}f$; the other pairs the test with $[Q_{\rm child},\vartheta]Q_{\rm child}\pi_{a,\tau}G_\tau^{-1/2}f$. Both are bounded by (12) on the finite charge orbit. The outer kinetic commutator has at most one outer derivative, and its Gram derivatives from (11) are smaller. Thus (13) does not differentiate an uncontrolled Cartesian child derivative or assume that $G_\tau$ commutes with an individual charge.

Choose once and for all

$$
\frac32<q<\frac52.
\tag{14}
$$

Then the neck has strictly more than $5/2$ powers. Its finite child moments suffice for (6), even at an inherited child threshold.

## Actual fast inverse

The fixed-rank [complement and Schur construction](fixed-rank-complement-schur.md), at the undeformed operator, supplies the physical minimal form on a fixed-width tube over the whole binary child cone. With $P_f=JJ^*$ and $Q_f=1-P_f$, its complementary form obeys

$$
q_H[w]\ge c\|r^{1/2}w\|^2,\qquad
w\in Q_fD(Q).
\tag{15}
$$

The projection acts pointwise in all slow coordinates and preserves the minimal physical form domain. It removes only the fast vacuum. In particular $Q_f$ is not the complement of (2); no gap is assigned to the internal continuous spectrum.

Let $D_f$ be this closed complementary form compression. For a fixed bounded neighborhood of $\tau$ and sufficiently large inner radius,

$$
R_f(z)=(D_f-z)^{-1}:\mathcal D_f^*\longrightarrow\mathcal D_f
\tag{16}
$$

is holomorphic and coercive. On an $r\asymp R$ annulus its Hilbert inverse is $O(R^{-1})$. Scalar slow weights commute with $P_f$. A fast collar weight chosen constant on the full kernel of $P_f$ also commutes with it. The physical scalar conjugation identity

$$
\operatorname{Re}(q_H-z)(e^{-\varphi}w,e^\varphi w)
=q_H[w]-\operatorname{Re}z\|w\|^2
-\frac12\|d\varphi\,w\|^2
\tag{17}
$$

gives every fixed polynomial slow weight and the separated-support estimates used below.

There is a geometric qualification in applying the older annular Schur lemma. The actual normal tube has fixed fast width $|Y|<K$. A nested fast collar therefore has gradient $O(1)$, not $O(R^{-1})$. If $C=Q_fQQ_f$ is the minimal complementary charge and $v\in\ker C^*$, the local graph identity and gap give

$$
\|\xi_jv\|
\le CR^{-1/2}\|[C,\xi_j]v\|
\le C_NR^{-1/2}\|\xi_{j+1}v\|.
\tag{18}
$$

Any prescribed finite number of nested fixed-width collars is available. Thus their iteration still gives $C_NR^{-N/2}$ suppression for an interior source, which is enough for every fixed polynomial rate needed here. Slow collars retain their stronger $O(R^{-1})$ gradient. Equivalently, (17) with gradients of order $\sqrt R$ on a far annulus gives exponential suppression across a fixed fast collar. No macroscopic width is assigned to that collar.

## Mixed Schur calculation

The actual retained and complementary charge estimates are now available on the full slow form graph from [fixed-rank retained supercharge](fixed-rank-retained-supercharge.md). Write on a far annulus

$$
Q=
\begin{pmatrix}A&U\\B&C\end{pmatrix},
\qquad
m(u)=\bigl(q_{K_a}[u]+\|u\|^2\bigr)^{1/2}.
\tag{19}
$$

They give

$$
\begin{aligned}
\|(A-S)u\|&\le CR^{-3}m(u)+CR^{-5/2}\|u\|,\\
\|Bu\|&\le CR^{-3/2}m(u)+CR^{-1}\|u\|,\\
\|Uw\|&\le C\bigl(R^{-3/2}\|Qw\|+R^{-1}\|w\|\bigr).
\end{aligned}
\tag{20}
$$

The fixed-rank normal calculation retains the physical Gauss and density terms and every child variable. In particular (20) is not restricted to a high ordinary sector.

For real $E$ in the fixed neighborhood let $R_E=(D_f-E)^{-1}$ on an enlarged annulus and set

$$
\mathsf T_E=(UR_E^{1/2})^*,\qquad
\mathsf V_E=(CR_E^{1/2})^*,\qquad
t_u=\mathsf T_EAu.
\tag{21}
$$

The charge graph argument in [local Schur comparison](threshold-local-schur-comparison.md) gives

$$
\|\mathsf T_E\|\le CR^{-3/2},\qquad
\mathsf V_E^*\mathsf V_E=1-\Pi_{\rm bd}+O(R^{-1}),
\tag{22}
$$

where $\Pi_{\rm bd}$ projects onto $\ker C^*$. For an interior opening input $v=T_\tau f$, (18) supplies

$$
\|\Pi_{\rm bd}Bv\|\le C_NR^{-N/2}\|Bv\|.
\tag{23}
$$

This is the only slot that needs interior support.

Let $V_f(E)$ be the exact fast Schur form minus $K_a-E$. Its mixed form is

$$
\begin{aligned}
V_f(E)(u,v)
={}&\langle Au,Av\rangle-\langle Su,Sv\rangle
-\langle t_u,t_v\rangle\\
&-\langle t_u,\mathsf V_EBv\rangle
-\langle\mathsf V_EBu,t_v\rangle\\
&+\langle Bu,(1-\mathsf V_E^*\mathsf V_E)Bv\rangle.
\end{aligned}
\tag{24}
$$

Here $u$ is any vector in the full slow form domain. It need not have point-child support, an angular restriction, or support away from the larger tube boundary. From (20)--(23),

$$
\|t_u\|\le CR^{-3/2}m(u),\qquad
\|Bu\|\le CR^{-1}m(u),\qquad
m(T_\tau f)\le C_\tau\|f\|_{H^1_y}.
\tag{25}
$$

The two mixed $\mathsf T_E$--$\mathsf V_E$ terms in (24) have size $R^{-5/2}$. The near-isometry remainder has size $R^{-3}$, apart from (23), which is smaller after choosing $N$. The retained difference has the first bound in (20). Consequently

$$
\boxed{
|V_f(E)(u,T_\tau f)|
\le CR^{-5/2}m(u)\|f\|_{H^1_y}.
}
\tag{26}
$$

This proves the required one-leg estimate directly. It is not obtained by polarizing a diagonal bound that imposed interior support on both legs.

If $b_\tau f$ denotes the actual off-diagonal Hamiltonian form source

$$
(b_\tau f)(w)=q_H(w,I_{a,\tau}f),\qquad w\in\mathcal D_f,
\tag{27}
$$

the same bounded factors give

$$
\|R_f(z)b_\tau f\|\le CR^{-3/2}\|f\|_{H^1_y},\qquad
\|QR_f(z)b_\tau f\|\le CR^{-1}\|f\|_{H^1_y}.
\tag{28}
$$

The complex resolvent identity changes (24) by a mixed pairing of two such Hilbert responses, hence by $O(|z-E|R^{-3})$. Thus (26) holds throughout the fixed complex neighborhood.

## Dressed source and weight

Choose $\theta_{\rm out}$ equal to one near the entire kernel of $I_{a,\tau}$ and its required derivatives, with compact fast support and a padded internal cone. It vanishes before the enlarged transverse boundary and commutes with $P_f$. Define

$$
J_{a,\tau}^{\rm d}(z)
=I_{a,\tau}-\theta_{\rm out}R_f(z)b_\tau.
\tag{29}
$$

Fast orthogonality proves the second line of (4). Completing the exact form square gives

$$
\begin{aligned}
\mathcal E_{a,\tau}(z)
={}&\theta_{\rm out}J V_f(z)T_\tau\\
&+\theta_{\rm out}J
\bigl(K_aT_\tau-T_\tau(\tau+T_y)\bigr)\\
&-[H,\theta_{\rm out}]R_f(z)b_\tau .
\end{aligned}
\tag{30}
$$

The last line is retained in its form-dual sense. Its first-order factors are $[Q,\theta_{\rm out}]$, and (17)--(18) control the response on their separated supports. Their fixed fast derivatives cause no lost power because the response there is smaller than every prescribed power. The second line has gain $1+q>5/2$ by (13)--(14).

Use the single exterior inverse (16), not a list of unrelated annular minimizers. Its comparison with a padded annular inverse has separated radial and transverse cutoff sources. Equation (17) makes the error smaller than any prescribed power on the interior input in (27). The same estimate controls separated annular blocks directly. Weighted dyadic summation of (26), (28), and (30) therefore proves (6). The true inner interface is fixed; after a smooth recut its physical support is compact and it has the required bounded source maps at every fixed weight. No smallness is assigned to its constant.

For later return normalization, take $\gamma>0$ and restrict the neighborhood so that $\operatorname{Re}(\gamma-(z-\tau))>\gamma/2$. Set

$$
D(z)=T_y+\gamma-(z-\tau),\qquad
P(z)=J_{a,\tau}^{\rm d}(z)D(z)^{-1/2},\qquad
F(z)=\mathcal E_{a,\tau}(z)D(z)^{-1/2}.
\tag{31}
$$

Massive free functional calculus and (6), (28) yield the genuine order-zero maps

$$
\boxed{
P(z):L^2_b\longrightarrow\mathcal D_b,\qquad
F(z):L^2_b\longrightarrow\mathcal Y_{b+5/2}.
}
\tag{32}
$$

This normalization removes the opening derivative order before a future Fredholm argument. It does not assert that a regular reference resolvent or a complete coupled return has already been constructed.

## Complete product inverse

There is no unresolved free-product bound hidden in this source statement. For either complete internal operator $h_a$ in (1), with no internal spectral projection, the nine-dimensional [critical free estimate](su3-positive-threshold-endpoint.md#free-endpoint-with-an-improved-source) and the spectral theorem give

$$
\sup_{\operatorname{Im}z\ne0}
\|r^{-1}(h_a+T_y-z)^{-1}r^{-1}\|
\le\frac1{\sqrt3}.
$$

Indeed the center weight commutes with $h_a$, so this is the direct integral of the uniform free estimate at $z-\lambda$. If $\rho_a=(1+|B|^2+|y|^2)^{1/2}$, multiplication by $\rho_a^{-1}r$ is a contraction, and the same bound holds with $\rho_a^{-1}$ at both ends. Every child continuum, atom, and nested threshold is retained. In particular the product bound itself requires no point subtraction.

For $s>1$ these product resolvents are norm continuous from each physical half-plane on compact energy intervals with weights $\rho_a^{-s}$. To verify uniformity in the internal spectral parameter, first restrict $\lambda$ to a compact interval and use uniform continuity of the center-weighted free boundary family there. The remaining large positive $\lambda$ tail is $O((\lambda-\sup\operatorname{Re}z)^{-1})$ in Hilbert norm. Multiplication by $\rho_a^{-s}r^s$ transfers this uniform limit to the total weight.

The total-weight product inverse is also compact. Choose $1<s_0<s$. The estimate at $s_0$ makes truncation errors at either total-radius end $O(R^{-(s-s_0)})$. On the doubly truncated block, the distributional equation for the actual elliptic product Hamiltonian supplies local $H^2$ bounds; local Rellich compactness applies. This argument does not declare the center-weighted direct integral compact when the child remains untruncated.

These are exact model statements. Transferring them to the physical SU(4) resolvent still requires the actual interface and source construction, with sufficient decay and its true kernel handled.

## Remaining threshold step

There are three specific boundaries to the result.

First, a finite point-opening penalty does not by itself make the SU(4) reference regular at every inherited threshold. The [complete product current](su4-nonthreshold-product-current.md) has lower continuous-$31$ speed

$$
g_3(\lambda)+2(E-\lambda),\qquad
g_3(\lambda)=0\ \text{on the SU(2) threshold list}.
\tag{33}
$$

At $E=\tau$ in that list, this lower bound has no positive minimum. The physical refined model includes

$$
H_2+T_x+T_y,\qquad x,y\in\mathbb R^9,
\tag{34}
$$

with $H_2=\tau$ and both free energies approaching zero. Removing $\pi_{3,\tau}$ does not remove this continuous $31$ mechanism. Likewise a $22$ edge $\tau=e+0$ retains $\pi_{2,e}\otimes P_{\rm c}(H_2)$ at child energy approaching zero after (3) is removed. The [SU(2) zero resolvent](su2-zero-resolvent.md) supplies a threshold-weight estimate there, not a uniformly positive ordinary speed. A complete return must include these inherited $211$ openings and their actual matched overlap. Neither a total-energy nonthreshold assertion for a child nor a positive gap on its full point complement is valid.

Second, (32) alone is insufficient for the kernel bootstrap used in the [SU(3) threshold resolvent](su3-positive-threshold-continuous-resolvent.md). Even if a fixed regular reference $G(z):\mathcal Y_t\to\mathcal D_{-t}$, $t>1/2$, were already available, the five-half-power source gives the return improvement

$$
V:L^2_a\longrightarrow L^2_{\min\{a+5/2,\,5/2-t\}}.
\tag{35}
$$

The zero-energy Newton inverse loses two powers. Its bootstrap ceiling from this bound is

$$
a'<\frac12-t<0.
\tag{36}
$$

Thus this direct bootstrap and compactness alone would not identify the kernel with physical $L^2$ eigenvectors. A low-momentum source gain $\nu>2+t$ is sufficient to move that ceiling above zero; the SU(3) construction proved $\nu=3$ by an actual finite normal-jet cancellation. Better child-tail bounds in (13) do not improve the bulk $R^{-5/2}$ terms in (24). An SU(4) version of that particular route needs its own complete coefficient and child-word estimate. In particular a finite inherited-threshold SU(3) eigenspace is not a Schwartz source class. This is not a necessity claim: a separate optical argument before the opening has reached $L^2$ could potentially replace the stronger source estimate, but its weighted pairings and physical reference hypotheses are not proved here.

Third, write the true parent projection as

$$
\Pi_{4,\tau}=\mathbf1_{\{\tau\}}(H_4).
\tag{37}
$$

Its rank is finite by the [SU(4) first-moment theorem](su4-global-current-first-moment.md). The proved parent moment is only $\rho^{1/2}\operatorname{Ran}\Pi_{4,\tau}\subset L^2$. This does not justify boundedness of that projection on $\mathcal H_{\pm s}$ for $s>1$, nor passage of physical orthogonality through a limit in $\mathcal H_{-s}$. The [nonthreshold domain and point-removal theorem](su4-nonthreshold-point-removal.md) does not cover $\tau$ at a cluster threshold. Kernel identification and stronger parent moments, or another actual threshold point-removal argument, remain necessary.

The new result is (6)--(7) and its normalized form (32), proved for the actual binary source with the complete opposite child spectrum. No full physical reduced resolvent, endpoint $s=1$ bound, threshold eigenvector exclusion, or positive eigenvalue existence statement follows yet.
