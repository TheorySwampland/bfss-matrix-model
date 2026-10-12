# Ordered root partition

## Result

The arbitrary-internal-diameter result in [Ordered block fast line](block-fast-line.md) permits a simpler exterior decomposition than the nine-stage spectral tree. A single spectral partition in one coordinate direction covers every nonzero configuration. It gives proper ordered blocks, retains every color, and has polynomial gap and IMS cost without a near-commutation gate.

Write

$$
r^2=\sum_{i=1}^9\|X_i\|_{\rm HS}^2,
\qquad
\delta^2=\sum_{i<j}\|[X_i,X_j]\|_{\rm HS}^2,
\qquad
s=\frac{r}{16N^{3/2}}.
\tag{1}
$$

There is a gauge-invariant quadratic partition $\{\chi_\alpha\}$ on $r>0$ such that every branch has a fixed coordinate axis $e$, a proper ordered partition $N=\sum_a n_a$, and spectral projectors $P_a(X_e)$ with

$$
\begin{aligned}
&\sum_\alpha\chi_\alpha^2=1,
&&\sum_\alpha|\nabla\chi_\alpha|^2\le \frac{CN^4}{r^2},\\
&\operatorname{dist}\bigl(\operatorname{spec}(X_e|_{P_a}),
\operatorname{spec}(X_e|_{P_b})\bigr)\ge s
&&\text{for }a\ne b.
\end{aligned}
\tag{2}
$$

Each branch includes at least two blocks. All of its children are ordered in the same axis. If $B_i=\sum_aP_aX_iP_a$, $T_i=X_i-B_i$, and $t^2=\sum_i\|T_i\|_{\rm HS}^2$, then

$$
\boxed{\quad t^2\le\frac{\delta^2}{s^2}
=256N^3\frac{\delta^2}{r^2}.\quad}
\tag{3}
$$

No smallness of $\delta/s^2$ or of the internal diameter is assumed. The construction does not assert that the block centers retain most of $r$, or that internal radii are small. Those were purposes of the additional stages in [Spectral tree localization](tree-localization.md); they are unnecessary for a first application of the ordered fast-line theorem.

For an actual normalized physical eigenvector $h_N\Psi=\varepsilon\Psi$, let $\zeta_R$ be a radial exterior cutoff equal to zero on $r\le R$ and one on $r\ge2R$, with $|\nabla\zeta_R|\le C/R$. Set

$$
\phi_\alpha=\zeta_R\chi_\alpha\Psi,
\qquad
M_0=\sum_\alpha\|\phi_\alpha\|^2,
\qquad
Q_0=\sum_\alpha q_N(\phi_\alpha).
\tag{4}
$$

The exact eigenstate localization identity gives

$$
\boxed{
M_0=\|\zeta_R\Psi\|^2\ge\Pr_\Psi\{r\ge2R\},
\qquad
Q_0\le\varepsilon M_0+E_0,
\quad E_0=\frac{CN^4}{R^2}.
}
\tag{5}
$$

Thus this complete ordered partition has an $o(N^{-1})$ form cost already at $R\gg N^{5/2}$. The later moving-charge estimates require a larger radius. Equation (5) preserves existing exterior norm; it does not force norm to leave the natural-scale core.

## Axis selection

Put $a_e=\|X_e\|_{\rm HS}/r$. Since $\sum_ea_e^2=1$, some $a_e\ge1/3$. Choose a fixed smooth nonnegative function $f$ that vanishes on $[0,1/4]$ and is positive on $[1/3,1]$, and define

$$
\omega_e(X)=\frac{f(a_e)}{\bigl(\sum_i f(a_i)^2\bigr)^{1/2}}.
\tag{6}
$$

The denominator is uniformly positive. These are homogeneous gauge-invariant multipliers, with

$$
\sum_e\omega_e^2=1,
\qquad
\sum_e|\nabla\omega_e|^2\le C/r^2,
\qquad
\operatorname{supp}\omega_e\subset\{\|X_e\|_{\rm HS}\ge r/4\}.
\tag{7}
$$

The possible lack of smoothness of a norm at $X_e=0$ is harmless because $f$ vanishes in a neighborhood of that set.

For each $e$, use the scalar gap partition of [the tree construction](tree-localization.md#scalar-spectral-partition) on the ordered adjacent gaps $g_j=\lambda_{j+1}(X_e)-\lambda_j(X_e)$, at scale (1). Its collision factor is supported on $g_j\le2s$, and every noncollision factor is supported on $g_j\ge s$. If all gaps were collision gaps, the full spectral width would be at most $2(N-1)s$. Since $X_e$ is traceless, the interval variance estimate gives

$$
\|X_e\|_{\rm HS}^2
\le\frac N4\bigl(2(N-1)s\bigr)^2
\le N^3s^2=\frac{r^2}{256}.
\tag{8}
$$

This contradicts the axis support condition in (7). Consequently every nonzero product branch has a proper cut. Keeping all the selected gaps yields a one-level ordered partition; no descendant refinement is made.

For the actual charge-remainder estimate it is advantageous to retain just one selected boundary on each discrete branch, for example the lowest-index noncollision gap. Merge every interval below it into the left child and every interval above it into the right child. This gives exactly two ordered children with the same gap lower bound, while leaving the scalar branch multiplier unchanged. No additional IMS cost is incurred. All subsequent bounds in this note hold for this binary choice as well. Its off-block color space has the further exact property $[\mathfrak n,\mathfrak n]\subset\mathfrak k_0$, which removes the off-block quadratic fast-momentum remainder.

## Partition cost

For fixed $e$, denote the spectral product factors by $U_{e,\boldsymbol k}$ and set $\chi_{e,\boldsymbol k}=\omega_eU_{e,\boldsymbol k}$. Ordered eigenvalue gaps are $\sqrt2$-Lipschitz in the Hilbert--Schmidt metric, and $|\nabla s|/s=1/r$. The scalar tensor-product identity therefore gives

$$
\sum_{\boldsymbol k}|\nabla U_{e,\boldsymbol k}|^2
\le C\sum_{j:g_j>s}g_j^{-2}+CN/r^2
\le CN/s^2.
\tag{9}
$$

Cross terms from either quadratic partition vanish. Hence

$$
\sum_{e,\boldsymbol k}|\nabla(\omega_eU_{e,\boldsymbol k})|^2
=\sum_e|\nabla\omega_e|^2
+\sum_e\omega_e^2\sum_{\boldsymbol k}|\nabla U_{e,\boldsymbol k}|^2
\le CN^4/r^2.
\tag{10}
$$

This proves the first part of (2). There is no multiplicity factor for the number of gap labels. Degeneracy inside an uncut interval is allowed; selected spectral projectors are smooth wherever their boundary gaps remain open. The scalar factors need only be Lipschitz for the form calculation. On compact subsets of $r>0$ the family is locally finite.

Pinching the other eight matrices onto the intervals of $X_e$ removes only matrix entries whose eigenvalue differences have absolute value at least $s$. Since $T_e=0$,

$$
s^2t^2\le\sum_{i\ne e}\|[X_e,X_i]\|_{\rm HS}^2\le\delta^2,
\tag{11}
$$

which proves (3). Applying the physical scalar IMS identity to (10) proves (5), first on bounded radial truncations and then by charge-form closure.

## Moving block form

The one-level geometry also gives the connection bounds used in [Moving block energy](moving-block.md) without a near-commutation assumption. In an eigenbasis of $X_e$, the relative frame generator has entries

$$
K(V)_{ab}=\frac{(V_e)_{ab}}{\lambda_b-\lambda_a}
\quad\text{between distinct selected intervals},
\qquad K(V)_{ab}=0\quad\text{within each interval}.
\tag{12}
$$

Thus

$$
\|K(V)\|_{\rm HS}\le |V|/s,
\qquad
\sum_\mu\|K(e_\mu)\|_{\rm HS}^2
\le\frac{N^2-\sum_an_a^2}{s^2},
\qquad
|\nabla t|\le C(1+r/s)\le CN^{3/2}.
\tag{13}
$$

Every block-diagonal variation preserves these spectral subspaces locally. Hence the block-diagonal distribution has affine leaves and its frame is constant in leaf directions, exactly as in [the affine-leaf proof](tree-frame.md#affine-internal-leaf). No composition of frame changes occurs here.

The moving-charge calculation can use either the traceless internal algebra $\bigoplus_a\mathfrak{su}(n_a)$ or the enlarged algebra

$$
\mathfrak k_0=\left(\bigoplus_a\mathfrak u(n_a)\right)\cap\mathfrak{su}(N).
\tag{14}
$$

For the latter, its flat canonical form is the sum of all internal forms and the free relative-center kinetic form. The proof is unchanged: curvature splits by orthogonal color support, all block-diagonal curvature is allocated to the first positive square, and $[B,B]\in\mathfrak k_0$. Subtracting $\pi_0[T,T]$ recovers the canonical block charge. The projection derivative and mixed-Yukawa bounds in the earlier proof retain the same upper powers of $N$. The abelian center has no intrinsic commutator potential or intrinsic Yukawa term.

Let $C_N=4\sqrt{2N(N^2-1)}$, and put

$$
\mathcal T_2=CN^3\left\{\frac{Q_0}{R^2}
+\left(\frac{C_N}{R}+\frac1{R^4}\right)M_0\right\}.
\tag{15}
$$

The weighted physical estimate in [Moving block energy](moving-block.md#weighted-physical-form), together with (3), proves $\sum_\alpha\int t_\alpha^2|\phi_\alpha|^2\le\mathcal T_2$. Set $\psi_\alpha=\zeta(t_\alpha)\phi_\alpha$, with $\zeta=1$ on $[0,1]$ and $\zeta=0$ on $[2,\infty)$. Then

$$
\begin{aligned}
M&:=\sum_\alpha\|\psi_\alpha\|^2
\ge\Pr_\Psi\{r\ge2R\}-\mathcal T_2,\\
Q&:=\sum_\alpha q_N(\psi_\alpha)
\le\varepsilon M+2E_0+CN^3\mathcal T_2.
\end{aligned}
\tag{16}
$$

Indeed the transition-shell probability is at most $\mathcal T_2$, and the extra gradient square is at most $CN^3$ there by (13). This proves the cutoff estimate by applying the eigenstate IMS identity directly to the combined scalar multipliers.

Writing $u_\alpha(b,t)$ for the flat exact slice representation, let $\mathcal I_s$ be its total canonical slow form, including the free center kinetic energy. The same symmetric projected-charge comparison gives

$$
\begin{aligned}
\sqrt{\mathcal I_s}
&\le\sqrt{Q+CN^{3/2}\sqrt{M\mathcal T_2}
+\mathcal E_{\rm con}(Q,M)}+\sqrt{C\mathcal T_2},\\
\mathcal E_{\rm con}(Q,M)
&=C\left\{\frac aR\sqrt{QM}
+\left[a\sqrt{\frac{C_N}{R}}+\frac{a^2+a}{R^2}\right]M\right\},
\qquad a=CN^4.
\end{aligned}
\tag{17}
$$

The identification with the canonical form uses the exact density half-conjugation and affine-leaf calculation. Each $u_\alpha$ is extended by zero outside its ordered slow domain; the multiplied branch core and form closure justify this extension. The full one-level slice density depends only on $b_e$, and the internal-plus-center transformation is precisely that used in the exact slice charge formula. Conditional fast fibers need not satisfy the separate internal Gauss constraints.

For $0\le\varepsilon\le b/(2N)$, a sufficient unoptimized scale is

$$
\boxed{
R\gg N^{23/2}
\quad\Longrightarrow\quad
\mathcal I_s\le\varepsilon M+o(N^{-1}),
\qquad
M\ge\Pr_\Psi\{r\ge2R\}-o(1).
}
\tag{18}
$$

The leading connection error is $CN^{19/4}/\sqrt R$; the leading added cutoff error is $CN^{15/2}/R$. These give (18) from (15)--(17). The ordered fast-square gap on every branch is at least $cr/N^{9/2}$ by [the selected-charge theorem](block-fast-line.md). Establishing concentration onto that moving line and passing its coefficient to the physical internal domain are subsequent operator steps. The present partition alone supplies neither a positive exterior norm nor a point-spectrum conclusion.

The fifteenth batch supplies two alternative scalar partitions compatible with the same selected-gap estimates. [Saturated factors](saturated-root-frame.md) remove unnecessary large-gap dyadic dependence on a two-core tube; [smooth spectral cuts](spectral-cut-frame.md) give a continuous-label Parseval cover with derivative budget $CN^3/r^2$ and zero first internal derivative at every block-scalar configuration. These are new frame choices. The original dyadic choice retains the actual critical ground-to-excited block proved in [Ground-row geometry](ground-row-geometry.md).
