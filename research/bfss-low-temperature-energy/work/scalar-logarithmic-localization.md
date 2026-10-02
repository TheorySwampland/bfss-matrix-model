# Scalar logarithmic localization

The exact scalar fermion minimum and the exact soft fermion potential admit the same mass-independent logarithmic valley partition as the original physical Hamiltonian. Their known stability shifts suffice to repeat the localization argument without changing its cutoff or relative coefficient. At fixed heat time and soft-potential parameter, the resulting scalar heat comparison preserves the regulator mass, changes the heat time by \(O(N^{-3})\), and has an additive energy allowance \(O(N^{-1})\). The scalar bulk trace is controlled explicitly. No heat estimate for the remaining valley is obtained.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [scalar fermion heat reduction](scalar-fermion-heat-reduction.md), its [review](scalar-fermion-heat-reduction-review.md), [logarithmic valley localization](logarithmic-valley-localization.md), and its [review](logarithmic-valley-localization-review.md) were read. The new step is the transfer of the nested-cutoff argument to the shifted nonnegative scalar forms. The original logarithmic localization source remains unchanged. The [independent review](scalar-logarithmic-localization-review.md) checks all twenty equations, closed forms, massless passages, and the exact soft entropy factors.

## Scalar operator

Fix \(N\ge2\), let \(d=N^2-1\), \(a=\sqrt{32Nd}\), and use the original kinetic and quartic terms \(T,V\). Write \(R^2=\sum_I\operatorname{Tr}X_I^2\), and let the physical regulator mass be \(\mu\ge0\). On scalar bosonic singlets define

\[
\begin{aligned}
\epsilon_F(X)&=\lambda_{\min}F(X),
&M_\mu(X)&=\frac{N\mu^2}{2}R^2,\\
\mathcal H_{\min,\mu}&=T+V+M_\mu+\epsilon_F,
&v_b(X)&=-\frac1b\log\operatorname{Tr}_{\mathcal F_N}e^{-bF(X)},\\
\mathcal A_{b,\mu}&=T+V+M_\mu+v_b,
&b&>0.
\end{aligned}
\tag{1}
\]

The soft-potential parameter \(b\) is independent of the heat time \(t>0\). The notation suppresses rank \(N\) in these scalar operators only. The fermion space used in \(v_b\) is the complete physical space of dimension \(2^{8d}\), but the Hilbert spaces of both scalar operators contain no fermion factor.

The scalar reduction proves the following pointwise and form bounds:

\[
\begin{aligned}
C_*&=90\left(\frac{2\log2}{15}\right)^{2/3},
&\mathcal H_{\min,\mu}&\ge-C_*d,\\
c_b&=\frac{8\log2}{b},
&\epsilon_F-c_bd&\le v_b\le\epsilon_F,\\
\epsilon_F&\ge-aR,
&\mathcal A_{b,\mu}&\ge-(C_*+c_b)d.
\end{aligned}
\tag{2}
\]

These inequalities hold at zero mass and on every invariant Dirichlet restriction. For each fixed \(b\), the soft and minimum potentials differ by a bounded multiplier, so their full and corresponding Dirichlet form domains coincide. They concern the exact scalar potentials. The lower inertia relaxation denoted by \(\mathcal H^\star\) in the scalar reduction does not inherit this stability assertion.

## Common partition

Use precisely the cutoff profile and domains of [logarithmic valley localization](logarithmic-valley-localization.md#definition). To fix every constant, let \(\theta\) be a smooth nondecreasing function, zero below zero and equal to \(\pi/2\) above one, and set

\[
\begin{aligned}
K&=\|\theta'\|_\infty,
&\Delta&=2K,
&\eta&=\frac1{16Nd},
&\lambda&=\frac1{8Nd},
&\ell&=\log(8Nd),\\
\rho&=\sqrt{R^2+N},
&u&=\frac{V}{a\rho},
&y&=\log\frac{\rho}{\sqrt N},
&\zeta_N&=2+\Delta\left(4+\frac y\ell\right).
\end{aligned}
\tag{3}
\]

The symbol \(\zeta_N\) denotes the cutoff threshold called \(t_N(X)\) in that source; it is not a heat time. Define

\[
\begin{aligned}
\chi_{\mathrm v}&=\cos\theta((u-\zeta_N)/\Delta),
&\chi_{\mathrm b}&=\sin\theta((u-\zeta_N)/\Delta),\\
\mathcal V^{\log}_N&=\{u<\zeta_N+2\Delta\},
&\mathcal B^{\log}_N&=\{u>\zeta_N-\Delta\},\\
W_N&=\frac{|\nabla\chi_{\mathrm v}|^2+|\nabla\chi_{\mathrm b}|^2}{2N},
&\chi_{\mathrm v}^2+\chi_{\mathrm b}^2&=1.
\end{aligned}
\tag{4}
\]

The cutoffs and domains depend on neither \(\mu\), \(b\), nor the heat time. Their strict support margins are unchanged. The complete gradient computation in the original localization gives

\[
\begin{aligned}
A_N&=\frac{K^2}{8N^2(\log2)^2},
&D_N&=\frac{K^2}{4N^2\ell^2},\\
\varepsilon_N&=\frac{4\eta}{1-\lambda}
=\frac2{8Nd-1},
&C_N&=\varepsilon_N A_N+8\eta a\sqrt N\,\lambda^3+D_N,\\
\frac{|\nabla u|^2}{2N}&\le\frac{V}{4Nd},
&W_N&\le2\eta V\mathbf1_{\{\zeta_N\le u\le\zeta_N+\Delta\}}+D_N.
\end{aligned}
\tag{5}
\]

In particular \(\varepsilon_N=O(N^{-3})\) and \(C_N=O(N^{-2})\). These are exactly the previous cutoff constants, not new rank-dependent choices.

## Shifted scalar form

The argument applies to either scalar operator through one elementary lemma. Let \(\mathcal Q_\mu=T+V+M_\mu+U\), with invariant locally bounded real potential \(U\), and suppose for constants \(k\ge c\ge0\) that

\[
U(X)\ge-aR-cd,
\qquad
\mathcal Q_\mu\ge-kd,
\qquad
q'[f]:=q_{\mathcal Q_\mu}[f]+kd\|f\|^2\ge0.
\tag{6}
\]

The conclusion is

\[
\boxed{
\|W_N^{1/2}f\|^2
\le\varepsilon_N q_{\mathcal Q_\mu}[f]
+\bigl(C_N+\varepsilon_N kd\bigr)\|f\|^2,
\qquad f\in D(q_{\mathcal Q_\mu}).
}
\tag{7}
\]

Here are the details that allow the original proof to transfer. On a compact core vector supported in \(R\le R_{\max}\), the unrestricted quartic expectation has the terminal estimate

\[
\int V|f|^2
\le q_{\mathcal Q_\mu}[f]+(aR_{\max}+cd)\|f\|^2
\le q'[f]+aR_{\max}\|f\|^2.
\tag{8}
\]

The last inequality uses \(k\ge c\). On the support of every nested cutoff below, \(V\ge2a\rho\ge2aR\), so the shifted multiplication terms satisfy \(V+U+kd\ge V/2\). Define

\[
\begin{aligned}
g_j&=\sin\theta\!\left(\frac{u-2-(j-1)\Delta}{\Delta}\right),
&h_j&=\cos\theta\!\left(\frac{u-2-(j-1)\Delta}{\Delta}\right),\\
E_0(f)&=\int V|f|^2,
&E_j(f)&=\int Vg_j^2|f|^2\quad(j\ge1).
\end{aligned}
\tag{9}
\]

The constant shift has zero IMS error. Positivity of \(q'[h_jf]\), the preceding bulk inequality, and nesting of the cutoffs therefore give exactly

\[
\begin{aligned}
E_j(f)&\le2q'[g_jf]
\le2q'[f]+\lambda E_{j-1}(f),\\
E_j(f)&\le\frac2{1-\lambda}q'[f]
+\lambda^j aR_{\max}\|f\|^2.
\end{aligned}
\tag{10}
\]

For \(j=1\), the preceding expectation is \(E_0\), so (8) supplies the terminal input. For \(j\ge2\), the current transition lies where \(g_{j-1}=1\). The simplification of the geometric sum in the second line is justified by \(q'\ge0\); no positivity of the unshifted scalar operator is assumed.

Use the same radial shell partition \(\{\varphi_s\}\) in \(y\) as in equations (17)–(21) of the original localization. Its physical IMS cost is at most \(A_N\), its shell radius is at most \(\sqrt N\,2^{s+1}\), and its chosen integers obey \(\lambda^{j_s}\sqrt N\,2^{s+1}\le4\sqrt N\lambda^3\). On the final transition, the corresponding \(g_{j_s}\) is one. Summing (10) with the shifted radial IMS identity gives

\[
\begin{aligned}
\int_{\{\zeta_N\le u\le\zeta_N+\Delta\}}V|f|^2
&\le\frac2{1-\lambda}\bigl(q'[f]+A_N\|f\|^2\bigr)
+4a\sqrt N\lambda^3\|f\|^2,\\
\|W_N^{1/2}f\|^2
&\le\varepsilon_N q'[f]+C_N\|f\|^2.
\end{aligned}
\tag{11}
\]

Substituting (6) proves (7) on the compact scalar singlet core. This derivation retains the complete kinetic, quartic, mass, and exact scalar potential in \(q'\).

## Domain and heat comparison

The scalar operators are their semibounded Friedrichs realizations. Compact invariant smooth functions form the defining core at zero mass; the same core for the positive-mass form follows by radial cutoff, the bounded kinetic IMS identity, and dominated convergence for the mass term. On bounded supports the added mass is bounded. The proof is the same core argument as in the original localization, with the nonnegative form \(q'\) replacing the original physical form.

Apply (11) to differences of core approximants. Closedness of multiplication by \(W_N^{1/2}\) then extends it to the full form domain. The strict cutoff margins place each localized compact vector in the corresponding actual Dirichlet core. Since every shifted local form is nonnegative, the localization map extends continuously to their direct sum. It is an \(L^2\) isometry because of (4).

Write \(\mathcal Q^{\nu,D}_\mu\) for the original unshifted scalar Dirichlet operators on \(\nu\in\{\mathrm v,\mathrm b\}\), and set \(B_{N,k}=C_N+\varepsilon_N kd\). Cancelling the common shift after IMS gives

\[
\begin{aligned}
\sum_{\nu=\mathrm v,\mathrm b}
q_{\mathcal Q^{\nu,D}_\mu}[\chi_\nu f]
&\le(1+\varepsilon_N)q_{\mathcal Q_\mu}[f]
+B_{N,k}\|f\|^2,\\
t_N&=\frac{t}{1+\varepsilon_N},\\
\boxed{\quad
\operatorname{Tr}_{\rm bos,sing}e^{-t\mathcal Q_\mu}
\le e^{t_N B_{N,k}}
\sum_{\nu=\mathrm v,\mathrm b}
\operatorname{Tr}_{\rm bos,sing}e^{-t_N\mathcal Q^{\nu,D}_\mu}.
\quad}
\end{aligned}
\tag{12}
\]

At positive mass, the scalar oscillator comparison proves finite heat traces and compact resolvent. Min–max applied to the isometry gives the heat inequality even if some eigenvalues are negative. At zero mass, (12) holds with extended-real traces: if the direct-sum trace is finite, compactness of its shifted form embedding and the isometry imply compactness of the full shifted form embedding, so the same argument applies; otherwise the inequality is automatic. No operator monotonicity of the heat exponential is used.

The mass \(\mu\), the scalar potential, and every kinetic and quartic coefficient are unchanged between the full and local operators in (12). Only the heat time and the displayed scalar prefactor change.

## Exact minimum

Apply (6) with \(U=\epsilon_F\), \(c=0\), and \(k=C_*\). Equations (7) and (12) give

\[
\begin{aligned}
B_N^{\min}&=C_N+\varepsilon_N C_*d,\\
\|W_N^{1/2}f\|^2
&\le\varepsilon_N q_{\mathcal H_{\min,\mu}}[f]
+B_N^{\min}\|f\|^2,\\
Z_{\min,\mu}(t)
&\le e^{t_N B_N^{\min}}
\left[Z_{\min,\mu}^{\mathrm v,D}(t_N)
+Z_{\min,\mu}^{\mathrm b,D}(t_N)\right].
\end{aligned}
\tag{13}
\]

Every trace in (13) is scalar and singlet. The bulk satisfies \(u>\zeta_N-\Delta>2\), hence \(\mathcal H_{\min,\mu}^{\mathrm b,D}\ge T^D+V/2\). The scalar [bosonic heat theorem](bosonic-heat-bound.md#statement), after enlarging the domain and dropping singlet invariance, gives

\[
\begin{aligned}
\mathfrak B_N(s)&=e^{C_{\rm bos}N^2}
\bigl(s2^{-1/3}\bigr)^{-\kappa_N},
&\kappa_N&=\frac{27}{4}(N^2+N-2),\\
Z_{\min,\mu}^{\mathrm b,D}(s)&\le\mathfrak B_N(s),
&\mu&\ge0,\quad s>0,\\
Z_{\min,\mu}(t)
&\le e^{t_N B_N^{\min}}
\left[Z_{\min,\mu}^{\mathrm v,D}(t_N)+\mathfrak B_N(t_N)\right].
\end{aligned}
\tag{14}
\]

There is no fermion multiplicity in \(\mathfrak B_N\). The factor \(2^{-1/3}\) is the exact quartic dilation for replacing \(V\) by \(V/2\). This also proves massless bulk heat finiteness. Since \(\varepsilon_Nd=O(N^{-1})\), the allowance \(B_N^{\min}\) is \(O(N^{-1})\), uniformly in mass.

## Fixed soft parameter

For the exact soft operator fix \(b>0\) throughout the ladder and heat comparison. Set \(k_b=C_*+c_b\). Equations (2) verify both hypotheses in (6), including \(k_b\ge c_b\). Thus

\[
\begin{aligned}
B_N^{\rm soft}(b)&=C_N+\varepsilon_N(C_*+c_b)d,\\
\|W_N^{1/2}f\|^2
&\le\varepsilon_N q_{\mathcal A_{b,\mu}}[f]
+B_N^{\rm soft}(b)\|f\|^2,\\
Z_{b,\mu}(t)
&\le e^{t_N B_N^{\rm soft}(b)}
\left[Z_{b,\mu}^{\mathrm v,D}(t_N)
+Z_{b,\mu}^{\mathrm b,D}(t_N)\right],\\
Z_{b,\mu}^{\mathrm b,D}(s)
&\le e^{s c_bd}\mathfrak B_N(s).
\end{aligned}
\tag{15}
\]

Here \(Z_{b,\mu}(t)=\operatorname{Tr}_{\rm bos,sing}e^{-t\mathcal A_{b,\mu}}\), and likewise for its local traces. The last line retains the soft entropy offset: on the bulk, \(\mathcal A_{b,\mu}\ge T+V/2-c_bd\). There is no additional fermion Hilbert-space factor, but omitting \(e^{s c_bd}\) would be incorrect. At fixed \(b\), the localization allowance is \(O_b(N^{-1})\), uniformly in \(\mu\) and independently of the choice of heat time.

## Soft parameter comparison

Let \(\rho_b(X)=e^{-bF(X)}/\operatorname{Tr}e^{-bF(X)}\). Differentiating the finite-dimensional free energy gives

\[
\frac{d}{db}v_b(X)=\frac{S(\rho_b(X))}{b^2},
\qquad
0\le S(\rho_b(X))\le8d\log2.
\tag{16}
\]

For \(0<b'\le b\), integration gives a pointwise bounded difference, hence a form comparison on the same full or Dirichlet domain:

\[
0\le v_b-v_{b'}
\le8d\log2\left(\frac1{b'}-\frac1b\right),
\qquad
\mathcal A_{b',\mu}\le\mathcal A_{b,\mu}
\le\mathcal A_{b',\mu}
+8d\log2\left(\frac1{b'}-\frac1b\right)I.
\tag{17}
\]

The bounded difference identifies the respective form domains, including at zero mass. In particular, at the physical value \(b=t=\beta\), put \(\beta_N=\beta/(1+\varepsilon_N)\). Min–max gives for either local domain

\[
\begin{aligned}
0&\le\mathcal A_{\beta,\mu}-\mathcal A_{\beta_N,\mu}
\le\varepsilon_N c_\beta d\,I,\\
Z_{\beta,\mu}^{\nu,D}(\beta_N)
&\le Z_{\beta_N,\mu}^{\nu,D}(\beta_N)
\le e^{\beta_N\varepsilon_N c_\beta d}
Z_{\beta,\mu}^{\nu,D}(\beta_N).
\end{aligned}
\tag{18}
\]

The comparison changes only the soft potential parameter while holding the heat time \(\beta_N\) fixed. It does not compare the valley heat trace at times \(\beta_N\) and \(\beta\) for a fixed operator. The latter would require separate thermal control.

Finally, the exact scalar reduction gives the original full-singlet trace bound \(Z_{N,\mu}(\beta)\le Z_{\beta,\mu}(\beta)\). It remains valid at \(\mu=0\) with extended-real traces: first use the finite invariant Dirichlet-ball argument, then exhaust the compact core. The physical and exact scalar Friedrichs heat operators converge strongly under this exhaustion; positive trace lower semicontinuity and Dirichlet min–max pass the bound whenever the scalar trace is finite, while an infinite right side is automatic. The scalar massless stability in (2) is essential for this passage. Applying (15) at the fixed parameter \(b=\beta\), and only then using the first heat inequality in (18) on the valley term, proves

\[
\boxed{
Z_{N,\mu}(\beta)
\le e^{\beta_N B_N^{\rm soft}(\beta)}
\left[
Z_{\beta_N,\mu}^{\mathrm v,D}(\beta_N)
+e^{\beta_N c_\beta d}\mathfrak B_N(\beta_N)
\right].
}
\tag{19}
\]

The soft bulk factor is exactly \(e^{\beta_Nc_\beta d}=\exp(8d\log2/(1+\varepsilon_N))\). It comes from the scalar potential's entropy offset, not from enlarging the scalar Hilbert space. All operators retain the same physical regulator mass. At fixed \(\beta>0\), the localization exponent in front of the brackets is \(O_\beta(N^{-1})\), and the parameter-comparison exponent in (18) is \(O(N^{-1})\).

The combined bulk multiplier can also be simplified exactly:

\[
e^{\beta_N B_N^{\rm soft}(\beta)}e^{\beta_Nc_\beta d}
=2^{8d}e^{\beta_N B_N^{\min}},
\qquad
(1+\varepsilon_N)\beta_Nc_\beta d=8d\log2.
\tag{20}
\]

Thus the bulk entropy contribution is counted once. Rematching the soft parameter only on the valley term, as in (19), preserves this exact bulk factor.

## Scope

Equations (14) and (19) give two rigorously localized versions of the exact scalar route. The first concerns the fermion minimum; the second keeps the exact soft fermion potential and specifies its parameter at every step. Both leave a scalar singlet heat trace on the same enlarged logarithmic valley. The positive-mass comparison is finite, and the zero-mass version is understood with extended-real traces.

The argument does not replace either exact scalar potential by the weaker inertia relaxation, estimate the remaining valley heat trace, remove the change of heat time, or prove any full-sequence rank or thermal limit. The stability shifts are used to justify the proof and appear only through the displayed localization allowances; they are not physical vacuum-energy subtractions.
