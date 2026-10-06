# Complete defect actual ensemble interface

The complete Gram–Yukawa–potential instrument admits a fresh charge, cut-entropy, charged-heat, and boundary-cross-entropy interface. Its actual charge entropy is logarithmic, its signed entropy allowance is summable at fixed deletion, and its original-state relative-entropy cost is \(O(\sqrt N+\log N)\). These statements use the new branches themselves. Global invariance of the potential channel does not imply preservation of corner charge projectors.

The complete [task](full-defect-source-task18.md), [entry](../ENTRY.md), and [problem](../input/problem.md) were read, as were the twenty-six-equation [potential instrument](quartic-instrument18.md), thirty-three-equation [label-dependent source](label-gram-source-response18.md), [joint rank comparison](../work/joint-pinned-rank-comparison.md), [deleted-boundary support theorem](../work/deleted-corner-charge-shape.md), and complete [charge-count derivation](pinned-yukawa-charge-entropy18.md). The two new premises are now frozen as the canonical [potential instrument](../work/quartic-potential-instrument.md) and [label-dependent Gram source](../work/label-dependent-gram-source.md). The complete twenty-seven-equation [combined source construction](full-defect-source18.md) was also read. This note changes only this new message.

The true-reference modular argument uses only the finite complete recorded budget stated explicitly in (22). On its explicit fixed-deletion rank tail, equation (19) of the combined source construction supplies that budget for the selected exact-defect reference. Everything preceding (22) is established directly from the new actual instrument and the existing statewise representation and rank identities. No bound on the remaining leading rank expression is proved.

## Actual ensemble and original budget

Fix \(m>0\), \(\beta\in I=[\beta_-,\beta_+]\Subset(0,\infty)\), positive \(\kappa_0,\kappa_F,\kappa_V\), and \(N>n\ge2\). Write \(k=N-n\), \(d=N^2-1\), \(d_n=n^2-1\), \(x=n/N\), \(\alpha=d_n/d\), and \(\gamma=n(n-1)/[N(N-1)]\). Let \(\rho=Z^{-1}e^{-\beta H}\) be the prescribed full-singlet Gibbs state. Throughout, \((p_\xi,\sigma_\xi)\), \(\xi=(j,r,s)\), is the complete actual triple ensemble of potential-instrument equation (8), and \(\bar\rho=\sum p_\xi\sigma_\xi\). Only occupied labels need a normalized branch.

All its Kraus operators are even and globally gauge invariant. Every branch is therefore even and supported on the full physical space. The potential-instrument premises give

\[
\begin{gathered}
\langle R^2\rangle_\rho\le C_RN,\qquad
\langle R^4\rangle_\rho\le C_4N^2,\qquad
\langle T\rangle_\rho,\langle V\rangle_\rho\le C_TN^2,\qquad
\langle H\rangle_\rho\le C_EN^2,\\
0\le W:=\langle H\rangle_{\bar\rho}-\langle H\rangle_\rho
\le w_0+w_1\sqrt N,\qquad
H_L:=H(p)\le\frac{187}{4}\log N+C_L,\\
\langle T\rangle_{\bar\rho}=\langle T\rangle_\rho+W.
\end{gathered}
\tag{1}
\]

Here \(w_0,w_1\) include the new potential work. All constants are uniform at fixed \(m,I\). The complete channel preserves integrable scalar multiplication means and spectral functions of \(F\). Separate kinetic, potential, mass, absolute Yukawa, and fourth-radius branch moments have finite actual means. The centered potential-square mean is finite; an averaged uncentered \(V^2\) or second raw potential-label moment is not used here.

Physical heat bounds at a smaller positive inverse temperature and the finite actual energy mean prove finite \(S(\rho)\), \(S(\bar\rho)\), and \(\sum p_\xi S(\sigma_\xi)\). Concavity for the physical random-unitary forgotten channel gives \(S(\bar\rho)\ge S(\rho)\). The countable Holevo bound gives \(S(\bar\rho)\le H_L+\sum p_\xi S(\sigma_\xi)\). The Gibbs identity, with finite energy and entropy terms, consequently gives the fresh original-state budget

\[
\begin{gathered}
\delta S:=\sum_\xi p_\xi S(\sigma_\xi)-S(\rho),\qquad
-H_L\le\delta S\le\beta W,\\
\mathfrak D_0:=\sum_\xi p_\xi D(\sigma_\xi\Vert\rho)
=\beta W-\delta S,\qquad
0\le\mathfrak D_0\le\beta W+H_L.
\end{gathered}
\tag{2}
\]

This budget belongs to the triple ensemble. It is not a sum of separately charged budgets for the three successive measurements.

## Occupation and cut entropy

Use the mass-\(N\), frequency-one oscillator number, including all nine bosonic species. An explicit rank-independent bound is

\[
Q_{\rm tot}=T+\frac N2R^2-\frac{9d}{2}I\ge0,\qquad
\langle Q_{\rm tot}\rangle_{\bar\rho}\le q_*d,\qquad
q_*:=\frac43\left(C_T+\frac{C_R}{2}+w_0+w_1\right).
\tag{3}
\]

Indeed (1), radius preservation, \(1,\sqrt N\le N^2\), and \(N^2\le4d/3\) prove (3) after dropping the negative vacuum constant. No oscillator moment of the old joint branch law is transferred.

For a real color subspace \(L\subset\mathfrak{su}(N)\) of dimension \(l>0\), let \(Q_L\) be its bosonic oscillator number. At each species, the coordinate and momentum covariance forms of a physical state are invariant under the irreducible real adjoint representation. Their real symmetric parts are proportional to the color identity. Twirling the corresponding quadratic forms, whose expectations are finite by (3), therefore proves

\[
\begin{gathered}
\sum_\xi p_\xi\langle Q_L\rangle_{\sigma_\xi}
=\frac l d\langle Q_{\rm tot}\rangle_{\bar\rho}\le q_*l,\\
\sum_\xi p_\xi S((\sigma_\xi)_L)\le\Lambda l,\qquad
\Lambda:=9g(q_*/9)+8\log2,\\
g(v)=(v+1)\log(v+1)-v\log v,\qquad g(0)=0.
\end{gathered}
\tag{4}
\]

For the second line, the \(9l\) oscillators have maximum entropy \(9l\,g(\langle Q_L\rangle/(9l))\), and the \(8l\) complex fermion modes have entropy at most \(8l\log2\). Boson–fermion subadditivity and concavity of \(g\) then give the actual averaged bound. At every occupied label the finite occupation gives finite cut entropy first; averaging proves (4). The case \(l=0\) has zero entropy.

All cut restrictions are physical CAR restrictions. Evenness permits a compatible tensor realization for the particular disjoint regions in each entropy inequality. One fixed ordering of fermions need not realize every noncontiguous cut simultaneously. In particular subadditivity, Araki–Lieb, and strong subadditivity apply to the corner, boundary, Cartan, and overlap cuts used below. Their conditional mutual informations have finite actual means, since their entropy expressions involve finitely many terms controlled by (4).

## Fresh charge support and count

Let \(A=\mathfrak{su}(n)\), \(B=A^\perp\), and define the actual charge probabilities \(s_{\xi\lambda}=\operatorname{Tr}(\sigma_\xi P_\lambda^A)\). The deleted-boundary representation theorem applies separately to each new physical branch. To recall its statewise input, with \(F_0=\mathbb C^n\), the nontrivial boundary representation is
\(\operatorname{Sym}(F_0\otimes\mathbb C^{9k})\otimes\operatorname{Sym}(F_0^*\otimes\mathbb C^{9k})\otimes\Lambda(F_0\otimes\mathbb C^{8k})\otimes\Lambda(F_0^*\otimes\mathbb C^{8k})\).
At cross-boson occupation \(m_B\), bosonic highest weights have at most \(9k\) positive and negative coordinates and \(\ell^1\) norm at most \(m_B\). Fermion weights shift each coordinate by at most \(8k\). The continuous relative-center generator annihilates every full singlet, giving an integral zero-sum \(U(n)\) highest weight without a determinant shift.

Thus, with \(p_c=9k\), \(f_c=8k\), every actual corner charge has a decreasing integral highest weight satisfying

\[
\begin{gathered}
\sum_{i=1}^n\lambda_i=0,\qquad
\#\{i:\lambda_i>f_c\}\le p_c,\qquad
\#\{i:\lambda_i<-f_c\}\le p_c,\\
\mathcal L_{f_c}(\lambda):=\sum_i(|\lambda_i|-f_c)_+,\qquad
\sum_\lambda s_{\xi\lambda}\mathcal L_{f_c}(\lambda)
\le\langle Q_{AB}\rangle_{\sigma_\xi}
\le\langle Q_B\rangle_{\sigma_\xi}.
\end{gathered}
\tag{5}
\]

The occupation inequality already holds at threshold \(f_c\) in each boundary occupation sector. Conjugating the matched boundary representation preserves the clipped excess. Finite total-occupation cutoffs preserve the full physical space; their monotone limit proves (5) for the actual finite-moment branches. No commutation between the new potential channel and \(P_\lambda^A\) enters this argument.

Let \(\mathscr L_{n,p_c,f_c}\) denote this shape set. Clipping a decreasing weight into \([-f_c,f_c]\) gives at most \((n+1)^{2f_c+1}\) multiplicity lists. Two padded arrays of \(p_c\) nonnegative integers encode its positive and negative excesses, whose sum is \(\mathcal L_{f_c}\). This encoding remains injective when \(p_c>n\) or the coordinate ranges overlap. Dropping ordering, zero-sum, and compatibility constraints gives, for \(t>0\),

\[
\begin{gathered}
Z_{n,p_c,f_c}(t):=\sum_{\lambda\in\mathscr L_{n,p_c,f_c}}
e^{-t\mathcal L_{f_c}(\lambda)}
\le(n+1)^{2f_c+1}(1-e^{-t})^{-2p_c},\\
H(s_{\xi\cdot})\le
t\sum_\lambda s_{\xi\lambda}\mathcal L_{f_c}(\lambda)
+\log Z_{n,p_c,f_c}(t).
\end{gathered}
\tag{6}
\]

The entropy inequality follows first from finite relative entropy with the complement grouped into one tail atom. Its cross entropy is bounded by the displayed finite full cross entropy. Refinement proves countable entropy finiteness before using it elsewhere.

Set \(t=1/N\). Since \((1-e^{-1/N})^{-1}\le N+1\), \(\dim B=k(N+n)\le2kN\), and (4) controls the new boundary occupation, (5)–(6) imply the explicit fresh bound

\[
\overline H_{\rm ch}:=\sum_\xi p_\xi H(s_{\xi\cdot})
\le(34k+1)\log(N+1)+2q_*k.
\tag{7}
\]

Only the charge labels have a logarithmic bound. Carrier dimensions and multiplicity entropies are handled separately by cut entropy.

## Signed Cartan allowance

Write \(D=D_A\oplus D_B\) for the full Cartan split, of dimensions \(N-1,n-1,k\). Let \(S_{L,\xi}=S((\sigma_\xi)_L)\). The arbitrary-state rank algebra uses the signed correction

\[
\begin{gathered}
e_{N,n}[\sigma_\xi]
=\frac{H(s_{\xi\cdot})}{d_n}
+a_{N,n}S_{A,\xi}-\frac{S_{D_A,\xi}}{\gamma d}
+\frac{S_{D,\xi}}d,\qquad
a_{N,n}=\frac1{\gamma d}-\frac1{d_n}
=\frac{k}{n\,d_n(N+1)},\\
e_{N,n}[\sigma_\xi]
\le\frac{H(s_{\xi\cdot})}{d_n}
+a_{N,n}S_{A,\xi}+\frac{S_{D_B,\xi}}d.
\end{gathered}
\tag{8}
\]

Compatible even CAR subadditivity gives \(S_D\le S_{D_A}+S_{D_B}\). The residual coefficient \(1/d-1/(\gamma d)\) of \(S_{D_A}\) is nonpositive. Combining these terms before bounding them proves the second line. By (4) and (7),

\[
\begin{gathered}
\overline e_{N,n}\le\eta_{N,k}:=
\frac{(34k+1)\log(N+1)+2q_*k}{d_n}
+\frac{\Lambda k}{n(N+1)}+\frac{\Lambda k}{d},\\
\eta_{N,1}=\frac{35\log(N+1)+2q_*}{N(N-2)}
+\frac{2\Lambda}{N^2-1}\qquad(N\ge3).
\end{gathered}
\tag{9}
\]

Every term in the signed correction has finite actual mean. For fixed \(k\), its displayed upper allowance is \(O_k(\log N/N^2)\), with no equally small absolute-value assertion. Since \(n/N\ge2/(k+2)\), \(d_n\ge3n^2/4\), and \(d\ge3N^2/4\), (1)–(2) also give

\[
\begin{gathered}
\overline e_{N,n}+\frac{\mathfrak D_0}{d}
\le\varepsilon_{N,k}:=
\eta_{N,k}+\frac{\beta(w_0+w_1\sqrt N)+(187/4)\log N+C_L}{d},\\
\varepsilon_{N,k}=O_k(N^{-3/2}+\log N/N^2),\qquad
\sum_{N\ge k+2}\varepsilon_{N,k}<\infty.
\end{gathered}
\tag{10}
\]

## Fresh corner energy and charged heat

Let \(U_x\) be the natural corner dilation and \(\mu_\xi=U_x\sigma_\xi U_x^*\). It factors across the relevant color cuts, preserves their entropies, commutes with the corner gauge action, and leaves embedded \(SU(n)\)-singlet support. Thus its charge law is the charge law just defined for that same branch. This local unitary is the only charge-preservation step needed here.

Before applying the statewise Haar identity, the corner forms are finite on every occupied branch, with finite actual means at each rank. In undilated variables their bounds are

\[
\begin{gathered}
T_n=T_A,\qquad M_n=M_A,\qquad
V_n\le\frac{n}{2x^2}R^4,\qquad
|F_n|\le M_n/2+C_n,\qquad C_n=32d_n/m^2,\\
H_{n,m}\ge T_n+V_n+M_n/2-C_n.
\end{gathered}
\tag{11}
\]

These follow from the natural scaling, the ambient quartic estimate, and the rank-\(n\) Yukawa form bound. The actual moments in (1) and the preserved fourth radius make their use legitimate. The completed Haar energy contraction, valid for any such physical state, then gives

\[
\begin{gathered}
E_{A,\xi}:=\langle H_{n,m}\rangle_{\mu_{A,\xi}}
=\alpha\bigl(\langle H\rangle_{\sigma_\xi}
+\langle K_{N,n}\rangle_{\sigma_\xi}\bigr),\\
\overline E_A
=\alpha\bigl(\langle H\rangle_\rho+W+\langle K_{N,n}\rangle_\rho\bigr)
=O(d_n),\qquad
\overline E_A+C_n<\infty.
\end{gathered}
\tag{12}
\]

Here \(K_{N,n}=(1-x)(W_N-V_N)-(1-\sqrt x)F_N\) is the original multiplication defect in the task; \(W_N\) in that expression is the bracket quartic, not the measurement work \(W\). All its multiplication means are preserved by the complete triple channel. Its original mean is \(O(N^2)\): the identity \(W_N=N^4w(Q)/(N^2-4)-2V_N/(N^2-4)\), \(0\le w(Q)\le R^4/(2N^2)\), and (1) give this for \(W_N,V_N\), while \(|F_N|\le Nm^2R^2/4+32d/m^2\) gives it for \(F_N\). The constants are uniform in allowed \(n\). Equation (11) then bounds the actual mean positive corner forms by \(\overline E_A+C_n=O(d_n)\).

Write the new corner and boundary marginals as

\[
\begin{gathered}
\mu_{A,\xi}=\bigoplus_\lambda s_{\xi\lambda}
\frac{I_{V_\lambda}}{d_\lambda}\otimes\sigma_{\xi\lambda},\qquad
\mu_{B,\xi}=\bigoplus_\lambda s_{\xi\lambda}
\frac{I_{V_\lambda^*}}{d_\lambda}\otimes\tau_{\xi\lambda},\\
L_\xi:=\sum_\lambda s_{\xi\lambda}\log d_\lambda,\\
S_{A,\xi}=H(s_{\xi\cdot})+L_\xi
+\sum_\lambda s_{\xi\lambda}S(\sigma_{\xi\lambda}),\qquad
S_{B,\xi}=H(s_{\xi\cdot})+L_\xi
+\sum_\lambda s_{\xi\lambda}S(\tau_{\xi\lambda}).
\end{gathered}
\tag{13}
\]

All terms in these marginal entropy decompositions are nonnegative. Equation (4) proves their separate actual summability, including the carrier term. Charge coherence in the full \(\mu_\xi\) is not removed.

Let \(H_{n,m,\lambda}\), \(Z_\lambda\), and \(\Gamma_\lambda\) be the rank-\(n\) multiplicity Hamiltonian, heat trace, and Gibbs density, and \(Z_n^s\) its singlet heat trace. Their ambient heat trace \(Z_{n,m}^{\rm amb}(\beta)\) is finite by the massive oscillator lower bound in (11). Set \(E_{\xi\lambda}=\operatorname{Tr}(H_{n,m,\lambda}\sigma_{\xi\lambda})\). The new actual sector trials imply

\[
\begin{gathered}
E_{\xi\lambda}\ge-C_n,\qquad
\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}(E_{\xi\lambda}+C_n)
=\overline E_A+C_n<\infty,\\
\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}|\log Z_\lambda|
\le[\log Z_{n,m}^{\rm amb}(\beta)]_+
+\beta(\overline E_A+C_n)<\infty.
\end{gathered}
\tag{14}
\]

The positive logarithmic tail is bounded by the ambient heat trace. For the negative tail, Gibbs variation gives \(-\log Z_\lambda\le\beta E_{\xi\lambda}-S(\sigma_{\xi\lambda})\le\beta E_{\xi\lambda}\), hence \([ -\log Z_\lambda]_+\le\beta(E_{\xi\lambda}+C_n)\). This proves logarithmic summability under the actual new probabilities rather than identifying those probabilities with earlier ones.

Equations (12)–(14) imply finite actual means of both sector relative entropy and its cross entropy:

\[
\begin{gathered}
R_{{\rm sec},\xi}:=\sum_\lambda s_{\xi\lambda}
D(\sigma_{\xi\lambda}\Vert\Gamma_\lambda)\ge0,\\
R_{{\rm sec},\xi}
=\beta E_{A,\xi}+\sum_\lambda s_{\xi\lambda}\log Z_\lambda
-S_{A,\xi}+H(s_{\xi\cdot})+L_\xi.
\end{gathered}
\tag{15}
\]

The actual conditional boundary reference and its finite Gibbs identity are

\[
\begin{gathered}
\mathcal T_\xi=\bigoplus_\lambda s_{\xi\lambda}
|\Omega_\lambda\rangle\langle\Omega_\lambda|
\otimes\Gamma_\lambda\otimes\tau_{\xi\lambda},\\
R_{{\rm joint},\xi}:=D(\mu_\xi\Vert\mathcal T_\xi)
=\beta E_{A,\xi}+S_{B,\xi}-S_{N,\xi}-L_\xi
+\sum_\lambda s_{\xi\lambda}\log Z_\lambda\ge0,
\qquad S_{N,\xi}=S(\sigma_\xi).
\end{gathered}
\tag{16}
\]

The paired carrier is the unique normalized singlet \(\Omega_\lambda\). Its multiplicity boundary state \(\tau_{\xi\lambda}\) may be nonfaithful. Positivity of the actual joint block and the definition of its boundary marginal imply support in \(\operatorname{supp}\tau_{\xi\lambda}\); the faithful \(\Gamma_\lambda\) imposes no additional restriction. Positivity also places off-diagonal charge blocks inside the direct sum of these supports. Thus the complete actual state is supported on \(\mathcal T_\xi\).

Its cross entropy is the sum of \(H(s_{\xi\cdot})\), \(\beta E_{A,\xi}+\sum s_{\xi\lambda}\log Z_\lambda\), and \(\sum s_{\xi\lambda}S(\tau_{\xi\lambda})\). All have finite actual means before subtracting \(S_{N,\xi}\). This proves (16), including countable integrability and the contribution of actual charge coherence. The reference uses the actual boundary state, not the boundary of a selected Gibbs block.

## Canonical Gram and Yukawa integrability

Only the existing two corner pins are needed. The actual bin centers are \(C_j=j/N\) and \(c_r=r/N\). To avoid confusing the defect coefficient with the dilation factor, write \(\chi=\alpha/x^2\in[3/4,1]\). For the source parameter \(t\in[-b,b]\), use the task's coefficients and centers

\[
\begin{gathered}
g=\kappa_0/\sqrt N,\qquad
c_G=\frac{kN^2}{N^2-4},\qquad c_F=-(1-\sqrt x),\\
C_j(t)=\left(I-\frac{tc_G}{2gN}\mathsf L\right)C_j,
\qquad c_r(t)=c_r-\frac{tc_F}{2\kappa_F},\qquad
\mathsf LC=(\operatorname{tr}C)I-C.
\end{gathered}
\tag{17}
\]

The inherited canonical pin is

\[
U_\xi^A(t)=\frac g\chi n^2\|Q_n-\chi C_j(t)\|^2
+\frac{\kappa_F}{\chi}n^2
\left(\frac{F_n}{n^2}-\chi\sqrt x\,c_r(t)\right)^2.
\tag{18}
\]

The unchanged Gram and Yukawa marginal pointer bounds imply \(\overline\Lambda:=\sum p_\xi\|\mathsf LC_j\|^2\le64(2C_4+225/N^2)\). Expanding the actual two translated squares, using label-law Cauchy–Schwarz for Gram and the signed Yukawa bias bound, gives

\[
\begin{gathered}
\overline U_G(t)\le A_G:=\frac{225}{2}g
+b|c_G|\sqrt{225\overline\Lambda/2}
+\frac{b^2c_G^2\overline\Lambda}{4g},\\
\overline U_F(t)\le A_F:=\frac52\kappa_F
+\frac{bN|c_F|}{2}+\frac{b^2N^2c_F^2}{4\kappa_F}.
\end{gathered}
\tag{19}
\]

Here \(U_G,U_F\) denote just the full-rank Gram and Yukawa components, averaged in the new actual ensemble. Let \(a=\alpha x\), and let \(B_G,B_F\) be the mean positive Gram and Yukawa separation excesses. Physical invariance of each new branch kills their centered Haar cross terms. Radius preservation and the existing ambient bounds give \(B_F\le C_Y\kappa_FC_R\) and \(B_G\le32gC_4(n-n^{-1})/(1+x)\), where \(C_Y=16\cdot213888/9\). Consequently

\[
\begin{gathered}
\overline U_A(t)=\alpha\overline U_G(t)+(1-\alpha)B_G
+a\overline U_F(t)+(1-a)B_F,\\
(1-\alpha)B_G\le32gkC_4\alpha/x\le32gkC_4,\\
\overline U_A(0)=O_k(1),\qquad
\sup_{|t|\le b}\overline U_A(t)=O_k(\sqrt N).
\end{gathered}
\tag{20}
\]

For the last line use \(c_G\le9k/5\), \(N|c_F|\le k\), and \(\overline\Lambda=O(1)\). This argument uses neither potential-label moments nor preservation of a corner charge projector. In particular no canonical corner potential pin has been introduced.

The positive canonical pins have the same finite-rank quartic corner domain, and their heat traces obey the unpinned ambient upper bound. Write \(Z^A_{\lambda,\xi}(t)\) and \(Z^A_{s,\xi}(t)\) for their multiplicity and singlet heat traces. Repeating the actual sector trial from (14), now with its actual added energy, gives

\[
\begin{gathered}
\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}|\log Z^A_{\lambda,\xi}(t)|
\le[\log Z_{n,m}^{\rm amb}(\beta)]_+
+\beta(\overline E_A+C_n+\overline U_A(t))<\infty,\\
\sum_\xi p_\xi|\log Z^A_{s,\xi}(t)|<\infty.
\end{gathered}
\tag{21}
\]

For the second line, an invariant Gaussian and invariant fermion-vacuum trial bounds the singlet negative log by \(Cn^2[1+\|C_j(t)\|^2+c_r(t)^2]\). The pin strengths are bounded above by fixed constants. The map on \(C_j\) in (17) has bounded norm at fixed deletion and bounded \(t\), and the Yukawa shift is \(O_k(N^{-1})\). The actual center second moments therefore suffice. The corresponding positive log is bounded by the unpinned ambient heat trace. All actual conditional-boundary supports remain as in (16); replacing only the faithful corner Gibbs factor consequently gives finite sector and joint relative entropies. The global potential pin remains in the selected full-rank reference below.

## Selected true-reference interface

Fix a source point and one reference family. The only new reference hypothesis in this section is a complete finite record

\[
\mathfrak R:=D(p\Vert r)+\sum_\xi p_\xi
D(\sigma_\xi\Vert\Gamma_\xi^{\rm ref})
\le C_{N,k}^{\rm ref}<\infty.
\tag{22}
\]

Here \(r\) is the genuine positive tangent-pin label law selected in the companion construction. The blocks may be its tangent Gibbs states or the exact-defect Gibbs states with that same selected label law. They are the actual full physical form Gibbs states. The exact-source heat traces are not summed to define another law. Equation (19) of the combined source construction proves (22) with \(C_{N,k}^{\rm ref}=O_k(\sqrt N)\) for either selected exact family on that theorem's rank tail; its equation (11) supplies the tangent case. The argument below isolates the entropy and modular consequences of the finite budget, without assuming that the exact heat sum is normalizable.

Let \(\nu_\xi=U_x\Gamma_\xi^{\rm ref}U_x^*\), and write its corner and boundary marginals with common charge probabilities \(q_{\xi\lambda}\) and multiplicity states \(\zeta_{\xi\lambda},\upsilon_{\xi\lambda}\). Full physical support provides conjugate carrier pairing, but its actual probabilities need not equal \(s_{\xi\lambda}\). Unitary invariance, partial trace, and charge measurement give

\[
\begin{gathered}
\mathfrak d:=\sum p_\xi D(\mu_\xi\Vert\nu_\xi)
\le C_{N,k}^{\rm ref}-D(p\Vert r),\\
\mathfrak d_A:=\sum p_\xi D(\mu_{A,\xi}\Vert\nu_{A,\xi})\le\mathfrak d,
\qquad
\mathfrak d_B:=\sum p_\xi D(\mu_{B,\xi}\Vert\nu_{B,\xi})\le\mathfrak d,\\
\mathfrak q:=\sum p_\xi D(s_{\xi\cdot}\Vert q_{\xi\cdot}),\qquad
\mathfrak a:=\mathfrak d_A-\mathfrak q\ge0,\qquad
\mathfrak b:=\mathfrak d_B-\mathfrak q\ge0,\qquad
\mathfrak c:=\mathfrak d-\mathfrak d_B\ge0.
\end{gathered}
\tag{23}
\]

All quantities are finite. In particular the actual marginal supports are included in the selected reference supports, and \(s_{\xi\lambda}>0\) implies \(q_{\xi\lambda}>0\). The differences \(\mathfrak a,\mathfrak b\) are the actual weighted multiplicity divergences; \(\mathfrak c\) retains the full conditional loss, including charge coherence.

The actual full and marginal entropy means have already been proved finite. Thus (23) implies finite cross entropies without any mean of reference \(V^2\):

\[
\begin{gathered}
\sum_\xi p_\xi[-\operatorname{Tr}(\mu_\xi\log\nu_\xi)]
=\mathfrak d+\sum_\xi p_\xi S_{N,\xi}<\infty,\\
\sum_\xi p_\xi[-\operatorname{Tr}(\mu_{B,\xi}\log\nu_{B,\xi})]
=\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}
\left[-\log q_{\xi\lambda}+\log d_\lambda
-\operatorname{Tr}(\tau_{\xi\lambda}\log\upsilon_{\xi\lambda})\right]<\infty.
\end{gathered}
\tag{24}
\]

The analogous corner identity replaces \(\tau,\upsilon\) by \(\sigma,\zeta\). Each charge, carrier, and multiplicity term inside these cross-entropy decompositions is nonnegative, because the probabilities and normalized density eigenvalues are at most one. Tonelli therefore proves their separate summability. Together with (14), this justifies each modular expectation as a difference of separately finite scalar expectations:

\[
\begin{aligned}
\mathfrak M_{\rm sec}
&=\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}
\operatorname{Tr}\sigma_{\xi\lambda}
(\log\zeta_{\xi\lambda}-\log\Gamma_\lambda),\\
\mathfrak M_{\rm joint}
&=\sum_\xi p_\xi\left[
\beta E_{A,\xi}+\operatorname{Tr}\mu_\xi\log\nu_\xi
-\operatorname{Tr}\mu_{B,\xi}\log\nu_{B,\xi}
-L_\xi+\sum_\lambda s_{\xi\lambda}\log Z_\lambda\right],\\
\overline R_{\rm sec}&=\mathfrak M_{\rm sec}+\mathfrak a,\qquad
\overline R_{\rm joint}=\mathfrak M_{\rm joint}+\mathfrak c.
\end{aligned}
\tag{25}
\]

The complete true boundary logarithm is retained. It is not replaced by the actual conditional boundary in (16), by a canonical boundary Gibbs state, or by a boundary-only potential operator. No self-adjoint realization of a formal sum of modular logarithms is needed.

For a common \(0\le\theta\le1\), write \(R_\theta=(1-\theta)R_{\rm sec}+\theta R_{\rm joint}\), and use the same combination for \(\mathfrak M_\theta\). Then

\[
\begin{gathered}
\overline R_\theta=\mathfrak M_\theta+\mathfrak E_\theta,\qquad
\mathfrak E_\theta=(1-\theta)\mathfrak a+\theta\mathfrak c\ge0,\\
\mathfrak E_\theta\le\mathfrak d-\mathfrak q-\theta\mathfrak b
\le C_{N,k}^{\rm ref}-D(p\Vert r)-\mathfrak q-\theta\mathfrak b.
\end{gathered}
\tag{26}
\]

Indeed \(\mathfrak a=\mathfrak d_A-\mathfrak q\le\mathfrak d-\mathfrak q\) and \(\mathfrak c=\mathfrak d-\mathfrak q-\mathfrak b\). This uses one selected complete record, without adding corner and boundary data-processing bounds or a second original reference budget. If the companion bound is \(O_k(\sqrt N)\), then \(\mathfrak E_\theta/d_n=O_k(N^{-3/2})\). The same finite modular construction with a canonical corner pin follows from (21); the selected full reference and its record are left fixed.

## Exact actual rank identity and scope

For clarity, the fresh integrability results justify the arbitrary-state pressure identity directly. Put \(\Pi_r=\log Z_{r,m}^s/(r^2-1)\), \(a_\lambda=\log Z_\lambda-\log d_\lambda-\log Z_n^s\), and

\[
\begin{gathered}
\mathcal J_\xi=S_{A,\xi}-S_{D_A,\xi}-\gamma S_{N,\xi}+\gamma S_{D,\xi},\\
\mathcal K_\xi=
\frac{\sum_\lambda s_{\xi\lambda}a_\lambda+2L_\xi-R_{{\rm sec},\xi}}{d_n}
+\frac{\beta\langle K_{N,n}\rangle_{\sigma_\xi}}d
-\frac{\mathcal J_\xi}{\gamma d}.
\end{gathered}
\tag{27}
\]

Substitute (15) into (27), then use (8) and \(E_{A,\xi}=\alpha(\langle H\rangle_{\sigma_\xi}+\langle K_{N,n}\rangle_{\sigma_\xi})\). The corner, charge, and Cartan entropy terms cancel algebraically. The remaining full Gibbs identity gives

\[
\begin{gathered}
\mathcal K_\xi+e_{N,n}[\sigma_\xi]
=\Pi_N-\Pi_n-\frac{D(\sigma_\xi\Vert\rho)}d,\\
\Pi_N-\Pi_n
=\overline{\mathcal K}+\overline e_{N,n}+\frac{\mathfrak D_0}d
\le\overline{\mathcal K}+\varepsilon_{N,k}.
\end{gathered}
\tag{28}
\]

Every average here is under the actual triple law. The evenness, full color invariance, and finite cut entropies needed for the statewise overlap inequalities are also established above. The parent synthesis can therefore apply those inequalities and the selected-reference identities (25)–(26) to the new branches with all terms finite.

The logarithmic charge entropy, signed Cartan cancellation, fresh charged heat trials, actual-boundary support, and selected true-boundary cross entropies require no second raw potential-label moment. They do not imply preservation of any earlier charge law. The potential pin remains global in the chosen full-rank reference; only Gram and Yukawa pins enter (18).

The charged heat and carrier, true boundary modular, original interaction, overlap, and first-order pressure terms remain in the full comparison. Equations (10), (26), and (28) supply auxiliary allowances and legitimate accounting, not a combined upper estimate for that leading expression. No pressure or energy limit, mass removal, or low-temperature coefficient is established.

## Independent check

The author and two independent reviewers completed full reads of all twenty-eight equations and their supporting arguments. The parent and canonical-interface author also completed independent mathematical readbacks. These checks cover the new occupation and cut bounds, actual charge support and logarithmic count, signed Cartan cancellation, fresh charged and canonical heat trials, actual-boundary support including charge coherence, selected-reference cross-entropy finiteness, single recorded budget, and exact rank identity. The inline math delimiters and the now-frozen premise provenance were corrected before final validation. No mathematical correction was required. No earlier source, status, journal, commit, or promotion was changed.
