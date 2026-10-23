# Determinant forest color bound

Closed logarithmic trace vertices admit a rank-uniform adjoint-color contraction. Its unrestricted completely bounded extension does not: an explicit ancilla gives norm at least \(N-1/N\). A denominator-free compound-minor Carleman bound is nevertheless available, but its exterior-power norm does not preserve the single-loop structure needed for the connected \(N^2\) count. A two-leaf determinant example already retains an \(N^4\) contribution.

The [entry](../ENTRY.md) was reread in full. This note continues the exact finite-coupling determinant representation and absolute majorant in the [row Fredholm bound](fermion-row-fredholm-bound.md). It addresses the tensor estimate needed by a determinant forest; it does not add another isolated BFSS perturbative coefficient. The distinction between trace loop vertices and ordinary matrix-component trees is also central to [Rivasseau, *Constructive Matrix Theory*, arXiv:0706.1224, Sections 2 and 5.1](https://arxiv.org/pdf/0706.1224). The calculations below are elementary finite-dimensional identities and have not undergone independent review.

## Closed trace contraction

Let \(V=\mathbb C^N\), identify
\(\operatorname{End}V\simeq V_L\otimes V_R\) by vectorization, and use a trace-orthonormal Hermitian basis \(t_a\) of \(\mathfrak{su}(N)\). Define
\[
L_a=t_a\otimes1-1\otimes t_a^{\mathsf T},
\qquad
\mathcal T_N(A)=\frac1N\sum_a
\operatorname{Tr}_{V_L\otimes V_R}(A L_a)L_a.
\tag{1}
\]
The central generator can be added to the sum because its adjoint action vanishes.

Writing \(\operatorname{Tr}_L,\operatorname{Tr}_R\) for unnormalized partial traces, put
\[
X_A=\operatorname{Tr}_R A-(\operatorname{Tr}_L A)^{\mathsf T}.
\]
Completeness gives the exact identity
\[
\boxed{\quad
\mathcal T_N(A)
=\frac1N\left(X_A\otimes1-1\otimes X_A^{\mathsf T}\right).
\quad}
\tag{2}
\]
Each partial trace has operator norm at most \(N\), and ordinary transpose preserves operator norm. Consequently
\[
\boxed{\qquad
\|\mathcal T_N(A)\|\le4\|A\|.
\qquad}
\tag{3}
\]
The identity remains valid when \(A\) acts only on the traceless color space: extend \(A\) by zero on the scalar matrix.

This is the useful leaf contraction for an ordinary trace loop. If a leaf contains a product \(A\) of bounded resolvents and already fused insertions, its remaining color insertion is \(L_a\). Summing its tree edge produces \(\mathcal T_N(A)\) inside the neighboring trace and costs no power of rank. Repeating the contraction leaves one trace on the \(N^2-1\)-dimensional color space. Tracing a fixed sixteen-dimensional spin space first only changes the numerical constant.

Thus a tree of bounded one-particle Green-kernel trace vertices has the required color power \(N^2\). This statement does not supply a globally bounded fermion Green kernel: the [smooth-path zero](fermion-monodromy-holonomy-deletion.md#smooth-commuting-path-zero) rules out that assumption on the full boson path space.

## Failure of the completely bounded extension

The exact map in (2) is the sum of four maps:
\[
\begin{aligned}
\mathcal T_N(A)
={}&\frac1N(\operatorname{Tr}_R A)\otimes1
+\frac1N1\otimes(\operatorname{Tr}_L A)\\
&-\frac1N(\operatorname{Tr}_L A)^{\mathsf T}\otimes1
-\frac1N1\otimes(\operatorname{Tr}_R A)^{\mathsf T}.
\end{aligned}
\tag{4}
\]
The first two are conditional expectations. The cross terms contain a transpose, which is harmless for the ordinary norm but not under an arbitrary ancillary amplification.

Take an ancillary space \(W\simeq\mathbb C^N\). Let \(F_{LW}\) be the flip between \(V_L\) and \(W\), and use the norm-one input
\[
A=F_{LW}\otimes1_R.
\]
Let
\[
\Omega_{RW}=\sum_{j=1}^N e_j^R\otimes e_j^W.
\]
The amplified form of (4) gives exactly
\[
\boxed{
(\mathcal T_N\otimes\operatorname{id}_W)(A)
=F_{LW}\otimes1_R
-1_L\otimes|\Omega_{RW}\rangle\langle\Omega_{RW}|.
}
\tag{5}
\]
Indeed, the two terms formed from \(\operatorname{Tr}_L A\) cancel, while the partial transpose of the flip is the rank-one operator
\(|\Omega\rangle\langle\Omega|\).

For a unit vector \(v\in V_L\), put
\(\xi=v\otimes\Omega_{RW}/\sqrt N\). Its expectation of the first operator in (5) is \(1/N\); its expectation of the second is \(N\). Therefore
\[
\boxed{\qquad
\|\mathcal T_N\|_{\mathrm{cb}}\ge N-\frac1N.
\qquad}
\tag{6}
\]
The same counterexample applies after restricting to the traceless color space. Let \(P\) be that projection, and replace the input by
\((P\otimes1_W)A(P\otimes1_W)\), whose norm is at most one. Since every \(L_a\) is supported on \(P\), the output of the amplified map is unchanged.

For a fixed ancillary dimension \(b\), the elementary block-matrix estimate gives
\[
\|\mathcal T_N\otimes\operatorname{id}_{M_b}\|\le4b.
\tag{7}
\]
This is sufficient for a fixed spin space, but not for an exterior-power ancillary space growing with \(N\). No dimension-free completely bounded extension follows from (3).

## Compound-minor Carleman estimate

Let \(A\) be a \(D\times D\) complex matrix, \(B=1+A\), and \(0\le k\le D\). Initially suppose \(B\) is invertible. Define the compound minor
\[
\mathcal M_k(A)=\det\nolimits_2(B)\,\Lambda^kB^{-1}.
\]
There is a denominator-free bound
\[
\boxed{\quad
\|\mathcal M_k(A)\|
\le
\exp\left[\frac{\|A\|_{\mathrm{HS}}^2+k}{2}\right].
\quad}
\tag{8}
\]
To prove it, order the singular values of \(B\) increasingly:
\(0<\sigma_1\le\cdots\le\sigma_D\). Then
\[
\log\|\mathcal M_k(A)\|
=
\sum_{j>k}\log\sigma_j+D-\operatorname{Re}\operatorname{Tr}B.
\]
Subtracting this from the exponent in (8) gives
\[
\begin{aligned}
&\frac{\|A\|_{\mathrm{HS}}^2+k}{2}
-\log\|\mathcal M_k(A)\|\\
&\quad=
\sum_{j>k}
\left(\frac{\sigma_j^2}{2}-\log\sigma_j-\frac12\right)
+\frac12\sum_{j\le k}\sigma_j^2
\ge0.
\end{aligned}
\tag{9}
\]
The scalar inequality follows by minimizing
\(x^2/2-\log x-1/2\) at \(x=1\).

The operator
\(\det(B)\Lambda^kB^{-1}\) consists of complementary minors, so it extends polynomially through singular \(B\). Multiplication by
\(\exp[-\operatorname{Tr}A]\) gives the entire extension of \(\mathcal M_k\), and (8) continues to hold there. Thus the estimate does not require the inverse of a vanishing determinant.

The same estimate holds for the corresponding compound Fredholm minor of a Hilbert–Schmidt operator. Away from singular \(1+A\), finite-rank approximation gives convergence of \(\det_2\) and the inverse in operator norm. At a singular point, analytic Fredholm reduction confines the pole to a finite-dimensional block, where the complementary-minor cancellation just proved removes it. Equation (8) is uniform in the finite-rank approximation.

This gives an exponential factor in the number of exposed legs, rather than a factorial, while retaining the global Carleman weight. It is a determinant statement. Applying it to the squared Majorana trace does not automatically provide the corresponding norm for an unsquared Pfaffian derivative tensor; that bookkeeping must be established for the chosen tensor representation.

## Two-leaf minor contraction

A bounded compound-minor norm alone does not force a single color loop. This can be seen without any singular inverse.

Let \(N\) be even and
\[
Y=\operatorname{diag}(1_{N/2},-1_{N/2}),
\qquad
A=\operatorname{ad}Y.
\]
On the traceless matrix space,
\[
\|A\|=2,\qquad
\operatorname{Tr}A=0,\qquad
\operatorname{Tr}A^2=2N^2,\qquad
\operatorname{Tr}A^3=0,\qquad
\operatorname{Tr}A^4=8N^2.
\tag{10}
\]
Also \(\mathcal T_N(A)=2A\), directly from
\(\operatorname{Tr}(\operatorname{ad}Y\,\operatorname{ad}t_a)=2N\operatorname{Tr}(Yt_a)\).
Take
\[
R=1+\alpha A,\qquad 0<\alpha<\frac12,
\qquad
H=\mathcal T_N(A)=2A.
\]
Both \(R\) and \(R^{-1}\) have operator norms bounded independently of \(N\), for fixed \(\alpha\), and
\(\|\Lambda^2R\|\le(1+2\alpha)^2\).

The normalized second derivative of a determinant at a matrix with inverse \(R\), in two directions \(H\), is
\[
(\operatorname{Tr}RH)^2-\operatorname{Tr}(RHRH).
\tag{11}
\]
This is the contraction produced by two already fused leaf insertions at a determinant vertex. The two terms are precisely the two permutation cycles in the second compound minor. In the example,
\[
\operatorname{Tr}RH=4\alpha N^2,
\qquad
\operatorname{Tr}(RHRH)=(8+32\alpha^2)N^2.
\]
Consequently
\[
\boxed{
(\operatorname{Tr}RH)^2-\operatorname{Tr}(RHRH)
=16\alpha^2N^4-(8+32\alpha^2)N^2.
}
\tag{12}
\]
The antisymmetrization in the compound minor does not remove the \(N^4\) term. For a logarithmic determinant vertex, only the single-cycle term in (11) would remain. A graph connecting determinant vertices by a tree therefore does not, by itself, establish connectedness of their internal trace cycles.

For example, \(\alpha=1/4\) gives \(N^4-10N^2\), while
\(\|R\|=3/2\) and \(\|\Lambda^2R\|\le9/4\).

Equation (12) is an obstruction to that proposed norm deduction, not a counterexample to a connected BFSS pressure bound or to a determinant-weighted estimate: a retained \(\det_2\) weight may offset powers of \(N\). A complete connected forest could also provide additional cancellations. Those effects must be kept explicitly rather than inferred from the exterior-power operator norm.

## Remaining connected estimate

The useful ingredients are now sharply separated. Ordinary closed trace vertices can be fused with (3), and unnormalized compound minors can be bounded through zeros with (8). Passing from the former to the latter introduces unresolved internal trace partitions. An unrestricted ancillary norm cannot repair the passage, by (6), and even the second compound minor admits the extra loop power in (12).

A finite-coupling connected construction must preserve or cancel those internal trace partitions while retaining the denominator-free bound. The current combination does not prove an \(N^2\) bound for the connected logarithm, a rank-uniform Taylor remainder, or a singlet planar limit.
