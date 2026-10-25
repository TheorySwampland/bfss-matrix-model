# Thermal mixedness and the actual inertia

## Result and scope

The actual Yukawa thermal density has a gauge-suppression bound controlled by a double commutator map of the spatial tuple. This controls the thermal commutator matrix without asserting an operator lower bound for the mixedness matrix itself. On a native matrix cap, the resulting thermal scale is at most $2tM_0$, substantially smaller than a bound obtained from the largest Yukawa frequency.

A separate sharp trace inequality couples fermion entropy to mixedness. The excess mixedness above the full inertia spectrum pays a definite free-energy debit. An exact resolvent expansion of the same debit retains the curvature matrix entries and their inertia weights, at every time and without a matrix cap.

These comparisons use the original full Gaussian thermal density and the same physical time. They strengthen a configuration-dependent upper comparison; they do not prove that its complete spatial integral is small. They do not transfer a Gaussian covariance formula to a compressed Yukawa exponential. The positive uncompressed comparison-phase obstruction and the proper-color problem remain distinct. New batch-95 conclusions await independent review.

## Actual matrix and time

Let $V$ be the real traceless Hermitian color space with its trace metric, $d=N^2-1$, and use its complexification for the self-adjoint operators $D_i=\operatorname{ad}_{y_i}$. Distinguish the spatial covariance from the Yukawa one-body matrix:

$$
\begin{gathered}
A_{\rm sp}=\sum_i|y_i\rangle\langle y_i|,\qquad
Q_y=\sum_i y_i^2,\qquad
r^2=\operatorname{Tr}Q_y=\operatorname{Tr}A_{\rm sp},\qquad
\alpha_y=\|A_{\rm sp}\|,\\
\Lambda_y=\sum_iD_i^2,\qquad
\mathsf A_y=\sum_{i=1}^9\gamma_i\otimes D_i,\qquad
\operatorname{Tr}_{\rm spin}\mathsf A_y^2=16\Lambda_y,\\
\beta=td,\qquad
\delta_F=(Nd)^{-1/2},\qquad
c=\beta\delta_F=t\sqrt{d/N}.
\end{gathered}
\tag{1}
$$

For the actual full thermal covariance, put

$$
\begin{gathered}
g(z)=\operatorname{sech}^2\sqrt z,\qquad
f(z)=\log(2\cosh\sqrt z),\\
S_y=I+K_y^2=g(c^2\mathsf A_y^2),\qquad
M_y=\operatorname{Tr}_{\rm spin}S_y,\qquad T_y=\operatorname{Tr}S_y,\\
F_y=\log Z_F(y,\beta)
=\frac12\operatorname{Tr}_{16d}f(c^2\mathsf A_y^2),\qquad
F_\Lambda(c)=8\operatorname{Tr}_V f(c^2\Lambda_y).
\end{gathered}
\tag{2}
$$

The scalar function $g$ is convex on $[0,\infty)$. In the notation $x=\sqrt z$, its second derivative is

$$
g''(z)=\frac{\operatorname{sech}^2x}{2x^3}
\left[\tanh x+x(3\tanh^2x-1)\right]\ge0.
\tag{3}
$$

The bracket starts at zero and has derivative $2\tanh^2x+6x\tanh x\,\operatorname{sech}^2x\ge0$. The value at zero follows by continuity. No operator-convexity assertion about $g$ is needed below.

## Exact double commutator map

Use the positive linear map from the [orbital Ward comparison](core-orbit-ward-character.md#metric-and-positive-commutator-map):

$$
\mathfrak L(B)=\sum_\alpha
\operatorname{ad}_{v_\alpha}^*\operatorname{ad}_{v_\alpha},
\qquad
B=\sum_\alpha|v_\alpha\rangle\langle v_\alpha|,
\qquad
\mathfrak L(A_{\rm sp})=\Lambda_y,\qquad
\mathfrak L(I)=2NI.
\tag{4}
$$

The identity in the last term is on $V$. The map has the useful exact iterate

$$
\boxed{
\mathfrak L(\Lambda_y)X
=N\{Q_y,X\}+2r^2X
-2\operatorname{Tr}(Q_yX)I
+4\sum_i\operatorname{Tr}(y_iX)y_i,
\qquad X\in V.
}
\tag{5}
$$

Here is a direct completeness proof. For one traceless Hermitian $y$, include the identity in a full orthonormal Hermitian basis $t_a$; its commutator contributes zero. The matrix coefficients of $\Lambda_y$ are those of $X\mapsto[y,[y,X]]$. The identities $\sum_at_aXt_a=\operatorname{Tr}(X)I$ and $\sum_at_a^2=NI$ give

$$
\begin{aligned}
\sum_{a,b}(\Lambda_y)_{ab}t_at_b&=Ny^2+\operatorname{Tr}(y^2)I,\\
\sum_{a,b}(\Lambda_y)_{ab}t_aXt_b
&=\operatorname{Tr}(X)y^2+\operatorname{Tr}(y^2X)I
-2\operatorname{Tr}(yX)y .
\end{aligned}
\tag{6}
$$

Expanding the double commutator, restricting to traceless $X$, and summing over $i$ proves (5). In particular, as an operator on $V$,

$$
\begin{gathered}
\mathfrak L(\Lambda_y)
=NP_V\{Q_y,\cdot\}P_V+2r^2I+4A_{\rm sp},\\
\boxed{
\|\mathfrak L(\Lambda_y)\|
\le 2N\|Q_y\|+2r^2+4\alpha_y,
\qquad \alpha_y\le r^2.
}
\end{gathered}
\tag{7}
$$

The projection terms in (5) ensure tracelessness; they are not omitted when identifying the operator in (7).

## Weighted mixedness lower bound

Fix nonzero $X\in V$ and put $\Lambda_X=\operatorname{ad}_X^*\operatorname{ad}_X$. Its trace is $2N\|X\|_{\rm HS}^2$. For any positive weight $W$, scalar Jensen in an eigenbasis of a positive matrix $Z$ gives $\operatorname{Tr}(Wg(Z))/\operatorname{Tr}W\ge g(\operatorname{Tr}(WZ)/\operatorname{Tr}W)$, even when $W$ and $Z$ do not commute.

Apply this with $W=I_{16}\otimes\Lambda_X$ and $Z=c^2\mathsf A_y^2$. The partial trace in (1) and the definition of $\mathfrak L$ give

$$
\boxed{
\frac{\langle X,\mathfrak L(M_y)X\rangle}{32N\|X\|_{\rm HS}^2}
\ge
g\!\left(
\frac{c^2\langle X,\mathfrak L(\Lambda_y)X\rangle}
{2N\|X\|_{\rm HS}^2}
\right).
}
\tag{8}
$$

Indeed, the numerator before normalization is $\operatorname{Tr}(M_y\Lambda_X)$ and the weighted first moment is $16c^2\operatorname{Tr}(\Lambda_y\Lambda_X)$. The latter equals $16c^2\langle X,\mathfrak L(\Lambda_y)X\rangle$. This proves the complete finite-rank normalization in (8).

Since $g$ is decreasing, define

$$
\eta_y(c)
=g\!\left(\frac{c^2}{2N}\|\mathfrak L(\Lambda_y)\|\right).
\tag{9}
$$

Then (8) is a Loewner bound for the thermal commutator matrix:

$$
\boxed{
\mathfrak L(M_y)\succeq32N\eta_y(c)I_V,\qquad
\eta_y(c)\ge
\operatorname{sech}^2\!\left(
t\sqrt{\frac dN
\left[\|Q_y\|+\frac{r^2+2\alpha_y}{N}\right]}
\right).
}
\tag{10}
$$

In particular, on $Q_y\preceq M_0^2I/N$,

$$
\boxed{
\eta_y(c)\ge
\operatorname{sech}^2\!\left(
t\sqrt{\frac d{N^2}(M_0^2+r^2+2\alpha_y)}
\right)
\ge\operatorname{sech}^2(2tM_0).
}
\tag{11}
$$

The last step uses $r^2\le M_0^2$, $\alpha_y\le r^2$, and $d<N^2$. A bound for $\mathfrak L(M_y)$ is obtained without claiming $M_y\succeq16\eta_yI$. That stronger statement is neither needed nor established.

## Joint full displacement at the same time

The established Gaussian character inequality has the commutator form

$$
|\chi_y(U)|
\le\exp\!\left[-\frac1{16}
\langle U,\mathfrak L(M_y)U\rangle_{\rm HS}\right].
\tag{12}
$$

The maps extend complex linearly to all matrices and annihilate the identity. Since $\|P_VU\|_{\rm HS}^2=N-|\operatorname{Tr}U|^2/N$, (10) implies the pointwise estimate

$$
\boxed{
|\chi_y(U)|\le
\exp[-2\eta_y(c)(N^2-|\operatorname{Tr}U|^2)].
}
\tag{13}
$$

For $p>0$, $q\ge0$, retain the full tuple displacement and define

$$
\mathcal J_y(q,\lambda)
=\int e^{-q|y-\operatorname{Ad}_Uy|^2
-\lambda(N^2-|\operatorname{Tr}U|^2)}\,dU.
\tag{14}
$$

Consequently

$$
\boxed{
\int e^{-q|y-\operatorname{Ad}_Uy|^2}|\chi_y(U)|^p\,dU
\le\mathcal J_y(q,2p\eta_y(c)).
}
\tag{15}
$$

This has no positive-part clipping debit and no Hölder allocation. Equivalently, the actual joint commutator matrix satisfies $q\Lambda_y+(p/16)\mathfrak L(M_y)\succeq q\Lambda_y+2pN\eta_yP_{I^\perp}$. One may now apply either the explicit Ward bound or the full-inertia determinant bound to the right side, retaining all its stated constants. The inequality is not a multiplication of independent averaged savings.

## A sharp free-energy and mixedness coupling

The scalar function

$$
h(z)=f(z)+\frac18g(z)
\tag{16}
$$

is increasing and concave on $[0,\infty)$. To verify the nontrivial sign, put $x=\sqrt z$, $u=\tanh x$, and $s=\operatorname{sech}^2x$. Direct differentiation gives

$$
h'(z)=\frac{u(4-s)}{8x}>0,\qquad
h''(z)=-\frac{B(x)}{16x^3},\qquad
B(x)=u(3+u^2)-3x(1-u^4).
\tag{17}
$$

Here $B(0)=0$ and $B'(x)=12xu^3s>0$ for $x>0$. Continuity gives $h'(0)=3/8$ and $h''(0)=0$. The coefficient $1/8$ is maximal: $f''(0)=-1/6$ and $g''(0)=4/3$ exclude concavity of $f+ag$ near zero when $a>1/8$.

Average $c^2\mathsf A_y^2$ under spin conjugations. Its average is $I_{16}\otimes c^2\Lambda_y$. Trace concavity for $h$ and trace convexity for $g$ therefore give

$$
\begin{gathered}
F_y+\frac{T_y}{16}
\le8\operatorname{Tr}_V f(c^2\Lambda_y)
+\operatorname{Tr}_V g(c^2\Lambda_y),\\
\Delta T_y
:=
T_y-16\operatorname{Tr}_Vg(c^2\Lambda_y)\ge0,\\
\boxed{
F_y\le F_\Lambda(c)-\frac{\Delta T_y}{16}.
}
\end{gathered}
\tag{18}
$$

Only trace Jensen is used. For clarity, diagonalizing $\Lambda_y$ also gives the directional statement $\langle v,M_yv\rangle\ge16g(c^2\lambda)$ for every unit vector in its $\lambda$ eigenspace. Neither statement is an operator Jensen inequality $M_y\ge16g(c^2\Lambda_y)$.

The coefficient $1/16$ in (18) is sharp even among actual noncommuting adjoint tuples. This follows from the small-time expansion below, whenever their quartic interaction is nonzero.

## Exact curvature deficit

Set

$$
\begin{gathered}
X=\mathsf A_y^2,\qquad
B=I_{16}\otimes\Lambda_y,\qquad
C=X-B
=\sum_{i<j}\gamma_i\gamma_j\otimes[D_i,D_j],\\
\mathscr D_y(c)=F_\Lambda(c)-F_y,\qquad
\mathcal C_y=\sum_{i<j}\|[D_i,D_j]\|_{\rm HS}^2.
\end{gathered}
\tag{19}
$$

The spin partial trace of $C$ vanishes. Clifford orthogonality and the adjoint trace identity give

$$
\operatorname{Tr}C^2=16\mathcal C_y,\qquad
\mathcal C_y
=2N\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2
=\frac{4N^2}{d}U(y),
\tag{20}
$$

with the accepted native normalization $U(y)=d\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2/(2N)$.

Use the hyperbolic-cosine product already established in [the triality note, equation (48)](core-triality-oscillator-majorization.md), and define

$$
\alpha_n=\frac{4c^2}{\pi^2(2n+1)^2},\qquad
R_n=\alpha_n(I+\alpha_nB)^{-1/2}
C(I+\alpha_nB)^{-1/2}.
\tag{21}
$$

The matrix $I+R_n$ is positive and $\operatorname{Tr}R_n=0$. Factoring $I+\alpha_nX$ by congruence therefore gives the exact convergent expansion

$$
\boxed{
\mathscr D_y(c)
=\frac12\sum_{n=0}^{\infty}
\operatorname{Tr}\bigl[R_n-\log(I+R_n)\bigr]\ge0.
}
\tag{22}
$$

The summands are nonnegative by $\log(1+x)\le x$, and their tails are bounded by a constant times $\alpha_n^2\operatorname{Tr}C^2$ at fixed $c,y,N$. All zero modes are retained.

There is a useful full-spectrum lower estimate. Let $r_{\rm sp}\le9$ be the number of nonzero directions after an orthogonal spatial rotation, and assume $y\ne0$. The row Cauchy--Schwarz inequality gives $X\preceq r_{\rm sp}B$. For $0\le s\le1$ put $a_s=1+(r_{\rm sp}-1)s$. The exact log-determinant Hessian formula is

$$
\mathscr D_y(c)
=\frac12\sum_n\alpha_n^2
\int_0^1(1-s)
\operatorname{Tr}\!\left[
(I+\alpha_n(B+sC))^{-1}C
(I+\alpha_n(B+sC))^{-1}C
\right]\,ds.
\tag{23}
$$

Since $B+sC\preceq a_sB$, its inverse resolvent dominates $(I+\alpha_na_sB)^{-1}$. Tensor-product monotonicity then bounds the quadratic form in $C$ below by the same expression with both resolvents replaced by this latter matrix. This step is valid for indefinite $C$: in vectorized form the quadratic matrix is the tensor product of the resolvent with its transpose.

Diagonalize $\Lambda_y$ with eigenvalues $\lambda_a$, and define the positive divided-difference kernel

$$
W_c(u,v)=
\sum_{n=0}^{\infty}
\frac{\alpha_n^2}{(1+\alpha_nu)(1+\alpha_nv)}
=
\begin{cases}
\displaystyle\frac{f_c'(u)-f_c'(v)}{v-u},&u\ne v,\\
-f_c''(u),&u=v,
\end{cases}
\qquad f_c(z)=\log\cosh(c\sqrt z).
\tag{24}
$$

Clifford orthogonality in (23) now proves

$$
\boxed{
\mathscr D_y(c)\ge
8\sum_{i<j}\sum_{a,b}|[D_i,D_j]_{ab}|^2
\int_0^1(1-s)W_c(a_s\lambda_a,a_s\lambda_b)\,ds
=:\underline{\mathscr D}_y(c).
}
\tag{25}
$$

This is a quartic-curvature debit with the actual inertia weights. It has no largest-frequency cap. A global minimum of the kernel would give a weaker scalar curvature estimate; (25) preserves the pairs of inertia eigenvalues on which the commutator entries occur.

For a compact consequence, put $\bar a=(r_{\rm sp}+2)/3\le11/3$. Each summand of $W_c(a_su,a_sv)$ is convex in $a_s$. The probability density $2(1-s)$ has mean $s=1/3$, so Jensen gives the further lower bound $\underline{\mathscr D}_y(c)\ge4\sum_{i<j,a,b}|[D_i,D_j]_{ab}|^2W_c(\bar a\lambda_a,\bar a\lambda_b)$. This is a simpler consequence of the retained integral, not an additional debit. It has the same leading small-time coefficient.

For each fixed tuple and rank, the expansions at $c=0$ are

$$
\mathscr D_y(c)
=\frac{c^4}{24}\operatorname{Tr}C^2+O(c^6),\qquad
\Delta T_y
=\frac23c^4\operatorname{Tr}C^2+O(c^6).
\tag{26}
$$

Thus $\mathscr D_y/\Delta T_y\to1/16$ whenever $U(y)>0$, proving the actual-tuple sharpness stated after (18). The leading free-energy debit is $(8/3)t^4d\,U(y)$ in the native variables. The remainders here are fixed-tuple expansions, not uniform large-rank estimates.

## Entropy interpretation and bound

Let $\mathcal S_y=F_y-cF_y'$ be the von Neumann entropy of the full quadratic thermal density, and define the inertia reference entropy $\mathcal S_\Lambda=F_\Lambda-cF_\Lambda'$. The reference is an auxiliary free-mode entropy. Its difference from the actual entropy is not identified with a quantum relative entropy.

For

$$
E(z)=\log(2\cosh\sqrt z)-\sqrt z\tanh\sqrt z,
\qquad
E'(z)=-\frac12g(z),\qquad
E''(z)=\frac{\operatorname{sech}^2\sqrt z\,\tanh\sqrt z}{2\sqrt z}\ge0,
\tag{27}
$$

trace convexity under the same spin average gives $\mathcal S_y-\mathcal S_\Lambda=c\mathscr D_y'-\mathscr D_y\ge0$. Conversely, the expression (23) divided by $c^4$ decreases with $c$: for each fixed positive matrix $B+sC$, diagonalization writes its resolvent quadratic form as a sum of nonnegative $|C_{ab}|^2$ divided by two increasing positive factors. Hence $c\mathscr D_y'\le4\mathscr D_y$. Therefore

$$
\boxed{
0\le\mathcal S_y-\mathcal S_\Lambda
=c\mathscr D_y'-\mathscr D_y
\le3\mathscr D_y.
}
\tag{28}
$$

Equivalently, $\mathscr D_y(c)/c$ is nondecreasing and $\mathscr D_y(c)/c^4$ is nonincreasing for $c>0$. The upper constant three is sharp at small time on every fixed tuple with $U(y)>0$, by (26).

## Original-time interacting phase

The [actual harmonic floors](core-anisotropic-harmonic-phase-floor.md) and [proper-color polynomial seed](core-compressed-pauli-polynomial.md) specify concrete limitations of harmonic comparisons. The new upper bounds here retain useful correlations, but a full heat or source conclusion must still address those domains and the stated compression scope.

Combining (15), (18), and (25) gives a single configuration-dependent comparison:

$$
\boxed{
Z_F(y,\beta)
\int e^{-q|y-\operatorname{Ad}_Uy|^2}|\chi_y(U)|\,dU
\le
\exp\!\left[
F_\Lambda(c)-
\max\!\left\{\frac{\Delta T_y}{16},
\underline{\mathscr D}_y(c)\right\}
\right]
\mathcal J_y(q,2\eta_y(c)).
}
\tag{29}
$$

The two debits bound the same gap $\mathscr D_y$; they are combined by a maximum, not added. Their exact version is $e^{F_\Lambda-\mathscr D_y}\mathcal J_y(q,2\eta_y)$.

In the physical Mehler interface take $q=\ell d/(4t\sinh\ell)$ and $c=t\sqrt{d/N}$, at the original time $\beta=td$. Multiply (29) by the unchanged scalar factor

$$
\exp\!\left\{
d\left[
\frac{\ell(\ell-2\tanh(\ell/2))}{4t}\,r^2
-2tU(y)
\right]\right\},
\tag{30}
$$

and retain the original heat prefactor, domain and source masks. This supplies a correlated inertia, quartic and thermal comparison before the spatial integral is estimated. The full covariance is unchanged, and the actual displacement remains in one Haar integral.

The formulas do not assert that every retained source patch pays a sufficient debit. In particular the thermal lower coefficient may decay at large time, while a positive uncompressed comparison phase can persist. Proper-color compressed dynamics require their own valid interface; neither the entropy identity nor (29) makes a compressed exponential Gaussian.

## Provenance

The full unit entry, the current batch-94 report and the relevant current status were read at continuation. The only older formulas used are the established full Clifford trace, the exact Yukawa square and spin partial trace, the orbital commutator map, and the convergent hyperbolic-cosine product already sourced in the triality note. Unchanged proofs were not broadly re-audited.

The double-map identity, weighted mixedness comparison, sharp excess-mixedness debit, resolvent curvature estimate, entropy relation and joint consequence are derived above. A focused helper developed the sharp scalar concavity and resolvent/entropy refinements. Twelve small finite-matrix diagnostics at ranks two and three checked the double-map normalization and the two new inequalities; the largest identity residual was $2.49\times10^{-14}$. The displayed proofs, rather than those diagnostics, carry the claims. The Markdown style skill remains applied. No other research unit, forum or AGENTS2.md was accessed, and no metadata or commit was changed. These are mathematical derivations awaiting independent review, not numerical spectral certificates.
