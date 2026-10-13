# Radial regularity of the actual low eigenspace

## Result

The companion [radial-equation derivation](core-radial-equation.md) presents these thirty-fifth-batch estimates together with their physical scale, boundary trace and instantaneous angular observation. This note preserves the supporting regularity calculation.

The actual fixed angular reduction from the [common radial system](core-joint-radial-transport.md) has a stronger regularity estimate on its entire low spectral subspace than the estimate available for arbitrary small-form vectors. The positivity of the full square matrix, including every outgoing column, gives a dimension-independent weighted second-derivative bound. It controls the radial derivative of all sixteen actual charge defects.

Write $h=(N^2-1)^{-1}$ and let $\phi$ be a normalized vector in the spectral subspace of the retained dimensionless Dirichlet operator below $\varepsilon$. If $\mathbf q=(q_1,\ldots,q_{16})/4$ is its full normalized charge-defect array, then

$$
\boxed{\quad
\|\mathbf q\|_{L^2}^2\le\varepsilon,
\qquad
\|h\mathbf q'\|_{L^2}\le C(\varepsilon+h).
\quad}
\tag{1}
$$

The same derivative estimate holds for the complete retained variance column and for all outgoing columns together. On the fixed radial interval,

$$
\boxed{\quad
\sup_x\|\mathbf q(x)\|^2
\le C\left[\varepsilon+
\frac{\sqrt\varepsilon(\varepsilon+h)}h\right].
\quad}
\tag{2}
$$

At the mass-window scale $\varepsilon=O(h^{5/3})$, these conclusions give

$$
\|h\mathbf q'\|_{L^2}^2=O(h^2)=o(h^{5/3}),
\qquad
\|\mathbf q'\|_{L^2}=O(1),
\qquad
\sup_x\|\mathbf q(x)\|^2=O(h^{5/6})=O(N^{-5/3}).
\tag{3}
$$

The last bound also controls the complete outgoing variance and the retained variance pointwise. These are absolute bounds for a radially normalized section; no division by its radial norm is made. No kernel regularity or variance gap is used, and no radial level count follows. This is a thirty-fifth-batch scratch derivation, pending independent review.

## Actual coefficient and domain

Let $P$ be the fixed common angular projection, and $I=[\rho_-,\rho]\subset(0,\infty)$ the fixed radial interval. Use full columns before angular compression:

$$
K_\alpha(x)P=
\left(\frac{A_\alpha}{dx}+\sqrt{d/N}\,x^2B_\alpha\right)P,
\qquad d=N^2-1.
\tag{4}
$$

Every fixed number of derivatives of these columns has operator norm bounded uniformly in rank. This follows directly from the actual bounds $\|A_\alpha P\|\le Cd$ and $\|B_\alpha P\|\le C\sqrt{N/d}$, together with the fixed positive inner radius. Put

$$
m_\alpha=PK_\alpha P,
\qquad l_\alpha=(I-P)K_\alpha P,
\qquad \overline m=\frac1{16}\sum_\alpha m_\alpha,
\tag{5}
$$

and retain the exact outgoing variance

$$
J=\frac1{16}\sum_\alpha
\left[(m_\alpha-\overline m)^2+l_\alpha^*l_\alpha\right].
\tag{6}
$$

The positive matrix needed below is

$$
\boxed{\quad
W=\overline m^2+J
=\frac1{16}\sum_\alpha(K_\alpha P)^*(K_\alpha P)\ge0.
\quad}
\tag{7}
$$

In particular $W$, $W''$, and $\overline m'$ have uniformly bounded operator norm. Equation (7) is a full-column identity; it includes both retained and outgoing images, and it never applies an unbounded full angular $K_\alpha$ to an uncontrolled outgoing vector.

The actual retained dimensionless operator is

$$
L_P=-h^2\partial_x^2+W+h\overline m'
\quad\text{on }H^2(I;\operatorname{Ran}P)\cap H^1_0(I;\operatorname{Ran}P).
\tag{8}
$$

For each rank this is a finite matrix Dirichlet operator with smooth bounded coefficients. Its nonnegativity follows from the exact charge form. Let

$$
\phi\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L_P),
\qquad \|\phi\|_{L^2}=1.
\tag{9}
$$

Then $\|L_P\phi\|_{L^2}\le\varepsilon$ and $\langle\phi,L_P\phi\rangle\le\varepsilon$. This is a statement about every vector in the low spectral subspace, including arbitrary combinations of distinct low eigenvalues.

## Weighted second derivative

Set $L_0=-h^2\partial_x^2+W=L_P-h\overline m'$. The exact integration-by-parts identity is

$$
\begin{aligned}
\|L_0\phi\|_{L^2}^2
&=\|h^2\phi''\|_{L^2}^2+\|W\phi\|_{L^2}^2
+2\|W^{1/2}h\phi'\|_{L^2}^2\\
&\hspace{2em}-h^2\int_I\langle\phi,W''\phi\rangle\,dx.
\end{aligned}
\tag{10}
$$

To check the boundary terms, the cross term before the second integration by parts is

$$
2h^2\operatorname{Re}\int_I
\left[\langle\phi',W\phi'\rangle+
\langle\phi',W'\phi\rangle\right]dx.
\tag{11}
$$

Both boundary expressions contain $\phi$, whose endpoint values vanish. Since $W'$ is self-adjoint, the second integral in (11) equals minus one half of the integral involving $W''$ in (10). No commutation of matrix coefficients is required.

Now $\|L_0\phi\|\le\varepsilon+Ch$ and $\|W''\|\le C$. Positivity of $W$ therefore yields

$$
\boxed{\quad
\|h^2\phi''\|_{L^2}
+\|W\phi\|_{L^2}
+\|W^{1/2}h\phi'\|_{L^2}
\le C(\varepsilon+h).
\quad}
\tag{12}
$$

The constants depend only on the fixed angular and radial cutoff parameters. In particular, no basis expansion or multiplicity factor enters this estimate.

## Complete charge derivative

Define the maps into the direct sum of sixteen full angular spaces by

$$
\mathsf Iu=(u,\ldots,u)/4,
\qquad
\mathsf K u=(K_1u,\ldots,K_{16}u)/4
\quad(u\in\operatorname{Ran}P).
\tag{13}
$$

Then $\mathsf I$ is an isometry and $\mathsf K^*\mathsf K=W$. The full charge defect is

$$
\mathbf q=\mathsf I h\phi'-\mathsf K\phi,
\qquad
\|\mathbf q\|_{L^2}^2=\langle\phi,L_P\phi\rangle.
\tag{14}
$$

Since $P$ is fixed, $\phi'$ is still in its range. Differentiation gives

$$
h\mathbf q'
=\mathsf I h^2\phi''-h\mathsf K'\phi-\mathsf K h\phi'.
\tag{15}
$$

The first term is controlled by (12); the second by the actual uniform column derivative bound. For the third term, the full-column identity gives the exact norm relation

$$
\|\mathsf K h\phi'\|_{L^2}
=\|W^{1/2}h\phi'\|_{L^2}.
\tag{16}
$$

Equations (12), (15), and (16) prove (1). This direct weighted estimate is stronger than applying a generic interpolation inequality to the outgoing component. It retains all sixteen full charges, including every outgoing angular image.

The actual polar supercharge differs from $q_\alpha$ by its fixed radial Clifford multiplier and the scalar normalization. That Clifford multiplier has no $x$ dependence, so it introduces no derivative error here.

## Outgoing and variance derivative

Define the full outgoing and variance columns by

$$
\begin{gathered}
\mathsf Lu=(l_1u,\ldots,l_{16}u)/4,\\
\mathsf Ru=
\bigl((m_\alpha-\overline m)u,l_\alpha u\bigr)_{\alpha=1}^{16}/4.
\end{gathered}
\tag{17}
$$

They satisfy

$$
\mathsf L^*\mathsf L\le J\le W,
\qquad \mathsf R^*\mathsf R=J\le W.
\tag{18}
$$

Their first derivatives are uniformly bounded. Thus, for $\mathsf B=\mathsf L$ or $\mathsf R$,

$$
\begin{aligned}
\|\mathsf B\phi\|_{L^2}&\le\sqrt\varepsilon,\\
\|h(\mathsf B\phi)'\|_{L^2}
&\le h\|\mathsf B'\phi\|_{L^2}
+\|\mathsf B h\phi'\|_{L^2}
\le C(\varepsilon+h).
\end{aligned}
\tag{19}
$$

Individual retained pair differences have the same derivative estimate, since
$(m_\alpha-m_\beta)^2\le2(m_\alpha^2+m_\beta^2)\le32W$ as quadratic forms and their coefficient derivatives are uniformly bounded. These stronger estimates require the spectral premise (9), whereas the earlier [curvature transport estimate](core-defect-transport.md) applies already to arbitrary small-form vectors.

## Pointwise estimate and boundary

For any Hilbert-valued $u\in H^1(I)$,

$$
\sup_{x\in I}\|u(x)\|^2
\le |I|^{-1}\|u\|_{L^2}^2
+2\|u\|_{L^2}\|u'\|_{L^2}.
\tag{20}
$$

One proves this by choosing a point where the squared norm is at most its average, and integrating the derivative of that squared norm. Apply (20) to $\mathbf q$ with (1) to obtain (2). The charge defect is not given a zero boundary condition: in fact $q_\alpha=h\phi'$ at a Dirichlet endpoint. Equation (20) handles this nonzero trace directly.

For $u=\mathsf L\phi$ or $\mathsf R\phi$, both endpoint traces vanish. The average term in (20) can then be omitted, giving

$$
\boxed{\quad
\sup_x\|\mathsf L(x)\phi(x)\|^2
+\sup_x\langle\phi(x),J(x)\phi(x)\rangle
\le C\frac{\sqrt\varepsilon(\varepsilon+h)}h.
\quad}
\tag{21}
$$

This proves the claimed improvement for both the complete outgoing column and the complete retained variance. It is uniform over normalized vectors in the actual low spectral subspace, rather than a sum of separate eigenvector estimates.

## Instantaneous spectral observation

For any $\delta>0$, define the measurable projection $E_\delta(x)=\mathbf1_{[0,\delta]}(W(x))$. The second term in (12) gives

$$
\|(I-E_\delta)\phi\|_{L^2}
\le C\frac{\varepsilon+h}{\delta}.
\tag{22}
$$

No derivative or constant-rank property of this projection is needed. Also $\|W\|$, $\|W'\|\le C$ and (12) imply

$$
\|h(W\phi)'\|_{L^2}
\le h\|W'\phi\|_{L^2}+\|W h\phi'\|_{L^2}
\le C(\varepsilon+h).
\tag{23}
$$

Since $W\phi$ has zero endpoint traces, (12) and (23) yield
$\sup_x\|W(x)\phi(x)\|^2\le C(\varepsilon+h)^2/h$. Neither this estimate nor (22) asserts a smooth low-eigenvalue bundle.

## Scale and scope

At $\varepsilon\le C h^{5/3}$, the squared semiclassical derivative in (1) is $O(h^2)$, gaining a factor $h^{1/3}\asymp N^{-2/3}$ over the permitted normalized energy scale. Multiplication by the Hamiltonian prefactor $d^2/(2\mathfrak s_N^2)$ converts this derivative bound to $O(N^{-5/3})$, below the physical mass-window energy $O(N^{-1})$. This comparison concerns the size of the derivative error under that prefactor; it is not a claim about the Hamiltonian energy of the differentiated charge defect itself.

The weighted estimate does not make the angular matrix dimension small, control a normalized angular profile where the radial norm is small, or establish a positive variance gap. It supplies regularity and pointwise control for the actual low spectral subspace, with all outgoing columns and the original Dirichlet boundary condition retained.
