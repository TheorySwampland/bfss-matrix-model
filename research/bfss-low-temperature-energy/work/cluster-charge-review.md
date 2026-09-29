# Charged trace review

This independently checks the charged heat-trace consequence in [cluster charge control](cluster-charge-control.md#charged-trace), including its coupled Dirichlet domain, center-dependent oscillator number, and limitation concerning internal singlets. The complete [entry](../ENTRY.md) was read. The oscillator comparison and representation estimate are separate inputs to this audit; their algebraic review is recorded in the source note. A second reviewer independently checked the Casimir domain argument below.

## Verdict

The proposed trace upper bound is valid under its stated local Hamiltonian comparison and invariant-domain hypotheses. Put

\[
\kappa=\frac{\gamma r}{4},\qquad
\phi_N(s)=\frac{\sqrt{(N-2)^2+8s}-(N-2)}4.
\]

The required inputs, on the actual residual \(K\)-singlet Dirichlet space, are

\[
\begin{aligned}
H^D_{\rm loc}&\ge T_c+V_c+H_{\rm int}+\gamma H_{\rm fast}-E_0,\\
H_{\rm fast}&\ge\frac r4 Q_{\rm ref}(c)+\frac r4\phi_N(C_{\rm int})-\frac{6N^2M^2}{r}.
\end{aligned}
\]

Here the chosen internal domain and \(H_{\rm int}\) are invariant under the internal \(K=S(\prod_iU(n_i))\) action, while \(Q_{\rm ref}(c)\) acts only on centers and fast variables. Under these hypotheses,

\[
\begin{aligned}
Z^D_{\rm loc}(\beta)\le{}&
e^{\beta(E_0+6\gamma N^2M^2/r)}
2^{8(K-1)}Z_c(\beta)\coth(\beta\gamma r/8)^{16p_c}\\
&\times\operatorname{Tr}_{\rm int}
e^{-\beta(H_{\rm int}+\kappa\phi_N(C_{\rm int}))}.
\end{aligned}
\]

The factor \(2^{8(K-1)}\) is present when the relative-center fermions are excluded from \(H_{\rm int}\). It must be omitted if those same modes are already included in the internal trace.

## Longitudinal mass absorption

There is a useful sharper version when the local comparison retains the original full longitudinal internal regulator. The exact reference error gives

\[
\frac{Nm^2}{2}\sum_i\operatorname{Tr}A_{i,1}^2+\gamma H_{\rm fast}
\ge\frac{\gamma r}{2}Q_{\rm ref}
+\sum_i\left(\frac{Nm^2}{2}-\frac{6\gamma(N-n_i)}r\right)\operatorname{Tr}A_{i,1}^2.
\]

If \(r\ge24\gamma/m^2\), the right side is at least

\[
\frac{\gamma r}{2}Q_{\rm ref}
+\frac{Nm^2}{4}\sum_i\operatorname{Tr}A_{i,1}^2.
\]

Thus the scalar error \(6\gamma N^2M^2/r\) can be omitted when the internal Hamiltonian in the trace is reduced by precisely half the original longitudinal mass term. In the local comparison whose transverse internal masses already have half strength, the resulting internal mass is isotropically \(m/\sqrt2\). The center regulator and other recorded errors are unaffected.

The earlier connecting-Yukawa condition \(r\ge16/(\varepsilon m^2)\) automatically supplies this absorption for \(0<\gamma\le1-\varepsilon\), because \(24\varepsilon\gamma\le24\varepsilon(1-\varepsilon)\le6<16\). The independent reference condition \(r\ge16M\) and the quartic-recovery condition still apply. After absorption, split \(\gamma rQ_{\rm ref}/2\) into \(\kappa Q_{\rm ref}+\kappa\phi_N(C_{\rm int})\) by the same joint spectral argument. All subsequent trace steps remain unchanged.

## Casimir domain

The Casimir is the self-adjoint operator furnished by the compact-group representation, with the inherited Lie algebra metric. It is not a separate differential operator given an independently chosen angular boundary condition.

Let \(\Omega\subset B\times C\) be the original slow region, where \(B\) is the chosen internal domain and \(C\) is center space. The internal amplitude and spectral-gap constraints are invariant under conjugation inside each block. On the full unconstrained reduced Hilbert spaces, zero extension \(J\) therefore obeys

\[
J U_\Omega(k)=U_{B\times C}(k)J\qquad(k\in K).
\]

It intertwines every isotypic projection \(P_\lambda\), and hence every spectral projection of \(C_{\rm int}\). For nonnegative Borel \(\phi\),

\[
\begin{aligned}
\|\phi(C_{{\rm int},B\times C})^{1/2}J\Psi\|^2
&=\sum_\lambda\phi(c_\lambda)\|P_\lambda J\Psi\|^2\\
&=\sum_\lambda\phi(c_\lambda)\|P_\lambda\Psi\|^2
=\|\phi(C_{{\rm int},\Omega})^{1/2}\Psi\|^2.
\end{aligned}
\]

The equality includes the criterion for membership in the form domain. Thus the nonlocal Casimir penalty acquires no boundary term under extension. Ordinary \(H_0^1\) zero extension preserves the local kinetic and multiplication-potential forms. Min–max consequently permits enlargement to the product domain and then removal of the residual singlet restriction.

Internal rotations alone do not generally preserve the total-singlet subspace. The intertwining argument must first be made on the unconstrained spaces, as above. The internal Casimir and its spectral projections do commute with the diagonal total \(K\) action and therefore restrict to total singlets.

Likewise, the deduction \(Q_{\rm ref}\ge\phi_N(C_{\rm int})\) uses joint functional calculus: the two nonnegative operators strongly commute, and their joint spectrum satisfies \(c\le2q^2+(N-2)q\). It does not use an order-preservation assertion for an arbitrary function of noncommuting operators.

## Center-dependent fast trace

On the enlarged product domain, the comparison operator is a tensor sum of

\[
H_{\rm int}+\kappa\phi_N(C_{\rm int})
\quad\text{and}\quad
T_c+V_c+\kappa Q_{\rm ref}(c).
\]

The internal factor can therefore be traced separately. The number operator need not commute with \(T_c\). Its fiber trace is nevertheless uniform:

\[
\operatorname{Tr}_{\rm fast}e^{-\beta\kappa Q_{\rm ref}(c)}
=\frac{(1+e^{-\beta\kappa})^{16p_c}}
{(1-e^{-\beta\kappa})^{16p_c}}
=\coth(\beta\gamma r/8)^{16p_c}.
\]

The numerator counts the sixteen complex fermionic excitation modes per cross eigenpair, and the denominator counts the sixteen real bosonic oscillators. The reference vacuum is invariant, so no additional gauge character enters this ordinary fiber trace.

For a finite fixed Hermite compression of the fast space, scalar center heat kernels and trace Golden–Thompson give

\[
\operatorname{Tr}e^{-\beta(T_c+V_c+\kappa Q_{\rm ref}(c))}
\le Z_c(\beta)\sup_c\operatorname{Tr}_{\rm fast}e^{-\beta\kappa Q_{\rm ref}(c)}.
\]

Min–max bounds the compressed fiber trace by the complete fiber trace. Increasing Hermite form cores then gives the same inequality on the full fast Hilbert space, as in the [compact trace review](cluster-compact-trace-review.md#infinite-dimensional-heat-trace). A symmetric Trotter proof with Schatten Hölder is an equivalent route. Neither proof assumes a pointwise operator-valued partial-trace inequality.

The reference frequencies may be extended positively beyond the original ordered center region, for example using \(\max\{r,|c_j-c_i|\}\). This preserves the displayed fiber trace and permits enlargement to all center space. No comparison to the physical fast Hamiltonian outside the original region is required. No derivative of this extension is taken in the trace argument.

## Singlet limitation

Write the internal representation decomposition as

\[
\mathcal H_{\rm int}=\bigoplus_\lambda V_\lambda\otimes\mathcal M_\lambda,
\qquad
H_{\rm int}=\bigoplus_\lambda1_{V_\lambda}\otimes h_\lambda.
\]

Then the retained trace is exactly

\[
Z_{\rm int}^{\rm ch}
=\sum_\lambda\dim(V_\lambda)
e^{-\beta\kappa\phi_N(c_\lambda)}
\operatorname{Tr}_{\mathcal M_\lambda}e^{-\beta h_\lambda}.
\]

The internal singlet trace is only the trivial-representation term. Compact-group invariance imposes no comparison between the multiplicity heat traces for different \(\lambda\).

At fixed rank, fixed internal operator and domain, and fixed \(\gamma>0\), its finite ordinary heat trace does imply \(Z_{\rm int}^{\rm ch}\to Z_{\rm sing}\) as \(r\to\infty\), by dominated convergence in the representation sum. More precisely, if \(c_{\min}>0\) is the smallest nonzero internal Casimir and \(Z_{\rm all}=\operatorname{Tr}_{\rm int}e^{-\beta H_{\rm int}}\), then

\[
0\le Z_{\rm int}^{\rm ch}-Z_{\rm sing}
\le e^{-\beta\gamma r\phi_N(c_{\min})/4}
(Z_{\rm all}-Z_{\rm sing}).
\]

If no nontrivial representation occurs, the two traces agree identically. The finite-rank bound gives no uniform estimate for \(Z_{\rm all}/Z_{\rm sing}\), and therefore does not justify interchanging this convergence with the prescribed first rank limit.

For a concrete abstract counterexample, use \(N=3\), \(K=S(U(2)\times U(1))\), and an internal Hilbert space consisting of one singlet plus one center-neutral \(SU(2)\) adjoint. Give the singlet energy \(A>0\) and the adjoint energy zero. This is a nonnegative \(K\)-invariant Hamiltonian on a fixed four-dimensional Hilbert space. With the inherited normalization, the adjoint Casimir is four, so

\[
Z_{\rm sing}=e^{-\beta A},\qquad
Z_{\rm int}^{\rm ch}=e^{-\beta A}
+3e^{-\beta\kappa(\sqrt{33}-1)/4}.
\]

Their ratio is unbounded as \(A\to\infty\) at fixed \(K,\beta,\kappa\). The cross Fock space can supply the dual adjoint: one excitation in each orientation gives \(\operatorname{Hom}(\mathbb C,\mathbb C^2)\otimes\operatorname{Hom}(\mathbb C^2,\mathbb C)\), which contains that adjoint. Thus the example is compatible with the representation needed for total-singlet coupling. Even if a zero-energy internal singlet is imposed, an arbitrary charged multiplicity gives an unbounded ratio under the abstract hypotheses.

This counterexample disproves a universal singlet replacement based only on invariance and the Casimir penalty. It does not disprove a BFSS-specific charged-sector estimate, a BFSS thermal limit, or the target low-temperature law. Such an estimate remains an additional analytic requirement, alongside the unresolved high-amplitude coverage problem. The reviewed trace bound is local and conditional on the established Hamiltonian comparison; it supplies neither missing step by itself.

## Highest-weight extension

The subsequent [highest-weight degree estimate](cluster-charge-control.md#highest-weight-degree) also passes. The internal central torus acts trivially, so every internal highest weight has zero sum in each block. If such a weight is a sum of \(q\) cross roots, let \(s_i\) count its positive root endpoints in block \(i\). Central neutrality makes the negative endpoint count equal to \(s_i\). With

\[
h_i(\lambda)=\frac12\sum_{a\in i}|\lambda_a|,
\qquad
d_K(\lambda)=\max\left\{\sum_i h_i(\lambda),2\max_i h_i(\lambda)\right\},
\]

one has \(h_i\le s_i\), \(\sum_i s_i=q\), and \(2s_i\le q\), the last inequality because a cross root has at most one endpoint in each block. Hence \(q\ge d_K(\lambda)\). Duality preserves all \(h_i\), so total-singlet coupling gives \(Q_{\rm ref}\ge\mathcal D_{\rm int}\), where \(\mathcal D_{\rm int}=\sum_\lambda d_K(\lambda)P_\lambda\).

Zero extension intertwines every \(P_\lambda\), as already proved. It therefore preserves the quadratic form of \(\mathcal D_{\rm int}\), and also that of \(\max\{\phi_N(C_{\rm int}),\mathcal D_{\rm int}\}\), by the same nonnegative isotypic sum. These operators commute with the invariant internal Hamiltonian and the reference number. Every trace argument above consequently remains valid with either stronger penalty, including longitudinal regulator absorption. The internal \(2\rho_n\) example is consistent: its positive weight sum is \(\lfloor n^2/4\rfloor\), its Casimir is \(2n(n^2-1)/3\), and the wedge of all positive adjoint root vectors is a highest-weight vector of that type. This verifies the stated distinction between order \(N^2\) and order \(N^{3/2}\) excitation bounds when \(n\) is proportional to \(N\).

There is also a separable consequence. On the product of internal block domains, let \(H_{\rm int}=\sum_i H_i\) and let \(\mathcal L_i\) act by \(h_i\) on the \(SU(n_i)\) type of block \(i\). Since \(\mathcal D_{\rm int}\ge\sum_i\mathcal L_i\), weakening the penalty to this sum gives the exact factorization

\[
\operatorname{Tr}_{\rm int}e^{-\beta\sum_i(H_i+\kappa\mathcal L_i)}
=\prod_i\operatorname{Tr}_{i}e^{-\beta(H_i+\kappa\mathcal L_i)}.
\]

Each factor includes all internal representations and retains the ambient-rank coefficients of its block Hamiltonian. A rank-one block contributes one. Relative-center fermions remain in the external factor already recorded. This produces a valid product of charged block traces, not a product of internal singlet traces. The finite-rank convergence and abstract counterexample remain applicable: in the explicit \(SU(2)\) adjoint example, \(\mathcal D_{\rm int}=2\), so its penalty is still finite while the singlet energy can tend to infinity.
