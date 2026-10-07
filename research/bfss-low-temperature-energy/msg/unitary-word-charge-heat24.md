# Unitary word charge heat comparison

The symmetric word frame extends to an irreducible external representation occurring in a tensor power of the matrix representation. Its Berry connection is an adjoint Lie connection up to an exponentially small derivative-row error. Consequently the tensor derivative has a normal cost linear in tensor degree and a tangential cost controlled by the representation's quadratic Casimir.

For fixed positive mass, fixed operator-norm cap, and fixed positive collective inertia, representations of tensor degree \(O(N)\) and Casimir \(O(N^2)\) have local multiplicity heat at most the original same-rank singlet heat times \(\exp[O(N^{3/2}\log N)]\), uniformly on compact positive inverse-temperature intervals. All original fermions and multiplication interactions are retained. The result remains a Dirichlet comparison on the specified region; it supplies no localization or estimate on the small-inertia complement.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read for this continuation. The construction reuses the finalized [adjoint word frame](unitary-word-adjoint-heat23.md) and its [complete review](unitary-word-adjoint-heat-review23.md). The root proposed the boundary-word reduction and tensor Berry decomposition; Lacia derived the complete signed reduction, summed error, polar normalization, Casimir estimate, and heat consequence below. The same existing collaborator checked the boundary signs, coefficient map, and exact tensor decomposition during derivation. These shared checks do not replace the subsequent complete-source review.

## Domain and representation

Let \(N\ge2\), \(d=N^2-1\), and \(\mathcal M_N=M_N(\mathbb C)\) with unnormalized Hilbert–Schmidt inner product. The gauge action on \(\mathcal M_N\) is conjugation. For \(R,g>0\), use the invariant open set

\[
\mathcal I_X=\sum_{I=1}^9\operatorname{ad}_{X_I}^2,
\qquad
\Omega=\left\{X:\max_I\|X_I\|_{\rm op}<R,\quad
\mathcal I_X|_{\mathcal M_N^0}>gI\right\}.
\tag{1}
\]

The inertia has no kinetic factor \(1/N\). Fix an integer \(s\ge1\) and a fixed isometric intertwining inclusion \(V_\lambda\hookrightarrow\mathcal M_N^{\otimes s}\) of one irreducible representation. Let \(H_\lambda^\Omega\) be the original Hamiltonian acting componentwise on
\([L^2(\Omega)\otimes\mathcal F_N\otimes V_\lambda]^{SU(N)}\), with Dirichlet form domain. Define \(Z_\lambda^\Omega(\beta)=\operatorname{Tr}e^{-\beta H_\lambda^\Omega}\), and let \(Z_s(\beta)\) denote the original full-singlet partition function; the subscript on \(Z_s\) means singlet, whereas the standalone integer \(s\) is tensor degree.

The invariant external-\(V_\lambda\) trace is the multiplicity trace of the **dual** representation \(V_\lambda^*\) in \(L^2(\Omega)\otimes\mathcal F_N\). It carries no factor \(\dim V_\lambda\). Dualizing preserves the Casimir and the available tensor degree, since \(\mathcal M_N\) is self-dual. The adjoint case has no distinction because it is self-dual.

Write \(C_\lambda\) for the quadratic Casimir in the normalization
\(\sum_a d\rho_\lambda(it^a)^*d\rho_\lambda(it^a)=C_\lambda I\). Thus \(C_{\rm adj}=2N\), with the scalar summand of \(\mathcal M_N\) having Casimir zero.

If \(\Omega\) is empty, all claimed comparisons are immediate. Otherwise \(g<36R^2\). Set

\[
\delta=\frac{\sin^2(1)g}{36R^2},\qquad r=1-\delta,\qquad
M=\left\lceil8\delta^{-1}\log(N+s)\right\rceil,\qquad
L=2M,\qquad K=19^L.
\tag{2}
\]

All these parameters remain fixed under coordinate differentiation. This even length satisfies
\(r^M\le(N+s)^{-8}\), \(r^{L-1}\le r^M\le(4N^4)^{-1}\), and \(t:=N^2r^L\le1/2\). In particular, it satisfies every mixing threshold used by the finalized adjoint construction.

## Base frame

Use the nineteen letters \(0,(I,+),(I,-)\), with matrices \(I,U_I,U_I^*\), probabilities \(1/2,1/36,1/36\), and \(U_I=e^{iX_I/R}\). Their symmetric lazy channel is

\[
\Phi=\frac12\operatorname{Id}
+\frac1{36}\sum_I
(\operatorname{Ad}_{U_I}+\operatorname{Ad}_{U_I^*}),
\qquad
\|\Phi-P_0\|_{2\to2}\le r,
\qquad
P_0(A)=\frac{\operatorname{Tr}A}{N}I.
\tag{3}
\]

For words \(w\) of length \(L\), with product matrix \(U_w\) and product probability \(p_w\), define
\(Be_w=\sqrt{p_w}U_w\), \(S=BB^*\), and \(W=B^*S^{-1/2}\). For a word length \(h\ge0\), write \(S_h=\mathbb E|U_w\rangle\!\rangle\langle\!\langle U_w|\), so \(S=S_L\). The Choi mixing estimate and the complete derivative estimate from the adjoint source give

\[
\begin{gathered}
\|S_h-I/N\|_{\rm op}\le Nr^h,\qquad
\frac1{2N}I\le S\le\frac3{2N}I,\qquad W^*W=I,\\
\sum_\alpha(\partial_\alpha W)^*(\partial_\alpha W)
\le q_W I,\qquad
q_W=\frac{8NL^2}{R^2},\\
\left(\sum_\alpha\|\partial_\alpha S\|_{\rm op}^2\right)^{1/2}
\le\frac{N\sqrt d\,L}{3R}r^{L-1}.
\end{gathered}
\tag{4}
\]

Here \(\alpha=(I,a)\) runs through all \(9d\) coordinates. The Choi bound is valid also for \(h=0\); only lengths at least \(M\) will be replaced by \(I/N\) below. The proof of the \(W\) bound depends on \(r^{L-1}\le(4N^4)^{-1}\), rather than equality with the older choice of length. Equation (2) therefore permits its direct reuse. Every estimate in (4) is stable under tensoring with a finite auxiliary fiber.

## Boundary word reduction

Define the raw connection, the two mean Maurer–Cartan matrices of one letter, and their finite geometric sum by

\[
\mathcal R_\alpha=B\,\partial_\alpha B^*,
\qquad
\mu_\alpha=\mathbb E_u[(\partial_\alpha u)u^*],
\qquad
\nu_\alpha=\mathbb E_u[u^*(\partial_\alpha u)]
=-\mu_\alpha,
\qquad
C_\alpha=\sum_{k=0}^{M-1}\Phi^k\mu_\alpha.
\tag{5}
\]

The equality \(\nu_\alpha=-\mu_\alpha\) follows from pairing \(u\) with \(u^*\) with the same probability and differentiating \(u^*u=I\). Each \(\mu_\alpha\), and hence each \(C_\alpha\), is traceless and anti-Hermitian. The scalar letter has zero derivative.

For a derivative insertion at position \(k\), write a word as \(U=P u Q\), where the independent prefix and suffix have lengths \(k\) and \(h=L-1-k\). Let \(\mathsf L_A(Z)=AZ\) and \(\mathsf R_A(Z)=ZA\). The exact contribution of that insertion is

\[
\begin{aligned}
\mathcal R_{\alpha,k}
&=\mathbb E_{P,u}\!
\left[\mathsf L_{Pu}\,S_h\,\mathsf L_{P(\partial_\alpha u)}^*\right]\\
&=\mathbb E_{u,Q}\!
\left[\mathsf R_{uQ}\,S_k\,\mathsf R_{(\partial_\alpha u)Q}^*\right].
\end{aligned}
\tag{6}
\]

For \(k<M\), the suffix length satisfies \(h\ge M\). Replacing \(S_h\) by \(I/N\), and using \(u(\partial_\alpha u)^*=-(\partial_\alpha u)u^*\), gives a left multiplication. For \(k\ge M\), the prefix length is at least \(M\); replacing \(S_k\) by \(I/N\) gives a right multiplication. Right multiplications compose in reverse order, so the latter leading matrix is \(Q^*(\partial_\alpha u)^*uQ=-Q^*u^*(\partial_\alpha u)Q\). Consequently

\[
\begin{aligned}
\mathcal R_{\alpha,k}
&=-\frac1N\mathsf L_{\Phi^k\mu_\alpha}
+E_{\alpha,k},&&0\le k<M,\\
\mathcal R_{\alpha,k}
&=+\frac1N\mathsf R_{\Phi^{L-1-k}\mu_\alpha}
+E_{\alpha,k},&&M\le k<L,\\
\|E_{\alpha,k}\|_{\rm op}
&\le\frac{Nr^M}{18R}.
\end{aligned}
\tag{7}
\]

The inverse of a random word has the same law, because the letters are inverse-paired and independently sampled. Thus the average \(\mathbb E_Q\operatorname{Ad}_{Q^*}\) is \(\Phi^h\), as used in the second line. For the error bound, only the two letters attached to the coordinate's spatial index can be differentiated; their total probability is \(1/18\). Duhamel's formula gives \(\|\partial_\alpha U_I\|_{\rm op}\le1/R\), since \(\|t^a\|_{\rm op}\le1\), and multiplication by every other letter is unitary. Combining this with the Choi remainder in (4) proves the last line.

Both halves in (7) sum over the same set of powers \(0,\ldots,M-1\). Since \(\operatorname{ad}_C=\mathsf L_C-\mathsf R_C\),

\[
\mathcal R_\alpha
=-\frac1N\operatorname{ad}_{C_\alpha}
+\Delta\mathcal R_\alpha,
\qquad
\left(\sum_\alpha\|\Delta\mathcal R_\alpha\|_{\rm op}^2\right)^{1/2}
\le\frac{LN\sqrt d}{6R}r^M.
\tag{8}
\]

The factor \(3\sqrt d\) in this row estimate is the square root of the full coordinate count \(9d\); it has not been dropped.

For a coordinate tangent \(H=(H_1,\ldots,H_9)\), the map \(\mu(H)=\sum_\alpha H^\alpha\mu_\alpha\) is explicitly

\[
\begin{aligned}
\mu(H)
&=\frac{i}{36R}\sum_I\int_0^1
\left(\operatorname{Ad}_{e^{itX_I/R}}
-\operatorname{Ad}_{e^{-itX_I/R}}\right)H_I\,dt,\\
\|\mu\|_{\mathrm{HS\ row}\to\mathrm{HS}}
&\le\frac1{6R},
\qquad
\|C\|_{\mathrm{HS\ row}\to\mathrm{HS}}
\le\frac1{6R\delta}.
\end{aligned}
\tag{9}
\]

The first norm uses \(\|H\|^2=\sum_I\|H_I\|_{\rm HS}^2\). Each conjugation is an isometry, the nine-index sum costs at most three, and the factor \(2/36\) gives \(1/6\). The second estimate uses tracelessness and the convergent geometric bound \(\sum_{k=0}^{M-1}r^k\le\delta^{-1}\).

For any unitary representation \(V_\lambda\), the coefficient Gram matrix of \(C_\alpha\) in the orthonormal real basis \(it^a\) is at most \(1/(36R^2\delta^2)\) times identity. It follows, without any commutativity assumption on the generators, that

\[
\sum_\alpha
\|d\rho_\lambda(C_\alpha)v\|^2
\le\frac{C_\lambda}{36R^2\delta^2}\|v\|^2.
\tag{10}
\]

Indeed the coefficient map acts on the vector of generator applications and is a contraction up to the stated scalar. On all of \(\mathcal M_N\), this gives the useful derivative-row constant
\(q_0=2N/(36R^2\delta^2)=N/(18R^2\delta^2)\) for the family \(\operatorname{ad}_{C_\alpha}\). The scalar summand contributes zero.

## Polar connection error

The actual Berry connection and a dimensionless normalization are

\[
A_\alpha=W^*\partial_\alpha W
=S^{-1/2}\mathcal R_\alpha S^{-1/2}
+S^{1/2}\partial_\alpha S^{-1/2},
\qquad
T=\frac1{\sqrt N}S^{-1/2},
\qquad
\|T\|\le\sqrt2,\quad \|T-I\|\le2t.
\tag{11}
\]

The matrix \(A_\alpha\) is anti-Hermitian because \(W^*W=I\). The bound on \(T-I\) follows from \(NS=I+E\), \(\|E\|\le t\le1/2\), and scalar functional calculus. Inserting (8), the first term in (11) becomes
\(-T\operatorname{ad}_{C_\alpha}T+NT\Delta\mathcal R_\alpha T\). Its difference from \(-\operatorname{ad}_{C_\alpha}\) has derivative-row norm bounded by the first two terms on the right below. The last term comes from the inverse-square-root derivative:

\[
\begin{aligned}
\left(\sum_\alpha
\|S^{1/2}(\partial_\alpha S^{-1/2})z\|^2\right)^{1/2}
&\le\frac{LN^2\sqrt d}{\sqrt3R}r^{L-1}\|z\|,\\
\left(\sum_\alpha
\|(A_\alpha+\operatorname{ad}_{C_\alpha})z\|^2\right)^{1/2}
&\le
\left[
\frac{LN^2\sqrt d}{3R}r^M
+2(\sqrt2+1)t\sqrt{q_0}
+\frac{LN^2\sqrt d}{\sqrt3R}r^{L-1}
\right]\|z\|.
\end{aligned}
\tag{12}
\]

For the first line, the resolvent estimate
\(\|D(S^{-1/2})[B]\|\le\sqrt2N^{3/2}\|B\|\), the bound \(\|S^{1/2}\|\le\sqrt{3/(2N)}\), and (4) give exactly the coefficient displayed. For the conjugation error, use
\(T\operatorname{ad}_C T-\operatorname{ad}_C=(T-I)\operatorname{ad}_C T+\operatorname{ad}_C(T-I)\), the derivative-row bound \(q_0\), and (11). The remaining raw error is (8) multiplied on both sides by \(S^{-1/2}\), of squared norm at most \(2N\).

Since \(\sqrt d\le N\), \(r^{L-1}\le r^M\), \(L\ge2\), \(N\ge2\), and \(0<\delta<1\), the bracket in (12) is at most \(2LN^3r^M/(R\delta)\). Therefore

\[
\boxed{
A_\alpha=-\operatorname{ad}_{C_\alpha}+E_\alpha,
\qquad
\sum_\alpha E_\alpha^*E_\alpha\le e^2I,
\qquad
e=\frac{2LN^3}{R\delta}r^M.
}
\tag{13}
\]

For clarity, the two raw and normalization terms in (12) contribute at most \((1/3+1/\sqrt3)LN^3r^M/R\). The conjugation term divided by \(LN^3r^M/(R\delta)\) is at most \(2(\sqrt2+1)/(\sqrt{18}L\sqrt N)<1/2\). These bounds establish the convenient factor two in (13). No generic Berry connection is assumed to be Lie-valued: its Lie part and complete residual are explicitly derived.

## Tensor derivative

Let \(D_\alpha=(I-WW^*)\partial_\alpha W\), so
\(\partial_\alpha W=WA_\alpha+D_\alpha\) and \(W^*D_\alpha=0\). For \(W_s=W^{\otimes s}\),

\[
\partial_\alpha W_s
=W_s\sum_{j=1}^s A_\alpha^{(j)}
+\sum_{j=1}^s
W^{\otimes(j-1)}\otimes D_\alpha
\otimes W^{\otimes(s-j)}.
\tag{14}
\]

For each \(\alpha\), every normal insertion is orthogonal to the full range of \(W_s\), and distinct normal insertions are mutually orthogonal. This remains true for arbitrary entangled tensor inputs: in a cross inner product, one slot contains \(W^*D_\alpha=0\). Hence the squared derivative norm is the sum of the tangential squared norm and all normal squared norms.

The normal sum is at most \(s q_W\|v\|^2\). On \(V_\lambda\), the Lie part of \(\sum_j A_\alpha^{(j)}\) is \(-d\rho_\lambda(C_\alpha)\). The residual part has derivative-row norm at most \(s e\), by Cauchy–Schwarz over tensor positions and (13). The Lie and residual pieces need not be orthogonal; using twice their squared norms gives

\[
\begin{aligned}
\sum_\alpha\|(\partial_\alpha W_s)v\|^2
&\le Q_{\lambda,s}\|v\|^2,\qquad v\in V_\lambda,\\
Q_{\lambda,s}
&=\frac{8sNL^2}{R^2}
+\frac{C_\lambda}{18R^2\delta^2}
+2s^2e^2\\
&\le
\frac{8sNL^2}{R^2}
+\frac{C_\lambda}{18R^2\delta^2}
+\frac{8L^2}{R^2\delta^2(N+s)^8}.
\end{aligned}
\tag{15}
\]

The last line uses \(s^2N^6\le(N+s)^8\) and \(r^{2M}\le(N+s)^{-16}\). Every row inequality above is an operator inequality, so it remains valid after tensoring with the full fermion fiber. In particular, (15) applies to arbitrary fermion-valued sections and does not require a product state or a fermion vacuum.

## Physical form comparison

Each \(W(X)\) is covariant in exactly the sense proved in the adjoint source: \(W(VXV^*)\operatorname{Ad}_V=W(X)\). Therefore \(W_s(X)\rho_\lambda(V)\), on the fixed intertwining inclusion, has the corresponding covariance. Its \(K^s\) coefficient functions convert an equivariant section with external factor \(V_\lambda\) into \(K^s\) ordinary physical singlets. The resulting map

\[
\mathscr W_\lambda:
[L^2(\Omega)\otimes\mathcal F_N\otimes V_\lambda]^{SU(N)}
\longrightarrow
\left([L^2(\Omega)\otimes\mathcal F_N]^{SU(N)}\right)^{\oplus K^s}
\tag{16}
\]

is an exact Hilbert-space isometry. It acts only on the external representation factor and commutes pointwise with the full Yukawa operator and the scalar mass and quartic potentials. All their expectations are exactly preserved.

At each fixed \(N,s\), the region is bounded, the matrix potentials are bounded, and both Dirichlet form domains are the invariant parts of \(H_0^1(\Omega)\) with finite fibers. The fixed inclusion of \(V_\lambda\) is independent of \(X\). The frame is smooth on \(\Omega\), and (15) gives the uniform first-derivative bound required to extend \(\mathscr W_\lambda\) from the equivariant compact smooth core to the full form domain. Haar averaging supplies equivariant core approximants. Neither boundary regularity nor extension of the frame across the boundary is needed. Zero extension and Rellich compactness give compact resolvent, just as in the adjoint proof.

For every \(\varepsilon>0\), the product rule, (15), and the physical kinetic coefficient \(1/(2N)\) imply

\[
\begin{aligned}
q_{H_s^{\Omega,\oplus K^s}}[\mathscr W_\lambda\Psi]
&\le q_{H_\lambda^\Omega}[\Psi]
+\varepsilon q_T[\Psi]
+\frac{1+\varepsilon^{-1}}{2N}Q_{\lambda,s}\|\Psi\|^2\\
&\le(1+\varepsilon)q_{H_\lambda^\Omega}[\Psi]
+a_{\lambda,s}\|\Psi\|^2,\\
a_{\lambda,s}
&=\frac{32\varepsilon d}{m^2}
+\frac{1+\varepsilon^{-1}}{2N}Q_{\lambda,s}.
\end{aligned}
\tag{17}
\]

Here the ambient bound \(T\le H_{N,m}+32d/m^2\), established in the [operator audit](../work/operator-audit.md#confinement-estimate), survives tensoring with the external factor and Dirichlet restriction. No charged Gibbs kinetic bound or positivity assertion for the charged Hamiltonian is assumed. The Cartesian derivative estimate retains all angular connection terms.

## Normalized heat comparison

Put \(\vartheta=\beta/(1+\varepsilon)\). Form min–max applied to (17), followed by Dirichlet monotonicity in the target singlet space, gives

\[
\boxed{
Z_\lambda^\Omega(\beta)
\le K^s e^{\vartheta a_{\lambda,s}}Z_s^\Omega(\vartheta)
\le K^s e^{\vartheta a_{\lambda,s}}Z_s(\vartheta).
}
\tag{18}
\]

Indeed the indexed eigenvalues of the \(K^s\)-copy target obey
\(\lambda_j^{\rm target}\le(1+\varepsilon)\lambda_j^{\rm source}+a_{\lambda,s}\), which is precisely the direction required after exponentiating scalar eigenvalues and summing. No operator-monotonicity assertion for exponentials is used.

For \(I=[\beta_-,\beta_+]\Subset(0,\infty)\), use the established original-singlet energy bound from [interacting rank control, equation (4)](../work/interacting-rank-control.md#gibbs-moment):
\[
\mathcal E_{m,I}
=\sup_{N\ge2}\sup_{u\in[\beta_-/2,\beta_+]}
\frac{\operatorname{Tr}_s(H_{N,m}e^{-uH_{N,m}})}
{N^2Z_s(u)}<\infty.
\]
For \(0<\varepsilon\le1\), integrating that energy bound between \(\vartheta\) and \(\beta\) yields the same-temperature comparison

\[
\boxed{
\log\frac{Z_\lambda^\Omega(\beta)}{Z_s(\beta)}
\le sL\log19+
\frac{\beta}{1+\varepsilon}
\left[
\left(\frac{32d}{m^2}+\mathcal E_{m,I}N^2\right)\varepsilon
+\frac{1+\varepsilon^{-1}}{2N}Q_{\lambda,s}
\right],
\qquad\beta\in I.
}
\tag{19}
\]

The convention \(\log0=-\infty\) handles a zero source heat trace. The denominator is the full prescribed singlet partition function with unchanged rank, mass, coupling, fermion space, and original inverse temperature.

Fix \(R,g>0\) and a constant \(B<\infty\). Uniformly over representations with an inclusion of degree \(1\le s\le BN\) and \(C_\lambda\le BN^2\), equations (2) and (15) give \(L=O_{R,g,B}(\log N)\) and \(Q_{\lambda,s}=O_{R,g,B}(N^2\log^2N)\). Taking \(\varepsilon=L/\sqrt N\le1\) for sufficiently large \(N\) in (19) proves

\[
\boxed{
\sup_{\beta\in I}
\log\frac{Z_\lambda^{\Omega_{N,R,g}}(\beta)}{Z_s(\beta)}
\le C_{m,I,R,g,B}N^{3/2}\log N=o(N^2).
}
\tag{20}
\]

The copy entropy is \(sL\log19=O(N\log N)\), while the unshifted scalar kinetic allowance \(Q_{\lambda,s}/(2N)\) is \(O(N\log^2N)\). The larger \(N^{3/2}\log N\) rate includes the cost of returning to the original inverse temperature.

## Scope

The proof controls a genuine local heat trace for each specified irreducible external representation. Its essential new step is the boundary-word cancellation in (7)–(8); tensoring a generic frame without this Lie reduction would leave a quadratic tensor-degree connection cost. The present argument keeps the exact normal orthogonality and bounds the remaining tangential derivative by the actual Casimir and an explicit residual.

No assertion about removal of the operator-norm cap is made here. The theorem also supplies no Gibbs localization in \(\Omega\), estimate on the small-inertia complement, unrestricted charged-to-singlet comparison, or automatic passage to a mixture of arbitrary representations. The constants depend on positive mass through the original confinement and energy estimates. No mass-uniform bound, full-sequence pressure or energy limit, regulator-removal limit, or low-temperature coefficient follows from this local result alone.
