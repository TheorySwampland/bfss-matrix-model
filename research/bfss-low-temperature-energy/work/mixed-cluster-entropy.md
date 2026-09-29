# Mixed cluster entropy

Mixed states on independent clusters of normal roots do not remove the \(u^{3/4}\) entropy obstruction, provided the number of same-cluster incident root pairs is \(o(N^3)\) and the cluster states are independent of the slow coordinate and of the fermions. The result includes their full bosonic von Neumann entropy and arbitrary slow–fermion entanglement. Its proof uses only off-diagonal quartic paths. A vanishing fraction of exceptional roots is treated using the retained positive scalar mass and an aggregate moment bound.

The [entry](../ENTRY.md), [complete problem](../input/problem.md), [slow Gaussian theorem](slow-gaussian-entropy.md), and [pure cluster calculation](root-cluster-entropy.md) fix the Hamiltonian, spectral-coordinate isometry, and limit order. This note allows arbitrary mixed densities within fixed root clusters. Different clusters remain independent. It does not cover root–fermion correlations or slow-coordinate-dependent mixed cluster fields. The complete theorem passed an [independent review](mixed-cluster-review.md), including a separate audit of its support, domain, and entropy argument.

## State class

Fix \(N\ge2\) and \(m>0\). Diagonalize the distinguished matrix in the trace-free ordered chamber

\[
\mathcal W_N=\{\lambda\in\mathbb R^N:
\textstyle\sum_a\lambda_a=0,\ \lambda_1<\cdots<\lambda_N\},
\qquad
\omega_{ab}(\lambda)=\lambda_b-\lambda_a.
\tag{1}
\]

The Vandermonde is \(\Delta(\lambda)=\prod_{a<b}\omega_{ab}(\lambda)\). A positive root \(e=ab\) has sixteen orthonormal real coordinates \(q_e=(u_e,v_e)\in\mathbb R^8\oplus\mathbb R^8\), with complex entries in the other eight matrices

\[
z_e=(u_e+iv_e)/\sqrt2.
\tag{2}
\]

Partition the positive roots into fixed disjoint edge clusters \(\mathscr C\). Each cluster density \(\rho_{\mathcal C}\) is supported on
\[
\mathcal B_{\mathcal C}
=L^2(\mathbb R^{16|\mathcal C|})^T,
\]
the subspace of vectors fixed by the full diagonal gauge torus acting as \(z_{ab}\mapsto e^{i(\theta_a-\theta_b)}z_{ab}\). This is a support requirement, stronger than commutation of a density matrix with the torus action. Arbitrary quantum correlations inside a cluster are allowed. Every root marginal \(\rho_e\) is phase invariant as a density, so its position mean vanishes, although that marginal need not be supported on the root's charge-zero subspace.

Let \(\mathcal F_N^T\) be the torus-fixed fermion subspace in this diagonal frame. Choose any density matrix

\[
\rho_{sF}\quad\hbox{on}\quad
L^2(\mathcal W_N,d\lambda)\otimes\mathcal F_N^T.
\]

It can have arbitrary slow-coordinate kernels and arbitrary slow–fermion entanglement. The reduced density, with tensor factors reordered when necessary, is

\[
\rho_{\rm red}=\rho_{sF}\otimes\bigotimes_{\mathcal C\in\mathscr C}\rho_{\mathcal C}.
\tag{3}
\]

Every cluster density and the partition are fixed, independent of \(\lambda\). In the transverse Cartan coordinates choose one shared centered real pure Gaussian \(b_C\), independent of \(\lambda\) and of all clusters. Correlations among these Cartan coordinates are allowed.

The spectral-coordinate map is the linear isometry

\[
(\mathcal I f)(g\Lambda g^{-1},gYg^{-1})
=c_N^{-1/2}\Delta(\lambda)^{-1}U_F(g)b_C(Y_C)
f(\lambda,(z_e)_e).
\tag{4}
\]

The torus-fixed supports of every cluster and of the fermion factor make (4) independent of the residual diagonalizer. The ordered chamber removes the Weyl multiplicity. Coarea and the harmonic Vandermonde calculation from the slow Gaussian theorem give the isometry and the flat radial kinetic form. In particular

\[
\widehat\rho=\mathcal I\rho_{\rm red}\mathcal I^*,
\qquad
S(\widehat\rho)=S(\rho_{\rm red})
=S(\rho_{sF})+\sum_{\mathcal C}S(\rho_{\mathcal C})
\le S(\rho_{sF})+\sum_eS(\rho_e).
\tag{5}
\]

This is an actual full gauge-singlet state. No gauge-invariant mixed density on a larger charged space is substituted for singlet support.

For the domain, begin with regular-chamber form-core vectors, smooth torus-fixed cluster vectors with the required kinetic, position, and quartic moments, and finite-rank product densities of finite pulled-back physical quadratic-form energy. Close the physical form after the exact isometry. The theorem applies to cluster-product densities (3) in this closure with finite physical mean energy and finite root moments used below. It does not assert finite angular energy for every abstract cluster-product density. Truncation and lower semicontinuity extend the estimates whenever these moments and the pulled-back form are obtained as limits of the stated core. All energies below are quadratic-form expectations.

## Energy decomposition

Set

\[
E=\operatorname{Tr}(\widehat\rho H_{N,m}),
\qquad
L_m=-\frac1{2N}\Delta_\lambda+\frac{Nm^2}{2}|\lambda|^2,
\qquad
E_s=\operatorname{Tr}(\rho_sL_m),
\tag{6}
\]

where \(\rho_s=\operatorname{Tr}_F\rho_{sF}\) and \(L_m\) has the regular-chamber Friedrichs realization. For each root define

\[
t_e=\operatorname{Tr}\rho_e\frac{|p_e|^2}{2N},
\qquad
s_e=\frac N2\operatorname{Tr}\rho_e|q_e|^2,
\qquad
C_e=\operatorname{Tr}(\rho_e z_ez_e^\dagger).
\tag{7}
\]

Thus \(\operatorname{Tr}_{\mathbb C^8}C_e=s_e/N\). The canonical uncertainty relation in sixteen real coordinates gives

\[
t_es_e\ge16,
\qquad
C_e\succeq\frac1{8Nt_e}1_8.
\tag{8}
\]

For the second inequality, any real direction \(a\) obeys
\(\langle(a\cdot q)^2\rangle\langle(a\cdot p)^2\rangle\ge|a|^4/4\), while \(\langle(a\cdot p)^2\rangle\le2Nt_e|a|^2\). Apply the resulting real covariance lower bound to the real and imaginary parts of a complex linear functional of \(z_e\). For the first inequality, sum the sixteen coordinate uncertainty bounds using Cauchy–Schwarz:
\(\langle|q|^2\rangle\langle|p|^2\rangle\ge64\).

Choose the fixed background fermion polarization for the ordered roots, and let \(n_e^F\) have spectrum \(\{0,\ldots,16\}\). Write

\[
q_e^F=\operatorname{Tr}(\rho_F n_e^F),
\qquad
\varepsilon_e=
\operatorname{Tr}\rho_{sF}
\bigl[t_e+\omega_e^2s_e-8\omega_e+\omega_e n_e^F\bigr],
\qquad
X=\sum_e\varepsilon_e.
\tag{9}
\]

Here \(\rho_F=\operatorname{Tr}_s\rho_{sF}\). The gap and the fermion label need not be statistically independent. For every scalar \(\omega\ge0\) and every \(0\le q\le16\), equation (8) implies

\[
t+\omega^2s-8\omega+\omega q
\ge \frac{tq}{16},
\qquad
t+\omega^2s-8\omega+\omega q
\ge t-\frac{16}{s}.
\tag{10}
\]

For the first inequality, replace \(s\) by \(16/t\), put \(r=\omega/t\), and minimize \((4r-1)^2+rq\) over \(r\ge0\). For \(q\le8\) the minimum is \(q/4-q^2/64\ge q/16\); for \(q\ge8\) it is one. The second inequality follows by minimizing \(t+s\omega^2-8\omega\). Functional calculus applies (10) to \(n_e^F\), so it remains valid under arbitrary slow–fermion entanglement.

The transverse Yukawa expectation vanishes because all transverse position means are zero and the bosonic cluster and Cartan factors are independent of the fermions. The gauge-orbit kinetic squares are nonnegative. The radial kinetic form is exactly retained because the transverse factors do not depend on \(\lambda\). In the transverse quartic, discard the nonnegative diagonal output entries. Call a two-root path clean if its two roots belong to different clusters. The torus-character argument below makes every clean path orthogonal to every distinct path with the same output. The squared sum of the remaining paths is nonnegative. The centered independent Cartan Gaussian contributes only a nonnegative additional variance.

Consequently, if \(Q\) denotes the sum of the clean off-diagonal two-root path expectations with the physical quartic coefficient, then

\[
\boxed{
E\ge E_s+\sum_e(\varepsilon_e+m^2s_e)+Q,
\qquad
E_s,\ \varepsilon_e,\ Q\ge0.
}
\tag{11}
\]

No diagonal self-quartic term is retained separately. Phase invariance alone allows a nonzero mean root commutator, so different diagonal backtracking means can cancel; the proof does not need a lower bound by the sum of their separate squares.

## Entropy weight

Define

\[
k_e=\frac{\sqrt{t_es_e}}4\ge1,
\qquad
r_e=\frac{k_e}{t_e}=\sqrt{\frac{s_e}{16t_e}}.
\tag{12}
\]

This \(r_e\) includes the extra position spread of a mixed state. It is not the inverse kinetic energy alone. Equations (9)–(10) give

\[
\varepsilon_e r_e
\ge\max\left\{
k_e-\frac1{k_e},\ \frac{k_eq_e^F}{16}
\right\}.
\tag{13}
\]

The oscillator entropy bound, optimized at frequency \(\sqrt{t_e/s_e}\), yields

\[
S(\rho_e)\le16g\!\left(\frac{k_e-1}{2}\right),
\qquad
g(x)=(1+x)\log(1+x)-x\log x.
\tag{14}
\]

Indeed the oscillator has mean energy \(2t_e\), hence mean occupation per mode \((k_e-1)/2\). Gibbs variation on the full sixteen-mode oscillator gives (14); no charge-zero support assumption on an individual root marginal is needed.

For \(x>0\), \(g'(x)=\log(1+1/x)\le x^{-1/2}\). The elementary inequality used here is \(\log(1+y^2)\le y\), whose difference has derivative \((y-1)^2/(1+y^2)\ge0\). Therefore \(g(x)\le2\sqrt x\). On the sixteen root fermion modes, subadditivity and concavity of binary entropy \(h\) give

\[
S(\rho_{F,e})\le16h(q_e^F/16)\le8\sqrt{q_e^F},
\tag{15}
\]

using \(h(p)\le g(p)\le2\sqrt p\). Combining (13)–(15),

\[
\boxed{
S(\rho_e)+S(\rho_{F,e})
\le C_R\sqrt{\varepsilon_e r_e},
\qquad
C_R=16(2+\sqrt2).
}
\tag{16}
\]

The root fermion marginal \(\rho_{F,e}\) need not be independent of the other root marginals. Fermion entropy subadditivity is sufficient.

## Off-diagonal quartic bound

For completeness, consider the cross term of two distinct paths from \(a\) to \(b\), through \(c\) and \(d\). Its four signed torus weights form the simple directed cycle \(a\to c\to b\to d\to a\). No proper nonempty subset of this cycle has zero total torus weight: balance at one vertex forces the next edge, until the entire cycle is included. Independence factors the expectation by cluster, and torus invariance kills every cluster factor of nonzero total weight. A nonzero cross term therefore requires all four edges in one cluster, which is impossible if one path is clean. This argument uses invariant mixed-state expectations and does not require pure or real cluster vectors.

Consider two independent roots meeting at a vertex, with complex covariances \(C_e,C_f\). Reversing a root orientation replaces its covariance by its transpose, which leaves positivity, trace, and (8) unchanged. The expected squared wedge of one path is

\[
\mathcal W(C_e,C_f)
=\operatorname{Tr}C_e\,\operatorname{Tr}C_f
-\operatorname{Tr}(C_eC_f).
\tag{17}
\]

The linear functional in either covariance is positive on positive matrices. Using (8) on one factor gives

\[
\mathcal W(C_e,C_f)
\ge\frac{7s_e}{8N^2t_f},
\qquad
\mathcal W(C_e,C_f)
\ge\frac{7s_f}{8N^2t_e}.
\]

Average the two bounds and use \(s_e=16k_e^2/t_e\). The arithmetic–geometric mean inequality then proves

\[
\mathcal W(C_e,C_f)
\ge\frac7{16N^2}
\left(\frac{s_e}{t_f}+\frac{s_f}{t_e}\right)
\ge\frac{14}{N^2}r_er_f.
\tag{18}
\]

This uses only second moments and independence, not Wick's theorem, isotropy, or a real covariance matrix.

For each vertex put

\[
R_{a,\mathcal C}=\sum_{\substack{b\ne a\\ab\in\mathcal C}}r_{ab},
\qquad
R_a=\sum_{\mathcal C}R_{a,\mathcal C},
\qquad
W_a^{\rm clean}=R_a^2-\sum_{\mathcal C}R_{a,\mathcal C}^2.
\tag{19}
\]

There is one clean ordered two-root path for each ordered pair of incident roots in different clusters. The coefficient of the unordered spatial-pair sum and ordered color-output sum in the potential is \(N/2\). Equations (17)–(18) therefore give

\[
\boxed{
Q\ge\frac7N\sum_aW_a^{\rm clean}.
}
\tag{20}
\]

This is the needed mixed-state version of the clean-path graph bound.

## Exceptional root

At each vertex choose a cluster of maximum incident weight \(R_{a,\mathcal C}\), and remove every edge of that cluster incident to that vertex. Let \(\mathcal E_*\) be the union of the removed edges. If \(M_a=\max_{\mathcal C}R_{a,\mathcal C}\), the remaining weighted degree satisfies

\[
R_a^{\rm rem}\le R_a-M_a,
\qquad
W_a^{\rm clean}\ge R_a(R_a-M_a)\ge(R_a-M_a)^2.
\]

Consequently

\[
\boxed{
\sum_{e\notin\mathcal E_*}r_e
=\frac12\sum_aR_a^{\rm rem}
\le\frac12\sqrt{N\sum_aW_a^{\rm clean}}
\le\frac{N}{2\sqrt7}\sqrt Q.
}
\tag{21}
\]

There is no truncation of \(r_e\) and no assumption that it is bounded uniformly in rank. The number of removed roots is controlled by the unweighted cluster geometry. Write
\[
d_{\mathcal C}(a)=|\{b\ne a:ab\in\mathcal C\}|,
\qquad
W_N=\sum_{a,\mathcal C}d_{\mathcal C}(a)
\bigl(d_{\mathcal C}(a)-1\bigr),
\qquad
M=\binom N2.
\]
Since \(\max_{\mathcal C}d_{\mathcal C}(a)
\le1+\sqrt{\sum_{\mathcal C}d_{\mathcal C}(a)(d_{\mathcal C}(a)-1)}\), Cauchy–Schwarz proves
\[
|\mathcal E_*|\le A_N:=
\min\{M,\ N+\sqrt{NW_N}\}.
\tag{21a}
\]
In particular \(W_N=o(N^3)\) implies \(A_N=o(N^2)\). Singleton clusters give \(W_N=0\) and recover the bound of at most \(N\) exceptional roots.

Apply (16), Cauchy–Schwarz, and (21):

\[
\sum_{e\notin\mathcal E_*}
\bigl[S(\rho_e)+S(\rho_{F,e})\bigr]
\le\frac{C_R\sqrt N}{\sqrt2\,7^{1/4}}
X^{1/2}Q^{1/4}.
\tag{22}
\]

Since \(X+Q\le E\), the product on the right is maximized at \(X=2E/3,\ Q=E/3\). Hence

\[
\sum_{e\notin\mathcal E_*}
\bigl[S(\rho_e)+S(\rho_{F,e})\bigr]
\le C_M\sqrt N\,E^{3/4},
\qquad
C_M=\frac{16(2+\sqrt2)}{189^{1/4}}.
\tag{23}
\]

## Finite-rank remainder

The positive scalar regulator controls the exceptional roots collectively. Set \(T=\sum_et_e\) and \(S=\sum_es_e\). From (11),

\[
S\le\frac E{m^2},
\qquad
\langle|\lambda|^2\rangle\le\frac{2E}{Nm^2},
\qquad
\sum_e\langle\omega_e\rangle
\le\sqrt{\frac{2ME}{m^2}}.
\tag{24}
\]

The last inequality uses the exact trace-free identity
\(\sum_{a<b}(\lambda_b-\lambda_a)^2=N|\lambda|^2\), followed by Cauchy–Schwarz on the root sum and the slow state. Dropping the positive terms from (9) gives

\[
T\le X+8\sum_e\langle\omega_e\rangle
\le E+8\sqrt{\frac{2ME}{m^2}}.
\]

Thus

\[
\boxed{
\sum_ek_e\le K_{N,m}(E):=
\frac14\sqrt{\frac E{m^2}
\left(E+8\sqrt{\frac{2ME}{m^2}}\right)}.
}
\tag{25}
\]

For \(a=|\mathcal E_*|\), concavity of \(g\), (14), and (25) imply
\[
\sum_{e\in\mathcal E_*}S(\rho_e)
\le16a\,g\!\left(\frac{K_{N,m}(E)/a-1}{2}\right)
\le16a[1+\log(1+K_{N,m}(E)/a)].
\]
Here \(K_{N,m}(E)\ge\sum_ek_e\ge M\ge a\), and the last bound uses \(g(x)\le1+\log(1+x)\). A root fermion marginal has entropy at most \(16\log2\). The function \(a[1+\log(1+K/a)+\log2]\) is increasing in \(a>0\), so the total exceptional contribution is at most

\[
16A_N[1+\log(1+K_{N,m}(E)/A_N)+\log2].
\tag{26}
\]

The slow oscillator is also retained in (11). The scalar Gibbs bound in the slow Gaussian theorem, applied to \(\rho_s\), gives

\[
S(\rho_s)\le(N-1)
\left[1+\log\frac{E}{(N-1)m}\right].
\tag{27}
\]

All admissible states have \(E\ge E_s\ge(N-1)m/2\), so the displayed logarithm causes no empty-domain issue. The Cartan fermions contribute at most \(8(N-1)\log2\). Subadditivity on the slow and complete fermion factors gives

\[
S(\rho_{sF})\le S(\rho_s)
+\sum_eS(\rho_{F,e})+8(N-1)\log2.
\tag{28}
\]

These entropy estimates also establish finiteness of all the marginal entropies used above. They do not replace the entropy of a slow quantum density by a classical position-measurement entropy.

## Theorem and limit

For every admissible state (3) of finite physical energy \(E\), equations (5), (23), and (26)–(28) prove

\[
\boxed{
S(\widehat\rho)
\le C_M\sqrt N\,E^{3/4}+\mathcal R_{N,m}(E;A_N),
\qquad
C_M=\frac{16(2+\sqrt2)}{189^{1/4}},
}
\tag{29}
\]

where the explicit remainder is

\[
\begin{aligned}
\mathcal R_{N,m}(E;A)={}&
(N-1)\left[1+\log\frac{E}{(N-1)m}+8\log2\right]\\
&+16A[1+\log(1+K_{N,m}(E)/A)+\log2].
\end{aligned}
\tag{30}
\]

For every fixed \(u,m>0\), states of energy \(E\le N^2u\) satisfy
\(K_{N,m}(E)=O_{u,m}(N^2)\). If \(A_N=o(N^2)\), then the exceptional term in (30) is \(o(N^2)\), because \(x\log(1+C/x)\to0\) as \(x\downarrow0\). The slow and Cartan-fermion remainder is \(O_{u,m}(N\log N)\). These bounds are uniform in the chosen cluster densities, shared Cartan Gaussian, and slow–fermion density.

To make a per-rank supremum precise, fix a nonnegative budget \(w_N=o(N^3)\), and allow only root partitions with \(W_N\le w_N\). Replace \(A_N\) in the remainder by \(\min\{M,N+\sqrt{Nw_N}\}\). With the supremum restricted to this precise admissible state class and partition budget,

\[
\boxed{
\limsup_{m\downarrow0}\limsup_{N\to\infty}
\sup_{\substack{\widehat\rho\ {\rm in\ the\ stated\ class}\\
W_N\le w_N\\
\operatorname{Tr}(\widehat\rho H_{N,m})\le N^2u}}
\frac{S(\widehat\rho)}{N^2}
\le C_Mu^{3/4}.
}
\tag{31}
\]

The supremum of an empty class can be read as \(-\infty\). Equivalently, the bound applies sequencewise to any family with \(W_N=o(N^3)\) at each fixed positive mass, without a mass-uniform budget. The estimate uses the prescribed order: rank tends to infinity at each fixed positive mass before mass removal. It need not hold with a uniform remainder along a simultaneous mass–rank sequence.

The extra bosonic cluster entropy is included through the marginal upper bound in (5) and the estimates leading to (29). Arbitrarily large entropy on a vanishing fraction of roots is controlled by the aggregate bounds (25)–(26), rather than discarded as a bounded per-root fermion multiplicity. No logarithmic strengthening of \(W_N=o(N^3)\) is required. Independent mixed roots are the singleton-cluster special case, where the remainder is \(O_{u,m}(N\log N)\).

Allowing non-Gaussian mixed cluster states with this incident-pair budget therefore preserves the three-quarter exponent within the stated class. The argument does not establish an upper bound on the complete BFSS spectral entropy, a conditional mixed-field entropy theorem, or any of the thermal limits in the original problem.
