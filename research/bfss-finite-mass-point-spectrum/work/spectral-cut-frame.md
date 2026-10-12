# Smooth spectral-cut frame

## Result

A scalar root frame built by averaging the location of a spectral cut avoids the first-order internal dependence of an individual eigenvalue edge. It covers every nonzero physical configuration by proper ordered binary cuts, retains the same gap lower bound used by the common fast extraction, and satisfies a square-summed derivative bound $CN^3/r^2$. Its scalar weights are smooth matrix functions, including at internal eigenvalue collisions.

For any fixed canonical partition into physical ground cores and their relative centers, this frame has zero derivative in every traceless internal direction at a block-scalar center configuration. The actual finite second and fourth ground moments then compare its ground row with an exact free-center scalar frame, with a remainder of order $\rho^{-2}$. Unlike the finite saturated-gap construction, this statement permits any number of centers and arbitrary ratios among their separations. It is a scalar-frame theorem; comparing the different fast-extracted canonical channel spaces remains additional work.

The inputs are the ordered-block geometry and common-frame identities already established in this unit. The construction below supplies a new choice of scalar partition; it does not assert a decay improvement for the previous dyadic frame. Written 2026-10-12, fifteenth batch; no separate independent review has been added.

## Cut parameter

Let $N\ge2$, $X=(X_1,\ldots,X_9)$, and

$$
r^2=\sum_i\operatorname{Tr}X_i^2>0,
\qquad \epsilon_N=\frac1{16N^{3/2}},
\qquad Y_e=X_e/r.
\tag{1}
$$

Retain the smooth axis weights $\omega_e$ of [Ordered root partition](root-partition.md), with $\sum_e\omega_e^2=1$ and support in $\|X_e\|\ge r/4$. Fix an even smooth function $h:\mathbb R\to[0,1]$ such that

$$
h(t)=0\quad(|t|\le1),
\qquad h(t)=1\quad(|t|\ge2).
\tag{2}
$$

For a cut parameter $\tau\in[-1,1]$, put

$$
p_e(X,\tau)=\det h\!\left(\frac{Y_e-\tau I_N}{\epsilon_N}\right).
\tag{3}
$$

Where $\tau$ is outside the spectrum of $Y_e$, let $k_e(X,\tau)$ count eigenvalues below $\tau$, with multiplicity. For $1\le k<N$, define

$$
\phi_{e,k}(X,\tau)
=\mathbf1_{\{k_e(X,\tau)=k\}}p_e(X,\tau),
\tag{4}
$$

and set it to zero when $\tau$ is an eigenvalue. This definition is smooth. Indeed, near a spectral crossing of the cut, one factor in (3) is identically zero on an open neighborhood. Elsewhere the count is locally constant and (3) is a smooth matrix function. Degeneracy among eigenvalues on the same side of the cut creates no discontinuity or derivative of an individual eigenvector.

One elementary way to see smoothness of the matrix function is to write $h=1-g$ with $g$ smooth and compactly supported. Its Fourier formula and the Duhamel formula for derivatives of $e^{itY_e}$ show that $g(Y_e)$ is smooth to every finite order in the matrix entries. Taking a determinant preserves smoothness. On compact sets of $(X/r,\tau)$ all these derivatives are bounded at fixed $N$.

The label space is the Hilbert space

$$
\mathscr L_N=\bigoplus_{e=1}^9\bigoplus_{k=1}^{N-1}L^2([-1,1],d\tau).
\tag{5}
$$

The label $k$ specifies the ordered binary cut; $\tau$ only supplies redundant scalar weights for that same cut. It is not a new physical coordinate and carries no derivative in the coefficient charge.

## Uniform cover

Define

$$
J_e(X)=\sum_{k=1}^{N-1}\int_{-1}^1\phi_{e,k}(X,\tau)^2\,d\tau.
\tag{6}
$$

If $\|X_e\|\ge r/4$, the traceless interval variance bound gives spectral width

$$
\lambda_{\max}(Y_e)-\lambda_{\min}(Y_e)
\ge\frac{2\|X_e\|}{\sqrt N\,r}
\ge\frac1{2\sqrt N}.
\tag{7}
$$

Remove the intervals of radius $2\epsilon_N$ about all $N$ eigenvalues. Their total length is at most $4N\epsilon_N=1/(4\sqrt N)$. The remaining part of the open spectral interval has length at least $1/(4\sqrt N)$. There $p_e=1$ and exactly one proper count $1\le k<N$ occurs. Since $\operatorname{spec}Y_e\subset[-1,1]$,

$$
\boxed{J_e(X)\ge\frac1{4\sqrt N}
\quad\text{if }\|X_e\|\ge r/4.}
\tag{8}
$$

The same argument gives a positive lower bound $3/(20\sqrt N)$ on the slightly larger open axis region $\|X_e\|>r/5$. Use this region to define the normalized weight

$$
a_{e,k,\tau}(X)
=\omega_e(X)\frac{\phi_{e,k}(X,\tau)}{\sqrt{J_e(X)}}.
\tag{9}
$$

Extend it by zero off that region. The axis function already vanishes on $\|X_e\|\le r/4$, so this is a smooth extension. The resulting Hilbert-space-valued function $a(X)\in\mathscr L_N$ is homogeneous of degree zero, gauge invariant, and obeys

$$
\boxed{\|a(X)\|_{\mathscr L_N}^2=1.}
\tag{10}
$$

If a weight in (9) is nonzero, the spectrum has distance greater than $\epsilon_N$ from the cut. Its selected adjacent gap therefore satisfies

$$
g_k(X_e)>2\epsilon_N r=\frac{r}{8N^{3/2}}.
\tag{11}
$$

This is stronger than the $r/(16N^{3/2})$ lower bound used in the previous ordered construction. Each such branch has exactly two proper ordered children, and all colors are retained.

## Square-summed derivative

The derivative estimate can be proved without a count of cut labels. In an eigenbasis of $X_e$, write its eigenvalues as $\lambda_j$ and set

$$
u_j=\frac{\lambda_j/r-\tau}{\epsilon_N},
\qquad
b_j=h'(u_j)\prod_{l\ne j}h(u_l).
\tag{12}
$$

Where the cut count is locally constant, the differential of the determinant is

$$
dp_e=\frac1{\epsilon_Nr}
\left(\sum_jb_j\,d\lambda_j
-\sum_jb_j\frac{\lambda_j}{r}\,dr\right).
\tag{13}
$$

The first term is the spectral gradient with diagonal coefficients $b_j$. Equal eigenvalues have equal coefficients, so the expression extends through their degeneracy. Restriction to traceless variations only decreases its norm. Since $\sum_j\lambda_j^2\le r^2$,

$$
|\nabla p_e|^2
\le\frac4{\epsilon_N^2r^2}\sum_jb_j^2.
\tag{14}
$$

At a point where the cut changes rank, all the $\phi_{e,k}$ vanish in a neighborhood. At every other point, at most one proper label is nonzero. Thus the squared derivative summed over $k$ is bounded by (14). Because $0\le h\le1$,

$$
\int_{-1}^1b_j^2\,d\tau
\le\epsilon_N\int_{\mathbb R}|h'(v)|^2\,dv.
\tag{15}
$$

It follows that

$$
\sum_k\int|\nabla\phi_{e,k}|^2\,d\tau
\le\frac{CN}{\epsilon_Nr^2}
\le\frac{CN^{5/2}}{r^2}.
\tag{16}
$$

Normalization in a real Hilbert space projects the derivative orthogonally to the normalized vector. Hence

$$
\sum_k\int\left|\nabla\frac{\phi_{e,k}}{\sqrt{J_e}}\right|^2d\tau
\le J_e^{-1}\sum_k\int|\nabla\phi_{e,k}|^2d\tau.
\tag{17}
$$

Combining (8), (16), and the axis partition identity proves

$$
\boxed{
\sum_{e,k}\int_{-1}^1|\nabla a_{e,k,\tau}(X)|^2\,d\tau
\le\frac{CN^3}{r^2}.
}
\tag{18}
$$

Thus the previously sufficient $CN^4/r^2$ bound is available with room to spare. No later rank exponent is reoptimized here.

For the ground-row argument below, smoothness and compactness of the unit sphere also give, for $j=1,2,3$,

$$
\|D^ja(X)\|_{\mathrm{op}(\text{coordinate}^{\otimes j},\mathscr L_N)}
\le C_{N,j}r^{-j}.
\tag{19}
$$

These constants are finite at fixed rank. They follow from the smooth normalized construction on its slightly enlarged axis regions and homogeneity. The ground-row conclusion does not require explicit rank powers for $j=2,3$.

## Compatibility with physical extraction

For fixed $(e,k)$, the ordered chart, its physical slice map, fast line, common band, and canonical slow charge are independent of $\tau$. They depend on the selected spectral boundary, whose support satisfies (11). The new coefficient space is the direct integral in $\tau$ of the same ordinary chart space. The fast extraction $\mathcal A$ and canonical charge act fiberwise with no $\tau$ derivative.

The scalar map $V:u\mapsto(a_{e,k,\tau}u)$ is an exact isometry by (10). Its commutator column has the same bounded-symbol proof as before, using (18). Thus

$$
\mathcal C_\alpha=L_\alpha V^*+VL_\alpha^*,
\qquad V^*L_\alpha=0,
\tag{20}
$$

and the symmetric compressed connection $\mathcal A\mathcal C_\alpha\mathcal A^*$ have their previous domain and boundedness properties. The sum over labels in those proofs is now a Bochner integral together with the finite $(e,k)$ sum. Cauchy--Schwarz, contraction, and the square-summed symbol estimate are unchanged.

The fast extraction need not differentiate in $\tau$. On a common compact chart core the identities follow directly from Fubini; the existing uniform form and graph estimates then give their closures. The same reasoning applies to each of the finitely many operations in the adaptive forest. Every branch still contains at most $N-1$ nonidentity operations. Consequently all conservative ordinary and weighted estimates of [Adaptive forest frame](adaptive-forest-frame.md) remain valid for this replacement.

This extension retains the full continuous-label Gram kernel. It does not identify that kernel with the Gram matrix of a free scalar frame after fast extraction.

## Quadratic internal dependence

Fix any canonical block partition $N=n_1+\cdots+n_p$, $p\ge2$. Let $C=(C_i)$ be its block-scalar center configuration, with total trace zero, and let $x=(x_i)$ consist of traceless internal matrices in those same blocks. Put

$$
X=C+x,
\qquad \rho=|C|>0,
\qquad u=|x|,
\qquad |C+tx|^2=\rho^2+t^2u^2.
\tag{21}
$$

Use any orthonormal coordinates $c\in\mathbb R^{9(p-1)}$ for the center subspace, so $|c|=\rho$. Define $a^\infty(c)=a(C)$. This is a smooth exact scalar frame on the nonzero center space, including configurations where some centers coincide.

Every first derivative of $a$ in an internal direction vanishes at $C$:

$$
\boxed{D_xa(C)[x]=0.}
\tag{22}
$$

To prove this, first consider one axis and one cut. Away from a crossing of $\tau$, the rank indicator is locally constant. The gradient of the smooth spectral determinant at a block-scalar matrix is scalar on each eigenspace. Its pairing with a variation traceless in each block is zero. If several block centers coincide, their combined eigenspace still has a scalar gradient, with the same conclusion. Near a cut crossing the determinant is identically zero. Also $D_xr(C)=0$ and $D_x\|X_e\|^2(C)=0$, so the normalization $J_e$ and the axis weight have zero internal derivative. This proves (22) in $\mathscr L_N$.

Because (22) holds for every nonzero center configuration, differentiating it in a center direction also gives $D_cD_xa(C)=0$. Taylor's theorem along the segment in (21), using (19) and $|C+tx|\ge\rho$, therefore gives the global estimates

$$
\boxed{
\begin{aligned}
\|a(C+x)-a(C)\|_{\mathscr L_N}
&\le C_Nu^2\rho^{-2},\\
\|D_xa(C+x)\|_{\rm op}
&\le C_Nu\rho^{-2},\\
\|D_ca(C+x)-D_ca(C)\|_{\rm op}
&\le C_Nu^2\rho^{-3}.
\end{aligned}
}
\tag{23}
$$

These hold for arbitrary $u$, not just in a small internal cone. The first norm can also be bounded by two. The constants are for the fixed partition and rank; no minimum separation among the different centers is required. This is the advantage of the symmetric smooth spectral function over a function of one extreme internal eigenvalue.

## Ground projection and critical connection

Insert the actual normalized child ground product

$$
\Omega=\widehat\bigotimes_{a=1}^p\Omega_{n_a},
\qquad
A_2=\left(\int |x|^2\|\Omega\|^2\right)^{1/2},
\qquad
A_4=\left(\int |x|^4\|\Omega\|^2\right)^{1/2}.
\tag{24}
$$

The [accepted fixed-rank ground moments](ground-measure.md) make both constants finite. They include the usual sums and cross terms of child moments; no uniform rank bounds are inferred. Let $J$ insert this product and $J_\oplus$ insert it in every scalar-frame fiber. Let $I$ be the center frame with scalar weights $a^\infty(c)$.

Integrating the first estimate in (23) gives

$$
\|VJ-J_\oplus I\|,
\quad\|V^*J_\oplus-JI^*\|,
\quad\|J_\oplus^*V-IJ^*\|
\le C_NA_4\rho^{-2}.
\tag{25}
$$

The canonical product charge is $D_\alpha=D_{c,\alpha}+M_\alpha$, with $M_\alpha\Omega=0$. Define the free scalar commutator column $l_\alpha=([D_{c,\alpha},a^\infty])$ and its exact connection $C^\infty_\alpha=l_\alpha I^*+Il_\alpha^*$. The internal and center estimates in (23), the scalar CAR symbol, and the finite moments imply the square-integrated entry bound

$$
\left(\int_{\text{label}}
\|[D_\alpha,a]J-J[D_{c,\alpha},a^\infty]\|_{\rm op}^2\right)^{1/2}
\le C_N(A_2\rho^{-2}+A_4\rho^{-3}).
\tag{26}
$$

Here the coordinate operator norms in (23) may be replaced by their Hilbert--Schmidt sums at a cost depending only on the fixed finite coordinate dimension; this is absorbed in $C_N$. No input coefficient moment enters (25)--(26).

The four-term expansion (21) in [Saturated root frame](saturated-root-frame.md) now applies with the label integral. It proves

$$
\boxed{
\|J_\oplus^*\mathcal C_\alpha-C^\infty_\alpha J_\oplus^*\|
\le C_N(A_2\rho^{-2}+A_4\rho^{-3}).
}
\tag{27}
$$

Self-adjointness gives the corresponding inserted-ground column estimate. In particular, on $\rho\ge R>0$,

$$
\boxed{
\|\rho^{3/2}(J_\oplus^*\mathcal C_\alpha
-C^\infty_\alpha J_\oplus^*)\eta\|
\le C_N(A_2R^{-1/2}+A_4R^{-3/2})\|\eta\|.
}
\tag{28}
$$

The arbitrary internally excited part of $\eta$ is allowed. The nondecaying-in-weight term is exactly the free scalar-frame connection and can be handled by its isometric synthesis identity.

## Product-frame propagation consequence

The same argument as equations (24)--(28) of [Saturated root frame](saturated-root-frame.md) applies in dimension $9(p-1)>4$. Namely, suppose the actual coefficient in this fixed canonical product frame satisfies its sourced corrected charge equation, has a three-halves center-weighted source, and has a first-moment frame defect $(I-VV^*)\eta$. Projecting onto the child ground product gives the exact free-frame equation with the additional source (28). Equation (25) makes the difference of the two frame constraints a first-moment error. Free division and exact scalar-frame synthesis then prove

$$
\boxed{\rho^{1/2}J_\oplus^*\eta\in L^2.}
\tag{29}
$$

The excited input has no assumed moment. The free estimate is uniform in positive energy, while the constants here contain the actual ground moments. Adding a fixed center cutoff or a smooth core index changes only finite annular sources, as in the preceding note.

Equation (29) is a theorem for the stated same-product scalar-frame equation. Its proof uses neither a child spectral gap nor a claim that the physical zero state has a nonzero asymptotic coefficient.

## Remaining physical comparison

The frame in (9) is admissible for the physical common-band extraction and its full adaptive recursion. The ground-row improvement in (27) is established before identifying the different extracted slow spaces: it compares a scalar frame over one fixed product with a scalar frame over that product's free centers.

In the actual forest, different cuts can have different core groupings, fast vacuum sections, and center coordinates. Their overlap kernels remain part of the compressed connection and Gram operator. Neither (27) nor its support condition identifies those kernels with $C^\infty$ and $II^*$, and no inverse Gram or already unknown coefficient moment is used to bypass this step.

The construction removes the scalar spectral-edge obstruction for every fixed ground-core partition, including hierarchical center configurations. It leaves a more specific question: establish the actual coordinate and fast-fiber comparison, and treat the retained excited or resonant child components. The rank-two specialization has no internal ground-coordinate error in (25)--(28), because every child is rank one. Its actual nine-axis fast-overlap estimate and positive-eigenstate first moment are proved separately in [Rank-two channel propagation](forest-channel-propagation.md); that proof does not yet cover higher-rank cross-tree kernels. No point-spectrum or mass-accumulation conclusion follows from the scalar construction alone.
