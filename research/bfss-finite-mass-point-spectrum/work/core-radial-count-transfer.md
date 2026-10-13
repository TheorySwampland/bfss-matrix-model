# Radial count transferred to actual angular slices

The thirty-seventh-batch [constraint propagation](core-constraint-propagation.md) rebuilds the high-color space below with a two-sided compressed-potential interval and preserves actual low Dirichlet levels to every polynomial order. Both count transfers remain valid with its full columns recomputed. The same note adds deep-potential angular-slice exclusion and separated low-space kinetic/potential matrix elements; the remaining instantaneous ranks are still unknown.

## Result

The [entire low spectral subspace estimate](core-radial-equation.md) gives two concrete count transfers for the actual retained Dirichlet operator. One uses the integral of an instantaneous angular rank; the other gives a finite simultaneous sampling map with a uniformly positive smallest singular value. Both retain every outgoing charge column. Neither requires a smooth angular kernel or a positive variance gap.

The companion [sampling calculation](core-radial-sampling.md) records explicit constants for the finite frame bound and its actual affine angular pencil.

Let $\Pi_\varepsilon=\mathbf1_{[0,\varepsilon]}(L_P)$, $n_\varepsilon=\operatorname{rank}\Pi_\varepsilon$, and $h=(N^2-1)^{-1}$. Work on the fixed interval $I=[\rho_-,\rho]$ with $0<\varepsilon\le h$. The actual positive angular square and complete variance are

$$
W=\frac1{16}\sum_\alpha(K_\alpha P)^*(K_\alpha P)
=\overline m^{\,2}+J,
\qquad
K_\alpha(x)=\frac{A_\alpha}{dx}
+\sqrt{d/N}\,x^2B_\alpha.
\tag{1}
$$

There are rank-independent constants $M,C$ such that

$$
\boxed{\quad
n_\varepsilon\le C h^{-1/2}
\int_I\operatorname{rank}
\mathbf1_{[0,M]}\left(\frac{W(x)^2}{h^2}+\frac{J(x)}\varepsilon\right)\,dx.
\quad}
\tag{2}
$$

Thus this count is controlled by actual angular directions satisfying both $\|Wu\|=O(h)\|u\|$ and $\langle u,Ju\rangle=O(\varepsilon)\|u\|^2$. The projection in (2) is the spectral projection of one positive sum; no commutation of $W$ and $J$ is assumed.

For a finite version, partition $I$ into cells of maximum length $\Delta\le c\sqrt h$, where $c>0$ is fixed sufficiently small. Choose one node $x_j$ in each cell and let $w_j$ be that cell's length. Put

$$
\kappa_\Delta=\varepsilon+\Delta\sqrt\varepsilon,
\qquad
Z_j=\frac{W(x_j)}h+\frac{J(x_j)}{\kappa_\Delta},
\qquad E_j=\mathbf1_{[0,M]}(Z_j).
\tag{3}
$$

For a fixed sufficiently large $M$, the linear map

$$
\mathcal S\phi=\bigl(\sqrt{w_j}\,E_j\phi(x_j)\bigr)_j
\tag{4}
$$

satisfies, on the entire low spectral subspace,

$$
\boxed{\quad
\tfrac12\|\phi\|^2\le\|\mathcal S\phi\|^2
\le\tfrac32\|\phi\|^2,
\qquad
n_\varepsilon\le\sum_j\operatorname{rank}E_j.
\quad}
\tag{5}
$$

In particular, every singular value of this observation map on its domain lies between $1/\sqrt2$ and $\sqrt{3/2}$. A regular mesh with $\Delta\asymp\sqrt h$ uses $O(N)$ slices. At the mass-window scale $\varepsilon=b/(dN^{4/3})\asymp h^{5/3}$, their simultaneous angular scales are

$$
W=O(h)=O(N^{-2}),\qquad
J=O(\kappa_\Delta)=O(h^{4/3})=O(N^{-8/3})
\tag{6}
$$

as quadratic-form bounds on each retained slice. Taking $\Delta\asymp\sqrt\varepsilon$ uses $O(N^{5/3})$ slices and sharpens the variance scale to $J=O(\varepsilon)$.

These formulas reduce the radial multiplicity question to specified angular rank data, with explicit radial cost. They do not estimate those angular ranks or establish a bound on the 256th level. These are thirty-sixth-batch derivations pending independent review.

## Actual operator and row

The [common angular reduction](core-joint-radial-transport.md) supplies a fixed finite $P$, full-column bounds on $K_\alpha P$ and their derivatives, and

$$
L_P=-h^2\partial_x^2+W+h\overline m',
\qquad
D(L_P)=H^2(I;\operatorname{Ran}P)\cap H^1_0(I;\operatorname{Ran}P).
\tag{7}
$$

Set

$$
\mathcal K u=\tfrac14(K_\alpha P u)_\alpha,
\qquad
\iota u=(u/4)_\alpha,
\qquad
\mathcal G=(I-\iota\iota^*)\mathcal K.
\tag{8}
$$

Here $\iota$ embeds the retained angular space isometrically into the full sixteen-row space. In particular, its adjoint includes the retained projection. The identities are

$$
\mathcal K^*\mathcal K=W,
\qquad \iota^*\mathcal K=\overline m,
\qquad \mathcal G^*\mathcal G=J.
\tag{9}
$$

The complete defect is $\mathbf q=\iota h\phi'-\mathcal K\phi$, so
$\mathcal G\phi=-(I-\iota\iota^*)\mathbf q$.
This fixed row projection keeps the retained centered array and the entire outgoing array.

For every $\phi\in\operatorname{Ran}\Pi_\varepsilon$, the established positive-matrix identity and charge form give

$$
\begin{aligned}
\|\phi'\|&\le C h^{-1/2}\|\phi\|,&
\|W\phi\|&\le Ch\|\phi\|,\\
\|\mathcal K\phi\|&\le C\sqrt h\|\phi\|,&
\|\mathcal G\phi\|&\le\sqrt\varepsilon\|\phi\|,\\
\|(\mathcal K\phi)'\|&\le C\|\phi\|,&
\|(\mathcal G\phi)'\|&\le C\|\phi\|.
\end{aligned}
\tag{10}
$$

All norms here are radial $L^2$ norms. To see the last row, use

$$
\|(\mathcal K\phi)'\|
\le\|\mathcal K'\phi\|+\|W^{1/2}\phi'\|\le C\|\phi\|,
\qquad
\|(\mathcal G\phi)'\|\le\|\mathbf q'\|\le C\|\phi\|.
\tag{11}
$$

The first derivative estimate for $\phi$ follows by expanding the charge form:

$$
\|h\phi'\|^2+\|\mathcal K\phi\|^2
=\langle\phi,L_P\phi\rangle
-h\int_I\langle\phi,\overline m'\phi\rangle\,dx
\le C h\|\phi\|^2.
\tag{12}
$$

The outgoing-inclusive identities (9) and the spectral, rather than merely small-form, derivative bounds in (10) are essential to the finite sampling scale for $J$ below.

## Integrated angular rank

Let $T_x:\operatorname{Ran}\Pi_\varepsilon\to\operatorname{Ran}P$ be evaluation at $x$. The Hilbert-valued one-dimensional trace inequality and (10) give

$$
\|T_x\phi\|^2
\le |I|^{-1}\|\phi\|^2+2\|\phi\|\|\phi'\|
\le C h^{-1/2}\|\phi\|^2,
\tag{13}
$$

uniformly in $x$. Thus the angular density matrix
$R(x)=T_xT_x^*$ satisfies

$$
0\le R(x)\le C h^{-1/2}I_P.
\tag{14}
$$

Define the measurable multiplication projection

$$
E(x)=\mathbf1_{[0,M]}\left(Z(x)\right),
\qquad
Z(x)=\frac{W(x)^2}{h^2}+\frac{J(x)}\varepsilon.
\tag{15}
$$

Equation (10) gives, uniformly on the entire low range,

$$
\int_I\langle\phi,Z\phi\rangle\,dx\le C_0\|\phi\|^2,
\qquad
\int_I\|(I-E)\phi\|^2\,dx\le\frac{C_0}{M}\|\phi\|^2.
\tag{16}
$$

Choose an orthonormal basis $\phi_1,\ldots,\phi_{n_\varepsilon}$ of the low range. For $M\ge2C_0$, summing the second inequality yields

$$
\tfrac12 n_\varepsilon
\le\int_I\sum_k\|E(x)\phi_k(x)\|^2\,dx
=\int_I\operatorname{tr}(E(x)R(x))\,dx
\le C h^{-1/2}\int_I\operatorname{rank}E(x)\,dx.
\tag{17}
$$

This proves (2). The appearance of $n_\varepsilon$ in the sum is explicit on both sides; the underlying operator estimates have no hidden multiplicity factor. No derivative of $E(x)$ occurs. Its rank may change, and its eigenvalues may cross the threshold.

For every angular $u\in\operatorname{Ran}E(x)$, positivity gives

$$
\|W(x)u\|\le\sqrt M\,h\|u\|,
\qquad
\|\mathcal G(x)u\|\le\sqrt{M\varepsilon}\|u\|.
\tag{18}
$$

The second estimate includes both the centered full-charge differences and the outgoing mean contribution. Formula (2) therefore observes more than an instantaneous small eigenvalue of the compressed drift.

## Finite angular sample

For any Hilbert-valued $g\in H^1(I)$, arbitrary nodes $x_j\in I_j$ and cell lengths $w_j$, the exact quadrature bound is

$$
\left|\sum_jw_j\|g(x_j)\|^2-\|g\|_{L^2}^2\right|
\le\Delta\int_I\left|\partial_x\|g(x)\|^2\right|\,dx
\le2\Delta\|g\|\|g'\|.
\tag{19}
$$

Indeed, on one cell the difference between a point value of the scalar function $\|g\|^2$ and any other value is at most the integral of its absolute derivative over that cell. Integrate in the other value, sum the cells and apply Cauchy--Schwarz.

Apply (19) successively to $\phi$, $\mathcal K\phi$ and $\mathcal G\phi$. Equation (10) implies

$$
\begin{aligned}
\left|\sum_jw_j\|\phi(x_j)\|^2-\|\phi\|^2\right|
&\le C\Delta h^{-1/2}\|\phi\|^2,\\
\sum_jw_j\langle\phi(x_j),W(x_j)\phi(x_j)\rangle
&\le C(h+\Delta\sqrt h)\|\phi\|^2,\\
\sum_jw_j\langle\phi(x_j),J(x_j)\phi(x_j)\rangle
&\le C(\varepsilon+\Delta\sqrt\varepsilon)\|\phi\|^2.
\end{aligned}
\tag{20}
$$

Consequently, with (3) and $\Delta\le c\sqrt h$,

$$
\sum_jw_j\langle\phi(x_j),Z_j\phi(x_j)\rangle
\le C_1\|\phi\|^2.
\tag{21}
$$

Spectral calculus for each positive $Z_j$ gives

$$
\sum_jw_j\|(I-E_j)\phi(x_j)\|^2
\le\frac{C_1}{M}\|\phi\|^2.
\tag{22}
$$

Subtract (22) from the first line of (20). Choose $c$ so that the norm quadrature error is at most $1/4$, and then $M$ so that $C_1/M\le1/4$. This proves the lower frame bound in (5). The upper bound follows because every $E_j$ is an orthogonal projection and the unprojected sample norm is at most $5\|\phi\|^2/4$ with that choice of $c$. The stated looser constant $3/2$ is convenient.

If $n_\varepsilon$ exceeded $\sum_j\operatorname{rank}E_j$, the map (4) would have a nonzero kernel, contradicting its lower bound. This proves the finite count transfer. The same nodes and projections work simultaneously for every vector and every linear combination in the low range; the construction does not select separate nodes for individual eigenfunctions.

## Explicit angular pencil

The finite angular matrix (3) is the Gram matrix of an explicitly weighted affine pencil. Define full row maps

$$
\mathcal A u=\tfrac14(A_\alpha Pu/d)_\alpha,
\qquad
\mathcal B u=\tfrac14(\sqrt{d/N}\,B_\alpha Pu)_\alpha,
\qquad
\mathcal A_c=(I-\iota\iota^*)\mathcal A,
\quad
\mathcal B_c=(I-\iota\iota^*)\mathcal B.
\tag{22a}
$$

For $t=x^3$,

$$
\frac{W(x)}h+\frac{J(x)}{\kappa_\Delta}
=x^{-2}\mathcal C(t)^*\mathcal C(t),
\qquad
\mathcal C(t)=
\begin{pmatrix}
h^{-1/2}(\mathcal A+t\mathcal B)\\
\kappa_\Delta^{-1/2}(\mathcal A_c+t\mathcal B_c)
\end{pmatrix}.
\tag{22b}
$$

Thus $\operatorname{rank}E_j$ counts singular values at most $x_j\sqrt M$ of this actual pencil at $t=x_j^3$. The finite-dimensional Gram matrix includes every outgoing image in its defining rows. Formula (22b) makes the remaining angular singular-value datum explicit without assuming a common eigenbasis for the kinetic and potential coefficients.

## Scale and boundary

The finite count has a resolution tradeoff. On a regular mesh with $\Delta=h^\alpha$ up to a fixed small constant and $1/2\le\alpha\le5/6$, the number of nodes is $O(h^{-\alpha})$, while the mass-window variance resolution is

$$
\kappa_\Delta=O(h^{\alpha+5/6}).
\tag{23}
$$

The integrated formula (2) uses the full $\varepsilon$ variance scale throughout the interval, at the cost of an integrated angular rank rather than a finite collection of values. Its factor $h^{-1/2}$ comes from the actual radial evaluation bound (13).

The domain throughout is the actual Dirichlet domain (7). Midpoints may be used as the sampling nodes. No vanishing charge trace, new endpoint condition or differentiated instantaneous projection is introduced. Neither (4) nor (15) is asserted to preserve radial energy or to map into a radial operator domain: these are observation maps used only for injectivity and counting.

The physical prefactor remains $H_P=d^2L_P/(2\mathfrak s_N^2)$. Hence the count at $\varepsilon=b/(dN^{4/3})$ is the retained count at physical energy $b/(2N)$; the common angular reduction transfers any resulting bound with its established exponentially small energy error.

## Remaining angular restriction

The new input needed for a numerical low-level bound is now explicit: estimate the integral in (2), or the finite sum in (5), for the actual full-column angular matrices. Neither uniform coefficient bounds nor the derivative estimate alone gives that rank estimate.

The actual curvature identity restricts exact common angular zeroes and transports approximate constraints, but it does not yet remove the radial cost in these formulas or turn their approximate directions into a separately small centered kinetic and potential row. In particular, no inference is made from the invertibility of a single kinetic row to a uniform bound on the measure of small singular values of the full radial pencil. Varying angular vectors and noncommuting coefficients remain relevant.

These transfers retain that unresolved angular problem while replacing an unspecified radial multiplicity problem by concrete, simultaneous angular observations with proven norm control.

## Simultaneous color and potential reduction

The new [color-Casimir estimate](core-color-casimir.md) and its [actual Dirichlet spectral transfer](core-color-filter.md#radial-dirichlet-domain) can be incorporated into a replacement common angular space. This requires rebuilding that space before studying its retained radial operator. The color observation is not asserted for low spectral vectors of the earlier retained operator.

Write $\mathcal C$ for the combined auxiliary color Casimir and
$A_{\mathrm c}=(\mathcal C+d^2)^{1/2}$ for its shifted square root. Let $\kappa>0$ be the constant in the actual Dirichlet estimate

$$
\left\|\mathbf1_{[0,\kappa d^2/4]}(\mathcal C)
\mathbf1_{[0,b/(2N)]}(H_R)\right\|
\le C_L N^{-L}
\quad\text{for every fixed }L>0.
\tag{24}
$$

Here $H_R$ is the actual physical Dirichlet Hamiltonian on the natural-radius ball. The all-orders norm form (24) follows by choosing the iteration order in the cited squared-norm estimate sufficiently large. Fix constants

$$
0<\gamma_0<\gamma_1<\gamma_2<\gamma_3<\kappa/4.
\tag{25}
$$

Use the ordinary-degree band $E_A$, its buffered smooth cutoff $p_A$, and the inner radial cutoff $\chi$ from the [common angular construction](core-joint-radial-transport.md#buffered-preparation). The combined color Casimir commutes with ordinary angular degree, so its filters commute with $E_A$, $p_A$ and $\chi$.

Choose a fixed smooth contraction $g(A_{\mathrm c}/d)$ that vanishes for $\mathcal C\le\gamma_1d^2$ and equals one for $\mathcal C\ge\gamma_2d^2$. Define

$$
Q=E_A\mathbf1_{[\gamma_0d^2,\infty)}(\mathcal C),
\qquad
V_Q=QvQ\big|_{\operatorname{Ran}Q},
\qquad
P_{\mathrm c}=\mathbf1_{[0,2c_0N/d]}(V_Q),
\tag{26}
$$

where $c_0$ is the established scalar-potential observation constant. Then $Q$ and $P_{\mathrm c}$ are finite-dimensional physical angular projections. They satisfy exactly

$$
\operatorname{Ran}P_{\mathrm c}\subset
\operatorname{Ran}E_A\cap
\operatorname{Ran}\mathbf1_{[\gamma_0d^2,\infty)}(\mathcal C),
\qquad
P_{\mathrm c}vP_{\mathrm c}\le2c_0(N/d)P_{\mathrm c}.
\tag{27}
$$

The definition of $P_{\mathrm c}$ is fixed; it does not depend on the desired polynomial accuracy below. No commutation of $v$ with the color projection is required.

### Buffered preparation

For $u$ in the actual low Dirichlet spectral range, put

$$
w_0=p_A\chi u,
\qquad
w=g(A_{\mathrm c}/d)w_0.
\tag{28}
$$

The existing construction makes $w_0-u$ exponentially small in both norm and the graph norm of the actual $H_R$. The color filter makes the additional change arbitrarily small in inverse powers of $N$:

$$
\boxed{\quad
\|w-u\|+\|H_R(w-u)\|
\le C_LN^{-L}\|u\|
\quad\text{for every fixed }L>0.
\quad}
\tag{29}
$$

To justify the graph estimate, $g$ commutes with the actual Dirichlet kinetic operator. The interaction $r^4v+rF$ has uniformly bounded spectral bandwidth $B$ in $A_{\mathrm c}$ and has norm at most $CN^4$ on the ball. The commutator $[H_R,g]$ is therefore bounded by $CN^4$. Moreover, every nonzero block of that commutator has at least one endpoint below $d\sqrt{1+\gamma_2}$ and both endpoints below that value plus $B$. For large $N$ both endpoints lie in $\mathcal C\le\gamma_3d^2$. Hence

$$
[H_R,g]
=\mathbf1_{[0,\gamma_3d^2]}(\mathcal C)
[H_R,g]
\mathbf1_{[0,\gamma_3d^2]}(\mathcal C).
\tag{30}
$$

Equation (24) controls this commutator on the whole actual low spectral range after absorbing the polynomial factor. Also
$(g-I)H_R\Pi=(g-I)\Pi H_R\Pi$ is small there, since $\|H_R\Pi\|\le b/(2N)$. Applying these statements to (28), with the exponentially small graph error for $w_0-u$, proves (29). Bounded color filters preserve the Dirichlet kinetic domain, and the interaction is bounded on the ball, so all these are identities on the actual operator domain.

The prepared vector $w$ lies in $\operatorname{Ran}Q$. It has an ordinary-degree buffer of width $\beta d$ from the boundary of $E_A$ and a color buffer of width
$d(\sqrt{1+\gamma_1}-\sqrt{1+\gamma_0})$ above the lower boundary of $Q$. The latter statement concerns $A_{\mathrm c}$, the variable in which the actual interaction has bounded bandwidth.

### Polynomial capture

For each desired $L$, the bounded polynomial construction in the common angular reduction supplies a real polynomial $q_L(v)$ such that

$$
\begin{gathered}
0\le q_L\le1\quad\text{on }[0,4/9],\\
q_L\le N^{-L}\quad\text{on }[0,c_0N/d],
\qquad
q_L\ge1-N^{-L}\quad\text{on }[2c_0N/d,4/9],\\
\deg q_L=O_L\bigl(\sqrt{d/N}\log N\bigr)
=O_L(\sqrt N\log N).
\end{gathered}
\tag{31}
$$

Indeed, in that construction take $n=O(\sqrt{d/N})$ and $p=C_L\log N$. The error $Cn\sqrt p\,16^{-p}$ is at most $N^{-L}$ for a sufficiently large fixed $C_L$. Unlike the earlier exponential-accuracy choice, this polynomial uses only $o(d)$ bandwidth.

Each multiplication by $v$ shifts ordinary angular degree by at most four and $A_{\mathrm c}$ by at most $B$. Thus every intermediate vector $v^jw$, $0\le j\le\deg q_L$, remains inside both buffers for large $N$. Consequently

$$
q_L(V_Q)w=q_L(v)w
\tag{32}
$$

exactly. This uses simultaneous finite bandwidth, not commutation of the potential and color projections.

The actual scalar-potential observation, together with (29), gives
$\|\mathbf1_{\{v>c_0N/d\}}w\|\le C_LN^{-L}\|u\|$.
Let $P_>=Q-P_{\mathrm c}$. Spectral calculus, (31) and (32) then yield

$$
\|P_>w\|
\le(1-N^{-L})^{-1}\|q_L(V_Q)w\|
\le C_LN^{-L}\|u\|.
\tag{33}
$$

This proves norm capture for the same fixed $P_{\mathrm c}$ to every polynomial order.

### Form and spectral transfer

On the fixed radial annulus, the exact form restricted to $Q$ has expression
$H_Q=-\partial_r^2/2+K_Q(r)$ with $\sup_r\|K_Q(r)\|\le CN^4$. The reason is unchanged from the earlier reduction: $Q\le E_A$ has ordinary degrees $O(d)$, while the angular potential and Yukawa multipliers are bounded on the ball. Since $P_>$ is a fixed angular projection, its commutator with $H_Q$ is bounded by $2\sup\|K_Q\|$. With $w_>=P_>w$, nonnegativity of the actual full charge form gives

$$
\begin{aligned}
q_H[w_>]
&=\operatorname{Re}\langle w_>,
P_>H_Qw+[H_Q,P_>]w\rangle\\
&\le\|w_>\|
\bigl(\|H_Qw\|+2\sup\|K_Q\|\,\|w\|\bigr)
\le C_LN^{4-L}\|u\|^2.
\end{aligned}
\tag{34}
$$

The graph estimate (29) also controls $q_H[w-u]^{1/2}$ to every polynomial order. Increasing $L$ in (33)--(34) therefore proves that the map

$$
T_{\mathrm c}u=P_{\mathrm c}g(A_{\mathrm c}/d)p_A\chi u
\tag{35}
$$

satisfies, for every fixed $K>0$,

$$
\|T_{\mathrm c}u-u\|
+q_H[T_{\mathrm c}u-u]^{1/2}
\le C_KN^{-K}\|u\|
\tag{36}
$$

on the entire actual low Dirichlet range. In this formula annular vectors are extended by zero to the ball. Their inner radial support comes from $\chi$ and is preserved by all angular operations. No charge-invariant boundary condition is imposed.

Let $\lambda_j^{\mathrm c}$ be the eigenvalues of the actual annular form restricted to $P_{\mathrm c}$. For every $j$ with $\lambda_j(R)\le b/(2N)$, the map (35) is injective on the whole corresponding low subspace for large $N$. Min--max and (36) give, for every fixed $K>0$,

$$
\boxed{\quad
0\le\lambda_j^{\mathrm c}-\lambda_j(R)
\le C_KN^{-K}.
\quad}
\tag{37}
$$

The lower inequality holds because the annular retained form is a restriction of the actual ball form. For the upper inequality, use
$q_H[T_{\mathrm c}u]^{1/2}\le\sqrt{\lambda_j(R)}\|u\|+C_KN^{-K}\|u\|$
and $\|T_{\mathrm c}u\|\ge(1-C_KN^{-K})\|u\|$, then increase the accuracy order if needed. All estimates are operator bounds on complete low subspaces, so (37) preserves multiplicity.

### High-color count

The projection $P_{\mathrm c}$ retains exactly the two uniform inputs needed in (7)--(12): ordinary degree $O(d)$ and $P_{\mathrm c}vP_{\mathrm c}\le C(N/d)P_{\mathrm c}$. Therefore the full-column coefficient bounds, positive $W$ identity, charge-defect derivative estimate and both count transfers apply to its own retained operator. Recompute $W_{\mathrm c}$ and $J_{\mathrm c}$ using $P_{\mathrm c}$; their outgoing columns still include the whole complement of this new projection, including all lower-color images.

Every angular slice in those new count formulas is now a subspace of $\mathcal C\ge\gamma_0d^2$ exactly. Equation (37), with $K>1$, transfers the resulting count at a polynomially enlarged physical mass window to the actual ball operator. This is a legitimate simultaneous high-color, ordinary-degree and scalar-potential reduction. It does not apply the actual color observation to eigenvectors of the old retained operator, and it does not estimate the remaining high-color angular ranks.
