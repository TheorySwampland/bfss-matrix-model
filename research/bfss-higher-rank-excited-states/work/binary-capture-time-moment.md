# Binary capture time moment

Date: 2026-10-16. Batch: 048. Status: an actual improvement of the source-capture and physical-collar errors in the fifth-order binary comparison. Their first time moment is now bounded with the same $h^6$ factor. The last retained dynamical remainder is a separate term and is not improved by this argument. The unit [ENTRY](../ENTRY.md) was reread in full.

The old capture interpolation combined $h^{i+2}R^{-2}$ with an absolute $h^{i+18}$ tail and produced $h^{i+6}R^{-3/2}$. That weakening is unnecessary after using the uniform common-form norm established in [binary Sylvester locality](binary-sylvester-locality.md). The external intercept calculus gains inverse powers of $R$ as well as powers of $h$.

## Result and preparation

Use the actual maps, four captured source births, exact child and nested fixed margins of [the fifth-order comparison](binary-fifth-order-comparison.md). Put $R_t=1+t$, and keep the fixed large speed in the constants. For every prescribed finite $P$, their source cutoffs can be chosen so that the discarded part of the $i$th source obeys

$$
\boxed{
\|\varepsilon_{i,\mathrm{cut}}(t)\|
\le C_P h^{i+6}R_t^{-P},
\qquad 0\le i\le3.
}
\tag{1}
$$

The physical zero-extension, neighboring-box and cutoff-commutator errors have the same conclusion after summing the finite reconstruction family. In particular, taking $P=3$ gives the physical capture error $\mathcal E_{\mathrm{cap},h}$ the bounds

$$
\boxed{
\|\mathcal E_{\mathrm{cap},h}(t)\|\le Ch^6R_t^{-3},
\qquad
\int_0^\infty(1+t)\|\mathcal E_{\mathrm{cap},h}(t)\|\,dt\le Ch^6.
}
\tag{2}
$$

Use the explicit initial preparation already allowed in the comparison: a compact physical child-position and outer-position prefilter, followed by the fixed exact smooth child-energy and outer-momentum filters. Finite joint child/outer/Clifford correlations and the physical ordinary type and sign remain. The matched interface construction explicitly restores compact prefilter support and these filters. Each later source is also kept in this explicit range class before it is propagated.

The statement does not promote a merely unweighted $O(h^N)$ initial remainder to a decaying tail. If an initial coefficient is supplied only modulo such a remainder, that remainder needs its own weighted capture estimate or must be included in the preparation change. The published fifth-order interface already chooses its captured $f_h$ using compact prefilter restoration and exact smooth filters; its recorded $O(h^5)$ comparison with the regular detector is unchanged. No improved energy regularity of that initial interface error is asserted here. No increasingly narrow energy window or $h$-dependent capture speed is required.

## Uniform form instead of the shifted kinetic norm

On each moving interval the actual box has radius comparable to $R$. Keep the physical generator, exact covariant fast line and transported splitting of the existing construction:

$$
H=\begin{pmatrix}K+E&C^*\\ C&D\end{pmatrix},
\qquad D\ge cR,
\qquad N=H+c_*\ge1.
\tag{3}
$$

The accepted block estimates give uniform form equivalence

$$
N\asymp (K+1)\oplus D.
\tag{4}
$$

For every required finite multi-index of external-center derivatives, the same differentiated contracted coefficients used in the fifth-order construction satisfy

$$
\|N^{-1/2}(\partial_y^\alpha H)N^{-1/2}\|
\le C_\alpha R^{-|\alpha|},
\qquad |\alpha|\ge1.
\tag{5}
$$

Here derivatives are taken with the child coordinate and the common box coordinate fixed. This is the external-parameter estimate of the previous construction, applied in the finitely many coordinate directions rather than only the direction of the chosen velocity. Its proof differentiates the contracted covariant residual and the fast coefficient family. It keeps the child-commutator factor in the terms vanishing on commuting child tuples. It does not differentiate the child quartic potential or commute $p_B$ with $A_h$. The fast section has the needed finite external derivatives and moments. A fixed finite enlargement of those derivative orders is permitted by the same proof.

The physical kinetic graph still has the necessary loss

$$
\|p_{\rm phys}N^{-1/2}\|\le C\sqrt R.
\tag{6}
$$

This loss will be retained. In contrast, a common-form resolvent uses $N$, not $H+c+CR$:

$$
\|N^{1/2}(H-z)^{-1}\|
+\|N^{1/2}(H-z)^{-1}N^{1/2}\|
\le C_z,
\tag{7}
$$

where $C_z$ has a fixed finite inverse power of $|\operatorname{Im}z|$ on a bounded spectral strip and is independent of $R$. Formula (7) follows directly from $N=H+c_*$. The earlier external localization estimate used the larger shifted kinetic norm; its extra resolvent factor of $R$ removed the inverse-$R$ gain from (5). That loss is avoided in (7) without improving or discarding (6).

## External phase commutator

In a fixed outer patch put

$$
a_t=\frac{y-(T_0+t)p_y}{R_t},
\qquad \epsilon_R=\frac h{\sqrt R}.
\tag{8}
$$

The components of $a_t$ commute with one another. The physical and retained versions use the same external coordinate and momentum, with the exact change of frame applied in both slots. A component's unitary group translates $y$ by $O(h)$ per unit parameter and shifts $p_y$ by $O(h/R)$. Thus it acts only in the external variable.

For the first commutator, the multiplication-$y/R$ part of $[H,a_t]$ is bounded in common forms by $Ch/\sqrt R$, using (6). The translation part is bounded by $Ch/R$, using (5) and $(T_0+t)/R_t=O(1)$. Therefore

$$
\|N^{-1/2}[H,a_{t,j}]N^{-1/2}\|
\le C\epsilon_R.
\tag{9}
$$

Every finite iterated external phase commutator has the corresponding bound

$$
\boxed{
\|N^{-1/2}\operatorname{ad}_{a_t}^{\alpha}
\operatorname{ad}_{p_y}^{\beta}H\,N^{-1/2}\|
\le C_{\alpha,\beta}\epsilon_R^{|\alpha|+|\beta|}
}
\tag{10}
$$

for positive total order. To verify the powers, use the exact second-order kinetic expression. External translations contribute $h\partial_y$, and momentum shifts contribute $(h/R)\partial_{p_y}$. There are at most two momentum derivatives. Terms without a momentum derivative use (5). A term with one momentum derivative has at most the factor $\sqrt R$ from (6); at total order $m$ its bound is $Ch^mR^{-m+1/2}\le C\epsilon_R^m$. Terms with two momentum derivatives have no kinetic-graph loss and are smaller. The coefficients and finite-rank fast kernels have the same finite external derivative bounds. Commutators with $p_y$ alone are stronger, with gain $h/R$ per coefficient derivative; (10) uses a common weaker scale for all terms.

For the retained $K=A_h+p_y^2/2$, these calculations are exact and simpler: the child commutes with every generator in (8), and only the quadratic external kinetic term contributes. The mixed commutator of the inclusion $I$ gains $h/R$ because its external parameter derivative is $O(R^{-1})$ in the required fast graphs. The Kato transform and the covariant time derivative obey the same bounds. A time derivative of $a_t$ introduces only $-p_y/R_t-a_t/R_t$, so the finite mixed time/phase calculus retains an additional factor $R^{-1}$ per external time derivative rather than losing decay.

No literal translation invariance of a Dirichlet operator domain is used in (9)--(10). Insert inner and outer base cutoffs with a fixed buffer of size $R$ first. Compare the original and translated actual boxes on their common interior using the geometric resolvent identity of [Sylvester locality](binary-sylvester-locality.md#physical-localization). Its boundary terms are separated-base-collar errors. Those errors and their required finite form derivatives have arbitrarily high powers of $h/\sqrt R$ by the already proved base calculus. The translated coefficients on the common interior are exactly the external families in (5). For Fourier representations of smooth phase cutoffs, restrict first to translation parameters of size at most $cR/h$; larger parameters contribute an arbitrarily high power of $h/R$ from the cutoff's Schwartz Fourier tail. This supplies (10) for the properly localized actual expressions without asserting that $p_y$ preserves a Dirichlet domain.

## Filter and contour closure

At a nonreal spectral parameter the resolvent commutator identity inserts the forms in (10) between the uniformly bounded weighted resolvents (7). An $m$th commutator is a finite sum over partitions of its $m$ generators, so each term carries $\epsilon_R^m$. Almost-analytic integration of sufficiently high finite order gives

$$
\|\operatorname{ad}_{a_t}^{\alpha}
\operatorname{ad}_{p_y}^{\beta}\partial_t^j b(H)\|
+\|N^{1/2}\operatorname{ad}_{a_t}^{\alpha}
\operatorname{ad}_{p_y}^{\beta}\partial_t^j b(H)\|
\le C_{\alpha,\beta,j}\epsilon_R^{|\alpha|+|\beta|}R^{-j}
\tag{11}
$$

for each of the fixed smooth compact filters $b$. The identical statement holds for the retained filters. This is a finite-order operator estimate on the entire filtered coefficient class.

For the actual high-output Sylvester map, use its fixed clamp $\widetilde H=H+B(H)$ and separated contour. Equation (11) first applies to $B(H)$; its insertion in the resolvent identity then gives the same estimate for $(\widetilde H-z)^{-1}$, uniformly on that contour. Hence the contour operation, bounded finite products, mixed inclusion/extraction and the finite external derivatives in the reduction table preserve (11). The source expressions may be written with their adjacent energy filters and common-form factors; no $H\dot Y$ Hilbert norm is required.

In particular all uncut retained source maps $\widetilde r_i(t)$ in the fifth-order table have arbitrary finite phase commutator bounds at scale $\epsilon_R$. These are absolute bounds; an extra small global factor $h^2R^{-2}$ is not asserted for every commutator. That global source bound is retained separately.

Choose nested outer momentum and intercept cutoffs with fixed separated margins. The spectral cutoffs of the commuting intercept components, together with the momentum cutoffs and their finite smooth partition, convert (11) into separated outer phase-support estimates. The canonical relation $[a_{t,j},p_{y,k}]=ih\delta_{jk}/R_t$ has the smaller scale $h/R$ and causes no loss. Consequently for every prescribed finite $A,B$,

$$
\boxed{
\|\Theta_{\rm out}\widetilde r_i(t)\Theta_{\rm in}\|
\le C_{A,B}h^AR_t^{-B}
}
\tag{12}
$$

whenever the output lies outside the next phase collar and the input lies in its smaller collar. Indeed $m$ commutators give $h^mR^{-m/2}$; take $m\ge\max(A,2B)$. A local physical kinetic graph costs at most $\sqrt R$, so $m\ge\max(A,2B+1)$ suffices for that graph. Any other specified finite polynomial graph loss is absorbed by increasing this finite number. The fast-collar barrier argument and the base geometric-resolvent estimate already have arbitrary inverse-radius powers and remain in the construction.

This is the stronger estimate that replaces the old uniform $C_Nh^N$ outer tail. No interpolation with the global $R^{-2}$ bound is needed.

## Birth-uniform capture

The kept source at time $s$ has the existing explicit form

$$
s_i(s)=\chi_{A,i}(A_h)\theta_{i,s}(B)
\sum_\alpha b_{i,\alpha}(p_y)q_{i,\alpha,s}(y)g_{i,\alpha}(s),
\qquad
\sum_\alpha\|g_{i,\alpha}(s)\|\le Ch^{i+2}R_s^{-2}.
\tag{13}
$$

The child position support is $|B|\le b_iR_s$, the external position support lies within $d_iR_s$ of its outgoing center, and each momentum factor has its fixed compact support. The next child-energy plateau contains the whole preceding product-energy rectangle. These choices preserve the exact child energy filter; they do not treat a smooth filter as an idempotent.

For $0\le s\le t$, the fixed strict child margin is

$$
b_{i+1}R_t-b_iR_s-V_i(t-s)
=(b_{i+1}-b_i)R_s+(b_{i+1}-V_i)(t-s)
\ge\delta_iR_t.
\tag{14}
$$

The exact supercharge wave calculus therefore gives a child tail $C_N(h/R_t)^N$ from each birth. The corresponding external margin is

$$
D_iR_t-d_iR_s-a_i(t-s)\ge\delta_i'R_t,
\tag{15}
$$

so the compact-momentum free kernel has the same bound by nonstationary phase. These are operator estimates on jointly correlated coefficients, including $s=t$. Their constants are independent of both birth and observation times. The child may collide or enter its continuous spectrum.

Integrating against (13) and the Duhamel factor $h^{-1}$ yields

$$
\|\Theta_{\rm collar}(t)u_{i+1}(t)\|
\le C_Nh^{i+1+N}R_t^{-N}
\int_0^tR_s^{-2}\,ds
\le C_Nh^{i+1+N}R_t^{-N}.
\tag{16}
$$

The same estimate holds with $A_h$ or $p_y^2$ by replacing their fixed filters with the corresponding energy-weighted filters. Local child IMS gives the required kinetic collar graph with its explicit polynomial $R_t$ loss. The physical fast graph is handled by the independent fast barrier. Increasing $N$ absorbs each fixed graph loss. This is a uniform induction over the four births, not a statement only about separately fixed source times.

Apply (12) to the inner captured part of $u_i(t)$, whose norm is $O(h^i)$, and apply the global source bound to its collar remainder (16). Child-position cutoff restoration and local/full child-filter comparison use the already stronger exact-wave and base-collar estimates. Taking $A=6$ and $B=P$, with enough extra finite commutators for the required graphs, proves (1). For example a Hilbert discarded-source estimate with $P=3$ needs at most the scale $m\ge6$ in (12); one local kinetic graph can be covered by $m\ge8$. Additional fixed graph requirements are handled by the displayed finite rule rather than by an unspecified $O(h^\infty)$ term.

Multiplying a discarded source by the next uniformly bounded physical reconstruction preserves (1). Physical cutoff commutators and neighboring-box discrepancies use the same separated collar graphs. Summing their finite number proves (2).

## Remaining time moment

The capture part alone now contributes

$$
\frac1h\int_0^\infty\|\mathcal E_{\rm cap,h}(t)\|\,dt=O(h^5),
\qquad
\frac1{h^2}\int_0^\infty t\|\mathcal E_{\rm cap,h}(t)\|\,dt=O(h^4).
\tag{17}
$$

Thus it no longer causes the divergent first-moment majorant in [the sharp-energy obstruction](sharp-energy-capture-obstruction.md#cook-time-moment). The exact child is not an obstruction to this improvement: its wave estimate already supplies the stronger birth-uniform factor $h^NR_t^{-N}$. Its kinetic graph growth is only a finite polynomial loss, which the finite locality order absorbs.

The uncancelled last retained term $\mathcal R(J_4)u_4=O(h^6R_t^{-2})$ in the published fifth-order truncation still has a logarithmically divergent first-moment bound. Increasing only capture cutoff order does not change that term or the $R_t^{-1}$ tails of the retained coefficient integrals. The companion [terminal channel completion](binary-terminal-channel-completion.md) replaces only the last reconstruction by the exact channel wave operator and combines its resulting estimate with (2), preserving the initial preparation and the complete outgoing coefficient. That companion supplies a first moment for the full completed defect and distinguishes its time-modulation derivative from an energy-diagonal error estimate. No total-energy derivative of the full comparison error is claimed from (17) alone.
