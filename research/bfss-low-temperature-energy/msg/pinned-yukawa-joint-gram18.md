# Joint Gram and Yukawa instrument

The complete [rank-interface task](pinned-yukawa-rank-interface18.md), [entry](../ENTRY.md), and [problem](../input/problem.md) were read. The complete eighteen-equation [physical Yukawa assembly](pinned-yukawa-instrument-response18.md) was independently read and checked here, including the sharp finite-frequency constants, actual work, initial record, finite source band, domains, and scope. All pass. Its original sources remain unchanged.

This response assembles the joint scalar Gram and spectral Yukawa instrument, with both actual labels retained. Its total work is exactly the sum of the proved Yukawa work and the known scalar Gram work. Positive joint pins have a product lattice bound and give a simultaneous Gram–Yukawa source band with summable normalized reference remainders. No factorization across a corner cut or preservation of individual corner charge probabilities is inferred.

The complete [independent joint check](pinned-yukawa-joint-gram-check18.md) passed all twenty-one equations and every supporting argument. The author and parent also completed full reads. The source, countable domains, constants, actual labels, and stated rank-interface boundary require no mathematical correction.

## Joint instrument and exact work

Fix \(N\ge2\), \(m>0\), \(\beta\in I\Subset(0,\infty)\), and the original physical Gibbs state \(\rho=e^{-\beta H}/Z\), with every fermion retained. Put \(d=N^2-1\), \(Q_{IJ}=N^{-1}\operatorname{Tr}(X_IX_J)\), \(Y=F/N^2\), and \(\epsilon=1/N\). The Gram matrix has forty-five Frobenius coordinates. For \(y\in\mathbb R^{45}\), \(z\in\mathbb R\), define
\[
\begin{aligned}
K_y&=(2\pi\epsilon^2)^{-45/4}
\exp[-\|y-Q\|^2/(4\epsilon^2)],\\
g_z&=(2\pi N^2)^{-1/4}
\exp[-(F-z)^2/(4N^2)],\\
L_{y,z}&=K_yg_z=g_zK_y,
\qquad \int\!\!\int L_{y,z}^2\,dy\,dz=I.
\end{aligned}
\tag{1}
\]
These multiplication Kraus operators are self-adjoint, even, and gauge invariant. Hence their outputs are supported on the full physical singlet space. The joint forgotten channel is
\[
\begin{aligned}
\mathcal E_{GF}&=\mathcal E_G\mathcal E_F
=\mathcal E_F\mathcal E_G,\\
\mathcal E_{GF}(\sigma)
&=\mathbb E_{\xi,t}
\left[e^{i\xi\cdot Q+itF}\sigma e^{-i\xi\cdot Q-itF}\right],\\
\operatorname{Cov}(\xi)&=\frac{N^2}{4}I_{45},
\qquad \mathbb E t^2=\frac1{4N^2},
\end{aligned}
\tag{2}
\]
where \(\xi\) and \(t\) are independent centered Gaussians. The commutation in (2) follows from strong commutation of every scalar Gram multiplier with the spectral functions of \(F\); it does not assert statistical independence of the eventual bin labels.

The completed [scalar Gram calculation](../work/gaussian-gram-conditioning.md) and [exact Yukawa kinetic calculation](pinned-yukawa-kinetic18.md) give, as closed quadratic forms,
\[
\begin{aligned}
\mathcal E_G^*(T)&=T+\frac{5R^2}{2N},\\
\mathcal E_F^*(T)&=T+\frac1{2N}
\sum_a\bigl(\{P_a,a_a^F\}+D_a^F\bigr),\\
\mathcal E_{GF}^*(T)
&=T+\frac1{2N}
\sum_a\bigl(\{P_a,a_a^F\}+D_a^F\bigr)
+\frac{5R^2}{2N}.
\end{aligned}
\tag{3}
\]
The last line follows by applying \(\mathcal E_F^*\) to the first, because the spectral channel fixes \(R^2\). Thus the matrix connection is retained exactly.

For a direct check at the Kraus level, \(K_y\) and \(\partial_aK_y\) are scalar. Completeness of the scalar instrument gives \(\int K_y\partial_aK_y\,dy=0\). Therefore
\[
\begin{aligned}
\int\!\!\int L_{y,z}\partial_aL_{y,z}\,dy\,dz
&=\int g_z\partial_ag_z\,dz=C_a^F,\\
\int\!\!\int(\partial_aL_{y,z})^2\,dy\,dz
&=D_a^F+\int(\partial_aK_y)^2dy\,I.
\end{aligned}
\tag{4}
\]
The mixed derivative terms vanish on integrating the scalar factor \(K_y\partial_aK_y\). Equation (4) proves (3) without removing the nonzero anti-Hermitian Yukawa connection.

Both channels fix \(V,M,F\), every integrable scalar multiplication observable, and every integrable spectral function of \(F\). Let \(w_F\) be the actual Yukawa work proved in the assembly. The total joint work is exactly
\[
\boxed{
\begin{aligned}
w_{GF}&:=\operatorname{Tr}H\mathcal E_{GF}(\rho)
-\operatorname{Tr}H\rho
=w_F+e_G,\\
e_G&=\frac{5\langle R^2\rangle_\rho}{2N}=O_{m,I}(1),\\
0\le w_{GF}
&\le\frac{30d}{N^2}
+\sqrt{\frac{540d}{N^4}
\langle T\rangle_\rho\langle R^2\rangle_\rho}
+\frac{5\langle R^2\rangle_\rho}{2N}
=O_{m,I}(\sqrt N).
\end{aligned}}
\tag{5}
\]
The nonnegativity also follows directly from passivity of the physical unitary mixture (2). In fact subtracting the Gram cost from the two equal channel orderings gives the stronger exact identity \(W_F(\mathcal E_G\rho)=w_F(\rho)\), because \(e_G(\mathcal E_F\rho)=e_G(\rho)\). Thus this particular incremental Yukawa work is nonnegative as well, even though the intermediate Gram state is not Gibbs. No general passivity assertion for non-Gibbs inputs is used.

## Actual joint label and moment

Let \(j\in\mathbb Z^{45}\), \(k\in\mathbb Z\), and set
\[
\begin{aligned}
\mathcal B_j&=N^{-1}\bigl(j+[-1/2,1/2)^{45}\bigr),
&\mathcal I_k&=N\bigl(k+[-1/2,1/2)\bigr),\\
p_{jk}\rho_{jk}
&=\int_{\mathcal B_j}\int_{\mathcal I_k}
L_{y,z}\rho L_{y,z}\,dz\,dy,
&C_j&=j/N,\quad c_k=k/N.
\end{aligned}
\tag{6}
\]
The raw Gram center \(C_j\) is a symmetric matrix and need not be positive semidefinite. Retain all bins, omitting only zero probabilities from expressions involving a normalized branch. The actual \(p_{jk}\) stays fixed in every reference comparison below.

The commuting observables \((Q,F)\) have a joint spectral probability law in \(\rho\). Conditional on that law, the pointer values are \(y=Q+N^{-1}G_{45}\), \(z=F+NG_1\), with independent standard Gaussian noises. Integrating either pointer out reproduces the corresponding original one-instrument label marginal. Thus
\[
\begin{aligned}
\sum_{j,k}p_{jk}\langle N^2\|Q-C_j\|^2\rangle_{jk}
&\le\frac{225}{2},\\
\sum_{j,k}p_{jk}\langle N^2(Y-c_k)^2\rangle_{jk}
&\le\frac52,\\
\left\|\sum_{j,k}p_{jk}(\langle Q\rangle_{jk}-C_j)\right\|
&\le\frac{\sqrt{45}}{2N},\\
\left|\sum_{j,k}p_{jk}(\langle Y\rangle_{jk}-c_k)\right|
&\le\frac1{2N}.
\end{aligned}
\tag{7}
\]
These are exact actual-law estimates, with no replacement by a reference heat law. Their proof uses only the Gaussian pointer variances and deterministic rounding radii. The mean-bias bounds use zero mean noise before rounding.

Every positive-probability branch is even and physical. Its separate positive kinetic, quartic, and mass moments are finite, with finite averages, by (3), (5), and the preserved scalar multiplication moments. The absolute Yukawa moment and fourth radius moment are finite as well. In particular
\[
\begin{aligned}
\sum_{j,k}p_{jk}\langle H\rangle_{jk}&=E+w_{GF},\\
\sum_{j,k}p_{jk}\langle V,F\rangle_{jk}&=\langle V,F\rangle_\rho,\qquad
\sum_{j,k}p_{jk}\langle R^{2r}\rangle_{jk}
=\langle R^{2r}\rangle_\rho\quad(r=1,2),\\
\sum_{j,k}p_{jk}(\|C_j\|^2+c_k^2)&=O_{m,I}(1).
\end{aligned}
\tag{8}
\]
The last estimate follows from \(\langle\|Q\|^2\rangle=O(1)\), \(\langle F^2\rangle/N^4=O(1)\), and (7). The label marginal entropies are the completed finite \(O(\log N)\) Gram and Yukawa entropies. Subadditivity, first applied to finite coarse partitions and then refined, gives
\[
H_L:=H(J,K)\le H(J)+H(K)=O_{m,I}(1+\log N)<\infty.
\tag{9}
\]
No product law for \((J,K)\) is assumed.

## Global entropy and original-state budget

The branch energy bound gives finite branch entropy and a finite average by the physical Gibbs entropy-energy inequality. The forgotten state \(\bar\rho=\mathcal E_{GF}(\rho)\) has finite energy and entropy. Concavity applied to (2) gives a nonnegative forgotten entropy increase \(\Delta=S(\bar\rho)-S(\rho)\). The exact original Gibbs logarithm and the countable Holevo identity imply
\[
\begin{aligned}
0\le\Delta&\le\beta w_{GF},\\
\chi&:=S(\bar\rho)-\sum_{j,k}p_{jk}S(\rho_{jk})\in[0,H_L],\\
\delta S&:=\sum_{j,k}p_{jk}S(\rho_{jk})-S(\rho)
=\Delta-\chi\in[-H_L,\beta w_{GF}].
\end{aligned}
\tag{10}
\]
All entropies and signed differences in (10) are finite before subtraction. Consequently the new branches are near-optimal states for the original global Gibbs variational problem in the precise averaged sense
\[
\boxed{
\sum_{j,k}p_{jk}D(\rho_{jk}\Vert\rho)
=\beta w_{GF}-\delta S
\le\beta w_{GF}+H_L
=O_{m,I}(\sqrt N)+O_{m,I}(\log N).
}
\tag{11}
\]
After division by \(N^2-1\), the upper bounds form a summable rank sequence. This is the actual original-state budget; it has not been combined with another relative entropy through a triangle inequality.

## Joint pin and lattice record

Fix \(\kappa_G,\kappa_F>0\). For a symmetric source matrix \(S\) and scalar source coefficient \(u\), define centers and the positive joint pin
\[
\begin{aligned}
C_j(S)&=C_j-\frac{S}{2\kappa_G},
&c_k(u)&=c_k-\frac{u}{2\kappa_F},\\
U_{jk}(S,u)
&=\kappa_GN^2\|Q-C_j(S)\|^2
+\kappa_FN^2(Y-c_k(u))^2.
\end{aligned}
\tag{12}
\]
The centers in (12) use the fixed target strengths, including when both pins are multiplied by an auxiliary positive factor \(r\). On the full physical space set
\[
\begin{aligned}
\widetilde H_{jk,r}(S,u)&=H+rU_{jk}(S,u),\\
\widetilde Z_{jk,r}(S,u)&=
\operatorname{Tr}_{\rm phys}e^{-\beta\widetilde H_{jk,r}(S,u)},
&\widetilde\Gamma_{jk,r}(S,u)&=
 e^{-\beta\widetilde H_{jk,r}(S,u)}/\widetilde Z_{jk,r}(S,u),\\
\ell_r&=45\log\left(1+\sqrt{\frac\pi{\beta r\kappa_G}}\right)
+\log\left(1+\sqrt{\frac\pi{\beta r\kappa_F}}\right).
\end{aligned}
\tag{13}
\]
Both summands of the pin commute as multiplication operators, since the Gram multiplier is scalar. Applying the shifted Gaussian lattice bound in all forty-six coordinates and then physical Golden–Thompson gives
\[
0<\widetilde{\mathcal Z}_r(S,u)
:=\sum_{j,k}\widetilde Z_{jk,r}(S,u)
\le e^{\ell_r}Z.
\tag{14}
\]
The product lattice bound is an operator inequality obtained from their commuting joint spectral calculus. It does not presume a scalar fermionic heat kernel.

The common positive form domain is \(Q(H)\cap Q(R^4)\), with the notation \(Q(\cdot)\) here denoting a form domain. The Gram pin controls a strictly positive radial quartic at fixed label. The \(F^2\) pin is form bounded by \(H\) plus a scalar, since \(F^2\le(64d/m^2)H\) on the physical space. All positive \(r\) and bounded source parameters therefore have this same domain. Positive pin ordering gives finite heat trace at smaller positive inverse temperature, and finite Gibbs energy, entropy, and each pin expectation, before those states are used as trials.

Fix \(b_G,b_F\ge0\), and restrict to the convex source set
\(\|S\|\le b_G/N\), \(|u|\le b_F/N\).
Expanding (12) in the actual law and using (7) gives the uniform bound
\[
\begin{aligned}
\overline U(S,u)&:=\sum_{j,k}p_{jk}\langle U_{jk}(S,u)\rangle_{jk}
\le U_b,\\
U_b&=\frac{225}{2}\kappa_G+\frac52\kappa_F
+\frac{\sqrt{45}\,b_G+b_F}{2}
+\frac{b_G^2}{4\kappa_G}+\frac{b_F^2}{4\kappa_F}.
\end{aligned}
\tag{15}
\]
With the normalized positive-pin heat law \(\widetilde r_{jk}^{r,S,u}=\widetilde Z_{jk,r}(S,u)/\widetilde{\mathcal Z}_r(S,u)\), the exact recorded identity becomes
\[
\begin{aligned}
\mathfrak D_{r,S,u}
&:=D(p\Vert\widetilde r^{r,S,u})
+\sum_{j,k}p_{jk}D(\rho_{jk}\Vert\widetilde\Gamma_{jk,r}(S,u))\\
&=\log\frac{\widetilde{\mathcal Z}_r(S,u)}Z
+\beta\bigl(w_{GF}+r\overline U(S,u)\bigr)-\delta S-H_L\\
&\le\ell_r+\beta w_{GF}+\beta rU_b.
\end{aligned}
\tag{16}
\]
Before subtraction, the original branch trial lower bound and the upper bound \(\log\widetilde Z_{jk,r}\le\log Z\) make their logarithms absolutely summable against \(p_{jk}\); (8), (9), (15) supply the required energy and entropy means. The last sign follows from (10). In particular the complete initial joint record at \(S=u=0\), \(r=1\), costs \(O(\sqrt N)\), and its normalized allowance is summable.

## Two-source completion and true pin moment

The exact linear-source Hamiltonian is
\[
\begin{aligned}
K_{jk}(S,u)
&=H+U_{jk}(0,0)+N^2\operatorname{tr}(SQ)+uF\\
&=H+U_{jk}(S,u)+s_{jk}(S,u)I,\\
s_{jk}(S,u)
&=N^2\left[\operatorname{tr}(SC_j)+uc_k
-\frac{\|S\|^2}{4\kappa_G}-\frac{u^2}{4\kappa_F}\right].
\end{aligned}
\tag{17}
\]
Thus its genuine Gibbs state \(\Gamma_{jk}(S,u)\) is \(\widetilde\Gamma_{jk,1}(S,u)\), but its heat logarithm is
\(f_{jk}(S,u)=\log\widetilde Z_{jk,1}(S,u)-\beta s_{jk}(S,u)\).
Only the positive-pin total in (14) is normalized; the scalar in (17) is retained in every source derivative and finite relative-entropy identity.

Compare the strengths \(r=1/2\) and \(r=1\) at exactly the same translated centers. The finite reference trial and the two finite original-branch identities give
\[
\begin{aligned}
\frac\beta2\langle U_{jk}(S,u)\rangle_{\Gamma_{jk}(S,u)}
&\le\log\widetilde Z_{jk,1/2}(S,u)
-\log\widetilde Z_{jk,1}(S,u),\\
\sum_{j,k}p_{jk}\langle U_{jk}(S,u)\rangle_{\Gamma_{jk}(S,u)}
&\le\frac{2\ell_{1/2}}\beta+2w_{GF}+2\overline U(S,u)\\
&\le\frac{2\ell_{1/2}}\beta+2w_{GF}+2U_b
=:P_b=O_{m,I,\kappa_G,\kappa_F,b_G,b_F}(\sqrt N).
\end{aligned}
\tag{18}
\]
Both classical reference-label divergences and the original branch divergences are defined and finite. The upper bound discards only the relevant nonnegative terms from (16); it does not change the actual weights. Varying both positive pin strengths together controls their total, which controls each nonnegative summand.

## Covariance and finite reference step

For a fixed symmetric matrix \(A\) and real \(a\), put
\(G_{A,a}=N^2\operatorname{tr}(AQ)+aF\) and
\(\gamma_{A,a}=\|A\|^2/\kappa_G+a^2/\kappa_F\).
The commuting joint spectral calculus and weighted Cauchy–Schwarz give
\[
\begin{aligned}
\left[G_{A,a}-N^2\bigl(\operatorname{tr}(AC_j(S))+ac_k(u)\bigr)\right]^2
&\le N^2\gamma_{A,a}U_{jk}(S,u),\\
\sum_{j,k}p_{jk}
\operatorname{Cov}_{\rm KM,\Gamma_{jk}(S,u)}(G_{A,a},G_{A,a})
&\le N^2\gamma_{A,a}P_b.
\end{aligned}
\tag{19}
\]
Centering is inside each true full physical reference. In particular either a Gram source or the Yukawa source has the proved allowance \(O(N^{5/2})\) throughout the joint band. The earlier \(O(N^2)\) Gram estimate is not inferred for these different joint references.

The countable source derivatives have a common dominator. On a slightly larger source rectangle, writing \(E_{jk}=\langle H\rangle_{jk}\) and \(U^0_{jk}=\langle U_{jk}(0,0)\rangle_{jk}\), inverse-temperature convexity and the original branch trial give
\[
\begin{aligned}
\langle H+U_{jk}(S,u)\rangle_{\Gamma_{jk}(S,u)}
&\le M_{jk},\\
M_{jk}&=\frac2\beta[\log Z(\beta/2)]_+
+2E_{jk}+4U^0_{jk}
+\frac{(b_G')^2}{\kappa_G}
+\frac{(b_F')^2}{\kappa_F},
\qquad \sum_{j,k}p_{jk}M_{jk}<\infty.
\end{aligned}
\tag{20}
\]
Here the inequality \(U_{jk}(S,u)\le2U_{jk}(0,0)+(b_G')^2/(2\kappa_G)+(b_F')^2/(2\kappa_F)\) was used. Equations (19)–(20), together with the finite joint center second moment, dominate the squared source insertion and its mean. They also dominate the absolute source heat logarithm, with the scalar in (17) retained. The common-domain Duhamel proof at fixed label and dominated summation therefore make \(\Phi(S,u)=\sum p_{jk}f_{jk}(S,u)\) twice continuously differentiable on this finite-dimensional parameter set; its Hessian in direction \((A,a)\) is \(\beta^2\) times the averaged covariance in (19).

For two parameters \(\zeta_i=(S_i,u_i)\) in the band, write \(\Delta S=S_1-S_0\), \(\Delta u=u_1-u_0\), and use the same actual-label records
\(\Pi_\zeta=\bigoplus_{j,k}p_{jk}\Gamma_{jk}(\zeta)\).
The fixed-label Gibbs identity and the integral Hessian remainder on their straight segment prove, in both directions,
\[
\boxed{
D(\Pi_{\zeta_0}\Vert\Pi_{\zeta_1}),\,
D(\Pi_{\zeta_1}\Vert\Pi_{\zeta_0})
\le\frac{\beta^2N^2P_b}{2}
\left(\frac{\|\Delta S\|^2}{\kappa_G}
+\frac{(\Delta u)^2}{\kappa_F}\right).
}
\tag{21}
\]
For steps of size \(O(1/N)\) in these sources the right side is \(O(\sqrt N)\). Its normalization by either \(N^2-1\) or the adjacent corner dimension \(N(N-2)\), \(N\ge3\), is \(O(N^{-3/2})\), a summable sequence.

## Rank-interface boundary

Equations (11), (16), and (21) are separate, fully recorded global statements: the actual branches' original Gibbs variational budget, their true joint-pin record cost, and the reference source-step cost. They must be used in an exact accounting identity, not added by a relative-entropy triangle inequality. The initial joint-pin record can be passed through any common physical channel by data processing while retaining its true processed reference.

The spectral Yukawa channel is not established to factor across a fixed corner/boundary cut or to commute with the individual corner charge projectors. Consequently this calculation supplies no sign or smallness bound for an individual reduced corner entropy change, and it does not identify the new joint branch charge law with the old one. The direct arbitrary-physical-state rank identity can use these new branches only while retaining their own charged heat, carrier, entropy correction, and conditional boundary terms. That separate exact rank accounting is assigned to the companion interface check; no conclusion about the original thermal limit is made here.

Final scoped checks passed for consecutive equation tags, all local links, mathematical delimiters, environment balance, whitespace, control characters, and the file diff. The complete independent check was also read back. This joint-instrument result is complete; no earlier frozen source, canonical record, or commit was changed.
