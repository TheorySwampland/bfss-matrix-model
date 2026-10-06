# Weak Gram joint transport

Choosing the auxiliary Gram strength \(\kappa_G(N)=\kappa_0N^{-1/2}\), while leaving the actual instrument unchanged, gives summable \(O_k(N^{-3/2})\) allowances for the full separated physical record and for finite source steps in either genuine reference family. No additional single-trace Gibbs moment is needed for this reference separation.

The complete [task](../msg/weak-gram-joint-transport-task18.md), [entry](../ENTRY.md), and [problem](../input/problem.md) were read. The inputs are the frozen [joint comparison](joint-pinned-rank-comparison.md), [canonical corner transport](joint-yukawa-corner-transport.md), fully checked canonical [uniform Yukawa bound](uniform-yukawa-corner-variance.md), and independently verified [direct source calculation](../msg/weak-gram-source-root18.md). The supporting [source derivation](../msg/weak-gram-source18.md), [separation check](../msg/weak-gram-separation-check18.md), and [canonical accounting](../msg/weak-gram-canonical18.md) provide independent calculations. The author and three independent reviewers completed full reads of this assembly; its supporting derivations and canonical Yukawa input were also read in full.

The full source scalar, first-order heat term, original interaction, and physical constraint remain. In particular neither separated Gibbs reference is asserted to factorize, and the remaining leading rank expression is not estimated by the auxiliary allowances proved here.

## Fixed instrument and explicit constant

Fix \(m>0\), \(\beta\in I=[\beta_-,\beta_+]\Subset(0,\infty)\), \(\kappa_0,\kappa_F>0\), and \(N>n\ge2\). Write
\[
\begin{gathered}
0<\delta\le\tfrac12,\qquad g_N=\kappa_0N^{-\delta},\qquad
k=N-n,\quad d=N^2-1,\quad d_n=n^2-1,\\
x=n/N,\qquad \alpha=d_n/d,\qquad a=\alpha x,\qquad c_G=\alpha/x^2.
\end{gathered}
\tag{1}
\]
The actual complete joint branches \(p_\xi,\sigma_\xi\), their forgotten state \(\bar\rho\), and the original physical Gibbs state \(\rho=e^{-\beta H}/Z\) are exactly those of the joint theorem. Gram resolution stays \(1/N\) and raw Yukawa width stays \(N\). Thus their work, label law, center moments, charge entropy, and cut entropy bounds have no dependence on \(g_N\).

With \(R^2=\sum_I\operatorname{Tr}X_I^2\), choose the established fixed-mass moment constants so that
\[
\begin{gathered}
\langle R^2\rangle_\rho\le C_RN,\qquad
\langle R^4\rangle_\rho\le C_4N^2,\qquad
\langle T\rangle_\rho\le C_TN^2,\\
0\le W_N=\operatorname{Tr}H\bar\rho-\operatorname{Tr}H\rho
\le w_0+w_1\sqrt N,\qquad
w_0=30+\tfrac52C_R,\qquad w_1=\sqrt{540C_TC_R}.
\end{gathered}
\tag{2}
\]
The work inequality is the explicit joint instrument estimate, using \(d\le N^2\); no reference-strength-dependent constant has been absorbed into it.

Let \(Q_{IJ}=N^{-1}\operatorname{Tr}(X_IX_J)\), \(Y=F/N^2\), and use the unchanged centers \(C_j=j/N\), \(c_r=r/N\), \(\xi=(j,r)\). For a symmetric source \(S\) and scalar \(u\), put
\[
\begin{gathered}
C_j(S)=C_j-\frac{S}{2g_N},\qquad
c_r(u)=c_r-\frac{u}{2\kappa_F},\\
U_\xi(z)=g_NN^2\|Q-C_j(S)\|_{\rm F}^2
+\kappa_FN^2(Y-c_r(u))^2,\qquad z=(S,u),\\
\widehat Z_{\xi,\eta}(z)=\operatorname{Tr}_{\rm phys}
e^{-\beta(H+\eta U_\xi(z))},\qquad
0<\sum_\xi\widehat Z_{\xi,\eta}(z)\le e^{\ell_{\eta,N}}Z,\quad \eta>0.
\end{gathered}
\tag{3}
\]
The translated centers stay fixed when the auxiliary factor \(\eta\) varies. The two original pin multipliers commute, so their joint spectral lattice estimate and physical Golden–Thompson argument give the explicit bound
\[
\begin{aligned}
\ell_{\eta,N}
&=45\log\left(1+\sqrt{\frac{\pi}{\beta\eta\kappa_0}}N^{\delta/2}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta\eta\kappa_F}}\right)\\
&\le L_\eta+\frac{45\delta}{2}\log N,\\
L_\eta&=45\log\left(1+\sqrt{\frac{\pi}{\beta_-\eta\kappa_0}}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta_-\eta\kappa_F}}\right).
\end{aligned}
\tag{4}
\]
The inequality uses \(1+tN^{\delta/2}\le N^{\delta/2}(1+t)\).

Fix \(b_G,b_F\ge0\). On \(\|S\|\le b_G/N\), \(|u|\le b_F/N\), the actual mean pin obeys
\[
\begin{gathered}
\overline U(z):=\sum_\xi p_\xi\langle U_\xi(z)\rangle_{\sigma_\xi}
\le U_{b,N}:=A_0N^{-\delta}+B_b+C_bN^\delta,\\
A_0=\frac{225}{2}\kappa_0,\qquad
B_b=\frac52\kappa_F+\frac{\sqrt{45}\,b_G+b_F}{2}
+\frac{b_F^2}{4\kappa_F},\qquad
C_b=\frac{b_G^2}{4\kappa_0}.
\end{gathered}
\tag{5}
\]
This is the square expansion using both actual pointer-bias bounds, not a bound with a suppressed \(1/g_N\). In particular the zero-source mean is at most \(A_0N^{-\delta}+5\kappa_F/2\), whereas the source-band mean may grow as \(N^\delta\).

Let \(\Gamma_\xi(z)\) be the normalized physical Gibbs state in (3) at \(\eta=1\). The half-strength comparison at the same centers gives
\[
\begin{gathered}
\sum_\xi p_\xi\langle U_\xi(z)\rangle_{\Gamma_\xi(z)}
\le P_{b,N}:=\frac{2\ell_{1/2,N}}{\beta}+2W_N+2U_{b,N}
\le C_P\sqrt N,\\
C_P=\frac{2L_{1/2}}{\beta_-}+\frac{45\delta}{\beta_-}
+2w_0+2w_1+2A_0+2B_b+2C_b.
\end{gathered}
\tag{6}
\]
Indeed \(\log N\le\sqrt N\), \(N^\delta\le\sqrt N\), and \(N^{-\delta}\le\sqrt N\). The proof averages the two Gibbs variational identities and uses \(H(p)+\sum p_\xi S(\sigma_\xi)-S(\rho)\ge0\). This is why no uncancelled label entropy is added to (6). Equality \(\delta=1/2\) is allowed in every displayed estimate.

## Full physical separation

Use the ambient corner squares from the canonical transport theorem, now with Gram coefficient \(g_N\). Their excess over \(U_\xi(z)\) is independent of the translated centers:
\[
\begin{gathered}
V=V_G+V_F,\qquad
V_G=\frac{g_NN^2}{\alpha(1-\alpha)}\|Q_A-\alpha Q\|_{\rm F}^2,\qquad
V_F=\frac{\kappa_F}{N^2a(1-a)}(F_A-aF)^2,\\
B_G:=\langle V_G\rangle_{\bar\rho}
\le32\kappa_0C_4\frac{n-n^{-1}}{1+x}N^{-\delta}
\le16\kappa_0C_4N^{1-\delta},\\
B_F:=\langle V_F\rangle_{\bar\rho}
\le C_Y\kappa_FC_R,\qquad
C_Y=\frac{16\cdot213888}{9},\qquad B=B_G+B_F.
\end{gathered}
\tag{7}
\]
The Gram inequality is the frozen scalar variance estimate, using \(\langle(\operatorname{tr}Q)^2\rangle\le C_4\) and \(n/(1+n/N)\le N/2\). It requires only the existing fourth-radius moment. The new all-rank Yukawa theorem proves
\(\mathbb E(F_{A,U}-aF)^2\le C_YNa(1-a)R^2I\);
physical support and the actual preserved radius mean give the second bound. No preservation of the squared Yukawa deviation is asserted.

At every finite rank, \(g_N>0\). Both original and separated Hamiltonian form sums therefore have the common domain
\[
\mathcal D_N=\mathcal Q_{\rm phys}(H)\cap\mathcal Q(R^4).
\tag{8}
\]
The Gram pin controls a positive multiple of \(R^4\) up to a label-dependent scalar. Every added Yukawa square is bounded by a fixed-rank multiple of \(R^2+1\), and \(H\ge Nm^2R^2/2\) on the full singlet space. This proves closedness and common-domain equality at each finite rank; no uniform lower bound on \(g_N\) is needed or claimed. Ambient squares are taken before physical restriction. The mixed remainder \(F-F_A\) still acts on corner modes.

Write \(\diamond\in\{\mathrm{pin},\mathrm{sep}\}\), \(V^{\rm pin}=0\), \(V^{\rm sep}=V\), \(B^{\rm pin}=0\), and \(B^{\rm sep}=B\). Define positive-pin heat traces and their genuine normalized label laws by
\[
\begin{gathered}
\widehat Z_\xi^\diamond(z)
=\operatorname{Tr}_{\rm phys}e^{-\beta(H+U_\xi(z)+V^\diamond)},\qquad
\Gamma_\xi^\diamond(z)=
\frac{e^{-\beta(H+U_\xi(z)+V^\diamond)}}{\widehat Z_\xi^\diamond(z)},\\
\mathcal Z^\diamond(z)=\sum_\xi\widehat Z_\xi^\diamond(z),\qquad
r_\xi^\diamond(z)=\widehat Z_\xi^\diamond(z)/\mathcal Z^\diamond(z),\\
\mathfrak D^\diamond(z)
:=D(p\Vert r^\diamond(z))
+\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma_\xi^\diamond(z))\\
=\log\frac{\mathcal Z^\diamond(z)}Z
+\beta\bigl(W_N+\overline U(z)+B^\diamond\bigr)
-H(p)-\delta S\\
\le C_N^\diamond:=
\ell_{1,N}+\beta\bigl(W_N+U_{b,N}+B^\diamond\bigr),
\qquad
\delta S=\sum_\xi p_\xi S(\sigma_\xi)-S(\rho).
\end{gathered}
\tag{9}
\]
The actual probabilities are unchanged. Min–max gives
\(0<\widehat Z_\xi^{\rm sep}\le\widehat Z_\xi^{\rm pin}\le Z\)
and \(\mathcal Z^{\rm sep}\le\mathcal Z^{\rm pin}\le e^{\ell_{1,N}}Z\).
The actual branch trial bounds each log heat trace below by minus its actual positive energy; (2), (5), and (7) make those energy means finite. The upper heat bound and the unchanged entropy bounds then prove all countable logarithmic and relative-entropy terms finite before subtraction. These are genuine restricted-form Gibbs states, not projected ambient heat operators.

In particular the exact replacement record retains its complete heat change:
\[
\mathfrak D^{\rm sep}(z)
=\mathfrak D^{\rm pin}(z)+\beta B
+\log\frac{\mathcal Z^{\rm sep}(z)}{\mathcal Z^{\rm pin}(z)}.
\tag{10}
\]
The old-law variant uses \(r^{\rm pin}(z)\) with separated Gibbs blocks and has the different heat term \(\sum p_\xi\log(\widehat Z_\xi^{\rm sep}/\widehat Z_\xi^{\rm pin})\). Its upper bound is the same. Neither identity uses a relative-entropy triangle. Also (9) gives the retained same-rank sandwich
\(-\beta(W_N+\overline U(z)+B^\diamond)\le\log(\mathcal Z^\diamond(z)/Z)\le\ell_{1,N}\).

For constants containing only the stated fixed parameters, put
\[
\begin{gathered}
C_I=L_1+\frac{45\delta}{2}
+\beta_+(w_0+w_1+A_0+B_b+C_b),\\
C_S=C_I+\beta_+(16\kappa_0C_4+C_Y\kappa_FC_R),\\
C_N^{\rm pin}\le C_I\sqrt N,\qquad
C_N^{\rm sep}\le C_SN^{1-\delta}.
\end{gathered}
\tag{11}
\]
This uses \(\sqrt N\le N^{1-\delta}\) and the explicit bound (7). At \(\delta=1/2\), both entire records are \(O(\sqrt N)\). The separated record already includes the complete input-record allowance; it is not added to that allowance a second time.

## Countable source comparison

For each chosen family, the linear-source Hamiltonian and its fixed-law pressure are
\[
\begin{gathered}
K_\xi^\diamond(z)=H+U_\xi(0)+V^\diamond+N^2\operatorname{tr}(SQ)+uF\\
=H+U_\xi(z)+V^\diamond+s_\xi(z)I,\\
s_\xi(z)=N^2\left[
\operatorname{tr}(SC_j)+uc_r-\frac{\|S\|^2}{4g_N}
-\frac{u^2}{4\kappa_F}\right],\\
\Psi^\diamond(z)=\sum_\xi p_\xi
\left[\log\widehat Z_\xi^\diamond(z)-\beta s_\xi(z)\right],\qquad
\mathcal P_z^\diamond=\bigoplus_\xi p_\xi\Gamma_\xi^\diamond(z).
\end{gathered}
\tag{12}
\]
Only the positive-pin total heat in (9) defines \(r^\diamond\). The source-inclusive individual heat traces have the additional binwise scalar and are averaged with the original law \(p\). In particular the Gram quadratic scalar is of order \(N^\delta\) on the band and is retained.

Here is the required countable domination before differentiation. Choose slightly larger source bounds \(b'_G,b'_F\), and set \(E_\xi=\langle H\rangle_{\sigma_\xi}\), \(U_\xi^0=\langle U_\xi(0)\rangle_{\sigma_\xi}\), \(v_\xi^\diamond=\langle V^\diamond\rangle_{\sigma_\xi}\). Smaller-temperature convexity and the actual branch trial give
\[
\begin{gathered}
\langle H+U_\xi(z)+V^\diamond\rangle_{\Gamma_\xi^\diamond(z)}
\le M_\xi^\diamond,\\
M_\xi^\diamond=
\frac2\beta[\log Z(\beta/2)]_+
+2E_\xi+4U_\xi^0+2v_\xi^\diamond
+\frac{(b'_G)^2}{\kappa_0}N^\delta
+\frac{(b'_F)^2}{\kappa_F},\qquad
\sum_\xi p_\xi M_\xi^\diamond<\infty.
\end{gathered}
\tag{13}
\]
The coefficient of the extra separation expectation is two, since it is not translated. The squared source insertion is dominated by \(M_\xi^\diamond\) and the actual center second moments using the weighted pin-square inequality. Translated center shifts are bounded by constants times \(N^{\delta-1}\) and \(N^{-1}\). The branch heat trial and scalar in (12) also dominate the functions. Thus the common-domain Duhamel formula differentiates the countable pressure, with endpoints obtained from the larger band. The same bounds justify its second derivative if the coarser Hessian estimate is used.

The half-strength argument applied to the complete positive separated pin has its own moment bound:
\[
\begin{gathered}
\sum_\xi p_\xi
\langle U_\xi(z)+V^\diamond\rangle_{\Gamma_\xi^\diamond(z)}
\le P_{b,N}^\diamond:=P_{b,N}+2B^\diamond,\\
P_{b,N}^{\rm pin}\le C_P\sqrt N,\qquad
P_{b,N}^{\rm sep}\le C_{P,S}N^{1-\delta},\qquad
C_{P,S}=C_P+32\kappa_0C_4+2C_Y\kappa_FC_R.
\end{gathered}
\tag{14}
\]
Indeed the auxiliary heat sum for \(\eta[U_\xi(z)+V^\diamond]\) is bounded by the original \(\eta U_\xi(z)\) lattice sum, by positive form ordering. The actual trial now has cost \(\overline U+B^\diamond\). Since \(U_\xi(z)\le U_\xi(z)+V^\diamond\), (14) also bounds the original translated pin evaluated in the chosen reference family. No moment is transferred from one family to the other.

For a segment \(z_t=z_0+t\Delta z\) within the band, define
\(A_\Delta=\|\Delta S\|^2/g_N+(\Delta u)^2/\kappa_F\),
\(G_\Delta=N^2\operatorname{tr}(\Delta S Q)+\Delta u F\), and
\[
\begin{gathered}
e^\diamond(t)=\sum_\xi p_\xi
\left\langle G_\Delta-
N^2\bigl[\operatorname{tr}(\Delta S C_j(S_t))+\Delta u\,c_r(u_t)\bigr]
\right\rangle_{\Gamma_\xi^\diamond(z_t)},\\
|e^\diamond(t)|\le N\sqrt{P_{b,N}^\diamond A_\Delta},\\
D(\mathcal P_{z_0}^\diamond\Vert\mathcal P_{z_1}^\diamond)
=\Psi^\diamond(z_1)-\Psi^\diamond(z_0)-D\Psi^\diamond(z_0)[\Delta z]\\
=\beta\int_0^1(e^\diamond(0)-e^\diamond(t))\,dt
+\frac{\beta N^2}{4}A_\Delta\\
\le2\beta N\sqrt{P_{b,N}^\diamond A_\Delta}
+\frac{\beta N^2}{4}A_\Delta.
\end{gathered}
\tag{15}
\]
Weighted Cauchy–Schwarz on the two commuting original pin observables proves the first-moment bound. The positive scalar drift is exact: the translated center at \(t=0\) minus that at \(t\), contracted with \(\Delta z\), is \(tN^2A_\Delta/2\). Integrating the finite first derivative proves the identity. Reversing the segment gives the same upper bound in the other direction. The original first-order heat term in the Bregman identity remains explicit.

For \(\|\Delta S\|\le s_G/N\), \(|\Delta u|\le s_F/N\), put \(A_*=s_G^2/\kappa_0+s_F^2/\kappa_F\). Then \(N^2A_\Delta\le A_*N^\delta\), and
\[
\begin{aligned}
D(\mathcal P_{z_0}^{\rm pin}\Vert\mathcal P_{z_1}^{\rm pin})
&\le2\beta_+\sqrt{C_PA_*}\,N^{1/4+\delta/2}
+\frac{\beta_+A_*}{4}N^\delta,\\
D(\mathcal P_{z_0}^{\rm sep}\Vert\mathcal P_{z_1}^{\rm sep})
&\le2\beta_+\sqrt{C_{P,S}A_*}\,\sqrt N
+\frac{\beta_+A_*}{4}N^\delta.
\end{aligned}
\tag{16}
\]
The earlier Hessian argument alone gives only \(O(N)\) for separated Gram source steps: its bound is \(\beta^2N^2P_{b,N}^{\rm sep}A_\Delta/2\). Equation (15) is a stronger finite-segment estimate and removes that loss. It proves neither a smaller local susceptibility nor a cancellation of the first-order term.

There is also a useful pressure identity centered on the actual physical state. Set \(A^\diamond(z)=\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma_\xi^\diamond(z))\) and \(\mathcal C_N^\diamond(z)=\ell_{1,N}+\beta(W_N+\overline U(z)+B^\diamond)\), so \(0\le A^\diamond(z)\le\mathcal C_N^\diamond(z)\le C_N^\diamond\). Both channels preserve the means of \(Q\) and \(F\). Subtracting the two finite actual Gibbs identities gives
\[
\begin{gathered}
\Psi^\diamond(z_1)-\Psi^\diamond(z_0)
=-\beta\left[N^2\operatorname{tr}(\Delta S\langle Q\rangle_\rho)
+\Delta u\langle F\rangle_\rho\right]
+A^\diamond(z_1)-A^\diamond(z_0),\\
-\mathcal C_N^\diamond(z_0)\le
A^\diamond(z_1)-A^\diamond(z_0)
\le\mathcal C_N^\diamond(z_1).
\end{gathered}
\tag{17}
\]
Either endpoint-specific bound may be replaced by the common band bound. The absolute remainder is bounded by the larger endpoint budget, not their sum. This complementary finite comparison retains the actual linear heat term and uses no triangle inequality.

## Canonical corner and optional matching

Natural dilation gives the inherited positive corner pin
\[
U_{\xi,N}^A(z)=
\frac{g_N}{c_G}n^2\|Q_n-c_GC_j(S)\|_{\rm F}^2
+\frac{\kappa_F}{c_G}n^2
\left(\frac{F_n}{n^2}-c_G\sqrt x\,c_r(u)\right)^2,
\qquad \frac34\le c_G\le1.
\tag{18}
\]
The same physical Haar cancellation as in the frozen canonical theorem gives the exact actual expectation
\[
\begin{gathered}
\overline U_A(z)=
\alpha\overline U_G(z)+(1-\alpha)B_G
+a\overline U_F(z)+(1-a)B_F,\\
\overline U_A(0)\le
\kappa_0\left(\frac{225}{2}+32kC_4\right)N^{-\delta}
+\frac52\kappa_F+C_Y\kappa_FC_R=O_k(1),\\
\overline U_A(z)\le
\kappa_0\left(\frac{225}{2}+32kC_4\right)N^{-\delta}
+\frac{\sqrt{45}\,b_G+b_F}{2}
+\frac52\kappa_F+\frac{b_F^2}{4\kappa_F}
+C_Y\kappa_FC_R+\frac{b_G^2}{4\kappa_0}N^\delta
=O_k(1+N^\delta).
\end{gathered}
\tag{19}
\]
For the Gram separation factor, the exact simplification is
\((1-\alpha)(n-n^{-1})/(1+x)=k\alpha/x\), and \(\alpha/x\le1\).
The canonical Gram part alone is \(O_k(N^{-\delta})\) at zero source.

Keep the actual new charge law, paired carriers, conditional boundary states, and charge coherence. Let \(\mathcal C_{\theta,\xi}\) be the complete unpinned-corner charged heat/carrier/relative-entropy combination of the canonical theorem, with fixed \(0\le\theta\le1\), and let superscript \(A\) replace its corner Gibbs factors by the canonical pin (18). The exact finite identity is
\[
\mathcal C_{\theta,\xi}
=\mathcal C_{\theta,\xi}^A
+\beta\langle U_{\xi,N}^A(z)\rangle_{\mu_{A,\xi}}
+\log\frac{Z_{s,\xi}^A(z)}{Z_n^s}.
\tag{20}
\]
Both the sector and joint relative entropy change by the same pin energy plus charged heat-log ratio. Changing the heat coefficient simultaneously cancels all charged ratios, leaving the nonpositive singlet ratio in (20). Its average is finite: actual sector trials control the multiplicity logarithms, and the invariant Gaussian singlet trial bounds the singlet negative log by \(Cn^2(1+\|C_j(S)\|^2+c_r(u)^2)\). The strengths are bounded above by fixed constants, while the translated center shifts stay bounded; hence the actual center second moments suffice even as \(g_N\) decreases. The positive finite-rank strength still gives the same corner quartic domain. Equation (19), divided by \(d_n\), is therefore a summable signed replacement allowance, \(O_k(N^{-2})\) at zero source and \(O_k(N^{-2+\delta})\) on the band. No small absolute bound on the singlet heat difference is asserted.

No strength matching is necessary for this inherited canonical statement. If one instead chooses the rank-indexed target \(g_n=\kappa_0n^{-\delta}\) at the same inherited center, the exact ratio and complete comparison are
\[
\begin{gathered}
\frac{g_N/c_G}{g_n}=\frac{x^\delta}{c_G},\qquad
t=\frac{g_n}{g_N/c_G}=c_Gx^{-\delta},\\
\mathcal C_{\theta,\xi}^{\rm inh}
=\mathcal C_{\theta,\xi}^{\rm match}
+\beta(t-1)\langle U_{\xi,N,G}^A(z)\rangle_{\mu_{A,\xi}}
+\log\frac{Z_{s,\xi}^{\rm match}(z)}{Z_{s,\xi}^{\rm inh}(z)}.
\end{gathered}
\tag{21}
\]
The heat term is retained with the strength change. Since
\(-\log c_G=\int_n^N2/[s(s^2-1)]\,ds\le[2/(n^2-1)]\log(N/n)\),
one has \(t\ge1\) when \(\delta\ge2/(n^2-1)\). This holds on the fixed-deletion tail; for the primary endpoint \(\delta=1/2\), it holds whenever \(n\ge3\). On that tail the heat correction is nonpositive and \(t-1=O_k(N^{-1})\). The actual matching allowance before normalization is \(O_k(N^{-1-\delta})\) at zero source and \(O_k(N^{-1+\delta})\) on the band. The finite prefix still obeys the exact identity, and direct unpinned-to-matched replacement is valid there. This optional comparison introduces no second full-reference record budget and no identification of lower-rank instrument laws.

## Summability and retained expression

For fixed deletion \(k\) and all \(N\ge k+2\), \(n/N\ge2/(k+2)\) and \(d_n\ge3n^2/4\). Hence
\[
\frac1{d_n}\le\frac{(k+2)^2}{3N^2}.
\tag{22}
\]
All constants in (11), (16), and (19) are explicit in the fixed parameters and available input moments. At the primary choice \(\delta=1/2\), the resulting scales are:

| Quantity | Proven size before rank normalization | Normalized allowance |
| --- | --- | --- |
| Original complete physical reference record | \(O(\sqrt N)\) | \(O_k(N^{-3/2})\) |
| Full separated physical reference record, including its input cost | \(O(\sqrt N)\) | \(O_k(N^{-3/2})\) |
| Finite source divergence in either chosen family | \(O(\sqrt N)\) | \(O_k(N^{-3/2})\) |
| Actual canonical corner pin at zero source | \(O_k(1)\) | \(O_k(N^{-2})\) |
| Actual canonical corner pin on the source band | \(O_k(\sqrt N)\) | \(O_k(N^{-3/2})\) |

These are available comparisons, not instructions to add duplicate recorded costs. The original and separated records are alternative complete reference budgets; (10) already includes the original budget in the separated one. A sector/joint chain uses the single record of the reference actually selected. Canonical corner replacement changes the canonical heat and relative-entropy factors together, leaving the selected true-reference record remainder unchanged. The instrument's previous \(O(\sqrt N+\log N)\) original-state divergence and \(O_k(\log N/N^2)\) signed entropy allowance also remain unchanged.

For the requested \(\delta=1/4\), the full separated record is \(O(N^{3/4})\), hence \(O_k(N^{-5/4})\) after normalization. Its direct finite-source divergence is already \(O(\sqrt N)\), and the original-family bound is \(O(N^{3/8})\). Thus the quarter exponent no longer balances the strongest estimates once (15) is available. The endpoint \(\delta=1/2\) makes the scalar separation and source-band pin costs both at most the existing \(O(\sqrt N)\) input-work scale. No claim outside the checked range \(0<\delta\le1/2\) is needed here.

The additional single-trace Gibbs moment is unnecessary for these summable reference-separation allowances. The moment itself has not been proved. The mixed Yukawa remainder, original interaction, and full singlet constraint persist in the true separated references. The true boundary modular, charged heat/carrier, interaction, overlap, and first-order pressure contributions still require a combined upper estimate. Neither the source Bregman remainder nor the actual linear heat term in (17) is discarded. These results do not establish the full pressure limit, energy limit, mass removal, or low-temperature coefficient.

## Independent check

The complete twenty-two-equation assembly passed the author's readback, three independent complete-file reads, and the root's full review. The source derivation, separation check, and canonical accounting passed additional independent reads, including this author's full read of all thirty-two, twenty-seven, and sixteen equations respectively. These checks cover the explicit strength dependence, common finite-rank domain, exact countable record and pressure identities, separated-family moment, positive center drift, maximum endpoint budget, inherited canonical normalization, optional strength matching, and summable endpoint. The checked range remains \(0<\delta\le1/2\), and the primary strength is \(g_N=\kappa_0/\sqrt N\).

This canonical source preserves the checked mathematical body of the [assembled response](../msg/weak-gram-joint-response18.md). Its separate [canonical review](weak-gram-joint-transport-review.md) records the complete review of the promoted source.
