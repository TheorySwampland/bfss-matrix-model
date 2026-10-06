# Joint corner transport response

The [assigned task](joint-pin-corner-transport-task18.md) has two different quantitative outcomes. The complete charged expression admits a canonical lower-rank joint-pin replacement with an actual \(O_k(1)\) pin expectation, hence a summable \(O_k(N^{-2})\) allowance for fixed deletion \(k=N-n\). The true full-rank separated-reference record currently has an \(O_k(N)\) added cost. Its possible improvement is reduced to an explicit original-Gibbs four-fermion moment and the already identified scalar single-trace moment. No identification of the true reference marginal with the canonical corner reference is made.

The full [entry](../ENTRY.md), [problem](../input/problem.md), frozen [joint comparison](../work/joint-pinned-rank-comparison.md), [physical instrument](../work/pinned-yukawa-instrument.md), [scalar physical separation](../work/physical-separated-pin.md), and [root normalization check](joint-pin-corner-normalization18.md) were read. The new detailed inputs are the [Yukawa contraction](joint-yukawa-twirl18.md), [independent separation and channel check](joint-yukawa-separation-check18.md), and [physical reference accounting](joint-yukawa-reference18.md). All three complete supporting derivations passed author and independent full reads. Every equation and supporting argument in this response, including the source-band extension and source-record definitions, also passed three independent full reads. The mathematical result is complete; the two sufficient Gibbs moment premises remain unproved.

## Raw corner variance

Keep the actual complete joint ensemble \(p_\xi,\sigma_\xi\), with forgotten state \(\bar\rho\), from the frozen joint theorem. Its original input is the full-singlet Gibbs state \(\rho=e^{-\beta H}/Z\). Write
\[
\begin{gathered}
d=N^2-1,\quad d_n=n^2-1,\quad b=d-d_n,\quad x=n/N,\quad
\alpha=d_n/d,\quad a=\alpha x,\quad c_G=\alpha/x^2,\\
R^2=\sum_I\operatorname{Tr}X_I^2,\qquad
F=\frac i2\psi^{\mathsf T}M(X)\psi,
\qquad \|M(X)\|_{\rm HS}^2=32NR^2.
\end{gathered}
\tag{1}
\]
Let \(F_{A,U}\) be the undilated Yukawa operator using the complete rotated \(\mathfrak{su}(n)\) corner. If \(P_U\) is its color projection, tensored with the sixteen-dimensional spinor identity, Lie closure gives \(M_{A,U}=P_UM(X)P_U\). The restricted structure tensor has squared norm \(2nd_n\), versus \(2Nd\) for the full tensor. Its alternating invariant twirl therefore gives
\[
\mathbb E_U F_{A,U}=aF,\qquad
\mathbb E_U\|M_{A,U}\|_{\rm HS}^2=32NaR^2.
\tag{2}
\]
This coefficient concerns the raw corner operator. It is distinct from the coefficient of the earlier deleted mixed Yukawa interaction.

Put \(F_{R,U}=F-F_{A,U}\). Its one-particle matrix has a zero \(AA\) block and rank at most \(32b\). For every real antisymmetric matrix \(B\), the Clifford normalization in the problem gives
\[
\left\|\frac i2\psi^{\mathsf T}B\psi\right\|
=\frac14\|B\|_1,\qquad
\left(\frac i2\psi^{\mathsf T}B\psi\right)^2
\le\frac{\operatorname{rank}B}{16}\|B\|_{\rm HS}^2 I.
\tag{3}
\]
The Hilbert–Schmidt orthogonality of the \(AA\) block and its remainder gives \(\mathbb E\|M_R\|_{\rm HS}^2=32N(1-a)R^2\). Consequently the positive, gauge-invariant multiplication operator
\[
\begin{aligned}
\mathcal V_A
&:=\mathbb E_U(F_{A,U}-aF)^2
=\mathbb E_U F_{R,U}^2-(1-a)^2F^2,\\
0\le\mathcal V_A
&\le64Nb(1-a)R^2 I-(1-a)^2F^2
\le64Nb(1-a)R^2 I
\end{aligned}
\tag{4}
\]
has an actual ensemble bound that requires no commutation with the instrument.

This is also a precise physical-compression issue. If \(\Pi\) projects onto the full singlet Hilbert space, then \(\Pi F_A\Pi=aF\Pi\), whereas on the common form domain
\[
\Pi(F_A-aF)^2\Pi
=\Pi F_A(1-\Pi)F_A\Pi.
\tag{5}
\]
Thus compressing the linear corner operator before forming its square would erase the positive norm of its component outside the physical subspace. All separated squares are formed in the ambient space and then restricted as forms.

## Exact missing fermion moment

Set \(\delta M_U=M_{A,U}-aM\), and use ordered combined spinor-color indices. The Clifford square has only scalar and degree-four parts:
\[
\begin{aligned}
\mathcal V_A&=4Na(1-a)R^2 I+\mathcal Q_A^{(4)},\\
\mathcal Q_A^{(4)}
&=-2\sum_{i<j<k<l}\mathbb E_U\bigl[
(\delta M_U)_{ij}(\delta M_U)_{kl}
-(\delta M_U)_{ik}(\delta M_U)_{jl}
+(\delta M_U)_{il}(\delta M_U)_{jk}\bigr]
\psi_i\psi_j\psi_k\psi_l.
\end{aligned}
\tag{6}
\]
The scalar follows from the normalized Clifford trace \(\operatorname{tr}_{\rm Cl}F_B^2=\|B\|_{\rm HS}^2/8\), where \(F_B=(i/2)\psi^{\mathsf T}B\psi\), and (2). The contraction record supplies the finite sixth projection moment for every coefficient of the four-fermion expression in (6). This specifies the missing observable without replacing it by the unknown full leading rank expression.

The spectral channel does not generally preserve \(\mathcal V_A\). Nevertheless its change has a useful finite-width bound. At fixed configuration the conjugation of a degree-four Clifford operator by \(e^{itF}\) has frequencies at most \(\Omega=4\|M(X)\|\le12\sqrt2R\). Applying the dimension-independent Bernstein derivative formula twice, and then the dephasing semigroup \(\Phi_\tau^*=e^{-\tau\operatorname{ad}_F^2}\), gives
\[
\begin{gathered}
\|\Phi_\tau^*(\mathcal V_A)-\mathcal V_A\|
\le\tau\Omega^2\|\mathcal V_A\|
\le\frac{36R^2}{N^2}\,64Nb(1-a)R^2,
\qquad \tau=\frac1{8N^2},\\
\mathcal B_F:=\frac{\kappa_F}{N^2a(1-a)}
\langle\mathcal V_A\rangle_{\bar\rho},\qquad
\mathcal B_F^0:=\frac{\kappa_F}{N^2a(1-a)}
\langle\mathcal V_A\rangle_\rho,\\
|\mathcal B_F-\mathcal B_F^0|
\le\frac{2304\kappa_F b}{N^3a}\langle R^4\rangle_\rho
=O_{m,I,k}(1).
\end{gathered}
\tag{7}
\]
The scalar Gram channel commutes with every matrix-valued multiplication operator, so it leaves these expectations unchanged. The radius fourth moment makes the displayed pointwise domination integrable under the actual Gibbs state. No stationarity of an intermediate dephased state is used.

The established radius estimates and (4), (6)–(7) prove
\[
\begin{gathered}
0\le\mathcal B_F\le
\frac{64\kappa_F b}{Na}\langle R^2\rangle_\rho
=O_{m,I,k}(N),\\
\mathcal B_F^0=
\frac{4\kappa_F}{N}\langle R^2\rangle_\rho
+\frac{\kappa_F}{N^2a(1-a)}
\langle\mathcal Q_A^{(4)}\rangle_\rho.
\end{gathered}
\tag{8}
\]
The scalar term is already \(O(1)\). For fixed \(k\), \(N^2a(1-a)\asymp_k N\). A distinct, sufficient original-Gibbs hypothesis is therefore the one-sided bound \(\langle\mathcal Q_A^{(4)}\rangle_\rho\le C_kN^{2-\delta}\), with some \(0<\delta\le1\). It would imply \(\mathcal B_F=O_k(1+N^{1-\delta})\). This hypothesis is not proved by the available current Casimir, radius, original-state divergence, or physical support estimates. The \(O(N)\) upper bound is not an \(O(N)\) lower bound for Gibbs states.

## Full separated reference

At zero source let \(C_j\) and \(c_r\) be the actual Gram and normalized Yukawa bin centers. The two original positive pins are \(U_{G,\xi}=\kappa_GN^2\|Q-C_j\|^2\) and \(U_{F,\xi}=\kappa_F(F-N^2c_r)^2/N^2\). Define the ambient squares
\[
\begin{aligned}
U_{A,G}&=\frac{\kappa_GN^2}{\alpha}\|Q_A-\alpha C_j\|^2,
&U_{B,G}&=\frac{\kappa_GN^2}{1-\alpha}\|Q_B-(1-\alpha)C_j\|^2,\\
U_{A,F}&=\frac{\kappa_F}{N^2a}(F_A-aN^2c_r)^2,
&U_{R,F}&=\frac{\kappa_F}{N^2(1-a)}(F_R-(1-a)N^2c_r)^2.
\end{aligned}
\tag{9}
\]
The noncommuting square identity in the task proves that their sum equals the original joint pin plus the two positive separation forms. The mean Gram separation \(\mathcal B_G\) is unchanged by the joint instrument. With \(S(X)=\sum_I X_I^2\), the frozen scalar theorem gives, including the exceptional rank pair,
\[
0\le\mathcal B_G\le\kappa_G\left[
\frac{15}{N^2}\langle R^4\rangle_\rho
+\frac{13n}{N^2}\langle\operatorname{Tr}S(X)^2\rangle_\rho\right]
=O_{m,I,k}(N).
\tag{10}
\]
The stronger original-Gibbs hypothesis \(\langle\operatorname{Tr}S(X)^2\rangle_\rho\le CN^{2-\delta}\) would make this \(O_k(1+N^{1-\delta})\). It remains a second premise, independent of the four-fermion hypothesis above.

Restrict \(H+U_{A,G}+U_{B,G}+U_{A,F}+U_{R,F}\) to the original physical Hilbert space as a positive closed form. Its common domain is \(\mathcal Q(H)\cap\mathcal Q(R^4)\). Indeed the Gram terms have the same quartic domain as the original Gram pin, and all added Yukawa squares are bounded by a fixed-rank constant times \(R^2+1\), which is form bounded on the physical space because \(H\ge Nm^2R^2/2\). This gives genuine physical Gibbs states \(\Gamma_\xi^{\rm sep}\) and finite positive traces \(Z_\xi^{\rm sep}\le Z_\xi^{\rm pin}\). With \(\mathcal Z_*=\sum_\xi Z_\xi^*\) and \(r_\xi^*=Z_\xi^*/\mathcal Z_*\), the actual probabilities remain fixed and
\[
\begin{aligned}
\mathfrak D_{\rm sep}
&:=D(p\Vert r^{\rm sep})+\sum_\xi p_\xi
D(\sigma_\xi\Vert\Gamma_\xi^{\rm sep})\\
&=\mathfrak D_{\rm pin}+\beta(\mathcal B_G+\mathcal B_F)
+\log\frac{\mathcal Z_{\rm sep}}{\mathcal Z_{\rm pin}}\\
&\le C_{\rm joint}+\beta(\mathcal B_G+\mathcal B_F)
=O_{m,I,k}(N).
\end{aligned}
\tag{11}
\]
The actual branch trial and finite mean added pin cost bound each heat logarithm below by an integrable energy; positive-pin ordering bounds it above. Existing branch and label entropy bounds then make all terms finite before subtraction. Keeping the old reference law \(r^{\rm pin}\) yields the same upper bound, with the exact extra heat term \(\sum_\xi p_\xi\log(Z_\xi^{\rm sep}/Z_\xi^{\rm pin})\le0\). A channel applied to these actual true references obeys data processing, but it does not turn their marginals into canonical corner Gibbs states.

## Canonical charged comparison

Natural dilation gives \(Q_n=Q_A/x^2\) and \(F_n=x^{-1/2}F_A\). The corner part of (9) is exactly the gauge-invariant rank-\(n\) joint pin
\[
U_\xi^A=
\frac{\kappa_G}{c_G}n^2\|Q_n-c_GC_j\|^2
+\frac{\kappa_F}{c_G}n^2
\left(\frac{F_n}{n^2}-c_G\sqrt x\,c_r\right)^2,
\qquad 3/4\le c_G\le1.
\tag{12}
\]
Both strengths lie between the original strength and \(4/3\) times that strength. Physical branch invariance kills the centered Haar cross terms without commuting either corner observable with its complement. Thus, with bars denoting the actual unchanged branch law,
\[
\begin{aligned}
\overline U_A
&=\alpha\overline U_G+(1-\alpha)\mathcal B_G
+a\overline U_F+(1-a)\mathcal B_F\\
&\le\frac{225}{2}\alpha\kappa_G+\frac52a\kappa_F
+(1-\alpha)\mathcal B_G
+\frac{64\kappa_F b(1-a)}{Na}\langle R^2\rangle_\rho
=O_{m,I,k}(1).
\end{aligned}
\tag{13}
\]
This small corner-pin expectation coexists with the larger full separation cost in (11).

Let \(Z_\lambda,\Gamma_\lambda\) be the unpinned rank-\(n\) multiplicity heat trace and density, and let \(Z^A_{\lambda,\xi},\Gamma^A_{\lambda,\xi}\) include (12). The singlet versions are \(Z_n^s,Z^A_{s,\xi}\). Keep the actual charge probabilities, paired carriers, conditional boundary states, and full charge coherence of each naturally dilated branch. For fixed \(0\le\theta\le1\), put \(R_{\theta,\xi}=(1-\theta)R_{{\rm sec},\xi}+\theta R_{{\rm joint},\xi}\) and define the complete charged combination
\[
\mathcal C_{\theta,\xi}
=\sum_\lambda s_{\xi\lambda}
\left(\log Z_\lambda-\log d_\lambda-\log Z_n^s\right)
+2(1-\theta)L_\xi-R_{\theta,\xi}-\theta H(s_{\xi\cdot}),
\tag{14}
\]
and use superscript \(A\) for the corresponding canonical pinned factors. The sector and joint relative entropy each change by the same finite quantity \(\beta\langle U_\xi^A\rangle_{\mu_{A,\xi}}+\sum_\lambda s_{\xi\lambda}\log(Z^A_{\lambda,\xi}/Z_\lambda)\). Replacing heat and relative entropy together gives the exact identity and signed allowance
\[
\begin{aligned}
\frac1{d_n}\sum_\xi p_\xi\mathcal C_{\theta,\xi}
&=\frac1{d_n}\sum_\xi p_\xi\mathcal C^A_{\theta,\xi}
+\frac{\beta\overline U_A}{d_n}
+\frac1{d_n}\sum_\xi p_\xi\log\frac{Z^A_{s,\xi}}{Z_n^s}\\
&\le\frac1{d_n}\sum_\xi p_\xi\mathcal C^A_{\theta,\xi}
+O_{m,I,k}(N^{-2}).
\end{aligned}
\tag{15}
\]
All new multiplicity logarithms are summable by actual sector trials, their common lower energy bound, and the ambient heat upper bound. An invariant Gaussian singlet trial with the full fermion vacuum bounds the new singlet logarithm by \(C_kn^2(1+\|C_j\|^2+c_r^2)\); the center second moments are finite. The conditional boundary supports stay fixed and the new canonical Gibbs densities are faithful, so both relative-entropy changes are legitimate. The nonpositive singlet heat correction in (15) may be retained.

## Retained comparison

Neither (11) nor (15) removes the mixed operator \(F_R\), the original interaction, or the full physical constraint. In particular \(F_R\) is not a tensor boundary Hamiltonian. On the source band of the frozen theorem, replace \(C_j\) by \(C_j-S/(2\kappa_G)\) and \(c_r\) by \(c_r-u/(2\kappa_F)\) in the separated and canonical pins. The two separation additions are center independent, and the actual source-band pin bound keeps the corner expectation in (13) of order one. Let \(\Gamma_{\xi,z}\) be the original true pinned reference at \(z=(S,u)\), let \(\mathcal P_z=\bigoplus_\xi p_\xi\Gamma_{\xi,z}\), and let \(\Psi(z)\) be its source-inclusive log heat trace averaged with the fixed actual law. The complete source scalar and divergence identity from the frozen joint theorem remain
\[
s_\xi(S,u)=N^2\left[\operatorname{tr}(SC_j)+uc_r
-\frac{\|S\|^2}{4\kappa_G}-\frac{u^2}{4\kappa_F}\right],
\qquad
D(\mathcal P_{z_0}\Vert\mathcal P_{z_1})
=\Psi(z_1)-\Psi(z_0)-D\Psi(z_0)[z_1-z_0].
\tag{16}
\]
The first-order heat change in this equality stays in a rank step. The small Bregman remainder does not cancel it, and (15) does not estimate the remaining pinned charged/modular/interaction expression.

The proved full separation allowance is \(O_k(N)\), so its adjacent normalized upper bound \(O_k(N^{-1})\) is not summable. If both distinct original-Gibbs moment hypotheses following (8) and (10) hold with any positive power gain, then the separation allowance becomes summable after rank normalization; the already proved \(O(\sqrt N)\) joint input work still remains in (11). Even that improvement would not identify the true marginal with the canonical reference or control the retained leading combination. The full pressure goal remains open.

The result is promoted to the [durable theorem](../work/joint-yukawa-corner-transport.md), with the same sixteen equations, and its [complete independent review](../work/joint-yukawa-corner-transport-review.md). The actual promoted source and complete review were fully read; all sixteen source audit rows, ten verification equations, and supporting arguments passed. This response and its three mathematical input messages are complete and frozen.
