# Nearest compression bound

A joint-spectral pinching of a globally nearest commuting tuple preserves that same nearest tuple. At fixed matrix size, its compressed commutator energy is bounded by the original energy with an explicit dimension-dependent constant:

\[
\sum_{p,I<J}\|[P_pX_IP_p,P_pX_JP_p]\|_{\rm HS}^2
\le(1+dN^4)^2
\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2.
\tag{1}
\]

Here \(X\) is a \(d\)-tuple of Hermitian \(N\times N\) matrices, \(C\) is any globally nearest commuting tuple in the Hilbert–Schmidt metric, and \((P_p)\) is any orthogonal partition commuting with every \(C_I\). The intended BFSS case has \(d=9\). The constant in (1) grows with rank and does not provide the rank-uniform comparison needed for the thermal argument.

The [entry](../ENTRY.md) was read in full. The arbitrary-chart cancellation in [protected core curvature obstruction](protected-core-curvature-obstruction.md) does not meet the nearest-point hypothesis. The present deduction applies to the original nearest-point class. The separate [nearest compression noncontraction](nearest-compression-noncontraction.md) gives a globally certified example excluding constant one.

## Pinching preserves the nearest tuple

For a Hermitian tuple \(X\), set

\[
\Phi(X)=\sup_{D\ {\rm commuting}}
\left(\langle X,D\rangle-\frac12|D|^2\right),
\qquad
\mathcal E(X)=\inf_{D\ {\rm commuting}}|X-D|^2
=|X|^2-2\Phi(X).
\tag{2}
\]

The norms and inner products sum over the \(d\) components. Scalars can either be retained or removed from every component; this changes none of the commutator statements.

Let \(\mathcal P\) be the block pinching

\[
Y=\mathcal P X=\sum_pP_pXP_p,
\qquad Z=X-Y.
\tag{3}
\]

It is a convex average of simultaneous unitary conjugations by block phases. Convexity and gauge invariance give \(\Phi(Y)\le\Phi(X)\). Since \(\mathcal P C=C\) and pinching is orthogonal for the Hilbert–Schmidt inner product,

\[
\langle Y,C\rangle-\frac12|C|^2
=\langle X,C\rangle-\frac12|C|^2
=\Phi(X).
\]

Consequently

\[
\boxed{
\Phi(Y)=\Phi(X),\qquad
C\text{ is globally nearest to }Y,\qquad
\mathcal E(Y)=\mathcal E(X)-|Z|^2.
}
\tag{4}
\]

This proves more than a first-order stationarity condition. In particular, every compressed block \(P_pCP_p\) is globally nearest to \(P_pXP_p\): improving one block by a commuting tuple would improve their direct sum.

For two blocks, write \(U=P_1-P_2\). Then \(UXU^*=Y-Z\), and both endpoints \(Y\pm Z\) have nearest tuple \(C\). Convexity and the same lower affine support prove

\[
\Phi(Y+tZ)=\Phi(X),\qquad
C\text{ is globally nearest to }Y+tZ,
\qquad -1\le t\le1.
\tag{5}
\]

If \(P\) is a single repeated joint-eigenvalue eigenspace of \(C\), then

\[
\boxed{PX_IP=c_IP\quad\text{for every }I.}
\tag{6}
\]

To see this, \(P C_I P=c_IP\), while (4) says that this scalar tuple is nearest to the compressed tuple. Subtracting its scalar trace, a nonzero compressed component could itself be retained as a one-component commuting tuple and would strictly decrease the distance. Thus every trace-free compressed component vanishes. Nontrivial compressed curvature can only involve several distinct joint eigenvalues of \(C\).

## A homogeneous fixed-rank distance estimate

Define the commutator norm

\[
\mathcal K(X)=
\left(\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2\right)^{1/2}.
\tag{7}
\]

For every Hermitian \(d\)-tuple and every \(N\ge1\),

\[
\boxed{\mathcal E(X)\le dN^4\mathcal K(X).}
\tag{8}
\]

The proof is an induction on \(N\). It is included because the estimate is homogeneous and has no operator-norm cutoff or spectral-gap hypothesis.

At rank one the distance vanishes. For the induction step, remove the scalar trace of each component and scale so that \(|X|^2=1\); both sides of (8) scale quadratically. The zero tuple needs no argument. Choose a component \(A=X_{I_0}\) with \(\|A\|_{\rm HS}^2\ge1/d\). If its spectral diameter is \(D\), the elementary variance bound gives

\[
\frac{\|A\|_{\rm HS}^2}{N}\le\frac{D^2}{4},
\qquad D\ge\frac2{\sqrt{dN}}.
\tag{9}
\]

One adjacent spectral gap therefore has size

\[
g\ge\frac2{\sqrt{dN}(N-1)}.
\tag{10}
\]

Split the color space across this gap into nonempty ranks \(n_1+n_2=N\). Use \(Y,Z\) for this two-block pinching, without claiming that it preserves any preassigned nearest tuple. In the eigenbasis of \(A\),

\[
\begin{aligned}
|Z|^2
&\le g^{-2}\sum_I\|[A,X_I]\|_{\rm HS}^2\\
&\le L_N\mathcal K(X)^2,
\qquad L_N=\frac{dN(N-1)^2}{4}.
\end{aligned}
\tag{11}
\]

For Hermitian \(B,D\), diagonalizing \(B\) proves
\(\|[B,D]\|_{\rm HS}^2\le2\|B\|_{\rm HS}^2\|D\|_{\rm HS}^2\).
Summing over pairs gives

\[
\mathcal K(Z)\le |Z|^2.
\tag{12}
\]

Because the pinching removes every mixed \(Y,Z\) commutator,

\[
\mathcal P[X_I,X_J]
=[Y_I,Y_J]+\mathcal P[Z_I,Z_J],
\]

and hence

\[
\mathcal K(Y)\le\mathcal K(X)+|Z|^2.
\tag{13}
\]

Put \(k=\mathcal K(X)\). If \(k\ge1/(NL_N)\), the zero commuting tuple gives

\[
\mathcal E(X)\le1\le NL_Nk\le dN^4k.
\tag{14}
\]

Otherwise (11) gives \(|Z|^2\le k/N\), and (13) gives \(\mathcal K(Y)\le(1+N^{-1})k\). Apply the rank induction separately to the two compressed tuples. Their commutator norms \(k_1,k_2\) obey \(k_1^2+k_2^2=\mathcal K(Y)^2\). Direct-summing their commuting approximations yields

\[
\begin{aligned}
\mathcal E(X)
&\le |Z|^2+d n_1^4k_1+d n_2^4k_2\\
&\le\left[\frac1N+
d\left(1+\frac1N\right)
\sqrt{n_1^8+n_2^8}\right]k.
\end{aligned}
\tag{15}
\]

The elementary bounds

\[
\sqrt{n_1^8+n_2^8}
\le n_1^4+n_2^4
\le(N-1)^4+1
\le N(N-1)^3
\]

show that the bracket in (15) is at most
\(N^{-1}+d(N+1)(N-1)^3\le dN^4\).
This completes the induction. No claim of optimality for the power or constant is made.

## Compression consequence

Return to a pinching preserving a globally nearest tuple \(C\). Orthogonality gives

\[
|Z|^2=|(1-\mathcal P)(X-C)|^2
\le |X-C|^2=\mathcal E(X).
\tag{16}
\]

Equations (12)–(13) hold for an arbitrary number of blocks as well. Combining them with (8) and (16) proves

\[
\boxed{
\mathcal K(\mathcal P X)
\le\mathcal K(X)+|Z|^2
\le(1+dN^4)\mathcal K(X).
}
\tag{17}
\]

The squared left side is exactly the sum of the intrinsic compressed-block commutator energies, proving (1). This includes rank-deficient or repeated joint spectra and every globally nearest choice when that choice is nonunique.

The estimate also proves that exact cancellation of all ambient commutators cannot leave a noncommuting compressed block in the actual-nearest class. This last fact follows directly from \(X=C\) when \(X\) itself commutes, but (17) extends it quantitatively to a fixed-rank neighborhood.

## Uniform obstruction

The constant \((1+9N^4)^2\) is unsuitable for an \(N^2\)-normalized thermal estimate. The later [random spectral compression](random-spectral-compression.md) construction now proves that no rank-independent constant can replace it in general. For the spin family, every globally nearest commuting approximation has a spectral block of codimension \(q\asymp N/\log N\) whose compression ratio is at least \(cN^{2/3}/(\log N)^2\). The estimate (1) remains valid. The counterexample does not impose spatial concentration or a gap between the retained block and its complement.

The pinching identity (4) and the normal-force inequality \(D_CV=2V_2+V_3\ge0\) impose distinct constraints. The proof above uses the former and a general fixed-rank distance estimate; it does not control the cubic cancellation sharply enough to remove its rank dependence.
