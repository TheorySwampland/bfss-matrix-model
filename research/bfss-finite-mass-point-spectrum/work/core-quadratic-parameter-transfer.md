# Bulk support and parameter transfer

## Result

The actual quadratic-radius coefficient admits an invariant support restoration after its ordinary slow spectral filter. The restored coefficient has both a strictly smaller bulk Hilbert–Schmidt ball and an absolute bound on the bulk quadratic radius. These are constraints on the surviving bulk coordinate itself, so subsequent integration over peeled internal normal coordinates preserves them exactly. The restoration has an explicit derivative cost and retains the original positive Gram comparison.

The new parameter estimates are local to this restoration. They do not give uniform control of every constant in the accepted outer capture or internal native comparison. A separate exact dilation describes the conversion from inherited parent parameters to the natural parameters of a bulk of rank $n=N-D$. An explicit finite-matrix commuting approximation and its frozen frame gap are also recorded below; a uniform derivative estimate for that frame remains open.

This is a batch-63 derivation, pending independent review. It uses the accepted [quadratic block observation](core-quadratic-block.md), [exact physical slice](core-quadratic-slice.md), [ordinary canonical filter](core-quadratic-pair-metric.md), and [terminal charge comparison](core-quadratic-terminal-charge.md) at their existing scopes.

## Actual coordinate and original support

Write

$$
h=h_N=(N^2-1)^{-1},\qquad
s=s_N=\sqrt{(N^2-1)/N},\qquad
m_N=h_NN^{-4/3}\asymp h^{5/3}.
\tag{1}
$$

Fix an original annulus $r_0\le |y|\le R$, with $r_0>0$, and one active threshold label

$$
t\in[a^2/1296,a^2/648],\qquad
\delta_a=c_*a^4,\qquad
1\le k\le1296a^{-2},\qquad n=N-k.
\tag{2}
$$

The actual high spectral projection $P$ has rank $k$. In its quadratic slice the matrices are exactly

$$
y_i=\begin{pmatrix}A_i&z_i\\z_i^*&B_i\end{pmatrix},\qquad
b_i=A_i\oplus B_i,\qquad
Z^2=2\sum_i\|z_i\|_{\rm HS}^2,
\qquad x_b^2=|b|^2=|y|^2-Z^2.
\tag{3}
$$

The coordinate has the exact constraint $\sum_i\{b_i,z_i\}=0$. Neither the density unitary nor the graph Spin rotation moves $b$. The fast coefficient $\eta=J^*\mathcal U\psi$ integrates only its normal variable at fixed $b$.

Let $B_i^\circ=B_i-n^{-1}\operatorname{Tr}(B_i)I_n$, and put $S_A=\sum_iA_i^2$, $S_B=\sum_iB_i^2$. The active spectral label gives

$$
S_A+\sum_i z_i z_i^*\ge(t+\delta_a)|y|^2I_k,
\qquad
S_B+\sum_i z_i^*z_i\le(t-\delta_a)|y|^2I_n.
\tag{4}
$$

Only non-strict inequalities are needed on the closed support. Tracing the first one and using the exact decomposition of $|y|^2$ proves

$$
\begin{aligned}
E_P&:=\operatorname{Tr}\bigl(P\sum_i y_i^2\bigr)
      =|A|^2+Z^2/2\ge kt|y|^2,\\
|B^\circ|^2&\le |B|^2
      =|y|^2-E_P-Z^2/2
      \le(1-kt)|y|^2.
\end{aligned}
\tag{5}
$$

In particular the original coefficient has the exact bulk support

$$
\operatorname{supp}\eta\ \subset
\left\{|B^\circ|\le R\sqrt{1-kt},\quad
\beta_B:=\sqrt{\lambda_{\max}(S_B)}
\le R\sqrt{t-\delta_a}\right\}.
\tag{6}
$$

There is no error proportional to the off-block radius in the first bound. Both assertions follow from projection of the actual packet support, regardless of the normal fiber cutoff or its Gaussian weight.

## Explicit invariant restoration

The ordinary slow Hamiltonian window is $E=\mathbf1_{[0,\tau_N^2]}(H_s)$, where $\tau_N=c_a\sqrt h$ and $H_s=S_v^2$ on the physical space. It is independent of the selected spinor $v$. The accepted coefficient is

$$
\xi_0=\chi_{\rm safe}E\eta,\qquad
0\le\chi_{\rm safe}\le1,\qquad
\chi_{\rm safe}\eta=\eta.
\tag{7}
$$

Construct a scalar radial cutoff $\chi_{\rm rad}$ equal to one on the first set in (6), and zero when $|B^\circ|\ge R\sqrt{1-kt/2}$. The difference of its two radial thresholds obeys

$$
R\bigl(\sqrt{1-kt/2}-\sqrt{1-kt}\bigr)\ge ktR/4.
\tag{8}
$$

The map $b\mapsto |B^\circ|$ is $1$-Lipschitz in the ordinary slow metric. Thus $|\nabla\chi_{\rm rad}|\le C/(ktR)$. No factor depending on the bulk dimension occurs.

Similarly choose $\chi_{\rm quad}$ equal to one for $\beta_B\le R\sqrt{t-\delta_a}$ and supported where $\beta_B<R\sqrt t$. The column-operator norm $\beta_B=\|u\mapsto(B_iu)_i\|_{\rm op}$ is $1$-Lipschitz for the Hilbert–Schmidt metric. Its transition width is at least $c\delta_aR/\sqrt t$, so

$$
|\nabla\chi_{\rm quad}|\le\frac{C\sqrt t}{\delta_aR}
\le\frac{C}{a^3R}.
\tag{9}
$$

These cutoffs are invariant under residual gauge conjugation and spatial rotation. The coefficient

$$
\xi=\chi_{\rm rad}\chi_{\rm quad}\xi_0
\tag{10}
$$

therefore belongs to the ordinary physical slow domain, and has the exact constraints

$$
\boxed{\quad
|B^\circ|\le R\sqrt{1-kt/2},\qquad
\sum_iB_i^2\le tR^2I_n
\quad}
\tag{11}
$$

on its support. The first radius is strictly smaller than $R$. Any fixed retained fraction $0<\vartheta<1$ may replace $1/2$ in the first bound; the derivative constant then depends on $\vartheta$.

### Optional slow gap

The original force tube has $Z\le Cs^{-3/2}a^{-8}$. If

$$
Cs^{-3}a^{-16}\le c\delta_a r_0^2,
\tag{12}
$$

then $x_b\ge r_0/\sqrt2$, after decreasing the absolute constant $c$. Equations (3)–(4) also give

$$
S_A\ge(t+\delta_a/2)x_b^2I_k,
\qquad
S_B\le(t-\delta_a/2)x_b^2I_n.
\tag{13}
$$

For the first inequality use $\|\sum z_iz_i^*\|\le Z^2/2$. For the second use $S_B\le(t-\delta_a)(x_b^2+Z^2)I_n$ and the smallness in (12). This is a comparison of the actual slow matrices, not of a commuting substitute.

Put $\alpha_A=\sqrt{\lambda_{\min}(S_A)}$. Both $\alpha_A$ and $\beta_B$ are $1$-Lipschitz: they are the smallest and largest singular values of the respective column operators. On $x_b\ge r_0/4$, the ratios $\alpha_A/x_b$ and $\beta_B/x_b$ have Lipschitz constants $C/r_0$. Their available margins in (13) are at least $c\delta_a/\sqrt t\ge ca^3$.

Consequently there is another invariant cutoff $\chi_{\rm gap}$, together with a lower radial cutoff, equal to one on $\operatorname{supp}\eta$ and supported where

$$
x_b>r_0/4,\qquad
S_A\ge(t+c\delta_a)x_b^2I_k,\qquad
S_B\le(t-c\delta_a)x_b^2I_n,
\tag{14}
$$

with derivative cost $C/(a^3r_0)+C/r_0$. Multiplying (10) by these cutoffs is allowed. In particular the restored slow quadratic-radius gap is at least $ca^4r_0^2$. The original safe cutoff still supplies every other required geometric buffer.

For the full restoration product $\chi_{\rm geo}$ one may use

$$
L_{a,k,t,r_0,R}:=\|\nabla\chi_{\rm geo}\|_\infty
\le C\left(\frac1{r_0}+\frac1{a^3r_0}+\frac1{ktR}\right).
\tag{15}
$$

The two bulk-only factors already give (11); (12) is needed only for the additional relative slow-gap restoration.

## Form and original Gram cost

For every fixed selected physical charge, Clifford multiplication gives

$$
\|[S_v,\chi_{\rm geo}]\|\le ChL_{a,k,t,r_0,R}.
\tag{16}
$$

The same estimate holds for weak Lipschitz cutoffs by form-domain approximation. The cutoff preserves the minimal physical domain, and is a bounded pointwise operator on every spectator fiber. If $q_s[\xi_0]=\|S_v\xi_0\|^2$, then, for every $\zeta>0$,

$$
q_s[\chi_{\rm geo}\xi_0]
\le(1+\zeta)q_s[\xi_0]
+C(1+\zeta^{-1})h^2L_{a,k,t,r_0,R}^2\|\xi_0\|^2.
\tag{17}
$$

In particular an incoming row bound $\sum q_s[\xi_0]\le E_0m_NU$, $\sum\|\xi_0\|^2\le U$, with fixed $E_0$, remains $E_0m_NU+o(m_N)U$ whenever

$$
h^{1/6}L_{a,k,t,r_0,R}\longrightarrow0.
\tag{18}
$$

Here one may choose $\zeta=hL_{a,k,t,r_0,R}/\sqrt{m_N}$, when this quantity is nonzero. Thus the restoration itself has leading form multiplier tending to one.

The squared norm estimate needs no new spatial tail theorem. The accepted elementary projection identity, applied to $\chi=\chi_{\rm safe}\chi_{\rm geo}$, gives

$$
\begin{aligned}
0\le\|\eta\|^2-\|\chi E\eta\|^2
&=\|(1-E)\eta\|^2+
  \|(1-\chi^2)^{1/2}E\eta\|^2\\
&\le2\|(1-E)\eta\|^2,
\end{aligned}
\tag{19}
$$

since $\chi\eta=\eta$. In particular the explicit size of the new derivative in (15) does not enter this norm estimate. With the accepted intermediate bound on $S_v\eta$ it is at most $C_a(h^{-1}\mathcal Q+s^{-2}\mathcal M)$ for one packet, where $\mathcal Q$ is its actual full form and $\mathcal M$ its squared norm.

Let $\mathcal R_a$ be the complete original observation row and $\mathcal T_{a,\rm geo}$ the row obtained by inserting the above cutoffs into its accepted canonical map. The original vacuum-capture and filter estimates therefore remain

$$
\begin{gathered}
0\le\mathcal T_{a,\rm geo}^*\mathcal T_{a,\rm geo}
\le\mathcal R_a^*\mathcal R_a,\\
0\le\|\mathcal R_a\psi\|^2-\|\mathcal T_{a,\rm geo}\psi\|^2
\le C_a(h^{-1}Q_a+s^{-1}M_a)+e_a(N)\|\psi\|^2.
\end{gathered}
\tag{20}
$$

All label integrals are their original integrals. The extra scalar factors are contractions and introduce no multiplicity or new rank-selection cost. The full-row physical spectral estimate for $Q_a$ retains its original factor $\|\mathcal R_a\Pi\|^2$; it is not replaced by a vectorwise Rayleigh assertion on each observed packet. The same construction preserves parity and the original spatial symmetry through covariance of the complete row.

### Parameter range of the new step

At fixed annulus radii, (15) is at most $Ca^{-3}$ for $0<a\le1$, because $kt\ge t\ge ca^2$. Thus this additional restoration is uniformly below mass order for

$$
a(h)=h^\gamma,\qquad 0<\gamma<1/18.
\tag{21}
$$

The optional slow-gap condition (12) requires $s^{-3}a^{-20}=o(r_0^2)$. At fixed $r_0$ and $s\asymp h^{-1/4}$ this permits $\gamma<3/80$. The already accepted force construction asks for $\gamma<1/32$, which is stronger than both restrictions on this new step. If $r_0$ also changes, the precise conditions are (12) and (18), rather than the fixed-annulus exponent (21).

These are uniform statements about the added cutoffs and their actual support. Their validity does not establish uniform outer capture or a full canonical transfer at $a=h^\gamma$: the constants $C_a$, the common safe geometry, and the accepted outer/native validity thresholds still need independent quantitative bounds. In particular $K_a\le1296a^{-2}$ is not by itself a complete growing-rank theorem.

## Preservation under terminal contraction

The accepted terminal map contracts the peeled internal normal variable at fixed terminal slow coordinates, with its density and graph Spin transform. It leaves $B^\circ$ and the outer relative center unchanged. Hence any support condition depending only on these spectator coordinates passes through that map exactly. In particular both bounds in (11), expressed in terms of the unchanged full $B$ and its traceless part, survive every finite terminal contraction. Entanglement with other slow or fermionic variables causes no change to this conclusion.

The optional gap in (14) also involves $A$, so it needs a separate perturbation allowance when the peeled off-diagonal coordinate is integrated out. If $A=A_{\rm term}+z_{\rm int}$, $|z_{\rm int}|\le R_{\rm int}$ and the peeled radius is at most $R_A$, then

$$
\left\|\sum_iA_i^2-\sum_iA_{{\rm term},i}^2\right\|_{\rm op}
\le2R_A R_{\rm int}+R_{\rm int}^2.
\tag{22}
$$

Thus a fixed fraction of a gap of size $ca^4r_0^2$ survives if the right side is sufficiently smaller than that buffer. The accepted terminal tube has $R_{\rm int}=cr^{7/4}$; for fixed $a,r_0$ its gap cost vanishes. No such perturbation allowance is needed for the bulk-only constraints (11).

One must also distinguish the absolute bulk constraint from a normalization by the bulk's own radius. Subtracting its center does not alter the adjoint action, and (11) implies

$$
\left\|\sum_i\operatorname{ad}_{B_i^\circ}\otimes\gamma^i\right\|
\le18\beta_B\le18\sqrt t\,R\le aR/\sqrt2.
\tag{23}
$$

For $|B^\circ|>0$, its own angular quantity is bounded only by $aR/(\sqrt2|B^\circ|)$. There is no uniform bound by $a$ without a lower bound on $|B^\circ|$. On the outer layer $|B^\circ|\ge R/\sqrt2$ this does imply $\mu_B\le a$. Also, a relative inequality using the old $x_b$ should not be reused after internal integration as if the peeled normal norm were still a terminal coordinate; the absolute bound (23) avoids that issue.

## Exact change to natural bulk parameters

Let the surviving rank after a finite sequence of removals be $n=N-D\ge2$. Denote by $Q_n^{h_N,s_N}$ its ordinary physical charge with inherited parameters, and by $Q_n^{h_n,s_n}$ its natural rank-$n$ charge. Under the unitary dilation $X=\alpha_{N,n}Z$ in the entire traceless bulk coordinate,

$$
\alpha_{N,n}^2
=\frac{n^2-1}{N^2-1}\left(\frac Nn\right)^{1/3},
\qquad
c_{N,n}^2
=\frac{n^2-1}{N^2-1}\left(\frac nN\right)^{1/3},
\tag{24}
$$

and the two charge coefficients agree exactly:

$$
\frac{h_N}{\alpha_{N,n}}=c_{N,n}h_n,
\qquad
s_N\alpha_{N,n}^2=c_{N,n}s_n.
\tag{25}
$$

The dilation acts trivially on the finite fermionic space, preserves the Gauss constraint, and multiplies the full interacting bulk form by $c_{N,n}^2$. It is valid for all selected physical charges and the full ordinary physical Hamiltonian. The exact relation between mass units is

$$
\boxed{\qquad c_{N,n}^2\frac{m_n}{m_N}=\frac Nn.\qquad}
\tag{26}
$$

Consequently an inherited bulk threshold $E m_N$ becomes $E(n/N)m_n$ in natural rank-$n$ units. A support radius $R_B$ in $X$ becomes $R_B/\alpha_{N,n}$ in $Z$; an absolute quadratic-radius bound rescales by the same factor on its square root. For $D=o(N)$,

$$
\alpha_{N,N-D}^{-1}
=1+\frac{5D}{6N}+O\left(\frac{D^2}{N^2}+\frac D{N^3}\right),
\qquad
c_{N,N-D}
=1-\frac{7D}{6N}+O\left(\frac{D^2}{N^2}+\frac D{N^3}\right).
\tag{27}
$$

Thus a fixed strict radius decrease from (11) survives passage to natural coordinates after any fixed total removed rank. More generally the comparison is explicit for a growing $D=o(N)$: its geometric inflation is $1+O(D/N)$. If the strict radius decrease also tends to zero, this inflation must be compared with that actual decrease. The case $n=1$ has no interacting traceless bulk and is treated as a center channel.

## Explicit finite-rank frozen input

One qualitative dependence on the peeled rank can be removed independently of the full native comparison. For a nine-tuple $X$ of $q\times q$ Hermitian matrices set

$$
\Delta(X)=\left(\sum_{i<j}\|[X_i,X_j]\|_{\rm HS}^2\right)^{1/2}.
\tag{28}
$$

The accepted [finite spectral-block construction](core-quadratic-cluster-geometry.md#finite-peeled-interface) at scale $\rho=\sqrt{8q\Delta(X)}$ satisfies its curvature collar and produces a commuting scalar-block tuple $\widetilde X$ with every component trace unchanged. Its discarded-block estimate (19), squared, and terminal scalarization estimate (27) give

$$
\begin{aligned}
\|X-\widetilde X\|^2
&\le\frac{8(q-1)\Delta(X)^2}{\rho^2}
  +36q(q-1)^2\rho^2\\
&\le289q^4\Delta(X).
\end{aligned}
\tag{29}
$$

The commuting case is immediate. For terminal ranks summing to at most $K$, Cauchy–Schwarz therefore yields

$$
\|X-\widetilde X\|\le17K^2\sqrt{\Delta_{\rm leaf}},
\quad
\Delta_{\rm leaf}^2=\sum_\alpha\Delta(X_\alpha)^2.
\tag{30}
$$

This is an explicit finite-rank modulus, without a continuity assertion for the chosen approximation. It is used only to estimate the actual selected symbol, which retains the unmodified matrices.

For completeness, the corresponding whole-path frozen estimate is quantitative. The terminal component gap is at least $r$ and the operator radius of each leaf is at most $CKr$. A commuting root with center distance $d\ge r$ has length between $cd/K$ and $CKd$ throughout the center-contraction path. Its direction follows a great-circle arc on $S^8$. The angular $\theta$-tube of one arc has measure at most $C\theta^7$. There are at most $K^2$ arcs, so $\theta=cK^{-2/7}$ leaves a fixed positive measure of good selected directions.

The commuting selected symbol normalized by the actual pair distance $d$ then has smallest singular value at least $c\theta/K=cK^{-9/7}$ and norm at most $CK$. If $\|X-\widetilde X\|\le\epsilon r$, the naturally weighted actual orbit projector and graph-curvature formulas give the conservative perturbation bound

$$
\|T_{\rm actual}-T_{\rm comm}\|
\le CK^2\epsilon+CK\Delta_{\rm leaf}/r^2.
\tag{31}
$$

Indeed the orbit map has smallest singular value at least $r$, its normal projector changes by $C\epsilon$, and the direct coefficient is at most $CKd$. For the graph-curvature term use the accepted first jet $A_{\rm pair}^{(1)}(z)=-C_{v,f}V_{\rm pair}\Lambda_{\rm pair}^{-1}T_{z,\rm pair}^*C_{v,s}^*$. The selected coefficient maps are universally bounded, $\|V\Lambda^{-1}\|\le r^{-1}$, and the Hilbert–Schmidt commutator inequality gives $\|T_z\|\le C|z|$. Its normalized action on the slow curvature is therefore at most $C\Delta_{\rm leaf}/(rd)$, with a dimension-independent constant. Combining (30)–(31) shows that the explicit collar

$$
\frac{\Delta_{\rm leaf}}{r^2}\le cK^{-12}
\tag{32}
$$

preserves a smallest symbol singular value $cK^{-9/7}$ on a set of selected labels of fixed positive measure, uniformly along the path. The symplectic frequencies are bounded below by the square of that singular value. Restoring the pair scale gives the actual frozen squared-charge gap

$$
\operatorname{gap}(E_v'^2)\ge cK^{-18/7}\lambda r,
\qquad\lambda=hs.
\tag{33}
$$

This frozen gap and explicit curvature collar are unconditional subinterfaces. A proposed polynomial bound for the base and mixed derivatives of the path symbol has not been fully expanded, so no polynomial bound for the complete frame connection is asserted here. In addition, the full source, range, tube, localization and outer-capture constants have not been made uniform in $K$. Equations (30)–(33) therefore supply new quantitative inputs without proving a full growing-$K$ terminal theorem.

## Scope for bulk progression

The actual post-filter coefficient now supplies three compatible inputs: the original positive Gram comparison (20), the exact spectator support (11), and the exact natural-parameter conversion (24)–(27). The added cutoff form cost is explicitly below the mass scale under (18). These facts can be used at finitely many fixed parameter stages without discarding the surviving bulk coordinate or replacing its complete operator by a frozen one.

The fixed-parameter finite bulk observation accounting is supplied in the same batch by the [actual finite-depth radius descent](core-bulk-radius-descent.md) and the [native bulk observation](core-quadratic-bulk-observation.md). These continuations use the retained support and original Gram comparison; the latter transfers the native missed trace to low-quadratic-radius capacity.

A low-quadratic-radius count and a capacity bound below $256$ remain unavailable. A theorem with a prescribed decreasing $a(h)$ or increasing peeled rank also needs quantitative bounds for the previously accepted outer and native constants. The new support restoration and fixed-parameter finite observation accounting do not supply those missing estimates.

## Sixty-fourth-batch continuation

The sixty-fourth-batch continuation quantifies slice and internal-frame costs. Its scope distinguishes proved parameter-dependent interfaces from the full growing-parameter canonical map. See the [new derivation](core-quadratic-shrinking-radius.md).
