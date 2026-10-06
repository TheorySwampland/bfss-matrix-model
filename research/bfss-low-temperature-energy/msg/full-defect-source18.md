# Complete rank-defect source

The complete original multiplication defect has an \(O_k(\sqrt N)\) recorded comparison and an \(O_k(\sqrt N)\) finite source divergence in either orientation. These statements hold for the new actual Gram–Yukawa–potential ensemble, in either the original positive-pin family or the family with the positive Gram–Yukawa separation excess. The global potential pin is retained in both. The exact defect replaces its affine tangent at an \(O_k(1)\) actual-law weighted heat cost. Its actual-input pressure identity retains precisely the original Gibbs expectation of the complete defect.

Lacia read the [entry](../ENTRY.md), [problem](../input/problem.md), [task](full-defect-source-task18.md), complete [potential-instrument derivation](quartic-instrument18.md), and complete [label-dependent Gram-source derivation](label-gram-source-response18.md). Their frozen canonical forms are the [potential instrument](../work/quartic-potential-instrument.md) and [label-dependent Gram source](../work/label-dependent-gram-source.md). The derivation below combines their checked mechanisms using the new three-label law throughout. In particular it uses only a first raw-potential-label moment. The independent [affine check](full-defect-affine-check18.md) and [exact-source check](full-defect-exact-check18.md) give separate derivations and complete-source audits.

## Parameter and actual law

Fix \(m>0\), \(\beta\in I=[\beta_-,\beta_+]\Subset(0,\infty)\), positive \(\kappa_0,\kappa_F,\kappa_V\), a fixed deletion \(k\ge1\), and a source band \(|\lambda|\le b<b'\). Put \(n=N-k\), \(x=n/N\), \(g=\kappa_0/\sqrt N\), \(w=N^{5/4}\), \(Y=F/N^2\), and \(Q_{IJ}=N^{-1}\operatorname{Tr}(X_IX_J)\). The original defect and its coefficients are

\[
\begin{gathered}
K=(1-x)(W_N-V)-(1-\sqrt x)F
=c_GNw(Q)+c_VV+c_FF,\\
w(C)=\tfrac12[(\operatorname{tr}C)^2-\operatorname{tr}(C^2)],
\qquad \mathsf LC=(\operatorname{tr}C)I-C,\\
c_G=\frac{kN^2}{N^2-4},\qquad
c_V=-\frac{k}{N}\left(1+\frac2{N^2-4}\right),\qquad
c_F=-(1-\sqrt x),\\
0<c_G\le G_k:=9k/5,\qquad
|c_V|\le V_k/N,\quad V_k:=7k/5,\qquad |c_F|\le k/N,\\
N\ge N_0:=\left\lceil\max\{k+2,3,(16b'G_k/\kappa_0)^2\}\right\rceil .
\end{gathered}
\tag{1}
\]

Here \(H=T+V+F+M\), \(T=-\Delta/(2N)\), \(M=Nm^2R^2/2\), and \(R^2=\sum_I\operatorname{Tr}X_I^2\); \(V\) is the complete positive commutator potential and \(F\) the original signed Yukawa multiplication operator. The first equality follows from \(W_N=N^4w(Q)/(N^2-4)-2V/(N^2-4)\). The final line is an explicit fixed-deletion tail; a finite prefix is not part of this deformed-lattice statement.

Let \(\rho=e^{-\beta H}/Z\) be the prescribed full physical Gibbs state. Write \(p_\xi,\sigma_\xi\), \(\xi=(j,r,s)\), for the complete actual branches of the new instrument, \(\bar\rho=\sum p_\xi\sigma_\xi\), \(C_j=j/N\), \(c_r=r/N\), and \(v_s=sw\). Every branch is physical and even. The established inputs, with all sums over the actual law, are

\[
\begin{gathered}
\langle R^2\rangle_\rho\le C_RN,\qquad
\langle R^4\rangle_\rho\le C_4N^2,\qquad
\langle T\rangle_\rho,\langle V\rangle_\rho\le C_TN^2,\\
\sum p_\xi\langle N^2\|Q-C_j\|^2\rangle_\xi\le225/2,\quad
\sum p_\xi\langle N^2(Y-c_r)^2\rangle_\xi\le5/2,\quad
\sum p_\xi\langle (V-v_s)^2/w^2\rangle_\xi\le5/2,\\
\left|\sum p_\xi\langle F-N^2c_r\rangle_\xi\right|\le N/2,\qquad
\left|\sum p_\xi\langle V-v_s\rangle_\xi\right|\le w/2,\\
0\le W:=\operatorname{Tr}H(\bar\rho-\rho)\le w_0+w_1\sqrt N,\qquad
w_0=30+5C_R/2,\qquad
w_1=\sqrt{540C_TC_R}+C_\nabla/8,\\
H_L:=H(p)\le(187/4)\log N+C_L,\qquad
\delta S:=\sum p_\xi S(\sigma_\xi)-S(\rho),\qquad
H_L+\delta S\ge0.
\end{gathered}
\tag{2}
\]

All the entropies and actual branch energy means in (2) are finite. The instrument preserves every integrable scalar multiplication mean and every integrable spectral function of \(F\). The potential-instrument theorem supplies \(C_\nabla,C_R,C_4,C_T\) from the fixed-mass heat bounds. The center estimates required here are

\[
\begin{gathered}
\sum p_\xi\|C_j\|^2\le J_N:=2C_4+225/N^2,\qquad
\sum p_\xi c_r^2\le64C_R+5/N^2,\\
\sum p_\xi|v_s|
\le C_TN^2+\left(\sqrt{2/\pi}+\tfrac12\right)w<\infty,\\
\Lambda_j=\|\mathsf LC_j\|^2,\qquad
\overline\Lambda:=\sum p_\xi\Lambda_j\le\Lambda_N:=64J_N .
\end{gathered}
\tag{3}
\]

The map \(\mathsf L\) is self-adjoint with eigenvalues eight and minus one, so \(\|\mathsf L\|=8\) and \(|w(C)|\le4\|C\|^2\). No averaged \(v_s^2\), \(V^2\), or fourth Gram-label moment is assumed.

## Affine completion and positive reference

Define the tangent insertion, translated centers, and full positive pin by

\[
\begin{gathered}
G_\xi=c_GN[\langle\mathsf LC_j,Q\rangle-w(C_j)]+c_FF+c_VV,\\
C_j(\lambda)=T_\lambda C_j,\qquad
T_\lambda=I-\frac{\lambda c_G}{2gN}\mathsf L,\qquad
c_r(\lambda)=c_r-\frac{\lambda c_F}{2\kappa_F},\qquad
v_s(\lambda)=v_s-\frac{\lambda c_Vw^2}{2\kappa_V},\\
U_\xi(\lambda)=gN^2\|Q-C_j(\lambda)\|^2
+\kappa_FN^2(Y-c_r(\lambda))^2
+\frac{\kappa_V}{w^2}(V-v_s(\lambda))^2,\\
a_\xi=\frac{c_G^2\Lambda_j}{g}
+\frac{N^2c_F^2}{\kappa_F}+\frac{w^2c_V^2}{\kappa_V},\qquad
\overline a=\sum p_\xi a_\xi
\le\widehat a_N:=\frac{c_G^2\Lambda_N}{g}
+\frac{N^2c_F^2}{\kappa_F}+\frac{w^2c_V^2}{\kappa_V}.
\end{gathered}
\tag{4}
\]

Write \(U_{G,\xi}(\lambda)\) for the first, Gram, summand of \(U_\xi(\lambda)\). For later uniform constants set \(\Lambda_*=64(2C_4+25)\), valid for \(N\ge3\). Then

\[
\widehat a_N\le a_*\sqrt N,\qquad
a_*=\frac{G_k^2\Lambda_*}{\kappa_0}
+\frac{k^2}{\kappa_F}+\frac{V_k^2}{\kappa_V}.
\tag{5}
\]

Choose \(\diamond\in\{\mathrm{pin},\mathrm{sep}\}\). In the first family \(V^\diamond=0\). In the second family retain exactly the previous positive Gram–Yukawa separation excess:

\[
\begin{gathered}
V^{\mathrm{sep}}=
\frac{gN^2}{\alpha(1-\alpha)}\|Q_A-\alpha Q\|^2
+\frac{\kappa_F}{N^2a(1-a)}(F_A-aF)^2,\qquad
\alpha=\frac{n^2-1}{N^2-1},\quad a=x\alpha,\\
0\le\langle V^\diamond\rangle_{\bar\rho}\le B_N^\diamond,\qquad
B_N^{\mathrm{pin}}=0,\qquad
B_N^{\mathrm{sep}}=16\kappa_0C_4\sqrt N+C_Y\kappa_FC_R,\qquad
C_Y=\frac{16\cdot213888}{9},\\
P_\xi^\diamond(\lambda)=U_\xi(\lambda)+V^\diamond .
\end{gathered}
\tag{6}
\]

Here \(Q_{A,IJ}=N^{-1}\operatorname{Tr}(X_{A,I}X_{A,J})\), and \(F_A\) is the ambient undilated corner Yukawa operator obtained by retaining the corner bosons and fermions in \(F\), as in the [corner transport theorem](../work/joint-yukawa-corner-transport.md). Every square is formed on the ambient space before restriction as a physical quadratic form. The scalar Gram variance estimate and the [uniform Yukawa corner variance](../work/uniform-yukawa-corner-variance.md) apply to this new physical forgotten state: its scalar moments are preserved, and the latter estimate is a physical-state bound. The additional potential channel is scalar and preserves all multiplication expectations used in those bounds. There is no potential separation term. The original interaction and full singlet constraint persist.

The complete affine scalar and completion are

\[
\begin{gathered}
q_\xi^0=c_GNw(C_j)+c_FN^2c_r+c_Vv_s,\qquad
s_\xi(\lambda)=\lambda q_\xi^0-\frac{\lambda^2a_\xi}{4},\\
K_{\xi,\mathrm{tan}}^\diamond(\lambda)
:=H+U_\xi(0)+V^\diamond+\lambda G_\xi
=H+P_\xi^\diamond(\lambda)+s_\xi(\lambda)I .
\end{gathered}
\tag{7}
\]

The scalar includes all three linear center terms and all three quadratic completion terms. It cancels in a normalized Gibbs block and remains in every source-inclusive heat logarithm. Equations (3)–(5) imply \(\sum p_\xi|q_\xi^0|<\infty\) and \(\sum p_\xi a_\xi<\infty\).

The positive pinned forms and their scalar shifts in (6)–(7), at every finite rank, label, positive strength and source value, have the same dense closed form domain

\[
\mathcal D_N=\mathcal Q_{\mathrm{phys}}(H)
\cap\mathcal Q(R^4)\cap\mathcal Q(V^2).
\tag{8}
\]

The positive Gram pin controls \(R^4\) up to a label-dependent constant, since \(R^4/(9N^2)\le\|Q\|^2\le R^4/N^2\). The potential square has the integrability domain of \(V^2\). The Yukawa squares add no domain restriction because \(F^2\le(64(N^2-1)/m^2)H\) physically; the separated Yukawa square is bounded by a fixed-rank multiple of \(R^2\). The separated Gram square is bounded by a fixed-rank multiple of \(R^4\). Closedness follows from the positive-form sum, and density follows from gauge averaging the ambient compactly supported smooth core. Each occupied actual branch is a form trial: its centered potential-square expectation is finite, even though its label average of the uncentered \(V^2\) is not used.

On the larger band \(|\lambda|\le b'\), (1) gives \(\|T_\lambda-I\|\le1/4\), so \(s_{\min}(T_\lambda)\ge1/2\). The same discrete labels obey

\[
\begin{gathered}
\sum_{j\in\mathbb Z^{45}}
e^{-\beta\eta gN^2\|q-T_\lambda j/N\|^2}
\le
\sum_j e^{-\beta\eta g\|NT_\lambda^{-1}q-j\|^2/4}
\le\left(1+\sqrt{\frac{4\pi}{\beta\eta g}}\right)^{45},\\
\widehat Z_{\xi,\eta}^\diamond(\lambda)
:=\operatorname{Tr}_{\mathrm{phys}}e^{-\beta[H+\eta P_\xi^\diamond(\lambda)]},
\qquad
0<\sum_\xi\widehat Z_{\xi,\eta}^\diamond(\lambda)
\le e^{\ell_{\eta,N}}Z,\\
\ell_{\eta,N}
=45\log\left(1+\sqrt{\frac{4\pi}{\beta\eta\kappa_0}}N^{1/4}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta\eta\kappa_F}}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta\eta\kappa_V}}\right).
\end{gathered}
\tag{9}
\]

There is no Jacobian in the discrete Gram inequality. The other two lattices are uniformly translated and retain their one-dimensional Gaussian bounds. The three original pins commute in multiplication spectral calculus; physical Golden–Thompson and monotone summation prove their heat-sum bound. Positive form ordering removes the separation excess only for this upper estimate. This is not a factorization of the selected reference.

For \(|\lambda|\le b\), expanding the actual pin squares and using (2) gives

\[
\begin{gathered}
\overline U(\lambda):=\sum p_\xi\langle U_\xi(\lambda)\rangle_\xi
\le U_{b,N}:=\frac{225}{2}g+\frac52(\kappa_F+\kappa_V)
+bc_G\sqrt{\frac{225\Lambda_N}{2}}
+\frac{bN|c_F|}{2}+\frac{bw|c_V|}{2}
+\frac{b^2\widehat a_N}{4},\\
A_{b,N}^\diamond:=U_{b,N}+B_N^\diamond=O_k(\sqrt N).
\end{gathered}
\tag{10}
\]

For the Gram cross term, Cauchy–Schwarz over labels and branch states gives \(c_GN|\sum p_\xi\langle\mathsf LC_j,Q-C_j\rangle_\xi|\le c_G\sqrt{225\overline\Lambda/2}\). The two scalar cross terms use the signed pointer-bias bounds, not a label second moment.

Write \(\Gamma_\xi^\diamond(\lambda)\) for the normalized Gibbs block at \(\eta=1\), \(\mathcal Z^\diamond(\lambda)=\sum_\xi\widehat Z_{\xi,1}^\diamond(\lambda)\), and \(r_\xi^\diamond(\lambda)=\widehat Z_{\xi,1}^\diamond(\lambda)/\mathcal Z^\diamond(\lambda)\). All estimates with a subscript \(b\) below hold on \(|\lambda|\le b\); the larger band is used for differentiability dominators. The genuine positive-pin law gives the complete record and its own pin moment:

\[
\begin{gathered}
\mathfrak D_{\mathrm{tan}}^\diamond(\lambda)
:=D(p\Vert r^\diamond(\lambda))
+\sum p_\xi D(\sigma_\xi\Vert\Gamma_\xi^\diamond(\lambda))\\
=\log\frac{\mathcal Z^\diamond(\lambda)}Z
+\beta[W+\overline U(\lambda)+\langle V^\diamond\rangle_{\bar\rho}]
-H_L-\delta S
\le C_{b,N}^\diamond:=\ell_{1,N}+\beta(W+A_{b,N}^\diamond),\\
\sum p_\xi\langle P_\xi^\diamond(\lambda)\rangle_{\Gamma_\xi^\diamond(\lambda)}
\le P_{b,N}^\diamond
:=\frac{2\ell_{1/2,N}}{\beta}+2W+2A_{b,N}^\diamond
=O_k(\sqrt N).
\end{gathered}
\tag{11}
\]

The actual trial bounds each positive-pin heat logarithm below by \(S(\sigma_\xi)-\beta\langle H+P_\xi^\diamond(\lambda)\rangle_\xi\), while ordering bounds it above by \(\log Z\). These are integrable before subtraction. For the last line compare strengths one and one half at the same centers, apply the actual trial to the denominator, and apply log-sum and (9) to the numerator. The cancellation is \(H_L+\delta S\ge0\). Thus (11) concerns the complete chosen pin in its own reference family.

## Countable tangent derivative

Define

\[
\begin{gathered}
f_{\xi,\mathrm{tan}}^\diamond(\lambda)
=\log\widehat Z_{\xi,1}^\diamond(\lambda)-\beta s_\xi(\lambda),
\qquad \Psi^\diamond(\lambda)=\sum p_\xi f_{\xi,\mathrm{tan}}^\diamond(\lambda),\\
q_\xi(\lambda)=q_\xi^0-\lambda a_\xi/2,\qquad
h_\xi(\lambda)=G_\xi-q_\xi(\lambda)I\\
=c_GN\langle\mathsf LC_j,Q-C_j(\lambda)\rangle
+c_F[F-N^2c_r(\lambda)]
+c_V[V-v_s(\lambda)],\\
h_\xi(\lambda)^2\le a_\xi U_\xi(\lambda)
\le a_\xi P_\xi^\diamond(\lambda).
\end{gathered}
\tag{12}
\]

The last inequality is weighted Cauchy–Schwarz for the three commuting centered pin observables, including all forty-five Gram coordinates. It is a pointwise multiplication-operator inequality. In particular the coefficient for a finite scalar step is \((\Delta\lambda)^2a_\xi\), and its actual mean is \(O_k(\sqrt N)\).

For a countable first-derivative dominator put \(E_\xi=\langle H\rangle_\xi\), \(U_\xi^0=\langle U_\xi(0)\rangle_\xi\), and \(v_\xi^\diamond=\langle V^\diamond\rangle_\xi\). On the larger band, \(U_\xi(\lambda)\le2U_\xi(0)+(b')^2a_\xi/2\). Smaller-temperature convexity and the actual branch trial give

\[
\begin{gathered}
\langle H+P_\xi^\diamond(\lambda)\rangle_{\Gamma_\xi^\diamond(\lambda)}
\le M_\xi^\diamond:=
\frac2\beta[\log Z(\beta/2)]_+
+2E_\xi+4U_\xi^0+2v_\xi^\diamond+(b')^2a_\xi,\qquad
\sum p_\xi M_\xi^\diamond<\infty,\\
\langle|G_\xi|\rangle_{\Gamma_\xi^\diamond(\lambda)}
\le |q_\xi^0|+\frac{b'a_\xi}{2}
+\sqrt{a_\xi M_\xi^\diamond},\qquad
\sum p_\xi\sqrt{a_\xi M_\xi^\diamond}
\le\sqrt{\overline a\sum p_\xi M_\xi^\diamond}<\infty,\\
\Psi^\diamond\in C^1([-b,b]),\qquad
(\Psi^\diamond)'(\lambda)
=-\beta\sum p_\xi\langle G_\xi\rangle_{\Gamma_\xi^\diamond(\lambda)}.
\end{gathered}
\tag{13}
\]

At a fixed label the affine insertion satisfies \(G_\xi^2\le2|q_\xi^0|^2I+2a_\xi U_\xi(0)\). The common-domain forms vary continuously in relative form norm. Finite spectral projections at cutoffs outside the spectrum are therefore continuous; the physical heat bound at a smaller inverse temperature controls the trace tails. This proves trace-norm continuity of the normalized Gibbs block. Its fixed-label second insertion moment is bounded on the larger band by (12)–(13), so truncating \(G_\xi\) proves continuity of its expectation. Gibbs variation sandwiches the pressure difference quotient between the two adjacent expectations and proves its first derivative. The fixed-label square may contain \(v_s^2\) or \(\|C_j\|^4\); neither is averaged. The displayed first-moment bound supplies the distinct summable dominator for the countable derivative.

The functions themselves have a summable uniform dominator from the trial bound, the heat upper bound, \(U_\xi(\lambda)\le2U_\xi(0)+(b')^2a_\xi/2\), and \(|s_\xi(\lambda)|\le b'|q_\xi^0|+(b')^2a_\xi/4\). Thus (13) also justifies the segment integral and restriction to the closed smaller band. No countable second derivative is used.

Let \(\lambda_t=\lambda_0+t\Delta\lambda\), and \(\mathcal P_\lambda^\diamond=\bigoplus_\xi p_\xi\Gamma_\xi^\diamond(\lambda)\). Equations (11)–(13) and the exact center drift give

\[
\begin{gathered}
e(t)=\Delta\lambda\sum p_\xi
\langle h_\xi(\lambda_t)\rangle_{\Gamma_\xi^\diamond(\lambda_t)},
\qquad |e(t)|\le|\Delta\lambda|\sqrt{\overline aP_{b,N}^\diamond},\\
\Delta\lambda\sum p_\xi[q_\xi(\lambda_0)-q_\xi(\lambda_t)]
=\frac{t(\Delta\lambda)^2\overline a}{2},\\
D(\mathcal P_{\lambda_0}^\diamond\Vert\mathcal P_{\lambda_1}^\diamond)
=\Psi^\diamond(\lambda_1)-\Psi^\diamond(\lambda_0)
-\Delta\lambda(\Psi^\diamond)'(\lambda_0)\\
=\beta\int_0^1[e(0)-e(t)]\,dt
+\frac{\beta(\Delta\lambda)^2\overline a}{4}\\
\le2\beta|\Delta\lambda|\sqrt{\overline aP_{b,N}^\diamond}
+\frac{\beta(\Delta\lambda)^2\overline a}{4}
=O_k(\sqrt N).
\end{gathered}
\tag{14}
\]

The reverse orientation has the same upper bound. Averaged cross energies are finite because \(U_\xi(\lambda_1)\le2U_\xi(\lambda_0)+(\Delta\lambda)^2a_\xi/2\); (13) gives finite averaged energies and entropies. The Gibbs identities are therefore separately integrable before the countable subtraction. The positive scalar drift in (14) is retained.

## Exact defect and heat replacement

The exact family and its remainder are

\[
\begin{gathered}
K_{\xi,\mathrm{ex}}^\diamond(\lambda)
:=H+U_\xi(0)+V^\diamond+\lambda K
=K_{\xi,\mathrm{tan}}^\diamond(\lambda)+\mathcal R_\xi(\lambda),\\
\mathcal R_\xi(\lambda)=\lambda c_GNw(Q-C_j),\qquad
\varepsilon_\lambda=\frac{4|\lambda|c_G}{gN}\le\frac14,\qquad
|\mathcal R_\xi(\lambda)|\le\varepsilon_\lambda U_{G,\xi}(0),\\
D_{G,\xi}(\lambda)=\frac{\lambda^2c_G^2\Lambda_j}{4g},
\qquad
U_{G,\xi}(0)\le2U_{G,\xi}(\lambda)+2D_{G,\xi}(\lambda),\\
\sum p_\xi\langle|\mathcal R_\xi(\lambda)|\rangle_\xi
\le \rho_{\lambda,N}:=\frac{450|\lambda|c_G}{N}.
\end{gathered}
\tag{15}
\]

The quadratic identity \(w(Q)=\langle\mathsf LC_j,Q\rangle-w(C_j)+w(Q-C_j)\) proves the remainder exactly. Only the Gram displacement enters \(D_{G,\xi}\); the Yukawa and potential displacements remain in the complete scalar (7).

Set \(r_\lambda=2\varepsilon_\lambda\), \(d_\xi(\lambda)=2\varepsilon_\lambda D_{G,\xi}(\lambda)\), and \(\overline d(\lambda)=\sum p_\xi d_\xi(\lambda)\). The form sandwich is

\[
\begin{gathered}
H+(1-r_\lambda)P_\xi^\diamond(\lambda)+s_\xi(\lambda)-d_\xi(\lambda)
\le K_{\xi,\mathrm{ex}}^\diamond(\lambda)\\
\le H+(1+r_\lambda)P_\xi^\diamond(\lambda)+s_\xi(\lambda)+d_\xi(\lambda),
\qquad \tfrac12\le1-r_\lambda\le1+r_\lambda\le\tfrac32,\\
\overline D_G(\lambda)=\frac{\lambda^2c_G^2\overline\Lambda}{4g},
\qquad
\overline d(\lambda)=\frac{2|\lambda|^3c_G^3\overline\Lambda}{g^2N}
\le d_*:=\frac{2b^3G_k^3\Lambda_*}{\kappa_0^2}.
\end{gathered}
\tag{16}
\]

Consequently each exact-source block is a genuine lower-bounded closed physical form on (8), with a faithful finite-temperature Gibbs state and finite heat trace. The source may have either sign. No unrestricted exact-source heat sum is normalized.

For \(\eta\in[1/2,3/2]\), let \(\Gamma_{\xi,\eta}^\diamond(\lambda)\) be the positive-pin Gibbs state of \(H+\eta P_\xi^\diamond(\lambda)\). The same half-strength proof as in (11), now at \(\eta\) and \(\eta/2\), gives

\[
\begin{gathered}
\sum p_\xi\langle P_\xi^\diamond(\lambda)\rangle_{\Gamma_{\xi,\eta}^\diamond(\lambda)}
\le \widetilde P_{b,N}^\diamond
:=\frac{4\ell_{1/4,N}}{\beta}+4W+2A_{b,N}^\diamond
=O_k(\sqrt N),\\
f_{\xi,\mathrm{ex}}^\diamond(\lambda)
:=\log\operatorname{Tr}_{\mathrm{phys}}e^{-\beta K_{\xi,\mathrm{ex}}^\diamond(\lambda)},\\
\sum p_\xi|f_{\xi,\mathrm{ex}}^\diamond(\lambda)
-f_{\xi,\mathrm{tan}}^\diamond(\lambda)|
\le E_{b,N}^\diamond(\lambda)
:=
2\beta\varepsilon_\lambda
[\widetilde P_{b,N}^\diamond+\overline D_G(\lambda)]
=O_k(1).
\end{gathered}
\tag{17}
\]

For the last line use heat monotonicity in (16), convexity of the positive-strength heat logarithm, and the selected-family moment at \(1-r_\lambda\). Label by label the absolute heat difference is at most \(\beta r_\lambda\langle P_\xi^\diamond(\lambda)\rangle_{\Gamma_{\xi,1-r_\lambda}^\diamond(\lambda)}+\beta d_\xi(\lambda)\). The complete scalar is present on both sides and cancels in this difference. Averaging its unbounded label values uses the actual law, not an exponential reweighting.

The exact family has its own pin moment. Write \(\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)\) for its normalized Gibbs block, and set \(\theta_\lambda=(1-r_\lambda)/2\in[1/4,1/2]\). Subtract \(\theta_\lambda P_\xi^\diamond(\lambda)\) from its scalar-free Hamiltonian. The lower sandwich is \(H+\theta_\lambda P_\xi^\diamond(\lambda)-d_\xi(\lambda)\). Gibbs variation, log-sum for the positive lattice at \(\theta_\lambda\), and the actual branch trial prove

\[
\begin{aligned}
\sum p_\xi\langle P_\xi^\diamond(\lambda)\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)}
&\le \frac1{\theta_\lambda}
\left[\frac{\ell_{\theta_\lambda,N}}{\beta}
+W+A_{b,N}^\diamond+\overline d(\lambda)+\rho_{\lambda,N}\right]\\
&\le P_{b,N}^{\diamond,\mathrm{ex}}
:=
4\left[\frac{\ell_{1/4,N}}{\beta}+W+A_{b,N}^\diamond
+d_*+\frac{450bc_G}{N}\right]
=O_k(\sqrt N).
\end{aligned}
\tag{18}
\]

This comparison again uses \(H_L+\delta S\ge0\) and never transfers a moment from the tangent family to the exact family.

## Exact record and physical pressure

Keep precisely the tangent positive-pin law \(r^\diamond(\lambda)\) from (11), and replace only its normalized Gibbs blocks. The exact record is

\[
\begin{gathered}
\mathfrak D_{\mathrm{ex}}^\diamond(\lambda)
:=D(p\Vert r^\diamond(\lambda))
+\sum p_\xi D(\sigma_\xi\Vert\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)),\\
\mathfrak D_{\mathrm{ex}}^\diamond(\lambda)
=\mathfrak D_{\mathrm{tan}}^\diamond(\lambda)
+\beta\sum p_\xi\langle\mathcal R_\xi(\lambda)\rangle_\xi
+\sum p_\xi[f_{\xi,\mathrm{ex}}^\diamond(\lambda)
-f_{\xi,\mathrm{tan}}^\diamond(\lambda)],\\
0\le\mathfrak D_{\mathrm{ex}}^\diamond(\lambda)
\le C_{b,N}^{\diamond,\mathrm{ex}}(\lambda)
:=C_{b,N}^\diamond+\beta\rho_{\lambda,N}
+E_{b,N}^\diamond(\lambda)
=O_k(\sqrt N).
\end{gathered}
\tag{19}
\]

Equations (15) and (17) establish the needed absolute finiteness before this subtraction. The reference label law remains a finite genuine positive-pin law for backward as well as forward sources. Its definition does not use the source-inclusive exact heat sum.

Put \(\Theta^\diamond(\lambda)=\sum p_\xi f_{\xi,\mathrm{ex}}^\diamond(\lambda)\) and \(A^\diamond(\lambda)=\sum p_\xi D(\sigma_\xi\Vert\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda))\). Since the exact family is affine in the complete defect, its finite actual Gibbs identities give

\[
\begin{gathered}
\Theta^\diamond(\lambda_1)-\Theta^\diamond(\lambda_0)
=-\beta(\lambda_1-\lambda_0)\langle K\rangle_\rho
+A^\diamond(\lambda_1)-A^\diamond(\lambda_0),\\
0\le A^\diamond(\lambda)\le C_{b,N}^{\diamond,\mathrm{ex}}(\lambda),\\
-C_{b,N}^{\diamond,\mathrm{ex}}(\lambda_0)
\le A^\diamond(\lambda_1)-A^\diamond(\lambda_0)
\le C_{b,N}^{\diamond,\mathrm{ex}}(\lambda_1).
\end{gathered}
\tag{20}
\]

The original Gibbs mean is exact: \(w(Q)\), \(V\), and \(F\) are integrable preserved multiplication observables of the complete instrument, so \(\sum p_\xi\langle K\rangle_\xi=\langle K\rangle_\rho\). The absolute remainder is bounded by the larger endpoint budget. The pressure increment and the physical first-order defect are both retained.

## Direct exact source divergence

For the exact countable derivative, the total and Gram displacement scalars must be distinguished. On the larger band define

\[
\begin{gathered}
\varepsilon_*=\frac{4b'c_G}{gN}\le\tfrac14,\qquad
D_{\mathrm{all},\xi}^*=\frac{(b')^2a_\xi}{4},\qquad
D_{G,\xi}^*=\frac{(b')^2c_G^2\Lambda_j}{4g},\qquad
d_\xi^*=2\varepsilon_*D_{G,\xi}^*,\\
M_{\xi,\mathrm{ex}}^\diamond
:=
\frac4\beta[\log Z]_+
+4E_\xi+(8+4\varepsilon_*)U_\xi^0
+4v_\xi^\diamond+8D_{\mathrm{all},\xi}^*+4d_\xi^*,\\
\langle P_\xi^\diamond(\lambda)\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)}
\le M_{\xi,\mathrm{ex}}^\diamond,\qquad
\sum p_\xi M_{\xi,\mathrm{ex}}^\diamond<\infty.
\end{gathered}
\tag{21}
\]

To obtain this labelwise estimate, repeat the variational subtraction in (18) with \(P_\xi^\diamond(\lambda)/4\), bound its heat logarithm by \(\log Z+\beta d_\xi^*\), and drop the nonnegative actual branch entropy. Use \(P_\xi^\diamond(\lambda)\le2U_\xi(0)+V^\diamond+2D_{\mathrm{all},\xi}^*\) and \(|\mathcal R_\xi(\lambda)|\le\varepsilon_*U_\xi(0)\). Only the Gram displacement appears in \(d_\xi^*\).

The exact insertion has the summable first-moment dominator

\[
\begin{gathered}
K=q_\xi(\lambda)I+h_\xi(\lambda)+c_GNw(Q-C_j),\\
\langle|K|\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)}
\le |q_\xi^0|+\frac{b'a_\xi}{2}
+\sqrt{a_\xi M_{\xi,\mathrm{ex}}^\diamond}
+\frac{8c_G}{gN}(M_{\xi,\mathrm{ex}}^\diamond+D_{G,\xi}^*),\\
\Theta^\diamond\in C^1([-b,b]),\qquad
(\Theta^\diamond)'(\lambda)
=-\beta\sum p_\xi\langle K\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)}.
\end{gathered}
\tag{22}
\]

The remainder term follows from \(|w(Q-C_j)|\le4\|Q-C_j\|^2\) and the Gram square inequality in (15). The mixed term is summable by \(\sum p_\xi\sqrt{a_\xi M_{\xi,\mathrm{ex}}^\diamond}\le\sqrt{\overline a\sum p_\xi M_{\xi,\mathrm{ex}}^\diamond}\). The raw potential center enters only through \(|q_\xi^0|\), and hence only its first moment is used.

For completeness, at a fixed label the exact source is an analytic common-domain form perturbation on the larger band. The Gram insertion obeys \(0\le c_GNw(Q)\le[8c_G/(gN)]U_{G,\xi}(0)+8c_GN\|C_j\|^2I\). The other two insertions are infinitesimally form bounded by their positive translated squares. The tail (1) and the sandwich (16) give local coercivity. After a positive labelwise scalar shift, local form bounds control eigenvalue heat difference quotients by a fixed-label multiple of \(\mu e^{-3\beta\mu/4}\), where \(\mu\) are the shifted eigenvalues. The smaller-temperature trace controls this tail. Differentiating complete finite spectral clusters and then passing through those tails proves the continuous fixed-label first derivative, including at crossings. These constants are not averaged; (22) is the independent countable dominator.

The function values are uniformly dominated as well. The lower sandwich gives \(f_{\xi,\mathrm{ex}}^\diamond(\lambda)\le\log Z-\beta s_\xi(\lambda)+\beta d_\xi^*\). The actual trial gives a lower bound by \(-\beta[E_\xi+U_\xi^0+v_\xi^\diamond+b'\langle|K|\rangle_\xi]\). Its last actual expectation is integrable because the forgotten instrument preserves the mean of the integrable \(|K|\), which commutes with all its Kraus operators. Thus the pressure, its derivative, and its segment integral are justified separately.

Average energies and entropies of the exact reference blocks are finite before using a countable Gibbs identity. Indeed \(J_{\xi,\lambda}:=K_{\xi,\mathrm{ex}}^\diamond(\lambda)-s_\xi(\lambda)+d_\xi(\lambda)\ge H+P_\xi^\diamond(\lambda)/2\ge0\). Temperature convexity, the heat bound \(Z(\beta/2)\), and the actual trial bound give

\[
\begin{gathered}
\langle J_{\xi,\lambda}\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)}
\le \frac2\beta[\log Z(\beta/2)]_+
+2E_\xi+(4+2\varepsilon_*)U_\xi^0
+2v_\xi^\diamond+4D_{\mathrm{all},\xi}^*+2d_\xi^*,\\
\sum p_\xi\langle H\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)}
<\infty,\qquad
\sum p_\xi S(\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda))<\infty .
\end{gathered}
\tag{23}
\]

The entropy bound follows from variation against a smaller-temperature physical Gibbs state. The square comparison between source endpoints and the mean of \(a_\xi\) give finite averaged cross pin energies. The exact remainder at either endpoint is controlled by the same pin and Gram displacement. Thus the finite-source Gibbs identities below do not subtract divergent averages.

Set \(\mathcal E_\lambda^\diamond=\bigoplus_\xi p_\xi\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)\). In this family, put

\[
\begin{gathered}
e_{\mathrm{ex}}(\lambda)
=\sum p_\xi\langle h_\xi(\lambda)\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)},
\qquad
|e_{\mathrm{ex}}(\lambda)|
\le\sqrt{\overline aP_{b,N}^{\diamond,\mathrm{ex}}},\\
t_{\mathrm{ex}}(\lambda)
=\sum p_\xi\langle c_GNw(Q-C_j)\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)},\\
|t_{\mathrm{ex}}(\lambda)|
\le R_{b,N}^\diamond:=
\frac{8c_G}{gN}
\left(P_{b,N}^{\diamond,\mathrm{ex}}+\frac{b^2c_G^2\Lambda_N}{4g}\right)
=O_k(1).
\end{gathered}
\tag{24}
\]

This estimate has no division by \(\lambda\), so it also applies at zero. The mean insertion is \(\sum p_\xi q_\xi^0-\lambda\overline a/2+e_{\mathrm{ex}}(\lambda)+t_{\mathrm{ex}}(\lambda)\). The direct exact-family identity is therefore

\[
\begin{aligned}
D(\mathcal E_{\lambda_0}^\diamond\Vert\mathcal E_{\lambda_1}^\diamond)
&=\Theta^\diamond(\lambda_1)-\Theta^\diamond(\lambda_0)
-\Delta\lambda(\Theta^\diamond)'(\lambda_0)\\
&=\frac{\beta(\Delta\lambda)^2\overline a}{4}
+\beta\Delta\lambda\int_0^1
\big[e_{\mathrm{ex}}(\lambda_0)-e_{\mathrm{ex}}(\lambda_t)
+t_{\mathrm{ex}}(\lambda_0)-t_{\mathrm{ex}}(\lambda_t)\big]\,dt\\
&\le\frac{\beta(\Delta\lambda)^2\overline a}{4}
+2\beta|\Delta\lambda|\sqrt{\overline aP_{b,N}^{\diamond,\mathrm{ex}}}
+2\beta|\Delta\lambda|R_{b,N}^\diamond
=O_k(\sqrt N).
\end{aligned}
\tag{25}
\]

Reversing the segment gives the same upper bound. This proof uses the exact family's own moment and first derivative. It does not use a relative-entropy triangle or an averaged second derivative.

## Explicit scale and scope

All rank-dependent upper bounds above have been displayed in the given physical moment constants. The following constants make the uniform sizes explicit. Put \(W_*=w_0+w_1\), and for \(\eta>0\) define

\[
\begin{gathered}
L_\eta=
45\log\left(1+\sqrt{\frac{4\pi}{\beta_-\eta\kappa_0}}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta_-\eta\kappa_F}}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta_-\eta\kappa_V}}\right),\\
\ell_\eta^*=L_\eta+\frac{45}{2e},\qquad
\ell_{\eta,N}\le L_\eta+\frac{45}{4}\log N
\le\ell_\eta^*\sqrt N,\\
U_*=\frac{225}{2}\kappa_0+\frac52(\kappa_F+\kappa_V)
+bG_k\sqrt{\frac{225\Lambda_*}{2}}+\frac{bk}{2}
+\frac{bV_k}{2}+\frac{b^2a_*}{4},\\
B_*^{\mathrm{pin}}=0,\qquad
B_*^{\mathrm{sep}}=16\kappa_0C_4+C_Y\kappa_FC_R,\qquad
A_*^\diamond=U_*+B_*^\diamond,\\
P_*^\diamond=\frac{2\ell_{1/2}^*}{\beta_-}+2W_*+2A_*^\diamond,\qquad
\widetilde P_*^\diamond=\frac{4\ell_{1/4}^*}{\beta_-}+4W_*+2A_*^\diamond,\\
P_*^{\diamond,\mathrm{ex}}
=4\left[\frac{\ell_{1/4}^*}{\beta_-}+W_*+A_*^\diamond+d_*+450bG_k\right],\qquad
D_*=\frac{b^2G_k^2\Lambda_*}{4\kappa_0},\\
E_*^\diamond=\frac{8\beta_+bG_k}{\kappa_0}
(\widetilde P_*^\diamond+D_*),\qquad
R_*^\diamond=\frac{8G_k}{\kappa_0}(P_*^{\diamond,\mathrm{ex}}+D_*),\\
C_*^{\diamond,\mathrm{ex}}
=\ell_1^*+\beta_+(W_*+A_*^\diamond)
+450\beta_+bG_k+E_*^\diamond .
\end{gathered}
\tag{26}
\]

Here \(\log N\le(2/e)\sqrt N\) for \(N\ge1\). Consequently \(U_{b,N}\le U_*\sqrt N\), \(P_{b,N}^\diamond\le P_*^\diamond\sqrt N\), \(\widetilde P_{b,N}^\diamond\le\widetilde P_*^\diamond\sqrt N\), \(P_{b,N}^{\diamond,\mathrm{ex}}\le P_*^{\diamond,\mathrm{ex}}\sqrt N\), \(E_{b,N}^\diamond(\lambda)\le E_*^\diamond\), \(R_{b,N}^\diamond\le R_*^\diamond\), and \(C_{b,N}^{\diamond,\mathrm{ex}}(\lambda)\le C_*^{\diamond,\mathrm{ex}}\sqrt N\). For a segment in the band, (25) in particular gives

\[
\begin{gathered}
D(\mathcal E_{\lambda_0}^\diamond\Vert\mathcal E_{\lambda_1}^\diamond)
\le
\beta_+\left[
\frac{(\Delta\lambda)^2a_*}{4}
+2|\Delta\lambda|\sqrt{a_*P_*^{\diamond,\mathrm{ex}}}
+2|\Delta\lambda|R_*^\diamond
\right]\sqrt N,\\
\frac1{n^2-1}\le\frac{(k+2)^2}{3N^2}.
\end{gathered}
\tag{27}
\]

The complete chosen exact-reference record (19), its direct finite-source divergence (25), and the remainder in the actual-input identity (20) therefore have separate summable \(O_k(N^{-3/2})\) allowances. The weighted exact-versus-tangent heat replacement (17) is \(O_k(N^{-2})\) after normalization. These are different comparisons, not additional copies of the same record budget. The original-state instrument budget remains \(\sum p_\xi D(\sigma_\xi\Vert\rho)\le\beta W+H_L\).

The full potential pin stays global inside the selected true physical reference. No reference factorization, canonical corner potential pin, or unchanged corner charge law is asserted. The new [actual ensemble interface](full-defect-ensemble18.md) and [canonical comparison](full-defect-canonical18.md) supply the separate charge, entropy, heat, and corner proofs; both complete arguments have been read independently by this source's author. The result here supplies their selected exact-defect reference. It retains the complete physical first-order defect and the full source-inclusive pressure increment. Neither their sign nor an upper bound for the remaining charged heat/carrier, true boundary modular, interaction, and overlap expression follows from the small reference budgets. The full pressure limit, energy limit, mass removal, and low-temperature coefficient remain unresolved.

## Independent check

The author fully read all twenty-seven equations and their proofs. Both supporting reviewers and their independent secondary reviewers completed full-source mathematical audits, and the parent, root, and canonical-interface author also completed independent whole-file reads. All passed. The affine reviewer checked every mixed scalar, lattice, countable first-moment, and finite-segment step; the exact reviewer independently checked the relative-pin sandwich, selected-law record, exact-family pin and energy moments, direct divergence, physical pressure identity, and every uniform constant. The author fully read both supporting derivations, with twenty-five and twenty-two equations respectively.

The final prose makes the smaller source band explicit and identifies mean preservation with the forgotten instrument. Equation tags, mathematical delimiters, environments, local links, control characters, whitespace, and the scoped diff check pass. This source and its two supporting checks are the completed source file set. No earlier source, status, journal, or commit was changed.
