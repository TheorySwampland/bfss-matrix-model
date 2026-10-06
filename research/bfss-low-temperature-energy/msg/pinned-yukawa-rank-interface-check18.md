# Joint Yukawa rank interface

The complete [rank-interface task](pinned-yukawa-rank-interface18.md), [entry](../ENTRY.md), and [problem](../input/problem.md) were read. The complete twenty-one-equation [joint Gram and Yukawa instrument](pinned-yukawa-joint-gram18.md) and its supporting arguments were independently checked and pass. The complete [fine pinned comparison](../work/fine-pinned-rank-comparison.md) and [overlap carrier comparison](../work/overlap-carrier-compensation.md) were also read. This response applies their arbitrary-physical-state algebra to the new joint branches and proves the required countable finiteness anew.

The full-rank pressure has an exact new-branch expression with the original-state divergence as its only additional term. This divergence has a summable normalized bound. The actual branch charge, carrier, Cartan, overlap, and conditional boundary quantities remain explicit. Their relation to the true joint pinned reference uses one recorded divergence budget. No preservation of the old corner charge law or transfer of the old reduced entropy estimates is assumed.

## Actual branch and corner moment

Fix \(m>0\), \(\beta\in I\Subset(0,\infty)\), and \(N>n\ge2\). Write
\[
\begin{gathered}
d=N^2-1,\qquad d_n=n^2-1,\qquad x=n/N,\qquad
\alpha=d_n/d,\qquad \gamma=\frac{n(n-1)}{N(N-1)},\\
\Pi_r=\frac{\log Z_{r,m}^s(\beta)}{r^2-1},\qquad
\rho=\rho_{N,m,\beta},\qquad
\xi=(j,k),\qquad p_\xi=p_{jk},\qquad \sigma_\xi=\rho_{jk}.
\end{gathered}
\tag{1}
\]
Here \(p_\xi,\sigma_\xi\) are the actual joint bins of the source, and every outcome and fermion is retained. Denote their forgotten state by \(\bar\rho\), their joint work by \(W=w_{GF}\), and their finite label entropy by \(H_L\). The completed joint calculation gives
\[
\begin{aligned}
0\le W&=O_{m,I}(\sqrt N),\qquad H_L=O_{m,I}(1+\log N),\\
\overline E&:=\sum_\xi p_\xi\operatorname{Tr}H\sigma_\xi=E[\rho]+W,\\
\mathfrak D_0&:=\sum_\xi p_\xi D(\sigma_\xi\Vert\rho)
=\beta W-\left(\sum_\xi p_\xi S(\sigma_\xi)-S(\rho)\right)
\le\beta W+H_L.
\end{aligned}
\tag{2}
\]
Every occupied branch is even, supported on the full \(SU(N)\) singlet space, and has finite separate kinetic, quartic, mass, absolute Yukawa, and fourth radial moments. These moments have finite branch averages. The joint channel fixes every scalar multiplication moment and every integrable spectral moment of \(F\).

Let \(A=su(n)\), \(B=A^\perp\), \(D=D_A\oplus D_B\) be the full Cartan space, and \(E_A\) the off-diagonal corner color space. All restrictions retain their complete bosonic and fermionic species. Use the natural corner dilation \(U_x\), which scales the corner configuration by \(x^{-1/2}\), and put \(\mu_\xi=U_x\sigma_\xi U_x^*\). The dilation factors over the color subspaces in these cuts, so it preserves the entropies \(S_N,S_A,S_B,S_D,S_{D_A}\) and their indicated conditional mutual information. The overlap inequality is applied to \(\sigma_\xi\), before the dilation; full \(SU(N)\) invariance is available there. After dilation the joint state retains embedded \(SU(n)\)-singlet support.

Let \(E_A[\sigma]\) mean the naturally dilated rank-\(n\) corner energy. The exact Haar identity and the preserved multiplication moments give
\[
\begin{aligned}
E_A[\sigma_\xi]&=\alpha\bigl(E[\sigma_\xi]+k[\sigma_\xi]\bigr),\\
k[\sigma]&=(1-x)\langle W_N-V_N\rangle_\sigma
-(1-\sqrt x)\langle F_N\rangle_\sigma,\\
\overline k&:=\sum_\xi p_\xi k[\sigma_\xi]=k[\rho],\\
\overline E_A&=\alpha\bigl(E[\rho]+W+k[\rho]\bigr)=O_{m,I}(d_n).
\end{aligned}
\tag{3}
\]
The bracket quartic \(W_N\) is the same scalar nonnegative multiplication observable as in the completed Haar identity. Equation (3) uses actual branch moments, without transporting any corner charge probability.

For completeness, finiteness of the corner forms follows directly from the branch moments. In the undilated variables, the kinetic and mass terms of the naturally dilated corner satisfy \(T_n=T_A\le T_N\) and \(M_n=M_A\le M_N\); its quartic is bounded by \(nR^4/(2x^2)\). The ambient rank-\(n\) CAR estimate gives
\[
\begin{aligned}
|F_n|&\le \tfrac12M_n+C_n,\qquad C_n=\frac{32d_n}{m^2},\\
H_{n,m}&\ge T_n+V_n+\tfrac12M_n-C_n,\\
\sum_\xi p_\xi\langle T_n+V_n+\tfrac12M_n\rangle_{\mu_\xi}
&\le\overline E_A+C_n=O_{m,I}(d_n).
\end{aligned}
\tag{4}
\]
This argument first supplies finite forms for each branch and their averages, then uses the signed identity (3). It does not rely on canceling undefined sector energies.

## Finite cut entropy and charged logarithm

The cut entropy bound needed here is proved from the new forgotten state. For any real color subspace \(L\) of dimension \(r\), let
\[
K_L=\frac1{2N}\sum_{I,a\in L}P_{Ia}^2
+\frac N2\sum_{I,a\in L}X_{Ia}^2.
\tag{5}
\]
The new forgotten state remains fully color invariant. Irreducibility of the adjoint color representation therefore gives
\[
\begin{aligned}
\langle K_L\rangle_{\bar\rho}
&=\frac rd\left(\langle T\rangle_\rho+W
+\frac N2\langle R^2\rangle_\rho\right),\\
\sum_\xi p_\xi S((\sigma_\xi)_L)
&\le S(\bar\rho_L)
\le\langle K_L\rangle_{\bar\rho}
+r\left[8\log2-9\log\bigl(2\sinh(1/2)\bigr)\right]
\le\Lambda_*r.
\end{aligned}
\tag{6}
\]
The oscillator in (5) has frequency one, and its unrestricted fermionic factor has dimension \(2^{8r}\). The entropy-energy inequality and concavity apply first with finite energy and finite coarse ensembles and then by their standard monotone limits. Thus every entropy in (6), and every occupied branch entropy, is finite before subtraction. The constant \(\Lambda_*\) is uniform in the ranks and \(\beta\in I\), at fixed mass. This proves finiteness for all the cuts used below; it makes no assertion that a new reduced entropy increase is bounded by the global entropy increase.

Write the corner charge decomposition of \(\mu_\xi\) as
\[
\begin{aligned}
(\mu_\xi)_A
&=\bigoplus_\lambda s_{\xi\lambda}\frac{I_{V_\lambda}}{d_\lambda}
\otimes\sigma_{\xi\lambda},\\
S_{A,\xi}
&=H(s_{\xi\cdot})+L_\xi
+\sum_\lambda s_{\xi\lambda}S(\sigma_{\xi\lambda}),\qquad
L_\xi=\sum_\lambda s_{\xi\lambda}\log d_\lambda.
\end{aligned}
\tag{7}
\]
All terms on the second line are nonnegative. Equation (6) proves their separate average summability. The complete boundary has the conjugate carriers and the same actual law \(s_{\xi\lambda}\), with multiplicity state denoted \(\tau_{\xi\lambda}\). Its analogous entropy decomposition is finite as well.

Let \(H_{n,m,\lambda}\) be the prescribed ambient corner multiplicity Hamiltonian, \(Z_\lambda\) its heat trace, and \(\Gamma_\lambda=e^{-\beta H_{n,m,\lambda}}/Z_\lambda\). Put \(E_{\xi\lambda}=\operatorname{Tr}H_{n,m,\lambda}\sigma_{\xi\lambda}\). The common lower bound (4) implies
\[
\begin{aligned}
E_{\xi\lambda}&\ge-C_n,\qquad
\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}(E_{\xi\lambda}+C_n)
=\overline E_A+C_n<\infty,\\
\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}|E_{\xi\lambda}|
&\le\overline E_A+2C_n<\infty,\\
\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}|\log Z_\lambda|
&\le[\log Z_{n,m}^{\rm ambient}(\beta)]_+
+\beta(\overline E_A+C_n)<\infty.
\end{aligned}
\tag{8}
\]
Indeed the ambient heat trace dominates each sector trace. On every occupied sector the Gibbs variational bound gives \(\log Z_\lambda\ge S(\sigma_{\xi\lambda})-\beta E_{\xi\lambda}\ge-\beta E_{\xi\lambda}\), so its negative part is bounded by \(\beta(E_{\xi\lambda}+C_n)\). These estimates prove (8) with the new actual sector states themselves. No preservation of the original charge law is used.

It follows that \(a_\lambda=\log Z_\lambda-\log d_\lambda-\log Z_n^s\), its new average, and all original multiplicity Gibbs cross entropies are absolutely summable. In particular the sector remainder \(R_{{\rm sec},\xi}=\sum_\lambda s_{\xi\lambda}D(\sigma_{\xi\lambda}\Vert\Gamma_\lambda)\) has finite average. The actual conditional boundary reference
\[
\begin{aligned}
\mathcal T_\xi
&=\bigoplus_\lambda s_{\xi\lambda}
|\Omega_\lambda\rangle\langle\Omega_\lambda|
\otimes\Gamma_\lambda\otimes\tau_{\xi\lambda},\\
R_{{\rm joint},\xi}
&:=D(\mu_\xi\Vert\mathcal T_\xi)
=\beta E_A[\sigma_\xi]+S_{B,\xi}-S_{N,\xi}-L_\xi
+\sum_\lambda s_{\xi\lambda}\log Z_\lambda
\end{aligned}
\tag{9}
\]
also has finite average. Positivity and the actual boundary marginal give the required support inclusion. The charge, boundary, and original Gibbs cross entropies are separately finite by (6)–(8), which justifies (9) including any coherence between corner charges. Such coherence remains in \(S_{N,\xi}\).

## Direct pressure identity

For an even full physical state \(\sigma\) with these finite moments, set
\[
\begin{aligned}
\mathcal J[\sigma]&=S_A-S_{D_A}-\gamma S_N+\gamma S_D,\\
\mathcal K[\sigma]
&=\frac{\langle a_\lambda\rangle_\sigma+2L_A[\sigma]-R_{\rm sec}[\sigma]}{d_n}
+\frac{\beta k[\sigma]}d-\frac{\mathcal J[\sigma]}{\gamma d},\\
e_{N,n}[\sigma]
&=\frac{H_{\rm ch}[\sigma]}{d_n}
+a_{N,n}S_A-\frac{S_{D_A}}{\gamma d}+\frac{S_D}d,\\
a_{N,n}&=\frac1{\gamma d}-\frac1{d_n}
=\frac{N-n}{n\,d_n(N+1)}\ge0.
\end{aligned}
\tag{10}
\]
Equation (6) of the completed fine comparison is an algebraic identity for such a state, before the special scalar-instrument transfer is used. Applying it to each new branch and using (2) yields
\[
\boxed{
\begin{aligned}
\mathcal K[\sigma_\xi]+e_{N,n}[\sigma_\xi]
&=\Pi_N-\Pi_n-\frac{D(\sigma_\xi\Vert\rho)}d,\\
\Pi_N-\Pi_n
&=\overline{\mathcal K}+\overline e_{N,n}+\frac{\mathfrak D_0}d,\\
\mathcal K[\rho]-\overline{\mathcal K}
&=\overline e_{N,n}-e_{N,n}[\rho]+\frac{\mathfrak D_0}d.
\end{aligned}}
\tag{11}
\]
Bars denote averages against the unchanged actual joint law. Every average in (11) is finite by (3), (6), (8), and (9). The entropy correction \(\overline e_{N,n}\) is retained exactly. Equation (11) connects these branches to the original full-rank pressure directly.

The original scalar Gram proof further used two instrument properties: factorization of its random unitaries across the relevant color cuts, giving \(0\le\Delta_L\le\Delta_N\), and commutation with the corner isotypic projections, giving the unchanged mean charge law and \(\delta H_{\rm ch}=-I(J:\lambda)\). Neither property is supplied for the Yukawa channel. Their later one-sided entropy-transfer conclusion is therefore not applied to (11). The new global near-optimality identity suffices while the actual \(\overline e_{N,n}\) remains present.

## True joint pinned modular reduction

Fix \(\kappa_G,\kappa_F>0\). At zero source, use the actual raw centers \(C_j=j/N\), \(c_k=k/N\), \(Y=F/N^2\), and define
\[
\begin{aligned}
U_\xi&=\kappa_GN^2\|Q-C_j\|^2+\kappa_FN^2(Y-c_k)^2,\\
\Gamma_\xi^{\rm pin}&=\frac{e^{-\beta(H+U_\xi)}}{Z_\xi^{\rm pin}},\qquad
r_\xi=\frac{Z_\xi^{\rm pin}}{\sum_\eta Z_\eta^{\rm pin}},\qquad
\nu_\xi=U_x\Gamma_\xi^{\rm pin}U_x^*,\\
\ell_1&=45\log\left(1+\sqrt{\frac\pi{\beta\kappa_G}}\right)
+\log\left(1+\sqrt{\frac\pi{\beta\kappa_F}}\right),\\
C_{\rm joint}&=\ell_1+\beta W+\frac\beta2(225\kappa_G+5\kappa_F).
\end{aligned}
\tag{12}
\]
These are the positive closed-form pins on the complete original physical Hilbert space. The joint-instrument source proves their domains, finite heat traces, and countable actual-label record estimate. Unitary invariance of relative entropy gives
\[
\begin{aligned}
D\left(\bigoplus_\xi p_\xi\mu_\xi\,\middle\Vert\,
\bigoplus_\xi r_\xi\nu_\xi\right)
&=D(p\Vert r)+\mathfrak d\le C_{\rm joint},\\
\mathfrak d&:=\sum_\xi p_\xi D(\mu_\xi\Vert\nu_\xi),\\
\mathfrak d_A&:=\sum_\xi p_\xi D(\mu_{A,\xi}\Vert\nu_{A,\xi})\le\mathfrak d,\qquad
\mathfrak d_B:=\sum_\xi p_\xi D(\mu_{B,\xi}\Vert\nu_{B,\xi})\le\mathfrak d.
\end{aligned}
\tag{13}
\]
Actual and reference label laws remain distinct. Embedded singlet support gives corner reference charges \(q_{\xi\lambda}\), corner reference multiplicities \(\zeta_{\xi\lambda}\), and conjugate boundary reference multiplicities \(\upsilon_{\xi\lambda}\). Both reference marginals have carrier factor \(I/d_\lambda\) and the common reference charge law \(q_{\xi\lambda}\), while the actual marginals retain \(s_{\xi\lambda},\sigma_{\xi\lambda},\tau_{\xi\lambda}\).

Equations (6) and (13) make all three actual cross-entropy averages against the true reference finite, for \(AB,A,B\). The corner example is
\[
\begin{aligned}
\sum_\xi p_\xi\operatorname{Tr}\mu_{A,\xi}[-\log\nu_{A,\xi}]
&=\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}
\left[-\log q_{\xi\lambda}+\log d_\lambda
+\operatorname{Tr}\sigma_{\xi\lambda}[-\log\zeta_{\xi\lambda}]\right]<\infty.
\end{aligned}
\tag{14}
\]
Every displayed summand is nonnegative. Tonelli proves its separate summability and the support inclusions on occupied sectors. Together with (8), this justifies differences of these finite expectations; no unbounded modular operator sum is required.

Define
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
\mathfrak q&=\sum_\xi p_\xi D(s_{\xi\cdot}\Vert q_{\xi\cdot}),\qquad
\mathfrak a=\mathfrak d_A-\mathfrak q\ge0,\qquad
\mathfrak b=\mathfrak d_B-\mathfrak q\ge0,\qquad
\mathfrak c=\mathfrak d-\mathfrak d_B\ge0.
\end{aligned}
\tag{15}
\]
Here \(\mathfrak a\) and \(\mathfrak b\) are precisely the averages of the actual corner and boundary multiplicity divergences to \(\zeta\) and \(\upsilon\). The conditional loss \(\mathfrak c\) retains charge coherence. Set \(R_{\theta,\xi}=(1-\theta)R_{{\rm sec},\xi}+\theta R_{{\rm joint},\xi}\). Expansion of the separately finite logarithms proves
\[
\begin{aligned}
\overline R_{\rm sec}&=\mathfrak M_{\rm sec}+\mathfrak a,\qquad
\overline R_{\rm joint}=\mathfrak M_{\rm joint}+\mathfrak c,\\
\mathfrak M_\theta&=(1-\theta)\mathfrak M_{\rm sec}+\theta\mathfrak M_{\rm joint},\qquad
\mathfrak E_\theta=(1-\theta)\mathfrak a+\theta\mathfrak c\quad(0\le\theta\le1),\\
\overline R_\theta&=\mathfrak M_\theta+\mathfrak E_\theta,\qquad
0\le\mathfrak E_\theta\le\mathfrak d-\mathfrak q-\theta\mathfrak b
\le C_{\rm joint}-D(p\Vert r)-\mathfrak q-\theta\mathfrak b.
\end{aligned}
\tag{16}
\]
The bound uses \(\mathfrak a\le\mathfrak d-\mathfrak q\) and \(\mathfrak c=\mathfrak d-\mathfrak q-\mathfrak b\). It spends the single global true-pin budget once. In particular it does not add two independently bounded marginal divergences or use a relative-entropy triangle inequality. The actual boundary state in (9) and the true reference boundary logarithm in (15) both remain present.

Writing \(A_\xi=\sum_\lambda s_{\xi\lambda}a_\lambda\) and \(\overline A=\sum_\xi p_\xi A_\xi\), the exact sector form of (11) is now
\[
\boxed{
\Pi_N-\Pi_n
=\frac{\overline A+2\overline L-\mathfrak M_{\rm sec}-\mathfrak a}{d_n}
+\frac{\beta k[\rho]}d-\frac{\overline{\mathcal J}}{\gamma d}
+\overline e_{N,n}+\frac{\mathfrak D_0}d.
}
\tag{17}
\]
Every charge-linear or entropy term on the right uses the new actual branches. Only the multiplication defect \(k\) is replaced by its original-state mean, by (3).

## Complete overlap comparison

Choose a valid coefficient \(\phi\) from the completed overlap theorem, with \(0\le\phi\le\gamma\), and set \(\theta=\alpha\phi/\gamma\le\alpha\). For example the base choice is
\[
\max\{1,n-(N-n)\}\le\ell\le n-1,\qquad
c=\frac{\ell(n-\ell)}{(N-n+\ell)(N-n+\ell-1)},\qquad
\phi=\frac c{1+c}.
\tag{18}
\]
The theorem's entropy argument uses only evenness, permutation invariance, full singlet support, and finite cut entropies. These hold for every original branch \(\sigma_\xi\). Consequently its general branch inequality applies directly:
\[
\begin{aligned}
\mathcal K[\sigma_\xi]
\le{}&\frac{A_\xi+2(1-\theta)L_\xi-R_{\theta,\xi}
-\theta H(s_{\xi\cdot})+2\theta h_\xi}{d_n}
+\frac{\beta k[\sigma_\xi]}d
-\frac{1-\phi}{\gamma d}J_{C,\xi},\\
h_\xi&=S((\sigma_\xi)_{D_A}),\qquad
J_{C,\xi}=I(E_A:D_B\mid D_A)_{\sigma_\xi}\ge0.
\end{aligned}
\tag{19}
\]
The quantity \(E_A\) inside this conditional mutual information denotes the off-diagonal corner color space; the scalar energy has its state argument throughout. Finite average cut entropies imply finite average conditional mutual information and overlap sums.

Averaging (19) and inserting (11) and (16) gives the complete true-joint-pin upper comparison
\[
\boxed{
\begin{aligned}
\Pi_N-\Pi_n\le{}&
\frac{\overline A+2(1-\theta)\overline L
-\mathfrak M_\theta-\mathfrak E_\theta
-\theta\overline H_{\rm ch}+2\theta\overline h}{d_n}
+\frac{\beta k[\rho]}d\\
&-\frac{1-\phi}{\gamma d}\overline J_C
+\overline e_{N,n}+\frac{\mathfrak D_0}d.
\end{aligned}}
\tag{20}
\]
The favorable term \(-\mathfrak E_\theta/d_n\) may be kept. Omitting it raises the right side by at most \(C_{\rm joint}/d_n\); this does not require adding a second positive copy of that allowance. The quantities \(\overline A,\overline L,\overline H_{\rm ch},\overline h,\overline e_{N,n}\) remain those of the actual joint branches, and the full conditional boundary contribution remains in \(\mathfrak M_\theta\).

## Normalization and remaining estimate

At fixed mass and pin strengths the newly supplied allowances obey
\[
\begin{aligned}
0\le\frac{\mathfrak D_0}d
&\le\frac{\beta W+H_L}{N^2-1}
=O_{m,I}(N^{-3/2})+O_{m,I}(\log N/N^2),\\
0\le\frac{\mathfrak E_\theta}{d_n}
&\le\frac{C_{\rm joint}}{n^2-1}.
\end{aligned}
\tag{21}
\]
For adjacent ranks \(n=N-1\), the second allowance is \(O(N^{-3/2})\), since \(d_n=N(N-2)\). Both upper-bound sequences are summable over \(N\ge3\). The same statement holds for any fixed deleted rank \(N-n\). Equation (21) makes no uniform smallness claim for \(C_{\rm joint}/d_n\) at unbounded rank ratios.

The direct interface (17) and upper comparison (20) are valid with the exact entropy correction retained. The finiteness bound (6) alone does not prove a summable adjacent-rank bound on \(\overline e_{N,n}\). Any stronger charge-entropy estimate is a separate input. Likewise the charged heat, carrier, true boundary modular, overlap, and interaction combination in (20) has not been bounded by a vanishing normalized quantity. The completed scalar Gram theorem transporting a pin to a canonical lower-rank corner pin is not automatically a theorem for this joint Gram–Yukawa pin. No pressure convergence, energy convergence, mass removal, or low-temperature coefficient is concluded.

## Independent check

The complete [independent joint and interface review](pinned-yukawa-joint-interface-review18.md) checked all twenty-one equations and every supporting domain, finiteness, sign, and scope argument; all pass. Its full text and verification equations were read back here, including the corrected plus signs in its source-step and oscillator formulas. Parent and two further independent checks also passed the complete interface. No mathematical correction was needed.

Final scoped checks passed for consecutive equation tags, mathematical delimiters, environment balance, all local links, control characters, whitespace, and the file diff. This response is complete and changes only its own message file; no frozen source, canonical record, or commit was changed.
