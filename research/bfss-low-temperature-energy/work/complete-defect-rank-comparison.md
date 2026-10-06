# Complete defect rank comparison

The complete original multiplication defect admits an \(O_k(\sqrt N)\) recorded comparison and an \(O_k(\sqrt N)\) finite source divergence in both directions. These estimates hold with the new actual Gram–Yukawa–potential ensemble and a selected exact-defect physical reference. Its charge, entropy, charged-heat, true-boundary, and canonical corner interfaces can all be established for that new ensemble. The resulting upper rank comparison has summable auxiliary allowances, while retaining its full leading charged, carrier, modular, interaction, and overlap expression.

The [task](../msg/full-defect-source-task18.md), [entry](../ENTRY.md), and [problem](../input/problem.md) govern this synthesis. Lacia read both frozen canonical inputs in full: the [quartic potential instrument](quartic-potential-instrument.md), with twenty-six equations, and the [label-dependent Gram source](label-dependent-gram-source.md), with thirty-three. The complete new [source calculation](../msg/full-defect-source18.md), [actual ensemble interface](../msg/full-defect-ensemble18.md), and [canonical comparison](../msg/full-defect-canonical18.md) have also been read in full. They provide the detailed independent calculations assembled below. Three independent full reads of all twenty-four equations and every proof paragraph pass, as does the root's full read.

## Parameter and actual ensemble

Fix \(m>0\), \(\beta\in I=[\beta_-,\beta_+]\Subset(0,\infty)\), positive \(\kappa_0,\kappa_F,\kappa_V\), a deletion \(k\ge1\), and \(b'>b\ge0\). Write \(H=H_{N,m}\), \(\rho=e^{-\beta H}/Z\), \(R^2=\sum_I\operatorname{Tr}X_I^2\), and

\[
\begin{gathered}
n=N-k,\quad d=N^2-1,\quad d_n=n^2-1,\quad x=n/N,\quad
\alpha=d_n/d,\quad a=\alpha x,\quad \chi=\alpha/x^2,\quad
\gamma=\frac{n(n-1)}{N(N-1)},\\
Q_{IJ}=N^{-1}\operatorname{Tr}(X_IX_J),\quad Y=F/N^2,\quad
w(C)=\tfrac12[(\operatorname{tr}C)^2-\operatorname{tr}(C^2)],\quad
\mathsf LC=(\operatorname{tr}C)I-C,\\
g=\kappa_0N^{-1/2},\quad w_N=N^{5/4},\quad
c_G=\frac{kN^2}{N^2-4},\quad
c_V=-\frac{k}{N}\left(1+\frac2{N^2-4}\right),\quad
c_F=-(1-\sqrt x),\\
K=(1-x)(W_N-V)-(1-\sqrt x)F
=c_GNw(Q)+c_VV+c_FF,\\
N\ge N_0:=\left\lceil\max\left\{k+2,
\left(\frac{144b'k}{5\kappa_0}\right)^2\right\}\right\rceil .
\end{gathered}
\tag{1}
\]

Here \(V\) is the complete positive commutator potential, \(F\) is the original signed Yukawa term, and \(W_N=N^4w(Q)/(N^2-4)-2V/(N^2-4)\) is the bracket quartic. Thus \(W_N\) differs from the measurement work denoted \(W\) below. The coefficients satisfy \(c_G\le9k/5\), \(N|c_V|\le7k/5\), and \(N|c_F|\le k\). Also \(\|\mathsf L\|=8\), \(|w(C)|\le4\|C\|^2\), and \(\chi\in[3/4,1]\). Unless a larger band is explicitly specified, all source estimates below are for \(|\lambda|\le b\); the larger band supplies endpoint derivatives.

Use exactly the complete physical instrument of the potential theorem: Gram resolution \(N^{-1}\), raw Yukawa width \(N\), and raw potential width \(w_N\). Its labels are \(\xi=(j,r,s)\), its actual branches are \(p_\xi,\sigma_\xi\), and \(\bar\rho=\sum p_\xi\sigma_\xi\). Write \(C_j=j/N\), \(c_r=r/N\), \(v_s=sw_N\). All bars below use this new joint law. Its moment and entropy inputs are

\[
\begin{gathered}
\langle R^2\rangle_\rho\le C_RN,\quad
\langle R^4\rangle_\rho\le C_4N^2,\quad
\langle T\rangle_\rho,\langle V\rangle_\rho\le C_TN^2,\\
\overline{N^2\|Q-C_j\|^2}\le225/2,\quad
\overline{N^2(Y-c_r)^2}\le5/2,\quad
\overline{(V-v_s)^2/w_N^2}\le5/2,\\
\left|\overline{F-N^2c_r}\right|\le N/2,\quad
\left|\overline{V-v_s}\right|\le w_N/2,\\
\mathbb E_p\|C_j\|^2\le J_N:=2C_4+225/N^2,\quad
\mathbb E_pc_r^2\le64C_R+5/N^2,\quad
\mathbb E_p|v_s|\le C_TN^2+\left(\sqrt{2/\pi}+\tfrac12\right)w_N,\\
0\le W:=\operatorname{Tr}H(\bar\rho-\rho)\le w_0+w_1\sqrt N,\quad
w_0=30+5C_R/2,\quad w_1=\sqrt{540C_TC_R}+C_\nabla/8,\\
H_L:=H(p)\le\tfrac{187}{4}\log N+C_L,\quad
\delta S:=\sum p_\xi S(\sigma_\xi)-S(\rho),\quad
\mathfrak D_0:=\sum p_\xi D(\sigma_\xi\Vert\rho)
=\beta W-\delta S\le\beta W+H_L.
\end{gathered}
\tag{2}
\]

These are established actual-law statements, not assumptions on hypothetical conditioned states. In particular \(-H_L\le\delta S\le\beta W\). Every occupied branch is even, physical, and has finite separate kinetic, potential, mass, absolute Yukawa, and fourth-radius moments. At a fixed label it also has finite \(V^2\), because its centered potential-square moment is finite; its averaged uncentered \(V^2\) is not assumed finite. The forgotten channel preserves every integrable scalar multiplication observable and every integrable spectral function of \(F\). It therefore preserves \(\langle K\rangle\). Its global invariance does not establish preservation of corner-only charge projectors.

## Tangent source and complete record

For \(|\lambda|\le b'\), define

\[
\begin{gathered}
G_\xi=c_GN[\langle\mathsf LC_j,Q\rangle-w(C_j)]+c_FF+c_VV,\\
C_j(\lambda)=T_\lambda C_j,\quad
T_\lambda=I-\frac{\lambda c_G}{2gN}\mathsf L,\quad
c_r(\lambda)=c_r-\frac{\lambda c_F}{2\kappa_F},\quad
v_s(\lambda)=v_s-\frac{\lambda c_Vw_N^2}{2\kappa_V},\\
U_\xi(\lambda)=
gN^2\|Q-C_j(\lambda)\|^2+
\kappa_FN^2(Y-c_r(\lambda))^2+
\frac{\kappa_V}{w_N^2}(V-v_s(\lambda))^2,\\
\Lambda_j=\|\mathsf LC_j\|^2,\quad
\overline\Lambda=\mathbb E_p\Lambda_j\le\Lambda_N:=64J_N,\\
A_\xi=\frac{c_G^2\Lambda_j}{g}+
\frac{N^2c_F^2}{\kappa_F}+\frac{w_N^2c_V^2}{\kappa_V},\quad
\overline A=\mathbb E_pA_\xi\le\widehat A_N:=
\frac{c_G^2\Lambda_N}{g}+
\frac{N^2c_F^2}{\kappa_F}+\frac{w_N^2c_V^2}{\kappa_V}
=O_k(\sqrt N).
\end{gathered}
\tag{3}
\]

Let \(\diamond\in\{\mathrm{pin},\mathrm{sep}\}\), with \(V^{\mathrm{pin}}=0\), and retain only the positive Gram–Yukawa separation excess in the second family:

\[
\begin{gathered}
V^{\mathrm{sep}}=
\frac{gN^2}{\alpha(1-\alpha)}\|Q_A-\alpha Q\|^2+
\frac{\kappa_F}{N^2a(1-a)}(F_A-aF)^2,\qquad
P_\xi^\diamond(\lambda)=U_\xi(\lambda)+V^\diamond,\\
B^\diamond:=\langle V^\diamond\rangle_{\bar\rho},\quad
B^{\mathrm{pin}}=0,\quad
B^{\mathrm{sep}}\le16\kappa_0C_4\sqrt N+C_Y\kappa_FC_R,\quad
C_Y=16\cdot213888/9,\\
q_\xi^0=c_GNw(C_j)+c_FN^2c_r+c_Vv_s,\quad
s_\xi(\lambda)=\lambda q_\xi^0-\lambda^2A_\xi/4,\\
H_{\xi,\mathrm{tan}}^\diamond(\lambda)
=H+U_\xi(0)+V^\diamond+\lambda G_\xi
=H+P_\xi^\diamond(\lambda)+s_\xi(\lambda)I .
\end{gathered}
\tag{4}
\]

The ambient corner observables \(Q_A,F_A\) are undilated. All their squares are formed before physical form restriction. The Gram variance bound uses the preserved \(R^4\) mean; the [uniform Yukawa corner bound](uniform-yukawa-corner-variance.md) applies statewise to every new physical branch and uses the preserved \(R^2\) mean. It does not require preservation of the variance. The potential pin stays global in both families.

At finite rank the common dense closed form domain is \(\mathcal Q_{\mathrm{phys}}(H)\cap\mathcal Q(R^4)\cap\mathcal Q(V^2)\). Positive Gram strength controls \(R^4\) up to a fixed-label scalar. The potential pin has the domain of \(V^2\); Yukawa squares and the separation terms require no additional domain. The occupied actual branches are admissible form trials. The tail (1) ensures \(\|T_\lambda-I\|\le1/4\), hence the same discrete Gram lattice has lower singular value at least \(1/2\). There is no Jacobian from this discrete deformation. With centers fixed when the strength \(\eta\) varies, physical Golden–Thompson, the joint multiplication calculus, and positive ordering give

\[
\begin{gathered}
\widehat Z_{\xi,\eta}^\diamond(\lambda)
=\operatorname{Tr}_{\mathrm{phys}}
e^{-\beta[H+\eta P_\xi^\diamond(\lambda)]},\qquad
0<\sum_\xi\widehat Z_{\xi,\eta}^\diamond(\lambda)
\le e^{\ell_{\eta,N}}Z,\\
\ell_{\eta,N}=
45\log\left(1+\sqrt{\frac{4\pi}{\beta\eta\kappa_0}}N^{1/4}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta\eta\kappa_F}}\right)
+\log\left(1+\sqrt{\frac{\pi}{\beta\eta\kappa_V}}\right)
=O(\log N),\\
\overline U(\lambda)\le U_{b,N}:=
\frac{225g}{2}+\frac52(\kappa_F+\kappa_V)
+bc_G\sqrt{225\Lambda_N/2}
+\frac{bN|c_F|}{2}+\frac{bw_N|c_V|}{2}
+\frac{b^2\widehat A_N}{4}=O_k(\sqrt N).
\end{gathered}
\tag{5}
\]

The Gram cross term uses Cauchy–Schwarz over the actual labels and branch states. The two other cross terms use the signed bias bounds in (2). The potential label enters the full scalar linearly; no second raw-center moment is required.

Normalize \(\widehat Z_{\xi,1}^\diamond\) over all labels to obtain the genuine positive-pin law \(r_\xi^\diamond(\lambda)\), and let \(\Gamma_{\xi,\mathrm{tan}}^\diamond(\lambda)\) be the corresponding physical Gibbs block. Actual branch trials give integrable lower bounds on all heat logarithms, while positive ordering gives their upper bound \(\log Z\). Thus all terms in the following identity are finite before subtraction:

\[
\begin{gathered}
\mathfrak D_{\mathrm{tan}}^\diamond(\lambda)
:=D(p\Vert r^\diamond(\lambda))
+\sum p_\xi D(\sigma_\xi\Vert\Gamma_{\xi,\mathrm{tan}}^\diamond(\lambda))\\
=\log\frac{\sum_\xi\widehat Z_{\xi,1}^\diamond(\lambda)}Z
+\beta[W+\overline U(\lambda)+B^\diamond]-H_L-\delta S
\le C_{b,N}^\diamond:=\ell_{1,N}+\beta(W+U_{b,N}+B^\diamond),\\
\sum p_\xi\langle P_\xi^\diamond(\lambda)\rangle_{\Gamma_{\xi,\mathrm{tan}}^\diamond(\lambda)}
\le P_{b,N}^\diamond:=
\frac{2\ell_{1/2,N}}{\beta}+2W+2U_{b,N}+2B^\diamond
=O_k(\sqrt N).
\end{gathered}
\tag{6}
\]

The last line compares strengths one and one half in the selected family itself. The log-sum inequality, actual trial, and \(H_L+\delta S\ge0\) give the bound. The same argument for \(\eta\in[1/2,3/2]\) yields the uniform own-family moment
\(\widetilde P_{b,N}^\diamond=4\ell_{1/4,N}/\beta+4W+2U_{b,N}+2B^\diamond=O_k(\sqrt N)\).

For clarity the countable source step can be justified using first moments alone. Set \(q_\xi(\lambda)=q_\xi^0-\lambda A_\xi/2\), \(h_\xi(\lambda)=G_\xi-q_\xi(\lambda)I\), \(E_\xi=\langle H\rangle_\xi\), \(U_\xi^0=\langle U_\xi(0)\rangle_\xi\), and \(v_\xi^\diamond=\langle V^\diamond\rangle_\xi\). Weighted multiplication Cauchy–Schwarz and a smaller-temperature trial give

\[
\begin{gathered}
h_\xi(\lambda)^2\le A_\xi U_\xi(\lambda),\\
M_\xi^\diamond:=
\frac2\beta[\log Z(\beta/2)]_+
+2E_\xi+4U_\xi^0+2v_\xi^\diamond+(b')^2A_\xi,\qquad
\langle H+P_\xi^\diamond(\lambda)\rangle_{\Gamma_{\xi,\mathrm{tan}}^\diamond(\lambda)}
\le M_\xi^\diamond,\\
\langle|G_\xi|\rangle_{\Gamma_{\xi,\mathrm{tan}}^\diamond(\lambda)}
\le |q_\xi^0|+\frac{b'A_\xi}{2}+\sqrt{A_\xi M_\xi^\diamond},
\qquad
\mathbb E_p\sqrt{A_\xi M_\xi^\diamond}
\le\sqrt{\overline A\,\mathbb E_pM_\xi^\diamond}<\infty,\\
\Psi^\diamond(\lambda):=\sum p_\xi
[\log\widehat Z_{\xi,1}^\diamond(\lambda)-\beta s_\xi(\lambda)]
\in C^1([-b,b]),\qquad
(\Psi^\diamond)'(\lambda)
=-\beta\sum p_\xi\langle G_\xi\rangle_{\Gamma_{\xi,\mathrm{tan}}^\diamond(\lambda)}.
\end{gathered}
\tag{7}
\]

At a fixed label, common-domain form continuity, finite spectral clusters, and a smaller-temperature heat trace give trace-norm continuity; a fixed-label second insertion moment gives continuity of the insertion expectation. Gibbs variation then proves the first derivative. That fixed-label second-moment bound may contain \(v_s^2\) and is never averaged. The displayed first-moment dominator is the separate justification for the countable derivative. It uses the first moment of \(|q_\xi^0|\), the second Gram-center moment, and separate first moments of \(A_\xi,M_\xi^\diamond\).

For \(\lambda_t=\lambda_0+t\Delta\lambda\), the averaged centered insertion is at most \(\sqrt{\overline A P_{b,N}^\diamond}\), and its scalar-center drift is \(t\Delta\lambda\,\overline A/2\). Therefore the direct tangent-family Gibbs identity gives

\[
D\left(\bigoplus p_\xi\Gamma_{\xi,\mathrm{tan}}^\diamond(\lambda_0)
\middle\Vert\bigoplus p_\xi\Gamma_{\xi,\mathrm{tan}}^\diamond(\lambda_1)\right)
\le2\beta|\Delta\lambda|\sqrt{\overline A P_{b,N}^\diamond}
+\frac{\beta(\Delta\lambda)^2\overline A}{4}
=O_k(\sqrt N).
\tag{8}
\]

The same bound holds in reverse. The complete scalar in (4), including its potential part, is present in \(\Psi^\diamond\).

## Exact source and physical input

The exact-source Hamiltonian and its relative-pin remainder are

\[
\begin{gathered}
H_{\xi,\mathrm{ex}}^\diamond(\lambda)
=H+U_\xi(0)+V^\diamond+\lambda K
=H_{\xi,\mathrm{tan}}^\diamond(\lambda)+\mathcal R_\xi(\lambda),\\
\mathcal R_\xi(\lambda)=\lambda c_GNw(Q-C_j),\qquad
|\mathcal R_\xi(\lambda)|\le\varepsilon_\lambda U_{G,\xi}(0),\quad
\varepsilon_\lambda=\frac{4|\lambda|c_G}{gN}\le\tfrac14,\\
D_{G,\xi}(\lambda)=\frac{\lambda^2c_G^2\Lambda_j}{4g},\quad
r_\lambda=2\varepsilon_\lambda,\quad
d_\xi(\lambda)=2\varepsilon_\lambda D_{G,\xi}(\lambda),\\
H+(1-r_\lambda)P_\xi^\diamond(\lambda)+s_\xi(\lambda)-d_\xi(\lambda)
\le H_{\xi,\mathrm{ex}}^\diamond(\lambda)\\
\le H+(1+r_\lambda)P_\xi^\diamond(\lambda)+s_\xi(\lambda)+d_\xi(\lambda),\\
\overline d(\lambda)=\frac{2|\lambda|^3c_G^3\overline\Lambda}{g^2N}=O_k(1),
\qquad
\overline{\langle|\mathcal R_\xi(\lambda)|\rangle}
\le\rho_{\lambda,N}:=\frac{450|\lambda|c_G}{N}.
\end{gathered}
\tag{9}
\]

Here \(U_{G,\xi}\) is the Gram part of \(U_\xi\). The exact quadratic identity for \(w\) and \(U_{G,\xi}(0)\le2U_{G,\xi}(\lambda)+2D_{G,\xi}(\lambda)\) prove the sandwich. It gives a genuine lower-bounded physical form on the same domain and a faithful finite-heat Gibbs block \(\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)\).

Put \(f_{\xi,\mathrm{ex}}^\diamond=\log\operatorname{Tr}_{\mathrm{phys}}e^{-\beta H_{\xi,\mathrm{ex}}^\diamond}\), and \(f_{\xi,\mathrm{tan}}^\diamond=\log\widehat Z_{\xi,1}^\diamond-\beta s_\xi\). The sandwich and the positive-strength moment following (6) imply

\[
\begin{gathered}
\sum p_\xi|f_{\xi,\mathrm{ex}}^\diamond(\lambda)-f_{\xi,\mathrm{tan}}^\diamond(\lambda)|
\le E_{b,N}^\diamond(\lambda):=
2\beta\varepsilon_\lambda
\left[\widetilde P_{b,N}^\diamond+
\frac{\lambda^2c_G^2\overline\Lambda}{4g}\right]=O_k(1),\\
d_b:=\frac{2b^3c_G^3\Lambda_N}{g^2N},\qquad
\sum p_\xi\langle P_\xi^\diamond(\lambda)\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)}
\le P_{b,N}^{\diamond,\mathrm{ex}}:=
4\left[\frac{\ell_{1/4,N}}{\beta}+W+U_{b,N}+B^\diamond
+d_b+\frac{450bc_G}{N}\right]=O_k(\sqrt N).
\end{gathered}
\tag{10}
\]

The second line has its own exact-family proof: subtract \((1-r_\lambda)P_\xi^\diamond(\lambda)/2\) from the scalar-free exact Hamiltonian, use the lower sandwich, and compare its heat logarithm with the actual trial. Only after this labelwise comparison is the scalar shift averaged. This avoids any exponentially weighted sum of unbounded label shifts.

Retain the tangent positive-pin law \(r^\diamond(\lambda)\) and replace its normalized blocks by the exact ones. Equations (6), (9), and (10) give

\[
\begin{gathered}
\mathfrak D_{\mathrm{ex}}^\diamond(\lambda)
:=D(p\Vert r^\diamond(\lambda))
+A_{\mathrm{ex}}^\diamond(\lambda),\quad
A_{\mathrm{ex}}^\diamond(\lambda)
:=\sum p_\xi D(\sigma_\xi\Vert\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)),\\
\mathfrak D_{\mathrm{ex}}^\diamond(\lambda)
=\mathfrak D_{\mathrm{tan}}^\diamond(\lambda)
+\beta\sum p_\xi\langle\mathcal R_\xi(\lambda)\rangle_\xi
+\sum p_\xi(f_{\xi,\mathrm{ex}}^\diamond-f_{\xi,\mathrm{tan}}^\diamond)\\
\le C_{b,N}^{\diamond,\mathrm{ex}}(\lambda):=
C_{b,N}^\diamond+\beta\rho_{\lambda,N}+E_{b,N}^\diamond(\lambda)
=O_k(\sqrt N),\\
\Theta^\diamond(\lambda):=\sum p_\xi f_{\xi,\mathrm{ex}}^\diamond(\lambda),\\
\Theta^\diamond(\lambda_1)-\Theta^\diamond(\lambda_0)
=-\beta\Delta\lambda\langle K\rangle_\rho
+A_{\mathrm{ex}}^\diamond(\lambda_1)-A_{\mathrm{ex}}^\diamond(\lambda_0),\\
-C_{b,N}^{\diamond,\mathrm{ex}}(\lambda_0)
\le A_{\mathrm{ex}}^\diamond(\lambda_1)-A_{\mathrm{ex}}^\diamond(\lambda_0)
\le C_{b,N}^{\diamond,\mathrm{ex}}(\lambda_1).
\end{gathered}
\tag{11}
\]

The complete physical first-order defect is exact, because its three multiplication means are preserved. Its size can be \(O_k(N)\). The remainder is bounded by the larger endpoint budget. Neither the pressure increment nor the first-order term has been removed or signed. In particular no unrestricted exact-source heat sum defines a label law, including for negative sources.

The direct exact-family source step also closes. To specify its countable justification, distinguish the total displacement \(D_{\mathrm{all},\xi}^*=(b')^2A_\xi/4\) from the Gram displacement \(D_{G,\xi}^*=(b')^2c_G^2\Lambda_j/(4g)\). Put \(\varepsilon_*=4b'c_G/(gN)\) and \(d_\xi^*=2\varepsilon_*D_{G,\xi}^*\). The variational subtraction used in (10), now labelwise with \(P_\xi^\diamond/4\), gives the summable dominator

\[
\begin{gathered}
M_{\xi,\mathrm{ex}}^\diamond=
\frac4\beta[\log Z]_+
+4E_\xi+(8+4\varepsilon_*)U_\xi^0+4v_\xi^\diamond
+8D_{\mathrm{all},\xi}^*+4d_\xi^*,\\
\langle P_\xi^\diamond(\lambda)\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)}
\le M_{\xi,\mathrm{ex}}^\diamond,\qquad
\mathbb E_pM_{\xi,\mathrm{ex}}^\diamond<\infty,\\
\langle|K|\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)}
\le |q_\xi^0|+\frac{b'A_\xi}{2}
+\sqrt{A_\xi M_{\xi,\mathrm{ex}}^\diamond}
+\frac{8c_G}{gN}(M_{\xi,\mathrm{ex}}^\diamond+D_{G,\xi}^*),\\
\Theta^\diamond\in C^1([-b,b]),\qquad
(\Theta^\diamond)'(\lambda)
=-\beta\sum p_\xi\langle K\rangle_{\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda)}.
\end{gathered}
\tag{12}
\]

Per label, the Gram quartic has relative form bound at most \(8b'c_G/(gN)\le1/2\), and the potential and Yukawa insertions are infinitesimally form bounded by their own translated squares. Local coercivity and analytic common-domain forms, together with controlled smaller-temperature heat tails, prove the continuous fixed-label first derivative. The displayed first-moment bound, not an averaged second derivative, permits its countable sum. Function values have separate integrable bounds from the form sandwich and actual trials. The positive shifted Hamiltonian \(H_{\xi,\mathrm{ex}}^\diamond-s_\xi+d_\xi\ge H+P_\xi^\diamond/2\), temperature convexity, and the same trials also give finite averaged reference energies and entropies; source-endpoint square comparisons give finite cross energies before the finite Gibbs identities are subtracted.

In the exact family the mean insertion has the decomposition
\(\mathbb E_pq_\xi^0-\lambda\overline A/2+e_{\mathrm{ex}}(\lambda)+t_{\mathrm{ex}}(\lambda)\), where
\[
\begin{gathered}
|e_{\mathrm{ex}}(\lambda)|\le
\sqrt{\overline A P_{b,N}^{\diamond,\mathrm{ex}}},\qquad
|t_{\mathrm{ex}}(\lambda)|\le R_{b,N}^\diamond:=
\frac{8c_G}{gN}
\left(P_{b,N}^{\diamond,\mathrm{ex}}+
\frac{b^2c_G^2\Lambda_N}{4g}\right)=O_k(1),\\
D\left(\bigoplus p_\xi\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda_0)
\middle\Vert\bigoplus p_\xi\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda_1)\right)\\
=\Theta^\diamond(\lambda_1)-\Theta^\diamond(\lambda_0)
-\Delta\lambda(\Theta^\diamond)'(\lambda_0)\\
\le\frac{\beta(\Delta\lambda)^2\overline A}{4}
+2\beta|\Delta\lambda|\sqrt{\overline A P_{b,N}^{\diamond,\mathrm{ex}}}
+2\beta|\Delta\lambda|R_{b,N}^\diamond
=O_k(\sqrt N).
\end{gathered}
\tag{13}
\]

Here \(e_{\mathrm{ex}}\) is the centered tangent insertion and \(t_{\mathrm{ex}}\) is the expectation of \(c_GNw(Q-C_j)\). The latter bound does not divide by \(\lambda\), so zero source is included. Integrating (12) yields (13), with the positive quadratic scalar drift; reversing the segment gives the same bound. No relative-entropy triangle is used.

## Fresh charge and entropy

The new ensemble has a direct oscillator and representation proof of its entropy interface. With the frequency-one mass-\(N\) oscillator number, put

\[
\begin{gathered}
Q_{\mathrm{tot}}=T+\tfrac N2R^2-\tfrac{9d}{2}I\ge0,\qquad
q_*=\frac43(C_T+C_R/2+w_0+w_1),\qquad
\langle Q_{\mathrm{tot}}\rangle_{\bar\rho}\le q_*d,\\
\sum p_\xi\langle Q_L\rangle_{\sigma_\xi}\le q_*l,\qquad
\sum p_\xi S((\sigma_\xi)_L)\le\Lambda l,\qquad
\Lambda=9g_{\mathrm{ent}}(q_*/9)+8\log2,\\
g_{\mathrm{ent}}(v)=(v+1)\log(v+1)-v\log v,\qquad
g_{\mathrm{ent}}(0)=0 .
\end{gathered}
\tag{14}
\]

Here \(L\) is any real color subspace of dimension \(l\), and \(S_{L,\xi}=S((\sigma_\xi)_L)\); also \(S_{N,\xi}=S(\sigma_\xi)\). The first bound uses \(\langle T\rangle_{\bar\rho}=\langle T\rangle_\rho+W\), radius preservation, and \(N^2\le4d/3\). The adjoint representation's real irreducibility and physical color isotropy give the occupation bound for \(L\). The maximum entropy of its \(9l\) oscillators, its \(8l\) complex fermion modes, and concavity give the entropy bound. At each occupied branch finite occupation establishes finite cut entropy before averaging. Evenness supplies compatible CAR tensor realizations for each subadditivity or strong-subadditivity inequality.

Let \(A=\mathfrak{su}(n)\), \(B=A^\perp\), and let \(s_{\xi\ell}\) be the actual corner charge law. Use \(\ell\) as the charge index to distinguish it from the source parameter. The statewise deleted-boundary representation theorem applies anew to each full physical branch. Its boundary bosons have \(9k\) fundamental and antifundamental species, and its fermions have \(8k\) of each. The integral zero-sum highest weight has at most \(9k\) entries above \(8k\), at most \(9k\) below \(-8k\), and clipped excess at most the boundary boson occupation in expectation. Clipping and encoding two padded excess arrays give

\[
\begin{gathered}
\mathcal L_{8k}(\ell)=\sum_{i=1}^n(|\ell_i|-8k)_+,\qquad
\sum_\ell s_{\xi\ell}\mathcal L_{8k}(\ell)
\le\langle Q_B\rangle_{\sigma_\xi},\\
\sum_{\ell\ \mathrm{allowed}}e^{-t\mathcal L_{8k}(\ell)}
\le(n+1)^{16k+1}(1-e^{-t})^{-18k},\\
\overline H_{\mathrm{ch}}:=
\sum p_\xi H(s_{\xi\cdot})
\le(34k+1)\log(N+1)+2q_*k .
\end{gathered}
\tag{15}
\]

For the final line take \(t=1/N\), use \((1-e^{-1/N})^{-1}\le N+1\), \(\dim B=k(N+n)\le2kN\), and (14). Finite-partition relative entropy followed by refinement proves the countable entropy inequality. This argument uses actual charge support and occupation, not commutation of the potential channel with charge projectors.

Let \(D=D_A\oplus D_B\) be the Cartan split, of dimensions \(N-1,n-1,k\). The signed correction in the statewise rank identity is

\[
\begin{gathered}
e_{N,n}[\sigma_\xi]
=\frac{H(s_{\xi\cdot})}{d_n}
+\frac{kS_{A,\xi}}{n\,d_n(N+1)}
-\frac{S_{D_A,\xi}}{\gamma d}+\frac{S_{D,\xi}}d,\\
\overline e_{N,n}\le\eta_{N,k}:=
\frac{(34k+1)\log(N+1)+2q_*k}{d_n}
+\frac{\Lambda k}{n(N+1)}+\frac{\Lambda k}{d}
=O_k(\log N/N^2).
\end{gathered}
\tag{16}
\]

Indeed \(S_D\le S_{D_A}+S_{D_B}\), and the remaining coefficient of \(S_{D_A}\) is nonpositive. Combining the signed terms first and applying (14) proves (16). No equally small absolute bound is claimed.

## Fresh charged heat and true boundary

Let \(\mu_\xi=U_x\sigma_\xi U_x^*\) be the natural corner dilation, and write its corner and boundary multiplicity states as \(\sigma_{\xi\ell}\), \(\tau_{\xi\ell}\), with carrier dimension \(d_\ell\). Let \(E_{A,\xi}=\operatorname{Tr}(H_{n,m}\mu_{A,\xi})\), and let \(H_{n,m,\ell},Z_\ell\) be the multiplicity Hamiltonian and heat trace. This dilation factors over the relevant cuts, so it preserves their entropies and this branch's own charge law. Before any Haar identity, finite corner forms follow from the actual kinetic and radius moments, \(V_n\le nR^4/(2x^2)\), and the ambient lower bound \(H_{n,m}\ge T_n+V_n+M_n/2-C_n\), \(C_n=32d_n/m^2\). The statewise Haar energy identity and new actual trials then give

\[
\begin{gathered}
\overline E_A=
\alpha[\langle H\rangle_\rho+W+\langle K\rangle_\rho]=O_k(d_n),\\
E_{\xi\ell}:=\operatorname{Tr}(H_{n,m,\ell}\sigma_{\xi\ell})\ge-C_n,\qquad
\sum_{\xi,\ell}p_\xi s_{\xi\ell}(E_{\xi\ell}+C_n)
=\overline E_A+C_n<\infty,\\
\sum_{\xi,\ell}p_\xi s_{\xi\ell}|\log Z_\ell|
\le[\log Z_{n,m}^{\mathrm{ambient}}]_+
+\beta(\overline E_A+C_n)<\infty,\\
L_\xi=\sum_\ell s_{\xi\ell}\log d_\ell,\qquad
S_{A,\xi}=H(s_{\xi\cdot})+L_\xi+
\sum_\ell s_{\xi\ell}S(\sigma_{\xi\ell}),\\
S_{B,\xi}=H(s_{\xi\cdot})+L_\xi+
\sum_\ell s_{\xi\ell}S(\tau_{\xi\ell}) .
\end{gathered}
\tag{17}
\]

The heat logarithm's positive part is bounded by the ambient trace. Its negative part is bounded by the actual sector trial \(-\log Z_\ell\le\beta E_{\xi\ell}-S(\sigma_{\xi\ell})\). All pieces of the cut entropy decompositions are nonnegative and separately summable by (14).

Let \(\Gamma_\ell=e^{-\beta H_{n,m,\ell}}/Z_\ell\), and form the actual conditional-boundary reference
\(\mathcal T_\xi=\bigoplus_\ell s_{\xi\ell}|\Omega_\ell\rangle\langle\Omega_\ell|\otimes\Gamma_\ell\otimes\tau_{\xi\ell}\).
Here \(\Omega_\ell\) is the normalized singlet pairing of the conjugate carriers. The actual state has support in this reference: the corner Gibbs factors are faithful, the boundary factors have the actual marginal supports, and positivity puts off-diagonal charge blocks inside the same direct sum of supports. Thus, including actual charge coherence,

\[
\begin{gathered}
R_{\mathrm{sec},\xi}:=\sum_\ell s_{\xi\ell}
D(\sigma_{\xi\ell}\Vert\Gamma_\ell),\\
R_{\mathrm{joint},\xi}:=D(\mu_\xi\Vert\mathcal T_\xi)
=\beta E_{A,\xi}+S_{B,\xi}-S_{N,\xi}-L_\xi
+\sum_\ell s_{\xi\ell}\log Z_\ell ,
\end{gathered}
\tag{18}
\]

and both have finite actual means. The cross entropy of \(\mathcal T_\xi\) is the sum of the finite charge entropy, the actual corner Gibbs cross entropy, and the actual boundary multiplicity entropy.

Now select a single source \(\lambda_*\in[-b,b]\) and family \(\diamond\), and put
\(\nu_\xi=U_x\Gamma_{\xi,\mathrm{ex}}^\diamond(\lambda_*)U_x^*\).
Let \(\mathfrak d=\sum p_\xi D(\mu_\xi\Vert\nu_\xi)=A_{\mathrm{ex}}^\diamond(\lambda_*)\), and let \(\mathfrak d_A,\mathfrak d_B,\mathfrak q\) be the corresponding corner, boundary, and charge divergences. Data processing bounds each by \(\mathfrak d\). Finite actual entropies and these finite divergences imply finite true cross entropies, for example

\[
\begin{gathered}
\sum p_\xi[-\operatorname{Tr}\mu_\xi\log\nu_\xi]
=\mathfrak d+\sum p_\xi S_{N,\xi}<\infty,\\
\sum p_\xi[-\operatorname{Tr}\mu_{B,\xi}\log\nu_{B,\xi}]\\
=\sum_{\xi,\ell}p_\xi s_{\xi\ell}
\left[-\log q_{\xi\ell}+\log d_\ell
-\operatorname{Tr}\tau_{\xi\ell}\log\upsilon_{\xi\ell}\right]<\infty,\\
\mathfrak a=\mathfrak d_A-\mathfrak q\ge0,\quad
\mathfrak b=\mathfrak d_B-\mathfrak q\ge0,\quad
\mathfrak c=\mathfrak d-\mathfrak d_B\ge0 .
\end{gathered}
\tag{19}
\]

Here \(q_{\xi\ell},\upsilon_{\xi\ell}\) are the selected reference's actual charge law and boundary multiplicity state. All charge, carrier, and multiplicity cross-entropy pieces are nonnegative, so Tonelli makes them separately integrable. This uses the selected exact record from (11), now proved, and no reference \(V^2\) mean or earlier charge law.

## Canonical corner and one modular budget

Only Gram and Yukawa pins enter the inherited canonical corner reference. Write \(U_G,U_F\) for the corresponding components of the full pin, and \(B_G,B_F\) for the actual means of the two terms of \(V^{\mathrm{sep}}\) in (4):

\[
\begin{gathered}
U_\xi^A(\lambda)=
\frac g\chi n^2\|Q_n-\chi C_j(\lambda)\|^2
+\frac{\kappa_F}{\chi}n^2
\left(F_n/n^2-\chi\sqrt x\,c_r(\lambda)\right)^2,\\
\overline U_A(\lambda)
=\alpha\overline U_G(\lambda)+(1-\alpha)B_G
+a\overline U_F(\lambda)+(1-a)B_F,\\
B_G\le32gC_4\frac{n-n^{-1}}{1+x},\quad
B_F\le C_Y\kappa_FC_R,\quad
\frac{(1-\alpha)(n-n^{-1})}{1+x}=\frac{k\alpha}{x}\le k,\\
\overline U_G(\lambda)\le
\frac{225g}{2}+bc_G\sqrt{225\Lambda_N/2}
+\frac{b^2c_G^2\Lambda_N}{4g},\qquad
\overline U_F(\lambda)\le
\frac{5\kappa_F}{2}+\frac{bN|c_F|}{2}
+\frac{b^2N^2c_F^2}{4\kappa_F},\\
\overline U_A(0)\le
g(225/2+32kC_4)+\tfrac52a\kappa_F+(1-a)C_Y\kappa_FC_R
=O_k(1),\qquad
\sup_{|\lambda|\le b}\overline U_A(\lambda)=O_k(\sqrt N).
\end{gathered}
\tag{20}
\]

The relations \(Q_n=x^{-2}Q_A\), \(F_n=x^{-1/2}F_A\) prove the coefficients. Physical invariance at every actual label kills the centered Gram cross term and centered Yukawa anticommutator, even with shifted centers. These are Haar identities of the new physical states. The global potential pin stays in \(\nu_\xi\) and is not inserted into \(U_\xi^A\).

The canonical forms have the usual quartic corner domain. Fresh actual charged trials add \(\overline U_A\) to the finite bound in (17). An invariant Gaussian and invariant fermion-vacuum trial give
\(-\log Z^A_{s,\xi}\le Cn^2(1+\|C_j(\lambda_*)\|^2+c_r(\lambda_*)^2)\).
The center map is uniformly bounded on (1), and (2) supplies both required center second moments. Thus the canonical charged and singlet heat logarithms have finite actual means. No potential-label square is used. These canonical operators depend only on \((j,r)\); their heat traces are averaged under \(p_\xi\), never summed over repeated potential labels to define another label law.

Suppress \(\lambda_*\), and let \(\Gamma^A_{\ell,\xi}\), \(Z^A_{\ell,\xi}\), \(Z^A_{s,\xi}\) be the canonical corner Gibbs factors and heat traces. Replace only \(\Gamma_\ell\) in (18) by \(\Gamma^A_{\ell,\xi}\), retaining the actual \(\tau_{\xi\ell}\), to define \(R^A_{\mathrm{sec}},R^A_{\mathrm{joint}}\). With \(\zeta_{\xi\ell}\) the true reference's corner multiplicity state, define

\[
\begin{gathered}
\mathfrak M^A_{\mathrm{sec}}=
\sum_{\xi,\ell}p_\xi s_{\xi\ell}\operatorname{Tr}\sigma_{\xi\ell}
(\log\zeta_{\xi\ell}-\log\Gamma^A_{\ell,\xi}),\\
\mathfrak M^A_{\mathrm{joint}}=
\beta(\overline E_A+\overline U_A)+
\sum_\xi p_\xi\left[
\operatorname{Tr}\mu_\xi\log\nu_\xi
-\operatorname{Tr}\mu_{B,\xi}\log\nu_{B,\xi}
-L_\xi+\sum_\ell s_{\xi\ell}\log Z^A_{\ell,\xi}\right],\\
\overline R^A_\theta=\mathfrak M^A_\theta+\mathfrak E_\theta,\quad
\mathfrak E_\theta=(1-\theta)\mathfrak a+\theta\mathfrak c,\quad
0\le\theta\le1,\\
0\le\mathfrak E_\theta
\le C_{b,N}^{\diamond,\mathrm{ex}}(\lambda_*)-
D(p\Vert r^\diamond(\lambda_*))-\mathfrak q-\theta\mathfrak b .
\end{gathered}
\tag{21}
\]

The subscript \(\theta\) denotes the same convex combination of sector and joint quantities. All modular expectations are differences of separately finite scalar expectations by (17)–(19), not an assertion about a formal operator sum of logarithms. Equation (21) spends one selected record. In particular it does not add the corner and boundary data-processing costs.

Let \(Z_n^s\) be the unpinned rank-\(n\) singlet heat trace. Define \(\mathfrak M_\theta\) by (21) with \(U_A=0\) and \(\Gamma^A_{\ell,\xi},Z^A_{\ell,\xi}\) replaced by \(\Gamma_\ell,Z_\ell\), keeping the same selected \(\nu_\xi\). Put \(\mathsf A_\xi=\sum_\ell s_{\xi\ell}(\log Z_\ell-\log d_\ell-\log Z_n^s)\), and define its canonical counterpart. The full charged comparison has the exact cancellation

\[
\begin{gathered}
\mathsf A_\xi^A=\sum_\ell s_{\xi\ell}
(\log Z^A_{\ell,\xi}-\log d_\ell-\log Z^A_{s,\xi}),\qquad
\ell_s^A=\sum p_\xi\log(Z^A_{s,\xi}/Z_n^s)\le0,\\
\overline{\mathsf A}-\mathfrak M_\theta
=\overline{\mathsf A}^A-\mathfrak M_\theta^A
+\beta\overline U_A+\ell_s^A,\qquad
\mathfrak E_\theta^A=\mathfrak E_\theta .
\end{gathered}
\tag{22}
\]

For both sector and joint expressions the change in \(R\) or \(\mathfrak M\) is \(\beta\overline U_A+\sum_{\xi,\ell}p_\xi s_{\xi\ell}\log(Z^A_{\ell,\xi}/Z_\ell)\). Those charged heat ratios cancel in (22). The residual singlet heat logarithm has the stated nonpositive sign by positive-pin ordering. The selected full reference stays fixed; no equality or closeness between its corner marginal and the canonical corner Gibbs state is inferred.

## Retained upper comparison

Put \(\Pi_r=\log Z^s_{r,m}/(r^2-1)\). The statewise rank algebra, legitimate by the fresh finiteness above, gives
\(\Pi_N-\Pi_n=\overline{\mathcal K}+\overline e_{N,n}+\mathfrak D_0/d\).
Here
\(\mathcal K_\xi=(\mathsf A_\xi+2L_\xi-R_{\mathrm{sec},\xi})/d_n+\beta\langle K\rangle_{\sigma_\xi}/d-\mathcal J_\xi/(\gamma d)\),
with \(\mathcal J_\xi=S_{A,\xi}-S_{D_A,\xi}-\gamma S_{N,\xi}+\gamma S_{D,\xi}\).
This identity follows by substituting the finite sector Gibbs identity and \(E_{A,\xi}=\alpha(E_\xi+\langle K\rangle_{\sigma_\xi})\); the charge, corner, and Cartan terms cancel with (16).

Choose an allowed overlap coefficient \(0\le\phi\le\gamma\), put \(\theta=\alpha\phi/\gamma\), and let \(h_\xi=S_{D_A,\xi}\), \(J_{C,\xi}=I(E_A:D_B\mid D_A)_{\sigma_\xi}\), where \(E_A\) now denotes the off-diagonal corner color space. For example \(\max\{1,n-k\}\le l\le n-1\), \(c=l(n-l)/[(k+l)(k+l-1)]\), and \(\phi=c/(1+c)\) give an allowed coefficient. The overlap inequality applies to each new even physical branch; its entropies and conditional mutual information have finite actual means by (14). Combining it with (21)–(22) proves

\[
\boxed{\begin{aligned}
\Pi_N-\Pi_n\le{}&
\frac{\overline{\mathsf A}^A+2(1-\theta)\overline L
-\mathfrak M_\theta^A-\mathfrak E_\theta
-\theta\overline H_{\mathrm{ch}}+2\theta\overline h}{d_n}
+\frac{\beta\langle K\rangle_\rho}{d}
-\frac{1-\phi}{\gamma d}\overline J_C\\
&+\frac{\beta\overline U_A+\ell_s^A}{d_n}
+\overline e_{N,n}+\frac{\mathfrak D_0}{d}\\
\le{}&
\frac{\overline{\mathsf A}^A+2(1-\theta)\overline L
-\mathfrak M_\theta^A-\mathfrak E_\theta
-\theta\overline H_{\mathrm{ch}}+2\theta\overline h}{d_n}
+\frac{\beta\langle K\rangle_\rho}{d}
-\frac{1-\phi}{\gamma d}\overline J_C+\varepsilon^A_{N,k},\\
\varepsilon^A_{N,k}:={}&
\eta_{N,k}+\frac{\beta W+H_L}{d}
+\frac{\beta\overline U_A(\lambda_*)}{d_n}
=O_k(N^{-3/2}+\log N/N^2).
\end{aligned}}
\tag{23}
\]

The first inequality retains the signed Cartan correction, exact original-state budget, and nonpositive canonical singlet heat correction. The second uses only their proved upper allowances. Every charge law, boundary state, and carrier mean is from the actual triple ensemble. The favorable \(-\mathfrak E_\theta\) can be retained; (23) does not add another copy of its record budget.

For any fixed nonzero \(\Delta\lambda\) in the source band, (11) permits the exact substitution

\[
\begin{gathered}
\frac{\beta\langle K\rangle_\rho}{d}
=-\frac{\Theta^\diamond(\lambda_1)-\Theta^\diamond(\lambda_0)}
{\Delta\lambda\,d}
+\frac{A_{\mathrm{ex}}^\diamond(\lambda_1)-A_{\mathrm{ex}}^\diamond(\lambda_0)}
{\Delta\lambda\,d},\\
\left|
\frac{A_{\mathrm{ex}}^\diamond(\lambda_1)-A_{\mathrm{ex}}^\diamond(\lambda_0)}
{\Delta\lambda\,d}
\right|
\le\frac{\max_{i=0,1}C_{b,N}^{\diamond,\mathrm{ex}}(\lambda_i)}
{|\Delta\lambda|d}=O_{k,\Delta\lambda}(N^{-3/2}),\\
\frac1{d_n}\le\frac{(k+2)^2}{3N^2},\qquad
0\le\frac{\mathfrak E_\theta}{d_n}=O_k(N^{-3/2}),\qquad
\frac{\beta\overline U_A(0)}{d_n}=O_k(N^{-2}) .
\end{gathered}
\tag{24}
\]

If \(b\ge1\), one may use \(\lambda_0=0,\lambda_1=1\). The pressure increment remains in the upper comparison after this substitution. The complete records, direct finite-source divergences, and source remainder have summable \(O_k(N^{-3/2})\) normalized allowances; the same-source weighted heat replacement is \(O_k(N^{-2})\). The finite prefix excluded by (1) does not affect tail summability.

The remaining leading combination in (23) contains the canonical charged heat and carrier contribution, the true corner and complete boundary modular expectations, the original full defect or its exact pressure increment, the overlap conditional mutual information, and the displayed signed entropy terms. The full potential pin is part of the selected true reference, while the canonical corner pin contains only Gram and Yukawa terms. No factorization, deletion of mixed interactions, or combined leading bound follows from the small reference costs. Pressure or energy convergence, mass removal, and the specified low-temperature coefficient therefore remain unresolved.

## Check status

The author independently read all twenty-seven equations of the source calculation, all twenty-eight of the fresh actual ensemble interface, all twenty-two of the canonical comparison, and the complete twenty-five-equation affine and twenty-two-equation exact-source supporting checks. All these files have passed author and independent full-file reads and are frozen. This complete twenty-four-equation assembly passed the author's full read, three independent full reads, and the root's full read. The final precision edits specified the smaller source band for its quantitative budgets, defined the unpinned modular counterpart and basic symbols, and made explicit that canonical heat traces are averaged under the actual law without a sum over repeated potential labels; no displayed equation changed. Those final prose edits were also independently reread and passed. Only new source and review files are changed; status, journal, and commit remain root-owned.

This canonical source preserves every mathematical display of the frozen [assembled derivation](../msg/full-defect-response18.md). The [complete independent review](complete-defect-rank-comparison-review.md) records its promotion audit and the remaining scope.
