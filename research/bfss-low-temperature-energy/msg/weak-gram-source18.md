# Weak Gram source estimate

The complete [strength task](weak-gram-joint-transport-task18.md), [entry](../ENTRY.md), and [problem](../input/problem.md) were read. The [joint pinned comparison](../work/joint-pinned-rank-comparison.md), [canonical corner transport](../work/joint-yukawa-corner-transport.md), and the complete [new Yukawa variance proof](joint-yukawa-rank-one-bound18.md), including its all-rank flag argument, supply the inputs. The complete [direct centered source argument](weak-gram-source-root18.md) was independently checked and is incorporated below. This note recalculates the constants when the auxiliary Gram strength depends on rank. The instrument and actual law remain unchanged.

The requested choice \(\delta=1/4\) gives summable fixed-deletion allowances. A direct centered first-derivative argument improves the finite-source estimate for both original and separated references; it also permits the endpoint \(\delta=1/2\), where the record and source allowances are \(O(\sqrt N)\), with summable \(O(N^{-3/2})\) normalization. No covariance estimate is transferred between those reference families. All source scalars and first-order heat changes are retained.

## Fixed actual law

Fix \(m>0\), \(\beta\in I=[\beta_-,\beta_+]\Subset(0,\infty)\), and
\[
g_N=\kappa_0N^{-\delta},\qquad
\kappa_0>0,\qquad 0<\delta\le\frac12,\qquad
\kappa_F>0,\qquad N\ge2.
\tag{1}
\]
Let \(H=H_{N,m}\), \(d=N^2-1\), and \(\rho=e^{-\beta H}/Z\) on the complete physical singlet space. The actual joint instrument still has Gram resolution \(1/N\) and raw Yukawa width \(N\). Write its complete actual law and branches as \((p_\xi,\sigma_\xi)\), with \(\xi=(j,r)\), centers \(C_j=j/N\), \(c_r=r/N\), and forgotten state \(\bar\rho\). Put \(Q_{IJ}=N^{-1}\operatorname{Tr}(X_IX_J)\), \(R^2=\sum_I\operatorname{Tr}X_I^2\), and \(Y=F/N^2\). Let \(W_N=\operatorname{Tr}H(\bar\rho-\rho)\), \(H_L=H(p)\), and \(\delta S=\sum_\xi p_\xi S(\sigma_\xi)-S(\rho)\). Every quantity in this paragraph is independent of \(g_N\).

Choose the already proved constants \(C_T,C_R,C_4,C_L\) so that
\[
\begin{gathered}
\langle T\rangle_\rho\le C_TN^2,\qquad
\langle R^2\rangle_\rho\le C_RN,\qquad
\langle R^4\rangle_\rho\le C_4N^2,\\
0\le W_N\le w_0+w_1\sqrt N,\qquad
w_0=30+\frac52C_R,\qquad
w_1=\sqrt{540C_TC_R},\\
H_L\le46\log N+C_L,\qquad
-H_L\le\delta S\le\beta W_N.
\end{gathered}
\tag{2}
\]
The work bound follows directly from the explicit instrument theorem, using \(N^2-1\le N^2\). The actual center second moments have a rank-uniform bound. The exact actual pointer estimates needed below are
\[
\begin{gathered}
\sum_\xi p_\xi\langle N^2\|Q-C_j\|^2\rangle_\xi\le225/2,\qquad
\sum_\xi p_\xi\langle N^2(Y-c_r)^2\rangle_\xi\le5/2,\\
\left\|\sum_\xi p_\xi(\langle Q\rangle_\xi-C_j)\right\|
\le\frac{\sqrt{45}}{2N},\qquad
\left|\sum_\xi p_\xi(\langle Y\rangle_\xi-c_r)\right|
\le\frac1{2N},\\
\sum_\xi p_\xi(\|C_j\|^2+c_r^2)<\infty.
\end{gathered}
\tag{3}
\]
The preserved scalar radius moments and the full physical branch support will also be used. No new measurement, bin weighting, or postselection is introduced.

## Positive lattice and actual pin

For a real symmetric flavor source \(S\) and real Yukawa source \(u\), define
\[
\begin{gathered}
C_j(S)=C_j-\frac{S}{2g_N},\qquad
c_r(u)=c_r-\frac{u}{2\kappa_F},\\
U_\xi(z)=g_NN^2\|Q-C_j(S)\|^2
+\kappa_FN^2(Y-c_r(u))^2,\qquad z=(S,u),\\
\widetilde Z_{\xi,\eta}(z)
=\operatorname{Tr}_{\rm phys}e^{-\beta(H+\eta U_\xi(z))},
\qquad \eta>0.
\end{gathered}
\tag{4}
\]
The translated centers use the fixed target strengths \(g_N,\kappa_F\) while the auxiliary factor \(\eta\) varies. At every finite rank \(g_N>0\), and the common positive form domain is \(\mathcal Q(H)\cap\mathcal Q(R^4)\). Indeed the Gram pin has a positive radial quartic coefficient at each label, and \(F^2\le(64d/m^2)H\) on the physical space. There is no assertion about a zero-strength limiting form domain.

The commuting spectral calculus for \(Q,F\) and physical Golden–Thompson inequality give
\[
\begin{gathered}
0<\sum_\xi\widetilde Z_{\xi,\eta}(z)
\le e^{\ell_{\eta,N}(\beta)}Z(\beta),\\
\ell_{\eta,N}(\beta)
=45\log\left(1+\sqrt{\frac{\pi}{\beta\eta\kappa_0}}\,
N^{\delta/2}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta\eta\kappa_F}}\right),\\
\ell_{\eta,N}(\beta)
\le L_\eta+\frac{45\delta}{2}\log N,\qquad
L_\eta=45\log\left(1+\sqrt{\frac{\pi}{\beta_-\eta\kappa_0}}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta_-\eta\kappa_F}}\right).
\end{gathered}
\tag{5}
\]
The Gaussian lattice estimate is uniform over all translated centers. For the last line use \(1+cN^{\delta/2}\le N^{\delta/2}(1+c)\). Thus the rank-dependent lattice loss is logarithmic, with its coefficient explicit.

Fix \(b_G,b_F\ge0\) and the source band \(\|S\|\le b_G/N\), \(|u|\le b_F/N\). Expanding the two squares and using the two mean-bias bounds in (3) gives
\[
\begin{gathered}
\overline U(z):=\sum_\xi p_\xi\langle U_\xi(z)\rangle_{\sigma_\xi}
\le U_{b,N}:=A_0N^{-\delta}+B_b+C_bN^\delta,\\
A_0=\frac{225}{2}\kappa_0,\qquad
B_b=\frac52\kappa_F+\frac{\sqrt{45}\,b_G+b_F}{2}
+\frac{b_F^2}{4\kappa_F},\qquad
C_b=\frac{b_G^2}{4\kappa_0},\\
\overline U(0)\le U_{0,N}:=
\frac{225}{2}\kappa_0N^{-\delta}+\frac52\kappa_F.
\end{gathered}
\tag{6}
\]
The zero-source expectation is bounded. The displayed source-band upper bound is \(O(1+N^\delta)\); it is not replaced by a fixed-strength constant.

Let \(\Gamma_\xi(z)\) be the normalized Gibbs state of \(H+U_\xi(z)\), and normalize only the positive-pin traces:
\[
r_\xi(z)=\frac{\widetilde Z_{\xi,1}(z)}
{\sum_\zeta\widetilde Z_{\zeta,1}(z)}.
\tag{7}
\]
Each occupied branch has finite entropy, energy, and pin expectation, with finite actual means. Its Gibbs trial and positive-pin ordering give
\(-\beta\langle H+U_\xi(z)\rangle_{\sigma_\xi}
\le\log\widetilde Z_{\xi,1}(z)\le\log Z\).
Thus these logarithms are absolutely summable under \(p\) before subtraction. The finite full record identity is
\[
\begin{aligned}
\mathscr R_N(z)
&:=D(p\Vert r(z))+\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma_\xi(z))\\
&=\log\frac{\sum_\xi\widetilde Z_{\xi,1}(z)}Z
+\beta(W_N+\overline U(z))-H_L-\delta S\\
&\le\ell_{1,N}(\beta)+\beta(W_N+U_{b,N})
\le L_1+\frac{45\delta}{2}\log N
+\beta_+(w_0+w_1\sqrt N+U_{b,N}).
\end{aligned}
\tag{8}
\]
At zero source use \(U_{0,N}\) in this bound. The full heat logarithm and the actual label divergence are retained in the identity.

## True pin moment

At the same translated centers, Gibbs convexity between \(\eta=1/2\) and \(\eta=1\) gives
\(\beta\langle U_\xi(z)\rangle_{\Gamma_\xi(z)}/2
\le\log\widetilde Z_{\xi,1/2}(z)-\log\widetilde Z_{\xi,1}(z)\).
The countable log-sum inequality bounds the actual mean of the first logarithm by \(\log\sum_\xi\widetilde Z_{\xi,1/2}-H_L\). The actual branch trial bounds the second from below. Consequently
\[
\begin{gathered}
\sum_\xi p_\xi\langle U_\xi(z)\rangle_{\Gamma_\xi(z)}
\le P_{b,N}:=\frac{2\ell_{1/2,N}(\beta)}{\beta}
+2W_N+2U_{b,N},\\
P_{b,N}\le\widehat P_{b,N}:=
\frac{2L_{1/2}}{\beta_-}
+\frac{45\delta}{\beta_-}\log N
+2w_0+2w_1\sqrt N
+2A_0N^{-\delta}+2B_b+2C_bN^\delta.
\end{gathered}
\tag{9}
\]
The discarded contribution is \(-2(H_L+\delta S)/\beta\le0\). No individual rare-branch moment is bounded uniformly in \(\xi\).

For an explicit rank-independent coefficient, use \(\log N\le(2/e)\sqrt N\), \(N^\delta\le\sqrt N\), and \(N^{-\delta}\le\sqrt N\). This proves
\[
\widehat P_{b,N}\le K_b\sqrt N,\qquad
K_b=
\frac{2L_{1/2}}{\beta_-}
+\frac{90\delta}{e\beta_-}
+2w_0+2w_1+2A_0+2B_b+2C_b.
\tag{10}
\]
All dependence on \(\kappa_0,\kappa_F,\delta\), the source band, and the thermal input constants is visible.

## Scalar and countable derivative

The genuine linear-source Hamiltonian and its pressure are
\[
\begin{gathered}
K_\xi(z)=H+U_\xi(0)+N^2\operatorname{tr}(SQ)+uF
=H+U_\xi(z)+s_\xi(z)I,\\
s_\xi(z)=N^2\left[
\operatorname{tr}(SC_j)+uc_r
-\frac{\|S\|^2N^\delta}{4\kappa_0}
-\frac{u^2}{4\kappa_F}\right],\\
f_\xi(z)=\log\widetilde Z_{\xi,1}(z)-\beta s_\xi(z),
\qquad \Psi_N(z)=\sum_\xi p_\xi f_\xi(z).
\end{gathered}
\tag{11}
\]
The scalar cancels in each normalized Gibbs state and remains in every heat identity. The sum of the genuine linear-source heat traces is not used as a reference label normalization.

Choose strictly larger bands \(b'_G>b_G\), \(b'_F>b_F\), and set
\(E_\xi=\langle H\rangle_{\sigma_\xi}\),
\(U_\xi^0=\langle U_\xi(0)\rangle_{\sigma_\xi}\).
The actual square bound is
\(\langle U_\xi(z)\rangle_{\sigma_\xi}
\le2U_\xi^0+(b'_G)^2/(2g_N)+(b'_F)^2/(2\kappa_F)\).
Positive-pin temperature convexity and the branch trial therefore give, throughout the larger band,
\[
\begin{gathered}
\langle H+U_\xi(z)\rangle_{\Gamma_\xi(z)}
\le M_{\xi,N},\\
M_{\xi,N}=
\frac2\beta[\log Z(\beta/2)]_+
+2E_\xi+4U_\xi^0
+\frac{(b'_G)^2}{\kappa_0}N^\delta
+\frac{(b'_F)^2}{\kappa_F},\qquad
\sum_\xi p_\xi M_{\xi,N}<\infty.
\end{gathered}
\tag{12}
\]
This is an integrable dominator at each finite \(N\). It is not a rank-uniform dominator on different Hilbert spaces.

For a direction \(h=(\mathsf A,v)\), with real symmetric \(\mathsf A\) and real \(v\), define
\[
\begin{gathered}
G_h=N^2\operatorname{tr}(\mathsf A Q)+vF,\qquad
q_N(h)=\frac{N^\delta}{\kappa_0}\|\mathsf A\|^2
+\frac{v^2}{\kappa_F},\\
\left[G_h-N^2\{\operatorname{tr}(\mathsf A C_j(S))+vc_r(u)\}\right]^2
\le N^2q_N(h)U_\xi(z),\\
\sum_\xi p_\xi\operatorname{Cov}_{{\rm KM},\Gamma_\xi(z)}(G_h,G_h)
\le N^2q_N(h)P_{b,N}.
\end{gathered}
\tag{13}
\]
The square inequality is weighted Cauchy–Schwarz on the commuting Gram and Yukawa multiplication observables. Kubo–Mori covariance is no greater than the variance, which is no greater than the displayed second moment about any scalar center.

To make the countable derivative justification explicit, set
\[
\begin{gathered}
L_{\xi,N}(h)=
N^2(\|\mathsf A\|\|C_j\|+|v||c_r|)
+\frac N2\left(\frac{\|\mathsf A\|b'_G}{g_N}
+\frac{|v|b'_F}{\kappa_F}\right),\\
\langle G_h^2\rangle_{\Gamma_\xi(z)}
\le2N^2q_N(h)M_{\xi,N}+2L_{\xi,N}(h)^2,\qquad
\sum_\xi p_\xi L_{\xi,N}(h)^2<\infty.
\end{gathered}
\tag{14}
\]
The center second moments prove the final assertion at every finite rank. The same bounds control mixed covariances by Cauchy–Schwarz. Moreover
\(|s_\xi(z)|\le
N(b'_G\|C_j\|+b'_F|c_r|)
+(b'_G)^2/(4g_N)+(b'_F)^2/(4\kappa_F)\).
Together with the branch lower heat bound and the upper bound \(\log Z\), this dominates the functions themselves. The common-domain Duhamel formula and (12)–(14) therefore permit two derivatives of the countable sum, locally on the larger band.

The scalar cancellation is exact:
\[
\begin{gathered}
Ds_\xi(z)[h]=N^2\left[
\operatorname{tr}(\mathsf A C_j)+vc_r
-\frac{\operatorname{tr}(S\mathsf A)}{2g_N}
-\frac{uv}{2\kappa_F}\right],\\
D\Psi_N(z)[h]=-\beta\sum_\xi p_\xi\langle G_h\rangle_{\Gamma_\xi(z)},\\
D^2\Psi_N(z)[h,\widetilde h]
=\beta^2\sum_\xi p_\xi
\operatorname{Cov}_{{\rm KM},\Gamma_\xi(z)}(G_h,G_{\widetilde h}),\\
D^2\log\widetilde Z_{\xi,1}(z)[h,h]
=\beta^2\operatorname{Cov}_{{\rm KM},\Gamma_\xi(z)}(G_h,G_h)
-\frac{\beta N^2}{2}q_N(h).
\end{gathered}
\tag{15}
\]
The last term must be restored by \(-\beta s_\xi\). Dropping the scalar would give the wrong Hessian as well as the wrong first derivative.

## Original reference source remainder

Use fixed actual probabilities in
\(\mathcal P_z=\bigoplus_\xi p_\xi\Gamma_\xi(z)\).
For any two parameters in the smaller source band, the affine source Hamiltonian gives the exact identity
\[
\begin{aligned}
D(\mathcal P_{z_0}\Vert\mathcal P_{z_1})
&=\Psi_N(z_1)-\Psi_N(z_0)
-D\Psi_N(z_0)[z_1-z_0]\\
&\le\frac{\beta^2N^2P_{b,N}}2
\left[
\frac{N^\delta}{\kappa_0}\|S_1-S_0\|^2
+\frac{(u_1-u_0)^2}{\kappa_F}\right].
\end{aligned}
\tag{16}
\]
The straight segment stays in the band, so (13) bounds its integrated Hessian. The same upper bound holds in the reverse direction. The larger-band argument justifies endpoints as restrictions of a \(C^2\) pressure.

For \(\|S_1-S_0\|\le c_G/N\), \(|u_1-u_0|\le c_F/N\), equation (10) gives the completely explicit source allowance
\[
D(\mathcal P_{z_0}\Vert\mathcal P_{z_1})
\le\frac{\beta_+^2K_b}{2}
\left[
\frac{c_G^2}{\kappa_0}N^{1/2+\delta}
+\frac{c_F^2}{\kappa_F}N^{1/2}\right].
\tag{17}
\]
Here \(c_G,c_F\) denote source-step sizes only, not the canonical corner normalization below. Pure Gram covariance is at most \(K_b\|\mathsf A\|^2N^{5/2+\delta}/\kappa_0\), and pure Yukawa covariance is at most \(K_bN^{5/2}/\kappa_F\).

The first-order term in (16) is retained. The available center and moment estimates allow it to be \(O(N)\) for such a source step; they supply no favorable sign or cancellation. Even where the displayed Hessian remainder is summable, it does not make that first-order heat contribution summable. At \(\delta=1/2\), the improved argument below is needed for source-remainder summability.

## Direct separated record

Let \(N>n\ge2\), \(k=N-n\), \(d_n=n^2-1\), \(x=n/N\), \(\alpha=d_n/d\), and \(a=\alpha x\). The center-independent positive separation forms are
\[
\mathcal W_G=
\frac{g_NN^2}{\alpha(1-\alpha)}\|Q_A-\alpha Q\|^2,
\qquad
\mathcal W_F=
\frac{\kappa_F}{N^2a(1-a)}(F_A-aF)^2.
\tag{18}
\]
These are formed in the ambient space and then restricted as forms to full physical vectors. In particular \(F-F_A\) contains mixed terms. The completed scalar [corner variance bound](../work/corner-gram-pin-transport.md), equation (14), and new all-rank Yukawa bound give the actual means
\[
\begin{gathered}
B_G:=\sum_\xi p_\xi\langle\mathcal W_G\rangle_{\sigma_\xi}
\le32\kappa_0 C_4
\frac{n-n^{-1}}{1+x}N^{-\delta}
\le16\kappa_0C_4N^{1-\delta},\\
B_F:=\sum_\xi p_\xi\langle\mathcal W_F\rangle_{\sigma_\xi}
\le C_Y\kappa_F C_R,\qquad
C_Y=\frac{16}{9}\,213888.
\end{gathered}
\tag{19}
\]
For the Gram bound, \(\langle(\operatorname{tr}Q)^2\rangle=\langle R^4\rangle/N^2\le C_4\), and \((n-n^{-1})/(1+n/N)\le N/2\). Its scalar multiplication expectation is preserved by the joint instrument. The Yukawa estimate is the proved ambient inequality
\(\mathcal V_{N,n}\le C_YNa(1-a)R^2I\); it uses only the preserved actual radius mean. It does not assert preservation of the variance.

Set \(B_{N,n}=B_G+B_F\), and form the genuine physical reference of \(H+U_\xi(z)+\mathcal W_G+\mathcal W_F\), with trace \(\widetilde Z_\xi^{\rm sep}(z)\) and state \(\Gamma_\xi^{\rm sep}(z)\). The domain remains \(\mathcal Q(H)\cap\mathcal Q(R^4)\) at each finite rank. Positivity gives trace ordering and a finite positive total trace. With its own law \(r_\xi^{\rm sep}(z)\) normalized from those positive traces, the complete finite record obeys
\[
\begin{aligned}
\mathscr R_{N,n}^{\rm sep}(z)
&:=D(p\Vert r^{\rm sep}(z))
+\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma_\xi^{\rm sep}(z))\\
&=\mathscr R_N(z)+\beta B_{N,n}
+\log\frac{\sum_\xi\widetilde Z_\xi^{\rm sep}(z)}
{\sum_\xi\widetilde Z_{\xi,1}(z)}\\
&\le L_1+\frac{45\delta}{2}\log N
+\beta_+\left[
w_0+w_1\sqrt N+U_{b,N}
+16\kappa_0C_4N^{1-\delta}+C_Y\kappa_FC_R\right].
\end{aligned}
\tag{20}
\]
The logarithmic ratio is nonpositive and remains in the exact identity. Actual branch trials and the finite mean of (18) give an integrable lower bound on every new heat logarithm. Positive-pin ordering gives the upper bound; existing label and branch entropies give the finite recorded quantities before subtraction. The same argument at each source endpoint is direct and does not chain divergences between references. For \(0<\delta\le1/2\), the upper allowance in (20) is \(O(N^{1-\delta})\).

## Separated pin moment

The source estimate (17) refers to \(\Gamma_\xi(z)\), not to \(\Gamma_\xi^{\rm sep}(z)\). If source differentiation is instead performed on the fully separated reference, the actual trial contains the additional mean \(B_{N,n}\). Apply the same half-strength argument to the entire positive separated pin, scaling its separation terms together with its two original pins. Heat ordering leaves the lattice upper bound valid and gives
\[
\begin{gathered}
\sum_\xi p_\xi
\langle U_\xi(z)+\mathcal W_G+\mathcal W_F\rangle_{\Gamma_\xi^{\rm sep}(z)}
\le P_{b,N,n}^{\rm sep}:=P_{b,N}+2B_{N,n}
\le\widehat P_{b,N}
+32\kappa_0C_4N^{1-\delta}+2C_Y\kappa_FC_R,\\
P_{b,N,n}^{\rm sep}\le K_b^{\rm sep}N^{1-\delta},\qquad
K_b^{\rm sep}=K_b+32\kappa_0C_4+2C_Y\kappa_FC_R.
\end{gathered}
\tag{21}
\]
The countable \(C^2\) argument still works at fixed rank with dominator \(M_{\xi,N}+2\langle\mathcal W_G+\mathcal W_F\rangle_{\sigma_\xi}\). The scalar (11) is unchanged because the separation forms are center independent. The same commuting square inequality is dominated by the larger total separated pin.

For \(\mathcal P_z^{\rm sep}=\bigoplus_\xi p_\xi\Gamma_\xi^{\rm sep}(z)\), the resulting source estimate is
\[
\begin{aligned}
D(\mathcal P_{z_0}^{\rm sep}\Vert\mathcal P_{z_1}^{\rm sep})
&\le\frac{\beta^2P_{b,N,n}^{\rm sep}}2
\left[\frac{c_G^2}{\kappa_0}N^\delta
+\frac{c_F^2}{\kappa_F}\right],\\
D_{\rm Gram}^{\rm sep}&=O(N),\qquad
D_{\rm Yukawa}^{\rm sep}=O(N^{1-\delta}).
\end{aligned}
\tag{22}
\]
The first Hessian allowance is not summable after adjacent normalization. It is not a lower bound on the actual divergence. The next argument improves finite steps using each family's own moment bound and does not transfer (17) to the separated family.

## Direct finite segment

Choose either reference family and let \(P\) bound its actual-label average of the original positive pin \(U_\xi(z_t)\) throughout \(z_t=z_0+t\Delta z\), \(0\le t\le1\). For the original family take \(P=P_{b,N}\); for the separated family take \(P=P_{b,N,n}^{\rm sep}\), since the complete separated pin dominates \(U_\xi(z_t)\). Set
\[
\begin{gathered}
A_\Delta=\frac{\|\Delta S\|^2}{g_N}
+\frac{(\Delta u)^2}{\kappa_F},\qquad
G_\Delta=N^2\operatorname{tr}(\Delta S Q)+\Delta uF,\\
e(t)=\sum_\xi p_\xi\left\langle
G_\Delta-N^2\{\operatorname{tr}(\Delta S C_j(S_t))
+\Delta u\,c_r(u_t)\}\right\rangle_{\Gamma_{\xi,z_t}},\\
|e(t)|\le N\sqrt{PA_\Delta}.
\end{gathered}
\tag{23}
\]
The final line follows from the same commuting square inequality and Cauchy–Schwarz over the fixed actual law. Here \(\Gamma_{\xi,z_t}\) denotes the chosen family's own reference. The separated countable dominator is explicitly (12) plus \(2\langle\mathcal W_G+\mathcal W_F\rangle_{\sigma_\xi}\), so the first derivative used below is already justified.

The source-inclusive Gibbs identity and the translated centers give
\[
\boxed{
\begin{aligned}
D(\mathcal P_{z_0}\Vert\mathcal P_{z_1})
&=\beta\int_0^1\sum_\xi p_\xi
\bigl(\langle G_\Delta\rangle_{\Gamma_{\xi,z_0}}
-\langle G_\Delta\rangle_{\Gamma_{\xi,z_t}}\bigr)\,dt\\
&=\beta\int_0^1(e(0)-e(t))\,dt
+\frac{\beta N^2}{4}A_\Delta\\
&\le2\beta N\sqrt{PA_\Delta}
+\frac{\beta N^2}{4}A_\Delta.
\end{aligned}}
\tag{24}
\]
The difference of the two scalar centers in the first integrand is \(+tN^2A_\Delta/2\), which fixes the positive sign. The formula holds for both families and in both orientations. It is a direct finite-segment estimate and uses no triangle inequality. Its last term retains the quadratic source scalar; the full first-order pressure term in the Bregman identity remains present.

For the step sizes used in (17), let \(J_0=c_G^2/\kappa_0+c_F^2/\kappa_F\); then \(N^2A_\Delta\le J_0N^\delta\). Equations (10), (21), and (24) give the explicit improved bounds
\[
\boxed{
\begin{aligned}
D(\mathcal P_{z_0}\Vert\mathcal P_{z_1})
&\le2\beta_+\sqrt{K_bJ_0}\,N^{1/4+\delta/2}
+\frac{\beta_+J_0}{4}N^\delta,\\
D(\mathcal P_{z_0}^{\rm sep}\Vert\mathcal P_{z_1}^{\rm sep})
&\le2\beta_+\sqrt{K_b^{\rm sep}J_0}\,\sqrt N
+\frac{\beta_+J_0}{4}N^\delta\\
&\le\left(2\beta_+\sqrt{K_b^{\rm sep}J_0}
+\frac{\beta_+J_0}{4}\right)\sqrt N.
\end{aligned}}
\tag{25}
\]
At small steps the quadratic Hessian bounds remain available as well; either bound may be used. The improvement concerns a finite segment, not a smaller pointwise covariance.

## Actual-input pressure identity

For \(t={\rm pin},{\rm sep}\), let
\(\mathscr A^t(z)=\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma^t_\xi(z))\).
Let \(C^t(z)\) be the explicit complete-record upper bound from (8) or (20). Since its classical label divergence is nonnegative, \(0\le\mathscr A^t(z)\le C^t(z)\). Each scalar-inclusive Hamiltonian is affine:
\(K_\xi^t(z)=K_\xi^t(0)+N^2\operatorname{tr}(SQ)+uF\).
Its fixed-law mean log trace is \(\Psi_N^t\); for the separated family this is \(\sum_\xi p_\xi[\log\widetilde Z_\xi^{\rm sep}(z)-\beta s_\xi(z)]\).
The actual joint channel fixes \(Q,F\) in mean. Subtracting the two finite relative-entropy identities therefore proves
\[
\begin{aligned}
\Psi_N^t(z_1)-\Psi_N^t(z_0)
={}&-\beta\left[
N^2\operatorname{tr}(\Delta S\langle Q\rangle_\rho)
+\Delta u\langle F\rangle_\rho\right]\\
&+\mathscr A^t(z_1)-\mathscr A^t(z_0).
\end{aligned}
\tag{26}
\]
Thus the input-centered heat remainder has the interval and absolute bounds
\[
-C^t(z_0)\le\mathscr A^t(z_1)-\mathscr A^t(z_0)
\le C^t(z_1),\qquad
|\mathscr A^t(z_1)-\mathscr A^t(z_0)|
\le\max\{C^t(z_0),C^t(z_1)\}.
\tag{27}
\]
There is no factor of two and no chained divergence. The physical first-order source term in (26) is explicitly retained. This identity complements the thermal-reference Bregman estimate (24); the two centerings are different and neither is silently discarded.

## Fixed-deletion balance

For fixed \(k\) and \(N\ge2k\), \(n=N-k\ge2\) implies \(d_n=n^2-1\ge3N^2/16\). The proved allowances have the following normalizations:
\[
\begin{gathered}
\frac{\mathscr R_{N,n}^{\rm sep}(z)}{d_n}
=O_{m,I,k,\kappa_0,\kappa_F,b,\delta}(N^{-1-\delta}),\\
\frac{D(\mathcal P_{z_0}\Vert\mathcal P_{z_1})}{d_n}
=O(N^{-7/4+\delta/2}+N^{-2+\delta}),\\
\frac{D(\mathcal P_{z_0}^{\rm sep}\Vert\mathcal P_{z_1}^{\rm sep})}{d_n}
\le\frac{16}{3}
\left(2\beta_+\sqrt{K_b^{\rm sep}J_0}
+\frac{\beta_+J_0}{4}\right)N^{-3/2}.
\end{gathered}
\tag{28}
\]
All displayed positive upper series converge for \(0<\delta\le1/2\); the finitely many smaller ranks do not affect that conclusion. The original conditioning and charge/Cartan entropy allowances of the frozen theorem are unchanged. Formula (28) records different comparisons and is not an instruction to add or reuse the same recorded budget twice.

If one uses only the earlier Hessian estimate (17) with the direct record (20), their largest unnormalized exponent is
\[
\max\{1-\delta,\tfrac12+\delta\}.
\]
Its unique minimum on the requested open interval is \(\delta=1/4\), confirming the proposed initial bookkeeping. With the stronger direct estimate now proved, this requested choice gives
\[
\boxed{\delta=\frac14,\qquad
\mathscr R_{N,n}^{\rm sep}(z)=O(N^{3/4}),\qquad
D_{\rm pin}=O(N^{3/8}),\qquad
D_{\rm sep}=O(N^{1/2}),\qquad
\text{largest normalized allowance }O(N^{-5/4}).}
\tag{29}
\]
The quarter power no longer minimizes the strongest available bounds. The separated record \(N^{1-\delta}\) is the largest displayed allowance on \(0<\delta<1/2\), and the formulas remain valid at the endpoint without a limiting-domain argument:
\[
\boxed{
\delta=\frac12,\qquad
g_N=\frac{\kappa_0}{\sqrt N},\qquad
\mathscr R_N(z),\ \mathscr R_{N,n}^{\rm sep}(z),
D_{\rm pin},\ D_{\rm sep}=O(\sqrt N),\qquad
\text{normalized allowance }O(N^{-3/2}).
}
\tag{30}
\]
The input-centered heat remainders (27) obey the same respective record bounds. The first-order heat terms themselves are not included among these allowances.

## Canonical strength and scope

The inherited canonical corner strengths remain \(g_N/c_{\rm corner}\) and \(\kappa_F/c_{\rm corner}\), where
\[
c_{\rm corner}=\frac{\alpha}{x^2}\in[3/4,1],\qquad
\frac{g_N/c_{\rm corner}}{\kappa_0n^{-\delta}}
=\frac{x^\delta}{c_{\rm corner}}.
\tag{31}
\]
The centers are \(c_{\rm corner}C_j(S)\) and \(c_{\rm corner}\sqrt x\,c_r(u)\), exactly as in the natural dilation. No rank-family strength matching is used in the estimates proved here. If a later comparison requests it, (31) is its exact ratio, and the heat-logarithm change must be transported with the pin energy and relative entropy.

For completeness the actual corner-pin mean keeps the exact factors that distinguish it from full separation:
\[
\overline U_A(z)
=\alpha\overline U_G(z)+(1-\alpha)B_G
+a\overline U_F(z)+(1-a)B_F.
\tag{32}
\]
At zero source its Gram part is \(O_k(N^{-\delta})\), using \(1-\alpha=O_k(N^{-1})\) and (19); its Yukawa part is \(O(1)\). Hence \(\overline U_A(0)=O_k(1)\). On the displayed band, (6) instead gives the sufficient bound \(\overline U_A(z)=O_k(1+N^\delta)\). The corresponding canonical charged replacement costs at most \(\beta\overline U_A/d_n\), with its full nonpositive singlet heat correction retained, so these two upper allowances are respectively \(O_k(N^{-2})\) and \(O_k(N^{-2+\delta})\).

No step establishing the finite-rank lattice, countable source derivative, direct separated record, or actual canonical pin mean above requires a rank-uniform positive lower bound on \(g_N\). The explicit losses are the logarithm in (5), the source-band square in (6), and \(1/g_N\) in (13). The Hessian loss in (22) is real for that proof method, but the direct estimate (24) controls finite source steps without assuming an improved separated covariance.

The auxiliary strength choice removes the need for an improved single-trace Gram moment for the direct reference-separation allowance. It does not prove that moment, factorize the separated reference, or identify a true marginal with a canonical corner Gibbs state. The mixed Yukawa remainder, physical constraint, charged heat and carrier terms, true boundary modular term, interaction, overlap, and first-order pressure change remain in the leading comparison. No pressure-limit or low-temperature conclusion follows from summability of the auxiliary allowances alone.

## Final check

The author and independent reviewers completed full reads of all thirty-two equations and their supporting arguments. The explicit constants, countable heat and derivative identities, separated moment bound, positive center-drift term, maximum endpoint budget, and endpoint \(\delta=1/2\) all passed. The canonical strength ratio and actual corner mean were checked against the completed transport proof. Final scoped checks passed for equation tags, mathematical delimiters, environments, local links, raw control characters, and whitespace. No fixed positive lower bound on the rank-dependent Gram strength is assumed.
