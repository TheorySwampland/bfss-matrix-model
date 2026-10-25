# Protected core buffer peeling

An arbitrary core-buffer coupling can be removed from most of one scalar-protected core by moving at most \(9q\) additional color directions into a buffer of rank \(q\). The coupling to the enlarged buffer is then bounded by the original internal core width \(R\), independently of the original buffer amplitude. Its curvature contribution has Hilbert–Schmidt square \(O(qR^4)\).

This is a one-step pointwise geometry lemma. It does not extract a core heat factor or provide a chart simultaneously satisfying every earlier gauge condition. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The new deduction has not undergone independent review.

## Protected block

Let \(P_0,Q\) be orthogonal color projections of ranks \(n,q\), with any further color space left unrestricted. Let \(X=(X_I)_{I=1}^9\) be Hermitian, and suppose

\[
P_0X_IP_0=c_IP_0+B_I,
\qquad
B_I=P_0B_IP_0,
\qquad
\max_I\|B_I\|_{\rm op}\le R.
\tag{1}
\]

The scalar vector \(c\in\mathbb R^9\) is fixed. The nine core-buffer columns

\[
\beta_I=P_0X_IQ
\tag{2}
\]

have no amplitude bound.

Let \(L\le P_0\) be the orthogonal projection onto their combined ranges:

\[
\operatorname{ran}L
=\operatorname{span}_{I=1}^9\operatorname{ran}\beta_I,
\qquad
\ell=\operatorname{rank}L\le\min\{n,9q\}.
\tag{3}
\]

Define the remaining core and enlarged buffer by

\[
P_1=P_0-L,\qquad Q_1=Q+L.
\tag{4}
\]

Then

\[
\boxed{
\operatorname{rank}Q_1=q+\ell\le10q,\qquad
P_1X_IQ=0,\qquad
P_1X_IQ_1=P_1B_IL.
}
\tag{5}
\]

The second identity follows from the definition of \(L\). For the third, the old \(Q\)-column vanishes and the scalar term \(c_IP_0\) has no \(P_1\)-to-\(L\) component. Hence

\[
\boxed{
\max_I\|P_1X_IQ_1\|_{\rm op}\le R,\qquad
\|(P_1X_IQ_1)_{I=1}^9\|_{\rm op}\le3R.
}
\tag{6}
\]

The remaining core keeps the same internal width:

\[
P_1X_IP_1=c_IP_1+B_{1,I},
\qquad
B_{1,I}=P_1B_IP_1,\qquad
\|B_{1,I}\|_{\rm op}\le R.
\tag{7}
\]

The result includes \(\ell=0\) and an empty remaining core. It needs no nearest-point hypothesis and no lower bound on any scalar center gap.

## Curvature support and size

The old-buffer Gram curvature is supported entirely on \(L\):

\[
\beta_I\beta_J^\dagger-\beta_J\beta_I^\dagger
=L(\beta_I\beta_J^\dagger-\beta_J\beta_I^\dagger)L.
\tag{8}
\]

Thus its compression to \(P_1\) vanishes exactly, regardless of its original size.

Put \(A_I=P_1B_IL\), regarded as a map from the enlarged buffer to \(P_1\), with zero column on the old \(Q\). The new-buffer curvature is

\[
K_{IJ}=A_IA_J^\dagger-A_JA_I^\dagger.
\tag{9}
\]

Since \(\operatorname{rank}A_I\le\ell\) and \(\|A_I\|_{\rm op}\le R\),

\[
\boxed{
\begin{aligned}
\operatorname{rank}K_{IJ}&\le2\ell,\\
\|K_{IJ}\|_{\rm op}&\le2R^2,\\
\|K_{IJ}\|_1&\le2\ell R^2,\\
\|K_{IJ}\|_{\rm HS}&\le2\sqrt\ell\,R^2.
\end{aligned}
}
\tag{10}
\]

For the last bound, use
\(\|A_IA_J^\dagger\|_{\rm HS}\le\|A_I\|_{\rm op}\|A_J\|_{\rm HS}\).
Summing over the 36 spatial pairs gives

\[
\boxed{
\sum_{I<J}\|K_{IJ}\|_{\rm HS}^2\le144\ell R^4.
}
\tag{11}
\]

All \(K_{IJ}\) are supported on the common space
\(\operatorname{span}_I\operatorname{ran}A_I\), whose dimension is at most \(9\ell\). They need not be traceless on \(P_1\): the complementary block supplies the compensating trace in a full commutator.

The exact internal identity is

\[
P_1[B_I,B_J]P_1
=[B_{1,I},B_{1,J}]+K_{IJ}.
\tag{12}
\]

Thus peeling replaces arbitrarily large old-buffer curvature by the bounded contribution of the directions removed from the original core. If additional external blocks are present, their curvature contributions remain separate in \(P_1[X_I,X_J]P_1\).

For any core two-form \(F\) and \(0<\delta<1\), (11) also gives the elementary norm comparison

\[
\sum_{I<J}\|F_{IJ}+K_{IJ}\|_{\rm HS}^2
\ge(1-\delta)\sum_{I<J}\|F_{IJ}\|_{\rm HS}^2
-144\delta^{-1}\ell R^4.
\tag{13}
\]

This is a pointwise algebraic bound. It does not drop other external curvature terms or identify \(F\) with an independently quantized core Hamiltonian.

## Norm of the new star field

Define the Hermitian tuple consisting only of the new \(P_1\)-to-\(L\) rectangles,

\[
Z_I=P_1X_IL+LX_IP_1=A_I+A_I^\dagger.
\tag{14}
\]

It satisfies

\[
\operatorname{rank}Z_I\le2\ell,\qquad
\|Z_I\|_{\rm op}\le R,\qquad
\operatorname{Tr}|Z_I|\le2\ell R,\qquad
|Z|^2\le18\ell R^2.
\tag{15}
\]

For the original quartic and Yukawa normalization, these elementary bounds imply

\[
V_N(Z)\le144N\ell R^4,\qquad
\|F_N(Z)\|\le144N\ell R.
\tag{16}
\]

The first follows from
\(\|[Z_I,Z_J]\|_{\rm HS}\le2R\|Z_J\|_{\rm HS}\).
For the second, use
\(\|F_N(Z)\|\le8N\sum_I\operatorname{Tr}|Z_I|\),
as in [cold separated block heat](cold-separated-block-heat.md).
Equation (16) bounds this actual star tuple. Quartic cross terms with other fields are not removed by it.

## Fresh nearest point

If the original \(P_0\) was a joint spectral cluster of a nearest commuting tuple, the new \(P_1\) need not commute with that tuple. Its old nearest-point decomposition therefore does not automatically restrict to the remaining core.

A new actual nearest point can nevertheless be chosen without losing the width scale. Let
\(X_1=P_1XP_1\), \(n_1=\operatorname{rank}P_1>0\), and let \(C_1\) be a Hilbert–Schmidt-nearest commuting tuple to \(X_1\). It may equivalently be chosen with the same component traces as \(X_1\).

In a joint eigenbasis of \(C_1\), the optimal diagonal coefficients equal the diagonal entries of \(X_1\). Therefore, from (7),

\[
\boxed{
\max_I\|C_{1,I}-c_IP_1\|_{\rm op}\le R.
}
\tag{17}
\]

Writing \(Y_1=X_1-C_1\), its diagonal entries vanish in that basis. Consequently

\[
\boxed{
|C_1-cP_1|^2+|Y_1|^2
=|B_1|^2\le9n_1R^2,
\qquad
\max_I\|Y_{1,I}\|_{\rm op}\le2R.
}
\tag{18}
\]

Thus nearest-point geometry can be restarted on the new core at scale \(R\). This does not preserve a small relative Hilbert–Schmidt residual or a pair-logarithm profile of the old commuting witness. Those are additional properties, not consequences of (17)–(18).

## Rank and coordinate count

The loss of protected-core Hermitian color dimension is exactly

\[
n^2-(n-\ell)^2=2n\ell-\ell^2\le18nq.
\tag{19}
\]

In the full ambient rank \(N\), enlarging the buffer from \(q\) to \(q+\ell\) increases its incident color dimension by

\[
2(N-q)\ell-\ell^2\le18Nq.
\tag{20}
\]

Its total incident dimension is at most \(2N(q+\ell)\le20Nq\). Multiplying by nine gives the spatial coordinate count. Thus a buffer of rank \(O(N/\log D)\) stays within the same retained-dimension order after one peel.

The orientation of \(L\) costs no continuous net in a gauge-saturated scalar-cell cover. A unitary inside \(P_0\) aligns \(L\) with a fixed coordinate subspace of rank \(\ell\), commutes with \(c_IP_0\), and conjugates all actual fields in full. The [buffer orientation gauge](buffer-orientation-gauge.md) argument applies exactly. Only the rank \(\ell\) has to be selected, with at most \(n+1\) possibilities.

For a fixed-coordinate cover, the [weak coordinate operator net](weak-coordinate-operator-net.md) instead gives logarithmic cost
\(CN^2+CNq\log(1+D/k)\)
for the newly retained coordinates on a Hilbert–Schmidt ball of radius \(O(\sqrt N D)\). Neither statement assumes that the old buffer amplitudes are small.

## Boundary of the peel

The scalar protection in (1) is essential. For two core coordinates with reference
\(C=\operatorname{diag}(D,-D)\), let the old-buffer column span
\(v=(1,1)/\sqrt2\). Then \(L=\mathbb Cv\), while its orthogonal core line is spanned by
\(w=(1,-1)/\sqrt2\), and

\[
|\langle w,Cv\rangle|=D.
\tag{21}
\]

Thus one global range peel across different scalar cells can create a large new coupling even when the perturbation of those separate cell references is zero. Peeling separately inside \(m\) cells preserves their scalar widths, but the elementary rank bound can then be \(9mq\), rather than \(9q\).

Iteration to exact decoupling from every enlarged buffer is also different from one-step bounded coupling. A bounded tridiagonal core matrix with off-diagonal entries \(R/2\), together with an old-buffer column proportional to the first basis vector, produces successive range directions \(e_1,e_2,\ldots,e_n\). Exact repeated decoupling can therefore consume the entire core. One peel is sufficient for (6); no finite \(O(q)\) invariant-closure claim is made.

Finally, the operation need not preserve an earlier intrinsic far-horizontal condition, and a later gauge transformation mixing \(P_1\) with an external halo can reintroduce couplings to the old buffer through the halo-buffer field. All conclusions above are covariant when their projections are transported together, but that covariance is not a simultaneous fixed-frame gauge-chart theorem. The useful established output is the rank-width exchange (5)–(11), with the fresh nearest-point statement (17)–(18) and exact coordinate accounting.
