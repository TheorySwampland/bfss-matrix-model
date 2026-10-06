# Mixed affine rank-defect source check

Lacia read the complete [assignment](full-defect-source-task18.md), [potential instrument](quartic-instrument18.md), [label-dependent Gram source](label-gram-source-response18.md), [entry](../ENTRY.md), and [problem](../input/problem.md). This note independently derives the affine part of the requested synthesis, taking the two component instrument theorems as stated inputs. It uses the new complete three-observable law throughout. The resulting complete record and finite source step are \(O_k(\sqrt N)\), without an averaged second raw-potential-label moment. The exact-defect replacement and fresh charged rank interface belong to the parent synthesis.

## Actual input and rank tail

Fix \(m>0\), \(\beta\in[\beta_-,\beta_+]\Subset(0,\infty)\), fixed deletion \(k\ge1\), positive \(\kappa_0,\kappa_F,\kappa_V\), and \(b'>b\ge0\). Write \(n=N-k\ge2\), \(x=n/N\), and use the exact coefficients
\[
\begin{gathered}
g=\kappa_0N^{-1/2},\qquad w_N=N^{5/4},\qquad
c_G=\frac{kN^2}{N^2-4},\qquad
c_V=-\frac{k}{N}\left(1+\frac2{N^2-4}\right),\qquad
c_F=-(1-\sqrt x),\\
0<c_G\le C_G:=9k/5,\qquad
N|c_V|\le C_V:=7k/5,\qquad N|c_F|\le k,\\
N\ge N_0:=\left\lceil\max\left\{k+2,3,
\left(\frac{16b'C_G}{\kappa_0}\right)^2\right\}\right\rceil.
\end{gathered}
\tag{1}
\]
The last coefficient bound uses \(1-\sqrt x=(1-x)/(1+\sqrt x)\). All lattice and source statements below are on this explicit tail; no assertion about a singular deformation in the finite prefix is needed.

Let \(H=H_{N,m}\), \(\rho=e^{-\beta H}/Z\), \(Q_{IJ}=N^{-1}\operatorname{Tr}(X_IX_J)\), \(Y=F/N^2\), and let \(p_\xi,\sigma_\xi\), \(\xi=(j,r,s)\), be the complete actual Gram–Yukawa–potential ensemble from the potential instrument. Put \(C_j=j/N\), \(c_r=r/N\), and \(v_s=sw_N\). Its work, entropy, and actual pointer bounds give
\[
\begin{gathered}
W=\operatorname{Tr}H(\bar\rho-\rho)\le w_0+w_1\sqrt N,
\qquad W\ge0,\qquad
H_L+\delta S\ge0,\\
\sum_\xi p_\xi\langle N^2\|Q-C_j\|^2\rangle_\xi\le225/2,
\quad
\sum_\xi p_\xi\langle N^2(Y-c_r)^2\rangle_\xi\le5/2,
\quad
\sum_\xi p_\xi\langle(V-v_s)^2/w_N^2\rangle_\xi\le5/2,\\
\left|\sum_\xi p_\xi(\langle Y\rangle_\xi-c_r)\right|\le\frac1{2N},
\qquad
\left|\sum_\xi p_\xi(\langle V\rangle_\xi-v_s)\right|\le\frac{w_N}{2}.
\end{gathered}
\tag{2}
\]
Here \(H_L=H(p)<\infty\), \(\delta S=\sum p_\xi S(\sigma_\xi)-S(\rho)\), and both entropy terms are finite. In the work bound, the constants are those of the new instrument: \(w_0=30+5C_R/2\) and \(w_1=\sqrt{540C_TC_R}+C_\nabla/8\). In particular the potential-channel work is included.

The new label law has the same Gram and Yukawa marginals as the corresponding single measurements. Preserved radius moments and the first potential-label estimate imply
\[
\begin{gathered}
\sum_\xi p_\xi\|C_j\|^2\le J_N:=2C_4+225/N^2,
\qquad
\sum_\xi p_\xi c_r^2\le64C_R+5/N^2,\\
\sum_\xi p_\xi|v_s|
\le C_TN^2+\left(\sqrt{2/\pi}+\tfrac12\right)w_N<\infty.
\end{gathered}
\tag{3}
\]
No \(p\)-average of \(v_s^2\) is used. Each occupied branch nevertheless has finite individual \(V^2\) expectation, by its centered-square estimate at that fixed label. The complete branch energy, pin-error, and entropy means in (2) are finite on this new law.

## Exact affine completion

On real symmetric \(9\times9\) matrices define
\[
\begin{gathered}
w(C)=\tfrac12[(\operatorname{tr}C)^2-\operatorname{tr}(C^2)],\qquad
\mathsf LC=(\operatorname{tr}C)I-C,\\
\|\mathsf L\|=8,\qquad
\langle\mathsf LC,C\rangle=2w(C),\qquad
|w(C)|\le4\|C\|^2,\\
\Lambda_j=\|\mathsf LC_j\|^2,\qquad
\overline\Lambda=\sum_\xi p_\xi\Lambda_j\le\Lambda_N:=64J_N.
\end{gathered}
\tag{4}
\]
The eigenvalues of \(\mathsf L\) are eight on the scalar line and minus one on the trace-free subspace. Use the source and translated centers
\[
\begin{gathered}
G_\xi=c_GN[\langle\mathsf LC_j,Q\rangle-w(C_j)]+c_FF+c_VV,\\
T_\lambda=I-\frac{\lambda c_G}{2gN}\mathsf L,
\qquad C_j(\lambda)=T_\lambda C_j,\qquad
c_r(\lambda)=c_r-\frac{\lambda c_F}{2\kappa_F},\qquad
v_s(\lambda)=v_s-\frac{\lambda c_Vw_N^2}{2\kappa_V},\\
U_\xi(\lambda)=gN^2\|Q-C_j(\lambda)\|^2
+\kappa_FN^2(Y-c_r(\lambda))^2
+\frac{\kappa_V}{w_N^2}(V-v_s(\lambda))^2.
\end{gathered}
\tag{5}
\]

Choose \(\diamond\in\{\mathrm{pin},\mathrm{sep}\}\). Let \(V^{\mathrm{pin}}=0\), while \(V^{\mathrm{sep}}\) is exactly the old positive Gram–Yukawa separation excess, formed before full physical restriction. The global potential pin is not split. The state-independent corner estimates and the preserved actual radius moments give, on the new law,
\[
\begin{gathered}
v_\xi^\diamond=\langle V^\diamond\rangle_{\sigma_\xi},\qquad
B^\diamond=\sum_\xi p_\xi v_\xi^\diamond,\qquad
B^{\mathrm{pin}}=0,\\
B^{\mathrm{sep}}\le16\kappa_0C_4\sqrt N+C_Y\kappa_FC_R,
\qquad C_Y=16\cdot213888/9,\qquad
P_\xi^\diamond(\lambda)=U_\xi(\lambda)+V^\diamond.
\end{gathered}
\tag{6}
\]
This uses physical Haar invariance of the new branches and the ambient Yukawa variance bound, not preservation of an old branch variance or charge law.

Define the two label coefficients
\[
\begin{gathered}
a_\xi=c_GNw(C_j)+N^2c_Fc_r+c_Vv_s,\\
B_\xi=\frac{c_G^2\Lambda_j}{g}
+\frac{N^2c_F^2}{\kappa_F}
+\frac{w_N^2c_V^2}{\kappa_V},\qquad
s_\xi(\lambda)=\lambda a_\xi-\frac{\lambda^2}{4}B_\xi.
\end{gathered}
\tag{7}
\]
Expanding all three squares proves the full scalar-inclusive identity
\[
\begin{gathered}
K_\xi^\diamond(\lambda)
=H+U_\xi(0)+V^\diamond+\lambda G_\xi
=H+P_\xi^\diamond(\lambda)+s_\xi(\lambda)I,\\
q_\xi(\lambda):=s_\xi'(\lambda)=a_\xi-\lambda B_\xi/2.
\end{gathered}
\tag{8}
\]
The Gram scalar contains one copy of \(\lambda c_GNw(C_j)\), not two. The other linear scalars are \(\lambda N^2c_Fc_r\) and \(\lambda c_Vv_s\). All three quadratic completion terms have the negative sign in (7).

At every finite rank and fixed label, the common positive form domain is
\[
\mathcal D_N=\mathcal Q_{\mathrm{phys}}(H)
\cap\mathcal Q(R^4)\cap\mathcal Q(V^2).
\tag{9}
\]
The translated Gram square controls \(R^4\) up to a label scalar, the potential square has the domain of \(V^2\), and \(F^2\le(64(N^2-1)/m^2)H\) on the physical space. The old separation forms add no larger domain requirement. Positive-sum closedness, density of compactly supported smooth physical vectors, and heat ordering apply at fixed \(g>0\). No rank-uniform lower bound on \(g\) is needed.

The centered insertion has the exact decomposition and weighted square bound
\[
\begin{aligned}
G_\xi-q_\xi(\lambda)
={}&c_GN\langle\mathsf LC_j,Q-C_j(\lambda)\rangle
+c_FN^2(Y-c_r(\lambda))+c_V(V-v_s(\lambda)),\\
[G_\xi-q_\xi(\lambda)]^2
\le{}&B_\xi U_\xi(\lambda)
\le B_\xi P_\xi^\diamond(\lambda).
\end{aligned}
\tag{10}
\]
All centered observables in this line commute: \(Q,V\) are scalar multipliers and \(F\) is a matrix multiplier at the same configuration. Weighted Cauchy–Schwarz therefore applies in their joint spectral calculus. The last inequality uses only positivity of the separation form, not its commutation with the insertion.

The coefficient has the required finite actual mean:
\[
\begin{gathered}
\overline B:=\sum_\xi p_\xi B_\xi
\le\widehat B_{N,k}:=
\frac{c_G^2\Lambda_N}{g}+\frac{N^2c_F^2}{\kappa_F}
+\frac{w_N^2c_V^2}{\kappa_V},\\
\widehat B_{N,k}\le K_B\sqrt N,\qquad
K_B=\frac{C_G^2\Lambda_*}{\kappa_0}
+\frac{k^2}{\kappa_F}+\frac{C_V^2}{\kappa_V},\qquad
\Lambda_*=64(2C_4+25).
\end{gathered}
\tag{11}
\]
Here \(N\ge3\) gives \(\Lambda_N\le\Lambda_*\), and the constant Yukawa contribution was harmlessly bounded by its coefficient times \(\sqrt N\).

## Deformed lattice and complete record

On \(|\lambda|\le b'\), (1) gives \(\|T_\lambda-I\|\le1/4\). In particular \(s_{\min}(T_\lambda)\ge1/2\). For every \(q\in\mathbb R^{45}\) and \(\eta>0\),
\[
\sum_j e^{-\beta\eta gN^2\|q-T_\lambda j/N\|^2}
\le\sum_j e^{-\beta\eta g\|NT_\lambda^{-1}q-j\|^2/4}
\le\left(1+\sqrt{\frac{4\pi}{\beta\eta g}}\right)^{45}.
\tag{12}
\]
This is a termwise bound on the same discrete labels, with no Jacobian factor. The Yukawa and potential lattices undergo uniform translations, so their usual one-dimensional lattice estimates remain valid.

Keep every center fixed while varying the auxiliary strength \(\eta\). Positive ordering removes \(V^\diamond\) for an upper trace bound. The joint spectral calculus and physical Golden–Thompson inequality then give
\[
\begin{gathered}
\widehat Z_{\xi,\eta}^\diamond(\lambda)
=\operatorname{Tr}_{\mathrm{phys}}e^{-\beta[H+\eta P_\xi^\diamond(\lambda)]},
\qquad
0<\sum_\xi\widehat Z_{\xi,\eta}^\diamond(\lambda)
\le e^{\ell_{\eta,N}}Z,\\
\ell_{\eta,N}
=45\log\left(1+\sqrt{\frac{4\pi}{\beta\eta\kappa_0}}N^{1/4}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta\eta\kappa_F}}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta\eta\kappa_V}}\right)
=O(1+\log N).
\end{gathered}
\tag{13}
\]
The explicit uniform bound is \(\ell_{\eta,N}\le L_\eta+(45/4)\log N\), where \(L_\eta\) is the same expression with \(N^{1/4}\) replaced by one and \(\beta\) replaced by \(\beta_-\). The separated trace is still a full physical trace; (13) is not a factorization.

On \(|\lambda|\le b\), the actual translated pin is controlled by expanding its squares. Its Gram cross term is bounded using Cauchy–Schwarz over the labels and the branches; the other cross terms use the signed pointer biases in (2). This gives
\[
\begin{gathered}
\overline U(\lambda):=\sum_\xi p_\xi\langle U_\xi(\lambda)\rangle_{\sigma_\xi}
\le U_{b,N,k},\\
U_{b,N,k}:=\frac{225}{2}g+\frac52(\kappa_F+\kappa_V)
+b\left[c_G\sqrt{225\Lambda_N/2}
+\frac{N|c_F|}{2}+\frac{w_N|c_V|}{2}\right]
+\frac{b^2}{4}\widehat B_{N,k}
=O_k(\sqrt N).
\end{gathered}
\tag{14}
\]
For example the Gram cross term is \(\lambda c_GN\sum p_\xi\langle\mathsf LC_j,Q-C_j\rangle_\xi\), whose magnitude is at most \(|\lambda|c_G\sqrt{225\overline\Lambda/2}\). No label independence is used. The potential cross term is \(O_k(N^{1/4})\), and its quadratic completion term is \(O_k(\sqrt N)\).

Let \(\Gamma_\xi^\diamond(\lambda)\) be the normalized Gibbs state of \(H+P_\xi^\diamond(\lambda)\), equivalently of \(K_\xi^\diamond(\lambda)\), and let \(r_\xi^\diamond(\lambda)\) be the law normalized from \(\widehat Z_{\xi,1}^\diamond(\lambda)\). The finite complete record identity and bound are
\[
\begin{aligned}
\mathfrak D^\diamond(\lambda)
&:=D(p\Vert r^\diamond(\lambda))
+\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma_\xi^\diamond(\lambda))\\
&=\log\frac{\sum_\xi\widehat Z_{\xi,1}^\diamond(\lambda)}Z
+\beta[W+\overline U(\lambda)+B^\diamond]-H_L-\delta S\\
&\le C_{b,N,k}^\diamond
:=\ell_{1,N}+\beta[W+U_{b,N,k}+B^\diamond]
=O_k(\sqrt N).
\end{aligned}
\tag{15}
\]
Each positive-pin heat logarithm lies between the integrable actual-trial lower bound \(-\beta\langle H+P_\xi^\diamond(\lambda)\rangle_{\sigma_\xi}\) and \(\log Z\). This proves absolute summability before subtraction. The existing finite label and branch entropy means then justify every recorded term. The genuine positive-pin law is retained; no unrestricted scalar-inclusive heat sum is normalized.

Comparing strengths one and one half at the same centers, then using the actual trial and the lattice log-sum bound, proves the selected reference's own complete-pin estimate
\[
\sum_\xi p_\xi\langle P_\xi^\diamond(\lambda)\rangle_{\Gamma_\xi^\diamond(\lambda)}
\le P_{b,N,k}^\diamond
:=\frac{2\ell_{1/2,N}}{\beta}+2W
+2[U_{b,N,k}+B^\diamond]
=O_k(\sqrt N).
\tag{16}
\]
The discarded term is \(-2(H_L+\delta S)/\beta\le0\). For the separated family the entire positive pin, including \(V^\diamond\), is scaled in this argument. No moment is transferred between different reference families.

## Countable first derivative

Use the scalar-inclusive fixed-law pressure
\[
\Psi^\diamond(\lambda)=\sum_\xi p_\xi f_\xi^\diamond(\lambda),
\qquad
f_\xi^\diamond(\lambda)=\log\widehat Z_{\xi,1}^\diamond(\lambda)
-\beta s_\xi(\lambda).
\tag{17}
\]
For fixed label, \(A_\xi^0=H+P_\xi^\diamond(0)\ge0\), and (10) at zero gives
\[
G_\xi^2\le2a_\xi^2I+2B_\xi U_\xi(0)
\le2a_\xi^2I+2B_\xi A_\xi^0.
\tag{18}
\]
Thus \(G_\xi\) is infinitesimally bounded with respect to \(A_\xi^0\) on its operator domain. Equivalently one can use the common-domain form family. The fixed-label affine Gibbs first derivative follows by the per-label heat argument in the two component proofs: compact spectral truncations and a smaller-temperature heat trace justify differentiation, while local form bounds control the tails. Label constants may contain \(v_s^2\) and \(\|C_j\|^4\); they are used only at that fixed label and are never averaged.

For the countable step set \(E_\xi=\langle H\rangle_{\sigma_\xi}\) and \(U_\xi^0=\langle U_\xi(0)\rangle_{\sigma_\xi}\). The elementary square inequality gives \(U_\xi(\lambda)\le2U_\xi(0)+\lambda^2B_\xi/2\). Temperature convexity and the actual branch trial therefore give the following uniform bound on the larger source band:
\[
\begin{gathered}
\langle H+P_\xi^\diamond(\lambda)\rangle_{\Gamma_\xi^\diamond(\lambda)}
\le M_\xi^\diamond,\\
M_\xi^\diamond=\frac2\beta[\log Z(\beta/2)]_+
+2E_\xi+4U_\xi^0+2v_\xi^\diamond+(b')^2B_\xi,
\qquad \sum_\xi p_\xi M_\xi^\diamond<\infty.
\end{gathered}
\tag{19}
\]
The first absolute source moment is consequently dominated by
\[
\begin{gathered}
\langle|G_\xi|\rangle_{\Gamma_\xi^\diamond(\lambda)}
\le J_\xi^\diamond:=|a_\xi|+\frac{b'}2B_\xi
+\sqrt{B_\xi M_\xi^\diamond},\\
|a_\xi|\le4c_GN\|C_j\|^2+N^2|c_F||c_r|+|c_V||v_s|,\\
\sum_\xi p_\xi\sqrt{B_\xi M_\xi^\diamond}
\le\sqrt{\overline B\sum_\xi p_\xi M_\xi^\diamond}<\infty.
\end{gathered}
\tag{20}
\]
This uses the separate means of \(B_\xi\) and \(M_\xi^\diamond\), not the product moment \(\sum p_\xi B_\xi M_\xi^\diamond\). The only raw potential-center quantity in the dominator is \(|v_s|\). The heat trials and \(|s_\xi(\lambda)|\le b'|a_\xi|+(b')^2B_\xi/4\) also dominate the function values uniformly. Dominated differentiation and segment integration therefore yield
\[
\Psi^\diamond\in C^1([-b,b]),\qquad
(\Psi^\diamond)'(\lambda)
=-\beta\sum_\xi p_\xi\langle G_\xi\rangle_{\Gamma_\xi^\diamond(\lambda)}.
\tag{21}
\]
Band endpoints are restrictions from the larger open band. No averaged second derivative is required or asserted.

## Direct finite step and actual input

For \(\lambda_t=\lambda_0+t\Delta\lambda\) in the band, set \(\mathcal P_\lambda^\diamond=\bigoplus_\xi p_\xi\Gamma_\xi^\diamond(\lambda)\). From (10), Cauchy–Schwarz first within each reference and then across the label law gives
\[
\begin{gathered}
e(t)=\Delta\lambda\sum_\xi p_\xi
\langle G_\xi-q_\xi(\lambda_t)\rangle_{\Gamma_\xi^\diamond(\lambda_t)},
\qquad
|e(t)|\le|\Delta\lambda|\sqrt{\overline B P_{b,N,k}^\diamond},\\
\Delta\lambda[q_\xi(\lambda_0)-q_\xi(\lambda_t)]
=\frac{t(\Delta\lambda)^2}{2}B_\xi,\qquad
\overline A_\Delta:=(\Delta\lambda)^2\overline B=O_k(\sqrt N).
\end{gathered}
\tag{22}
\]
In particular no expectation of \(B_\xi P_\xi^\diamond\) across labels is introduced. Cross energies of two reference endpoints are finite because \(U_\xi(\lambda_1)\le2U_\xi(\lambda_0)+(\Delta\lambda)^2B_\xi/2\). Equations (19)–(20) and the heat bounds give finite averaged reference entropies and scalar heat terms. Thus the following countable Gibbs subtraction is legitimate before its estimate:
\[
\begin{aligned}
D(\mathcal P_{\lambda_0}^\diamond\Vert\mathcal P_{\lambda_1}^\diamond)
&=\Psi^\diamond(\lambda_1)-\Psi^\diamond(\lambda_0)
-\Delta\lambda(\Psi^\diamond)'(\lambda_0)\\
&=\beta\int_0^1[e(0)-e(t)]\,dt
+\frac{\beta(\Delta\lambda)^2}{4}\overline B\\
&\le2\beta|\Delta\lambda|\sqrt{\overline B P_{b,N,k}^\diamond}
+\frac{\beta(\Delta\lambda)^2}{4}\overline B
=O_k(\sqrt N).
\end{aligned}
\tag{23}
\]
The same bound holds in reverse. This is a direct finite-segment identity in the selected family. It retains the positive scalar drift and the first-order pressure term, and uses no relative-entropy triangle inequality.

The exact quadratic identity also fixes the input centering:
\[
\begin{gathered}
K_{N,n}=c_GNw(Q)+c_VV+c_FF,\qquad
K_{N,n}-G_\xi=c_GNw(Q-C_j),\\
\overline G:=\sum_\xi p_\xi\langle G_\xi\rangle_{\sigma_\xi},\qquad
|\overline G-\langle K_{N,n}\rangle_\rho|
\le4c_GN\sum_\xi p_\xi\langle\|Q-C_j\|^2\rangle_{\sigma_\xi}
\le\frac{450c_G}{N}.
\end{gathered}
\tag{24}
\]
The new forgotten channel preserves \(w(Q),V,F\) in mean, so the expectation on the right is the original physical Gibbs expectation. This fact does not identify individual branch laws with the old joint ensemble.

Finally put \(A^\diamond(\lambda)=\sum_\xi p_\xi D(\sigma_\xi\Vert\Gamma_\xi^\diamond(\lambda))\). The complete record gives \(0\le A^\diamond\le C_{b,N,k}^\diamond\), and subtraction of the finite actual Gibbs identities gives
\[
\begin{gathered}
\Psi^\diamond(\lambda_1)-\Psi^\diamond(\lambda_0)
=-\beta\Delta\lambda\,\overline G
+A^\diamond(\lambda_1)-A^\diamond(\lambda_0),\\
\left|\Psi^\diamond(\lambda_1)-\Psi^\diamond(\lambda_0)
+\beta\Delta\lambda\langle K_{N,n}\rangle_\rho\right|
\le C_{b,N,k}^\diamond+\frac{450\beta|\Delta\lambda|c_G}{N}.
\end{gathered}
\tag{25}
\]
Endpoint-specific record bounds can replace the common \(C_{b,N,k}^\diamond\) by their maximum, not their sum. The exact-source family would remove the last tangent error, but its separate relative-pin argument is not presumed here.

For fixed \(k\), \(1/(n^2-1)\le(k+2)^2/(3N^2)\). The complete affine record, finite source divergence, and centered input heat remainder therefore have separate summable \(O_k(N^{-3/2})\) allowances on the tail (1). This does not prescribe charging the same record more than once. The actual first-order defect, global potential pin, original interaction, and physical constraint remain. No factorization, old-charge-law transfer, or upper estimate for the full leading rank expression follows from this affine calculation.

## Independent check

The existing secondary reviewer independently read both complete component sources and rederived the coefficient bounds, full scalar, lattice tail, actual pin estimate, chosen-reference moment, first-derivative dominator, finite-segment sign, and input tangent error. The parent and secondary then fully read all twenty-five equations and every proof in this assembled file; both mathematical reviews pass. The author and secondary fully reread the repaired source, and scoped checks pass for equation tags, mathematical delimiters, environments, local links, control characters, and whitespace. No old source, status, journal, or commit was edited.

Lacia also fully read all twenty-seven equations and every proof of the assembled [complete rank-defect source](full-defect-source18.md). The exact-family sandwich, weighted heat replacement, selected tangent label law, distinction between total and Gram displacement scalars, exact pin and energy dominators, countable first derivative, endpoint remainder, direct divergence, and explicit final constants all pass independent rederivation. The existing secondary independently completed the same full read and also found no issue. This review does not extend the source theorem to the separate fresh charged rank interface.
