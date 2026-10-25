# Spectral residual neighborhood heat

A bound on the dyadic spectral rank profile of a residual gives an actual physical BFSS heat bound with a cost linear in that profile. The commuting component only contributes a rank-linear logarithmic radius term. In particular, a growing normalized Hilbert–Schmidt residual width has logarithmic, rather than quadratic, heat cost when that estimate is better.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The input [spectral residual operator cover](spectral-residual-operator-cover.md) was read in full. The analytic transfer is [uniform local core heat](uniform-local-core-heat.md); the earlier [Hilbert–Schmidt commuting neighborhood heat](hs-commuting-neighborhood-heat.md) remains unchanged. These new deductions have not undergone independent review.

## Spectral profile class

Let \(n\ge2\), use \(|X|^2=\sum_I\|X_I\|_{\rm HS}^2\) and \(\|X\|_{\max}=\max_I\|X_I\|_{\rm op}\), and fix the operator mesh \(K=1\), hence \(\tau=1/8\). For a Hermitian nine-tuple \(Y\), put

\[
J_{1/8}(Y)
=\sum_{I=1}^9\sum_{s\ge0}(s+1)
\operatorname{rank}
\mathbf 1_{[2^{s-3},\,2^{s-2})}(|Y_I|).
\tag{1}
\]

The profile is finite for each tuple and invariant under simultaneous conjugation. Eigenvalues of magnitude below \(1/8\) contribute zero.

For \(D\ge1\) and \(L\ge0\), let

\[
\mathcal S_{D,L}
=\left\{X\in\mathfrak{su}(n)^9:
\begin{array}{l}
X=C+Y,\quad [C_I,C_J]=0,\\
C_I=C_I^*,\quad |C|\le\sqrt n\,D,
\quad J_{1/8}(Y)\le L
\end{array}
\text{ for some }C,Y\right\}.
\tag{2}
\]

Only the total tuple must be traceless. One may impose trace zero on \(C,Y\), nearest-point or normal-fiber conditions, and any other exact pair restrictions. The theorem applies to any invariant open Dirichlet \(\Omega\subset\mathcal S_{D,L}\); the covering argument needs no regularity of the containing geometric set or of its decomposition.

## Original physical theorem

Let \(H_{n,s}\) be the original rank-\(n\) BFSS Hamiltonian with its complete fermion module \(\mathscr F_n\), kinetic coefficient \(1/(2n)\), and unchanged nonnegative scalar mass potential \(V_s\). Let \(M_\Omega\ge0\) be any lower bound for \(V_s\) on the original source \(\Omega\). Let \(\mathscr V\) be any unitary \(SU(n)\)-module, with \(A\ge0\) whose spectral projections commute with that representation and whose thermal trace is finite.

For every fixed \(\beta_0>0\),

\[
\boxed{
\begin{aligned}
&\operatorname{Tr}_{(L^2(\Omega)\otimes\mathscr F_n\otimes\mathscr V)^{SU(n)}}
e^{-\beta(H_{n,s}^{\Omega,\mathrm{Dir}}\otimes I+I\otimes A)}\\
&\quad\le
\exp\!\left[
C_{\beta_0}n^2+18nL+9n\log(\mathrm e+D)-\beta M_\Omega
\right]
\operatorname{Tr}_{\mathscr V}e^{-\beta A},
\qquad \beta\ge\beta_0.
\end{aligned}
}
\tag{3}
\]

The constant is independent of \(n,D,L\), the decomposition, and the auxiliary representation. Thus \(L=O(n)\) gives an extensive residual cost, even when a few residual eigenvalues are large. All coordinates and all original fermions remain dynamic, and the gauge group is the full \(SU(n)\).

To prove (3), diagonalize the commuting component pointwise and apply the actual-reference cover at mesh \(1\). It gives arbitrary traceless total-tuple centers \(B_j\) satisfying

\[
\mathcal S_{D,L}
\subset\bigcup_{j=1}^{M}
\left\{X:\inf_{U\in SU(n)}\|X-UB_jU^*\|_{\max}\le1\right\},
\qquad
\log M\le18nL+9n\log[5(1+8D)].
\tag{4}
\]

The occupied-cell references preserve any exact pair restrictions. The arbitrary-center local theorem is uniform in every \(B_j\), including noncommuting centers with large residual operator norm. Its orbit transfer at \(a=1\) uses ordinary outer tubes of width \(3\) and physical IMS loss \(Cn^2\). Retain the source mass floor before warming the original nonnegative massless operator to \(\beta_0\); keep the auxiliary weight at \(\beta\). This gives

\[
Z_{{\rm phys},\Omega}(\beta;A)
\le
e^{C_{\beta_0}n^2+\log M-\beta M_\Omega}
\operatorname{Tr}_{\mathscr V}e^{-\beta A}.
\tag{5}
\]

Inserting (4) and absorbing \(9n\log40\) into \(C_{\beta_0}n^2\) proves (3). No moving diagonalizer, nearest-point projection, or spectral subspace is differentiated.

## Hilbert–Schmidt width consequence

Suppose instead that \(\Omega\) is any invariant open subset of

\[
\left\{X:|X|\le\sqrt n\,D,
\quad\operatorname{dist}_{\rm HS}(X,\mathcal C_n)\le\sqrt n\,r\right\},
\qquad D\ge1,
\tag{6}
\]

where \(\mathcal C_n\) is the commuting traceless cone and \(r\ge0\). A nearest commuting \(C\) exists, and radial scaling gives
\(|C|^2+|X-C|^2=|X|^2\), so the same center radius \(D\) is valid.

The spectral cover bounds the residual entropy by
\((324/\log2)n^2\log(1+8r/3)\). The earlier dual Sudakov cover bounds it by \(8192n^2r^2+\log2\). Either construction retains actual source references. Applying (5) to the better cover yields

\[
\boxed{
\begin{aligned}
\log Z_{{\rm phys},\Omega}(\beta;A)
\le{}&C_{\beta_0}n^2
+n^2\min\left\{8192r^2,
\frac{324}{\log2}\log(1+8r/3)\right\}\\
&+9n\log(\mathrm e+D)-\beta M_\Omega
+\log\operatorname{Tr}_{\mathscr V}e^{-\beta A}.
\end{aligned}
}
\tag{7}
\]

In particular, with an absolute constant \(C\),

\[
\log Z_{{\rm phys},\Omega}(\beta;A)
\le C_{\beta_0}n^2
+Cn^2\min\{r^2,\log(1+r)\}
+9n\log(\mathrm e+D)-\beta M_\Omega
+\log\operatorname{Tr}_{\mathscr V}e^{-\beta A}.
\tag{8}
\]

The profile theorem can be stronger than (8), because it uses the actual spectral ranks and amplitudes rather than only their squared sum. Neither theorem infers a profile bound or commuting proximity from a commutator-potential bound. Both concern actual Dirichlet source heat; a full-space trace with an inserted spatial cutoff requires a separate comparison.
