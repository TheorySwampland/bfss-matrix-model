# Joint Gram and Yukawa instrument check

The complete [rank-interface task](pinned-yukawa-rank-interface18.md), [kinetic derivation](pinned-yukawa-kinetic18.md), [finite Gram band](pinned-gram-source-band18.md), entry, and problem were read. This independent calculation verifies exact additive work, finite joint labels, the product lattice bound, and a two-source reference comparison. The actual joint law is fixed throughout. The corner charge and rank identity are assigned separately.

## Exact channel

Write \(\mathcal G\) for the scalar Gram Gaussian channel at \(\epsilon=1/N\), and \(\mathcal Y\) for the spectral Yukawa channel at raw width \(N\). At each configuration, every Gram Kraus operator \(K_y\) is scalar and hence commutes with every Yukawa Kraus operator \(g_z\). Their integrated channels commute. Their common joint instrument is
\[
\begin{gathered}
\omega_{jk}=\int_{\mathcal B_j}\int_{\mathcal I_k}
K_yg_z\rho g_zK_y\,dz\,dy,
\qquad p_{jk}=\operatorname{Tr}\omega_{jk},
\qquad \rho_{jk}=\omega_{jk}/p_{jk},\\
\mathcal B_j=N^{-1}(j+[-1/2,1/2)^{45}),
\qquad \mathcal I_k=N(k+[-1/2,1/2)),\\
\bar\rho=\mathcal G\mathcal Y(\rho)
=\mathcal Y\mathcal G(\rho),
\qquad \sum_{jk}p_{jk}=1.
\end{gathered}
\tag{1}
\]
Only positive-weight bins require a normalized branch. The integrals are positive trace-class integrals. Every branch is even and supported on the original full-singlet space. No bin is replaced by its center Kraus value.

Let \(w_F=\operatorname{Tr}H(\mathcal Y\rho-\rho)\) be the work already proved in the kinetic derivation. The exact Gram dual form identity and the Yukawa multiplication preservation are
\[
\mathcal G^*H=H+B_G,
\qquad B_G=\frac{5R^2}{2N},
\qquad \mathcal Y^*B_G=B_G.
\tag{2}
\]
Consequently the joint work is exactly
\[
\boxed{
w:=\operatorname{Tr}H(\bar\rho-\rho)
=w_F+e_G,
\qquad e_G=\frac{5\langle R^2\rangle_\rho}{2N},
\qquad 0\le w=O_{m,I}(\sqrt N).
}
\tag{3}
\]
The form identity first applies by performing the Yukawa channel: its finite kinetic work is established, and its scalar radius law is unchanged. The Gram form identity therefore applies to that output. Commutation of the two trace-class channels then proves the other order gives the same finite-energy state. This avoids composing unbounded dual operators without a domain justification.

In fact the incremental Yukawa work on the forgotten Gram state is exactly \(w_F\), since the Gram-only output has energy \(E+e_G\). Thus it is nonnegative for this particular input, by equality with the original Gibbs work. One should not infer passivity for a general conditioned state from this observation. The exact equality is stronger than merely applying the kinetic upper bound anew to the forgotten Gram state.

Both channels are mixtures of commuting physical unitaries,
\(e^{i\xi\cdot Q}\) and \(e^{itF}\). The Yukawa unitary can entangle a corner with its boundary. It does not in general commute with the corner-only charge projectors. Joint physicality therefore does not supply either the earlier product-channel cut-entropy estimate or preservation of a fixed corner charge law. Also, the Yukawa channel fixes scalar multiplication operators and functions of \(F\), not arbitrary matrix-valued multiplication observables.

## Joint label and entropy

Put \(L=F/N^2\), \(C_j=j/N\), and \(c_k=k/N\). The commuting observables \((Q,L)\) have a joint spectral law in \(\rho\). Conditional on that law, the two normalized pointers are
\[
Y=Q+N^{-1}G_{45},
\qquad Z/N^2=L+N^{-1}G_1,
\tag{4}
\]
where the Gaussian noises are independent. The underlying observables and the two bin labels need not be independent. Integrating the unused pointer recovers each original marginal law exactly.

Define the nonnegative multiplication forms
\[
W^Q_j=N^2\|Q-C_j\|_{\mathrm F}^2,
\qquad W^F_k=N^2(L-c_k)^2
=\frac{(F-Nk)^2}{N^2}.
\tag{5}
\]
The exact joint instrument gives
\[
\begin{gathered}
\sum_{jk}p_{jk}\langle W^Q_j\rangle_{jk}\le225/2,
\qquad
\sum_{jk}p_{jk}\langle W^F_k\rangle_{jk}\le5/2,\\
\left\|\sum_{jk}p_{jk}(\langle Q\rangle_{jk}-C_j)\right\|
\le\frac{\sqrt{45}}{2N},
\qquad
\left|\sum_{jk}p_{jk}(\langle L\rangle_{jk}-c_k)\right|
\le\frac1{2N}.
\end{gathered}
\tag{6}
\]
These are statements about the actual post-measurement branch moments, not only the output pointer distribution: commuting spectral functional calculus identifies their joint integral with (4).

The marginal label second moments satisfy \(\mathbb E|j|^2=O(N^2)\) and \(\mathbb E k^2=O(N^2)\). The second estimate uses the established actual bound \(F^2\le32NdR^2I\). Finite-dimensional discrete Gaussian comparison, or the entropy bound after adding independent uniform cube noise, now gives
\[
H(p_{jk})\le H(p_j)+H(p_k)=O_{m,I}(\log N),
\qquad
\sum_{jk}p_{jk}(\|C_j\|^2+c_k^2)<\infty.
\tag{7}
\]
All scalar multiplication moments used here, including \(R^4\), and all integrable spectral moments of \(F\), are preserved in mean. The mean kinetic energy is finite by (3). Therefore every positive-weight branch has finite separate kinetic, quartic, mass, and absolute Yukawa moments, with finite corresponding means. A harmonic oscillator comparison on any fixed cut gives finite cut entropies and finite mean cut entropies. Full-state entropy finiteness alternatively follows from the physical Gibbs entropy-energy inequality.

Let \(H_{JK}=H(p_{jk})\), \(\Delta_N=S(\bar\rho)-S(\rho)\), and \(\delta S_N=\sum p_{jk}S(\rho_{jk})-S(\rho)\). The global random-unitary representation, Gibbs variation, and the finite countable Holevo identity yield
\[
\begin{gathered}
0\le\Delta_N\le\beta w,
\qquad \delta S_N=\Delta_N-\chi_N,
\qquad 0\le\chi_N\le H_{JK},\\
\delta S_N+H_{JK}\ge0,
\qquad
0\le\sum_{jk}p_{jk}D(\rho_{jk}\Vert\rho)
=\beta w-\delta S_N\le\beta w+H_{JK}.
\end{gathered}
\tag{8}
\]
No analogous small reduced-entropy change is asserted for the Yukawa channel. Finiteness of each reduced entropy is sufficient for the present assembly.

## Product pin and two sources

Allow separate fixed strengths \(\kappa_Q,\kappa_F>0\). Fix a real symmetric flavor matrix \(A\), set \(G_A=N^2\operatorname{tr}(AQ)\), and introduce sources \((h,s)\) in the rectangle \(|h|\le b_Q/N\), \(|s|\le b_F/N\). Define
\[
\begin{gathered}
C_j(h)=C_j-\frac{hA}{2\kappa_Q},
\qquad c_k(s)=c_k-\frac{s}{2\kappa_F},\\
U_{jk}(h,s)=\kappa_QN^2\|Q-C_j(h)\|^2
+\kappa_FN^2(L-c_k(s))^2,\\
H_{jk}^{\rm src}(h,s)=H+U_{jk}(0,0)+hG_A+sF
=H+U_{jk}(h,s)+a_{jk}(h,s)I,\\
a_{jk}(h,s)=N^2\left[
h\operatorname{tr}(AC_j)+sc_k
-\frac{h^2\|A\|^2}{4\kappa_Q}
-\frac{s^2}{4\kappa_F}\right].
\end{gathered}
\tag{9}
\]
The scalar term is retained in each source heat logarithm. It cancels from the normalized state within that bin. The center translations always use the fixed target strengths, including during the auxiliary comparison below.

Expanding the two squares before averaging and using (6) gives the rank-independent actual mean bound
\[
\begin{aligned}
\overline U(h,s)&:=\sum_{jk}p_{jk}\langle U_{jk}(h,s)\rangle_{jk}
\le U_b,\\
U_b&=\frac{225}{2}\kappa_Q+\frac52\kappa_F
+\frac{b_Q\sqrt{45}\|A\|}{2}+\frac{b_F}{2}
+\frac{b_Q^2\|A\|^2}{4\kappa_Q}
+\frac{b_F^2}{4\kappa_F}.
\end{aligned}
\tag{10}
\]
For \(\eta>0\), let \(\widetilde H_{jk,\eta}=H+\eta U_{jk}(h,s)\), with heat logarithm \(\widetilde f_{jk,\eta}\), Gibbs state \(\widetilde\Gamma_{jk,\eta}\), total heat \(\widetilde{\mathcal Z}_\eta\), and normalized heat law \(\widetilde r_{jk}^{\eta}\). The two pin multiplication operators commute. The shifted lattice bound is thus a pointwise operator inequality on their joint spectrum. The positive-form Golden–Thompson argument on the original physical space gives
\[
\begin{gathered}
0<\widetilde{\mathcal Z}_\eta
\le C_{\rm lat}(\eta)Z,\\
C_{\rm lat}(\eta)
=\left(1+\sqrt{\frac\pi{\beta\eta\kappa_Q}}\right)^{45}
\left(1+\sqrt{\frac\pi{\beta\eta\kappa_F}}\right).
\end{gathered}
\tag{11}
\]
No independence of the actual labels is used in this product bound. The normalized heat law is that of the positive translated pins. Normalizing the unrestricted source heat sum is unnecessary and is not asserted valid.

The Gram pin controls a strictly positive radial quartic. The Yukawa squared pin is bounded by a rank-dependent multiple of \(R^2\), up to its center constant, because \(F^2\le32NdR^2I\). All positive strengths and finite translated centers consequently share the physical form domain of \(H\) intersected with the quartic radial form domain. It is dense and contains the physical compact smooth core. The positive Hamiltonians have compact resolvent, finite heat trace at every positive inverse temperature, and faithful Gibbs states on the original full physical Hilbert space. Their heat trace at \(\beta/2\), together with \(H\ge0\), proves finite reference energy and pin moment before using a reference as a variational trial.

For the record \(\Omega=\bigoplus_{jk}p_{jk}\rho_{jk}\), all signed sums in the following identity are finite:
\[
\begin{aligned}
\mathfrak D_{\eta,h,s}
&:=D\!\left(\Omega\middle\Vert
\bigoplus_{jk}\widetilde r_{jk}^{\eta}
\widetilde\Gamma_{jk,\eta}\right)\\
&=D(p\Vert\widetilde r^{\eta})
+\sum_{jk}p_{jk}D(\rho_{jk}\Vert\widetilde\Gamma_{jk,\eta})\\
&=\log\frac{\widetilde{\mathcal Z}_\eta}{Z}
+\beta\bigl(w+\eta\overline U(h,s)\bigr)
-\delta S_N-H_{JK}\\
&\le\log C_{\rm lat}(\eta)+\beta w+\beta\eta U_b.
\end{aligned}
\tag{12}
\]
Indeed the original-branch trial lower bound and positive-pin ordering give
\(-\beta\langle\widetilde H_{jk,\eta}\rangle_{jk}\le\widetilde f_{jk,\eta}\le\log Z\).
The branch energy and (10) make these heat logarithms absolutely summable under the actual joint law. Equation (7) makes the label entropy and the source scalar \(a_{jk}\) absolutely integrable. Equation (8) supplies the last sign. Thus the initial recorded reference cost is \(O(\sqrt N)\), including its classical label divergence.

## Two-strength moment

At fixed translated centers compare \(\eta=1/2\) and \(\eta=1\). The reference at strength one is an admissible trial at strength one half. Therefore
\[
\frac\beta2\langle U_{jk}(h,s)\rangle_{\widetilde\Gamma_{jk,1}}
\le \widetilde f_{jk,1/2}-\widetilde f_{jk,1}.
\tag{13}
\]
Subtracting the two original-branch Gibbs identities, averaging with the unchanged \(p_{jk}\), and applying (12) gives
\[
\boxed{
\sum_{jk}p_{jk}\langle U_{jk}(h,s)\rangle_{\Gamma_{jk}(h,s)}
\le B_b:=\frac2\beta\log C_{\rm lat}(1/2)+2w+2U_b
=O_{m,I,\kappa_Q,\kappa_F,b_Q,b_F,A}(\sqrt N),
}
\tag{14}
\]
where \(\Gamma_{jk}(h,s)=\widetilde\Gamma_{jk,1}\) is the genuine source Gibbs state. Both individual nonnegative pin terms are bounded by (14). An \(O(1)\) Gram pin moment does not follow from this joint estimate; the old Gram-only bound cannot simply be inherited.

## Joint covariance and finite step

For real direction coefficients \(u,v\), center \(uG_A+vF\) within each bin at the scalar \(N^2[u\operatorname{tr}(AC_j(h))+vc_k(s)]\). Weighted Cauchy–Schwarz on the commuting multiplication observables gives
\[
\left(uG_A+vF-N^2[u\operatorname{tr}(AC_j(h))+vc_k(s)]\right)^2
\le N^2\left(\frac{u^2\|A\|^2}{\kappa_Q}
+\frac{v^2}{\kappa_F}\right)U_{jk}(h,s).
\tag{15}
\]
The centered Kubo–Mori covariance is at most ordinary variance, which is at most the mean squared deviation from this scalar. Thus
\[
\boxed{
\sum_{jk}p_{jk}\operatorname{Cov}_{{\rm KM},\Gamma_{jk}(h,s)}
(uG_A+vF,uG_A+vF)
\le N^2B_b\left(\frac{u^2\|A\|^2}{\kappa_Q}
+\frac{v^2}{\kappa_F}\right).
}
\tag{16}
\]
This includes the mixed covariance, rather than estimating two independent source paths with an extra factor. Each pure susceptibility is \(O(N^{5/2})\) for fixed source matrix and strengths. These are averages of covariances centered separately within the true references, not covariances of their unrecorded mixture.

The source logarithm is
\(f_{jk}(h,s)=\widetilde f_{jk,1}(h,s)-\beta a_{jk}(h,s)\).
For \(\Phi(h,s)=\sum p_{jk}f_{jk}(h,s)\), the common-domain Duhamel identity and countable domination described below give the Hessian as \(\beta^2\) times the averaged Kubo–Mori covariance matrix. Let \(t_i=(h_i,s_i)\) lie in the source rectangle and let \(\Pi_t=\bigoplus p_{jk}\Gamma_{jk}(t)\). The segment between the endpoints remains in the rectangle, so the integral Taylor remainder yields both orientations:
\[
\boxed{
D(\Pi_{t_0}\Vert\Pi_{t_1}),\;
D(\Pi_{t_1}\Vert\Pi_{t_0})
\le\frac{\beta^2N^2B_b}{2}
\left[\frac{\|A\|^2}{\kappa_Q}(h_1-h_0)^2
+\frac1{\kappa_F}(s_1-s_0)^2\right].
}
\tag{17}
\]
No label distribution is differentiated or replaced. With both source changes \(O(1/N)\), (17) and the initial reference cost (12) are \(O(\sqrt N)\). Division by \(d=N^2-1\) gives summable \(O(N^{-3/2})\) allowances along adjacent ranks. The actual-to-original Gibbs record in (8) adds only \(O(\log N/N^2)\) to that scale. This is numerical summability of the allowances, not an identity chaining different-rank density operators.

## Countable differentiation

Here is an explicit common dominator, so no interchange is inferred merely from a sharp averaged bound. Choose a slightly larger rectangle with constants \(b'_Q>b_Q\), \(b'_F>b_F\). Set \(E_{jk}=\langle H\rangle_{jk}\ge0\), \(u_{jk}=\langle U_{jk}(0,0)\rangle_{jk}\), and
\[
M_{jk}=\frac2\beta[\log Z(\beta/2)]_+
+2E_{jk}+4u_{jk}
+\frac{(b'_Q)^2\|A\|^2}{\kappa_Q}
+\frac{(b'_F)^2}{\kappa_F}.
\tag{18}
\]
Inverse-temperature convexity, the original-branch trial lower bound, positive-pin ordering, and the square bound for a translated center imply
\[
\langle U_{jk}(h,s)\rangle_{\Gamma_{jk}(h,s)}
\le\langle H+U_{jk}(h,s)\rangle_{\Gamma_{jk}(h,s)}
\le M_{jk},
\qquad \sum_{jk}p_{jk}M_{jk}<\infty.
\tag{19}
\]
The center second moment in (7) and (15) now dominate the absolute first derivatives and every second derivative of \(f_{jk}\). Mixed derivatives follow by covariance Cauchy–Schwarz, or polarization. Trial lower bounds, positive-pin upper bounds, and the integrable scalar in (9) similarly dominate the absolute source heat logarithms uniformly on the rectangle.

At each fixed rank and bin, the centered squared insertion in (15) is bounded by the positive pin, hence by its Hamiltonian. The resulting insertion-times-heat-semigroup bound is \(O(t^{-1/2})\); the smaller-temperature heat trace controls the remaining trace factor in Duhamel differentiation. Equivalently the quartic pin gives the common analytic form family for these linear and quadratic sources. This proves the fixed-bin derivatives before dominated summation. The larger rectangle handles endpoint derivatives without a one-sided ambiguity.

## Complete source audit

The complete [joint source](pinned-yukawa-joint-gram18.md), including all twenty-one equations and every domain, entropy, countable-sum, and scope paragraph, was then read against the independent derivation above. All pass. A separate independent audit of the joint channel, pin lattice, source completion, true-reference moment, and countable finite-step argument also passed.

The source's additional direct Kraus calculation (4) is correct. Expanding \(\partial_a(K_yg_z)\), the derivative-square mixed term has the matrix factor \(g_z\partial_ag_z+(\partial_ag_z)g_z\) multiplied by the scalar \(K_y\partial_aK_y\); the latter integrates to zero. The connection is exactly the Yukawa connection, and the positive derivative square gains exactly the scalar Gram term. This is consistent with the closed-form domain argument following (3) above. The sharper constant \(540\) in its (5) is also consistent with the independent sharp frequency estimate: \(\sum_a(a_a^F)^2\le15d\|\mathsf M\|_{\rm op}^2/N^3\le270dR^2/N^3\), so kinetic Cauchy–Schwarz contributes the square root of \(540d\langle T\rangle\langle R^2\rangle/N^4\).

Its (7)–(11) keep the actual joint pointer law and prove its finite entropy before any signed countable identity. In particular the original-state budget (11) follows directly from the original Gibbs logarithm and the same finite global branch entropy; it requires no comparison between marginal entropies and uses no relative-entropy triangle inequality. Its center second moment is uniformly \(O(1)\), as both marginal second moments divided by \(N^2\) are uniformly bounded.

The matrix source \(S\in\operatorname{Sym}_9(\mathbb R)\) in the source generalizes the fixed-direction parameter \(hA\) used above without changing the proof. Frobenius Cauchy–Schwarz gives exactly its \(\sqrt{45}b_G/2\) mean-bias term. The ball \(\|S\|\le b_G/N\) times the scalar interval is convex. Its half-strength comparison (18) scales the entire fixed translated joint pin, so its factor \(2\overline U\) and single factor \(2w_{GF}\) are correct. The full direction \((A,a)\) in (19) controls the Hessian as a positive quadratic form, including mixed matrix–Yukawa directions.

The explicit dominator (20) passes: the pointwise translated-square bound has constants \((b'_G)^2/(2\kappa_G)\) and \((b'_F)^2/(2\kappa_F)\); the inverse-temperature trial doubles them to the displayed constants in \(M_{jk}\). Actual joint center squares then dominate all directional first and second derivatives in the forty-six-dimensional source parameter space. Both source-completion scalars remain in the heat logarithm before differentiation. Integrating this Hessian on the common straight segment proves both Bregman orientations in (21) with the factor \(1/2\). Normalization by the adjacent dimension \(N(N-2)\), for \(N\ge3\), preserves the same summable \(O(N^{-3/2})\) scale.

No mathematical correction to the joint source is required. The separately assigned rank identity and charged-reference interface are not claimed as part of this audit.

## Scope

The verified assembly keeps all original fermions, the full-singlet Hilbert space, every positive-weight joint bin, and the original joint law. It retains both source-completion scalars and spends the global joint work once. The favorable full-state entropy estimate follows from the joint random-unitary channel; it does not supply a corresponding favorable reduced-entropy or charge-law statement. Those terms must be retained in the separately assigned rank interface. No order-one work estimate, old Gram-only susceptibility bound, or complete thermal limit is asserted here.
