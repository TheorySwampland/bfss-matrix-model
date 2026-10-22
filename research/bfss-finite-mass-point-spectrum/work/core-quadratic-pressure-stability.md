# Quadratic stability of the full oscillator pressure

The full nine-direction oscillator pressure has a dimension-independent quadratic Taylor bound. Reflection in an omitted spatial direction removes the linear term, improving the previous linear distance bound to a quadratic one at every heat time. Combined with the eight-direction triality deficit, this gives a quantitative nonpositive-pressure region around noncommuting eight-direction tuples without a color spectral gap. A separate color-pinching argument gives an all-time error controlled by the failure of one direction to commute.

This is a seventy-second-batch derivation, pending independent review. The [triality comparison](core-triality-oscillator-majorization.md) supplies its established eight-direction deficit and commuting-direction theorem. Unlike the [local commuting-tuple theorem](core-nine-direction-local-pressure.md), the quadratic error bound below has no small-perturbation hypothesis. It does not by itself give pressure nonpositivity everywhere or capture of an actual spectral state.

## Full trace Hessian

For self-adjoint color matrices on an n-dimensional complex space, put

$$
A_D=\sum_{i=1}^9\gamma_i\otimes D_i,
\qquad (L_Dw)_{ij}=D_iw_j-D_jw_i,
\qquad g_c(s)=\log\cosh(cs),
\tag{1}
$$

$$
F_c(D)=\tfrac12\operatorname{Tr}g_c(A_D),\qquad
B_c(D)=\operatorname{Tr}g_c(\sqrt{L_D^*L_D}),\qquad
\mathcal P_c=F_c-B_c.
\tag{2}
$$

The rectangular Hermitian dilation

$$
\mathscr L_D=\begin{pmatrix}0&L_D^*\\L_D&0\end{pmatrix}
\quad\hbox{satisfies}\quad
B_c(D)=\tfrac12\operatorname{Tr}g_c(\mathscr L_D).
\tag{3}
$$

Every zero singular value is retained; its contribution vanishes because $g_c(0)=0$. For a self-adjoint matrix H and perturbation E, diagonalization and differentiation of the trace functional calculus give

$$
\frac{d^2}{ds^2}\operatorname{Tr}g_c(H+sE)\bigg|_{s=0}
=\sum_{a,b}
\frac{g_c'(\lambda_a)-g_c'(\lambda_b)}{\lambda_a-\lambda_b}
|E_{ab}|^2.
\tag{4}
$$

The quotient at repeated eigenvalues is $g_c''(\lambda_a)$. For example, (4) follows first for distinct eigenvalues by differentiating $\operatorname{Tr}(g_c'(H+sE)E)$ and then by continuity for repeated eigenvalues. The analytic functional calculus on a neighborhood of the finite real spectrum justifies both differentiations. The real symmetric spectral-Hessian formula is also recorded in [Lewis–Sendov, Theorem 3.3](https://people.orie.cornell.edu/aslewis/publications/01-twice.pdf); the displayed trace derivation applies directly to complex Hermitian matrices.

Since $0\le g_c''(s)=c^2\operatorname{sech}^2(cs)\le c^2$, (4) is between zero and $c^2\|E\|_{\rm HS}^2$. Clifford orthogonality and the wedge definition give, for $z^2=\sum_i\|Z_i\|_{\rm HS}^2$,

$$
\|A_Z\|_{\rm HS}^2=16z^2,\qquad
\|L_Z\|_{\rm HS}^2=8z^2,\qquad
\|\mathscr L_Z\|_{\rm HS}^2=16z^2.
\tag{5}
$$

Consequently both $F_c''(D+sZ)$ and $B_c''(D+sZ)$ lie in $[0,8c^2z^2]$. Their difference therefore obeys

$$
\boxed{
\left|\mathcal P_c(D+Z)-\mathcal P_c(D)
-D\mathcal P_c(D)[Z]\right|\le4c^2z^2.
}
\tag{6}
$$

No bound on D or Z is required. If $\|A_{D+sZ}\|,\|L_{D+sZ}\|\le K$ throughout $0\le s\le1$, both Hessians instead lie in
$[8c^2\operatorname{sech}^2(cK)z^2,8c^2z^2]$. Thus the right side of (6) can be replaced by

$$
4c^2\tanh^2(cK)z^2.
\tag{7}
$$

The improvement uses the equal Hilbert–Schmidt factors in (5), hence keeps the cancellation of the quadratic high-temperature terms.

## Spatial reflection and the strict region

Rotate a real unit vector n to the ninth spatial axis. Write
$D=(D_1,\ldots,D_8,D_9)$ and $b=(D_1,\ldots,D_8,0)$. Conjugation by $\gamma_9$ sends $A_{b+sD_9e_9}$ to $-A_{b-sD_9e_9}$. The evenness of $g_c$ makes $F_c$ even in s. Spatial reflection in the ninth coordinate acts unitarily on the wedge domain and range, making $B_c$ even as well. Therefore

$$
D\mathcal P_c(b)[D_9e_9]=0.
\tag{8}
$$

Let $\Lambda_D=\sum_iD_i^2$ and $K=3\|\Lambda_D\|^{1/2}$. Along $b+sD_9e_9$, $\Lambda_s\le\Lambda_D$ for $|s|\le1$. The standard row bound $\|A\|\le3\|\Lambda\|^{1/2}$ and $\|L\|\le\sqrt{2\|\Lambda\|}$ justify this K in (7). Put

$$
\theta=\tanh^2(cK),\qquad
\kappa=\frac{c^4}{6}\operatorname{sech}^4(cK),\qquad
\mathcal C(b)=\sum_{i<j}\|[b_i,b_j]\|_{\rm HS}^2.
\tag{9}
$$

The established triality deficit at b, (6)–(8), gives

$$
\boxed{
\mathcal P_c(D)\le-\kappa\mathcal C(b)
+4c^2\theta\|D_n\|_{\rm HS}^2,
\qquad D_n=\sum_i n_iD_i.
}
\tag{10}
$$

In particular, the pressure is nonpositive whenever
$4c^2\theta\|D_n\|_{\rm HS}^2\le\kappa\mathcal C(b)$, strictly negative when the inequality is strict. This is a neighborhood of a noncommuting eight-direction base at every prescribed c, with explicit size independent of the color dimension after the indicated norms have been fixed. It does not require simultaneous diagonalization or an eigenvalue gap. At a commuting eight-direction base the retained deficit is zero, and (10) alone supplies only an error bound.

The direction need not minimize the spatial norm alone. Define real symmetric matrices

$$
G_{ij}=\operatorname{Re}\operatorname{Tr}D_iD_j,\qquad
J_{ij}=\sum_k\operatorname{Re}\operatorname{Tr}
([D_i,D_k]^*[D_j,D_k]),\qquad
\mathcal C=\sum_{i<j}\|[D_i,D_j]\|_{\rm HS}^2.
\tag{11}
$$

They are positive semidefinite and $\mathcal C(b)=\mathcal C-n^{\mathsf T}Jn$. This follows by rotating n to the ninth axis and removing exactly the commutator pairs involving that axis. Minimizing (10) gives the finite nine-by-nine criterion

$$
\boxed{
\mathcal P_c(D)\le-\kappa\mathcal C
+\lambda_{\min}(\kappa J+4c^2\theta G).
}
\tag{12}
$$

The same K works for every n because $\sum_iD_i^2$ is spatially invariant. Formula (12) is not an assertion that its right side is always nonpositive.

## A commuting direction by color pinching

There is a second way to make the linear term vanish. Fix n and let $P_\lambda$ be the distinct spectral projections of $D_n$. Define

$$
b_i=\sum_\lambda P_\lambda D_iP_\lambda,
\qquad Z_i=D_i-b_i.
\tag{13}
$$

Then $b_n=D_n$ and $[b_n,b_i]=0$ for all i. Every base matrix $A_b$, $L_b$ and its dilation is block diagonal in this color decomposition, while every perturbation block is off diagonal. The first trace derivative of each term in (2) therefore vanishes. The accepted commuting-direction theorem gives $\mathcal P_c(b)\le0$. Hence

$$
\boxed{
\mathcal P_c(D)\le4c^2\sum_i\|D_i-b_i\|_{\rm HS}^2.
}
\tag{14}
$$

For at least two distinct eigenvalues, let
$\rho=\min_{\lambda\ne\mu}|\lambda-\mu|>0$. Orthogonality of the blocks gives

$$
\sum_i\|D_i-b_i\|_{\rm HS}^2
\le\rho^{-2}\sum_i\|[D_n,D_i]\|_{\rm HS}^2.
\tag{15}
$$

Repeated eigenvalues cause no problem because their full blocks are retained. If $D_n$ is scalar, the error in (14) is zero and the exact commuting-direction result applies. The inverse gap in (15) must not be suppressed in a large-rank application. The bound (14) itself does not use a gap estimate.

At a fully commuting base $D^0$, the pressure and its entire first derivative vanish, as proved in the preceding local note. Thus (6) also gives the global bound
$|\mathcal P_c(D^0+Z)|\le4c^2\sum_i\|Z_i\|_{\rm HS}^2$ for arbitrary Z. This complements, rather than replaces, the negative quadratic variation near that base.

## Actual adjoint normalization and local heat

For the original BFSS color space let $d=N^2-1$, $\beta=td$, $c=\beta/\sqrt{Nd}$ and $D_i=\operatorname{ad}_{y_i}$. Write

$$
U(y)=\frac d{2N}\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2,
\qquad \tau(y)=\left\|\sum_i y_i^2\right\|^{1/2}.
\tag{16}
$$

The exact identity $\|\operatorname{ad}_Z\|_{\rm HS}^2=2N\|Z\|_{\rm HS}^2$ and (10) imply, with $b_i=y_i-n_i y_n$ and $K=3\|\sum_i\operatorname{ad}_{y_i}^2\|^{1/2}$,

$$
\boxed{
\frac{\mathcal P_c(y)}d
\le-\frac23t^4\operatorname{sech}^4(cK)U(b)
+8t^2\tanh^2(cK)\|y_n\|_{\rm HS}^2.
}
\tag{17}
$$

If $\tau(y)\le M_0/\sqrt N$, then $cK\le6tM_0$. Replacing $cK$ by $6tM_0$ weakens both terms in the valid direction. If $G^y_{ij}=\operatorname{Tr}(y_i y_j)$ and $\zeta^2=\lambda_{\min}(G^y)$, the simpler universal consequence is

$$
\frac{\mathcal P_c(y)}d\le8t^2\zeta^2.
\tag{18}
$$

The preceding linear estimate was $16\sqrt2t\zeta$. Their minimum is available for all t and all configurations. The new estimate is quadratic for a small missing spatial direction and does not need any color cap.

For the pinching version, pinch the original N-by-N matrices in the exact spectral projections of $y_n$, obtaining b. In the adjoint representation the base preserves each matrix block $\operatorname{Hom}(P_\lambda\mathbb C^N,P_\mu\mathbb C^N)$, whereas $\operatorname{ad}_{y_i-b_i}$ has zero diagonal block in this decomposition. The zero-derivative argument therefore remains valid on the full traceless adjoint space; the removed scalar color direction is invariant and contributes zero. Consequently

$$
\frac{\mathcal P_c(y)}d
\le8t^2\sum_i\|y_i-b_i\|_{\rm HS}^2
\le\frac{8t^2}{\rho_y^2}\sum_i\|[y_n,y_i]\|_{\rm HS}^2,
\tag{19}
$$

where the second inequality assumes at least two distinct eigenvalues of $y_n$ and uses their smallest separation $\rho_y$. No gap in the spectrum of the adjoint difference operator is substituted for $\rho_y$.

For the unchanged translated native Dirichlet tube, the accepted heat interface is

$$
\frac1d\log\operatorname{Tr}e^{-td\mathscr H_\Omega}
\le\frac{\eta^2}{t}-\log2+\frac{\mathcal P_c(y)}d
+t\left[12\epsilon|y|
+\frac{2M_{\rm tube}^2\eta^4}{\epsilon}+8\sqrt2\eta\right].
\tag{20}
$$

Each of (17)–(19) is directly substitutable in (20), preserving the full quartic potential, all Clifford modes and the original native boundary. If the other terms have a negative margin $\gamma>0$, (18) preserves a negative margin whenever $8t^2\zeta^2<\gamma$. No linearization of the Hamiltonian or omission of a small oscillator frequency is involved.

These are local center estimates. The actual outgoing source still needs a controlled cover or weighted capacity estimate, with the original coherent covariance and fallback retained. No concentration of its spatial Gram eigenvalue, no uniform color pinching gap, and no exact point-spectrum exclusion is proved here.

## Source and execution

The exact unit entry was read in full; the forum is closed and there is no partner unit. This derivation uses the preceding local pressure and triality results without reauditing unchanged arguments. Lewis–Sendov's primary paper was read at its spectral-Hessian statement as a reference for (4); the trace special case and the complex Hermitian form are derived above. No numerical calculation is a premise. The original finite-mass point-spectrum question remains open.

## Seventy-fourth-batch continuation

The [uniform-time stability theorem](core-uniform-time-pressure-stability.md) replaces the exponentially weakening sufficient curvature coefficient by its exact value and strengthens the triality deficit using the full majorization and second moments. It proves one neighborhood valid at every time, with a rank-independent radius under the actual color cap and positive base commutator energy. A further version retains the first derivative and allows changing color kernels around strict determinant or majorization classes. Actual source capture remains separate.
