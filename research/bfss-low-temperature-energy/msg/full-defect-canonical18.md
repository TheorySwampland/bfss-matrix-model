# Complete-defect canonical rank interface

The complete Gram–Yukawa–potential ensemble admits the same retained canonical corner replacement, with its own actual charge and boundary states. The corner reference contains only positive Gram and Yukawa pins. Its mean costs \(O_k(1)\) at zero source and \(O_k(\sqrt N)\) on the label-dependent source band. The complete charged heat and relative-entropy comparison therefore has a summable normalized upper allowance. The selected exact-defect full reference retains the global potential pin and the true boundary modular logarithm.

The complete [task](full-defect-source-task18.md), [entry](../ENTRY.md), and [problem](../input/problem.md) govern this note. The [potential instrument](quartic-instrument18.md), [label-dependent source](label-gram-source-response18.md), and all thirty equations of the [joint rank comparison](../work/joint-pinned-rank-comparison.md) were read in full. The fresh [ensemble interface](full-defect-ensemble18.md) and [complete source calculation](full-defect-source18.md) supply the new actual entropy and exact-reference inputs stated below. This note proves their canonical combination; it does not identify a full-reference marginal with a canonical Gibbs state.

## Actual ensemble and selected reference

Fix \(m>0\), a compact positive temperature band, positive \(\kappa_0,\kappa_F,\kappa_V\), a deleted rank \(k\ge1\), and \(N>n=N-k\ge2\). Use
\[
\begin{gathered}
d=N^2-1,\quad d_n=n^2-1,\quad x=n/N,\quad
\alpha=d_n/d,\quad a=\alpha x,\quad
\chi=\alpha/x^2\in[3/4,1],\quad
\gamma=\frac{n(n-1)}{N(N-1)},\\
g=\kappa_0N^{-1/2},\qquad w_N=N^{5/4},\\
c_G=\frac{kN^2}{N^2-4},\qquad
c_V=-\frac{k}{N}\left(1+\frac2{N^2-4}\right),\qquad
c_F=-(1-\sqrt x),\\
K=K_{N,n}=c_GNw(Q)+c_VV_N+c_FF_N,
\qquad w(Q)=\tfrac12[(\operatorname{tr}Q)^2-\operatorname{tr}Q^2].
\end{gathered}
\tag{1}
\]
Thus \(\chi\) is the corner normalization and \(c_G\) is the source coefficient. Bars denote the new complete actual law \(p_\xi,\sigma_\xi\), \(\xi=(j,r,s)\), throughout. Its forgotten state is \(\bar\rho\), and \(\rho\) is the original full-singlet Gibbs state. Here \(Q_{IJ}=N^{-1}\operatorname{Tr}(X_IX_J)\), \(R^2=\sum_I\operatorname{Tr}X_I^2\), \(F=F_N\), \(C_j=j/N\), \(c_r=r/N\), and \(v_s=sw_N\). The complete instrument gives
\[
\begin{gathered}
0\le W:=\operatorname{Tr}H\bar\rho-\operatorname{Tr}H\rho=O(\sqrt N),\qquad
H_L:=H(p)\le\tfrac{187}{4}\log N+C,\\
\overline{N^2\|Q-C_j\|^2}\le225/2,\qquad
\overline{(F-N^2c_r)^2/N^2}\le5/2,\qquad
\left|\overline{F-N^2c_r}\right|\le N/2,\\
\overline{\|C_j\|^2}\le J_N:=2C_4+225/N^2,
\qquad \overline{c_r^2}\le64C_R+5/N^2,\\
\overline{\langle K\rangle}=\langle K\rangle_\rho,\qquad
\mathfrak D_0:=\sum_\xi p_\xi D(\sigma_\xi\Vert\rho)
=\beta W-\delta S\le\beta W+H_L.
\end{gathered}
\tag{2}
\]
Here \(\langle R^2\rangle_\rho\le C_RN\), \(\langle R^4\rangle_\rho\le C_4N^2\), and \(\delta S=\sum p_\xi S(\sigma_\xi)-S(\rho)\). The Gram and Yukawa pointer estimates are marginal statements, whereas the branches and their corner charges are new. The preservation in (2) holds because the instrument fixes every integrable scalar multiplication observable and every integrable spectral function of \(F\). The potential label has its established finite first moment; no second potential-label moment will enter this note.

For \(\mathsf LC=(\operatorname{tr}C)I-C\), put
\[
\begin{gathered}
C_j(\lambda)=\left(I-\frac{\lambda c_G}{2gN}\mathsf L\right)C_j,
\quad c_r(\lambda)=c_r-\frac{\lambda c_F}{2\kappa_F},
\quad v_s(\lambda)=v_s-\frac{\lambda c_Vw_N^2}{2\kappa_V},\\
U_\xi(\lambda)=gN^2\|Q-C_j(\lambda)\|^2
+\frac{\kappa_F}{N^2}(F-N^2c_r(\lambda))^2
+\frac{\kappa_V}{w_N^2}(V_N-v_s(\lambda))^2,\\
H_{\xi,\mathrm{ex}}^\diamond(\lambda)
=H+U_\xi(0)+V^\diamond+\lambda K,
\qquad \diamond\in\{\mathrm{pin},\mathrm{sep}\}.
\end{gathered}
\tag{3}
\]
Here \(V^{\mathrm{pin}}=0\), while \(V^{\mathrm{sep}}\) is only the positive Gram–Yukawa separation excess. In particular the potential pin remains global. Choose \(b'>b\ge0\) and use the explicit tail

\[
N\ge\left\lceil\max\left\{k+2,\left(\frac{144b'k}{5\kappa_0}\right)^2\right\}\right\rceil .
\tag{4}
\]
Since \(c_G\le9k/5\), the norm of the linear-map perturbation \(\lambda c_G\mathsf L/(2gN)\) is at most \(1/4\) for \(|\lambda|\le b'\). The selected source theorem applies on this tail.

Write \(\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)\) for the exact normalized physical Gibbs block and \(r_\xi^\diamond(\lambda)\) for the genuine positive tangent-pin label law. The source theorem proves, with finite quantities before subtraction,
\[
\begin{gathered}
D(p\Vert r^\diamond(\lambda))+A^\diamond(\lambda)
\le C_{N,k}^\diamond(\lambda)=O_k(\sqrt N),\qquad
A^\diamond(\lambda)=\sum_\xi p_\xi
D(\sigma_\xi\Vert\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)),\\
\Theta^\diamond(\lambda_1)-\Theta^\diamond(\lambda_0)
=-\beta(\lambda_1-\lambda_0)\langle K\rangle_\rho
+A^\diamond(\lambda_1)-A^\diamond(\lambda_0),\\
\Theta^\diamond(\lambda)=\sum_\xi p_\xi
\log\operatorname{Tr}_{\mathrm{phys}}e^{-\beta H_{\xi,\mathrm{ex}}^\diamond(\lambda)}.
\end{gathered}
\tag{5}
\]
The full source scalar is included in \(\Theta^\diamond\). Only the positive tangent-pin heat sum defines \(r^\diamond\), including for negative sources. Fix a selected \(\lambda_*\in[-b,b]\) and a family \(\diamond\). All true-reference modular objects below refer to this one exact family and this source value.

## Fresh actual finiteness

Let \(\mu_\xi=U_x\sigma_\xi U_x^*\) be the natural corner dilation. The complete Haar identity and the preserved defect give
\[
\begin{gathered}
E_A[\sigma_\xi]=\alpha\bigl(E[\sigma_\xi]+\langle K\rangle_{\sigma_\xi}\bigr),\qquad
\overline E_A=\alpha\bigl(E[\rho]+W+\langle K\rangle_\rho\bigr)=O_k(d_n),\\
H_{n,m}\ge T_n+V_n+M_n/2-C_n,\qquad C_n=32d_n/m^2,\\
E_{\xi\lambda}:=\operatorname{Tr}H_{n,m,\lambda}\sigma_{\xi\lambda}\ge-C_n,\qquad
\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}(E_{\xi\lambda}+C_n)
=\overline E_A+C_n<\infty,\\
\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}|\log Z_\lambda|
\le[\log Z_{n,m}^{\mathrm{ambient}}]_+
+\beta(\overline E_A+C_n)<\infty.
\end{gathered}
\tag{6}
\]
The charge probabilities \(s_{\xi\lambda}\) are those of the new \(\mu_\xi\). Finite corner forms precede use of the identity: the original moment bounds and finite output kinetic energy imply finite corner kinetic and mass forms, \(V_n\le nR^4/(2x^2)\), and \( |F_n|\le M_n/2+C_n\). For fixed \(k\), \(\langle|K|\rangle_\rho=O_k(N)\) follows from \(\langle R^4\rangle=O(N^2)\), \(\langle V_N\rangle=O(N^2)\), and \(\langle|F_N|\rangle=O(N^2)\); this proves the order in (6). The charged heat upper bound follows from the ambient heat trace. For its negative part, the actual multiplicity trial gives \(-\log Z_\lambda\le\beta E_{\xi\lambda}-S(\sigma_{\xi\lambda})\le\beta E_{\xi\lambda}\). These are new actual trials, not old charge probabilities.

For completeness, the fresh ensemble interface supplies constants \(q_*,\Lambda\) such that, for every real color cut of dimension \(l\), its actual oscillator occupation and entropy means are at most \(q_*l\) and \(\Lambda l\), respectively. Its support argument and signed Cartan cancellation give
\[
\begin{gathered}
\overline H_{\mathrm{ch}}\le(34k+1)\log(N+1)+2q_*k,\\
\overline e_{N,n}\le\eta_{N,k}:=
\frac{(34k+1)\log(N+1)+2q_*k}{d_n}
+\frac{\Lambda k}{n(N+1)}+\frac{\Lambda k}{d},\\
\eta_{N,k}=O_k(\log N/N^2).
\end{gathered}
\tag{7}
\]
Its proof uses full physical color isotropy, deleted-boundary representation support, and compatible even CAR entropy inequalities for the new branches. Scalar gauge invariance of the potential channel is not a claim that it commutes with the corner-charge projectors. The dilation factors across each relevant cut, so it preserves these entropies.

In the corner and boundary decompositions, let \(\sigma_{\xi\lambda}\) and \(\tau_{\xi\lambda}\) be the actual multiplicity states, \(d_\lambda\) the carrier dimension, and \(L_\xi=\sum_\lambda s_{\xi\lambda}\log d_\lambda\). Then
\[
\begin{gathered}
S_{A,\xi}=H(s_{\xi\cdot})+L_\xi
+\sum_\lambda s_{\xi\lambda}S(\sigma_{\xi\lambda}),\qquad
S_{B,\xi}=H(s_{\xi\cdot})+L_\xi
+\sum_\lambda s_{\xi\lambda}S(\tau_{\xi\lambda}),\\
\mathcal T_\xi=\bigoplus_\lambda s_{\xi\lambda}
|\Omega_\lambda\rangle\langle\Omega_\lambda|
\otimes\Gamma_\lambda\otimes\tau_{\xi\lambda},\\
R_{\mathrm{sec},\xi}=\sum_\lambda s_{\xi\lambda}
D(\sigma_{\xi\lambda}\Vert\Gamma_\lambda),\qquad
R_{\mathrm{joint},\xi}=D(\mu_\xi\Vert\mathcal T_\xi)\\
\hphantom{R_{\mathrm{joint},\xi}}
=\beta E_A[\sigma_\xi]+S_{B,\xi}-S_{N,\xi}-L_\xi
+\sum_\lambda s_{\xi\lambda}\log Z_\lambda.
\end{gathered}
\tag{8}
\]
Every entropy component is nonnegative and has finite actual mean by (7) and the cut bounds. The faithful corner Gibbs factors and actual boundary supports give the required support inclusion, including charge coherence. Equations (6)–(8) establish finite actual cross entropies and relative entropies. The actual conditional boundary state is retained in \(\mathcal T_\xi\).

## Canonical pin and mean

Let \(\overline\Lambda=\sum p_\xi\|\mathsf LC_j\|^2\le64J_N=:\Lambda_N\). The Gram and Yukawa parts of \(U_\xi(\lambda)\), denoted \(U_{G,\xi}(\lambda)\) and \(U_{F,\xi}(\lambda)\), satisfy
\[
\begin{aligned}
\overline U_G(\lambda)&\le A_G(N):=
\frac{225}{2}g+b|c_G|\sqrt{225\Lambda_N/2}
+\frac{b^2c_G^2\Lambda_N}{4g},\\
\overline U_F(\lambda)&\le A_F(N):=
\frac52\kappa_F+\frac{bN|c_F|}{2}
+\frac{b^2N^2c_F^2}{4\kappa_F}.
\end{aligned}
\tag{9}
\]
The Gram cross term is bounded by Cauchy–Schwarz over the actual joint law and branches; this uses only the Gram pointer square and \(\overline\Lambda\). The Yukawa cross term uses the unchanged marginal mean-bias estimate in (2). Since \(N|c_F|=k/(1+\sqrt x)\le k\), these are \(O_k(\sqrt N)\) and \(O_k(1)\), respectively. At \(\lambda=0\), the sharper values \(225g/2\) and \(5\kappa_F/2\) apply.

In the undilated variables define
\[
\begin{gathered}
U^I_{A,G,\xi}(\lambda)=\frac{gN^2}{\alpha}
\|Q_A-\alpha C_j(\lambda)\|^2,
\qquad
U^I_{A,F,\xi}(\lambda)=\frac{\kappa_F}{N^2a}
(F_A-aN^2c_r(\lambda))^2,\\
B_G=\left\langle\frac{gN^2}{\alpha(1-\alpha)}
\|Q_A-\alpha Q\|^2\right\rangle_{\bar\rho}
\le32g\frac{n-n^{-1}}{1+x}C_4,\\
B_F=\left\langle\frac{\kappa_F}{N^2a(1-a)}(F_A-aF)^2\right\rangle_{\bar\rho}
\le C_Y\kappa_F C_R,
\qquad C_Y=16\cdot213888/9.
\end{gathered}
\tag{10}
\]
The [uniform Yukawa corner variance](../work/uniform-yukawa-corner-variance.md) applies to each full physical branch and depends on the averaged radius mean, which is unchanged. It does not require preservation of its variance under the instrument. The Gram estimate similarly uses the preserved fourth-radius moment. All squares are formed before physical restriction.

The twirls of the corner observables are \(\mathbb E_U Q_A^U=\alpha Q\) and \(\mathbb E_U F_A^U=aF\). Each actual branch is fully physical. Consequently the centered Gram cross term and the centered Yukawa anticommutator have zero expectation at every label, even with its shifted centers. Therefore
\[
\begin{gathered}
\overline U^I_{A,G}(\lambda)=\alpha\overline U_G(\lambda)+(1-\alpha)B_G,
\qquad
\overline U^I_{A,F}(\lambda)=a\overline U_F(\lambda)+(1-a)B_F,\\
\overline U^I_A(\lambda)\le
\alpha A_G(N)+32gk\alpha C_4/x
+aA_F(N)+(1-a)C_Y\kappa_F C_R=:B^I_{N,k},\\
\overline U^I_A(0)\le
g(225/2+32kC_4)+\tfrac52a\kappa_F+(1-a)C_Y\kappa_F C_R=O_k(1),\\
B^I_{N,k}=O_k(\sqrt N).
\end{gathered}
\tag{11}
\]
Here \((1-\alpha)(n-n^{-1})/(1+x)=k\alpha/x\) and \(\alpha/x<1\). No corner-charge preservation or product law is used. In particular the global potential pin is absent from \(U^I_A\).

Under the natural dilation, \(Q_n=x^{-2}Q_A\) and \(F_n=x^{-1/2}F_A\). The inherited canonical corner pin is exactly
\[
U^I_\xi(\lambda)=
\frac g\chi n^2\|Q_n-\chi C_j(\lambda)\|^2
+\frac{\kappa_F}\chi n^2
\left(\frac{F_n}{n^2}-\chi\sqrt x\,c_r(\lambda)\right)^2.
\tag{12}
\]
At every finite rank its Hamiltonian form domain is \(\mathcal Q(H_{n,m})\cap\mathcal Q(R_n^4)\), sector by sector. The positive Gram pin controls \(R_n^4\) up to a center constant; the ambient estimate \(F_n^2\le(128d_n/m^2)(H_{n,m}+C_n)\) adds no new domain condition. Closed positive form sums and compact embedding give finite faithful Gibbs factors \(\Gamma^I_{\lambda,\xi}(\lambda_*)\), charged heat traces \(Z^I_{\lambda,\xi}(\lambda_*)\), and singlet traces \(0<Z^I_{s,\xi}(\lambda_*)\le Z_n^s\). The charge index and source argument in this notation are distinct. No positive lower bound on \(g\) uniform in rank is required.

Let \(E^I_{\xi\lambda}\) be the actual charged expectation of \(H_{n,m,\lambda}+U^I_\xi(\lambda_*)\). Its mean is \(\overline E_A+\overline U^I_A(\lambda_*)\), and \(E^I_{\xi\lambda}\ge-C_n\). Fresh sector trials and a singlet Gaussian trial give
\[
\begin{gathered}
\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}|\log Z^I_{\lambda,\xi}(\lambda_*)|
\le[\log Z_{n,m}^{\mathrm{ambient}}]_+
+\beta(\overline E_A+\overline U^I_A(\lambda_*)+C_n)<\infty,\\
-\log Z^I_{s,\xi}(\lambda_*)
\le C n^2\bigl(1+\|C_j(\lambda_*)\|^2+c_r(\lambda_*)^2\bigr),\qquad
\sum_\xi p_\xi|\log Z^I_{s,\xi}(\lambda_*)|<\infty.
\end{gathered}
\tag{13}
\]
For the second line, use a fixed-frequency gauge-invariant bosonic Gaussian and the invariant full fermion vacuum. Its kinetic-plus-mass expectation is \(9d_n(\omega+m^2/\omega)/4\), its quartic expectation is \(9d_n/\omega^2\), and its Yukawa mean vanishes. Its Gram square and normalized Yukawa square are bounded independently of rank; the latter also follows from \(F_n^2\le32nd_nR_n^2\). Both coefficients in (12) are uniformly bounded above. The center map has norm at most \(5/4\) on (4), and \(c_r(\lambda_*)-c_r=O_k(N^{-1})\). Thus (2) supplies the required center second moments. This argument never uses \(v_s^2\). These canonical traces are averaged with the actual \(p_\xi\) and do not define a new label law. In particular no heat sum over the repeated potential label \(s\) is normalized.

## True boundary and canonical cancellation

Transport the selected true exact reference by the same dilation:

\[
\begin{gathered}
\nu_\xi=U_x\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda_*)U_x^*,\qquad
\mathfrak d=\sum_\xi p_\xi D(\mu_\xi\Vert\nu_\xi)=A^\diamond(\lambda_*),\\
\mathfrak d_A=\sum p_\xi D(\mu_{A,\xi}\Vert\nu_{A,\xi}),\quad
\mathfrak d_B=\sum p_\xi D(\mu_{B,\xi}\Vert\nu_{B,\xi}),\quad
\mathfrak q=\sum p_\xi D(s_{\xi\cdot}\Vert q_{\xi\cdot}),\\
\mathfrak a=\mathfrak d_A-\mathfrak q\ge0,\quad
\mathfrak b=\mathfrak d_B-\mathfrak q\ge0,\quad
\mathfrak c=\mathfrak d-\mathfrak d_B\ge0.
\end{gathered}
\tag{14}
\]
Here \(q_{\xi\lambda}\) is the selected reference's actual charge law, and its corner and boundary multiplicity densities are \(\zeta_{\xi\lambda}\) and \(\upsilon_{\xi\lambda}\). Data processing bounds \(\mathfrak d_A,\mathfrak d_B,\mathfrak q\) by the finite \(\mathfrak d\). Finite actual cut entropies then give finite cross entropies against \(\nu_\xi,\nu_{A,\xi},\nu_{B,\xi}\). Their charge, carrier, and multiplicity pieces are nonnegative and separately summable by Tonelli. In particular the complete true boundary cross entropy is finite without an estimate of its difference from an old ensemble.

Suppress the source argument \(\lambda_*\) in the canonical notation. Form \(\mathcal T^I_\xi\) by replacing only \(\Gamma_\lambda\) in (8) with \(\Gamma^I_{\lambda,\xi}\). Define \(R^I_{\mathrm{sec},\xi}\) and \(R^I_{\mathrm{joint},\xi}\) accordingly. The actual \(s_{\xi\lambda}\), carrier pairs, and \(\tau_{\xi\lambda}\) are unchanged. For fixed \(0\le\theta\le1\), set
\[
\begin{aligned}
\mathfrak M^I_{\mathrm{sec}}
&=\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}
\operatorname{Tr}\sigma_{\xi\lambda}
(\log\zeta_{\xi\lambda}-\log\Gamma^I_{\lambda,\xi}),\\
\mathfrak M^I_{\mathrm{joint}}
&=\beta(\overline E_A+\overline U^I_A)
+\sum_\xi p_\xi\biggl[
\operatorname{Tr}\mu_\xi\log\nu_\xi
-\operatorname{Tr}\mu_{B,\xi}\log\nu_{B,\xi}
-L_\xi+\sum_\lambda s_{\xi\lambda}\log Z^I_{\lambda,\xi}\biggr],\\
\mathfrak M^I_\theta&=(1-\theta)\mathfrak M^I_{\mathrm{sec}}+\theta\mathfrak M^I_{\mathrm{joint}},\qquad
\overline R^I_\theta=(1-\theta)\overline R^I_{\mathrm{sec}}+\theta\overline R^I_{\mathrm{joint}},\\
\overline R^I_\theta&=\mathfrak M^I_\theta+\mathfrak E_\theta,
\qquad \mathfrak E_\theta=(1-\theta)\mathfrak a+\theta\mathfrak c\ge0,\\
\mathfrak E_\theta
&\le\mathfrak d-\mathfrak q-\theta\mathfrak b
\le C_{N,k}^\diamond(\lambda_*)-D(p\Vert r^\diamond(\lambda_*))
-\mathfrak q-\theta\mathfrak b.
\end{aligned}
\tag{15}
\]
Equations (6), (8), (13), and (14) make all modular expressions differences of separately finite scalar quantities. No unrelated sum of unbounded logarithms is asserted to be an operator. The complete true boundary logarithm stays in \(\mathfrak M^I_{\mathrm{joint}}\). The potential pin and all full-rank interactions remain in \(\nu_\xi\).

Let the corresponding unpinned-corner modular objects be \(\mathfrak M_\bullet\). Direct subtraction of these finite identities gives, for both \(\bullet=\mathrm{sec},\mathrm{joint}\),
\[
\begin{gathered}
R^I_{\bullet,\xi}-R_{\bullet,\xi}
=\beta\langle U^I_\xi\rangle_{\mu_{A,\xi}}
+\sum_\lambda s_{\xi\lambda}\log\frac{Z^I_{\lambda,\xi}}{Z_\lambda},\\
\mathfrak M^I_\bullet-\mathfrak M_\bullet
=\beta\overline U^I_A
+\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}\log\frac{Z^I_{\lambda,\xi}}{Z_\lambda},
\qquad \mathfrak E^I_\theta=\mathfrak E_\theta.
\end{gathered}
\tag{16}
\]
This changes the canonical corner reference only. It spends no second full-reference record budget and does not assert that \(\nu_{A,\xi}\) is canonical or close to a canonical state.

Define the charged terms and the canonical singlet correction by
\[
\begin{gathered}
\mathsf A_\xi=\sum_\lambda s_{\xi\lambda}
(\log Z_\lambda-\log d_\lambda-\log Z_n^s),\\
\mathsf A^I_\xi=\sum_\lambda s_{\xi\lambda}
(\log Z^I_{\lambda,\xi}-\log d_\lambda-\log Z^I_{s,\xi}),\qquad
\ell_s^I=\sum_\xi p_\xi\log\frac{Z^I_{s,\xi}}{Z_n^s}\le0,\\
\overline{\mathsf A}-\mathfrak M_\theta
=\overline{\mathsf A}^I-\mathfrak M^I_\theta
+\beta\overline U^I_A+\ell_s^I.
\end{gathered}
\tag{17}
\]
The charged heat ratios cancel exactly. The sign of \(\ell_s^I\) follows from positive-pin heat monotonicity; an equally small absolute bound for it is not asserted. All carrier and entropy terms can be carried through (17) unchanged.

## Complete retained inequality

Write \(\Pi_r=\log Z^s_{r,m}/(r^2-1)\). The arbitrary-state rank algebra applies to each new physical branch, because (6)–(8) provide its required finite quantities. With \(\mathcal J_\xi=S_{A,\xi}-S_{D_A,\xi}-\gamma S_{N,\xi}+\gamma S_{D,\xi}\), it reads
\[
\begin{gathered}
\mathcal K[\sigma_\xi]
=\frac{\mathsf A_\xi+2L_\xi-R_{\mathrm{sec},\xi}}{d_n}
+\frac{\beta\langle K\rangle_{\sigma_\xi}}d
-\frac{\mathcal J_\xi}{\gamma d},\\
\mathcal K[\sigma_\xi]+e_{N,n}[\sigma_\xi]
=\Pi_N-\Pi_n-\frac{D(\sigma_\xi\Vert\rho)}d,\qquad
\Pi_N-\Pi_n=\overline{\mathcal K}+\overline e_{N,n}+\frac{\mathfrak D_0}d.
\end{gathered}
\tag{18}
\]
Here \(e_{N,n}\) is the same signed Cartan expression as in the fresh ensemble interface; its actual mean is bounded in (7).

Choose a valid overlap coefficient \(0\le\phi\le\gamma\) and put \(\theta=\alpha\phi/\gamma\). For example, for \(\max\{1,n-k\}\le l\le n-1\), use \(c=l(n-l)/[(k+l)(k+l-1)]\) and \(\phi=c/(1+c)\). Let \(h_\xi=S((\sigma_\xi)_{D_A})\) and \(J_{C,\xi}=I(E_A:D_B\mid D_A)_{\sigma_\xi}\), where \(E_A\) here denotes the off-diagonal corner color space. The overlap theorem applies before dilation to each full physical branch and gives
\[
\mathcal K[\sigma_\xi]\le
\frac{\mathsf A_\xi+2(1-\theta)L_\xi-R_{\theta,\xi}
-\theta H(s_{\xi\cdot})+2\theta h_\xi}{d_n}
+\frac{\beta\langle K\rangle_{\sigma_\xi}}d
-\frac{1-\phi}{\gamma d}J_{C,\xi}.
\tag{19}
\]
The required compatible even cut entropies, including the conditional mutual information, have finite actual means. Substituting (15)–(19), preserving the defect mean in (2), and then using only the upper allowances (2), (7), and \(\ell_s^I\le0\), proves
\[
\boxed{\begin{aligned}
\Pi_N-\Pi_n\le{}&
\frac{\overline{\mathsf A}^I+2(1-\theta)\overline L
-\mathfrak M^I_\theta-\mathfrak E_\theta
-\theta\overline H_{\mathrm{ch}}+2\theta\overline h}{d_n}
+\frac{\beta\langle K\rangle_\rho}d
-\frac{1-\phi}{\gamma d}\overline J_C\\
&+\frac{\beta\overline U^I_A+\ell_s^I}{d_n}
+\overline e_{N,n}+\frac{\mathfrak D_0}d\\
\le{}&
\frac{\overline{\mathsf A}^I+2(1-\theta)\overline L
-\mathfrak M^I_\theta-\mathfrak E_\theta
-\theta\overline H_{\mathrm{ch}}+2\theta\overline h}{d_n}
+\frac{\beta\langle K\rangle_\rho}d
-\frac{1-\phi}{\gamma d}\overline J_C
+\varepsilon^I_{N,k},\\
\varepsilon^I_{N,k}:={}&\eta_{N,k}
+\frac{\beta W+H_L}{d}
+\frac{\beta\overline U^I_A(\lambda_*)}{d_n}.
\end{aligned}}
\tag{20}
\]
All quantities in the leading fraction use the actual triple ensemble. The full potential pin occurs inside the selected true reference in \(\mathfrak M^I_\theta\), not inside \(Z^I_{s,\xi}\) or \(\Gamma^I_{\lambda,\xi}\).

For fixed \(k\), the explicit estimates imply
\[
\begin{gathered}
\varepsilon^I_{N,k}=O_k(N^{-3/2}+\log N/N^2),\qquad
\frac{\beta\overline U^I_A(0)}{d_n}=O_k(N^{-2}),\\
0\le\frac{\mathfrak E_\theta}{d_n}
\le\frac{C_{N,k}^\diamond(\lambda_*)}{d_n}=O_k(N^{-3/2}).
\end{gathered}
\tag{21}
\]
These allowances are summable on (4); the finite excluded prefix is irrelevant to that statement. The negative \(\mathfrak E_\theta\) in (20) is favorable and may be retained. Dropping it costs at most the final bound in (21), but (20) does not require adding another positive copy of the source record budget.

The exact source identity (5) can also replace the complete physical defect. For any fixed nonzero \(\Delta\lambda=\lambda_1-\lambda_0\) with endpoints in the source band,
\[
\begin{gathered}
\frac{\beta\langle K\rangle_\rho}d
=-\frac{\Theta^\diamond(\lambda_1)-\Theta^\diamond(\lambda_0)}{\Delta\lambda\,d}
+\frac{A^\diamond(\lambda_1)-A^\diamond(\lambda_0)}{\Delta\lambda\,d},\\
\left|\frac{A^\diamond(\lambda_1)-A^\diamond(\lambda_0)}{\Delta\lambda\,d}\right|
\le\frac{\max_{i=0,1}C_{N,k}^\diamond(\lambda_i)}{|\Delta\lambda|d}
=O_{k,\Delta\lambda}(N^{-3/2}).
\end{gathered}
\tag{22}
\]
Inserting the first line into the first inequality of (20) is an exact substitution. Inserting it into the second inequality and bounding the signed remainder by the second line gives a retained upper comparison with the pressure increment \(-\Delta\Theta^\diamond/(\Delta\lambda d)\) and one additional summable endpoint remainder. If \(b\ge1\), one may take \(\lambda_0=0,\lambda_1=1\); the reverse direction is handled by reversing the segment. The pressure increment itself is not discarded, bounded by the record, or given a sign.

The remaining leading combination consists of the canonical charged heat and carrier contribution, the true corner and complete boundary modular expectations, the full interaction defect or its exact source-pressure increment, and the overlap conditional mutual information, together with the displayed signed entropy terms. The canonical pins do not factorize the original Hamiltonian, eliminate mixed Yukawa terms, or separate the global potential pin. Neither the finite-source divergence nor (22) bounds that complete leading combination. Thus this interface supplies summable auxiliary allowances, while pressure or energy convergence, mass removal, and the low-temperature coefficient remain outside its conclusion.

## Check status

All twenty-two equations and the complete proof prose pass the author's full reread and the independent full reads of the synthesis author, ensemble author, source author, and a separate modular reviewer. The complete twenty-seven-equation source calculation and twenty-eight-equation ensemble interface were also independently read, including the final ensemble formatting and source-hypothesis discharge. Equations (19)–(20) of the source calculation supply (5), and the fresh ensemble calculation supplies (7). All mathematical delimiters, environments, equation tags, and links were checked. No earlier source, status, journal, or commit is changed.
