# 研究问题

以下完整命题、精度说明及范围原样取自 [上游题档](upstream/problem.md)。来源提交与校验值见 [manifest](upstream/manifest.json)；上游题档是题面的权威来源。

For each \(N\ge2\), use the center-of-mass-removed BFSS gauge-singlet Hilbert space \([L^2(\mathbb R^{9(N^2-1)})\otimes\mathbb C^{2^{8(N^2-1)}}]^{SU(N)}\). In an orthonormal traceless Hermitian basis \(\operatorname{Tr}(t^at^b)=\delta_{ab}\), set \(X_I=x_I^at^a\), \(P_I=-i\partial_{x_I^a}t^a\), and \(\psi_\alpha=\psi_\alpha^at^a\), with \(\{\psi_\alpha^a,\psi_\beta^b\}=\delta_{\alpha\beta}\delta_{ab}\). Fix real symmetric \(16\times16\) gamma matrices \(\Gamma^I\) with \(\{\Gamma^I,\Gamma^J\}=2\delta_{IJ}\). Let \(H_N\) be the self-adjoint closure on the invariant compactly supported smooth core of
\[
\frac12\operatorname{Tr}\!\left(\frac1N\sum_IP_I^2-\frac N2\sum_{I,J}[X_I,X_J]^2-\sum_{I,\alpha,\beta}\psi_\alpha\Gamma^I_{\alpha\beta}[X_I,\psi_\beta]\right).
\]
Thus \(g_N^2N=\lambda=1\). For \(m>0\), define \(H_{N,m}\) by the Friedrichs form sum \(H_N+\frac{Nm^2}{2}\sum_I\operatorname{Tr}X_I^2\), with no additive subtraction, and put
\[
E_{N,m}(t)=
\frac{\operatorname{Tr}_{\rm singlet}(H_{N,m}e^{-H_{N,m}/t})}
 {N^2\operatorname{Tr}_{\rm singlet}(e^{-H_{N,m}/t})}.
\]
These are ordinary canonical traces over all singlets. Prove that some \(t_0>0\) has the following property: for every fixed \(t\in(0,t_0)\), there is \(m_0(t)>0\) such that all full-sequence limits \(E_m(t)=\lim_{N\to\infty}E_{N,m}(t)\) exist finitely for \(0<m<m_0(t)\), and \(e(t)=\lim_{m\downarrow0}E_m(t)\) exists finitely. Finally prove
\[
\lim_{t\downarrow0}\frac{e(t)}{t^{14/5}}
=\frac9{14}\,4^{13/5}15^{2/5}\left(\frac\pi7\right)^{14/5}
\simeq7.407166.
\]

**Precision A.** The coupling convention \(g_N^2=1/N\), canonical operator domain, positive scalar regulator, ordinary full-singlet trace, absence of vacuum-energy subtraction, and order \(N\to\infty\), then \(m\downarrow0\), then \(t\downarrow0\) are fixed. For finite \(N\) and positive \(m,t\), confinement makes the heat and energy traces finite. Existence and finiteness of the three stated limits are mathematical conclusions, not unspecified definitions. The correspondence of this particular regulator prescription to the black-D0 coefficient remains part of the candidate claim; it is not assumed from BMN or metastable-branch simulations.

**Scope: candidate formalization / subproblem.** A candidate formalization of the leading term in the black-hole equation of state.
