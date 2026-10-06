# Joint pinned rank comparison

At fixed positive mass, joint Gram–Yukawa conditioning gives an upper rank comparison with summable conditioning, entropy-correction, and true-reference replacement allowances whenever the deleted rank is fixed. The charge entropy is only logarithmic in rank, by the actual deleted-boundary representation support. The comparison retains the new branches' charged heat, carrier, true boundary modular, interaction, and overlap terms. Their complete leading combination remains uncontrolled, so this result does not establish the pressure limit.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) govern the result. Its completed inputs are the [physical Yukawa instrument](pinned-yukawa-instrument.md), [Gaussian Gram conditioning](gaussian-gram-conditioning.md), [fine pinned comparison](fine-pinned-rank-comparison.md), [deleted-corner charge shape](deleted-corner-charge-shape.md), and [overlap carrier comparison](overlap-carrier-compensation.md). The new [joint instrument](../msg/pinned-yukawa-joint-gram18.md), [direct rank interface](../msg/pinned-yukawa-rank-interface-check18.md), and [charge entropy proof](../msg/pinned-yukawa-charge-entropy18.md) were fully read and independently checked before this assembly. The [complete independent review](joint-pinned-rank-comparison-review.md) checks the source below.

## Actual joint ensemble

Fix \(m>0\), \(\beta\in I\Subset(0,\infty)\), \(N>n\ge2\), and positive pin strengths \(\kappa_G,\kappa_F\). Put
\[
\begin{gathered}
k=N-n,\qquad d=N^2-1,\qquad d_n=n^2-1,\qquad
x=n/N,\qquad \alpha=d_n/d,\qquad
\gamma=\frac{n(n-1)}{N(N-1)},\\
H=T+V+M+F,\qquad
\rho=Z^{-1}e^{-\beta H}\ \text{on the full singlet space},\qquad
Q_{IJ}=N^{-1}\operatorname{Tr}(X_IX_J),\qquad Y=F/N^2,\qquad R^2=\sum_I\operatorname{Tr}X_I^2.
\end{gathered}
\tag{1}
\]
Every fermion is retained. Constants are uniform in the ranks and \(\beta\in I\), unless an explicit dependence on fixed \(k\), pin strengths, or source bands is indicated. They need not be uniform as \(m\downarrow0\).

Use the forty-five Frobenius coordinates of \(Q\), Gram resolution \(\epsilon=1/N\), and raw Yukawa width \(N\). The joint Kraus density and its actual integrated bins are
\[
\begin{gathered}
K_y=(2\pi\epsilon^2)^{-45/4}e^{-\|Q-y\|^2/(4\epsilon^2)},\qquad
g_z=(2\pi N^2)^{-1/4}e^{-(F-z)^2/(4N^2)},\qquad
L_{y,z}=K_yg_z=g_zK_y,\\
\mathcal B_j=N^{-1}(j+[-1/2,1/2)^{45}),\qquad
\mathcal I_r=N(r+[-1/2,1/2)),\qquad
p_\xi\sigma_\xi=\int_{\mathcal B_j}\int_{\mathcal I_r}
L_{y,z}\rho L_{y,z}\,dz\,dy,\qquad \xi=(j,r).
\end{gathered}
\tag{2}
\]
All bins are retained. Only positive weights require normalized branches. These operators are even and gauge invariant, so every branch has full singlet support. The two forgotten channels commute and their composition is the mixture of physical unitaries \(e^{i\zeta\cdot Q+itF}\), with independent centered Gaussian parameters of variances \(N^2I_{45}/4\) and \(1/(4N^2)\).

The scalar Gram IMS identity is \(\mathcal E_G^*T=T+5R^2/(2N)\). The Yukawa channel fixes \(R^2\), so applying the Yukawa channel first gives the exact joint work
\[
\begin{aligned}
W&:=\operatorname{Tr}H\bar\rho-\operatorname{Tr}H\rho
=w_F+\frac{5\langle R^2\rangle_\rho}{2N},\qquad
\bar\rho=\sum_\xi p_\xi\sigma_\xi,\\
0\le W
&\le \frac{30d}{N^2}
+\sqrt{\frac{540d}{N^4}\langle T\rangle_\rho\langle R^2\rangle_\rho}
+\frac{5\langle R^2\rangle_\rho}{2N}
=O_{m,I}(\sqrt N).
\end{aligned}
\tag{3}
\]
The nonzero Yukawa kinetic connection is included in \(w_F\), as proved in the physical instrument theorem. No scalar IMS identity is applied to \(g_z\). Its finite output kinetic energy makes the subsequent scalar Gram identity legitimate as a closed-form expectation. Commutation then gives the same state in the opposite order; in particular the incremental Yukawa work on \(\mathcal E_G\rho\) equals \(w_F(\rho)\). No passivity of arbitrary non-Gibbs inputs is asserted.

Write \(C_j=j/N\) and \(c_r=r/N\), without projecting \(C_j\) onto a positive cone. Conditional on the commuting spectral pair \((Q,F)\), the pointers are \(y=Q+G_{45}/N\), \(z=F+NG_1\) with independent standard Gaussian noises. This proves the actual-law estimates
\[
\begin{gathered}
\sum_\xi p_\xi\langle N^2\|Q-C_j\|^2\rangle_\xi\le225/2,\qquad
\sum_\xi p_\xi\langle N^2(Y-c_r)^2\rangle_\xi\le5/2,\\
\left\|\sum_\xi p_\xi(\langle Q\rangle_\xi-C_j)\right\|
\le\frac{\sqrt{45}}{2N},\qquad
\left|\sum_\xi p_\xi(\langle Y\rangle_\xi-c_r)\right|
\le\frac1{2N},\\
\sum_\xi p_\xi(\|C_j\|^2+c_r^2)=O_{m,I}(1),\qquad
H_L:=H(p)\le46\log N+C_{m,I}.
\end{gathered}
\tag{4}
\]
The label marginals are the original one-instrument marginals, although their joint law need not be a product. The center bound uses the established \(\langle R^4\rangle=O(N^2)\) and \(F^2\le32NdR^2I\). Discrete Gaussian entropy comparison and subadditivity give the final line.

Both channels preserve every integrable scalar multiplication observable and every integrable spectral function of \(F\). The separate kinetic, quartic, mass, absolute Yukawa, and fourth-radius moments of every occupied branch are finite, with finite means. Physical positivity \(H\ge M\ge0\), coercivity \(H\ge T+V+M/2-32d/m^2\), and a heat trace at smaller inverse temperature give finite full branch entropies and their averages. Random-unitary concavity and the countable Holevo bound therefore yield finite quantities
\[
\begin{gathered}
\delta S=\sum_\xi p_\xi S(\sigma_\xi)-S(\rho),\qquad
-H_L\le\delta S\le\beta W,\\
\mathfrak D_0:=\sum_\xi p_\xi D(\sigma_\xi\Vert\rho)
=\beta W-\delta S,\qquad
0\le\mathfrak D_0\le\beta W+H_L.
\end{gathered}
\tag{5}
\]
This is the direct original-state budget. It does not compare the changed corner marginals or preserve the old corner charge law.

## New cut and charge entropy

Use the mass-\(N\), frequency-one oscillator number \(Q_{\rm tot}=T+NR^2/2-9d/2\). Equation (3) and the original thermal moments give a rank-independent constant \(q_*\) with \(\langle Q_{\rm tot}\rangle_{\bar\rho}\le q_*d\). For every real color subspace \(L\), of dimension \(l\), color isotropy of the full physical state gives
\[
\sum_\xi p_\xi\langle Q_L\rangle_{\sigma_\xi}
=\frac l d\langle Q_{\rm tot}\rangle_{\bar\rho}\le q_*l,\qquad
\sum_\xi p_\xi S((\sigma_\xi)_L)\le\Lambda l,
\qquad
\Lambda=9g(q_*/9)+8\log2,
\tag{6}
\]
where \(g(v)=(v+1)\log(v+1)-v\log v\), with its continuous value at zero. The first identity follows by twirling the coordinate and momentum quadratic forms in the irreducible adjoint color representation. A subspace contains \(9l\) bosonic modes and a fermion factor of dimension \(2^{8l}\). The oscillator maximum-entropy bound, fermion dimension bound, and concavity of \(g\) prove the second inequality. These arguments establish every required cut entropy and its average as finite; they do not assert a small entropy change on a cut under the Yukawa channel.

Let \(A=\mathfrak{su}(n)\), \(B=A^\perp\), and \(D=D_A\oplus D_B\) be the full Cartan split, with dimensions \(d_n,N^2-n^2,N-1,n-1,k\) as appropriate. The completed deleted-corner support theorem applies separately to each physical branch. Its actual corner charge has an integral decreasing zero-sum \(U(n)\) highest weight \(\lambda\), with at most \(p=9k\) coordinates above \(f=8k\) and at most \(p\) below \(-f\). The continuous relative-center constraint fixes these coordinates without a determinant shift. Moreover its clipped excess obeys
\[
\mathcal L_f(\lambda)=\sum_i(|\lambda_i|-f)_+,\qquad
\sum_\lambda s_{\xi\lambda}\mathcal L_f(\lambda)
\le\langle Q_B\rangle_{\sigma_\xi},\qquad
s_{\xi\lambda}=\operatorname{Tr}(\sigma_\xi P_\lambda^A).
\tag{7}
\]
The source's occupation-sector proof is valid already at threshold \(f\), independently of the larger clipping threshold used for a geometric carrier. Conjugate boundary and corner charges have the same clipped excess. Total oscillator cutoffs and monotone convergence justify (7) on every finite-moment physical state. No commutation of the new Kraus operators with \(P_\lambda^A\) is used.

For \(t>0\), let \(\mathscr L_{n,p,f}\) be the set of weights with this shape. Then clipping into \([-f,f]\) gives a decreasing sequence specified by at most \((n+1)^{2f+1}\) multiplicity lists. The positive and negative excesses can be encoded in two padded nonnegative integer arrays of length \(p\); their sum is exactly \(\mathcal L_f\). This encoding remains injective when their coordinate ranges overlap or \(p>n\). Dropping its ordering and compatibility constraints proves
\[
Z_{n,p,f}(t):=\sum_{\lambda\in\mathscr L_{n,p,f}}e^{-t\mathcal L_f(\lambda)}
\le(n+1)^{2f+1}(1-e^{-t})^{-2p},\qquad
H(s)\le t\,\mathbb E_s\mathcal L_f+\log Z_{n,p,f}(t).
\tag{8}
\]
The entropy inequality follows first on finite charge partitions, with the tail grouped into one atom, and then by refinement. The finite cross entropy from the displayed weight law proves countable entropy finiteness rather than assuming it.

Since \((1-e^{-1/N})^{-1}\le N+1\) and \(\dim B=k(N+n)\le2kN\), equations (6)–(8) imply
\[
\overline H_{\rm ch}:=\sum_\xi p_\xi H(s_{\xi\cdot})
\le(34k+1)\log(N+1)+2q_*k.
\tag{9}
\]
This counts only charge labels. It does not bound carrier dimensions or representation multiplicities by a logarithm.

The entropy correction in the arbitrary-state rank identity is
\[
\begin{gathered}
e_{N,n}[\sigma]
=\frac{H_{\rm ch}[\sigma]}{d_n}
+a_{N,n}S_A-\frac{S_{D_A}}{\gamma d}+\frac{S_D}{d},\qquad
a_{N,n}=\frac{k}{n\,d_n(N+1)}\ge0,\\
e_{N,n}[\sigma]
\le\frac{H_{\rm ch}[\sigma]}{d_n}
+a_{N,n}S_A+\frac{S_{D_B}}d.
\end{gathered}
\tag{10}
\]
Indeed subadditivity on the compatible even Cartan CAR split gives \(S_D\le S_{D_A}+S_{D_B}\), and the remaining coefficient of \(S_{D_A}\) is nonpositive because \(\gamma\le1\). Combining this cancellation with (6) and (9) gives the new signed upper allowance
\[
\begin{gathered}
\overline e_{N,n}:=\sum_\xi p_\xi e_{N,n}[\sigma_\xi]\le\eta_{N,k},\\
\eta_{N,k}:=
\frac{(34k+1)\log(N+1)+2q_*k}{d_n}
+\frac{\Lambda k}{n(N+1)}+\frac{\Lambda k}{d},\\
\eta_{N,1}=
\frac{35\log(N+1)+2q_*}{N(N-2)}
+\frac{2\Lambda}{N^2-1}\qquad(N\ge3).
\end{gathered}
\tag{11}
\]
For each fixed \(k\), this positive upper allowance is \(O_{m,I,k}(\log N/N^2)\) and summable over \(N\ge k+2\). An equally small absolute bound on \(\overline e_{N,n}\), or on its change from the original state, is not claimed.

## Joint true reference and source band

For a symmetric flavor source \(S\) and a scalar coefficient \(u\), set
\[
\begin{gathered}
C_j(S)=C_j-\frac{S}{2\kappa_G},\qquad
c_r(u)=c_r-\frac{u}{2\kappa_F},\\
U_\xi(S,u)=\kappa_GN^2\|Q-C_j(S)\|^2
+\kappa_FN^2(Y-c_r(u))^2,\\
\widetilde Z_{\xi,a}(S,u)
=\operatorname{Tr}_{\rm phys}e^{-\beta(H+aU_\xi(S,u))},\qquad
\ell_a=45\log\left(1+\sqrt{\frac{\pi}{\beta a\kappa_G}}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta a\kappa_F}}\right).
\end{gathered}
\tag{12}
\]
The translated centers use the fixed target strengths even when the auxiliary factor \(a\) varies. The two pin multipliers commute. Their joint spectral calculus and the physical Golden–Thompson inequality give the positive-pin lattice bound
\[
0<\sum_\xi\widetilde Z_{\xi,a}(S,u)\le e^{\ell_a}Z
\qquad(a>0).
\tag{13}
\]
Their common positive form domain is \(\mathcal Q(H)\cap\mathcal Q(R^4)\): the Gram pin controls a strictly positive radial quartic at fixed label, while \(F^2\le(64d/m^2)H\) on the physical space. All translated positive strengths have finite heat trace at smaller inverse temperature and finite Gibbs energy and pin moments before a reference trial is used.

Fix \(b_G,b_F\ge0\) and restrict to \(\|S\|\le b_G/N\), \(|u|\le b_F/N\). The actual pin and its true-reference moment satisfy
\[
\begin{aligned}
\overline U(S,u)&:=\sum_\xi p_\xi\langle U_\xi(S,u)\rangle_{\sigma_\xi}
\le U_b,\\
U_b&=\frac{225}{2}\kappa_G+\frac52\kappa_F
+\frac{\sqrt{45}\,b_G+b_F}{2}
+\frac{b_G^2}{4\kappa_G}+\frac{b_F^2}{4\kappa_F},\\
\sum_\xi p_\xi\langle U_\xi(S,u)\rangle_{\Gamma_\xi(S,u)}
&\le P_b:=\frac{2\ell_{1/2}}{\beta}+2W+2U_b
=O_{m,I,\kappa_G,\kappa_F,b_G,b_F}(\sqrt N).
\end{aligned}
\tag{14}
\]
Here \(\Gamma_\xi(S,u)\) is the normalized Gibbs state of \(H+U_\xi(S,u)\). The first bound expands the squares and uses both mean-bias estimates in (4). For the second, Gibbs variation between \(a=1\) and \(a=1/2\) at the same translated centers bounds \(\beta\langle U_\xi\rangle/2\) by their heat-log difference. Use the actual branch trials for the lower logarithm and the lattice log-sum bound for the upper logarithm. The averaged result is \(\ell_{1/2}+\beta W+\beta\overline U-H_L-\delta S\); the final two terms have nonpositive sum by (5).

At zero source write \(U_\xi=U_\xi(0,0)\), \(\Gamma_\xi^{\rm pin}=\Gamma_\xi(0,0)\), \(Z_\xi^{\rm pin}=\widetilde Z_{\xi,1}(0,0)\), and \(r_\xi=Z_\xi^{\rm pin}/\sum_\eta Z_\eta^{\rm pin}\). The full initial record is controlled by
\[
\begin{aligned}
D(p\Vert r)+\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma_\xi^{\rm pin})
&=\log\frac{\sum_\xi Z_\xi^{\rm pin}}Z
+\beta(W+\overline U(0,0))-H_L-\delta S\\
&\le C_{\rm joint}:=\ell_1+\beta W
+\frac{\beta}{2}(225\kappa_G+5\kappa_F)
=O_{m,I,\kappa_G,\kappa_F}(\sqrt N).
\end{aligned}
\tag{15}
\]
Every logarithm is absolutely summable under the actual law before subtraction: the branch trial gives an integrable lower bound, positive-pin ordering gives an upper bound by \(\log Z\), and (4)–(5) give finite entropy and energy means. The same direct record identity applies at any translated centers; no relative-entropy triangle inequality is needed.

The genuine linear-source Hamiltonian includes a binwise scalar:
\[
\begin{aligned}
K_\xi(S,u)&=H+U_\xi+N^2\operatorname{tr}(SQ)+uF
=H+U_\xi(S,u)+s_\xi(S,u)I,\\
s_\xi(S,u)&=N^2\left[
\operatorname{tr}(SC_j)+uc_r-\frac{\|S\|^2}{4\kappa_G}
-\frac{u^2}{4\kappa_F}\right],\\
f_\xi(S,u)&=\log\widetilde Z_{\xi,1}(S,u)-\beta s_\xi(S,u),\qquad
\Psi(S,u)=\sum_\xi p_\xi f_\xi(S,u).
\end{aligned}
\tag{16}
\]
The scalar cancels only in each normalized state. It is retained in the pressure and all finite-source identities. Only the positive-pin heat sum in (13) is normalized; no source-dependent label law replaces \(p\).

For a real symmetric \(\mathsf A\) and real \(v\), put \(G_{\mathsf A,v}=N^2\operatorname{tr}(\mathsf A Q)+vF\). Weighted Cauchy–Schwarz on the commuting multiplication observables and (14) give
\[
\begin{aligned}
&\left[G_{\mathsf A,v}
-N^2\bigl(\operatorname{tr}(\mathsf A C_j(S))+vc_r(u)\bigr)\right]^2
\le N^2\left(\frac{\|\mathsf A\|^2}{\kappa_G}
+\frac{v^2}{\kappa_F}\right)U_\xi(S,u),\\
&\sum_\xi p_\xi\operatorname{Cov}_{{\rm KM},\Gamma_\xi(S,u)}
(G_{\mathsf A,v},G_{\mathsf A,v})
\le N^2P_b\left(\frac{\|\mathsf A\|^2}{\kappa_G}
+\frac{v^2}{\kappa_F}\right).
\end{aligned}
\tag{17}
\]
Centering is inside each true reference. In particular this joint construction proves an \(O(N^{5/2})\) allowance for either pure source; the sharper Gram-only covariance estimate is not inherited automatically.

For countable differentiation, choose slightly larger bands \(b'_G,b'_F\), set \(E_\xi=\langle H\rangle_{\sigma_\xi}\) and \(U_\xi^0=\langle U_\xi\rangle_{\sigma_\xi}\). Positive-pin temperature convexity and the actual branch trial give a uniform integrable dominator
\[
\begin{gathered}
\langle H+U_\xi(S,u)\rangle_{\Gamma_\xi(S,u)}\le M_\xi,\qquad
M_\xi=\frac2\beta[\log Z(\beta/2)]_+
+2E_\xi+4U_\xi^0
+\frac{(b'_G)^2}{\kappa_G}+\frac{(b'_F)^2}{\kappa_F},\\
\sum_\xi p_\xi M_\xi<\infty.
\end{gathered}
\tag{18}
\]
Equations (4), (17), and (18) dominate squared source insertions and absolute first and second derivatives. The branch trial, heat upper bound, and scalar in (16) also dominate the functions. The common-domain Duhamel formula thus differentiates \(\Psi\) twice, including endpoints by restriction from the larger band.

For two parameters \(z_i=(S_i,u_i)\) in the source band, use the fixed-label records \(\mathcal P_z=\bigoplus_\xi p_\xi\Gamma_\xi(z)\). The full scalar-inclusive pressure satisfies
\[
\begin{aligned}
D(\mathcal P_{z_0}\Vert\mathcal P_{z_1})
&=\Psi(z_1)-\Psi(z_0)-D\Psi(z_0)[z_1-z_0]\\
&\le\frac{\beta^2N^2P_b}{2}
\left(\frac{\|S_1-S_0\|^2}{\kappa_G}
+\frac{(u_1-u_0)^2}{\kappa_F}\right).
\end{aligned}
\tag{19}
\]
The same bound holds in the reverse direction. Its proof integrates the Hessian on the straight segment, using (17). Steps of size \(O(1/N)\) cost \(O(\sqrt N)\). The first-order term \(D\Psi(z_0)[z_1-z_0]\) in the equality remains present: summable second-order divergence does not cancel the first-order heat change.

## Fresh charged finiteness and direct pressure

Let \(U_x\) be the natural corner dilation, and put \(\mu_\xi=U_x\sigma_\xi U_x^*\). This unitary factors across the relevant corner and Cartan cuts, preserving their entropies; it leaves embedded \(SU(n)\)-singlet support. Full \(SU(N)\) invariance is used before the dilation when applying the overlap inequality. The exact Haar energy identity gives
\[
\begin{gathered}
E_A[\sigma]=\alpha(E[\sigma]+k[\sigma]),\qquad
k[\sigma]=(1-x)\langle W_N-V_N\rangle_\sigma
-(1-\sqrt x)\langle F_N\rangle_\sigma,\\
\overline k=k[\rho],\qquad
\overline E_A=\alpha(E[\rho]+W+k[\rho])=O_{m,I}(d_n).
\end{gathered}
\tag{20}
\]
Here \(W_N\) is the original scalar bracket quartic, and bars average the new actual law. It and \(V_N,F_N\) are preserved in mean by the joint instrument. Finite corner forms are established first: in undilated variables \(T_n=T_A\), \(M_n=M_A\), \(V_n\le nR^4/(2x^2)\), and \(|F_n|\le M_n/2+C_n\), \(C_n=32d_n/m^2\). Consequently \(H_{n,m}\ge T_n+V_n+M_n/2-C_n\), and (20) then bounds the mean positive corner forms by \(\overline E_A+C_n\).

Write the corner decomposition
\(\mu_{A,\xi}=\bigoplus_\lambda s_{\xi\lambda}(I_{V_\lambda}/d_\lambda)\otimes\sigma_{\xi\lambda}\).
The complete boundary has the conjugate carriers, the same actual charge law, and multiplicity states \(\tau_{\xi\lambda}\). Equation (6) makes each part of
\(S_{A,\xi}=H(s_{\xi\cdot})+L_\xi+\sum_\lambda s_{\xi\lambda}S(\sigma_{\xi\lambda})\),
where \(L_\xi=\sum_\lambda s_{\xi\lambda}\log d_\lambda\), separately summable.

Let \(H_{n,m,\lambda}\), \(Z_\lambda\), and \(\Gamma_\lambda\) be the prescribed rank-\(n\) multiplicity Hamiltonian, heat trace, and Gibbs state. With \(E_{\xi\lambda}=\operatorname{Tr}H_{n,m,\lambda}\sigma_{\xi\lambda}\), the new actual branch trials prove
\[
\begin{gathered}
E_{\xi\lambda}\ge-C_n,\qquad
\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}(E_{\xi\lambda}+C_n)
=\overline E_A+C_n<\infty,\\
\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}|\log Z_\lambda|
\le[\log Z_{n,m}^{\rm ambient}(\beta)]_+
+\beta(\overline E_A+C_n)<\infty.
\end{gathered}
\tag{21}
\]
The positive logarithmic tail is bounded by the ambient heat trace. For the negative tail, Gibbs variation gives \(-\log Z_\lambda\le\beta E_{\xi\lambda}-S(\sigma_{\xi\lambda})\le\beta E_{\xi\lambda}\), hence its positive part is at most \(\beta(E_{\xi\lambda}+C_n)\). Thus the charged logarithms are proved summable anew, without retaining the original charge probabilities.

Define \(a_\lambda=\log Z_\lambda-\log d_\lambda-\log Z_n^s\), \(R_{\rm sec}=\sum_\lambda s_\lambda D(\sigma_\lambda\Vert\Gamma_\lambda)\), and \(\Pi_r=\log Z_{r,m}^s/(r^2-1)\). For every even full physical state with these moments, the completed arbitrary-state algebra gives
\[
\begin{aligned}
\mathcal J[\sigma]&=S_A-S_{D_A}-\gamma S_N+\gamma S_D,\\
\mathcal K[\sigma]&=
\frac{\langle a_\lambda\rangle_\sigma+2L_A[\sigma]-R_{\rm sec}[\sigma]}{d_n}
+\frac{\beta k[\sigma]}d-\frac{\mathcal J[\sigma]}{\gamma d},\\
\mathcal K[\sigma]+e_{N,n}[\sigma]
&=\Pi_N-\Pi_n-\frac{D(\sigma\Vert\rho)}d,\\
\Pi_N-\Pi_n&=\overline{\mathcal K}+\overline e_{N,n}
+\frac{\mathfrak D_0}d.
\end{aligned}
\tag{22}
\]
Every signed term is finite by (6), (20), and (21). This directly connects the new branches to the original pressure. The former scalar Gram cut-entropy and charge-preservation transfer is not used.

The actual conditional boundary reference remains
\[
\begin{aligned}
\mathcal T_\xi&=\bigoplus_\lambda s_{\xi\lambda}
|\Omega_\lambda\rangle\langle\Omega_\lambda|
\otimes\Gamma_\lambda\otimes\tau_{\xi\lambda},\\
R_{{\rm joint},\xi}&:=D(\mu_\xi\Vert\mathcal T_\xi)
=\beta E_A[\sigma_\xi]+S_{B,\xi}-S_{N,\xi}-L_\xi
+\sum_\lambda s_{\xi\lambda}\log Z_\lambda.
\end{aligned}
\tag{23}
\]
The charge and boundary entropy decompositions and (21) make all cross entropies finite and give the required support inclusion. Charge coherence is retained in \(S_{N,\xi}\). In particular the boundary state in this reference is the actual branch boundary, not its pinned replacement.

## One true-pin modular budget

Transport the true reference by the same natural dilation: \(\nu_\xi=U_x\Gamma_\xi^{\rm pin}U_x^*\). Its corner and boundary charge law is \(q_{\xi\lambda}\), with multiplicity states \(\zeta_{\xi\lambda}\) and \(\upsilon_{\xi\lambda}\). By (15) and data processing,
\[
\begin{gathered}
D(p\Vert r)+\mathfrak d\le C_{\rm joint},\qquad
\mathfrak d=\sum_\xi p_\xi D(\mu_\xi\Vert\nu_\xi),\\
\mathfrak d_A=\sum_\xi p_\xi D(\mu_{A,\xi}\Vert\nu_{A,\xi})\le\mathfrak d,\qquad
\mathfrak d_B=\sum_\xi p_\xi D(\mu_{B,\xi}\Vert\nu_{B,\xi})\le\mathfrak d,\\
\mathfrak q=\sum_\xi p_\xi D(s_{\xi\cdot}\Vert q_{\xi\cdot}),\qquad
\mathfrak a=\mathfrak d_A-\mathfrak q\ge0,\qquad
\mathfrak b=\mathfrak d_B-\mathfrak q\ge0,\qquad
\mathfrak c=\mathfrak d-\mathfrak d_B\ge0.
\end{gathered}
\tag{24}
\]
Here \(\mathfrak a,\mathfrak b\) are the corner and boundary multiplicity divergences; \(\mathfrak c\) is the full conditional loss, including charge coherence. Finite actual entropies and these divergences give finite actual cross entropies against \(\nu_\xi,\nu_{A,\xi},\nu_{B,\xi}\). In their direct-sum decompositions, the nonnegative charge, carrier, and multiplicity cross entropies are separately summable by Tonelli. Together with (21), this makes the following modular expectations differences of separately finite scalar quantities:
\[
\begin{aligned}
\mathfrak M_{\rm sec}
&=\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}
\operatorname{Tr}\sigma_{\xi\lambda}
(\log\zeta_{\xi\lambda}-\log\Gamma_\lambda),\\
\mathfrak M_{\rm joint}
&=\sum_\xi p_\xi\left[
\beta E_A[\sigma_\xi]+\operatorname{Tr}\mu_\xi\log\nu_\xi
-\operatorname{Tr}\mu_{B,\xi}\log\nu_{B,\xi}
-L_\xi+\sum_\lambda s_{\xi\lambda}\log Z_\lambda\right],\\
\overline R_{\rm sec}&=\mathfrak M_{\rm sec}+\mathfrak a,\qquad
\overline R_{\rm joint}=\mathfrak M_{\rm joint}+\mathfrak c.
\end{aligned}
\tag{25}
\]
No self-adjoint realization of an unrelated sum of unbounded modular logarithms is asserted. The complete true boundary logarithm is retained in \(\mathfrak M_{\rm joint}\).

For a common \(0\le\theta\le1\), set \(R_\theta=(1-\theta)R_{\rm sec}+\theta R_{\rm joint}\) and \(\mathfrak M_\theta=(1-\theta)\mathfrak M_{\rm sec}+\theta\mathfrak M_{\rm joint}\). The exact remainder obeys
\[
\begin{gathered}
\overline R_\theta=\mathfrak M_\theta+\mathfrak E_\theta,\qquad
\mathfrak E_\theta=(1-\theta)\mathfrak a+\theta\mathfrak c\ge0,\\
\mathfrak E_\theta
\le\mathfrak d-\mathfrak q-\theta\mathfrak b
\le C_{\rm joint}-D(p\Vert r)-\mathfrak q-\theta\mathfrak b.
\end{gathered}
\tag{26}
\]
This spends one recorded budget and retains the actual classical label divergence, charge divergence, and conditional boundary divergence. It neither adds two marginal budgets nor chains relative entropies.

## Complete upper comparison

Choose a valid overlap coefficient \(0\le\phi\le\gamma\), and put \(\theta=\alpha\phi/\gamma\le\alpha<1\). For example, any integer \(\max\{1,n-k\}\le l\le n-1\) gives \(c=l(n-l)/[(k+l)(k+l-1)]\) and \(\phi=c/(1+c)\). The overlap theorem applies separately to every original branch, using evenness, full color invariance, and the finite cut entropies above. With \(A_\xi=\sum_\lambda s_{\xi\lambda}a_\lambda\), \(h_\xi=S((\sigma_\xi)_{D_A})\), and \(J_{C,\xi}=I(E_A:D_B\mid D_A)_{\sigma_\xi}\), it gives
\[
\mathcal K[\sigma_\xi]\le
\frac{A_\xi+2(1-\theta)L_\xi-R_{\theta,\xi}
-\theta H(s_{\xi\cdot})+2\theta h_\xi}{d_n}
+\frac{\beta k[\sigma_\xi]}d
-\frac{1-\phi}{\gamma d}J_{C,\xi}.
\tag{27}
\]
Here \(E_A\) inside the conditional mutual information denotes the off-diagonal corner color space. The scalar corner energy carries its state argument elsewhere. All averaged conditional mutual information and overlap terms are finite.

Average (27), then use the exact original-pressure identity (22) and true-reference identity (26). This proves the complete comparison with all new branch quantities explicit:
\[
\boxed{
\begin{aligned}
\Pi_N-\Pi_n\le{}&
\frac{\overline A+2(1-\theta)\overline L
-\mathfrak M_\theta-\mathfrak E_\theta
-\theta\overline H_{\rm ch}+2\theta\overline h}{d_n}
+\frac{\beta k[\rho]}d\\
&-\frac{1-\phi}{\gamma d}\overline J_C
+\overline e_{N,n}+\frac{\mathfrak D_0}d\\
\le{}&
\frac{\overline A+2(1-\theta)\overline L
-\mathfrak M_\theta-\mathfrak E_\theta
-\theta\overline H_{\rm ch}+2\theta\overline h}{d_n}
+\frac{\beta k[\rho]}d
-\frac{1-\phi}{\gamma d}\overline J_C+\varepsilon_{N,k},\\
\varepsilon_{N,k}&:=\eta_{N,k}+\frac{\beta W+H_L}{d}.
\end{aligned}}
\tag{28}
\]
Only the scalar multiplication defect \(k\) has been replaced by its original-state mean. The charge-linear term, carrier entropy, charge entropy, Cartan entropy, and conditional mutual information use the actual joint branches. The actual conditional boundary state in (23) and true pinned boundary logarithm in (25) are both present.

For every fixed deleted rank \(k\), the newly supplied allowances satisfy
\[
\begin{gathered}
\varepsilon_{N,k}
=O_{m,I,k}(N^{-3/2}+\log N/N^2),\qquad
\sum_{N\ge k+2}\varepsilon_{N,k}<\infty,\\
0\le\frac{\mathfrak E_\theta}{d_n}
\le\frac{C_{\rm joint}}{d_n}
=O_{m,I,\kappa_G,\kappa_F,k}(N^{-3/2}),\qquad
\sum_{N\ge k+2}\frac{C_{\rm joint}}{d_n}<\infty.
\end{gathered}
\tag{29}
\]
The term \(-\mathfrak E_\theta/d_n\) is favorable and may be kept. Dropping it raises the upper bound by at most the second allowance in (29); no second positive copy is required in (28). The source-step cost (19), for steps \(O(1/N)\), has the same summable normalization for fixed \(k\). These are separate accounting facts, not a triangle inequality between actual, pinned, and shifted references.

For clarity, the comparison also permits the completed matched local corner output. If a fixed parity-preserving equivariant corner unitary \(V_\xi\) has finite output form energy and lowers \(E_A[\sigma_\xi]\) by \(\alpha G_\xi\) with \(G_\xi\ge0\), apply it to both \(\mu_\xi\) and \(\nu_\xi\). Their pinned-reference divergences and \(\mathfrak E_\theta\) are unchanged, while
\[
\mathfrak M_\theta^{\rm out}
=\mathfrak M_\theta-\beta\alpha\sum_\xi p_\xi G_\xi,\qquad
-\frac{\mathfrak M_\theta^{\rm out}}{d_n}
+\frac{\beta}{d}\sum_\xi p_\xi(k[\sigma_\xi]-G_\xi)
=-\frac{\mathfrak M_\theta}{d_n}+\frac{\beta k[\rho]}d.
\tag{30}
\]
The mean extracted energy is finite by the corner lower bound and finite input energy. The other quantities in (28) stay evaluated on the original branches. Thus matched output does not give a second independent pressure gain, and no full-rank Gibbs variational principle is applied to that local output.

## Remaining estimate

The joint measurement, countable rank interface, logarithmic charge-entropy bound, and signed Cartan cancellation now have summable upper allowances for fixed deletion. This removes the need to transfer the old corner charge law or bound reduced-entropy changes of the globally entangling Yukawa channel.

The leading expression in (28) still contains the charged heat and carrier combination, the true boundary modular expectation, the interaction defect, and the overlap term. No vanishing normalized bound or sufficient sign for their complete combination has been proved. Equation (19) controls only the second-order reference divergence and keeps its first-order pressure derivative explicitly. The scalar-only theorem transporting a Gram pin to a canonical lower-rank corner reference does not automatically transport this joint Gram–Yukawa pin. These missing estimates remain necessary before claiming pressure or energy convergence, mass removal, or the specified low-temperature coefficient.
