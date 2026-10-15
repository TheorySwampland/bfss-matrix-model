# Compatible source Fourier graph

Date: 2026-10-16. Batch: 051. Status: a source-specific point-spectrum estimate for the actual physical charge-form dual, using two Fourier moments in the physical spectral energy. It controls the complete removable point correction and its energy derivative in the physical charge graph, without counting eigenvalues or bounding a globally position-weighted point projector. It also identifies the additional regularity needed beyond the accepted first-time-moment comparison. This is a criterion for an actual compatible stationary residual; the missing sharp-energy residual is not constructed here. The deduction awaits independent review.

The unit [entry](../ENTRY.md) was read in full. The physical compatibility is the charge Green identity in [actual comparison pole cancellation](actual-comparison-pole-cancellation.md). The earlier [point-window estimate](stationary-residual-point-window.md) uses three Hilbert-space energy derivatives. The present estimate permits a charge-form-dual source and replaces that hypothesis by the two Fourier moments specified below. The same preparation has an unconditional, distinct packet-family graph estimate in [prepared point energy graph](prepared-point-energy-graph.md).

## Physical source and energy localization

Let $H=\mathbb H_h\ge0$ be the actual normalized physical BFSS Hamiltonian, and let $Q_\alpha^2=H$ be any physical supercharge. The unscaled convention is included. Set

$$
\mathscr D=D((1+H)^{1/2}),\qquad
\|u\|_{\mathscr D}=\|(1+H)^{1/2}u\|,
\qquad
\mathscr D^*\text{ its Hilbert-pivot dual}.
\tag{1}
$$

The map $(1+H)^{-1/2}:\mathscr D^*\to\mathscr H$ is the canonical isometry. It is fixed while differentiating physical spectral energy. This graph is defined by the physical charge form, rather than by an unrestricted kinetic estimate.

Suppose a stationary comparison field $P(e)$ and its complete weak residual obey

$$
r(e)=(H-e)P(e),\qquad r(e)\in\mathscr D^*.
\tag{2}
$$

Retain all physical complementary components and any conormal interface distribution. Assume the actual weighted charge Green pairing is valid with every point eigenvector in an open interval $J$. It then gives, for the full physical eigenprojection $P_\lambda$,

$$
P_\lambda r(e)=(\lambda-e)a_\lambda(e),
\qquad a_\lambda(e)=P_\lambda P(e),
\qquad P_\lambda r(\lambda)=0.
\tag{3}
$$

The first and last projections of the dual source mean its eigenvector pairings. When identifying the removable values below with the given comparison field itself, also require its eigenvector pairings to be continuous in $e$; the usual $C^1$ opposite weighted charge-graph hypothesis on $P$ supplies this condition. Equation (3), not an arbitrary compact support condition, supplies the required compatibility. For the SU(3) sectors covered by the existing eigenvector moment theorem, the opposite weighted charge graphs with $2<q<5/2$ suffice for the Green pairing. Their constants do not enter the estimates after (3) is established. Completeness of that pairing outside its established physical source class is not assumed.

Take $\chi\in C_c^\infty(J)$, equal to one on the observation interval $J_0$, and define an energy-localized Hilbert source on the whole real line by

$$
f(e)=\chi(e)(1+H)^{-1/2}r(e),
\tag{4}
$$

extended by zero. For every point eigenvalue of $H$,

$$
P_\lambda f(\lambda)=0.
\tag{5}
$$

Inside $J$, this follows from (3). Outside the support of $\chi$, it follows from the extension. Consequently the construction below includes the entire point spectrum, including atoms outside $J$, without a separate far-window estimate. At $e\in J_0$, its numerator is still the original source.

Use the Fourier convention

$$
\widehat f(t)=\frac1{2\pi}\int_{\mathbb R}e^{-ite}f(e)\,de,
\qquad f(e)=\int_{\mathbb R}e^{ite}\widehat f(t)\,dt.
\tag{6}
$$

The sufficient regularity hypothesis is

$$
M_j:=\int_{\mathbb R}|t|^j\|\widehat f(t)\|\,dt<\infty,
\qquad j=0,1,2.
\tag{7}
$$

Finite source columns are allowed; their operator norms can be used in (7). The physical eigenvalue number and multiplicity never occur in these moments.

## Orthogonal Fourier quotient

Let $P_{\mathrm p}$ be the complete physical point projection. Define the norm-convergent integral

$$
B(e)=-i\int_{\mathbb R}t\int_0^1
e^{it(1-s)e}e^{itsH}P_{\mathrm p}\widehat f(t)\,ds\,dt.
\tag{8}
$$

Unitarity and orthogonality imply

$$
\boxed{
\|B(e)\|\le M_1,\qquad
\|B'(e)\|\le\tfrac12M_2.
}
\tag{9}
$$

Indeed, the derivative inserts $it(1-s)$, whose integral over $s\in[0,1]$ is $|t|/2$. Dominated convergence proves continuous differentiability in the same operator norm. This argument also works when the point spectrum has infinitely many distinct energies in the energy-localization window; no finiteness premise is needed for (8)–(9).

For each point eigenvalue, the scalar fundamental theorem of calculus and (5) give

$$
\begin{aligned}
P_\lambda B(e)
&=\frac{P_\lambda[f(e)-f(\lambda)]}{\lambda-e}
=\frac{P_\lambda f(e)}{\lambda-e},\qquad e\ne\lambda,\\
P_\lambda B(\lambda)&=-P_\lambda f'(\lambda),\\
P_\lambda B'(\lambda)&=-\tfrac12P_\lambda f''(\lambda).
\end{aligned}
\tag{10}
$$

Thus (8) is precisely the complete removable point quotient. The exponential in $H$ performs the orthogonal summation before the norm is taken. No sum of separate eigenvector norms or eigenvalue-gap denominator appears.

This proof uses no inverse of the matching matrix. A genuine pole of that inverse may remain; (8) controls the compatible product, not the inverse by itself.

## Actual charge graph

The spectral coefficients in (10) satisfy the exact identities

$$
\begin{aligned}
(1+H)B(e)&=P_{\mathrm p}f(e)+(1+e)B(e),\\
(1+H)B'(e)&=P_{\mathrm p}f'(e)+B(e)+(1+e)B'(e).
\end{aligned}
\tag{11}
$$

Their right sides belong to $\mathscr H$. Spectral calculus therefore proves $B,B'\in D(H)$, including at an eigenenergy, and proves continuity of both families in this operator domain. The physical point correction

$$
A(e)=(1+H)^{1/2}B(e)
\tag{12}
$$

belongs to $\mathscr D$ and is $C^1$ there. For $e\in J_0$, its spectral coefficients are exactly

$$
P_\lambda A(e)=\frac{P_\lambda r(e)}{\lambda-e},
\tag{13}
$$

with the removable values prescribed by (10). This is the point component to subtract from a stationary comparison field when selecting the scattering normalization orthogonal to the actual eigenspace.

Combining (9) and (11) gives the physical graph estimates

$$
\boxed{\begin{aligned}
\|A(e)\|_{\mathscr D}
&\le\|f(e)\|+(1+|e|)M_1,\\
\|A'(e)\|_{\mathscr D}
&\le\|f'(e)\|+M_1+\tfrac12(1+|e|)M_2.
\end{aligned}}
\tag{14}
$$

In particular these estimates control $\|A\|+\|Q_\alpha A\|$ and the corresponding derivative, with a fixed numerical factor. They hold for the full point correction without an output spectral cutoff. The additional energy graph follows here from the compatible residual equation, not from an unfiltered graph bound on an arbitrary prepared error.

There is also the useful interpolation estimate

$$
\|A(e)\|^2
\le M_1\bigl[\|f(e)\|+(1+|e|)M_1\bigr],
\tag{15}
$$

and its derivative counterpart follows from the second lines of (9) and (11). Equation (14) is usually simpler on a bounded normalized-energy interval. For unscaled energies bounded by $\Lambda$, it displays an explicit factor $1+\Lambda$; it must not be replaced by an energy-independent constant.

## Fifth-order scale

Suppose the actual compatible source has an energy localization of width $O(h)$, and its normalized form-dual version (4) has the form

$$
f_h(e)=h^6g_h\!\left(\frac{e-e_h}{h}\right),
\qquad
\int_{\mathbb R}(1+|t|^2)\|\widehat g_h(t)\|\,dt\le C,
\tag{16}
$$

where the observation energy and the localization support remain in a fixed bounded normalized-energy interval. The energy cutoff is included in $g_h$; its derivatives are not omitted. A direct change of variables gives

$$
M_0=O(h^6),\qquad M_1=O(h^5),\qquad M_2=O(h^4),
\qquad \|f_h'\|=O(h^5).
\tag{17}
$$

Consequently

$$
\boxed{
\|A_h(e)\|_{\mathscr D_h}=O(h^5),\qquad
\|A_h'(e)\|_{\mathscr D_h}=O(h^4).
}
\tag{18}
$$

This is the required size of the point contribution for the fifth-order comparison, in a genuine physical energy derivative. It has no $h^{-61}$ factor, no angular cutoff, and no eigenvalue-spacing assumption. The source must satisfy (2), (3), and (16); the result does not assert that the existing time-dependent binary construction already has this stationary source.

For a single Hilbert-valued column, a uniform $H^{5/2+\epsilon}(\mathbb R;\mathscr H)$ bound on $g_h$ is sufficient for (16), by Cauchy–Schwarz and Plancherel. A more precise sufficient endpoint norm is

$$
\|g_h\|_{B^{5/2}_{2,1}}
\asymp\|\Delta_{\le0}g_h\|_{L^2}
+\sum_{k\ge1}2^{5k/2}\|\Delta_kg_h\|_{L^2},
\tag{19}
$$

where $\Delta_k$ is a fixed Fourier-frequency dyadic decomposition. On $|t|\asymp2^k$,

$$
\int_{|t|\asymp2^k}|t|^2\|\widehat g_h(t)\|\,dt
\le C2^{5k/2}\|\Delta_kg_h\|_{L^2}.
\tag{20}
$$

Summation proves the claim. These Hilbert-space statements also apply to a finite source column in its Hilbert–Schmidt norm. For an operator-valued source in a general seed space, (16) itself is the sufficient assumption; no Banach-valued Plancherel assertion is used. In particular, ordinary $H^{5/2}$ regularity alone is not the endpoint condition in (19).

## Compact physical observation

For a fixed smooth physical cutoff $\eta$, the exact charge Leibniz rule gives

$$
\|\eta u\|_{\mathscr D_h}
\le C\bigl(\|\eta\|_\infty+h\|\nabla\eta\|_\infty\bigr)
\|u\|_{\mathscr D_h}.
\tag{21}
$$

Thus every compact weak-form observation with its actual bounded lift inherits (18), with the lift and cutoff norms displayed. For example, for a compact form-domain column $L$,

$$
\begin{aligned}
|q_H[L,\eta A]-e\langle L,\eta A\rangle|
&\le(1+|e|)\|L\|_{\mathscr D}\|\eta A\|_{\mathscr D},\\
\partial_e\{q_H[L,\eta A]-e\langle L,\eta A\rangle\}
&=q_H[L,\eta A']-e\langle L,\eta A'\rangle
-\langle L,\eta A\rangle.
\end{aligned}
\tag{22}
$$

If a physical matching row also subtracts its volume source, that exact source term must be retained. Its form-dual norm is controlled directly. A moving collar, a growing lift graph, or an energy-dependent lift contributes its own displayed factors and product-rule derivatives. Equation (22) is a source-specific compact-row estimate; it is not a uniform inverse of the matching matrix or a universal boundary trace estimate.

No global positive position weight is asserted for $A$. A compact source or compact row can use (14) and (21) without first estimating $\rho^qP_{\mathrm p}\mathbf1_{(0,\Lambda]}$. Global outgoing energy differentiation remains a different step.

## Time moment and limit convention

The Fourier variable in (6) is dual to the physical spectral energy of the residual (2). It must not be identified with an auxiliary scalar modulation parameter merely because both formulas contain exponentials.

Even after a genuine identification of that spectral source, the accepted terminal defect bound $\|\mathcal F_h^\sharp(t)\|\le Ch^6(1+t)^{-3}$ gives a finite first absolute time moment but only a logarithmically divergent upper bound for the second absolute moment. It therefore does not by itself prove (16). An additional positive power of time decay, a proved cancellation in the Fourier moment, or a different actual stationary construction would suffice. The present calculation pinpoints this missing amount of regularity without assigning it to the existing comparison.

The point normalization is also essential. Formula (13) is the real removable quotient. Freezing $r(e)$ and then taking $(H-e-i\gamma)^{-1}r(e)$ at $e=\lambda$ does not select the value in (10), and its energy derivative may have a vertical boundary layer. One must keep the explicit removable point term, as above, or construct a jointly varying complex source satisfying the full compatibility at the same inverse parameter. The [prepared point graph](prepared-point-energy-graph.md) supplies an unconditional example of the latter for the actual matched global domain-valued source, while expressly keeping packet differentiation separate from a sharp-energy trace.

The continuous pole-subtracted inverse, its source-specific derivative, and the stationary residual realization remain independent requirements. No counting estimate, pole cancellation, or compact-row bound here supplies them.
