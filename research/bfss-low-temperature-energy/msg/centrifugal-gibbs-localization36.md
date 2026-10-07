# Centrifugal Gibbs localization

The actual unrestricted charged Gibbs state has vanishing probability of one weak inertia eigenvalue separated sufficiently far from the second. The new input is the negative centrifugal energy in the existing normal radial transport. Keeping this decrease, instead of retaining only kinetic contraction, allows Gibbs minimality to control a position probability normalized by the original interacting trace.

The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were read. This calculation uses the original positive scalar mass, all nine matrices, the complete fermion fiber, and the ordinary charged multiplicity trace. The charge representation and temperature remain unchanged by every trial operation.

## Statement

Fix \(m,B>0\) and \(I=[\beta_-,\beta_+]\Subset(0,\infty)\). At rank \(N\), let \(E\subset\operatorname{ad}^{\otimes q}\) be irreducible, with \(0\le q\le BN\), and put

\[
\begin{gathered}
\mathcal H_E=[L^2(\mathbb R^{9(N^2-1)})\otimes\mathscr F_N\otimes E]^{SU(N)},
\qquad \mathscr F_N=\Lambda^*(\mathbb C^8\otimes\mathfrak{sl}_N),\\
H_E=(T+V+M_m+F)|_{\mathcal H_E},\qquad
T=-\frac{\Delta_X}{2N},\quad
M_m=\frac{Nm^2R_X^2}{2},\\
Z_E(\beta)=\operatorname{Tr}_{\mathcal H_E}e^{-\beta H_E},\qquad
\rho_E=Z_E(\beta)^{-1}e^{-\beta H_E},\qquad
\mathcal I_X=\sum_{J=1}^9\operatorname{ad}_{X_J}^2.
\end{gathered}
\tag{1}
\]

There is no additional factor or division by \(\dim E\). Order the eigenvalues of \(\mathcal I_X\) increasingly as \(\lambda_1,\lambda_2,\ldots\). The letter \(F\) in \(H_E\) denotes the Yukawa operator; the scalar scale \(F_N\) below is unrelated to that operator.

Suppose

\[
e_N\longrightarrow\infty,\qquad
e_N=N^{o(1)},\qquad F_N=N^{o(1)},\qquad
\frac{F_N}{e_N^3}\longrightarrow\infty.
\tag{2}
\]

Then

\[
\boxed{\displaystyle
\sup_{\substack{\beta\in I\\E\subset\operatorname{ad}^{\otimes q},\ q\le BN}}
\operatorname{Tr}\rho_E
\mathbf1_{\{\lambda_1\le e_N/N,\ \lambda_2\ge F_N/N\}}
\longrightarrow0.}
\tag{3}
\]

More precisely, write \(e=e_N\), \(F_*=F_N\). For every fixed \(A\ge1\), all sufficiently large \(N\) satisfy

\[
\boxed{\begin{aligned}
\operatorname{Tr}\rho_E
\mathbf1_{\{\lambda_1\le e/N,\ \lambda_2\ge F_*/N\}}
\le{}&\frac{C_{m,I,B}}A\\
&+C_{m,I,B}\left[
\frac{e^{3/2}}{\sqrt{F_*}}
+\frac{e^{3/2}}{\sqrt N}
+\frac{Ae^2}{NF_*}
+\frac{e\log(2N)}{N^2}
+\frac1{N^2}\right].
\end{aligned}}
\tag{4}
\]

The constant is independent of \(A,e,F_*,N,E,\beta\); the threshold rank may depend on the scale sequences and on the fixed \(A\). First take \(N\to\infty\) at fixed \(A\), then \(A\to\infty\). The proof does not replace \(A\) by a varying sequence inside an unexamined constant.

## Actual moment and cutoff

The [growing-charge Gibbs estimate, equation (22)](growing-charge-gibbs-energy30.md), and the original coercivity give

\[
\begin{gathered}
H_E+\frac{32(N^2-1)}{m^2}\ge T+V+\frac12M_m,\\
\operatorname{Tr}\rho_E(T+V+NR_X^2)
\le C_{m,I,B}N^2.
\end{gathered}
\tag{5}
\]

This is the actual Gibbs state in (1), uniformly over the indicated representations. Neither an invariant ambient density nor a conditional corner density is identified with it. No nonnegativity of the charged operator is used; only the positive forms in (5) will pay the transport errors.

Set

\[
\varepsilon=\frac eN,\qquad g=\frac{F_*}{2N},\qquad K=Ae.
\tag{6}
\]

Let \(\vartheta\) be a fixed smooth angle, zero below one, equal to \(\pi/2\) above two, with bounded derivative. Use
\(\theta_s=\vartheta(\lambda_2/g)\), \(\theta_l=\vartheta(\lambda_1/\varepsilon)\). On their low/strong overlap, let \(t_1\) be a local Hilbert--Schmidt unit Hermitian lowest eigenvector, put \(M=\|t_1\|_{\mathrm{op}}\), and use \(\theta_M=\vartheta(\sqrt K M)\). Only the sign-independent function \(M\) enters the cutoffs. Define

\[
\begin{gathered}
\chi_0=\cos\theta_s,\qquad
\chi_1=\sin\theta_s\sin\theta_l,\\
\chi_b=\sin\theta_s\cos\theta_l\cos\theta_M,\qquad
\chi_t=\sin\theta_s\cos\theta_l\sin\theta_M,\\
\chi_0^2+\chi_1^2+\chi_b^2+\chi_t^2=1,\\
\mathcal D_b=\{\lambda_1<2\varepsilon,\ \lambda_2>g,\ M<2/\sqrt K\},\qquad
\mathcal D_t=\{\lambda_1<2\varepsilon,\ \lambda_2>g,\ M>1/\sqrt K\}.
\end{gathered}
\tag{7}
\]

The last two products are extended by zero away from their low/strong overlap. Since \(\varepsilon/g\to0\), the lowest eigenvalue is simple on a neighborhood of that overlap for all sufficiently large ranks. Internal crossings among the higher eigenvalues cause no difficulty. The products are invariant and locally Lipschitz; a global choice of \(t_1\) is unnecessary.

The exact rows from the [one-weak spectral calculation, equations (4)--(7)](shrinking-gap-charge-heat31.md#spectral-decomposition) give \(|\nabla M|^2\le CN/g\) on this overlap. For every ordered eigenvalue, \(\sqrt{\lambda_j}\) is a singular value of \(L_X:t\mapsto(i[t,X_J])_J\). The bound \(\|L_{\Delta X}\|\le2|\Delta X|\) therefore gives \(|\nabla\lambda_j|^2\le16\lambda_j\) almost everywhere, including across crossings. The nested angles in (7) have original IMS allowance

\[
0\le W_{\mathrm{IMS}}:=\frac1{2N}\sum_{a=0,1,b,t}|\nabla\chi_a|^2
\le w_N:=C\left[\frac1e+\frac1{F_*}+\frac{NK}{F_*}\right].
\tag{8}
\]

The \(\lambda_2\) cutoff is included in (8). No hard conditioning on a strong-gap event has been used. On the event in (4), \(\chi_b^2+\chi_t^2=1\).

The delocalized branch has the componentwise Hardy floor

\[
T[\psi]\ge\frac{81NK}{256\varepsilon}\|\psi\|^2
=\frac{81A}{256}N^2\|\psi\|^2,
\qquad \psi\in H_0^1(\mathcal D_b).
\tag{9}
\]

This is the first one-weak Hardy inequality before its earlier special choice of cutoff, as retained in [near-critical comparison, equation (8)](near-critical-inertia-charge-heat36.md#spectral-partition). Applying it to the actual cutoff density \(\chi_b\rho_E\chi_b\), then using kinetic IMS and (5), yields
\(p_b:=\operatorname{Tr}\rho_E\chi_b^2\le C_{m,I,B}/A+Cw_N/(AN^2)\).

## Quantitative radial decrease

The rank-adapted rounding on \(\mathcal D_t\) gives the actual canonical decomposition \(X=B+Y\) into a regular unordered two-block base and its true normal displacement. If the ranks are \(p,q\), put \(k=\min(p,q)\). The exact distance retained after the nearest-base construction is

\[
\begin{gathered}
p+q=N,\qquad \frac{pq}{N}\le16K,\qquad k\le32K,\qquad
\lambda_2(\mathcal I_B)>g/2,\\
r^2:=|Y|^2\le\frac{4pq}{N}\lambda_1<8k\varepsilon,\qquad
\sum_J[B_J,Y_J]=0,\\
D=16pq\ge8Nk,\qquad
a_k=\sqrt{8k\varepsilon},\qquad r<a_k.
\end{gathered}
\tag{10}
\]

The exact rank-dependent distance is [high-charge one-weak comparison, equations (12)--(13)](high-charge-one-weak-heat30.md). It is a bound at the final normal endpoint, rather than only at the initial block approximation. The gap-uniform canonical tube and its full metric are in [the shrinking-gap proof, equations (6), (8)--(10)](shrinking-gap-charge-heat31.md).

For fixed \(A\), the conditions in (2) imply
\(K=o(N)\), \(K\varepsilon/g\to0\), and \(\max_k a_k\to0\). The source radius \(r<a_k\) and target radius \(r+a_k<2a_k\) lie in that same injective cone. The unordered rank \(k\) is locally constant there. Let \(U_k\) be the existing radial half-density isometry, translating \(r\) to \(r+a_k\), flattening and restoring the exact normal Jacobian \(J\). It acts on the entire original coefficient fiber and intertwines the gauge action.

To retain the decrease, put \(u=J^{1/2}\psi\), \(v=r^{(D-1)/2}u\), and \(c_D=(D-1)(D-3)/4\). The flat normal kinetic form has the exact expression

\[
\begin{aligned}
T_v[u]
&=\frac1{2N}\int\left[
|\partial_r v|^2+
\frac{|\nabla_\omega v|^2+c_D|v|^2}{r^2}\right],\\
T_v[\mathcal U_k u]-T_v[u]
&=-\frac1{2N}\int
\left[\frac1{r^2}-\frac1{(r+a_k)^2}\right]
\left[|\nabla_\omega v|^2+c_D|v|^2\right]\\
&\le-\frac{3D^2}{128Na_k^2}\|\psi\|^2
\le-\frac3{16}\frac{N^2k}{e}\|\psi\|^2.
\end{aligned}
\tag{11}
\]

The integrals retain the original base measure and the normal sphere measure. On the source, \(r<a_k\) gives the factor at least \(3/(4a_k^2)\), while \(D\ge16\) gives \(c_D\ge D^2/16\). The radial derivative norm is unchanged; the angular term contributes another nonnegative decrease. Thus (11) is not an uncertainty estimate imposed on the Gibbs state.

The full physical form also contains the horizontal metric, moving normal connection, and both normal-Jacobian drifts. Repeating the existing kinetic comparison with its original factor \(pq\), before bounding it by \(NK\), and choosing \(\eta_k\) proportional to \(a_k/\sqrt g\), gives

\[
\begin{aligned}
T[U_k\psi]-T[\psi]
\le{}&-\frac3{16}\frac{N^2k}{e}\|\psi\|^2
+C\sqrt{\frac{ke}{F_*}}\,T[\psi]\\
&+CN^2\left[\frac{k}{F_*}
+\frac{\sqrt k}{\sqrt{eF_*}}\right]\|\psi\|^2.
\end{aligned}
\tag{12}
\]

Here the underlying bounds are \(|V_J|\le Cpq/g\), \(|\nabla^h\log J|^2\le CNpq/g\), and the complete allowance \(C(1+\eta_k^{-1})pq/g\), all from [the physical tube calculation, equations (9)--(11)](shrinking-gap-charge-heat31.md#explicit-normal-geometry). Its radial map commutes with the complete normal connection. The nonnegative horizontal source form is bounded by \(T+|V_J|\); making this replacement adds only a term already included in (12). The negative vertical term (11) is retained throughout. No fixed-cut color isotropy or transverse Gibbs stress assumption is used.

The two additive errors in (12), divided by \(N^2k/e\), are at most \(C[e/F_*+\sqrt{e/F_*}]\), uniformly for \(k\ge1\). They are therefore absorbed into half of the negative term at sufficiently large rank. This absorption uses no sign of \(H_E\).

## Original interaction and randomized intervention

The actual displacement has norm \(a_k\le1\) eventually. The original multiplication comparison, including the full signed Yukawa operator, gives

\[
\begin{aligned}
V(X+\Delta)-V(X)&\le3a_kV(X)+10a_kNR_X^2+3Na_k^3,\\
M_m(X+\Delta)-M_m(X)&\le\tfrac12m^2a_kNR_X^2+m^2Na_k,\\
\|F(X+\Delta)-F(X)\|&\le\sqrt{32N(N^2-1)}\,a_k,\\
H_E[U_k\psi]-H_E[\psi]
&\le-c\frac{N^2k}{e}\|\psi\|^2
+C\sqrt{\frac{ke}{F_*}}T[\psi]\\
&\quad+C_m a_k\left[(V+NR_X^2)[\psi]+N^{3/2}\|\psi\|^2\right],
\qquad c=3/32.
\end{aligned}
\tag{13}
\]

The first three inequalities are [the original interaction bounds, equation (13)](shrinking-gap-charge-heat31.md#actual-target-and-hamiltonian). The term \(Na_k^3\) is included in the last scalar allowance because \(a_k\le1\). In particular, the fermions are retained with their original sign; no conditional cancellation is assumed.

Split \(\chi_t\) according to the canonical rank components, writing \(\chi_{t,k}=\mathbf1_k\chi_t\). This adds no gradient: the ranks are locally constant on the larger canonical tube. Put \(\rho_a=\chi_a\rho_E\chi_a\), \(p_a=\operatorname{Tr}\rho_a\), where \(a\) ranges over \(0,1,b\) and the allowed \(k\). For \(p_a>0\), let \(\tau_a=\rho_a/p_a\). There are at most \(\lfloor N/2\rfloor+3\le2N\) branches.

Intervene in rank component \(k\) only with probability \(w_k=k^{-1/2}\). The trial density on the same original charged Hilbert space is

\[
\begin{gathered}
\sigma=\rho_0+\rho_1+\rho_b
+\sum_k\left[(1-w_k)\rho_{t,k}
+w_kU_k\rho_{t,k}U_k^*\right],\\
S(\sigma)\ge\sum_a p_aS(\tau_a)
\ge S(\rho_E)-H(p_a)
\ge S(\rho_E)-\log(2N),\\
\sum_a T[\rho_a]
=\operatorname{Tr}\rho_ET+\operatorname{Tr}\rho_EW_{\mathrm{IMS}},\qquad
\sum_a(V+NR_X^2)[\rho_a]
=\operatorname{Tr}\rho_E(V+NR_X^2).
\end{gathered}
\tag{14}
\]

The entropy inequality follows first from the cutoff isometry and block pinching, and then from concavity for each randomized branch and the final mixture. Isometries preserve the nonzero spectrum of a density matrix. Their transported images need not be mutually orthogonal; concavity is sufficient. Randomizing inside a branch costs no further label entropy. Zero-weight branches are omitted.

This choice of \(w_k\) gives exactly
\(w_k\sqrt{ke/F_*}=\sqrt{e/F_*}\), \(w_ka_k=\sqrt{8e/N}\), and \(w_kk=\sqrt k\ge1\). Consequently (5), (8), (13), and (14) imply, for \(p_t=\sum_kp_{t,k}\),

\[
\operatorname{Tr}\sigma H_E-\operatorname{Tr}\rho_EH_E
\le-c\frac{N^2}{e}p_t
+C_{m,I,B}N^2\left[\sqrt{\frac e{F_*}}+\sqrt{\frac eN}\right]
+Cw_N.
\tag{15}
\]

All source kinetic terms are paid by the actual total kinetic mean, with the cutoff error retained. All multiplication terms are paid by the positive moments in (5). No estimate of an \(X\)-dependent transverse kinetic projection is inserted.

The actual Gibbs variational principle on \(\mathcal H_E\) now gives
\(0\le\beta[\operatorname{Tr}\sigma H_E-\operatorname{Tr}\rho_EH_E]-[S(\sigma)-S(\rho_E)]\). Using (14)--(15),

\[
\begin{aligned}
p_t
&\le C_{m,I,B}\left[
\frac{e^{3/2}}{\sqrt{F_*}}
+\frac{e^{3/2}}{\sqrt N}
+\frac{e w_N}{N^2}
+\frac{e\log(2N)}{N^2}\right],\\
\frac{e w_N}{N^2}
&\le C\left[\frac1{N^2}+\frac{Ae^2}{NF_*}\right]
\quad\text{eventually}.
\end{aligned}
\tag{16}
\]

The lower inverse-temperature endpoint \(\beta_->0\) pays the entropy term. Combining (9), (16), and \(\mathbf1_{\{\lambda_1\le e/N,\lambda_2\ge F_*/N\}}\le\chi_b^2+\chi_t^2\) proves (4). Every term in its bracket tends to zero by (2), completing (3).

## Domain and scope

The scalar cutoff products lie in their ordinary Dirichlet form domains. To verify this, first use compact smooth physical vectors, replace a cutoff by \((\chi-\zeta)_+\), approximate inside its open support, and then let \(\zeta\downarrow0\). Gauge averaging preserves these invariant open sets. The eigenvalue and operator-norm functions are locally Lipschitz; their weak gradients suffice for IMS. Restricting a tube cutoff to a locally constant rank component introduces no derivative or additional boundary. There is no hard outer radial cutoff: (10) bounds the entire selected branch, including the transition shells of (7).

For each fixed rank, the omitted normal origin has codimension \(D>2\), hence zero local \(H^1\) capacity. The flat radial identity (11) first holds away from this origin. Its exact negative difference is nonnegative after changing sign, so approximation and lower semicontinuity retain the displayed uniform decrease on the full source form domain. The radial half-density has zero trace at its translated inner boundary. The existing full metric and Jacobian estimate (12), compact-base exhaustion, and ambient zero extension therefore give the original target form domain. All source and image radii stay within the same canonical injective tube. No rank-uniform capacity constant is needed.

Apply the form inequalities to a spectral decomposition of each actual cutoff density. Kinetic IMS and the positive moments (5) justify the sums and give finite branch form energy. Equations (12)--(13) give finite transported energy. Fixed positive mass and the ambient oscillator comparison then give finite entropies of these states; finite spectral approximation also proves the entropy inequalities in (14). These passages retain every original fermion and external-carrier direction.

The result is an actual position probability, obtained from an energy-lowering trial density and Gibbs minimality. It does not identify a Dirichlet heat trace with a position marginal. Its complement \(\lambda_2<F_N/N\) remains uncontrolled. In particular, (3) does not prove appreciable actual Gibbs mass in \(\{\lambda_4>f(N)/N\}\) or \(\{\lambda_5>f(N)/N\}\), nor an unrestricted growing-charge comparison, full rank limit, mass removal, or low-temperature coefficient.

## Verification

Lacia derived the quantitative centrifugal decrease and the randomized actual-state comparison. The existing reviewer separately checked the developing radial identity, exact final normal-distance bound, complete geometric allowances, signed interaction, cutoff normalization, entropy argument, and scale orders. Lacia then read the complete assembled source and checked its physical dependencies. The same reviewer read every paragraph and all sixteen displays and accepted the full proof, with minor prose clarifications and an explicit singular-value justification for the second-eigenvalue cutoff. The [sole complete-source review](centrifugal-gibbs-localization-review36.md) records that audit. This is shared development followed by separate full-source verification, not blind rediscovery. The parent completed and passed its final reading of the full proof, its physical dependencies, the final clarifications, and the sole complete-source review.
