# Pinned susceptibility pointwise response

The complete entry, problem, [susceptibility task](pinned-susceptibility-task18.md), completed [Yukawa removal calculation](pinned-cross-operator-response18.md), and [thermal fluctuation subcheck](pinned-yukawa-fluctuation-subcheck18.md) were read. This branch owns only this message. The actual Gaussian label law \(p_j\) is held fixed in every parameter variation below.

The new bound controls the pin energy of the genuine pinned references themselves at the original coefficient \(\lambda=1\). It is \(O(N^2/n^2)\), sharper than a generic \(O(N^2)\) reference-energy bound, and becomes \(O(1)\) at resolution \(1/N\). This transfers narrow Gram localization to the references in their actual-label average. The CAR square still contains a connected four-fermion contribution; controlling the scalar contraction alone does not prove the sought \(O(N^2)\) Yukawa susceptibility.

## Reference pin energy

Write \(H=H_{N,m}\), \(\rho=e^{-\beta H}/Z\), and \(V_j=N^2\|Q-C_j\|^2\), so the established pin is \(U_j=\kappa V_j\). For \(a>0\), set

\[
f_j(a)=\log\operatorname{Tr}_{\mathrm{phys}}e^{-\beta(H+aV_j)},\qquad
\Gamma_{j,a}=e^{-\beta(H+aV_j)-f_j(a)}.
\]

Gibbs variation with the physical trial \(\Gamma_{j,\kappa}\), or convexity in \(a\), gives

\[
\kappa\langle V_j\rangle_{\Gamma_{j,\kappa}}
\le\frac2\beta\{f_j(\kappa/2)-f_j(\kappa)\}.
\tag{1}
\]

The countable log-sum variational inequality, followed by the completed lattice Golden–Thompson bound, gives

\[
\sum_jp_jf_j(\kappa/2)
\le\log\sum_j e^{f_j(\kappa/2)}-H(p)
\le\log Z+\log C_{\mathrm{lat}}(\kappa/2)-H(p).
\tag{2}
\]

For the lower endpoint value, use each original Gaussian branch as a physical Gibbs trial:

\[
\begin{aligned}
\sum_jp_j f_j(\kappa)
&\ge\sum_jp_jS(\rho_j)
-\beta\sum_jp_j\langle H+\kappa V_j\rangle_{\rho_j}\\
&=\log Z+\delta S_N-\beta(e_\epsilon+\overline U).
\end{aligned}
\tag{3}
\]

The completed instrument gives \(H(p)+\delta S_N\ge0\). Therefore (1)–(3) imply the quantitative reference bound

\[
\boxed{
\sum_jp_j\langle U_j\rangle_{\Gamma_{j,\kappa}}
\le
\frac2\beta\log C_{\mathrm{lat}}(\kappa/2)
+2e_\epsilon+2\overline U.
}
\tag{4}
\]

At \(\epsilon=1/n\), \(N>n\), the right side is \(O_{m,I,\kappa}(N^2/n^2)\). In particular

\[
\sum_jp_j
\langle\|Q-C_j\|^2\rangle_{\Gamma_{j,\kappa}}
\le\frac{C_{m,I,\kappa}}{n^2}.
\tag{5}
\]

This is a genuine-reference statement at the original physical Yukawa coefficient, with the original \(p_j\), rather than an assertion about a newly chosen reference-label law. Each reference pin moment is finite before (1): the positive pin form and a Gibbs heat trace at \(\beta/2\) control it. Both positive pin strengths have the same closed form domain. The original-branch Gibbs lower bound and the center-independent heat upper bound make \(p_jf_j(a)\) absolutely summable for each strength used. Equation (2) is the ordinary countable relative-entropy inequality for \(p_j\) and the normalized weights \(e^{f_j(\kappa/2)}\); its terms are finite by those bounds and finite \(H(p)\). Thus no unbounded-moment transfer from a relative-entropy inequality is assumed.

## CAR square

Use the completed real skew one-particle matrix \(M(X)\), with
\(F=(i/2)\psi^{\mathsf T}M\psi\),
\(\{\psi_a,\psi_b\}=\delta_{ab}\), and
\(\|M(X)\|_{\mathrm{HS}}^2=32NR^2\).
Direct Clifford multiplication gives the exact identity

\[
\begin{aligned}
F(X)^2
={}&4NR^2I+\mathcal F_4(X),\\
\mathcal F_4(X)
={}&-2\sum_{a<b<c<d}
\bigl(M_{ab}M_{cd}-M_{ac}M_{bd}+M_{ad}M_{bc}\bigr)
\psi_a\psi_b\psi_c\psi_d.
\end{aligned}
\tag{6}
\]

Terms sharing exactly one Clifford index cancel in the anticommutator; identical pairs give the scalar \(\|M\|_{\mathrm{HS}}^2/8\). The parent independently checked this coefficient and the disjoint-pair Pfaffian signs.

The established CAR norm instead gives the unconditional multiplication bound

\[
F^2\le32Nd\,R^2I,\qquad d=N^2-1.
\tag{7}
\]

Thus an actual-label-averaged radius bound of order \(N\) gives an upper covariance of order \(N^4\), not \(N^2\):

\[
\sum_jp_j\operatorname{Cov}_{\mathrm{KM},\Gamma_j}(F,F)
\le\sum_jp_j\operatorname{Var}_{\Gamma_j}(F)
\le32Nd\sum_jp_j\langle R^2\rangle_{\Gamma_j}.
\tag{8}
\]

The scalar contraction in (6) is only \(4N\langle R^2\rangle=O(N^2)\). The difference
\(\langle\mathcal F_4\rangle-\langle F\rangle^2\)
must still be controlled; Gram localization does not algebraically remove it.

## Coefficient interval

For \(|\lambda|\le L<\infty\), including \(L>1\), the elementary Yukawa bound gives a common coercive inequality

\[
H_{j,\lambda}
=T+V+M+\lambda F+U_j
\ge T+V+\tfrac12M+U_j-\frac{32L^2d}{m^2}.
\tag{9}
\]

The original branch remains a finite-energy physical trial at every such coefficient. A heat comparison at \(\beta/2\), the branch trial lower bound for the partition function at \(\beta\), and the fixed original average moments give

\[
\sup_{|\lambda|\le L}
\sum_jp_j
\langle T+V+\tfrac12M+U_j\rangle_{\Gamma_{j,\lambda}}
\le C_{m,I,\kappa,L}N^2.
\tag{10}
\]

Here is a summable dominating bound proving (10). Put \(K_L=32L^2/m^2\), and choose a finite constant \(C_{\mathrm{heat},L}\) such that the oscillator consequence of (9) gives \(\log Z_{j,\lambda}(\beta/2)\le C_{\mathrm{heat},L}d\), uniformly in \(j\), \(|\lambda|\le L\), and the stated temperature interval. Let \(E_j^{\mathrm{pin}}=\langle H+U_j\rangle_{\rho_j}\), \(F_j^{\mathrm{abs}}=\langle|F|\rangle_{\rho_j}\), and define

\[
A_j=
\left(\frac{2C_{\mathrm{heat},L}}{\beta_-}+K_L\right)d
+2E_j^{\mathrm{pin}}+2(L+1)F_j^{\mathrm{abs}}.
\tag{11}
\]

Convexity in inverse temperature and the original branch trial give
\(\langle H_{j,\lambda}\rangle_{\Gamma_{j,\lambda}}
\le2C_{\mathrm{heat},L}d/\beta_-+2E_j^{\mathrm{pin}}+2(L+1)F_j^{\mathrm{abs}}\).
Combining with (9) proves

\[
\begin{gathered}
\sup_{|\lambda|\le L}
\langle T+V+\tfrac12M+U_j\rangle_{\Gamma_{j,\lambda}}\le A_j,
\qquad
\sum_jp_jA_j\le C_{m,I,\kappa,L}N^2,\\
\sup_{|\lambda|\le L}
\langle R^2\rangle_{\Gamma_{j,\lambda}}
\le\frac{4A_j}{Nm^2},
\qquad
\sup_{|\lambda|\le L}
\langle F^2\rangle_{\Gamma_{j,\lambda}}
\le\frac{128d}{m^2}A_j.
\end{gathered}
\tag{12}
\]

The bound on the average uses only the fixed original moments, exact IMS increase, and original pin energy; it holds at either resolution \(1/n\) or \(1/N\). It supplies an explicit summable dominator for the absolute first Yukawa moment and for its second moment throughout the coefficient interval. The completed fixed-rank common-form-domain Duhamel argument therefore also permits countable differentiation of the weighted free energy twice. In particular,

\[
\sup_{|\lambda|\le L}
\sum_jp_j\operatorname{Cov}_{\mathrm{KM},\Gamma_{j,\lambda}}(F,F)
\le\frac{128d}{m^2}\sum_jp_jA_j
\le C_{m,I,\kappa,L}N^4.
\tag{13}
\]

This does not use physical massless positivity when \(|\lambda|>1\). The common lower shift in (9) is retained throughout.

## Fine Gram control

At the fine resolution \(\epsilon=1/N\), the exact IMS bound is \(e_{1/N}\le5C_R/2\), the original pin mean is at most \(225\kappa/2\), and \(\log C_{\mathrm{lat}}(\kappa/2)\) is bounded independently of rank. Thus the right side of (4) is a constant \(B_\kappa=O_{m,I,\kappa}(1)\).

For any fixed real symmetric flavor matrix \(A\), write \(G_A=N^2\operatorname{tr}(AQ)\). The scalar \(N^2\operatorname{tr}(AC_j)\) can be subtracted inside the variance, so (4) gives the actual-reference upper susceptibility

\[
\boxed{
\sum_jp_j\operatorname{Cov}_{\mathrm{KM},\Gamma_{j,\kappa}}(G_A,G_A)
\le\frac{B_\kappa}{\kappa}N^2\|A\|_{\mathrm F}^2.
}
\tag{14}
\]

This is an \(O(N^2)\) estimate for a Gram-quadratic source, not for \(F\). At the coarser resolution \(1/n\), the same argument instead gives \(O(N^4/n^2)\). Fine resolution also changes the countable record entropy to \(O(\log N)\); no previously proved all-rank entropy error involving \(\log n\) is silently reused with this finer instrument.

The raw center has \(\|\mathbb E C_J-\langle Q\rangle_\rho\|_{\mathrm F}\le\sqrt{45}\epsilon/2\): its difference from the continuous pointer is bounded by the cube radius, and the Gaussian pointer noise has zero mean. Cauchy–Schwarz and (4) then give

\[
\left|
\sum_jp_j\langle\operatorname{tr}Q\rangle_{\Gamma_{j,\kappa}}
-\langle\operatorname{tr}Q\rangle_\rho
\right|
\le
3\sqrt{\frac{B_\kappa}{\kappa N^2}}
+\frac{3\sqrt{45}}{2N}
\quad(\epsilon=1/N).
\tag{15}
\]

The same estimate at resolution \(1/n\) is \(O(1/n)\), with the corresponding right side of (4). Thus the scalar contraction in (6), averaged at fine resolution, equals \(4N^2\langle\operatorname{tr}Q\rangle_\rho+O(N)\). This precise localization still leaves
\(\sum_jp_j[\langle\mathcal F_4\rangle_{\Gamma_j}-\langle F\rangle_{\Gamma_j}^2]\)
unestimated on the \(N^2\) scale. It cannot be dropped merely because its bosonic Gram coefficient is pinned.

## Moving the Yukawa coefficient

The narrow reference pin bound has an explicit extension that keeps the actual law fixed. Let \(H_\lambda=T+V+M+\lambda F\), \(\rho_\lambda=e^{-\beta H_\lambda}/Z_N(\lambda)\), and \(\rho=\rho_1\). The lattice trace upper bound and original-branch trial in (2)–(3), now at coefficient \(\lambda\), differ by the additional term

\[
D(\rho_1\Vert\rho_\lambda)
=\log\frac{Z_N(\lambda)}{Z_N(1)}
+\beta(\lambda-1)\langle F\rangle_{\rho_1}.
\tag{16}
\]

Consequently, for every fixed compact coefficient interval,

\[
\boxed{
\sum_jp_j\langle U_j\rangle_{\Gamma_{j,\lambda}}
\le
\frac2\beta\left[
\log C_{\mathrm{lat}}(\kappa/2)
+D(\rho_1\Vert\rho_\lambda)
\right]
+2e_\epsilon+2\overline U.
}
\tag{17}
\]

Every partition sum and weighted logarithm is finite by (9)–(12) and the same original-branch lower bound. The unpinned family satisfies the same first-moment estimates with \(U=0\), so \(D(\rho_1\Vert\rho_\lambda)\le C_{m,I,L}|\lambda-1|N^2\). This yields \(O(N^{-2}+|\lambda-1|)\) for the averaged squared Gram deviation at fine resolution, rather than an \(O(N^{-2})\) bound on a whole fixed coefficient interval. Improving that additional unpinned divergence to quadratic order would itself require the susceptibility control being sought; it is not an available input.

## Independent check

The parent read and rederived all seventeen equations and their complete supporting paragraphs. The exact Clifford coefficient and disjoint-pair signs in (6), compact-interval dominator (11)–(13), raw-pointer mean rounding estimate (15), and additional unpinned divergence in (17) pass. The independent [pin-strength mechanism](pinned-susceptibility-mechanism18.md), equations (1)–(8), proves the same reference pin-energy bound by subtracting two original-branch relative entropies and retains the changing reference label law correctly. This branch read and checked that entire proof and its subsequent CAR, coefficient-domain, and connected-term additions: the countable domains, finite pin moments, \(O(1)\) fine-resolution allowance, and Gram susceptibility (14) pass. The final audit is complete.

## Current boundary

No \(O(N^2)\) pointwise Yukawa susceptibility or \(O(c^2N^2)\) removal remainder is proved. The new actual \(O(N^2)\) upper bound is confined to Gram-quadratic sources at fine resolution. The CAR-based Yukawa bound is (13), of order \(N^4\); equivalently it gives only an \(O(c^2N^4)\) Bregman remainder. The remaining issue is an extensive upper estimate for the centered four-fermion term or another actual thermal mechanism. All coefficient variations retain the prescribed full model, its complete physical fermions, and the fixed original label law.
