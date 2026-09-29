# Correlated block entropy

This note extends the exact separated-block singlet embedding to boson–fermion correlated block states. The extension retains all initial fermion-singlet labels and only needs a mean internal energy bound, a radius bound, and a kinetic bound. Applying it to the [momentum-unitary family](unitary-momentum-trial.md) lowers the certified internal energy coefficient from \(27/4\) to \(337/50\). The cumulative entropy exponent remains \(3/4\); the result improves its coefficient and establishes a gluing mechanism available for future correlated block families. It is not a proof of any full thermal limit or sharp equation of state.

The [entry](../ENTRY.md), [problem](../input/problem.md), and current research status were read. The geometric input is the reviewed [multi-block embedding](multi-block-entropy.md), which is unchanged. The new ingredients are the [operator-norm propagation estimate](momentum-localization.md) and the angular estimate for correlated blocks below. Both new notes passed an [independent review](correlated-block-review.md).

## Consequence

Use the lower envelopes \(s_-(u)\) and \(P_-(\beta)\) defined in the multi-block note, and the existing full fermion entropy limit \(s_F\). Set

\[
c_{\rm corr}=\frac{27}{4}-\frac1{100}=\frac{337}{50}.
\tag{1}
\]

For every fixed finite partition \(f_i>0\), \(\sum_i f_i=1\), the construction gives

\[
\boxed{\begin{aligned}
s_-(u)&\ge s_F\sum_i f_i^2
&&\text{if }u>c_{\rm corr}\sum_i f_i^{7/3},\\
P_-(\beta)&\ge s_F\sum_i f_i^2
-\beta c_{\rm corr}\sum_i f_i^{7/3}.
\end{aligned}}
\tag{2}
\]

In particular, equal fractions and the same integer rounding as before give

\[
\boxed{\begin{aligned}
s_-(u)&\ge\frac{s_F}{1+(c_{\rm corr}/u)^{3/4}},\\
P_-(\beta)&\ge
\frac{s_F}{4\left[1+(4c_{\rm corr}\beta/(3s_F))^3\right]}.
\end{aligned}}
\tag{3}
\]

Therefore

\[
\liminf_{u\downarrow0}\frac{s_-(u)}{u^{3/4}}
\ge s_Fc_{\rm corr}^{-3/4},
\qquad
\liminf_{\beta\to\infty}\beta^3P_-(\beta)
\ge\frac{27s_F^4}{256c_{\rm corr}^3}.
\tag{4}
\]

The respective improvements over the undressed Gaussian coefficients are factors \((675/674)^{3/4}\) and \((675/674)^3\). The explicit lower bound \(s_F\ge C_9\) from [cutoff-rank-comparison.md](cutoff-rank-comparison.md) may be substituted throughout.

## Correlated block input

At rank \(n\), let \(\mathcal F_{s,n}\) be the full fermion-singlet space and \(M_n=\dim\mathcal F_{s,n}\). The momentum-unitary isometry is

\[
J_n\chi=\widehat\phi_2(P)
\exp\left(\frac{i\tau F(P)}{2n}\right)\chi,
\qquad \tau=10^{-3}.
\tag{5}
\]

It takes every fermion singlet to an actual BFSS singlet, and \(J_n^*J_n=1\). With \(\rho_n=J_nJ_n^*/M_n\), the proved estimates, for \(0\le\mu\le1\), are

\[
S(\rho_n)=\log M_n,
\qquad
\operatorname{Tr}(H_{n,\mu}\rho_n)
\le(n^2-1)\left(c_{\rm corr}+\frac98\mu^2\right),
\tag{6}
\]

\[
\operatorname{Tr}(T_n\rho_n)=\frac92(n^2-1),
\qquad
\operatorname{Tr}(|A|^2\rho_n)
\le\frac{n^2-1}{n}\left(\frac94+60\tau^2\right).
\tag{7}
\]

The radius and kinetic estimates hold for every initial fermion label, before taking the mixture. The energy improvement in (6) is only a mean bound. No uniform upper bound by the right side of (6) on the entire range of \(J_n\) is asserted.

### Localization and Gram normalization

The momentum unitary is the propagator of a first-order symmetric system in position space. For \(f(A)=\|A_1\|_{\rm op}\), every subgradient is in the convex hull of the traceless rank-one extremals \(\pm(vv^*-1_n/n)\). The exact Yukawa coefficient formula gives

\[
\left\|\sum_a(\partial_af)B_{1a}\right\|
\le8(n-1).
\]

The [moving-cutoff proof](momentum-localization.md) establishes finite propagation at speed \(8(n-1)/(2n)\le4\) for the parameter \(\tau\) in (5). Thus the Gaussian operator-norm tail remains exponentially small beyond a fixed, rank-independent radius. In particular, one can choose a fixed invariant cutoff \(0\le\chi_n\le1\), depending only on \(\|A_1\|_{\rm op}\), with fixed support radius and Lipschitz constant, such that

\[
(1-\varepsilon_n)1\le
G_n:=J_n^*\chi_n^2J_n\le1,
\qquad \varepsilon_n\le Ce^{-cn}.
\tag{8}
\]

All constants are independent of the fermion label. Define the polar-normalized isometry

\[
\widetilde J_n=\chi_nJ_nG_n^{-1/2}.
\tag{9}
\]

It has the same rank \(M_n\), remains singlet, and is supported in the fixed spectral ball. A cos/sin partition associated with the cutoff, the IMS identity, and positivity of \(H_{n,\mu}\) on each invariant localized vector give

\[
\operatorname{Tr}(J_n^*\chi_nH_{n,\mu}\chi_nJ_n)
\le\operatorname{Tr}(J_n^*H_{n,\mu}J_n)
+M_n O(n^{-1}e^{-cn}).
\tag{10}
\]

The exact exponentially small constant is given in the localization note; its size is unnecessary here. Since the localized compression is positive, \(G_n^{-1}\le(1-\varepsilon_n)^{-1}\) implies that (6) also holds for the uniform mixture on \(\operatorname{Ran}\widetilde J_n\), up to \(o(n^2)\).

The cutoff depends only on \(A_1\), so it commutes with all transverse derivatives. Positivity then preserves the bounds

\[
\langle|A|^2\rangle=O(n),
\qquad
\langle T_{\perp,n}\rangle=O(n^2)
\tag{11}
\]

after (9), with constants independent of rank. The radius multiplication operator also commutes with the cutoff. These bounds do not require that the correlated boson density be Gaussian or even in the position variables.

## Inherited scaling and exact gluing

Fix \(K<\infty\), ranks \(n_i\) with \(\sum_i n_i=N\), and \(f_{i,N}=n_i/N\to f_i>0\). Apply (9) at rank \(n_i\), then use the exact dilation

\[
A_i=f_{i,N}^{1/3}\widetilde A_i,
\qquad
H^{\rm internal}_{n_i;N,m}
\cong f_{i,N}^{1/3}H_{n_i,m/f_{i,N}^{1/3}}.
\tag{12}
\]

For sufficiently small fixed \(m\), every inherited mass in (12) is at most one. The block product therefore has entropy \(\sum_i\log M_{n_i}\) and mean internal energy

\[
\limsup_{N\to\infty}\frac{E_{\rm internal}}{N^2}
\le c_{\rm corr}\sum_i f_i^{7/3}
+\frac98m^2\sum_i f_i^{5/3}.
\tag{13}
\]

Its total transverse block radius is \(O(N)\), and its transverse block kinetic energy with coefficient \(1/(2N)\) is \(O(N^2)\).

Use exactly the relative-center packet, constant cross frequencies \(r_{ij}=2R(j-i)\), balanced cross fermion sea, partial Vandermonde, and associated-bundle isometry of [multi-block-entropy.md](multi-block-entropy.md#block-coordinate). Increase \(R\) to dominate the fixed localized block radii. Every interblock gap is then at least \(R\). The common cutoff is no longer a scalar factor shared by an orthonormal fermion basis, but (9) already supplies orthonormal full block vectors. The exact spectral-coordinate isometry accepts these vectors without alteration.

The resulting global density is the uniform mixture on a subspace of dimension

\[
\mathscr M_N=\prod_iM_{n_i}.
\tag{14}
\]

Its nonzero eigenvalues are exactly \(1/\mathscr M_N\), so its entropy is exactly \(\log\mathscr M_N\). Haar projection and entropy estimates for projection are not involved.

## Angular estimate for correlated blocks

At fixed longitudinal block coordinate \(D\), split the real color space into the block-diagonal space \(\mathfrak h\), including relative centers, and the cross space \(\mathfrak m\). Write the eight transverse matrices as \(Y_I=h_I+z_I\). The reduced vector has the form

\[
F(D,h,z)=v(D,h)\,b_{W_{\mathfrak m}}(z),
\tag{15}
\]

where \(v\) is fermion-valued and may have arbitrary boson–fermion correlations inside the blocks. The cross boson Gaussian is scalar, independent of \(v\), with precision \(NW_{\mathfrak m}\) and

\[
R\le W_{\mathfrak m}\le w^*1,
\qquad w^*=2(K-1)R,
\qquad\kappa_{\mathfrak m}=\|W_{\mathfrak m}\|\|W_{\mathfrak m}^{-1}\|
\le2(K-1).
\tag{16}
\]

For a cross generator \(t\), put \(C_t=i[t,\cdot]\). Since \(C_t\mathfrak h\subset\mathfrak m\), its transverse orbital derivative is the sum of three terms,

\[
\begin{aligned}
A_t&=\sum_{I=2}^9\langle C_th_I,\nabla_{z_I}\rangle,\\
B_t&=\sum_{I=2}^9\langle\pi_{\mathfrak h}C_tz_I,\nabla_{h_I}\rangle,\\
C_t^{\rm orb}&=\sum_{I=2}^9
\langle\pi_{\mathfrak m}C_tz_I,\nabla_{z_I}\rangle.
\end{aligned}
\tag{17}
\]

Factors of \(-i\) have no effect on the norm bounds. The notation \(C_t^{\rm orb}\) in the third line distinguishes that differential operator from the color map \(C_t\).

Because \(\nabla_zb=-NW_{\mathfrak m}zb\), the cross covariance \((2N)^{-1}W_{\mathfrak m}^{-1}\) and independence between spatial directions give

\[
\sum_{t\ {\rm cross}}\|A_tF\|^2
\le\frac{Nw^*}{2}\sum_{t,I}\langle\|C_th_I\|^2\rangle
\le N^2w^*\langle|h|^2\rangle.
\tag{18}
\]

The last step uses \(\sum_{t\ {\rm full}}C_t^*C_t=2N1\). The same identity, applied to the Hilbert-space-valued gradient of \(v\), gives

\[
\sum_{t\ {\rm cross}}\|B_tF\|^2
\le\frac1{2NR}\sum_{t,I}\|C_t\nabla_{h_I}v\|^2
\le\frac1R\langle|\nabla_hv|^2\rangle.
\tag{19}
\]

The cross-space compression of \(C_t\) is skew, so the real-Gaussian derivative formula remains valid on \(\mathfrak m\). The eight Gaussian means vanish and their metrics add. Bounding the cross-space Hilbert–Schmidt sum by the full adjoint sum proves

\[
\sum_{t\ {\rm cross}}\|C_t^{\rm orb}F\|^2
\le2\kappa_{\mathfrak m}N(N^2-1)\|F\|^2.
\tag{20}
\]

These statements apply after integrating over \(D,h\) and averaging over the orthonormal block family. No derivative of the conditional normalization of \(v(D,\cdot)\) is needed.

The full fermion bound is unchanged:

\[
\sum_{t\ {\rm cross}}Q_F(t)^2\le72N^3.
\tag{21}
\]

Unlike the purely Gaussian block construction, the boson–fermion orbital cross term need not vanish. Instead use the pointwise Hilbert-space inequalities \(\|a+b+c\|^2\le3(\|a\|^2+\|b\|^2+\|c\|^2)\) and \(\|Q_BF+Q_FF\|^2\le2\|Q_BF\|^2+2\|Q_FF\|^2\). The exact orbit metric and the gap lower bound give

\[
\frac{\langle T_{\rm orbit}\rangle}{N^2}
\le\frac1{R^2}\left[
3w^*\frac{\langle|h|^2\rangle}{N}
+\frac3R\frac{\langle|\nabla_hv|^2\rangle}{N^3}
+6\kappa_{\mathfrak m}(1-N^{-2})+72
\right].
\tag{22}
\]

The block bounds (11)–(13) imply \(\langle|h|^2\rangle=O(N)\), \(\langle|\nabla_hv|^2\rangle=O(N^3)\). The finitely many relative transverse oscillators obey the same bounds. Since \(w^*=O_K(R)\),

\[
\boxed{\langle T_{\rm orbit}\rangle/N^2=O_{K,\boldsymbol f}(R^{-1}).}
\tag{23}
\]

This is the new gluing estimate. It avoids a Gaussian assumption on the internal block wavefunctions and bounds the full correlated orbital term.

## Interface energy

The remaining interface estimates only use the cross Gaussian and the internal radius moments. The fixed cross frequencies and their fermion sea still cancel the leading quadratic energy. For each block pair their remainder is exactly

\[
\frac4{r_{ij}}\left[
n_in_j\langle(\eta_j-\eta_i)^2\rangle
+n_j\langle\operatorname{Tr}A_{i,1}^2\rangle
+n_i\langle\operatorname{Tr}A_{j,1}^2\rangle
+n_in_jm^2\right].
\tag{24}
\]

Trace removal, rather than position parity, kills the internal linear shift in this formula. Its normalized sum is \(O_{K,\boldsymbol f}((1+m^2)/R)\).

For the transverse quartic, write \(Y_I=h_I+z_I\). The \(z_I\) remain independent centered Gaussians for distinct spatial indices. The expectation of every odd-cross term vanishes, and \(\mathbb E[z_I,z_J]=0\) when \(I\ne J\). Thus the internal quartic is exactly retained. The other terms are the two mixed commutator squares and the pure-cross quartic.

The cross covariance is bounded by \((2NR)^{-1}1\). Hence, at fixed \(h_I\),

\[
\mathbb E_z\|[h_I,z_J]\|_{\rm HS}^2
\le\frac{\operatorname{Tr}h_I^2}{R}.
\tag{25}
\]

There are fourteen appearances of each \(h_I\) in the ordered transverse-pair sum. It follows that the mixed quartic is at most \((7N/(2R))\langle|h|^2\rangle=O(N^2/R)\). For two independent centered Gaussian variables, the expectation of a squared bilinear form is increasing in each positive covariance operator. Comparison with the full isotropic adjoint covariance therefore bounds the pure-cross quartic by

\[
E_{\rm pure\ cross}\le\frac{7(N^2-1)}{R^2}.
\tag{26}
\]

This includes every three-block path without assuming a two-block decomposition.

The transverse cross Yukawa terms have zero expectation. Terms linear in a cross boson vanish by its centered Gaussian, independently of the correlated block variables. A transverse block matrix acting on the cross fermion sea has zero expectation because its spin contraction is proportional to \(\operatorname{Tr}(\Gamma^I\Gamma^1)=0\) for \(I\ge2\). The longitudinal sea expectation is the exact term already used in (24). The full internal Yukawa terms, including their negative correlated gain, remain in (13).

The relative-center kinetic and transverse regulator terms are subplanar at fixed \(K,R,m\). The longitudinal scalar regulator is \(O_K(m^2R^2N^2)\), exactly as in the original multi-block construction. The partial-Vandermonde harmonicity removes the Jacobian scalar term for arbitrary vector-valued reduced states, so no new radial cost appears.

## Limit and counting argument

For the exact uniform global density \(\rho_N^{\rm glue}\) of rank (14), the preceding estimates give

\[
\limsup_{N\to\infty}\frac{\operatorname{Tr}(H_{N,m}\rho_N^{\rm glue})}{N^2}
\le c_{\rm corr}\sum_i f_i^{7/3}
+\frac98m^2\sum_i f_i^{5/3}
+O_{K,\boldsymbol f}(R^{-1}+m^2R^2),
\tag{27}
\]

where all cutoff radii are fixed before \(N\to\infty\). First choose a large fixed \(R\); then choose a sufficiently small fixed positive mass. This makes the error arbitrarily small in the prescribed rank-first order.

If a nonnegative Hamiltonian has a uniform rank-\(M\) trial density of mean energy at most \(EN^2\), then for \(u>E\),

\[
\operatorname{Tr}\mathbf1_{[0,uN^2]}(H)
\ge M(1-E/u).
\tag{28}
\]

Indeed, Markov's inequality gives at least the displayed probability in the spectral interval, and the density operator is bounded above by \(1/M\). The prefactor has no effect on normalized logarithmic rank. Applying (28), \(\log\mathscr M_N/N^2\to s_F\sum_i f_i^2\), and the ordinary Gibbs variational principle proves (2). Equations (3)–(4) follow by the specified equal-block choices.

The new ingredient is control of correlated internal states under exact singlet gluing. Merely optimizing unequal block fractions still obeys the previously proved Hölder restriction and cannot change the exponent. A change of exponent would require a quantitatively better internal entropy–energy family or a different non-Gaussian mechanism; neither is claimed here.
