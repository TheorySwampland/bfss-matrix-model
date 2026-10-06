# Weak Gram canonical comparison

The decaying Gram strength preserves the canonical corner replacement. At zero source its actual Gram corner-pin mean is \(O_k(N^{-\delta})\), while the complete corner pin has bounded mean. On the stated source band the complete mean is \(O_k(1+N^\delta)\). Their normalized upper allowances are respectively \(O_k(N^{-2})\) and \(O_k(N^{-2+\delta})\), both summable. No matching of Gram strengths is needed for these statements.

If the rank-\(n\) strength \(\kappa_G(n)\) is desired at the inherited centers, it can be inserted directly in the same charged comparison. Alternatively, for every sufficiently large corner rank, it exceeds the inherited strength and admits a positive matching correction of order \(O_k(N^{-1-\delta})\) at zero source or \(O_k(N^{-1+\delta})\) on the source band, before normalization. Every comparison below changes its heat logarithm together with its relative entropy.

The complete [task](weak-gram-joint-transport-task18.md), [entry](../ENTRY.md), and [problem](../input/problem.md) were read. The frozen [joint comparison](../work/joint-pinned-rank-comparison.md), [canonical transport](../work/joint-yukawa-corner-transport.md), and detailed [reference accounting](joint-yukawa-reference18.md) supply the actual ensemble and finite-charge interface. The complete [new Yukawa variance proof](joint-yukawa-rank-one-bound18.md) was read, including all 34 equations; its all-rank bound is used explicitly below. The canonical analysis here does not use the old unproved four-fermion premise.

## Actual pin mean

Fix \(m>0\), \(\beta\in I\Subset(0,\infty)\), \(\kappa_0,\kappa_F>0\), \(0<\delta\le1/2\), and \(N>n\ge2\). The endpoint is included by the same estimates below. Keep the original complete instrument, all probabilities \(p_\xi\), and all branches \(\sigma_\xi\) unchanged. Put
\[
\begin{gathered}
d=N^2-1,\quad d_n=n^2-1,\quad k=N-n,\quad
x=n/N,\quad\alpha=d_n/d,\quad a=\alpha x,\quad c_G=\alpha/x^2\in[3/4,1],\\
g_N=\kappa_G(N)=\kappa_0N^{-\delta},\qquad
C_\xi(z)=C_j-\frac{S}{2g_N},\qquad
c_\xi(z)=c_r-\frac{u}{2\kappa_F},\qquad z=(S,u),\\
\|S\|\le b_G/N,\qquad |u|\le b_F/N .
\end{gathered}
\tag{1}
\]
Here \(S\) is real symmetric, \(u\) is real, and \(b_G,b_F\ge0\) are fixed. Constants may depend on these parameters and the fixed mass and temperature band, but not on \(N,n\) unless a fixed \(k\) is indicated. Write bars for the unchanged actual ensemble mean. The input bounds are
\[
\begin{gathered}
\langle R^2\rangle_\rho\le C_RN,\qquad
\langle(\operatorname{tr}Q)^2\rangle_\rho=\langle R^4\rangle_\rho/N^2\le C_4,\\
0\le B_F(N,n)\le\frac{C_Y\kappa_F}{N}\langle R^2\rangle_\rho
\le C_Y\kappa_F C_R,\qquad C_Y=\frac{16\cdot213888}{9}.
\end{gathered}
\tag{2}
\]
The last bound is equation (34) of the new variance proof. It holds uniformly for every \(N>n\ge2\) on the actual joint ensemble. It uses preservation of the radius mean, not preservation of the Yukawa variance.

Define \(U_{G,\xi}(z)=g_NN^2\|Q-C_\xi(z)\|^2\) and \(U_{F,\xi}(z)=\kappa_F(F-N^2c_\xi(z))^2/N^2\). Expanding the two squares and using the unchanged instrument's mean-bias bounds gives the explicit estimates
\[
\begin{aligned}
\overline U_G(z)&\le A_G(N):=\frac{225}{2}g_N+\frac{\sqrt{45}\,b_G}{2}+\frac{b_G^2}{4g_N},\\
\overline U_F(z)&\le A_F:=\frac52\kappa_F+\frac{b_F}{2}+\frac{b_F^2}{4\kappa_F}.
\end{aligned}
\tag{3}
\]
In particular the zero-source bounds are \(225g_N/2\) and \(5\kappa_F/2\). The \(N^\delta\) term in (3) is displayed rather than absorbed into a fixed-strength constant.

In the undilated variables the two retained corner pins are \(U^I_{A,G,\xi}(z)=g_NN^2\|Q_A-\alpha C_\xi(z)\|^2/\alpha\) and \(U^I_{A,F,\xi}(z)=\kappa_F(F_A-aN^2c_\xi(z))^2/(N^2a)\). Their naturally conjugated versions have the same expectations on \(\mu_\xi\). The full Gram separation cost and the exact retained-corner identities are
\[
\begin{gathered}
B_G(N,n)\le32g_N\frac{n-n^{-1}}{1+x}\langle(\operatorname{tr}Q)^2\rangle_\rho,\\
\overline U^I_{A,G}(z)=\alpha\overline U_G(z)+(1-\alpha)B_G,\qquad
\overline U^I_{A,F}(z)=a\overline U_F(z)+(1-a)B_F .
\end{gathered}
\tag{4}
\]
The superscript \(I\) means the inherited canonical strength. The center-independent separation forms are unchanged except for their explicit strength coefficients. For every branch, Haar averaging kills the centered Gram cross term and the anticommutator of \(F_A-aF\) with the invariant \(F-N^2c_\xi(z)\). This proves (4) without commuting the two Yukawa pieces or changing the branch's charge law.

Since \((1-\alpha)(n-n^{-1})/(1+x)=k\alpha/x\) and \(\alpha/x<1\), equations (2)–(4) prove the finite-rank estimates
\[
\begin{aligned}
\overline U^I_{A,G}(z)
&\le\alpha A_G(N)+32g_Nk\alpha C_4/x,\\
\overline U^I_{A,F}(z)
&\le aA_F+(1-a)C_Y\kappa_F C_R,\\
\overline U^I_{A,G}(0)&\le g_N(225/2+32kC_4)=O_k(N^{-\delta}),\\
\overline U^I_A(0)&=O_k(1),\qquad
\sup_{z\text{ in the band}}\overline U^I_A(z)=O_k(1+N^\delta).
\end{aligned}
\tag{5}
\]
The last two estimates concern the sum of both corner pins. Their dependence on the rank follows from explicit formulas and does not invoke a theorem with an unspecified rank-dependent constant.

## Canonical reference

Let \(\mu_\xi=U_x\sigma_\xi U_x^*\) be the natural corner dilation, with \(Q_n=x^{-2}Q_A\) and \(F_n=x^{-1/2}F_A\). The inherited joint corner pin is exactly
\[
U^I_{\xi}(z)=
\frac{g_N}{c_G}\,n^2\|Q_n-c_GC_\xi(z)\|^2
+\frac{\kappa_F}{c_G}\,n^2
\left(\frac{F_n}{n^2}-c_G\sqrt x\,c_\xi(z)\right)^2.
\tag{6}
\]
The inherited Gram strength remains strictly positive at each finite rank, even though it tends to zero with \(N\). Its Hamiltonian form domain remains \(\mathcal Q(H_{n,m})\cap\mathcal Q(R_n^4)\) on each charge sector. Domain equivalence constants are allowed to depend on the finite ranks and strengths; no uniform coercivity as \(N\to\infty\) is needed for this construction.

Indeed the positive Gram pin controls \(R_n^4\) up to a finite center-dependent constant. The ambient lower bound \(H_{n,m}\ge T_n+V_n+M_n/2-C_n\), \(C_n=32d_n/m^2\), gives \(F_n^2\le(128d_n/m^2)(H_{n,m}+C_n)\). Thus the Yukawa square adds no further form-domain condition. Closed form sums, compact embedding, and min–max give faithful finite canonical Gibbs states \(\Gamma^I_{\lambda,\xi}(z)\), multiplicity heat traces \(Z^I_{\lambda,\xi}(z)\), and singlet heat traces \(0<Z^I_{s,\xi}(z)\le Z_n^s\).

The finite-sum justifications of the reference accounting remain valid with the explicit new constants. Actual corner energy has finite mean, and (5) bounds the added mean. Fresh actual sector trials and the ambient heat upper bound therefore control both tails of the charged heat logarithms. For singlet logs, the invariant Gaussian trial still applies: both coefficients in (6) are uniformly bounded above, and
\(\|C_\xi(z)-C_j\|\le b_GN^{\delta-1}/(2\kappa_0)\).
The translated center second moments are consequently uniformly bounded on the band. In particular, at every fixed rank and source,
\[
\begin{gathered}
\sum_{\xi,\lambda}p_\xi s_{\xi\lambda}|\log Z^I_{\lambda,\xi}(z)|<\infty,\\
-\log Z^I_{s,\xi}(z)
\le Cn^2\bigl(1+\|C_\xi(z)\|^2+c_\xi(z)^2\bigr),\qquad
\sum_\xi p_\xi|\log Z^I_{s,\xi}(z)|<\infty .
\end{gathered}
\tag{7}
\]
The constant in the singlet trial can be chosen uniformly on the displayed bands. No lower bound uniform in rank on \(g_N\) is used.

Keep exactly the actual probabilities \(s_{\xi\lambda}\), carrier pairs, conditional boundary states, and charge coherence. Let \(R_{\theta,\xi}=(1-\theta)R_{{\rm sec},\xi}+\theta R_{{\rm joint},\xi}\), with fixed \(0\le\theta\le1\), and define
\[
\begin{gathered}
\mathcal C_{\theta,\xi}
=\sum_\lambda s_{\xi\lambda}
(\log Z_\lambda-\log d_\lambda-\log Z_n^s)
+2(1-\theta)L_\xi-R_{\theta,\xi}-\theta H(s_{\xi\cdot}),\\
\mathcal C^I_{\theta,\xi}(z)
=\sum_\lambda s_{\xi\lambda}
(\log Z^I_{\lambda,\xi}(z)-\log d_\lambda-\log Z^I_{s,\xi}(z))
+2(1-\theta)L_\xi-R^I_{\theta,\xi}(z)-\theta H(s_{\xi\cdot}).
\end{gathered}
\tag{8}
\]
The new relative entropies change only the canonical corner Gibbs factor inside the actual-sector and actual-boundary comparison references. Faithful corner factors and the fixed actual boundary supports give support inclusion. The known actual entropy means and (7) make the cross entropies finite before subtraction. Both relative-entropy changes are
\[
R^I_{\bullet,\xi}(z)-R_{\bullet,\xi}
=\beta\langle U^I_\xi(z)\rangle_{\mu_{A,\xi}}
+\sum_\lambda s_{\xi\lambda}
\log\frac{Z^I_{\lambda,\xi}(z)}{Z_\lambda},
\qquad \bullet\in\{\mathrm{sec},\mathrm{joint}\}.
\tag{9}
\]
Changing heat and relative entropy together cancels the charged ratios. Hence
\[
\begin{gathered}
\mathcal C_{\theta,\xi}
=\mathcal C^I_{\theta,\xi}(z)
+\beta\langle U^I_\xi(z)\rangle_{\mu_{A,\xi}}
+\log\frac{Z^I_{s,\xi}(z)}{Z_n^s}
\le\mathcal C^I_{\theta,\xi}(z)+\beta\langle U^I_\xi(z)\rangle_{\mu_{A,\xi}},\\
\frac{\beta\overline U^I_A(0)}{d_n}=O_k(N^{-2}),\qquad
\sup_z\frac{\beta\overline U^I_A(z)}{d_n}=O_k(N^{-2+\delta}).
\end{gathered}
\tag{10}
\]
Both normalized allowances are summable over \(N\ge k+2\). This proves the retained-corner assertion with the inherited strength, with no matching comparison and no additional use of a full-reference record budget. The singlet heat correction is nonpositive; an equally small absolute bound on it is not asserted.

## Optional strength matching

At the same inherited centers, replace only the Gram coefficient \(g_N/c_G\) by \(g_n=\kappa_0n^{-\delta}\), retaining the Yukawa part of (6). Denote this target pin and its comparison objects by \(T\). Its exact strength ratio is
\[
\frac{g_N/c_G}{g_n}=\frac{x^\delta}{c_G},\qquad
t_{N,n}:=\frac{g_n}{g_N/c_G}=c_Gx^{-\delta},\qquad
U^T_\xi(z)=t_{N,n}U^I_{A,G,\xi}(z)+U^I_{A,F,\xi}(z).
\tag{11}
\]
This matches a strength at fixed inherited centers. It does not replace those centers by rank-\(n\) instrument bins or change the actual label law into a new instrument law. Such a different comparison is not part of (11).

Both target strengths are positive, and the same domain, heat, Gaussian-trial, and actual-sector arguments prove all target logarithms and cross entropies finite. Subtracting the two finite canonical identities gives
\[
\begin{gathered}
R^T_{\bullet,\xi}(z)-R^I_{\bullet,\xi}(z)
=\beta(t_{N,n}-1)\langle U^I_{A,G,\xi}(z)\rangle_{\mu_{A,\xi}}
+\sum_\lambda s_{\xi\lambda}\log\frac{Z^T_{\lambda,\xi}(z)}{Z^I_{\lambda,\xi}(z)},\\
\mathcal C^I_{\theta,\xi}(z)
=\mathcal C^T_{\theta,\xi}(z)
+\beta(t_{N,n}-1)\langle U^I_{A,G,\xi}(z)\rangle_{\mu_{A,\xi}}
+\log\frac{Z^T_{s,\xi}(z)}{Z^I_{s,\xi}(z)} .
\end{gathered}
\tag{12}
\]
Here \(\bullet\) is either sector or joint. The last heat logarithm is retained; a small coefficient mismatch by itself does not bound its absolute value.

The sign of \(t_{N,n}-1\) need not be the same at all small rank pairs. It has a useful uniform eventual sign. Since \(c_G=(1-n^{-2})/(1-N^{-2})\),
\[
\begin{gathered}
-\log c_G=\int_n^N\frac{2\,ds}{s(s^2-1)}
\le\frac{2}{n^2-1}\log(N/n),\\
\delta\ge\frac{2}{n^2-1}\quad\Longrightarrow\quad
c_G\ge x^\delta,\qquad
1\le t_{N,n}\le x^{-\delta}.
\end{gathered}
\tag{13}
\]
Thus every \(n\ge\lceil\sqrt{1+2/\delta}\rceil\) has \(U^T_\xi(z)\ge U^I_\xi(z)\) as a multiplication form. Min–max makes the final heat term in (12) nonpositive. For fixed deletion, this excludes only finitely many ranks.

When also \(n\ge N/2\), the mean-value estimate gives \(0\le t_{N,n}-1\le\delta 2^{\delta+1}k/N\). Averaging (12) therefore yields the explicit valid matching upper allowance
\[
\begin{gathered}
\overline{\mathcal C}^I_\theta(z)
\le\overline{\mathcal C}^T_\theta(z)
+\beta(t_{N,n}-1)\overline U^I_{A,G}(z),\\
\beta(t_{N,n}-1)\overline U^I_{A,G}(0)=O_k(N^{-1-\delta}),\qquad
\sup_z\beta(t_{N,n}-1)\overline U^I_{A,G}(z)=O_k(N^{-1+\delta}).
\end{gathered}
\tag{14}
\]
After division by \(d_n\), these costs are \(O_k(N^{-3-\delta})\) and \(O_k(N^{-3+\delta})\), respectively. Equation (14) is an eventual one-sided comparison, not an all-rank absolute heat estimate.

If a target-strength result is wanted at every rank without checking the sign in (13), apply the unpinned-to-canonical identity directly to \(U^T\):
\[
\begin{gathered}
\mathcal C_{\theta,\xi}
=\mathcal C^T_{\theta,\xi}(z)
+\beta\langle U^T_\xi(z)\rangle_{\mu_{A,\xi}}
+\log\frac{Z^T_{s,\xi}(z)}{Z_n^s}
\le\mathcal C^T_{\theta,\xi}(z)+\beta\langle U^T_\xi(z)\rangle_{\mu_{A,\xi}},\\
\overline U^T_A(z)
=t_{N,n}\overline U^I_{A,G}(z)+\overline U^I_{A,F}(z).
\end{gathered}
\tag{15}
\]
The second line and (5) are explicit finite-rank bounds. For fixed \(k\), \(t_{N,n}\to1\), so the same zero-source and source-band normalized orders in (10) follow. This direct alternative avoids a sign-dependent matching step, and includes the finite prefix. The energy-allowance change \((t_{N,n}-1)\overline U^I_{A,G}\) must not be promoted to an absolute bound on the difference of the complete charged expressions.

## Source and scope

Let \(\Gamma_{\xi,z}\) be the normalized Gibbs state of the original full-rank linear-source Hamiltonian appearing below, and put \(U_\xi(0)=U_{G,\xi}(0)+U_{F,\xi}(0)\). The source-inclusive scalar of that original joint family is now
\[
\begin{gathered}
s_\xi(S,u)=N^2\left[
\operatorname{tr}(SC_j)+uc_r-\frac{\|S\|^2}{4g_N}-\frac{u^2}{4\kappa_F}
\right],\\
\Psi(z)=\sum_\xi p_\xi\log\operatorname{Tr}_{\rm phys}
e^{-\beta[H+U_\xi(0)+N^2\operatorname{tr}(SQ)+uF]},\\
\sum_\xi p_\xi D(\Gamma_{\xi,z_0}\Vert\Gamma_{\xi,z_1})
=\Psi(z_1)-\Psi(z_0)-D\Psi(z_0)[z_1-z_0].
\end{gathered}
\tag{16}
\]
The Gram completion term has size at most \(b_G^2N^\delta/(4\kappa_0)\) on the band. It is part of \(\Psi\) and its derivatives. The finite source identity is inherited at each finite positive strength using the explicit larger-band dominators of the joint theorem; it never drops the first-order derivative. Equation (16) concerns the original true-pin family; its source-divergence estimate is not transferred to a different reference family.

The complete seven-equation [direct centered-source calculation](weak-gram-source-root18.md) was independently checked. It separately treats either chosen full-rank family: if its translated original-pin mean is bounded by \(P\), then \(D\le2\beta N\sqrt{P A_\Delta}+\beta N^2A_\Delta/4\), where \(A_\Delta=\|\Delta S\|^2/g_N+(\Delta u)^2/\kappa_F\). For the separated family, the two-strength argument gives \(P^{\rm sep}\le P_b+2(B_G+B_F)\); its countable first-derivative dominator is the original \(M_\xi\) plus \(2\langle V_G+V_F\rangle_{\sigma_\xi}\). Thus the direct finite-segment bound is \(O(\sqrt N+N^\delta)\), whereas the separated quadratic Hessian allowance alone is only \(O(N)\). For the original family the direct bound is \(O(N^{1/4+\delta/2}+N^\delta)\). These estimates hold also at \(\delta=1/2\), when both are \(O(\sqrt N)\). They retain the source scalar and first-order heat term and do not use a relative-entropy triangle. This separate full-rank result does not identify a true reference marginal with the canonical corner reference.

The canonical interface itself has no step requiring a positive lower bound on the Gram strength uniform in rank. It needs finite-rank positivity for the domain and heat construction, upper bounds for the singlet trial, and the explicit actual mean bounds above. Those all hold. Matching to \(\kappa_G(n)\) is optional for the retained comparison and has the exact controlled version (12)–(15) if needed. At \(\delta=1/2\), the canonical source-band allowance in (10) is \(O_k(N^{-3/2})\), while the optional matching allowance in (14) is \(O_k(N^{-5/2})\) after normalization.

The new all-rank Yukawa bound removes the former fermionic moment premise for these upper allowances. The full scalar separation still has its explicit factor \(g_N\), giving \(B_G=O(N^{1-\delta})\) from (4) and the existing fourth-radius moment; no new single-trace moment is inferred. These are statements about auxiliary reference costs. The full mixed Yukawa remainder, original interactions, and full singlet constraint remain. The true boundary modular, charged heat and carrier, interaction, overlap, and first-order pressure terms still require a combined estimate. Neither the canonical replacement nor strength matching proves the full pressure limit or the specified low-temperature coefficient.
