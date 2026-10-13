# Radial equation and the complete charge defect

The thirty-sixth-batch [count transfer](core-radial-count-transfer.md) uses this whole-spectral regularity to give an integral angular-rank bound and a stable finite sampling injection. Its replacement high-color angular space preserves actual Dirichlet low levels to every polynomial order. The remaining instantaneous ranks are not bounded by this regularity alone.

## Result

The supporting [radial-regularity derivation](core-radial-regularity.md) records the same positive-matrix identity and complete charge estimate for the entire low spectral subspace.

The eigen-equation improves the first-derivative bound for the actual retained low spectral subspace. The improvement applies to the complete sixteen-charge defect, including every outgoing angular component. It uses the positive matrix

$$
W=\overline m^{\,2}+J
=\frac1{16}\sum_{\alpha=1}^{16}(K_\alpha P)^*(K_\alpha P),
\tag{1}
$$

rather than a square of compressed charges alone.

Let $L_P$ be the normalized retained Dirichlet Hamiltonian from the [common angular reduction](core-joint-radial-transport.md), and let $\Pi_\varepsilon=\mathbf1_{[0,\varepsilon]}(L_P)$. Put $h=d^{-1}$ and define the full row defect

$$
\mathbf q[\phi]=\frac14\bigl((h\partial_x-K_\alpha)\phi\bigr)_{\alpha=1}^{16}.
\tag{2}
$$

For every $\phi\in\operatorname{Ran}\Pi_\varepsilon$,

$$
\boxed{\begin{aligned}
\|h^2\phi''\|^2+\|W\phi\|^2
+2\|W^{1/2}h\phi'\|^2
&\le C(\varepsilon+h)^2\|\phi\|^2,\\
\|\mathbf q[\phi]\|&\le\sqrt\varepsilon\,\|\phi\|,\\
\|h\partial_x\mathbf q[\phi]\|
&\le C(\varepsilon+h)\|\phi\|.
\end{aligned}}
\tag{3}
$$

All norms in (3) are radial $L^2$ norms with their indicated angular or row values. Constants are independent of rank and angular dimension. The estimates apply uniformly to the entire low spectral range, not only to a selected eigenfunction.

At the massive-window scale

$$
\varepsilon=\frac b{dN^{4/3}}=O(h^{5/3}),
\tag{4}
$$

the ordinary derivative of the complete charge defect is bounded uniformly:

$$
\|\partial_x\mathbf q[\phi]\|\le C\|\phi\|,
\qquad
\|h\partial_x\mathbf q[\phi]\|^2
=O(h^2)\|\phi\|^2=o(\varepsilon)\|\phi\|^2.
\tag{5}
$$

The same estimate controls the mean defect, the retained centered array and the entire outgoing array. It improves the low-form bounds in [Approximate radial variance transport](core-approximate-variance.md) by using the actual second-order equation.

The complete pointwise defect and variance consequently satisfy

$$
\boxed{\quad
\sup_{x\in I}\|\mathbf q[\phi](x)\|^2
\le C\left[\varepsilon+
\frac{\sqrt\varepsilon(\varepsilon+h)}h\right]\|\phi\|^2,
\qquad
\sup_{x\in I}\langle\phi(x),J(x)\phi(x)\rangle
\le C\sqrt\varepsilon\,\|\phi\|^2
\quad}
\tag{6}
$$

in the regime (4). Thus the complete normalized variance density is $O(N^{-5/3})$, improving the previous $O(N^{-2/3})$ bound. These are absolute densities; they are not divided by the radial norm at a particular point.

The calculation also gives a dimension-free angular observation by the instantaneous positive matrix $W$. No variance-kernel regularity, positive gap or low-level count is proved. These are thirty-fifth-batch derivations pending independent review.

## Actual normalized operator

Keep the fixed angular projection $P$ and interval

$$
I=[\rho_-,\rho]\subset(0,\infty),\qquad
\mathfrak s_N=\sqrt d\,N^{-1/6},\qquad d=N^2-1.
\tag{7}
$$

The full angular drift columns are

$$
K_\alpha(x)=\frac{A_\alpha}{dx}
+\sqrt{\frac dN}\,x^2B_\alpha.
\tag{8}
$$

Write

$$
\begin{gathered}
m_\alpha=PK_\alpha P,\qquad
l_\alpha=(I-P)K_\alpha P,\qquad
\overline m=\frac1{16}\sum_\alpha m_\alpha,\\
J=\frac1{16}\sum_\alpha(m_\alpha-\overline m)^2
+\frac1{16}\sum_\alpha l_\alpha^*l_\alpha.
\end{gathered}
\tag{9}
$$

The exact form and differential expression are

$$
\begin{aligned}
\langle\phi,L_P\phi\rangle
&=\|\mathbf q[\phi]\|^2\\
&=\|(h\partial_x-\overline m)\phi\|^2
+\int_I\langle\phi,J\phi\rangle\,dx,\\
L_P&=-h^2\partial_x^2+W+h\overline m',\qquad
W=\overline m^{\,2}+J\ge0.
\end{aligned}
\tag{10}
$$

The physical Hamiltonian is $H_P=d^2L_P/(2\mathfrak s_N^2)$. The derivative of the mean has the plus sign in (10).

Expanding the retained and outgoing squares proves (1) exactly. The same-charge identities give the further actual expression

$$
W+h\overline m'
=P\left[
\frac{-\Delta_S+a(a-1)}{d^2x^2}
+\frac{2x}{\sqrt{Nd}}F
+2x^4\frac dN v
\right]P,
\qquad a=(9d-1)/2.
\tag{11}
$$

Thus the positivity used below is supplied by the actual complete charge columns, even though the angular Hamiltonian coefficient on the right of (11) includes a signed Yukawa term.

The common-space bounds imply that $K_\alpha P$ and every fixed number of their $x$ derivatives have uniformly bounded norm. Consequently $W$, $W''$, $\overline m'$ and the derivatives needed below are uniformly bounded. At each fixed rank the angular space is finite, so

$$
D(L_P)=H^2(I;\operatorname{Ran}P)\cap
H^1_0(I;\operatorname{Ran}P).
\tag{12}
$$

The low spectral range is contained in this domain and satisfies

$$
\|L_P\phi\|\le\varepsilon\|\phi\|.
\tag{13}
$$

No boundary condition on $\phi'$ or on a charge image is imposed.

## Positive matrix identity

Set

$$
L_0=-h^2\partial_x^2+W=L_P-h\overline m'.
\tag{14}
$$

For a smooth Dirichlet vector, expand its squared norm:

$$
\|L_0\phi\|^2
=\|h^2\phi''\|^2+\|W\phi\|^2
-2h^2\operatorname{Re}\int_I\langle\phi'',W\phi\rangle\,dx.
\tag{15}
$$

The first integration by parts produces
$\int\langle\phi',W\phi'\rangle$
and $\operatorname{Re}\int\langle\phi',W'\phi\rangle$.
Its endpoint term vanishes because $\phi=0$. Since $W'$ is self-adjoint, the latter integral equals
$-\frac12\int\langle\phi,W''\phi\rangle$;
its endpoint term also vanishes because $\phi=0$. Hence

$$
\boxed{\quad
\|h^2\phi''\|^2+\|W\phi\|^2
+2\|W^{1/2}h\phi'\|^2
=\|L_0\phi\|^2
+h^2\int_I\langle\phi,W''\phi\rangle\,dx.
\quad}
\tag{16}
$$

The three terms on the left are nonnegative. This is where positivity of the complete $W$ matters. The sign of $W''$ is not assumed; its norm suffices.

For $\phi\in\operatorname{Ran}\Pi_\varepsilon$, (13)--(14) give

$$
\|L_0\phi\|\le(\varepsilon+Ch)\|\phi\|.
\tag{17}
$$

The uniform bound on $W''$ in (16) then proves the first line of (3). Density in the Dirichlet operator domain justifies (16), or one can first apply it to the smooth eigenfunctions and then to finite spectral sums. The proof uses (13) for the entire spectral packet and does not sum eigenfunction estimates with a multiplicity factor.

## Complete charge derivative

Let $\iota u=(u/4)_{\alpha=1}^{16}$ be the isometric embedding into the row space, and define the full column map

$$
\mathcal K u=\frac14(K_\alpha P u)_{\alpha=1}^{16}.
\tag{18}
$$

Then $\mathcal K^*\mathcal K=W$ and

$$
\mathbf q[\phi]=\iota h\phi'-\mathcal K\phi,
\qquad
h\partial_x\mathbf q[\phi]
=\iota h^2\phi''-h\mathcal K'\phi-\mathcal K h\phi'.
\tag{19}
$$

The first term is bounded by (16), the second by the actual uniform full-column bound on $\mathcal K'$, and the last by

$$
\|\mathcal K h\phi'\|^2
=\|W^{1/2}h\phi'\|^2
\le C(\varepsilon+h)^2\|\phi\|^2.
\tag{20}
$$

Equations (19)--(20) prove the last line of (3). The middle line follows directly from the form identity and (13).

The fixed projections onto retained and outgoing angular components commute with the radial derivative. In particular,

$$
(I-P)\mathbf q[\phi]
=-\frac14(l_\alpha\phi)_\alpha,
\qquad
\frac1{16}\sum_\alpha Pq_\alpha
=(h\partial_x-\overline m)\phi,
\tag{21}
$$

where $q_\alpha=(h\partial_x-K_\alpha)\phi$ denotes an unnormalized individual row. The retained centered row is also a fixed linear combination of the $Pq_\alpha$. Thus every part of the mean-and-variance decomposition has the improved derivative estimate. Nothing is inferred by replacing full charge squares with compressed charge squares.

## Pointwise defect and boundary

The charge defect generally does not have zero boundary trace. For a Hilbert-valued $u\in H^1(I)$, choose a point whose squared norm is at most the interval average and integrate the derivative of $\|u\|^2$. This gives

$$
\sup_{x\in I}\|u(x)\|^2
\le |I|^{-1}\|u\|_{L^2}^2
+2\|u\|_{L^2}\|u'\|_{L^2}.
\tag{22}
$$

Apply (22) to (3) to prove the first assertion in (6). The pointwise mean-and-variance identity is

$$
\|\mathbf q[\phi](x)\|^2
=\|h\phi'(x)-\overline m(x)\phi(x)\|^2
+\langle\phi(x),J(x)\phi(x)\rangle.
\tag{23}
$$

Every term on its right is nonnegative, proving the complete variance bound in (6), including all outgoing energy.

At a Dirichlet endpoint, $\phi=0$ and all sixteen defect rows equal $h\phi'$. Hence the same estimate gives

$$
\|h\phi'(\rho_-)\|^2+\|h\phi'(\rho)\|^2
\le C\left[\varepsilon+
\frac{\sqrt\varepsilon(\varepsilon+h)}h\right]\|\phi\|^2.
\tag{24}
$$

This is a trace bound for actual low retained spectral vectors. It is not a charge-invariant Dirichlet boundary condition.

## Observation by the angular square

The first line of (3) gives an operator-norm observation for the positive angular matrix $W(x)$. For any $\delta>0$, define the measurable multiplication projection

$$
E_\delta(x)=\mathbf1_{[0,\delta]}(W(x)).
\tag{25}
$$

Pointwise spectral calculus gives
$\|(I-E_\delta)u\|\le\delta^{-1}\|Wu\|$.
Therefore

$$
\boxed{\quad
\|(I-E_\delta)\Pi_\varepsilon\|_{L^2\to L^2}
\le C\frac{\varepsilon+h}{\delta}.
\quad}
\tag{26}
$$

At (4), taking $\delta=Mh$ gives a rank-independent tail at most $C/M$. Taking $\delta=h^\theta$ with fixed $0<\theta<1$ gives vanishing norm loss $O(h^{1-\theta})$. This improves the square-root tail obtainable from the first angular-square moment alone.

There is also a pointwise version. Since $\|W\|$ and $\|W'\|$ are uniformly bounded,

$$
\|h\partial_x(W\phi)\|
\le h\|W'\phi\|+\|W h\phi'\|
\le C(\varepsilon+h)\|\phi\|.
\tag{27}
$$

Use $\|W h\phi'\|\le\|W\|^{1/2}\|W^{1/2}h\phi'\|$ and (16) for the last step. The vector $W\phi$ has zero endpoint traces, so

$$
\sup_x\|W(x)\phi(x)\|^2
\le C\frac{(\varepsilon+h)^2}{h}\|\phi\|^2.
\tag{28}
$$

No derivative of $E_\delta$ is used in (26)--(28). The projection may have eigenvalue crossings or variable rank. These formulas do not assert that $E_\delta\phi$ is in a controlled radial form domain, preserve its energy, or bound the rank of $E_\delta$.

## Mass scale and remaining count

At (4), the squared derivative error in (5), converted by the physical Hamiltonian prefactor, satisfies

$$
\frac{d^2}{2\mathfrak s_N^2}
\|h\partial_x\mathbf q[\phi]\|^2
\le \frac C{\mathfrak s_N^2}\|\phi\|^2
=O(N^{-5/3})\|\phi\|^2=o(N^{-1})\|\phi\|^2.
\tag{29}
$$

This is the scale of a squared radial derivative error. It is not a claim that a charge defect is itself a normalized Dirichlet trial state, or that the full Hamiltonian residual has this norm. The pointwise estimate (6) is a separate normalized-density statement.

The eigen-equation therefore removes the growing ordinary derivative bound for the complete small charge defect and makes its radial derivative contribution smaller than the mass-window form scale. It also observes the low spectral range in small instantaneous values of the actual positive angular square $W$.

A radial count still requires control of how many such angular directions exist and how their mean transport meets the two boundary conditions. Neither (26) nor the small defect derivative supplies that dimension bound or a controlled projected radial Hamiltonian. No smooth full variance kernel, positive variance gap, separation of the centered $A$ and $B$ rows, or conclusion about exact global positive eigenvectors is asserted.
