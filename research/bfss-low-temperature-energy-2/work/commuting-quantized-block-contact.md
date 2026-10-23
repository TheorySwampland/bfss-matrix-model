# Commuting quantized block contact

At every commuting input, the centered-lattice Moreau field preserves sufficiently large clusters of close joint eigenvalues in a precise local sense. Arbitrary sufficiently small traceless matrix perturbations inside those clusters leave the field exactly unchanged, including at label ties. Consequently its internal block contact has a counting bound of order \(N+N^2R/h\), where \(R\) is the cluster diameter and \(h\) is the source lattice spacing.

The [entry](../ENTRY.md) was reread in full. The field and centered-lattice chord estimate are those of [quantized commuting probe](quantized-commuting-probe.md). This result concerns the exact field at a commuting input. The neighborhood supplied below depends on the inactive-label score gap; it is not a uniform Gaussian risk bound.

## Field

Write the source lattice as \(S=\Lambda_h\), with

\[
h=\frac{L}{1+\lambda},\qquad
\Phi(Z)=\sup_{D\in\Lambda_h}
\left\{\langle Z,D\rangle-\frac12|D|^2\right\},
\qquad
B(X)=(1+\lambda)\nabla\Phi_\lambda(X).
\tag{1}
\]

The target of \(B\) is \(\Lambda_L\). Its proximal point and subgradient satisfy

\[
X=Z+\lambda q,\qquad q\in\partial\Phi(Z),\qquad
B(X)=(1+\lambda)q,
\qquad
0\le DB\le L_\lambda I,
\quad L_\lambda=\frac{1+\lambda}{\lambda},
\tag{2}
\]

where the derivative bound is understood wherever the ordinary derivative exists. An active source tuple is a nearest point \(D\in\Lambda_h\) to \(Z\).

## Scalar label inequality

First consider one traceless Hermitian matrix \(Z_I\) and the corresponding centered scalar spectral lattice. Every nearest lattice matrix \(D_I\) commutes with \(Z_I\), by stationarity under unitary conjugation. In a common eigenbasis write

\[
d_{aI}=h(k_{aI}-\overline k_I),\qquad
r_{aI}=d_{aI}-z_{aI}.
\tag{3}
\]

Changing one integer label by \(+1\) or \(-1\), with the compulsory common trace subtraction, gives

\[
|r_{aI}|\le\frac h2\left(1-\frac1N\right).
\tag{4}
\]

Indeed the centered singleton move has squared norm \(h^2(1-1/N)\), and its scalar product with the traceless residual is \(\pm h r_{aI}\).

If \(d_{aI}-d_{bI}=mh>0\), then (4) gives

\[
z_{aI}-z_{bI}
\ge h\left(m-1+\frac1N\right)
\ge\frac{d_{aI}-d_{bI}}N>0.
\tag{5}
\]

Thus the label is monotone in the input eigenvalue, and equal input eigenvalues have equal labels. In particular every nearest \(D_I\) is a scalar function of \(Z_I\), including at ties between different nearest spectra. This proves degeneracy preservation without assuming uniqueness of the nearest spectrum.

## Commuting reduction

Suppose the nine matrices \(Z_I\) commute. The joint lattice envelope equals the sum of its nine one-matrix envelopes. The upper bound follows by dropping the common-eigenbasis constraint; equality follows by choosing all nine scalar maximizers in one common eigenbasis of \(Z\).

Every active tuple therefore maximizes each coordinate separately. By the scalar conclusion, each \(D_I\) is a scalar function of \(Z_I\). All active tuples are diagonal in one fixed common basis, scalar on every joint eigenspace, and form a finite set. Finiteness follows from boundedness of nearest points and discreteness of centered integer labels after fixing the common integer translation.

Now let the original input \(X\) commute. Uniqueness and equivariance of the proximal minimizer imply that \(Z\) is fixed by the stabilizer of \(X\). Hence \(Z\), \(q=(X-Z)/\lambda\), and \(X\) are jointly diagonal, with \(Z\) and \(q\) scalar on every joint eigenspace of \(X\). Since \(q\) is a convex combination of active tuples, scalar label monotonicity implies

\[
(z_{aI}-z_{bI})(q_{aI}-q_{bI})\ge0,
\qquad
|z_{aI}-z_{bI}|\le|x_{aI}-x_{bI}|.
\tag{6}
\]

The second inequality follows from \(x_{aI}-x_{bI}=z_{aI}-z_{bI}+\lambda(q_{aI}-q_{bI})\). Thus a coordinate-diameter bound at \(X\) transfers to its proximal point without loss.

## Cluster count

Fix one coordinate and a cluster \(P\) of \(n\) eigenvalue indices whose \(z_{aI}\) have diameter at most \(R\). Suppose an active label assignment is not constant on that cluster. Split its indices at any integer label threshold into a nonempty high set \(A\) and low set \(B\), of sizes \(p\) and \(q\), with \(p+q=n\). The means satisfy

\[
\operatorname{av}_A d_I-\operatorname{av}_B d_I\ge h,
\qquad
\operatorname{av}_A r_I-\operatorname{av}_B r_I\ge h-R.
\tag{7}
\]

Lowering all labels in \(A\) by one and raising all labels in \(B\) by one are two separate admissible competitors. Their optimality inequalities give

\[
\operatorname{av}_A r_I\le\frac h2\left(1-\frac pN\right),
\qquad
\operatorname{av}_B r_I\ge-\frac h2\left(1-\frac qN\right).
\tag{8}
\]

Subtracting and combining with (7) proves

\[
\boxed{\text{An active label split inside }P\text{ implies }
n\le\frac{2NR}{h}.}
\tag{9}
\]

No assumption that the two labels are adjacent is needed. Applying (9) separately to all nine coordinates gives: if a joint cluster has coordinate diameter at most \(R\) and \(n>2NR/h\), every active source tuple is scalar on that cluster. By (6), the cluster may be defined using the original commuting input \(X\).

## Exact internal flatness

Let \(P_1,\ldots,P_g\) be any collection of disjoint common spectral clusters on which every active tuple at \(Z\) is scalar. Define the real subspace

\[
V=\left\{n:
n_I=\sum_{p=1}^gP_pn_IP_p,\quad
\operatorname{Tr}(P_pn_IP_p)=0
\text{ for every }p,I\right\}.
\tag{10}
\]

The matrices inside a block need not commute with each other. Every active \(D\) commutes with every component of \(n\in V\), and \(\langle D,n\rangle=0\).

To control changes of orientation, first note that (5) makes \(Z_I-D_I/N\) spectrally ordered with \(D_I\). The rearrangement inequality therefore gives, for every unitary \(U\),

\[
\begin{aligned}
F_Z(D)-F_Z(UDU^*)
&=\sum_I\operatorname{Tr}\bigl[Z_I(D_I-UD_IU^*)\bigr]\\
&\ge\frac1N\sum_I\operatorname{Tr}\bigl[D_I(D_I-UD_IU^*)\bigr]\\
&=\frac1{2N}|D-UDU^*|^2,
\qquad
F_Z(E)=\langle Z,E\rangle-\frac12|E|^2.
\end{aligned}
\tag{11}
\]

Thus each active orbit has a unique maximizing matrix tuple \(D\), even when other lattice orbits tie with it.

The centered-lattice chord estimate, applied at source spacing \(h\), states that for a perturbation block diagonal with respect to \(D\),

\[
|\langle n,E-D\rangle|
\le\frac{2\eta}{h}|E-D|^2,
\qquad
\eta=\max_I\|n_I\|_{\mathrm{op}},
\quad E\in\Lambda_h.
\tag{12}
\]

Its hypotheses hold for every active \(D\) and \(n\in V\). Equations (11)–(12) preserve the unique maximizer on each active orbit whenever \(\eta<h/(4N)\). Its score is unchanged because \(\langle n,D\rangle=0\).

Only finitely many lattice orbits can compete in a bounded neighborhood of \(Z\): the negative quadratic term bounds the norm of a potential maximizer, and bounded centered integer spectra give finitely many orbits. Every inactive orbit has a strictly smaller maximizing score at \(Z\). By continuity and finiteness, sufficiently small \(n\in V\) keep all of them inactive. Consequently there is a neighborhood of zero in \(V\) on which

\[
\partial\Phi(Z+n)=\partial\Phi(Z).
\tag{13}
\]

For the same \(q\in\partial\Phi(Z)\), the proximal equation at \(X+n\) is now \(X+n=(Z+n)+\lambda q\). Uniqueness of the proximal point proves the exact conclusion

\[
\boxed{B(X+n)=B(X)\quad\text{for every sufficiently small }n\in V.}
\tag{14}
\]

This includes all active-label ties. The quantitative radius \(h/(4N)\) controls active-orbit rotations; the additional radius excluding inactive labels can depend on \(X\).

## Block contact

Partition the joint eigenvalue indices of a commuting \(X\) into \(k\) clusters of coordinate diameter at most \(R\), with ranks \(n_p\). Let \(P_{\mathrm{block}}\) be the orthogonal projection onto the traceless tuple space of matrices block diagonal for this partition. Call a block protected when \(n_p>2NR/h\). Equations (9) and (14) annihilate every traceless internal direction in a protected block.

Where the ordinary Hessian \(H=DB(X)\) exists, \(0\le H\le L_\lambda I\) and

\[
\begin{aligned}
\operatorname{Tr}(P_{\mathrm{block}}H)
&\le9L_\lambda\left[k-1+
\sum_{p:\,n_p\le2NR/h}(n_p^2-1)\right]\\
&\le9L_\lambda N+18L_\lambda N^2\frac Rh.
\end{aligned}
\tag{15}
\]

The first term counts block-scalar label directions. For the second line use \(k\le N\), \(n_p^2\le(2NR/h)n_p\) on the unprotected blocks, and \(\sum_pn_p=N\). In normalized form,

\[
\boxed{
\frac{\operatorname{Tr}(P_{\mathrm{block}}DB(X))}{N^2}
\le9L_\lambda\frac1N+18L_\lambda\frac Rh.}
\tag{16}
\]

For the exact joint-degeneracy partition one may take \(R=0\). Every internal block direction is then frozen, and only the \(9(k-1)\le9(N-1)\) block-scalar directions remain.

The Moreau field need not have an ordinary Hessian at a Cartan transition endpoint. At such a point the exact local identity (14), and hence its zero internal directional derivative, remains valid; no undefined ambient Hessian is assigned a value. Equations (15)–(16) do not bound cross-block normal response, a generalized Hessian obtained from nearby noncommuting configurations, or a Gaussian average over such configurations. Those require a uniform perturbation or risk estimate beyond the point-dependent inactive-label margin used in (13).
