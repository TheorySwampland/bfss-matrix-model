# Spectral coarea split

A large coordinate matrix of a low-quartic tuple supplies a spectral block split with both a positive rectangular gap and a controlled aggregate cross radius. Its squared radius is an explicit multiple of the total ground-state width of the corresponding cross oscillators, linear in the valley threshold. This includes the remaining logarithmic valley with its exact radius-dependent multiplier. An exact compression estimate and a finite tree accounting accompany the split. These are finite-dimensional geometric statements; they do not construct a smooth localization, prove a heat estimate, or establish the operator-norm tube hypothesis of the current local block theorem.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [scalar fermion heat reduction](scalar-fermion-heat-reduction.md), its [independent review](scalar-fermion-heat-reduction-review.md), and [logarithmic valley localization](logarithmic-valley-localization.md) were read. All matrix norms and kinetic coefficients use the physical Hilbert–Schmidt convention of those sources.

All twenty-eight equations, the exact ambient scale, the finite tree accounting, and the stated spectral-chart limitation passed the [independent review](spectral-coarea-split-review.md).

## Setting

Let \(2\le m\le N\). Here \(m\) is the current block rank and \(N\) is the ambient kinetic and quartic rank. Let \(X_1,\ldots,X_9\) be traceless Hermitian \(m\times m\) matrices, and put

\[
R^2=\sum_I\|X_I\|_{\rm HS}^2,
\qquad
Q(X)=\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2,
\qquad
V_{N;m}(X)=\frac N2Q(X).
\tag{1}
\]

Assume \(R>0\). Choose a coordinate of maximal Hilbert–Schmidt norm and denote it by \(A\). Then

\[
a=\|A\|_{\rm HS}\ge R/3,
\qquad
E_A=\sum_I\|[A,X_I]\|_{\rm HS}^2\le Q(X).
\tag{2}
\]

The last inequality has no factor two: for one fixed coordinate, each nonzero summand is one of the unordered pairs in (1). For a nontraceless block, first subtract its nine scalar block means. This changes neither its commutators nor any cross block.

## Spectral covariance

Diagonalize \(A\), with ordered eigenvalues \(\alpha_1\le\cdots\le\alpha_m\). Write

\[
d_j=\alpha_{j+1}-\alpha_j,
\qquad
w_{uv}=\sum_I|(X_I)_{uv}|^2,
\qquad
W_j=\sum_{u\le j<v}w_{uv}
\quad(1\le j<m).
\tag{3}
\]

The weights are symmetric and nonnegative. If \(P_j\) is the spectral cut after the first \(j\) eigenvalues, its full Hermitian cross part has squared physical norm \(2W_j\). Directly,

\[
E_A=2\sum_{u<v}w_{uv}(\alpha_v-\alpha_u)^2
\ge2\sum_{j=1}^{m-1}d_j^2W_j.
\tag{4}
\]

The inequality expands each difference as a sum of nonnegative consecutive gaps and discards the positive mixed terms.

Trace zero expresses the eigenvalue vector in terms of its gaps. Its exact covariance matrix and row sums are

\[
a^2=d^{\mathsf T}Kd,
\qquad
K_{j\ell}=\frac{\min(j,\ell)\,[m-\max(j,\ell)]}{m},
\qquad
\sum_{\ell=1}^{m-1}K_{j\ell}=\frac{j(m-j)}2.
\tag{5}
\]

For example, the gap \(d_j\) multiplies the centered step vector \(\mathbf1_{\{u>j\}}-(m-j)/m\); its inner product with the corresponding \(\ell\)-step gives (5). Since \(K_{j\ell}\ge0\), applying \(2d_jd_\ell\le d_j^2+d_\ell^2\) yields

\[
\sum_{j=1}^{m-1}j(m-j)d_j^2\ge2a^2.
\tag{6}
\]

Without a gap restriction, (4) and (6) already imply \(\min_j mW_j/[j(m-j)]\le mE_A/(4a^2)\). The next step retains a definite separating gap as well.

## Gap selection

Set

\[
\Delta=\frac{\sqrt6\,a}{\sqrt{m(m^2-1)}},
\qquad
\mathcal J=\{j:d_j\ge\Delta\}.
\tag{7}
\]

The elementary identity \(\sum_{j=1}^{m-1}j(m-j)=m(m^2-1)/6\) shows that the complementary gaps contribute at most \(a^2\) to the left side of (6). Therefore

\[
\sum_{j\in\mathcal J}j(m-j)d_j^2\ge a^2>0.
\tag{8}
\]

In particular \(\mathcal J\) is nonempty. Average the ratios \(2W_j/[j(m-j)]\) on this set with weights \(j(m-j)d_j^2\), and use (4). There is a cut \(k\in\mathcal J\), with spectral projection \(P=P_k\), such that

\[
\boxed{
\begin{aligned}
\alpha_{k+1}-\alpha_k&\ge\Delta,
&\Delta&\ge\sqrt{\frac23}\,
\frac{R}{\sqrt{m(m^2-1)}},\\
y^2:=2\sum_I\|PX_I(1-P)\|_{\rm HS}^2
&\le\frac{E_A}{a^2}\,k(m-k)
\le\frac{9Q(X)}{R^2}\,k(m-k).
\end{aligned}
}
\tag{9}
\]

Repeated eigenvalues within either block cause no ambiguity for this cut, because its separating gap is positive. For every rectangular matrix \(Z:P^\perp\mathbb C^m\to P\mathbb C^m\), the chosen coordinate alone gives

\[
\|A_PZ-ZA_{P^\perp}\|_{\rm HS}^2
\ge\Delta^2\|Z\|_{\rm HS}^2.
\tag{10}
\]

Thus the complete rectangular adjoint inertia is also at least \(\Delta^2\). The statement is pointwise and invariant under simultaneous unitary conjugation; no differentiability of the selection \(X\mapsto P\) is asserted. The selected cross part need not be orthogonal to the full gauge orbit, so this single-coordinate spectral slice also does not establish the local theorem's normal-slice equation or normal-map injectivity.

## Ambient scale

The exact inherited scale is

\[
\gamma_m=(m/N)^{1/3},
\qquad
X=\gamma_m x,
\qquad
\left(-\frac{\Delta_X}{2N}+\frac N2Q(X)+F_m(X)\right)
\simeq
\gamma_m\left(-\frac{\Delta_x}{2m}+\frac m2Q(x)+F_m(x)\right).
\tag{11}
\]

Here \(\simeq\) denotes the unitary coordinate dilation, and \(F_m\) is the original rank-\(m\) Yukawa multiplication expression. The kinetic and quartic terms scale by \(\gamma_m\) because \(N\gamma_m^3=m\); the Yukawa term is linear in the coordinates. If a scalar regulator mass \(\mu\) is included, its canonical mass after this dilation is \(\mu/\gamma_m\). Equation (11) is used only to identify the geometric scale.

Put \(a_m=\sqrt{32m(m^2-1)}\), and let \(\tau>0\) be a valley threshold. The canonical rank-\(m\) linear valley and outer-radius conditions become exactly

\[
\boxed{
\frac N2Q(X)\le\tau a_m\sqrt{R^2+\gamma_m^2m},
\qquad
R^2\ge\gamma_m^2m.
}
\tag{12}
\]

Indeed, multiply the canonical inequality \((m/2)Q(x)\le\tau a_m\sqrt{|x|^2+m}\) by \(\gamma_m\). Replacing \(\gamma_m^2m\) by \(m\) inside the valley square root would enlarge that inequality's region when \(m<N\); the displayed outer-radius condition has its own exact scaling.

Under (12), keep the actual maximal-coordinate norm \(a\) until the last step. Equations (2), (7), and (9) give

\[
\begin{aligned}
\frac{Q(X)}{a^2}
&\le\frac{2\tau a_m\sqrt{R^2+\gamma_m^2m}}{Na^2}
\le\frac{6\sqrt2\,\tau a_m}{Na}
=\frac{48\sqrt6\,\tau}{N\Delta},\\
\boxed{\quad
y^2\le48\sqrt6\,\tau\frac{k(m-k)}{N\Delta}.
\quad}
\end{aligned}
\tag{13}
\]

The numerical coefficient is independent of both ranks and the tuple amplitude; the threshold enters exactly linearly. For the fixed threshold \(\tau=16\), write \(C_{\rm co}=768\sqrt6\), which is the coefficient used in the tree statement below.

## Oscillator comparison

The chosen coordinate \(A\) has no cross block. The other eight coordinates contain \(8k(m-k)\) complex, or \(16k(m-k)\) real physical cross coordinates. For reference oscillators of frequency \(\Delta\) with physical kinetic coefficient \(1/(2N)\), each real coordinate has ground-state variance \(1/(2N\Delta)\). Their aggregate squared radius is therefore

\[
\mathbb E_{\rm osc}|Y|_{\rm HS}^2
=\frac{8k(m-k)}{N\Delta}.
\tag{14}
\]

Equation (13) is \(6\sqrt6\,\tau\) times this aggregate width. Under the same ambient dilation, the reference operator-norm tube scale is \(\max_I\|PX_I(1-P)\|_{\rm op}^2\le c^2m/(N\Delta)=c^2\gamma_m^3/\Delta\), with a rank-independent \(c\). This is the radius scaling in the [current local block theorem](near-unit-two-block-heat.md#ambient-coefficient-by-dilation); it is only one of that theorem's geometric hypotheses. The aggregate bound does not imply it. The immediate implication is only

\[
\max_I\|PX_I(1-P)\|_{\rm op}^2
\le\frac{y^2}{2}
\le24\sqrt6\,\tau\frac{k(m-k)}{N\Delta}.
\tag{15}
\]

Relative to the reference operator radius, the last coefficient can grow as \(k(m-k)/m\), and hence linearly in the block rank for a balanced split. Also (9) guarantees only \(\Delta\) of order \(R/m^{3/2}\); the local theorem's positive separation threshold and its other geometric hypotheses remain separate requirements. The local heat theorem cannot be invoked from (13) alone.

## Compression

For any orthogonal block partition of the ambient matrix space, let \(\mathcal P\) be the block-diagonal pinching and put

\[
D_I=\mathcal P X_I,
\qquad
Y_I=X_I-D_I,
\qquad
\mathcal P[X_I,X_J]=[D_I,D_J]+\mathcal P[Y_I,Y_J].
\tag{16}
\]

The mixed commutators have zero block-diagonal part. Pinching contracts the Hilbert–Schmidt norm, and the elementary Hermitian estimate \(\|[B,C]\|_{\rm HS}^2\le2\|B\|_{\rm HS}^2\|C\|_{\rm HS}^2\) gives \(Q(Y)\le\|Y\|_{\rm HS}^4\). Minkowski's inequality on the direct sum of commutator spaces proves

\[
\boxed{
\sqrt{Q(D)}\le\sqrt{Q(X)}+\|Y\|_{\rm HS}^2,
\qquad
Q(D)\le(1+\eta)Q(X)+(1+\eta^{-1})\|Y\|_{\rm HS}^4
\quad(\eta>0).
}
\tag{17}
\]

The estimate has no block-count or tree-depth factor. It does not assert that each compressed child inherits its parent's valley condition. Cancellations between the two terms on the right side of (16) are precisely why such inheritance is unavailable from pinching alone.

## Tree certificate

Start from a traceless \(N\times N\) tuple, fix \(\Delta_0>0\), and retain the ambient coefficient \(N\) throughout. At a node of rank \(m\ge2\), subtract its scalar block means. Split it by (9) only if its centered tuple satisfies (12) with \(\tau=16\) and its value of \(\Delta\) in (7) is at least \(\Delta_0\). Stop otherwise. Rank-one blocks also stop. This is a finite pointwise procedure; its choices need not vary smoothly with the tuple.

There are at most \(N-1\) splits and at most \(N\) terminal blocks. Let their ranks be \(m_1,\ldots,m_J\). Cross entries removed at different tree nodes are orthogonal, and the elementary binary-tree identity is

\[
\sum_{\rm node}k(m-k)
=\frac12\left(N^2-\sum_{\alpha=1}^Jm_\alpha^2\right).
\tag{18}
\]

Writing \(D\) for the final block-diagonal compression and \(Y=X-D\), equations (13) and (18) give the depth-free bound

\[
\boxed{
\|Y\|_{\rm HS}^2
\le\frac{C_{\rm co}}N
\sum_{\rm node}\frac{k(m-k)}{\Delta_{\rm node}}
\le\frac{C_{\rm co}}{2N\Delta_0}
\left(N^2-\sum_\alpha m_\alpha^2\right)
\le\frac{C_{\rm co}N}{2\Delta_0}.
}
\tag{19}
\]

Combining this with (17) preserves the absence of a depth factor:

\[
Q(D)\le(1+\eta)Q(X)
+(1+\eta^{-1})\frac{C_{\rm co}^2N^2}{4\Delta_0^2}.
\tag{20}
\]

Each terminal block decomposes as \(D_{I,\alpha}=b_{I,\alpha}1_{m_\alpha}+A_{I,\alpha}\), with \(\operatorname{Tr}A_{I,\alpha}=0\). Total trace zero imposes \(\sum_\alpha m_\alpha b_{I,\alpha}=0\), so the scalar center coordinate space has exactly \(9(J-1)\le9(N-1)\) dimensions. This is a count of geometric center parameters, not a proof that these are the only infrared directions of the scalar heat problem.

The stopping conditions leave centered terminal tuples to control. In particular, a node stopped only because \(\Delta<\Delta_0\) may still have

\[
R^2<\frac32\Delta_0^2m(m^2-1),
\tag{21}
\]

which is not a bound of order \(m\) uniformly in rank. No heat estimate for that remaining region, or operator-norm estimate for the removed cross pieces, is supplied by the tree accounting.

For varying node thresholds \(\tau_{\rm node}\), the first sum in (19) instead has coefficient \(48\sqrt6\,\tau_{\rm node}\) inside the sum. Applying the same \(\Delta_{\rm node}\ge\Delta_0\) argument to obtain a uniform telescoped bound requires a uniform upper bound for these thresholds; alternatively, their weighted contribution needs separate control. Their dependence on amplitude cannot simply be suppressed.

## Spectral-chart limitation

The distinction between aggregate and operator-norm width occurs inside the actual root valley. Fix \(L\ge1\), independently of rank. For each \(N\ge2\), take only two nonzero matrices,

\[
A_{jj}=LN\cos\!\left(\frac{\pi(j-1/2)}N\right),
\qquad
B_{j,j+1}=B_{j+1,j}=\sqrt{N/L},
\qquad 1\le j<N.
\tag{22}
\]

Both are traceless Hermitian. The cosine vector is the first nonconstant eigenvector of the unweighted path Laplacian, with eigenvalue \(2(1-\cos(\pi/N))\). Consequently

\[
\begin{aligned}
\|A\|_{\rm HS}^2&=L^2N^3/2,
&\|B\|_{\rm HS}^2&=2N(N-1)/L,\\
Q(A,B)&=2LN^4(1-\cos(\pi/N)),
&V_{N;N}(A,B)&=LN^5(1-\cos(\pi/N)).
\end{aligned}
\tag{23}
\]

The diagonal matrix is a maximal-norm coordinate: the inequality holds at \(L=1\) because \(N^3/2-2N(N-1)=N(N-2)^2/2\ge0\), and increasing \(L\) only strengthens it. Also \(R^2\ge N\). Using \(1-\cos t\le t^2/2\) and \(a_N R\ge4LN^2\sqrt{N^2-1}\), one obtains the rigorous valley estimate

\[
\frac{V_{N;N}(A,B)}{a_N\sqrt{R^2+N}}
\le\frac{\pi^2N}{8\sqrt{N^2-1}}
\le\frac{\pi^2}{4\sqrt3}<16.
\tag{24}
\]

Every nontrivial spectral threshold of \(A\) cuts exactly one edge of the path matrix \(B\). If it cuts between indices \(j\) and \(j+1\), its spectral gap and cross operator norm are exactly

\[
g_j=2LN\sin\!\left(\frac{\pi j}N\right)
\sin\!\left(\frac{\pi}{2N}\right),
\qquad
\|P_jB(1-P_j)\|_{\rm op}^2=N/L,
\qquad
y_j^2=2N/L.
\tag{25}
\]

Fix any desired gap threshold \(\delta_0>0\) and any operator-width constant \(c>0\), independently of rank, and choose the fixed \(L\) so that \(\sqrt3L\ge\delta_0\). For \(N>c^2L/\delta_0\), every spectral threshold of this particular coordinate has one of two failures: either \(g_j<\delta_0\), or, for every certified gap \(\delta\in[\delta_0,g_j]\), its cross norm violates \(\|P_jB(1-P_j)\|_{\rm op}\le c/\sqrt\delta\). Indeed the proposed upper squared norm is at most \(c^2/\delta_0<N/L\). The conclusion covers every qualifying spectral cut of \(A\), rather than only a central cut.

For this example the value in (7) is \(\Delta=\sqrt3LN/\sqrt{N^2-1}\ge\delta_0\), so every cut selected by the coarea construction satisfies the desired fixed gap threshold and the valid aggregate estimate. Thus the operator-width failure is not merely the absence of a sufficiently large selected gap. The example disproves promotion of that aggregate conclusion to the stated operator-width conclusion in these spectral charts. It makes no assertion about other coordinates, arbitrary unitary gauges, or every possible block construction.

## Logarithmic valley

The complete [logarithmic valley localization](logarithmic-valley-localization.md) supplies the remaining full-rank domain with a threshold that grows with radius. Distinguish its fixed cutoff parameter \(\Delta_{\rm cut}\) from the spectral gap \(\Delta\) above. In the notation of that source, its open valley domain satisfies

\[
\begin{aligned}
\ell_N&=\log\bigl(8N(N^2-1)\bigr),\\
\tau_N(R)&=2+6\Delta_{\rm cut}
+\frac{\Delta_{\rm cut}}{2\ell_N}
\log\left(1+\frac{R^2}{N}\right),\\
V_{N;N}(X)&<\tau_N(R)a_N\sqrt{R^2+N}.
\end{aligned}
\tag{26}
\]

This is exactly its domain \(u<t_N+2\Delta_{\rm cut}\), because the radial variable there is \(y=\tfrac12\log(1+R^2/N)\). At every point of this domain with \(R^2\ge N\), apply (9) and (13) with \(m=N\), \(\gamma_N=1\), and the actual value \(\tau=\tau_N(R)\). The resulting spectral cut obeys

\[
\boxed{
\alpha_{k+1}-\alpha_k\ge\Delta,
\qquad
y^2\le48\sqrt6\,\tau_N(R)
\frac{k(N-k)}{N\Delta}.
}
\tag{27}
\]

Thus the logarithmic enlargement is an exact factor \(\tau_N(R)\) in the squared radius, or \(\sqrt{\tau_N(R)}\) in the radius. With normalized amplitude \(\mathcal R=R/\sqrt N\ge1\),

\[
\tau_N(R)=2+6\Delta_{\rm cut}
+\frac{\Delta_{\rm cut}}{2\ell_N}\log(1+\mathcal R^2)
=O_{\Delta_{\rm cut}}\left(1+\frac{\log\mathcal R}{\log N}\right),
\qquad N\ge2.
\tag{28}
\]

The equality retains the full multiplier; the final estimate uses \(\ell_N\ge3\log N\) and \(\log(1+\mathcal R^2)\le\log2+2\log\mathcal R\). The cutoff construction has \(\Delta_{\rm cut}\ge\pi\), so \(\tau_N(R)>16\). In particular the cosine-path example already belongs to this enlarged valley.

The existing valley IMS estimate in the cited source does not provide an IMS estimate for the new block selection. Equations (27)–(28) also do not improve (15) to an operator-norm radius or give a uniform threshold for a recursive tree on the entire unbounded logarithmic valley.

## Next hypothesis

A usable extension toward the current local block theorem would have to control the part of the linear valley for which aggregate cross width does not give the rank-independent operator-norm radius of squared size \(m/(N\Delta)\) at the required positive gap. The example shows that retaining the same threshold charts and simply strengthening their pointwise norm conclusion is insufficient.

One sufficient additional input would be a cover with a smooth partition of unity whose supported block coordinates satisfy the required operator-norm radius and whose remaining region has an independent scalar form or heat estimate. The partition would also need an explicit bound on its summed squared gradients for the physical coefficient \(1/(2N)\). Alternatively, a local theorem allowing the scale-tagged aggregate radii in (19) could use the present certificate directly, provided its scalar interaction and metric errors were controlled at those radii. Neither input is proved here. The positive result of this note is the simultaneous gap and aggregate-width split, with exact ambient scaling and depth-free compression accounting.
