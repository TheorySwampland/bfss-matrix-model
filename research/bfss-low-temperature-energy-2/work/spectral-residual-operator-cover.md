# Spectral residual operator cover

A large residual eigenvalue can be covered at a cost proportional to its logarithmic amplitude, rather than its squared amplitude. For a nine-matrix residual, the relevant quantity is a dyadic spectral rank profile. Combining its cover with a diagonal commuting-center cover gives a gauge-orbit cover whose reference pairs can be selected from the original geometric set.

In particular, a normalized Hilbert–Schmidt residual bound \(|Y|^2\le nr^2\) gives a residual entropy bound \(Cn^2\log(1+r/K)\) at fixed operator width \(K\). Together with the existing dual Sudakov estimate, the residual cost is bounded by

\[
C+Cn^2\min\left\{\frac{r^2}{K^2},\log(1+r/K)\right\}.
\tag{1}
\]

The logarithmic spectral profile can be substantially smaller than either bound obtained from the Hilbert–Schmidt radius alone. No estimate controlling that profile by the full nine-matrix commutator potential is asserted here, and no heat estimate is deduced.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The proof below is elementary. The Hilbert–Schmidt comparison and commuting-center count use the constructions in [Hilbert–Schmidt to operator cover](hs-to-operator-cover.md).

## Setting

Let \(Y=(Y_1,\ldots,Y_9)\) be a tuple of Hermitian \(n\times n\) matrices, with

\[
|Y|^2=\sum_{I=1}^9\|Y_I\|_{\mathrm{HS}}^2,
\qquad
\|Y\|_{\max}=\max_I\|Y_I\|_{\mathrm{op}}.
\tag{2}
\]

Fix a target width \(K>0\), and put

\[
\tau=K/8.
\tag{3}
\]

For \(s=0,1,\ldots\), define

\[
q_{I,s}(Y)=\operatorname{rank}
\mathbf 1_{[2^s\tau,\,2^{s+1}\tau)}(|Y_I|),
\qquad
J_\tau(Y)=\sum_{I=1}^9\sum_{s\ge0}(s+1)q_{I,s}(Y).
\tag{4}
\]

Every finite matrix tuple has only finitely many nonzero bands. The quantity \(J_\tau\) is integer valued and invariant under simultaneous unitary conjugation. Eigenvalues of magnitude below \(\tau\) do not contribute.

If \(\nu_a(T)\) counts singular values of magnitude at least \(a\), then the exact alternative formula is

\[
J_\tau(Y)=\sum_{I=1}^9\sum_{s\ge0}\nu_{2^s\tau}(Y_I).
\tag{4a}
\]

An eigenvalue in band \(s\) crosses exactly \(s+1\) of these thresholds. There is no additional factor \(s+1\) on the tail counts in (4a), including at dyadic boundary values.

Let \(\mathscr B\) be any set of pairs \((C,Y)\), where \(C\) is diagonal and commuting, and

\[
|C|\le\sqrt n D,
\qquad J_\tau(Y)\le L.
\tag{5}
\]

The tuples \(C\), \(Y\), or \(C+Y\) may additionally be required to be traceless. Any further exact restrictions may be included in \(\mathscr B\), such as a prescribed sphere, a genuine nearest commuting center, or membership of \(Y\) in the exact normal fiber at its own \(C\). The proof does not transport a residual between different fibers.

## Low-rank net

For \(0\le q\le n\), let \(\mathcal H_{n,q}(A)\) be the Hermitian matrices of rank at most \(q\) and operator norm at most \(A\). For \(A,\eta>0\), this set has an operator-norm \(\eta\)-net with

\[
\mathcal N\bigl(\mathcal H_{n,q}(A),\eta\bigr)
\le (1+8A/\eta)^{(2n+1)q}.
\tag{6}
\]

For \(q=0\), use the single point zero. Otherwise write

\[
H=Q\Lambda Q^*,\qquad Q^*Q=I_q,
\qquad \Lambda=\operatorname{diag}(\lambda_1,\ldots,\lambda_q),
\qquad |\lambda_a|\le A,
\tag{7}
\]

padding with zero eigenvalues when necessary. View the complex rectangular matrices as a real normed space of dimension \(2nq\), equipped with operator norm. A maximal \(\delta\)-separated subset of the Stiefel set consists of points in its ambient unit ball. The ambient balls of radius \(\delta/2\) around these points have disjoint interiors and lie in the ball of radius \(1+\delta/2\). Comparing volumes proves that the Stiefel set has a \(\delta\)-net, with centers on that set, of size at most

\[
(1+2/\delta)^{2nq}.
\tag{8}
\]

There is no comparison with Frobenius norm in (8), and hence no factor depending on \(\sqrt n\) or \(\sqrt q\). Similarly, the diagonal cube \([-A,A]^q\) has an \(\ell_\infty\) net of radius \(\eta/2\), with centers in the cube, of size at most \((1+4A/\eta)^q\).

Take \(\delta=\eta/(4A)\). If \(Q',\Lambda'\) are the selected approximants, then

\[
\|Q\Lambda Q^*-Q'\Lambda'Q'^*\|_{\mathrm{op}}
\le2A\|Q-Q'\|_{\mathrm{op}}+\|\Lambda-\Lambda'\|_{\mathrm{op}}
\le\eta.
\tag{9}
\]

Multiplying the two net counts proves (6). The construction remains valid when \(\eta>A\); alternatively, that case can be covered by zero.

## Fixed profile

For a tuple with specified ranks \(q_{I,s}\), write its spectral decomposition as

\[
Y_I=Y_I^{<\tau}+\sum_{s\ge0}H_{I,s},
\qquad
\|Y_I^{<\tau}\|_{\mathrm{op}}\le\tau,
\qquad
H_{I,s}\in\mathcal H_{n,q_{I,s}}(A_s),
\qquad A_s=2^{s+1}\tau.
\tag{10}
\]

Choose the band-net error

\[
\eta_s=\frac{\tau}{4(s+1)^2}.
\tag{11}
\]

Approximating each \(H_{I,s}\) using (6), and replacing \(Y_I^{<\tau}\) by zero, gives a tuple error at most

\[
\tau+\sum_{s\ge0}\eta_s
=\tau\left(1+\frac{\pi^2}{24}\right)
<\frac32\tau.
\tag{12}
\]

The spectral subspaces of different bands need not remain orthogonal in the net centers: the triangle inequality in (12) is sufficient. The net centers are auxiliary Hermitian tuples and need not be traceless or satisfy the original geometric conditions.

Since

\[
1+8A_s/\eta_s=1+2^{s+6}(s+1)^2,
\qquad
\log\bigl(1+2^{s+6}(s+1)^2\bigr)\le5(s+1),
\tag{13}
\]

the logarithmic cardinality for this profile is at most

\[
\sum_{I,s}5(2n+1)(s+1)q_{I,s}
\le15n\sum_{I,s}(s+1)q_{I,s}.
\tag{14}
\]

Thus a fixed profile costs linearly in its amplitude-weighted rank, with no rank logarithm.

## Profile count

A uniform bound \(J_\tau(Y)\le L\) already makes the collection of admissible profiles finite, without an additional amplitude assumption. If a band at level \(s\) is nonempty, then \(s+1\le L\).

For completeness, the number of nonnegative integer arrays \((q_{I,s})\) satisfying \(\sum_{I,s}(s+1)q_{I,s}\le L\) is at most

\[
10^{\lfloor L\rfloor}.
\tag{15}
\]

To see this, represent a profile of total weight \(j\) as a canonically ordered list of positive integer parts, each carrying one of nine colors. This injects profiles into ordered colored compositions. For \(j\ge1\), the number of all ordered nine-colored compositions is

\[
\sum_{\ell=1}^{j}\binom{j-1}{\ell-1}9^\ell
=9\,10^{j-1}.
\tag{16}
\]

Adding the empty profile and summing through \(\lfloor L\rfloor\) gives (15). The restrictions \(\sum_s q_{I,s}\le n\) only reduce this count.

Combining (12), (14), and (15), the entire residual family \(J_\tau(Y)\le L\) has an auxiliary cover of radius less than \(3\tau/2\), and in particular of radius \(2\tau\), with

\[
\boxed{
\log M_Y\le18nL.
}
\tag{17}
\]

If instead the starting information is \(|Y|\le\sqrt n r\), then all profiles are zero when \(\sqrt n r<\tau\). Otherwise no band above \(\lfloor\log_2(\sqrt n r/\tau)\rfloor\) can occur. This gives a direct amplitude cap, including the zero residual when \(r=0\). Counting these bands independently is unnecessary: (15) avoids introducing an extra logarithm of this cap or of the matrix rank.

## Actual reference and gauge orbit

The diagonal commuting tuples in (5) have a \(\tau\)-net of size

\[
M_C\le[5(1+D/\tau)]^{9n}.
\tag{18}
\]

This is the lattice-rounding count in [Hilbert–Schmidt to operator cover](hs-to-operator-cover.md). When zero trace is required, include its correction restoring zero spatial mean; otherwise omit that correction, which only improves the approximation error. It counts labeled diagonal tuples and requires no unitary net.

Take product cells consisting of a center-net ball of radius \(\tau\) and a residual-net ball of radius \(2\tau\). From every cell meeting \(\mathscr B\), select one actual pair \((C_j^*,Y_j^*)\in\mathscr B\). For any pair in the same cell,

\[
\|C-C_j^*\|_{\max}\le2\tau,
\qquad
\|Y-Y_j^*\|_{\max}\le4\tau.
\tag{19}
\]

Therefore the total tuples \(X_j^*=C_j^*+Y_j^*\) cover \(C+Y\) within \(6\tau<K\). Every reference retains all exact defining conditions of \(\mathscr B\).

For the simultaneous unitary saturation of this set, define

\[
d_j(X)=\inf_{U\in SU(n)}
\max_I\|X_I-U(X_j^*)_IU^*\|_{\mathrm{op}}.
\tag{20}
\]

A scalar phase changes a diagonalizing unitary to an element of \(SU(n)\) without changing its conjugation action. Hence these orbit neighborhoods form a width-\(K\) cover, with

\[
\boxed{
\log M\le18nL+9n\log[5(1+8D/K)].
}
\tag{21}
\]

The references can have large operator norm and can be noncommuting. Equation (21) is a geometric covering statement only.

## Logarithmic spectral mass

Define the truncated logarithmic mass

\[
F_\tau(Y)=\sum_{I=1}^9
\operatorname{Tr}\left[
\mathbf 1_{[\tau,\infty)}(|Y_I|)
\log(1+|Y_I|/\tau)
\right].
\tag{22}
\]

For an eigenvalue in the \(s\)-th band, elementary scalar bounds give

\[
\log(1+|\lambda|/\tau)\le2\log2\,(s+1),
\qquad
s+1\le\frac{2}{\log2}\log(1+|\lambda|/\tau).
\tag{23}
\]

Consequently

\[
\frac{F_\tau(Y)}{2\log2}
\le J_\tau(Y)
\le\frac{2F_\tau(Y)}{\log2}.
\tag{24}
\]

Thus (21) is equivalently a cover controlled by a truncated trace logarithm. A rank-\(q\) residual with amplitude \(A\gg K\) costs \(Cnq\log(1+A/K)\), rather than the Hilbert–Schmidt estimate \(CnqA^2/K^2\).

If \(|Y|^2\le nr^2\), apply concavity of \(\log(1+t)\) to the \(9n\) absolute eigenvalues and then Cauchy–Schwarz:

\[
\begin{aligned}
F_\tau(Y)
&\le\sum_{I=1}^9\operatorname{Tr}\log(1+|Y_I|/\tau)\\
&\le9n\log\left(1+\frac{\sum_I\operatorname{Tr}|Y_I|}{9n\tau}\right)\\
&\le9n\log\left(1+\frac{r}{3\tau}\right).
\end{aligned}
\tag{25}
\]

Equations (21), (24), and (25) therefore imply

\[
\boxed{
\log M\le
\frac{324}{\log2}\,n^2\log(1+8r/(3K))
+9n\log[5(1+8D/K)].
}
\tag{26}
\]

In particular, the residual term is \(Cn^2\log(1+r/K)\), with an absolute constant. Choosing the better of this construction and the existing dual Sudakov construction gives

\[
\boxed{
\log M\le C+
Cn^2\min\left\{(r/K)^2,\log(1+r/K)\right\}
+Cn\bigl[1+\log(1+D/K)\bigr].
}
\tag{27}
\]

Either construction selects its final references from the actual pair set, so taking the better bound preserves the same geometric conditions. The Gaussian proof of the cited dual Sudakov estimate also applies to general Hermitian residuals: its rank-one quadratic-form variance bound is unchanged when the traceless restriction is omitted.

## Remaining potential bridge

For the BFSS normalization

\[
v(X)=\frac1{2n}\sum_{I<J}\|[X_I,X_J]\|_{\mathrm{HS}}^2,
\tag{28}
\]

the new geometric quantity to control is \(J_{K/8}(Y)\), or equivalently \(F_{K/8}(Y)\), in a decomposition \(X=C+Y\) with commuting \(C\). A bound of the form \(J_{K/8}(Y)\le Cn\) on a potential class would immediately make its residual cover cost \(Cn^2\), even if its Hilbert–Schmidt radius is large because of a few large eigenvalues.

Such a bound does not follow merely by replacing a Hilbert–Schmidt radius with the potential. Cross terms between \(C\) and \(Y\), and cancellations among commutators, remain relevant. This note establishes the spectral cover and the exact reference selection; a potential-only estimate for the full tuple requires an additional argument.
