# Label-dependent Gram source and exact quartic tilt

The actual Gram-bin source linear in the unbounded observed center retains an \(O(\sqrt N)\) complete physical record and an \(O(\sqrt N)\) finite-source divergence, using only the established center second moments. Its exact quartic counterpart differs from the tangent source by an \(O(1)\) actual-law weighted heat correction. Keeping the tangent positive-pin label law gives an \(O(\sqrt N)\) record and finite-source divergence for the exact quartic Gibbs blocks, together with an actual-input pressure identity whose first-order term is exactly \(N\langle w(Q)\rangle_\rho\).

The complete [task](../msg/label-gram-source-task18.md), [entry](../ENTRY.md), [problem](../input/problem.md), and [weak-Gram response](../msg/weak-gram-joint-response18.md) were read. The instrument is the unchanged complete [joint instrument](joint-pinned-rank-comparison.md); every actual label and physical branch is retained. The [independent affine calculation](../msg/label-gram-source-independent-check18.md) and [exact-tilt calculation](../msg/exact-quartic-tilt18.md) support the derivation below. This canonical derivation promotes the [frozen assembly](../msg/label-gram-source-response18.md), preserving all mathematical displays. Its [canonical review](label-dependent-gram-source-review.md) covers the complete promoted proof. Only new canonical and completion files are created for this promotion. The separate commutator-potential and remaining modular/heat contributions are not estimated by this result.

## Input and rank tail

Fix \(m>0\), \(\beta\in I=[\beta_-,\beta_+]\Subset(0,\infty)\), \(\kappa_0,\kappa_F>0\), and a source band \(|h|\le b\). Choose \(b'>b\) and work on the explicit tail

\[
g=\frac{\kappa_0}{\sqrt N},
\qquad
N>n\ge2,
\qquad
N\ge N_0:=\left\lceil\max\{3,(16b'/\kappa_0)^2\}\right\rceil.
\tag{1}
\]

All source derivatives at the band endpoints are obtained by restriction from \((-b',b')\). No lattice assertion outside this tail is needed. Let \(\rho=e^{-\beta H}/Z\) be the prescribed full-singlet Gibbs state, and let \(p_\xi,\sigma_\xi\), \(\xi=(j,r)\), be the complete actual joint branches, with forgotten state \(\bar\rho\). Put

\[
Q_{IJ}=N^{-1}\operatorname{Tr}(X_IX_J),
\qquad Y=F/N^2,
\qquad C_j=j/N,
\qquad c_r=r/N,
\qquad R^2=\sum_I\operatorname{Tr}X_I^2.
\tag{2}
\]

The Gram lattice uses the forty-five trace-orthonormal coordinates of real symmetric \(9\times9\) matrices. All expectations below retain the actual probabilities. The established inputs include

\[
\begin{gathered}
\langle R^2\rangle_\rho\le C_RN,
\qquad \langle R^4\rangle_\rho\le C_4N^2,
\qquad \langle T\rangle_\rho\le C_TN^2,
\\
\sum_\xi p_\xi\langle N^2\|Q-C_j\|^2\rangle_{\sigma_\xi}\le225/2,
\qquad
\sum_\xi p_\xi\langle N^2(Y-c_r)^2\rangle_{\sigma_\xi}\le5/2,
\\
0\le\mathfrak w_N:=\operatorname{Tr}H\bar\rho-\operatorname{Tr}H\rho
\le w_0+w_1\sqrt N,
\qquad
w_0=30+5C_R/2,
\quad w_1=\sqrt{540C_TC_R},
\\
H(p)+\delta S\ge0,
\qquad
\delta S=\sum_\xi p_\xi S(\sigma_\xi)-S(\rho).
\end{gathered}
\tag{3}
\]

All displayed entropies and the branch energy means are finite. The instrument preserves every integrable scalar multiplication observable, including \(\|Q\|^2\) and \(w(Q)\). Since \(Q\ge0\), \(\|Q\|^2\le R^4/N^2\). Thus

\[
\sum_\xi p_\xi\|C_j\|^2\le J_N:=2C_4+225/N^2,
\qquad
\sum_\xi p_\xi c_r^2\le64C_R+5/N^2.
\tag{4}
\]

For the second estimate use the established \(F^2\le32N(N^2-1)R^2I\). These are center second moments, not fourth moments of the label law.

## Affine family and full scalar

Define on real symmetric flavor matrices

\[
w(C)=\frac12[(\operatorname{tr}C)^2-\operatorname{tr}(C^2)],
\qquad
\mathsf LC=(\operatorname{tr}C)I-C,
\qquad
\Lambda_j=\|\mathsf LC_j\|^2,
\quad
\overline\Lambda=\sum_\xi p_\xi\Lambda_j\le\Lambda_N:=64J_N.
\tag{5}
\]

The self-adjoint map \(\mathsf L\) has eigenvalues eight and minus one. Hence \(\|\mathsf L\|=8\), \(\langle\mathsf LC,C\rangle=2w(C)\), and \(|w(C)|\le4\|C\|^2\). Define

\[
\begin{gathered}
T_h=I-\frac{h}{2gN}\mathsf L,
\qquad C_j(h)=T_hC_j,
\\
U_\xi(h)=U_{G,\xi}(h)+U_{F,\xi}
=gN^2\|Q-C_j(h)\|^2+\kappa_FN^2(Y-c_r)^2,
\\
G_j=N[\langle\mathsf LC_j,Q\rangle-w(C_j)].
\end{gathered}
\tag{6}
\]

Choose \(\diamond\in\{\mathrm{pin},\mathrm{sep}\}\). Write \(V^{\mathrm{pin}}=0\), while \(V^{\mathrm{sep}}\) is the complete positive separation excess

\[
\begin{gathered}
V^{\mathrm{sep}}
=\frac{gN^2}{\alpha(1-\alpha)}\|Q_A-\alpha Q\|^2
+\frac{\kappa_F}{N^2a(1-a)}(F_A-aF)^2,
\qquad
\alpha=\frac{n^2-1}{N^2-1},
\quad a=\frac{n(n^2-1)}{N(N^2-1)},
\\
B^\diamond:=\langle V^\diamond\rangle_{\bar\rho},
\qquad B^{\mathrm{pin}}=0,
\qquad
B^{\mathrm{sep}}\le16\kappa_0C_4\sqrt N+C_Y\kappa_FC_R,
\quad C_Y=16\cdot213888/9.
\end{gathered}
\tag{7}
\]

The corner observables are the ambient undilated ones of the completed transport theorem. The Gram estimate uses only the fourth-radius moment; the Yukawa estimate is the [uniform corner variance theorem](uniform-yukawa-corner-variance.md). Every square is formed before physical restriction. The original interaction and the full singlet constraint remain in either chosen family.

Put \(P_\xi^\diamond(h)=U_\xi(h)+V^\diamond\). The genuine affine Hamiltonian has the exact completion

\[
\begin{gathered}
K_\xi^\diamond(h)=H+U_\xi(0)+V^\diamond+hG_j
=H+P_\xi^\diamond(h)+s_j(h)I,
\\
s_j(h)=hNw(C_j)-D_j(h),
\qquad
D_j(h)=\frac{h^2\Lambda_j}{4g}.
\end{gathered}
\tag{8}
\]

The complete scalar contains one copy of \(hNw(C_j)\), and its mean can be of order \(N\). It cancels only in each normalized Gibbs state. All forms have the common finite-rank domain \(\mathcal Q_{\mathrm{phys}}(H)\cap\mathcal Q(R^4)\). At fixed rank and label, the Gram pins and Gram separation are bounded by multiples of \(R^4+1\), the positive Gram pin controls \(R^4\) up to a scalar, and every Yukawa square is bounded by a multiple of \(R^2+1\). The positive Gram strength remains nonzero.

## Deformed lattice and record

For \(|h|\le b'\), (1) gives \(\|T_h-I\|\le1/4\), hence \(s_{\min}(T_h)\ge1/2\) and \(\|T_h\|\le3/2\). For every \(q\in\mathbb R^{45}\) and \(\eta>0\),

\[
\sum_{j\in\mathbb Z^{45}}e^{-\beta\eta gN^2\|q-T_hj/N\|^2}
\le\sum_j e^{-\beta\eta g\|NT_h^{-1}q-j\|^2/4}
\le\left(1+\sqrt{\frac{4\pi}{\beta\eta g}}\right)^{45}.
\tag{9}
\]

There is no Jacobian factor: this is a termwise inequality for the same discrete labels. This argument proves the bound for the invertible linear deformation actually used, rather than for arbitrary binwise translations. The unchanged Yukawa lattice and the joint spectral calculus, physical Golden–Thompson inequality, and positive form ordering give

\[
\begin{gathered}
\widehat Z_{\xi,\eta}^\diamond(h)
=\operatorname{Tr}_{\mathrm{phys}}e^{-\beta[H+\eta P_\xi^\diamond(h)]},
\qquad
0<\sum_\xi\widehat Z_{\xi,\eta}^\diamond(h)\le e^{\ell_{\eta,N}}Z,
\\
\ell_{\eta,N}
=45\log\left(1+\sqrt{\frac{4\pi}{\beta\eta\kappa_0}}N^{1/4}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta\eta\kappa_F}}\right)
=O(\log N).
\end{gathered}
\tag{10}
\]

The centers are held fixed when \(\eta\) changes. The bound follows for the full separated form by comparison with the original positive pin; it does not factorize that form.

The actual translated pin has an explicit bound. Expanding its square and applying Cauchy–Schwarz across the actual labels and branches gives

\[
\begin{gathered}
\overline U(h)=\overline U(0)
+hN\sum_\xi p_\xi\langle\mathsf LC_j,Q-C_j\rangle_{\sigma_\xi}
+\frac{h^2\overline\Lambda}{4g},
\\
\left|hN\sum_\xi p_\xi\langle\mathsf LC_j,Q-C_j\rangle_{\sigma_\xi}\right|
\le |h|\sqrt{225\overline\Lambda/2},
\\
\overline U(h)\le U_{b,N}:=
\frac{225}{2}g+\frac52\kappa_F
+b\sqrt{225\Lambda_N/2}+\frac{b^2\Lambda_N}{4g}
=O(\sqrt N).
\end{gathered}
\tag{11}
\]

The cross term is \(O(1)\); the scalar square is \(O(\sqrt N)\). No label independence or bounded-center restriction enters this estimate.

Let \(\Gamma_\xi^\diamond(h)\) be the normalized physical Gibbs state at \(\eta=1\), and define the genuine positive-pin label law
\(r_\xi^\diamond(h)=\widehat Z_{\xi,1}^\diamond(h)/\mathcal Z^\diamond(h)\), with \(\mathcal Z^\diamond(h)=\sum_\xi\widehat Z_{\xi,1}^\diamond(h)\). Set \(A_{b,N}^\diamond=U_{b,N}+B^\diamond\). The complete record identity is

\[
\begin{aligned}
\mathfrak D^\diamond(h)
&:=D(p\Vert r^\diamond(h))
+\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma_\xi^\diamond(h))
\\
&=\log\frac{\mathcal Z^\diamond(h)}Z
+\beta[\mathfrak w_N+\overline U(h)+B^\diamond]-H(p)-\delta S
\\
&\le C_{b,N}^\diamond:=\ell_{1,N}
+\beta[\mathfrak w_N+A_{b,N}^\diamond]
=O(\sqrt N).
\end{aligned}
\tag{12}
\]

The actual branch trial bounds every positive-pin heat logarithm below by a summable actual energy, and positive form ordering bounds it above by \(\log Z\). Together with (3)–(5), this proves that the countable logarithms and relative entropies are finite before subtraction. The entropy sign in (3) supplies the last inequality.

The half-strength comparison in the family actually selected gives

\[
\sum_\xi p_\xi\langle P_\xi^\diamond(h)\rangle_{\Gamma_\xi^\diamond(h)}
\le P_{b,N}^\diamond:=\frac{2\ell_{1/2,N}}\beta
+2\mathfrak w_N+2A_{b,N}^\diamond
=O(\sqrt N).
\tag{13}
\]

Indeed Gibbs variation bounds \(\beta\langle P_\xi\rangle/2\) by \(\log\widehat Z_{\xi,1/2}-\log\widehat Z_{\xi,1}\). The log-sum inequality, actual branch trial, and \(H(p)+\delta S\ge0\) then give (13). It controls the complete separated pin in the separated family, rather than transferring a moment from the original family.

## Countable first derivative

The fixed-law source-inclusive pressure is

\[
\Psi^\diamond(h)=\sum_\xi p_\xi f_\xi^\diamond(h),
\qquad
f_\xi^\diamond(h)=\log\widehat Z_{\xi,1}^\diamond(h)-\beta s_j(h).
\tag{14}
\]

For each fixed label, set \(A_\xi^0=H+U_\xi(0)+V^\diamond\). The multiplication bound

\[
G_j^2\le2N^2w(C_j)^2I+\frac{2\Lambda_j}{g}U_{G,\xi}(0)
\le c_\xi(A_\xi^0+1)
\tag{15}
\]

shows that the affine perturbation is infinitesimally \(A_\xi^0\)-bounded. The per-label analytic family and heat trace at smaller inverse temperature justify its Duhamel first derivative. The label-dependent constant \(c_\xi\), which can contain \(\|C_j\|^4\), is used only at that fixed label and is never averaged.

For the countable average define \(E_\xi=\langle H\rangle_{\sigma_\xi}\), \(U_\xi^0=\langle U_\xi(0)\rangle_{\sigma_\xi}\), and \(v_\xi^\diamond=\langle V^\diamond\rangle_{\sigma_\xi}\). Smaller-temperature convexity and the actual branch trial, using \(U_\xi(h)\le2U_\xi(0)+(b')^2\Lambda_j/(2g)\), give

\[
\begin{gathered}
\langle H+P_\xi^\diamond(h)\rangle_{\Gamma_\xi^\diamond(h)}
\le M_\xi^\diamond,
\qquad
M_\xi^\diamond=
\frac2\beta[\log Z(\beta/2)]_+
+2E_\xi+4U_\xi^0+2v_\xi^\diamond+\frac{(b')^2\Lambda_j}{g},
\\
\sum_\xi p_\xi M_\xi^\diamond<\infty,
\qquad |h|\le b'.
\end{gathered}
\tag{16}
\]

Since \(G_j=N\langle\mathsf LC_j,Q-C_j(h)\rangle+Nw(C_j)-h\Lambda_j/(2g)\), an explicit per-label first-derivative dominator is

\[
\begin{gathered}
\langle|G_j|\rangle_{\Gamma_\xi^\diamond(h)}
\le J_\xi^\diamond:=4N\|C_j\|^2+\frac{b'\Lambda_j}{2g}
+\sqrt{\frac{\Lambda_jM_\xi^\diamond}{g}},
\\
\sum_\xi p_\xi\sqrt{\Lambda_jM_\xi^\diamond/g}
\le\sqrt{\frac{\overline\Lambda}{g}\sum_\xi p_\xi M_\xi^\diamond}<\infty,
\\
\Psi^\diamond\in C^1([-b,b]),
\qquad
(\Psi^\diamond)'(h)=-\beta\sum_\xi p_\xi\langle G_j\rangle_{\Gamma_\xi^\diamond(h)}.
\end{gathered}
\tag{17}
\]

The functions themselves are dominated by the branch trial, the heat upper bound, and \(|s_j(h)|\le4b'N\|C_j\|^2+(b')^2\Lambda_j/(4g)\). Thus differentiation of the complete countable pressure is legitimate. The argument uses \(\sum p\Lambda_j\) and \(\sum pM_\xi\), not their product moment. No averaged second derivative or fourth label moment is asserted.

## Finite source step

For \(h_t=h_0+t\Delta h\) in the source band, let \(\mathcal P_h^\diamond=\bigoplus_\xi p_\xi\Gamma_\xi^\diamond(h)\), and set

\[
\begin{gathered}
e(t)=\Delta h\,N\sum_\xi p_\xi
\langle\mathsf LC_j,Q-C_j(h_t)\rangle_{\Gamma_\xi^\diamond(h_t)},
\qquad
|e(t)|\le |\Delta h|\sqrt{\frac{\overline\Lambda P_{b,N}^\diamond}{g}},
\\
q_j(h):=Nw(C_j)-\frac{h\Lambda_j}{2g},
\qquad
\Delta h[q_j(h_0)-q_j(h_t)]=\frac{t(\Delta h)^2\Lambda_j}{2g}.
\end{gathered}
\tag{18}
\]

The first inequality is the branch pin-square estimate followed by Cauchy–Schwarz over the actual law. In the varying-direction notation, the label coefficient is \((\Delta h)^2\Lambda_j/(gN^2)\); only its mean is used. The second line retains the exact scalar drift. Finite Gibbs identities and (17) give

\[
\begin{aligned}
D(\mathcal P_{h_0}^\diamond\Vert\mathcal P_{h_1}^\diamond)
&=\Psi^\diamond(h_1)-\Psi^\diamond(h_0)-\Delta h(\Psi^\diamond)'(h_0)
\\
&=\beta\int_0^1[e(0)-e(t)]\,dt
+\frac{\beta(\Delta h)^2\overline\Lambda}{4g}
\\
&\le2\beta|\Delta h|\sqrt{\frac{\overline\Lambda P_{b,N}^\diamond}{g}}
+\frac{\beta(\Delta h)^2\overline\Lambda}{4g}
=O(\sqrt N).
\end{aligned}
\tag{19}
\]

Reversing the segment gives the same upper bound. Absolute integrability follows from (17) and the finite heat logarithms. The first-order pressure derivative remains explicit; neither a relative-entropy triangle nor a second derivative is used.

## Actual-input tangent pressure

The exact quadratic identity and the full pointer mean give

\[
\begin{gathered}
G_j=N[w(Q)-w(Q-C_j)],
\qquad
\overline G=\sum_\xi p_\xi\langle G_j\rangle_{\sigma_\xi},
\\
\left|\overline G-N\langle w(Q)\rangle_\rho\right|
\le4N\sum_\xi p_\xi\langle\|Q-C_j\|^2\rangle_{\sigma_\xi}
\le450/N.
\end{gathered}
\tag{20}
\]

Preservation of \(w(Q)\) justifies the input expectation. Define \(A^\diamond(h)=\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma_\xi^\diamond(h))\), so \(0\le A^\diamond(h)\le C_{b,N}^\diamond\). Subtracting the two finite actual Gibbs identities yields

\[
\begin{gathered}
\Psi^\diamond(h_1)-\Psi^\diamond(h_0)
=-\beta\Delta h\,\overline G+A^\diamond(h_1)-A^\diamond(h_0),
\\
\left|\Psi^\diamond(h_1)-\Psi^\diamond(h_0)
+\beta\Delta h\,N\langle w(Q)\rangle_\rho\right|
\le C_{b,N}^\diamond+450\beta|\Delta h|/N.
\end{gathered}
\tag{21}
\]

Endpoint-specific budgets replace the common bound by their maximum, not their sum. Both the linear scalar and the quadratic scalar in (8) are included in this pressure identity.

## Exact quartic tilt

The exact source-inclusive Hamiltonian is

\[
\begin{gathered}
K_{\xi,\mathrm{ex}}^\diamond(h)
=H+U_\xi(0)+V^\diamond+hNw(Q)
=K_\xi^\diamond(h)+\mathcal R_j(h),
\\
\mathcal R_j(h)=hNw(Q-C_j),
\qquad
\varepsilon_h=\frac{4|h|}{gN}\le\frac14,
\qquad
|\mathcal R_j(h)|\le\varepsilon_hU_{G,\xi}(0),
\\
U_{G,\xi}(0)\le2U_{G,\xi}(h)+2D_j(h),
\qquad
\overline D(h)=\frac{h^2\overline\Lambda}{4g},
\qquad
\sum_\xi p_\xi\langle|\mathcal R_j(h)|\rangle_{\sigma_\xi}
\le450|h|/N.
\end{gathered}
\tag{22}
\]

The same estimate on the larger band follows from (1). Put \(r_h=2\varepsilon_h\), \(d_j(h)=2\varepsilon_hD_j(h)\), and \(\overline d(h)=\sum p_\xi d_j(h)\). The form sandwich, with the full selected positive pin, is

\[
\begin{gathered}
H+(1-r_h)P_\xi^\diamond(h)+s_j(h)-d_j(h)
\le K_{\xi,\mathrm{ex}}^\diamond(h)
\le H+(1+r_h)P_\xi^\diamond(h)+s_j(h)+d_j(h),
\\
\tfrac12\le1-r_h\le1+r_h\le\tfrac32,
\qquad
\overline d(h)=\frac{2|h|^3\overline\Lambda}{g^2N}
=\frac{2|h|^3\overline\Lambda}{\kappa_0^2}=O(1).
\end{gathered}
\tag{23}
\]

In particular every exact-tilt block is a genuine lower-bounded physical form with the same quartic domain and finite heat trace. The constants in the sandwich depend on its own label. No sum of source-inclusive exact-tilt heat traces is normalized.

For \(\eta\in[1/2,3/2]\), let \(\Gamma_{\xi,\eta}^\diamond(h)\) denote the normalized Gibbs state of \(H+\eta P_\xi^\diamond(h)\). The same half-strength proof as (13), now at \(\eta\) and \(\eta/2\), gives

\[
\begin{aligned}
\sum_\xi p_\xi\langle P_\xi^\diamond(h)\rangle_{\Gamma_{\xi,\eta}^\diamond(h)}
&\le\frac{2\ell_{\eta/2,N}}{\beta\eta}
+\frac{2\mathfrak w_N}{\eta}+2A_{b,N}^\diamond
\\
&\le\widetilde P_{b,N}^\diamond
:=\frac{4\ell_{1/4,N}}\beta+4\mathfrak w_N+2A_{b,N}^\diamond
=O(\sqrt N).
\end{aligned}
\tag{24}
\]

This supplies the reference moment in the comparison family before it is used. Let \(f_{\xi,\mathrm{ex}}^\diamond(h)=\log\operatorname{Tr}_{\mathrm{phys}}e^{-\beta K_{\xi,\mathrm{ex}}^\diamond(h)}\). Heat monotonicity, convexity in the positive strength, and (23) yield, label by label,
\(|f_{\xi,\mathrm{ex}}^\diamond-f_\xi^\diamond|\le\beta r_h\langle P_\xi^\diamond(h)\rangle_{\Gamma_{\xi,1-r_h}^\diamond(h)}+\beta d_j(h)\). Hence

\[
\sum_\xi p_\xi|f_{\xi,\mathrm{ex}}^\diamond(h)-f_\xi^\diamond(h)|
\le E_{b,N}^\diamond(h)
:=2\beta\varepsilon_h[\widetilde P_{b,N}^\diamond+\overline D(h)]
=O(1).
\tag{25}
\]

The actual-law average, rather than an unrestricted tilted heat sum, makes the label scalar summable. Its complete \(s_j(h)\) is present on both sides and has not been dropped.

There is also a pin moment in the exact family itself. Set \(\theta_h=(1-r_h)/2\in[1/4,1/2]\), and write \(\Gamma_{\xi,\mathrm{ex}}^\diamond(h)\) for its normalized Gibbs state. Subtract \(\theta_hP_\xi^\diamond(h)\) from the exact Hamiltonian after removing its scalar \(s_j(h)\). The lower sandwich gives \(H+\theta_hP_\xi^\diamond(h)-d_j(h)\). Gibbs variation, the positive lattice bound at \(\theta_h\), and the actual trial therefore imply

\[
\begin{aligned}
\sum_\xi p_\xi\langle P_\xi^\diamond(h)\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(h)}
&\le\frac1{\theta_h}\left[
\frac{\ell_{\theta_h,N}}\beta+\mathfrak w_N+A_{b,N}^\diamond
+\overline d(h)+\frac{450|h|}{N}\right]
\\
&\le P_{b,N}^{\diamond,\mathrm{ex}}
:=4\left[\frac{\ell_{1/4,N}}\beta+\mathfrak w_N+A_{b,N}^\diamond
+\frac{2b^3\Lambda_N}{\kappa_0^2}+\frac{450b}{N}\right]
=O(\sqrt N).
\end{aligned}
\tag{26}
\]

The label shift is averaged only after the heat-log inequality. No exponentially weighted sum of its unbounded values is used. The entropy cancellation is again \(H(p)+\delta S\ge0\).

## Exact record and pressure

Keep exactly the tangent positive-pin label law \(r^\diamond(h)\) from (12), and only replace its normalized Gibbs blocks by \(\Gamma_{\xi,\mathrm{ex}}^\diamond(h)\). Define

\[
\begin{gathered}
\mathfrak D_{\mathrm{ex}}^\diamond(h)
:=D(p\Vert r^\diamond(h))
+\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma_{\xi,\mathrm{ex}}^\diamond(h)),
\\
\mathfrak D_{\mathrm{ex}}^\diamond(h)
=\mathfrak D^\diamond(h)
+\beta\sum_\xi p_\xi\langle\mathcal R_j(h)\rangle_{\sigma_\xi}
+\sum_\xi p_\xi[f_{\xi,\mathrm{ex}}^\diamond(h)-f_\xi^\diamond(h)],
\\
0\le\mathfrak D_{\mathrm{ex}}^\diamond(h)
\le C_{b,N}^{\diamond,\mathrm{ex}}(h)
:=C_{b,N}^\diamond+450\beta|h|/N+E_{b,N}^\diamond(h)
=O(\sqrt N).
\end{gathered}
\tag{27}
\]

Equations (22) and (25) establish absolute finiteness before this identity is subtracted. The original law \(p\) and every physical branch are unchanged. The normalized comparison law in (27) is the finite positive tangent-pin law, including for negative \(h\).

Put \(\Theta^\diamond(h)=\sum_\xi p_\xi f_{\xi,\mathrm{ex}}^\diamond(h)\) and \(A_{\mathrm{ex}}^\diamond(h)=\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma_{\xi,\mathrm{ex}}^\diamond(h))\). The exact source family is affine in \(hNw(Q)\), so its finite actual Gibbs identities give

\[
\begin{gathered}
\Theta^\diamond(h_1)-\Theta^\diamond(h_0)
=-\beta\Delta h\,N\langle w(Q)\rangle_\rho
+A_{\mathrm{ex}}^\diamond(h_1)-A_{\mathrm{ex}}^\diamond(h_0),
\\
0\le A_{\mathrm{ex}}^\diamond(h)\le C_{b,N}^{\diamond,\mathrm{ex}}(h),
\\
\left|\Theta^\diamond(h_1)-\Theta^\diamond(h_0)
+\beta\Delta h\,N\langle w(Q)\rangle_\rho\right|
\le\max_{i=0,1}C_{b,N}^{\diamond,\mathrm{ex}}(h_i)
=O(\sqrt N).
\end{gathered}
\tag{28}
\]

This identifies the first-order Gram-quartic contribution exactly, with no pointer approximation in (28). It retains the full pressure increment, rather than inferring a sign or cancellation of it.

## Finite exact source step

The same-source tangent and exact Gibbs blocks can first be compared directly in both directions. Let \(\mathcal E_h^\diamond=\bigoplus_\xi p_\xi\Gamma_{\xi,\mathrm{ex}}^\diamond(h)\). Their finite Gibbs identities, (22), (25), and (26) imply

\[
\begin{gathered}
D(\mathcal P_h^\diamond\Vert\mathcal E_h^\diamond)
\le2E_{b,N}^\diamond(h)=O(1),
\\
D(\mathcal E_h^\diamond\Vert\mathcal P_h^\diamond)
\le E_{b,N}^\diamond(h)
+\beta[r_hP_{b,N}^{\diamond,\mathrm{ex}}+\overline d(h)]
=O(1).
\end{gathered}
\tag{29}
\]

For the first line, the actual-law tangent expectation of \(|\mathcal R_j|\) is at most \(r_h\widetilde P_{b,N}^\diamond+\overline d\); the exact expectation uses its own moment (26). These are direct Gibbs comparisons, not a relative-entropy triangle.

Countable differentiation of the exact pressure also needs its own dominator. Put \(\varepsilon_*=4b'/(gN)\), \(D_j^*=(b')^2\Lambda_j/(4g)\), and \(d_j^*=2\varepsilon_*D_j^*\). At each label, repeat the variational argument for (26) with subtraction \(P_\xi^\diamond(h)/4\). The upper heat logarithm is at most \(\log Z+\beta d_j^*\). Dropping the nonnegative branch entropy and using \(P_\xi^\diamond(h)\le2U_\xi(0)+V^\diamond+2D_j^*\) gives

\[
\begin{gathered}
\langle P_\xi^\diamond(h)\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(h)}
\le M_{\xi,\mathrm{ex}}^\diamond
:=\frac4\beta[\log Z]_++4E_\xi+(8+4\varepsilon_*)U_\xi^0
+4v_\xi^\diamond+8D_j^*+4d_j^*,
\\
\sum_\xi p_\xi M_{\xi,\mathrm{ex}}^\diamond<\infty,
\qquad
\langle|Nw(Q)|\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(h)}
\le\frac{16}{gN}(M_{\xi,\mathrm{ex}}^\diamond+D_j^*)+8N\|C_j\|^2,
\\
\Theta^\diamond\in C^1([-b,b]),
\qquad
(\Theta^\diamond)'(h)=-\beta\sum_\xi p_\xi\langle Nw(Q)\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(h)}.
\end{gathered}
\tag{30}
\]

The insertion bound follows from \(|w(Q)|\le8\|Q-C_j\|^2+8\|C_j\|^2\) and (22). For the per-label analytic justification, the nonnegative quartic insertion satisfies the form inequality \(0\le Nw(Q)\le[8/(gN)]A_\xi^0+8N\|C_j\|^2I\). Since \(8b'/(gN)\le1/2\), the exact family is an analytic common-domain form family with uniform local coercivity on the larger band. This is a form statement, not a common operator-domain assertion.

At a fixed label and source point, a positive scalar shift of that Hamiltonian has eigenvalues \(\mu\). Local form sandwiches bound its eigenvalue heat difference quotients by fixed-label constants times \(\mu e^{-3\beta\mu/4}\). The heat trace at \(\beta/2\) makes this bound summable. Differentiating complete finite spectral clusters and then passing through the controlled trace tails proves the continuous per-label Gibbs first derivative. These fixed-label constants are never averaged. Equation (30) supplies the separate summable first-derivative dominator for the countable pressure, using only the center second moments.

The function values have their own uniform per-label dominator. The lower form sandwich gives \(f_{\xi,\mathrm{ex}}^\diamond(h)\le\log Z-\beta s_j(h)+\beta d_j^*\). The actual branch trial gives \(f_{\xi,\mathrm{ex}}^\diamond(h)\ge-\beta[E_\xi+U_\xi^0+v_\xi^\diamond+b'\langle|Nw(Q)|\rangle_{\sigma_\xi}]\), and the last expectation is at most \(8U_\xi^0/(gN)+8N\|C_j\|^2\). All these terms have finite actual means. Uniform domination of the countable functions therefore does not rely merely on the averaged heat-difference estimate (25).

In the exact reference family write

\[
\begin{gathered}
\sum_\xi p_\xi\langle Nw(Q)\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(h)}
=N\sum_\xi p_\xi w(C_j)-\frac{h\overline\Lambda}{2g}
+e_{\mathrm{ex}}(h)+t_{\mathrm{ex}}(h),
\\
e_{\mathrm{ex}}(h)=N\sum_\xi p_\xi
\langle\mathsf LC_j,Q-C_j(h)\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(h)},
\qquad
|e_{\mathrm{ex}}(h)|\le\sqrt{\frac{\overline\Lambda P_{b,N}^{\diamond,\mathrm{ex}}}{g}},
\\
t_{\mathrm{ex}}(h)=\sum_\xi p_\xi\langle Nw(Q-C_j)\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(h)},
\qquad
|t_{\mathrm{ex}}(h)|\le R_{b,N}^\diamond
:=\frac8{gN}\left(P_{b,N}^{\diamond,\mathrm{ex}}+\frac{b^2\Lambda_N}{4g}\right)
=O(1).
\end{gathered}
\tag{31}
\]

The centered term again uses label-law Cauchy–Schwarz. The remainder estimate uses \(U_{G,\xi}(0)\le2P_\xi^\diamond(h)+2D_j(h)\); it has no division by \(h\) and therefore also holds at zero. For a source segment inside the band, the exact finite Gibbs identity now yields

\[
\begin{aligned}
D(\mathcal E_{h_0}^\diamond\Vert\mathcal E_{h_1}^\diamond)
&=\Theta^\diamond(h_1)-\Theta^\diamond(h_0)-\Delta h(\Theta^\diamond)'(h_0)
\\
&=\frac{\beta(\Delta h)^2\overline\Lambda}{4g}
+\beta\Delta h\int_0^1
[e_{\mathrm{ex}}(h_0)-e_{\mathrm{ex}}(h_t)
+t_{\mathrm{ex}}(h_0)-t_{\mathrm{ex}}(h_t)]\,dt
\\
&\le\frac{\beta(\Delta h)^2\overline\Lambda}{4g}
+2\beta|\Delta h|\sqrt{\frac{\overline\Lambda P_{b,N}^{\diamond,\mathrm{ex}}}{g}}
+2\beta|\Delta h|R_{b,N}^\diamond
=O(\sqrt N).
\end{aligned}
\tag{32}
\]

The reversed segment obeys the same upper bound. The first-order heat term and scalar drift are explicit, and no averaged second derivative is needed.

## Physical defect and scope

For the original bracket quartic, the established [normalization](gaussian-gram-conditioning.md) is

\[
\begin{gathered}
W_N=\frac{N^4}{N^2-4}w(Q)-\frac2{N^2-4}V_N,
\qquad
\mathcal A_N=\frac{N^2}{N^2-4},
\qquad k=N-n,
\quad x=n/N,
\\
(1-x)(W_N-V_N)-(1-\sqrt x)F_N
=k\mathcal A_N\,Nw(Q)
-\frac{k}{N}\left(1+\frac2{N^2-4}\right)V_N
-(1-\sqrt x)F_N.
\end{gathered}
\tag{33}
\]

For fixed deletion \(k\), the coefficient \(k\mathcal A_N\) lies between \(k\) and \(9k/5\), so a fixed source band covers it and its negative. Equation (28) therefore supplies a pressure identity for precisely the Gram part of this physical rank defect. The original commutator potential and signed Yukawa term in (33) remain explicit, as do the true boundary modular, charged heat/carrier, interaction, and overlap contributions of the rank comparison.

On the tail (1), the complete tangent and exact reference records and the finite source divergences in both families cost \(O(\sqrt N)\). The exact-versus-tangent weighted heat correction and same-source divergences cost \(O(1)\). For fixed \(k\), division by \(n^2-1\) gives summable \(O_k(N^{-3/2})\) and \(O_k(N^{-2})\) allowances, respectively. A finite prefix is outside the stated deformed-lattice theorem and does not affect this tail summability. No center truncation, postselection, new fourth label moment, variance-preservation assumption, reference factorization, or removal of the mixed remainder is used.

These estimates do not bound the full leading rank combination and do not establish the thermal limits, mass removal, or low-temperature coefficient. The complete source-inclusive scalar and first-order pressure term remain part of every stated comparison.

## Check status

The affine source, scalar, lattice deformation, pointer factor, countable first derivative, and finite-segment argument pass the [independent supporting review](../msg/label-gram-source-independent-review18.md). The exact-tilt sandwich and selected-family pin moment pass the [separate exact-tilt review](../msg/exact-quartic-tilt-review18.md). All 33 equations and the complete assembled argument pass the [independent assembled-note review](../msg/label-gram-source-response-review18.md); the exact-tilt author also checked the integration in (22)–(33). The author read the complete source and all three reviews. No concurrent weak-Gram source, status, journal, or commit was edited.
