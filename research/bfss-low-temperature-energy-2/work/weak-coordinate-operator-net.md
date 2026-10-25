# Weak coordinate operator net

An arbitrary real \(d\)-dimensional matrix coordinate space, intersected with a Hilbert–Schmidt ball of radius \(\sqrt N D\), has an operator-norm net with

\[
\log M\le35N^2+d\log(1+D/k)
\tag{1}
\]

at mesh \(k>0\). The space need not be a Lie algebra, and its matrices may have operator norm as large as \(\sqrt N D\). In particular, \(d=O(N^2/\log D)\) permits polynomially small mesh at logarithmic covering cost \(O(N^2)\), without a factor \(\log N\).

The estimate keeps the dimension factor in Euclidean ball volume. A Gaussian gives a lower bound on the volume of the operator ball in the actual coordinate space; packing then proves (1). The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This new deduction has not undergone independent review.

## Coordinate space

Let

\[
\mathcal V_N=\operatorname{Herm}_0(N)^9,
\qquad
|Z|^2=\sum_{I=1}^9\operatorname{Tr}Z_I^2,
\qquad
\|Z\|_{\max}=\max_I\|Z_I\|_{\rm op}.
\tag{2}
\]

Let \(W\subset\mathcal V_N\) be any real linear subspace of dimension
\(0\le d\le9(N^2-1)\). Define

\[
B_{2,W}(R)=\{Z\in W:|Z|\le R\},
\qquad
B_{{\rm op},W}(r)=\{Z\in W:\|Z\|_{\max}\le r\}.
\tag{3}
\]

The same argument allows all Hermitian tuples, with \(d\le9N^2\). No independence of spatial or color coordinates and no closure under commutators is assumed.

For \(d=0\), one point covers every nonempty set under consideration. Henceforth assume \(d\ge1\). The zero-radius Hilbert–Schmidt ball is also covered by one point.

## Gaussian operator width

Let \(G_W\) be the standard real Gaussian in the Hilbert–Schmidt space \(W\). For every unit vector \(u\in\mathbb C^N\), the real random variable \(u^*(G_W)_Iu\) is centered Gaussian of variance at most one. Its coefficient vector is the orthogonal projection onto \(W\) of the tuple having \(uu^*\) in component \(I\) and zero elsewhere, whose squared Hilbert–Schmidt norm is one.

A \(1/4\)-net \(\mathcal U\) of the complex unit sphere can be chosen with at most \(9^{2N}\) points, by Euclidean packing in real dimension \(2N\). For any Hermitian matrix \(A\),

\[
\|A\|_{\rm op}\le2\max_{u\in\mathcal U}|u^*Au|.
\tag{4}
\]

Indeed, a unit eigenvector realizing \(\|A\|_{\rm op}\) is within \(1/4\) of a net point, and the corresponding quadratic forms differ by at most \(\|A\|_{\rm op}/2\).

The scalar Gaussian tail and a union bound therefore give

\[
\Pr\{\|G_W\|_{\max}>2t\}
\le18\cdot9^{2N}e^{-t^2/2}.
\tag{5}
\]

Taking \(t=4\sqrt N\) yields

\[
\Pr\{\|G_W\|_{\max}>8\sqrt N\}
\le18\exp[(2\log9-8)N]<\tfrac12.
\tag{6}
\]

This estimate holds for every \(N\ge1\); in the traceless problem, \(N=1\) has already been handled by \(d=0\).

## Operator-ball volume

Use Euclidean Lebesgue measure \(\operatorname{vol}_W\) on \(W\). The standard Gaussian density is at most \((2\pi)^{-d/2}\). Equations (5)–(6) imply

\[
\begin{aligned}
\tfrac12
&\le\Pr\{G_W\in B_{{\rm op},W}(8\sqrt N)\}\\
&\le(2\pi)^{-d/2}(8\sqrt N)^d
\operatorname{vol}_W B_{{\rm op},W}(1).
\end{aligned}
\tag{7}
\]

Thus

\[
\boxed{
\operatorname{vol}_W B_{{\rm op},W}(r)
\ge\frac12
\left(\frac{\sqrt{2\pi}\,r}{8\sqrt N}\right)^d.
}
\tag{8}
\]

This lower bound is in the actual subspace \(W\), including any correlations imposed by its definition.

For comparison, Euclidean ball volume obeys

\[
\operatorname{vol}_W B_{2,W}(R)
\le\left(\sqrt{\frac{2\pi\mathrm e}{d}}\,R\right)^d.
\tag{9}
\]

One direct proof bounds the Gaussian integral below by
\(e^{-\lambda R^2}\operatorname{vol}_W B_{2,W}(R)\)
and uses
\(\int_W e^{-\lambda|z|^2}dz=(\pi/\lambda)^{d/2}\).
Choosing \(\lambda=d/(2R^2)\) gives (9). Its factor \(d^{-d/2}\) is essential below.

## Packing

Choose a maximal \(k\)-separated set \(z_1,\ldots,z_M\) in
\(B_{2,W}(\sqrt N D)\), where separation is measured by \(\|\cdot\|_{\max}\). The open operator balls of radius \(k/2\) about these points are disjoint. Every Hermitian nine-tuple satisfies

\[
|Z|\le3\sqrt N\,\|Z\|_{\max}.
\tag{10}
\]

Hence their union lies in

\[
B_{2,W}\bigl(\sqrt N(D+3k/2)\bigr).
\tag{11}
\]

Volume comparison using (8)–(9) gives the explicit bound

\[
\begin{aligned}
M
&\le2\left[
\frac{16\sqrt{\mathrm e}\,N}{\sqrt d}
\left(\frac Dk+\frac32\right)
\right]^d\\
&\le
\boxed{
2\left[
\frac{24\sqrt{\mathrm e}\,N}{\sqrt d}
\left(1+\frac Dk\right)
\right]^d.
}
\end{aligned}
\tag{12}
\]

The same inequality bounds every finite separated set, so a greedy construction terminates after finitely many points. Maximality gives a \(k\)-net with centers inside the original Hilbert–Schmidt ball.

Taking logarithms,

\[
\log M
\le\log2+d\log(24\sqrt{\mathrm e})
+d\log(1+D/k)
+\frac d2\log(N^2/d).
\tag{13}
\]

For every positive \(x\), \(x\log(1/x)\le1/\mathrm e\). Since \(d\le9N^2\),

\[
\frac d2\log(N^2/d)\le\frac{N^2}{2\mathrm e},
\qquad
d\log(24\sqrt{\mathrm e})\le9N^2\log(24\sqrt{\mathrm e}).
\tag{14}
\]

The numerical sum in (13)–(14) is less than \(35N^2\). This proves

\[
\boxed{
\log\mathcal N\bigl(
B_{2,W}(\sqrt N D),\|\cdot\|_{\max},k
\bigr)
\le35N^2+d\log(1+D/k).
}
\tag{15}
\]

In particular, the apparent \(\sqrt N\) from the Hilbert–Schmidt radius does not produce an \(N^2\log N\) term. The dimension-dependent remainder in (13) is uniformly \(O(N^2)\).

## Small dimension and fine mesh

Set

\[
L=\log(\mathrm e+D),
\qquad
d\le A N^2/L,
\qquad
k\ge c(\mathrm e+D)^{-p},
\quad A,c>0,\quad p\ge0.
\tag{16}
\]

Then

\[
\log(1+D/k)
\le\log(1+c^{-1})+(p+1)L.
\tag{17}
\]

Consequently

\[
\boxed{
\log M
\le
\left[
35+A\bigl(p+1+\log(1+c^{-1})\bigr)
\right]N^2.
}
\tag{18}
\]

The maximum operator norm of the net centers need not be \(O(D)\); the general bound is \(\sqrt N D\). Equation (18) covers such spikes directly.

If the dimension estimate instead has a separate Cartan-sized term,
\(d\le A N^2/L+B N\), the precise consequence is

\[
\log M\le C_{A,p,c}N^2+B N\log(1+D/k).
\tag{19}
\]

The rank-linear radius term is retained explicitly; no assertion that \(N\log D\le C N^2\) uniformly in both parameters is needed.

## Actual reference

For any subset \(\mathscr S\subset B_{2,W}(\sqrt N D)\), the same packing argument applies to a maximal separated set chosen directly in \(\mathscr S\). Its centers therefore satisfy every exact condition used to define \(\mathscr S\), while the count remains bounded by (12) or (15). The set need not be convex or a subspace.

The result also applies to a translated affine coordinate space \(z_0+W\), provided \(|z-z_0|\le\sqrt N D\): translate both the set and the net.

For constraints coupling the retained field to additional variables, one may first form product cover cells and then select one actual full configuration from each nonempty cell. This preserves the coupled conditions and at worst doubles each cover radius. It does not transport a field between different normal fibers or assert that every nearby field satisfies the same nonlinear condition.

The estimate is for a fixed coordinate space \(W\). A union over profiles or spaces needs its own discrete count or gauge reduction. The [buffer orientation gauge reduction](buffer-orientation-gauge.md) supplies canonical buffer profiles when its scalar-cell covariance hypothesis holds.

## Freezing boundary

Equation (18) permits freezing all retained weak positions, including unrestricted buffer-incident coordinates, to polynomial operator accuracy at extensive exponential covering cost when their total dimension satisfies (16). It uses only their Hilbert–Schmidt radius and dimension.

The statement does not replace the weak coordinate space by a Lie algebra, split its fermion module, or infer an interacting heat comparison from a small difference between two retained fields. Nor does the existence of a finite net supply the derivative cost of an IMS partition. Those analytic steps remain separate. The new conclusion is the explicit fixed-space entropy estimate (15), with actual reference points available.
