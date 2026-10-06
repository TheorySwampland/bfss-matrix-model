# Conditional corner energy floor

A finite-rank uncertainty inequality gives an explicit sufficient condition for a positive energy residual after optimizing every conditional corner under scalar dilation. The condition compares the original ensemble's energy and kinetic mean. It holds for arbitrary finite or countable physical ensembles, includes optional bosonic inversion, and has a uniform error for the actual Gaussian-conditioned Gibbs ensemble. It does not determine the sign of the complete retained pressure defect.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), continuation instruction, and new [independent floor calculation](../msg/gram-quartic-floor-check18.md) were read. The [operator audit](operator-audit.md#positivity) supplies physical massless positivity and the prescribed form realization. The completed [corner coupling flow](corner-coupling-flow.md#dilation) supplies the exact Haar coefficients, and [corner dilation slack](corner-dilation-slack.md#sector-entropy) supplies their charged relative-entropy accounting. Those completed proofs are inputs. This note proves the additional uncertainty and ensemble optimization statements; its [independent review](conditional-corner-energy-floor-review.md) checks the complete source.

## Physical ensemble

Fix \(N>n\ge2\), \(m>0\), \(d=N^2-1\), \(x=n/N\), and \(\alpha=(n^2-1)/d\). Each traceless Hermitian matrix is identified with its real orthonormal color vector in \(\mathbb R^d\). Use the original Hamiltonian \(H_{N,m}=T+V+F+M\), with

\[
\begin{aligned}
T&=\frac1{2N}\sum_{I=1}^9|P_I|^2,\qquad
V=\frac N4\sum_{I,J}\|[X_I,X_J]\|_{\mathrm{HS}}^2,\qquad
M=\frac{Nm^2}{2}\sum_I|X_I|^2,\\
G&=\sum_{I,J}\bigl(|X_I|^2|X_J|^2-\langle X_I,X_J\rangle^2\bigr),\qquad
W=\frac{N^2G-4V}{2(N^2-4)}.
\end{aligned}
\tag{1}
\]

Both spatial sums are ordered. In particular each unordered pair occurs twice in \(G\). The fermion space and the signed Yukawa term \(F\) remain the original ones.

Let \(\{p_j,\rho_j\}\) be a finite or countable ensemble of normalized states on the prescribed full rank-\(N\) singlet space. Assume finite ensemble averages of \(T,V,M,|F|,W\). Symbols \(t_j,v_j,\mu_j,f_j,e_j,w_j\) denote the corresponding scalar expectations divided by \(N^2\), so \(e_j=t_j+v_j+\mu_j+f_j\). A bar denotes the \(p_j\)-average. In particular \(f_j\) is signed and is not discarded.

Take each complete rank-\(n\) corner marginal, retain every corner fermion, and apply the natural coordinate dilation \(x^{-1/2}\). Its energy after an additional scalar dilation \(r>0\) is exactly \(\alpha N^2q_{x,j}(r)\), where

\[
q_{x,j}(r)
=t_jr^{-2}+[xv_j+(1-x)w_j]r^4+\sqrt{x}\,f_jr+\mu_jr^2.
\tag{2}
\]

The Haar coefficient identity needs gauge invariance and the finite indicated moments, not the Gibbs property. A genuine singlet state has that invariance. Equation (4) below gives finite \(G\) from finite \(W\), and orthogonal corner projection contracts every exterior product \(X_I\wedge X_J\). Thus the corner quartics are bounded at fixed ranks by a constant times \(G\), and the Haar formulas extend by form approximation without a separate fourth radial moment assumption. The corner itself may carry charge.

There are two allowed optimization classes. For scalar dilation alone, set \(\widehat f_j=f_j\). If bosonic inversion is also permitted, set \(\widehat f_j=-|f_j|\). Inversion acts on the bosons by \(X\mapsto-X\), leaves the fermions unchanged, and commutes with the full gauge action. It preserves \(T,V,M,W\) and reverses \(F\). For every \(r>0\), choosing the negative sign minimizes the Yukawa contribution, so this choice describes the entire inversion-and-dilation family. Write \(\widehat q_{x,j}\) for (2) with this selected \(\widehat f_j\), and define

\[
b_j=e_j-\min_{s>0}\widehat q_{1,j}(s),\qquad
\mathcal R_j=\min_{r>0}\widehat q_{x,j}(r)-e_j.
\tag{3}
\]

Here \(b_j\ge0\) is total extracted full physical work, normalized by \(N^2\), measured from the original branch. In the second class it includes both inversion and subsequent full dilation. The residual \(\mathcal R_j\) likewise compares the optimized corner energy per \(\alpha\) with the original full energy. Before further dilation, full inversion extracts \(2(f_j)_+\), while corner inversion extracts \(2\sqrt{x}(f_j)_+\) per \(\alpha N^2\). Full inversion factors across the color cut and commutes with the natural corner dilation, so (2) retains both factors correctly.

## Scale-invariant uncertainty

For Hermitian \(A,B\), replace \(B\) by its component perpendicular to \(A\), which leaves the commutator unchanged. In a basis diagonalizing \(A\), every squared eigenvalue gap is at most \(2|A|^2\). The resulting pointwise inequalities are

\[
\|[A,B]\|_{\mathrm{HS}}^2
\le2\bigl(|A|^2|B|^2-\langle A,B\rangle^2\bigr),\qquad
V\le\frac N2G,\qquad
\frac{N}{2(N+2)}G\le W\le\frac{N^2}{2(N^2-4)}G.
\tag{4}
\]

The case \(A=0\) is immediate. In particular \(W\ge0\), and its multiplication form domain agrees with that of \(G\) at every fixed \(N\ge3\).

Fix \(X_1=y\), with \(R=|y|\). The pairs involving flavor 1 give \(G\ge2\sum_{J=2}^9|y\wedge X_J|^2\). For \(\lambda>0\), each of the \(d-1\) directions transverse to \(y\) in each remaining flavor is an oscillator of frequency \(2R\sqrt{\lambda/N}\). Dropping only the nonnegative longitudinal kinetic terms therefore gives the fiberwise form bound

\[
T+\lambda G
\ge T_1+\sum_{J=2}^9\left(T_J+2\lambda|y\wedge X_J|^2\right)
\ge T_1+8(d-1)\sqrt{\lambda/N}\,R.
\tag{5}
\]

This applies the oscillator inequality at each fixed \(y\). No derivative of a \(y\)-dependent change of coordinates is taken.

The vector-valued Hardy inequality in the remaining \(d\)-dimensional variable is \(T_1\ge(d-2)^2/(8NR^2)\). It follows by expanding the nonnegative integral of \(|\nabla\psi+(d-2)y\psi/(2R^2)|^2\), first away from the origin and then by approximation. Minimizing the resulting scalar function of \(R\) proves

\[
\begin{aligned}
T+\lambda G
&\ge\inf_{R>0}
\left\{\frac{(d-2)^2}{8NR^2}
+8(d-1)\sqrt{\lambda/N}\,R\right\}\\
&=3\,2^{1/3}[(d-2)(d-1)]^{2/3}
\lambda^{1/3}N^{-2/3}.
\end{aligned}
\tag{6}
\]

These inequalities hold first on compactly supported smooth spinor-valued functions. Cutoff and smooth approximation in the positive polynomial form sum extend them to the intersection of the kinetic and \(G\) form domains. Hardy's singular term is bounded by the kinetic form. Restriction to singlets preserves the inequality, and spectral decomposition gives the same expectation inequality for mixed states. No radial-moment or Gibbs assumption enters (4)–(6).

Apply (6) with \(\lambda N/[2(N+2)]\) and use (4). For every normalized state with finite \(T,W\),

\[
t+\lambda w\ge A_N\lambda^{1/3},\qquad
A_N^3=
27\frac{N}{N+2}
\left(1-\frac3{N^2}\right)^2
\left(1-\frac2{N^2}\right)^2.
\tag{7}
\]

Optimizing the scalar right side after subtracting \(\lambda w\) yields the finite-rank floor

\[
\boxed{
t^2w\ge c_N,\qquad
c_N=
4\frac{N}{N+2}
\left(1-\frac3{N^2}\right)^2
\left(1-\frac2{N^2}\right)^2.
}
\tag{8}
\]

A vanishing \(w\) is excluded directly by (7). For \(w>0\), the optimization gives \(t^2w\ge4A_N^3/27\). All positive factors in \(c_N\) increase with \(N\), so \(c_N\ge c_3=784/1215\) and \(c_N\to4\). A common coordinate dilation sends \(t\) to \(s^{-2}t\) and \(w\) to \(s^4w\); hence (8) is invariant under every such dilation. It is also invariant under bosonic inversion.

The separately proved [matrix Gram Hardy bound](matrix-gram-hardy.md#bracket-quartic), equation (13), and its completed [independent review](matrix-gram-hardy-review.md) give the stronger large-rank constant

\[
t^2w\ge\widehat c_N,\qquad
\widehat c_N=
\frac{729}{16}\frac{N}{N+2}
\left(1-\frac{11}{N^2}\right)^4,\qquad N\ge4.
\]

It has the same finite-\(T,W\) hypotheses and is valid on every ambient state. Combining the two established inequalities gives the admissible constant

\[
\widetilde c_N=
\begin{cases}
784/1215,&N=3,\\
\max\{c_N,\widehat c_N\},&N\ge4,
\end{cases}
\qquad
t^2w\ge\widetilde c_N,
\qquad
\widetilde c_N\longrightarrow\frac{729}{16}.
\]

This narrow corollary imports the reviewed matrix theorem; its regularized determinant proof is not repeated here. The product remains invariant under both allowed operations, so the subsequent conditional argument applies with either constant and requires no further change.

## Physical minimization

Massless positivity on the full physical space gives a useful weighted inequality. Apply a full dilation to a physical state and its bosonically inverted image. Multiplying their massless energy inequalities by \(s^2\), and then putting \(u=s^3\), gives \(t+u^2v\pm uf\ge0\) for every \(u>0\). Optimizing in \(u\) proves

\[
|f|\le2\sqrt{tv},\qquad
e\ge(\sqrt t-\sqrt v)^2+\mu,\qquad
v\le(\sqrt t+\sqrt e)^2.
\tag{9}
\]

Only full rank-\(N\) singlet positivity was used. It follows, in particular, that the corner polynomial (2) is nonnegative: its first, quartic \(xv\), and Yukawa terms are bounded below by \((\sqrt t\,r^{-1}-\sqrt{xv}\,r^2)^2\), and its other terms are nonnegative. The same holds after the sign selection.

For each occupied branch, \(t_j,\mu_j>0\). A normalized \(L^2\) state cannot have zero kinetic expectation or position support only at the origin. Its selected full energy has

\[
\widehat q_{1,j}''(s)
=6t_js^{-4}+12v_js^2+2\mu_j>0,
\qquad
\widehat q_{1,j}(s)\longrightarrow+\infty
\quad(s\downarrow0\ \text{or}\ s\uparrow\infty).
\tag{10}
\]

Thus there is a unique finite minimizing scale \(s_j\). The same argument gives a unique positive minimizer of each selected corner polynomial, since its quartic coefficient is nonnegative. First make the optional sign selection and then dilate the entire physical branch by \(s_j\). Denote its moments by stars. Finite scalar dilations and inversion preserve the needed form domain and physical support. The energy minimum gives the exact relations

\[
\begin{gathered}
e_j^*=e_j-b_j,\qquad
-2t_j^*+4v_j^*+f_j^*+2\mu_j^*=0,\qquad
(t_j^*)^2w_j^*=t_j^2w_j,\\
q_{x,j}^*(r)=\widehat q_{x,j}(s_jr),\qquad
\inf_rq_{x,j}^*(r)=\inf_r\widehat q_{x,j}(r).
\end{gathered}
\tag{11}
\]

Consequently \(0\le e_j^*\le e_j\) and \(0\le b_j\le e_j\). The derivative in (11) is exact for the optimized branch; it is not an assumed conditional Gibbs identity.

The mean optimized kinetic energy remains controlled without restricting rare branches. If \(s_j\ge1\), then \(t_j^*\le t_j\). Otherwise the exact virial identity and \(0\le\mu_j^*\le e_j^*\le e_j\) give

\[
t_j^*
=v_j^*+\frac{e_j^*+\mu_j^*}{3}
\le v_j+\frac23e_j
\le t_j+2\sqrt{t_je_j}+\frac53e_j.
\]

The same argument applies with inversion: it leaves \(t_j,v_j\) unchanged and only decreases the pre-minimization energy. Cauchy–Schwarz therefore gives

\[
\overline{t^*}\le C_*,
\qquad
C_*:=\bar t+2\sqrt{\bar t\,\bar e}+\frac53\bar e.
\tag{12}
\]

The mean optimized \(v^*,\mu^*,|f^*|\) is finite by (9), (11), and (12). A finite mean \(w^*\) is not needed below; an individual \(w_j^*\) is finite for each occupied branch.

## Virial branch bound

Consider any physical branch satisfying exact virial, and omit its star. Solving for \(t,f\) in terms of \(v,\mu,e\) rewrites (2) exactly as

\[
\begin{aligned}
q_x(r)={}&(r^{-1}-\sqrt{x}\,r^2)^2v\\
&+\frac{r^{-2}+2\sqrt{x}\,r}{3}e
+\frac{r^{-2}+3r^2-4\sqrt{x}\,r}{3}\mu
+(1-x)wr^4.
\end{aligned}
\tag{13}
\]

All four coefficients are nonnegative. For the mass coefficient, multiply by \(3r^2\) and use \((r-1)^2(3r^2+2r+1)=1+3r^4-4r^3\), together with \(\sqrt{x}\le1\). In addition \(e\ge\mu\) and \(t=v+(e+\mu)/3\).

Fix any common \(0<c\le\widetilde c_N\), so \(t^2w\ge c\), and write \(h=1-x\). On \(0<r\le1/2\), the coefficients in \(q_x(r)-e\) dominate those of \(t/(8r^2)\). Explicitly,

\[
\begin{aligned}
(r^{-1}-\sqrt{x}\,r^2)^2&\ge\frac1{8r^2},\\
r^{-2}+2\sqrt{x}\,r-3&\ge\frac1{8r^2},\\
r^{-2}+3r^2-4\sqrt{x}\,r&\ge\frac1{8r^2}.
\end{aligned}
\tag{14}
\]

For the first inequality use \((1-\sqrt{x}\,r^3)^2\ge(7/8)^2\). For the second use \((7/8)r^{-2}-3\ge1/2\). For the third use \((7/8)r^{-2}-4r\ge3/2\). Therefore

\[
q_x(r)-e
\ge\frac{t}{8r^2}+\frac{hc}{t^2}r^4
\ge3\,2^{-8/3}(hc)^{1/3}
\qquad(0<r\le1/2).
\tag{15}
\]

The last minimum is that of \(y/8+hc/y^2\) over \(y=t/r^2>0\).

For \(r\ge1/2\), the energy coefficient in (13) is at least \(x^{1/3}\), while \(1-x^{1/3}\le1-x=h\). Retaining only the energy and \(W\) terms gives

\[
q_x(r)-e
\ge h\left(\frac w{16}-e\right)
\ge h\left(\frac{c}{16t^2}-e\right)
\qquad(r\ge1/2).
\tag{16}
\]

Since \(h^{1/3}\ge h\) and \(e\ge0\), the two ranges imply

\[
\inf_{r>0}q_x(r)-e
\ge h[\kappa_c(t)-e],\qquad
\kappa_c(t)=
\min\left\{3\,2^{-8/3}c^{1/3},\frac{c}{16t^2}\right\}.
\tag{17}
\]

To average with only a first kinetic moment, let \(u=(c/4)^{1/3}\) and define

\[
\Phi_c(t)=
\begin{cases}
3u/4-t/2,&0\le t\le u,\\
c/(16t^2),&t\ge u.
\end{cases}
\tag{18}
\]

The two pieces have the same value \(u/4\) and derivative \(-1/2\) at \(u\). The linear piece is the tangent to \(c/(16t^2)\) there, and it is at most \(3u/4=3\,2^{-8/3}c^{1/3}\). Thus \(\Phi_c\) is positive, decreasing, and convex, with \(\Phi_c\le\kappa_c\).

## Ensemble bound

Apply (17)–(18) to the optimized physical branches in (11). Their common scale-invariant floor is still \(c\). By reparametrization of the corner scale,

\[
\begin{aligned}
\mathcal R_j
&=\inf_rq_{x,j}^*(r)-e_j^*-b_j\\
&\ge(1-x)[\Phi_c(t_j^*)-e_j^*]-b_j.
\end{aligned}
\tag{19}
\]

Every average here is well defined. In particular \(\inf_r\widehat q_{x,j}(r)\ge0\) by (9), and testing \(r=1\) gives a finite averaged upper bound from the original ensemble moments. Also \(b_j\le e_j\), and \(\Phi_c\) is bounded. Jensen's inequality, its monotonicity, (12), and \(\overline{e^*}=\bar e-\bar b\) now prove

\[
\boxed{
\overline{\mathcal R}
\ge(1-x)[\Phi_c(C_*)-\bar e]-x\bar b.
}
\tag{20}
\]

This proves the same bound for both optimization classes. In the inversion class, the original energy in (19) is still \(e_j\), and the total \(b_j\) includes the inversion work. The factor \(x\bar b\) in (20) comes from the exact subtraction in (19); it does not identify the full inversion energy with the corner inversion energy.

In particular, if numbers \(\delta>0\) and \(\eta\ge0\) obey

\[
\bar e\le\Phi_c(C_*)-\delta,\qquad
\bar b\le\eta(1-x),
\]

then

\[
\overline{\mathcal R}\ge(1-x)(\delta-x\eta).
\tag{21}
\]

This is the precise low-energy condition. Bounded kinetic mean alone, or a statement that the energy is small without comparison to \(\Phi_c(C_*)\), does not establish it.

## Actual Gaussian ensemble

For the actual full-singlet Gibbs state \(\rho=\rho_{N,m,\beta}\), the [Gaussian conditioning construction](gaussian-gram-conditioning.md) provides countable physical branches with exact IMS increase \(e_\epsilon\), finite bin entropy \(H(J)\), preserved averaged multiplication moments, and

\[
\sum_jp_jD(\rho_j\Vert\rho)
\le\beta e_\epsilon+H(J),\qquad
\bar t=\frac{\langle T\rangle_\rho+e_\epsilon}{N^2},\qquad
\bar e=\frac{\langle H_{N,m}\rangle_\rho+e_\epsilon}{N^2}.
\tag{22}
\]

For either optimization class, let \(\rho_j^*\) be the full physical output used in (11). Its entropy equals that of \(\rho_j\). Subtracting the two finite Gibbs relative-entropy identities gives the exact branch accounting

\[
D(\rho_j\Vert\rho)
=\beta N^2b_j+D(\rho_j^*\Vert\rho).
\]

Nonnegativity and countable summation therefore prove the single work allowance

\[
0\le\bar b\le\frac{e_\epsilon+\beta^{-1}H(J)}{N^2}.
\tag{23}
\]

In the inversion class this pays for both operations together. It does not spend separate copies of the allowance.

At fixed \(m>0\) and on a compact positive inverse-temperature interval, take \(\epsilon=1/n\). The actual bounds are \(e_\epsilon\le C\), \(H(J)\le C(1+\log n)\), and \(\bar t+\bar e\le C\), uniformly for \(N>n\). Consequently

\[
\frac{\bar b}{1-x}
\le C\frac{1+\log n}{N(N-n)}
\le C\frac{1+\log n}{n}
\longrightarrow0
\quad\text{uniformly for }N>n.
\tag{24}
\]

Combining (20) and (24), a verified uniform positive margin in \(\Phi_c(C_*)-\bar e\) would force a positive residual for all sufficiently large \(n\), uniformly over the rank ratio. One may choose the rank-independent \(c=784/1215\), or use \(c=\widetilde c_N\to729/16\) in an asymptotic criterion. Existing fixed-mass moment bounds do not establish that margin through the prescribed mass-removal and low-temperature limits.

The actual averaged optimized corner-energy difference has the normalization

\[
\sum_jp_j
\left[
\min_{\text{chosen class}}\langle H_{n,m}\rangle_{A,j}
-\alpha\langle H_{N,m}\rangle_j
\right]
=\alpha N^2\overline{\mathcal R}.
\tag{25}
\]

Thus a margin \(\delta\) in (21) gives a bound proportional to \(\alpha N^2(1-x)\), with the error specified there. The factor \(\alpha\) must be retained when the rank ratio is small.

For the unconditioned actual Gibbs state, full inversion and dilation cannot lower its energy, so \(b=0\), \(f\le0\), and exact virial holds before any optimization. In this case (17)–(18) give the sharper direct bound

\[
\min_rq_x(r)-e\ge(1-x)[\Phi_c(t)-e],
\tag{26}
\]

without replacing \(t\) by \(C_*\). This remains a conditional positivity criterion, not an assertion that its right side is positive for the actual thermal state.

## Scope

The finite-rank bound (8) and the cited matrix-Hardy refinement are unconditional within their stated form domains. The ensemble bound (20) covers every branch-dependent scalar dilation, and optionally bosonic inversion, for the general physical ensembles specified above. Its Gaussian corollary has a uniform normalized work error even when \(n/N\) approaches zero or one.

A positive optimized energy residual under (21) does not force the complete retained pressure defect to be positive. Extracting corner work changes the sector relative entropy by the compensating amount in the exact retained identity. The remaining charged-sector and joint relative entropies, carrier entropy, charged heat factors, overlap correlations, and actual conditional boundary states may still compensate the energy residual. This note neither rules out other transformations nor proves or negates the required full-sequence thermal limit, subsequent regulator removal, or exact low-temperature coefficient.
