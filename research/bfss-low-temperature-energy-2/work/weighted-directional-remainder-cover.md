# Weighted directional remainder cover

A common-support curvature decomposition admits the desired operator-norm cover whenever its directional inverse-gap remainder has an ordinary operator-norm net of size \(\exp(Cn^2)\). A bounded normalized Hilbert–Schmidt norm or a bounded dyadic rank profile gives an explicit sufficient condition. Neither condition asserts proximity to an exact commutator fiber.

For fixed \(d\), remainder constant \(L\), and mesh \(\epsilon>0\), the conclusion is

\[
\boxed{
\log M\le C_{d,L,\epsilon}n^2+
C_d(nr+n)\log(\mathrm e+D).
}
\tag{1}
\]

Here \(D\) bounds the original tuple's operator norm and \(r\) is the dimension of the fixed common curvature support. Centers are actual tuples in the class being covered, and distances are taken modulo \(SU(n-r)\), or modulo the larger full gauge group. The supported source may vary with the tuple and have arbitrary coefficients. The general noise-entropy assembly bound is (24a); the explicit Hilbert–Schmidt version is (24b).

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The proof uses the established statements of [core spectral fiber slice](core-spectral-fiber-slice.md), [algebraic entropy in an arbitrary norm](algebraic-norm-entropy.md), [weak coordinate operator net](weak-coordinate-operator-net.md), and [spectral residual operator cover](spectral-residual-operator-cover.md). The new step is a directional approximate slice together with translated noise cells. No independent review of the preceding lemmas is part of this deduction.

## Hypothesis

Fix \(W\subset\mathbb C^n\) of dimension \(0\le r<n\), set \(Q=W^\perp\), \(m=n-r\), and write a traceless Hermitian \(d\)-tuple as

\[
C_i=
\begin{pmatrix}
X_i&A_i\\
A_i^\dagger&Z_i
\end{pmatrix}
\quad\text{on }Q\oplus W.
\tag{2}
\]

Assume

\[
\max_i\|C_i\|_{\mathrm{op}}\le D,
\qquad
[C_i,C_j]_R:= -i[C_i,C_j]=J_{ij}+R_{ij},
\qquad
J_{ij}=P_WJ_{ij}P_W.
\tag{3}
\]

Both \(J\) and \(R\) are antisymmetric Hermitian two-forms. Their entries and the particular decomposition may depend on \(C\). No bound on \(J\) is imposed.

For a unit real direction \(t\in S^{d-1}\), let

\[
X_t=\sum_i t_iX_i
=\sum_{\alpha=1}^s\lambda_\alpha P_\alpha,
\qquad
\lambda_1<\cdots<\lambda_s,
\tag{4}
\]

and require the scalar-compression property

\[
P_\alpha X_iP_\alpha=\nu_{i\alpha}P_\alpha
\quad\text{for all }i,\alpha.
\tag{5}
\]

Such directions always exist: a direction maximizing the number of distinct eigenvalues among all real linear combinations of the \(X_i\) has (5), by Hermitian first-order spectral splitting. The weighted condition below is an additional requirement, not a consequence of maximality.

Define the contracted residual and its off-diagonal inverse by

\[
\begin{aligned}
R_{ti}^{Q}&=\sum_jt_j QR_{ji}Q,\\
P_\alpha E_iP_\beta
&=\frac{iP_\alpha R_{ti}^{Q}P_\beta}
{\lambda_\alpha-\lambda_\beta},
&&\alpha\ne\beta,\\
P_\alpha E_iP_\alpha&=0.
\end{aligned}
\tag{6}
\]

The matrices \(E_i\) are Hermitian and tracefree. One sufficient remainder hypothesis is

\[
\boxed{
\sum_i\|E_i\|_{\mathrm{HS}}^2
=
\sum_i\sum_{\alpha\ne\beta}
\frac{\|P_\alpha R_{ti}^{Q}P_\beta\|_{\mathrm{HS}}^2}
{|\lambda_\alpha-\lambda_\beta|^2}
\le L^2n.
}
\tag{7}
\]

Only the contracted residual's off-diagonal spectral blocks occur in (7). Its diagonal blocks are unrestricted, and no inverse is taken on a repeated-eigenvalue block. For \(s=1\), the sum is empty and \(E=0\).

Let \(\mathscr C_{W,L}(D)\) consist of any collection of tuples satisfying (3) for some \(J,R\), with at least one unit direction satisfying (4)–(7). Arbitrary further exact restrictions may be imposed on this collection. More generally, omit (7) and suppose that, after the gauge choice below, the selected remainders all belong to a fixed noise set \(\mathscr E\) having an ordinary operator-norm net of known size. The same construction then gives (24a).

## Remove the weighted remainder

Extend each \(E_i\) by zero on \(W\), and set

\[
M_i=C_i-(E_i\oplus0).
\tag{8}
\]

Antisymmetry gives

\[
\sum_i t_iR_{ti}^{Q}
=\sum_{i,j}t_it_jQR_{ji}Q=0.
\]

Therefore

\[
\boxed{\sum_i t_iE_i=0,\qquad M_t^Q=X_t.}
\tag{9}
\]

The incident blocks \(A_i\), the supported corners \(Z_i\), the scalar spectral compressions \(\nu_{i\alpha}\), and the traces are unchanged.

The complementary corner of (3), contracted with \(t\), is

\[
[X_t,X_i]+A_tA_i^\dagger-A_iA_t^\dagger
=iR_{ti}^{Q},
\qquad A_t=\sum_jt_jA_j.
\tag{10}
\]

Subtracting (6) removes exactly its off-diagonal spectral residual. Thus

\[
\boxed{
(\lambda_\alpha-\lambda_\beta)M_{i,\alpha\beta}^{Q}
=-A_{t,\alpha}A_{i,\beta}^\dagger
+A_{i,\alpha}A_{t,\beta}^\dagger,
\qquad\alpha\ne\beta.
}
\tag{11}
\]

No equation for the diagonal block of (10) is claimed. Nor is the full tuple \(M\) claimed to have curvature supported on \(W\). The off-diagonal equations (11) alone supply the low-dimensional structure needed below.

## Polynomial slice with variable direction

Conjugate by \(H=SU(Q)\) to make the spectral projections in (4) the fixed consecutive coordinate projections \(P_\alpha\), with multiplicities

\[
m_1+\cdots+m_s=m.
\tag{12}
\]

The determinant of a unitary diagonalizer can be corrected by a scalar phase on \(Q\). Its action on the complementary blocks is unchanged. This conjugation preserves (3), (7), and the original operator bound.

Fix the ordered positive composition (12), and consider pairs \((M,t)\) in the real vector space

\[
\mathcal V=\operatorname{Herm}(n)^d\times\mathbb R^d,
\qquad
a:=\dim_{\mathbb R}\mathcal V=dn^2+d.
\tag{13}
\]

Write \(\nu_{i\alpha}(M)=m_\alpha^{-1}\operatorname{Tr}(P_\alpha M_i^Q)\) and \(\lambda_\alpha(M,t)=\sum_it_i\nu_{i\alpha}(M)\). Define \(S_{\mathbf m}\subset\mathcal V\) by

\[
\begin{aligned}
 \operatorname{Tr}M_i&=0,\\
|t|_2^2&=1,\\
P_\alpha M_i^QP_\alpha&=\nu_{i\alpha}(M)P_\alpha,\\
\sum_i t_iM_i^Q&=\sum_\alpha\lambda_\alpha(M,t)P_\alpha,\\
(\lambda_\alpha-\lambda_\beta)M_{i,\alpha\beta}^Q
&=-A_{t,\alpha}A_{i,\beta}^\dagger
+A_{i,\alpha}A_{t,\beta}^\dagger
&&(\alpha\ne\beta),\\
\lambda_1(M,t)&<\cdots<\lambda_s(M,t).
\end{aligned}
\tag{14}
\]

All equations have total degree at most three in \((M,t)\). There are \(s-1\le n-1\) strict inequalities, each of degree at most two. Treating the direction as an auxiliary variable avoids a finite-grid requirement for the weighted hypothesis: the favorable direction may be any point of \(S^{d-1}\).

On the strict stratum, the map

\[
(M,t)\longmapsto
\bigl(t,(A_i)_i,(Z_i)_i,(\nu_{i\alpha})_{i,\alpha}\bigr)
\tag{15}
\]

is injective, by (11). The target parameters have the \(d\) independent trace conditions

\[
\sum_\alpha m_\alpha\nu_{i\alpha}+\operatorname{Tr}Z_i=0
\tag{16}
\]

and the unit-sphere condition on \(t\). Thus

\[
\boxed{
\dim_{\mathbb R}S_{\mathbf m}
\le k_s:=d(2nr-r^2+s-1)+(d-1)
\le C_d(nr+n).
}
\tag{17}
\]

There are \(2^{m-1}\) possible ordered compositions. Dropping the strict inequalities in (14) is not permitted in this dimension argument.

## Noise cell and translated model ball

Equip \(\mathcal V\) with the product norm

\[
\|(M,t)\|_K=\max\{\max_i\|M_i\|_{\mathrm{op}},|t|_2\}.
\tag{18}
\]

Fix \(\epsilon>0\) and put \(b=\epsilon/4\). First take any ordinary operator-norm \(b\)-net \(\{e_\ell\}\) for the noise class \(\mathscr E\), with cardinality \(N_E(b)\). Its centers may lie outside \(\mathscr E\), and no geometric constraints are imposed on them.

Under the concrete hypothesis (7), the remainder in (8) belongs to the traceless tuple Hilbert–Schmidt ball of radius \(L\sqrt n\). The weak-coordinate operator-net lemma supplies such a noise net with

\[
\boxed{
\log N_E(b)\le C_dn^2+
d(n^2-1)\log(1+L/b).
}
\tag{19}
\]

For \(d=9\), this is the cited lemma directly, with its constant \(35\). For any other fixed \(d\), the same Gaussian proof changes only \(C_d\).

Suppose a gauged actual tuple \(C=M+E\) uses noise cell \(\ell\), so that \(\|E-e_\ell\|_{\mathrm{op},\infty}\le b\). Then

\[
\|M+e_\ell\|_{\mathrm{op},\infty}
\le\|C\|_{\mathrm{op},\infty}
+\|E-e_\ell\|_{\mathrm{op},\infty}
\le D+b.
\tag{20}
\]

Together with \(|t|_2=1\), this means

\[
(M,t)\in(-e_\ell,0)+R_*K,
\qquad R_*=\max\{D+b,1\}.
\tag{21}
\]

Apply the arbitrary-norm algebraic entropy theorem to \(S_{\mathbf m}\) inside this translated ball, at mesh \(b\). Its degree is three, ambient dimension is \(dn^2+d\), inequality count is at most \(n-1\), and real dimension is bounded by (17). Hence

\[
\boxed{
\log N_{\mathbf m,\ell}
\le C_dn^2+
k_s\log(1+R_*/b).
}
\tag{22}
\]

The estimate is independent of the translation \(e_\ell\). In particular, no upper bound on \(\|e_\ell\|_{\mathrm{op},\infty}\), and no \(\sqrt n\,L\) term inside the logarithm in (22), is required.

## Actual center and count

For every original tuple, choose one gauged representative and record its original preimage. Assign that representative one choice of \(t\), one multiplicity label, one ordinary noise cell, and one model cell from (22). Discard empty combined cells. Select one original tuple, together with its chosen gauged representative, from each nonempty combined cell.

For two actual tuples \(C=M+E\) and \(C'=M'+E'\) in the same combined cell, their model parts are within \(2b\), and their noise parts are within \(2b\), in tuple operator norm. Therefore

\[
\|C-C'\|_{\mathrm{op},\infty}
\le4b=\epsilon.
\tag{23}
\]

Apply (23) to the chosen gauged representatives. The quotient distance between their original preimages is no larger. Thus the selected original tuples form an internal \(\epsilon\)-net for the \(H\)-quotient. They retain every additional condition imposed on \(\mathscr C_{W,L}(D)\), including the original radius bound, even if an additional condition is not gauge invariant. The same centers cover the quotient by \(SU(n)\), since its quotient distance is no larger.

Combining an arbitrary noise net, (22), and the \(2^{m-1}\) label count proves the general assembly lemma:

\[
\boxed{
\log M\le
\log N_E(\epsilon/4)+C_dn^2+
\bigl[d(2nr-r^2+m-1)+(d-1)\bigr]
\log\!\left(
1+\frac{4\max\{D+\epsilon/4,1\}}{\epsilon}
\right).
}
\tag{24a}
\]

In particular, any ordinary noise class with \(\log N_E(\epsilon/4)\le An^2\) gives (1), with the first constant depending on \(A,d,\epsilon\). The noise set need not be linear, algebraic, bounded in Hilbert–Schmidt norm, or a neighborhood of zero.

Using the Hilbert–Schmidt noise estimate (19) gives the explicit special case

\[
\boxed{
\begin{aligned}
\log M
&\le C_dn^2+
d(n^2-1)\log\!\left(1+\frac{4L}{\epsilon}\right)\\
&\quad+
\bigl[d(2nr-r^2+m-1)+(d-1)\bigr]
\log\!\left(
1+\frac{4\max\{D+\epsilon/4,1\}}{\epsilon}
\right).
\end{aligned}
}
\tag{24b}
\]

For fixed \(d,L,\epsilon\), this implies (1). The full-support case \(r=n\), excluded from the complementary-core notation, follows directly from packing the ambient operator ball and has the same coarse bound.

## Uniform gap corollary

Assume the original residual bound

\[
|R|^2:=\sum_{i<j}\|R_{ij}\|_{\mathrm{HS}}^2\le A^2n
\tag{25}
\]

and suppose there is a unit direction satisfying (5) whose distinct complementary eigenvalues obey

\[
|\lambda_\alpha-\lambda_\beta|\ge\delta>0
\quad(\alpha\ne\beta).
\tag{26}
\]

Contraction of a Hilbert-space-valued two-form by a unit vector has norm at most one:

\[
\sum_i\left\|\sum_jt_jR_{ji}\right\|_{\mathrm{HS}}^2
\le\sum_{i<j}\|R_{ij}\|_{\mathrm{HS}}^2.
\tag{27}
\]

Indeed, orthogonally rotate the spatial coordinates so that \(t=e_1\). The left side is then the sum of only those two-form components incident to index \(1\), while the full two-form norm is invariant under that rotation. Compression by \(Q\) also decreases the Hilbert–Schmidt norm.

Equations (6), (25)–(27) give

\[
\boxed{|E|_{\mathrm{HS}}^2\le\delta^{-2}|R|^2
\le(A/\delta)^2n.}
\tag{28}
\]

Consequently (24b) applies with \(L=A/\delta\). For fixed \(A,\delta,\epsilon\), this is precisely

\[
\log M\le C_{d,A,\delta,\epsilon}n^2+
C_d(nr+n)\log(\mathrm e+D).
\tag{29}
\]

Repeated eigenvalues are allowed: (26) concerns only distinct spectral blocks, while (5) controls the repeated blocks exactly.

## Dyadic rank-profile corollary

For the nine-matrix case, fix \(\tau>0\) and define

\[
J_\tau(E)=
\sum_{i=1}^9\sum_{\ell\ge0}
(\ell+1)\operatorname{rank}
\mathbf1_{[2^\ell\tau,\,2^{\ell+1}\tau)}(|E_i|).
\tag{30}
\]

The spectral-residual operator-cover lemma gives an ordinary operator-norm \(2\tau\)-net for
\(\{E:J_\tau(E)\le Bn\}\) with

\[
\boxed{\log N_E(2\tau)\le18Bn^2.}
\tag{31}
\]

The net centers need not be traceless. The full Hermitian ambient vector space in (13) deliberately allows these translations, while the model slice itself retains its trace equations. Taking \(\tau=\epsilon/8\) gives exactly the noise mesh \(\epsilon/4\) used in (24a).

Consequently the directional condition

\[
\boxed{J_{\epsilon/8}(E)\le Bn}
\tag{32}
\]

implies (1), by (24a), with a constant depending on \(B,\epsilon\). This condition permits spectral spikes whose squared amplitudes violate (7). It requires an ordinary noise cover, not merely a gauge-orbit cover, because the model and remainder must be combined in the same complementary-core coordinates.

## Remaining implication

This proof does not derive the weighted bound (7) from the original absolute residual bound (25): the reconstruction divides individual residual blocks by their actual gaps. It retains an explicit noise-entropy condition instead of replacing it by a claim of closeness to an exact supported-curvature fiber.

The [small penalty curvature source](small-penalty-curvature-source.md) gives an actual bounded correction, a supported source, and an absolute residual norm. A further argument would be needed to select a correction, support, and direction whose remainder has ordinary entropy \(O(n^2)\), for example through (7) or (32) with a constant uniform in \(n,D\). This note establishes the full covering consequence once that directional estimate is available; it does not establish that additional implication or any heat comparison.
