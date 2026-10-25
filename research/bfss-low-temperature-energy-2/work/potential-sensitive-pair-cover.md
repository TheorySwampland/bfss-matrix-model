# Potential-sensitive pair cover

## Status

This note proves a potential-only bound on the logarithmic singular-value profile of the residual produced by one spectral pinching. For a pair of Hermitian matrices, the pinched background is commuting, so the result gives a fixed operator-width cover whose main cost is independent of the amplitude radius. The argument does not yet give the corresponding result for nine matrices: the precise obstruction to iteration is recorded below. No heat estimate is asserted.

The proof of the pinching estimate is elementary. The final covering step uses the spectral-profile covering theorem in [Spectral residual operator cover](spectral-residual-operator-cover.md).

## Notation

All matrices act on \(\mathbb C^n\). Write \(\|\cdot\|_2\) for the unnormalized Hilbert–Schmidt norm and \(\|\cdot\|_{\mathrm{op}}\) for the operator norm. For a matrix \(T\) and \(a>0\), define

\[
\nu_a(T)=\#\{\text{singular values of }T\text{ that are at least }a\}.
\]

For a Hermitian tuple \(Y=(Y_i)\), put

\[
J_\tau(Y)
=\sum_i\sum_{s\ge0}(s+1)
\operatorname{rank}\mathbf 1_{[2^s\tau,2^{s+1}\tau)}(|Y_i|).
\]

Each singular value in the \(s\)-th band meets exactly \(s+1\) of the dyadic thresholds. Thus there is the exact identity

\[
J_\tau(Y)
=\sum_i\sum_{s\ge0}\nu_{2^s\tau}(Y_i).
\tag{1}
\]

## Pinching lemma

Let \(A,B_1,\ldots,B_q\) be Hermitian, let \(h>0\), and set

\[
e_j=\frac1n\|[A,B_j]\|_2^2,
\qquad e_*=\sum_{j=1}^q e_j.
\]

For an offset \(t\in[0,h)\), let \(P_{\ell,t}\) be the spectral projection of \(A\) onto

\[
[t+\ell h,t+(\ell+1)h),\qquad \ell\in\mathbb Z,
\]

and define

\[
\mathcal P_t(B)=\sum_\ell P_{\ell,t}BP_{\ell,t},
\qquad E_j(t)=B_j-\mathcal P_t(B_j).
\]

If \(t\) is uniform on \([0,h)\), then for every \(a>0\),

\[
\mathbb E_t\nu_a(E_j(t))
\le\min\left\{n,\;3n\left(\frac{e_j}{h^2a^2}\right)^{1/3}\right\}.
\tag{2}
\]

Consequently, for every \(\tau>0\), there is one offset \(t\), common to all the matrices, for which

\[
\begin{aligned}
J_\tau(E_1(t),\ldots,E_q(t))
&\le12n\sum_{j=1}^q
\log\left[1+\left(\frac{e_j}{h^2\tau^2}\right)^{1/3}\right]\\
&\le12nq\log\left[1+
\left(\frac{e_*}{q h^2\tau^2}\right)^{1/3}\right].
\end{aligned}
\tag{3}
\]

### Proof

Fix \(0<\delta\le h/4\). Let \(P_t\) project onto the eigenspaces of \(A\) whose eigenvalues lie within distance \(\delta\) of a bin boundary \(t+h\mathbb Z\). Put \(Q_t=I-P_t\) and \(r_t=\operatorname{rank}P_t\). Each eigenvalue belongs to this boundary region with probability \(2\delta/h\), counting multiplicity, so

\[
\mathbb E_t r_t=\frac{2n\delta}{h}.
\tag{4}
\]

Suppress the indices \(j,t\) temporarily. The decomposition

\[
E=L+QEQ,
\qquad L=PE+QEP
\]

satisfies \(\operatorname{rank}L\le2r_t\). In an eigenbasis of \(A\), every nonzero entry of \(QEQ\) connects two different bins, and both eigenvalues are at least \(\delta\) from every boundary. Their distance is therefore at least \(2\delta\). Since \([A,B]_{uv}=(\lambda_u-\lambda_v)B_{uv}\),

\[
\|Q_tE_j(t)Q_t\|_2^2
\le\frac{\|[A,B_j]\|_2^2}{4\delta^2}
=\frac{ne_j}{4\delta^2}.
\tag{5}
\]

The singular-value interlacing inequality for a perturbation of rank at most \(2r_t\), followed by the Hilbert–Schmidt bound on a singular-value count, gives

\[
\nu_a(E_j(t))
\le2r_t+\nu_a(Q_tE_j(t)Q_t)
\le2r_t+\frac{ne_j}{4\delta^2a^2}.
\tag{6}
\]

There is no loss in the threshold \(a\) in this rank-perturbation inequality. Taking expectations and putting \(x=\delta/h\) and \(u=e_j/(h^2a^2)\) gives

\[
\mathbb E_t\nu_a(E_j(t))
\le n\left(4x+\frac{u}{4x^2}\right).
\tag{7}
\]

When \(0<u\le1/8\), the choice \(x=u^{1/3}/2\) is admissible and makes the right-hand side equal to \(3nu^{1/3}\). When \(u>1/8\), the trivial bound \(\nu_a\le n\) is sufficient. If \(u=0\), then \([A,B_j]=0\) and \(E_j(t)=0\). This proves (2).

For the profile estimate, put \(\rho=2^{-2/3}\), \(c=-\log\rho\), and \(u_j=(e_j/(h^2\tau^2))^{1/3}\). By the exact identity (1), the capped estimate (2), and Tonelli's theorem,

\[
\begin{aligned}
\mathbb E_t J_\tau(E_j(t))
&\le n\sum_{s\ge0}\min\{1,3u_j\rho^s\}\\
&\le12n\log(1+u_j).
\end{aligned}
\tag{8}
\]

For completeness, the last scalar bound in (8) follows in two regimes. If \(0\le u\le1\), then

\[
\sum_{s\ge0}\min\{1,3u\rho^s\}
\le\frac{3u}{1-\rho}
\le12(\log2)u
\le12\log(1+u).
\]

If \(u\ge1\), set \(S=\lfloor\log(3u)/c\rfloor+1\). Bound the first \(S\) terms by one and sum the remaining geometric tail to obtain

\[
\begin{aligned}
\sum_{s\ge0}\min\{1,3u\rho^s\}
&\le1+\frac{\log(3u)}c+\frac1{1-\rho}\\
&\le7+3\log u
\le12\log(1+u).
\end{aligned}
\]

Here \(c^{-1}<3\), \(1+(\log3)/c+(1-\rho)^{-1}<7\), and the final inequality follows by its value at \(u=1\) and differentiation.

Summing (8) over \(j\) and selecting an offset no worse than the average gives the first line of (3). Concavity of the logarithm followed by \(q^{-1}\sum_j e_j^{1/3}\le(e_*/q)^{1/3}\) gives its second line. All the quantities are finite for fixed finite matrices. Apart from finitely many offsets, the pinching is constant on intervals, so the selection presents no measurability or attainment issue.

## Pair theorem

Let \(\mathcal S_{n,D,e}\) be any collection of Hermitian pairs \(X=(A,B)\) satisfying

\[
\|A\|_2^2+\|B\|_2^2\le nD^2,
\qquad \frac1n\|[A,B]\|_2^2\le e.
\tag{9}
\]

For every \(K>0\), this collection has a cover by simultaneous-unitary orbits of maximum-operator-norm \(K\)-balls, with centers chosen from the collection, such that

\[
\boxed{
\log M
\le216n^2\log\left[1+2^{14/3}\left(\frac e{K^4}\right)^{1/3}\right]
+9n\log\left[40\left(1+\frac DK\right)\right].
}
\tag{10}
\]

The numerical constants use the companion spectral-profile theorem with a pair padded by zero matrices to a nine-tuple. They are not optimized.

### Proof

Put

\[
\tau=K/8,\qquad h=K/16=\tau/2.
\]

Apply the pinching lemma with \(q=1\). Let \(\widetilde A\) replace each eigenvalue of \(A\) by the midpoint of its bin. To preserve the trace, define

\[
A'=\widetilde A+
\frac{\operatorname{Tr}(A-\widetilde A)}n I,
\qquad B'=\mathcal P_t(B).
\tag{11}
\]

The shift in (11) is a scalar, so \(A'\) is still scalar on every bin. Therefore \([A',B']=0\). Moreover,

\[
\|A-A'\|_{\mathrm{op}}\le h<\tau.
\tag{12}
\]

Set \(C=(A',B')\) and \(Y=X-C\). The first component of \(Y\) contributes nothing to \(J_\tau\). By (1) and (3), the selected offset satisfies

\[
J_\tau(Y)
\le12n\log\left[1+\left(\frac e{h^2\tau^2}\right)^{1/3}\right]
=12n\log\left[1+2^{14/3}\left(\frac e{K^4}\right)^{1/3}\right].
\tag{13}
\]

Pinching is an orthogonal projection in the Hilbert–Schmidt inner product. Together with (12), this gives

\[
|C|\le\sqrt n(D+h).
\tag{14}
\]

The spectral-profile covering theorem, applied with the bound in (13), gives

\[
\log M
\le18n\cdot12n\log\left[1+2^{14/3}\left(\frac e{K^4}\right)^{1/3}\right]
+9n\log\left[5\left(1+\frac{8(D+h)}K\right)\right].
\tag{15}
\]

Since \(h=K/16\), the logarithm in (15) is at most \(\log[40(1+D/K)]\). This proves (10).

The center-selection clause is useful here: after constructing external covering cells for the decompositions \(X=C+Y\), retain only occupied cells and choose an actual pair from \(\mathcal S_{n,D,e}\) in each. Retain the original pair as a tag when jointly diagonalizing \(C\), and use that tagged pair as the orbit center; its orbit is unchanged, and the center belongs literally to the collection even if the collection is not gauge invariant. The companion theorem has sufficient radius margin for this replacement. Consequently the centers preserve any additional constraints imposed in the definition of the collection, including tracelessness and the potential bound. No condition requiring \(Y\) to be normal to the commuting variety is used.

In the BFSS normalization for a tuple with only two nonzero matrices,

\[
v=\frac1{2n}\|[A,B]\|_2^2,
\]

one has \(e=2v\). Thus the main term of (10) is \(216n^2\log[1+32(v/K^4)^{1/3}]\), with no factor involving \(D\).

## Remaining tuple issue

For \(A,B_1,\ldots,B_q\), the same construction produces a scalar-on-bin matrix \(A'\) and pinched matrices \(B_j'=\mathcal P_t(B_j)\) satisfying

\[
[A',B_j']=0.
\]

It also gives the summed residual-profile bound (3), with \(e_*\le2v\) when these are selected commutators from a larger tuple. This is a useful one-step statement, but the matrices \(B_j'\) need not commute among themselves.

More precisely, write \(B_j=B_j'+E_j\). Taking diagonal blocks eliminates the cross terms between a block-diagonal matrix and an off-block matrix, and gives the exact identity

\[
[B_j',B_\ell']
=\mathcal P_t([B_j,B_\ell])
-\mathcal P_t([E_j,E_\ell]).
\tag{16}
\]

The profile bound in (3) does not bound the Hilbert–Schmidt size of the cross-product term in (16). Large singular values can have small logarithmic profile and still make \(\|[E_j,E_\ell]\|_2\) large. Therefore (2) cannot presently be iterated with the original potential threshold. A full nine-matrix bridge would need to control this new curvature using the residual profile, or otherwise retain it without paying an amplitude-dependent covering cost.
