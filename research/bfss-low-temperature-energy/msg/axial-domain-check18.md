# Axial domain check 18

This is the narrow independent review of residual equivariance, finite external representation, and the closure statements in equations (24)–(27) of [the axial draft](../work/ordered-axial-supercharge.md). The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [continuation instruction](continuation18.md) were read. The relevant sections of the [operator audit](../work/operator-audit.md), [operator review](../work/operator-review.md), [ordered kinetic source](../work/ordered-oblique-block-kinetic.md), and [kinetic review](../work/ordered-oblique-block-kinetic-review.md) were consulted without repeating their full audits. A delegated independent check of the residual representation and section transition reached the same conclusion.

**Verdict: pass for this scope.** No substantive domain, external-representation, or residual-equivariance defect was found. The conclusion uses the draft's deliberately restricted claim: equation (25) is a compact-core integral identity, while equations (24) and (26) identify the closures of the complete forms. It does not extend the separate kinetic, quartic, and indefinite Yukawa integrals term by term to every vector in the massless form domain.

## External representation

Let \(E\) be a finite-dimensional unitary \(SU(N)\) representation, \(\mathcal F_N\) the complete fermion space, and \(\Omega\) the chosen invariant open ambient region. The relevant Hilbert space is

\[
\mathscr H_{\Omega,E}
=\bigl[L^2(\Omega)\otimes\mathcal F_N\otimes E\bigr]^{SU(N)}.
\]

The ambient operators are \(Q_\alpha\otimes I_E\). Each commutes with the total gauge action: its color indices are fully contracted, and it acts trivially on \(E\). The traced compact-core supersquare is valid before gauge projection, as independently established in the operator review. Hence tensoring that identity by \(I_E\) and restricting to total invariants is legitimate, even though a single untraced supersymmetry relation on a charged ambient sector may retain a Gauss term.

The orbital charge on the slice is the complete finite coefficient generator \(G_{\rm F}+G_{\rm ext}\). It need not preserve an internal or cross fermion factor. Nothing in the claimed isometry, symmetry, or closure uses such preservation, commutativity of different charges, a Casimir bound, or uniformity in the representation dimension. A representation with nontrivial central character may give a zero invariant space because the bosonic and fermionic adjoint actions have trivial center action; this is harmless vacuity, not a failure of the identity.

Strictly, the notation \(H_N\) in the external-sector discussion denotes the same ambient differential expression, tensored by \(I_E\), and its corresponding form, not tensoring the already singlet-restricted operator from the problem and then imposing a new charge. The text's explicit “before Gauss projection” statement supplies the correct interpretation. The physical problem is recovered by \(E=\mathbb C\).

## Residual equivariance

For \(h\in H=S(U(p)\times U(q))\), the adjoint action preserves \(\mathfrak k\) and \(\mathfrak m\) and acts orthogonally on their real Hilbert–Schmidt coordinates. Write these orthogonal actions as \(R_{\mathfrak k}\) and \(R_{\mathfrak m}\), with the natural repeated actions on the nine block and eight cross coordinate copies. The commutator definitions give

\[
L_1(h\cdot B)=R_{\mathfrak m}L_1(B)R_{\mathfrak m}^{-1},
\qquad
M(h\cdot B)=R_{\mathfrak m}M(B)R_{\mathfrak m}^{-1},
\]

\[
C_{h\cdot Y}=R_{\mathfrak k}^{(9)}C_YR_{\mathfrak m}^{-1},
\qquad
D(h\cdot B)=R_{\mathfrak m}^{(8)}D(B)R_{\mathfrak m}^{-1}.
\]

The derivative, Clifford, and finite-charge slots transform with the corresponding dual actions. Every color slot in (17) is contracted, including the anticommutator term. The multiplication \(W\) is gauge covariant, and \(\mathfrak p=\det_{\mathbb C}e\) is invariant. Thus (17) preserves the residual equivariant core.

A change of local coset section has transition function in \(H\). It changes the slice coordinates by the residual adjoint action and the coefficient vector by its unitary action. With the stated choice that the coset section depends only on the coset coordinate, the transition function is independent of \(B,Y\). The fixed-coset \(B,Y\) derivatives therefore acquire no omitted derivative of a transition function. The body orbital derivative accounts for the corresponding coefficient action. This is enough for patching; a global trivialization of the coset bundle is not required.

Internal collisions do not affect these statements. The upper and lower spectral subspaces are separated, the cross map \(L_1\) stays invertible, and the positive density \(\mathfrak p\) stays smooth. No internal eigenbasis is used.

## Compact core and closure

Let \(\mathscr C_{\Omega,E}\) be the invariant compact smooth core supported in \(\Omega\), and let \(\widetilde{\mathscr C}_{\Omega,E}\) be the residual equivariant compact smooth slice core. The associated-bundle coordinate map, coefficient-frame change, and multiplication by \(\mathfrak p\) give an isometry \(U\) between the Hilbert spaces and a bijection of these cores. Compact support is preserved because the gauge group is compact. Multiplication by the positive smooth \(\mathfrak p\) and its inverse preserves compact smoothness, even when a compact support meets internal collisions.

On \(\widetilde{\mathscr C}_{\Omega,E}\), each pulled-back \(\widetilde Q_\alpha\) is symmetric. For the finite column \(\mathcal Q_{\min}\), this directly proves closability. Indeed, if \(f_n\to0\) and \(\mathcal Q_{\min}f_n\to(v_1,\ldots,v_{16})\), then for every core vector \(g\),

\[
\langle v_\alpha,g\rangle
=\lim_n\langle\widetilde Q_\alpha f_n,g\rangle
=\lim_n\langle f_n,\widetilde Q_\alpha g\rangle=0.
\]

Density gives \(v_\alpha=0\). Its closed graph therefore defines the closed nonnegative form in (26), with the form norm

\[
\|f\|^2+\frac1{16}\sum_\alpha\|\widetilde Q_\alpha f\|^2.
\]

This is precisely the completion of the compact core in the pulled-back ambient energy norm, by (24). Consequently \(U\) identifies the Dirichlet Friedrichs closure on \(\Omega\) with (26). On an arbitrary open region this is a Dirichlet boundary restriction, not an assertion that the unrestricted global operator has that boundary condition. Here “Dirichlet form” is used in that boundary-condition sense. No Markov property is claimed or needed.

The finite-column formulation is the correct one: it does not claim that the column closure domain equals the intersection of separately closed component domains, and it does not require essential self-adjointness of any individual \(Q_\alpha\) on \(\Omega\). No boundary regularity is needed when the Dirichlet object is defined by closure of the compact core.

## Expanded form and regulator

The full kinetic formula in (25) follows from the previously checked exact ordered kinetic identity with the complete finite charge. The density change contributes the scalar term \((\Delta_B\mathfrak p)/\mathfrak p\), which vanishes. The angular expression has no density correction because \(C_Y^*\nabla_B\mathfrak p=0\). The unchanged quartic and Yukawa multiplications then give (25).

It is essential, and correctly stated, that (25) is an equivalent **core expression**. The massless closed form is defined by its nonnegative supersquare closure; separate divergent positive and negative terms are not assigned values by that definition. Equations (24)–(26) do not require such an assignment.

Put \(\rho^2=|B|^2+|Y|^2\). The original positive regulator is gauge invariant and is taken by \(U\) to multiplication by \(Nm^2\rho^2/2\), because block and cross spaces are orthogonal. Thus (27) is the closed nonnegative form sum on

\[
\mathcal D(q_{{\rm D},m})
=\mathcal D(q_{\rm D})\cap
\{f:\rho f\in L^2\}.
\]

This domain is dense because it contains the compact core. If one wants the additional statement that it is also the closure of the massive compact-core expression, the usual radial-cutoff argument supplies it without an extra boundary assumption. Ambient gauge-invariant cutoffs \(\chi_R\) have \(\|[Q_\alpha,\chi_R]\|=O(R^{-1})\); the corresponding estimate survives under \(U\). They approximate a vector in both the massless form norm and the regulator norm. For each fixed cutoff, compact-core approximants may be multiplied by a second cutoff with fixed bounded radial support, where the regulator is bounded. This proves convergence in the combined form norm while preserving the original Dirichlet core.

## Scope

This review validates the domain and representation portion of the axial claim, conditional on the exact compact-core pullback (17) being verified in the parent audit. It supplies no rank-uniform estimate for the cubic term, no live child-energy comparison, no thermal trace factorization, and no conclusion about the prescribed sequence of limits.
