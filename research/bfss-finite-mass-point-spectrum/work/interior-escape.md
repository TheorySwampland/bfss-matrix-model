# Interior escape bound

## Result

The later [radial barrier](radial-barrier.md) strengthens the spectral-window conclusion to exponential suppression: probability inside $cs_N$ is at most $\exp[-\kappa_cN^2+O(N^{1/3}+\log N)]$ for every fixed $c<3/4$, and probability inside $L\sqrt N$ is at most $\exp[-3N^2\log N+O(N^2)]$. The elementary form-energy, residual, and local coercivity bounds below remain useful independently.

Low-energy states of the canonical relative SU($N$) BFSS operator must leave small balls in the full matrix coordinate space. This conclusion does not require a finite global radius moment, separate finite kinetic or potential expectations, or a virial identity. It applies to all rotation types and both fermion parities.

Set

$$
d=N^2-1,\qquad D=9d,\qquad
r^2=\sum_{I=1}^9\operatorname{Tr}X_I^2,
\qquad s_N=\sqrt d\,N^{-1/6}\sim N^{5/6},
$$

and let $q_N$ be the nonnegative closed form of the canonical operator $h_N$. Define

$$
A_N(R)=\frac{81d^2}{32R^2}-48\sqrt{Nd}\,R.
\tag{1}
$$

For every normalized $\psi\in D(q_N)$ and every $R>0$ with $A_N(R)>0$,

$$
\boxed{\quad
\int_{r\le R}|\psi|^2
\le
\frac{R^2q_N(\psi)+\pi^2/8}
{81d^2/32-48\sqrt{Nd}\,R^3}.
\quad}
\tag{2}
$$

In particular, for fixed $L,b>0$ and $q_N(\psi)\le b/(2N)$,

$$
\int_{r\le L\sqrt N}|\psi|^2=O_{L,b}(N^{-4}).
\tag{3}
$$

For a normalized exact eigenvector $h_N\psi=\varepsilon\psi$, one has the sharper estimate

$$
\boxed{\quad
\int_{r\le R}|\psi|^2
\le
\frac1{2\bigl(81d^2/32-48\sqrt{Nd}\,R^3-\varepsilon R^2\bigr)}
\quad}
\tag{4}
$$

whenever the denominator is positive. For every fixed $0<c<3/8$ and $\varepsilon\le b/(2N)$, choosing $R=cs_N$ gives

$$
\int_{r\le cs_N}|\psi|^2
\le
\left(\frac1{2(81/32-48c^3)}+o(1)\right)d^{-2}.
\tag{5}
$$

For example, $c=1/4$ gives the constant $16/57+o(1)$. The exact-eigenvector conclusion remains true at zero energy.

The same asymptotic bound (5) also holds uniformly for normalized vectors in the full spectral subspace $\operatorname{Ran}\mathbf1_{[0,b/(2N)]}(h_N)$, by the residual estimate below.

These inequalities obstruct normalized low-energy quasimodes, or exact eigenvectors, whose norm remains concentrated at raw matrix radius $O(\sqrt N)$. They do not exclude finite-mass eigenstates spread over radius $N^{5/6}$ or larger, so they do not decide [#70](../input/70-bfss-finite-mass-point-spectrum.md).

## Fermionic multiplier

Write the local differential expression as

$$
h_N=K+V+F,\qquad K=-\tfrac12\Delta_{\mathbb R^D},\qquad V\ge0,
\qquad F(x)=\sum_I\operatorname{Tr}O_I X_I.
$$

The finite-rank identities established in [Virial radius bound](virial-radius.md) imply the operator inequalities on the fermion space

$$
\operatorname{Tr}O_I^2\le64Nd\,\mathbf1,
\qquad
\sum_{I=1}^9\operatorname{Tr}O_I^2\le576Nd\,\mathbf1.
\tag{6}
$$

Their interpretation as operator inequalities, rather than only scalar expectation bounds, follows because the matrix Hilbert-norm Cauchy–Schwarz argument holds for every fermion vector. Explicitly, after diagonalizing $\Gamma^I$ by an orthogonal fermion rotation, write $O_I=\sum_{\alpha=1}^{16}s_\alpha A_\alpha$, with $s_\alpha=\pm1$ and

$$
A_\alpha=\psi_\alpha^2-\frac d{2N}\mathbf1,
\qquad
\operatorname{Tr}A_\alpha^2=\frac{Nd}{4}\mathbf1.
$$

Each $A_\alpha$ and $O_I$ is Hermitian on color space tensored with the fermion space. For every fermion vector $u$, apply Cauchy–Schwarz to the sixteen matrix-valued vectors $A_\alpha u$. This gives

$$
\langle u,\operatorname{Tr}O_I^2u\rangle
\le16\sum_\alpha\langle u,\operatorname{Tr}A_\alpha^2u\rangle
=64Nd\|u\|^2.
$$

Expand the $O_I$ in an orthonormal Hermitian color basis; the trace component, if retained, has zero coordinate coefficient because each $X_I$ is traceless. A second vector-valued Cauchy–Schwarz inequality gives

$$
\|F(x)u\|^2
\le r^2\left\langle u,\sum_I\operatorname{Tr}O_I^2u\right\rangle
\le576Nd\,r^2\|u\|^2.
$$

Therefore the pointwise matrix multiplier satisfies

$$
\boxed{\qquad
\|F(x)\|_{\mathrm{op}}\le24\sqrt{Nd}\,r,
\qquad F(x)\ge-24\sqrt{Nd}\,r\,\mathbf1.
\qquad}
\tag{7}
$$

No bosonic moment assumption enters this pointwise estimate.

## Local kinetic cost

Let $\phi\in H^1(\mathbb R^D;F_N)$ be supported in $r\le2R$. Integration by parts gives the vector-valued uncertainty inequality

$$
\frac D2\|\phi\|^2
\le\|r\phi\|\,\|\nabla\phi\|
\le2R\|\phi\|\,\|\nabla\phi\|.
$$

Thus

$$
\langle\phi,K\phi\rangle
\ge\frac{D^2}{32R^2}\|\phi\|^2.
$$

Together with $V\ge0$ and (7), this proves

$$
q_N(\phi)\ge A_N(R)\|\phi\|^2.
\tag{8}
$$

The dimension in this uncertainty inequality is the full ambient dimension $9(N^2-1)$. Gauge invariance imposes equivariance on these wavefunctions; it does not replace the ambient Euclidean integration measure or the local differential expression used in this calculation.

The balance scale follows exactly from

$$
R=cs_N
\quad\Longrightarrow\quad
R^2A_N(R)=d^2\left(\frac{81}{32}-48c^3\right).
\tag{9}
$$

The bracket is positive precisely when $c<3/8$.

## Form domain and cutoff

The accepted September 24, 2026 threshold manuscript, source commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`, supplies the [closed supercharge domain and symbol identity](../input/openai/threshold-bound-state/sections/02-algebra.tex), `lem:domains` and `alg:symbol`. Its domain statement gives local $H^1$ regularity for every form-domain vector. Multiplication by a bounded real Lipschitz function with bounded gradient preserves the form domain, because

$$
[D_u,\chi]=-i\sigma_u(\nabla\chi),
\qquad
\|\sigma_u(\nabla\chi)\|_{\mathrm{op}}=|\nabla\chi|/\sqrt2.
$$

Consequently every compactly supported cutoff of a form-domain vector has finite local kinetic and polynomial-potential contributions, and (8) applies. Approximation by smooth cutoffs and the source's graph approximation justify the Lipschitz cutoffs below. All cutoffs are radial, hence preserve the physical SU($N$)-invariant space.

For the general form estimate, define a radial Lipschitz angle $\theta_R$ equal to zero on $r\le R$, to $\pi/2$ on $r\ge2R$, and linear between them. Let

$$
\chi_R=\cos\theta_R,\qquad \eta_R=\sin\theta_R.
$$

Then $\chi_R^2+\eta_R^2=1$, $\chi_R$ is supported in $r\le2R$, and

$$
|\nabla\chi_R|^2+|\nabla\eta_R|^2
=|\nabla\theta_R|^2\le\frac{\pi^2}{4R^2}.
$$

The scalar IMS identity and global nonnegativity give

$$
\begin{aligned}
q_N(\chi_R\psi)
&\le q_N(\chi_R\psi)+q_N(\eta_R\psi)\\
&=q_N(\psi)+\frac12\int
\bigl(|\nabla\chi_R|^2+|\nabla\eta_R|^2\bigr)|\psi|^2\\
&\le q_N(\psi)+\frac{\pi^2}{8R^2}.
\end{aligned}
$$

Use (8) and $\chi_R=1$ on $r\le R$ to obtain (2). This argument makes no use of the eigenvalue equation.

## Exact eigenvector

For (4), use the simpler triangular Lipschitz cutoff

$$
\chi_R(r)=
\begin{cases}
1,&r\le R,\\
2-r/R,&R<r<2R,\\
0,&r\ge2R.
\end{cases}
$$

If $h_N\psi=\varepsilon\psi$, the weak eigenvalue equation tested against $\chi_R^2\psi$ gives the exact local identity

$$
q_N(\chi_R\psi)
=\varepsilon\|\chi_R\psi\|^2
 +\frac12\int|\nabla\chi_R|^2|\psi|^2.
\tag{10}
$$

The test belongs to the form domain, which is sufficient to pair against an operator-domain eigenvector. Every derivative and potential term involving the cutoff is local. Thus (10) invokes neither a global kinetic expectation nor an unbounded dilation commutator.

Combining (8) and (10) gives

$$
\bigl(A_N(R)-\varepsilon\bigr)\|\chi_R\psi\|^2
\le\frac1{2R^2}\int_{R<r<2R}|\psi|^2
\le\frac1{2R^2}.
$$

This proves (4). Substitution of (9) gives (5), since

$$
\frac{\varepsilon R^2}{d^2}
=\frac{c^2\varepsilon}{dN^{1/3}}=O(N^{-10/3})
$$

in the finite-mass window.

### Iteration

Retaining the shell probability yields a stronger statement deep inside the natural radius scale. Write $p_N(R)=\int_{r\le R}|\psi|^2$ and

$$
\Delta_N(R)=R^2\bigl(A_N(R)-\varepsilon\bigr).
$$

Whenever $\Delta_N(R)>0$, the preceding estimate gives

$$
p_N(R)\le\frac{p_N(2R)}{1+2\Delta_N(R)}.
\tag{11}
$$

For $R\le s_N/4$ and $\varepsilon\le b/(2N)$, one has $\Delta_N(R)\ge d^2$ for all sufficiently large $N$. Therefore, if $2^{k-1}R\le s_N/4$,

$$
p_N(R)\le(1+2d^2)^{-k}.
\tag{12}
$$

For $R=L\sqrt N$ with fixed $L>0$, one can take $k=(\log N)/(3\log2)+O(1)$. Hence

$$
\log p_N(L\sqrt N)
\le-\frac4{3\log2}(\log N)^2+O(\log N).
\tag{13}
$$

The one-step bound already suffices for the obstruction; this iteration records the stronger consequence of the same local identity.

## Quasimode and spectral consequence

If $\phi\in D(h_N)$ is normalized and

$$
\|(h_N-e)\phi\|\le\delta,
$$

then $q_N(\phi)\le e+\delta$. Thus (2) applies with $q_N(\phi)$ replaced by $e+\delta$. It follows that a full-operator quasimode with $e=O(N^{-1})$ and $\delta=o(N^{-1})$ cannot have a fixed positive fraction of its norm in $r\le L\sqrt N$.

A sharper residual estimate uses the triangular cutoff directly. Put

$$
x=\|\chi_R\phi\|,\qquad
a=A_N(R)-e>0,\qquad b_R=\frac1{2R^2}.
$$

The local identity now includes the residual $\rho=(h_N-e)\phi$:

$$
q_N(\chi_R\phi)
=e x^2+\operatorname{Re}\langle\chi_R^2\phi,\rho\rangle
 +\frac12\int|\nabla\chi_R|^2|\phi|^2.
$$

Since $\|\chi_R^2\phi\|\le x$, this yields $ax^2\le\delta x+b_R$, and hence

$$
\int_{r\le R}|\phi|^2
\le\left(\frac{\delta+\sqrt{\delta^2+4ab_R}}{2a}\right)^2.
\tag{14}
$$

Conversely, any normalized form-domain vector with interior probability at least $p>0$ satisfies

$$
q_N(\phi)\ge pA_N(R)-\frac{\pi^2}{8R^2}.
\tag{15}
$$

For $R=L\sqrt N$, the right side is of order $N^3$ when $p$ is fixed. A full-operator low-energy claim for such a vector must therefore fail unless its norm extends to larger radius. This conclusion concerns the full BFSS wavefunction, including any transverse factor, rather than only a collective coordinate along an embedding.

For a normalized vector in the spectral subspace $\operatorname{Ran}\mathbf1_{[0,E]}(h_N)$, the spectral theorem gives $\|(h_N-E/2)\phi\|\le E/2$. Thus (14) applies with $e=\delta=E/2$. For $E\le b/(2N)$ and $R=cs_N$ with fixed $0<c<3/8$, it gives

$$
\left\|\mathbf1_{\{r\le cs_N\}}\mathbf1_{[0,E]}(h_N)\right\|_{\mathrm{op}}^2
\le
\left(\frac1{2(81/32-48c^3)}+o(1)\right)d^{-2}.
\tag{16}
$$

Here $a$ is of order $N^{7/3}$, $b_R$ is of order $N^{-5/3}$, and $\delta=O(N^{-1})=o(\sqrt{ab_R})$, which explains the asymptotic constant. This estimate includes both point and continuous spectrum and does not distinguish them. The less restrictive form-energy bound (2) also applies, even when no spectral cutoff or residual bound is available.

The result closes the small-norm, large-second-moment loophole for constructions concentrated at radius $O(\sqrt N)$: it controls the probability itself. It leaves open whether exact eigenstates exist farther out, which is the part relevant to the unresolved existence question.
