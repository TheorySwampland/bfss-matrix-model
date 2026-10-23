# Entropy centroid compaction

The entropy penalty forces the internal traceless residual of every active centroid partition to have squared Hilbert–Schmidt norm \(O(\kappa N)\). Its full source current can therefore be removed at an actual, rank-uniform, mass-integrable Ward cost. This statement allows operator-norm outliers and keeps every block center and every cross-block entry.

An optional simultaneous spectral truncation gives exponential control of the remaining outlier rank and source norm. Partition-transition terms are retained in the weak complete current, and their regular-interface contact is displayed below.

The [entry](../ENTRY.md) was reread in full. The source transfer is [orthogonal source Gibbs transfer](orthogonal-source-gibbs-transfer.md). The entropy penalty below replaces the linear center-number penalty; none of the estimates in this note uses a bound proportional to \(\kappa N(k-1)\).

## Active entropy partition

For an orthogonal partition \(\mathcal P=(P_1,\ldots,P_k)\), with \(n_p=\operatorname{rank}P_p\), let

\[
C_I=(\Pi_{\mathcal P}X)_I
=\sum_p c_{p,I}P_p,\qquad
c_{p,I}=\frac{\operatorname{Tr}(P_pX_I)}{n_p}.
\]

Use natural logarithms and the entropy penalty

\[
p_{\mathcal P}
=\kappa N\,H(n_1/N,\ldots,n_k/N)
=\kappa\left[N\log N-\sum_pn_p\log n_p\right].
\tag{1}
\]

Assume \(\mathcal P\) maximizes
\(\frac12|\Pi_{\mathcal P}X|^2-p_{\mathcal P}\)
over all orthogonal partitions. These sharp active centroids are actual means of the original input. The convex envelope is differentiable almost everywhere, where the centroid value is unique and equivariant; weak source currents cover the exceptional interfaces.

Inside block \(p\), define the nine traceless residual matrices

\[
E_{p,I}=P_pX_IP_p-c_{p,I}P_p,\qquad
\operatorname{Tr}E_{p,I}=0.
\tag{2}
\]

Write \(E_{\mathrm{int}}=\sum_pE_p\) and
\(Y_I=\sum_{p\ne q}P_pX_IP_q\). Then

\[
X=C+E_{\mathrm{int}}+Y,\qquad
E_{\mathrm{int}}\perp C+Y.
\tag{3}
\]

The merging calculation also gives actual active-center separation:

\[
|c_p-c_q|^2
\ge2\kappa\frac{h_2(r)}{r(1-r)}
\ge8\kappa\log2,\qquad
r=\frac{n_p}{n_p+n_q},
\tag{4}
\]

where \(h_2(r)=-r\log r-(1-r)\log(1-r)\). This is a gap between active means, not a claim that all original cross-block eigenvalues have that gap.

## Refinement inequality

Fix an active block of rank \(n\), and abbreviate its residual by \(E\). Split it using any rank-\(j\) subprojection \(Q\), \(1\le j<n\). The increase of projection energy and the increase of penalty are respectively

\[
\frac{n}{2j(n-j)}
\left|\operatorname{Tr}(QE)\right|_{\mathbb R^9}^2,
\qquad
\kappa n\,h_2(j/n).
\]

Active optimality proves

\[
\boxed{
\left|\operatorname{Tr}(QE)\right|_{\mathbb R^9}^2
\le2\kappa j(n-j)h_2(j/n).}
\tag{5}
\]

This holds for arbitrary subprojections, and does not require the nine internal matrices to commute.

For one coordinate, let \(\lambda_j^+(E_I)\) and \(\lambda_j^-(E_I)\) denote its ordered positive eigenvalues and ordered magnitudes of negative eigenvalues. Apply (5) to their top-\(j\) spectral projections. Since \(h_2(r)\le r\log(e/r)\),

\[
(\lambda_j^\pm)^2
\le2\kappa\frac{n-j}{j}h_2(j/n)
\le2\kappa\log(en/j).
\tag{6}
\]

Consequently the eigenvalues ordered by absolute magnitude satisfy
\(\mu_j(E_I)^2\le2\kappa\log(2en/j)\).
Using \(\log(n!)\ge n\log n-n\), and summing all nine coordinates, gives

\[
\boxed{
|E|^2\le18(2+\log2)\kappa n,\qquad
|E_{\mathrm{int}}|^2
\le18(2+\log2)\kappa N.}
\tag{7}
\]

There is no factor \(\log N\), no center-count factor, and no maximum-eigenvalue hypothesis.

## Actual full source comparison

Define the retained source

\[
B_{\mathrm{ext}}=C+Y=X-E_{\mathrm{int}}.
\tag{8}
\]

It retains the actual centers and all cross-block entries; only the traceless internal source is removed. Equation (3) makes this an orthogonal source decomposition. In the original physical Gibbs state put

\[
d_{\mathrm{int}}^2
=\frac{\langle|E_{\mathrm{int}}|^2\rangle}{2N}
\le9(2+\log2)\kappa,\qquad
\mathfrak r_N\le\sqrt{t_N}+2\sqrt{v_N}.
\tag{9}
\]

The full weak Ward estimate therefore proves

\[
\boxed{
\frac{|k_N(X)-k_N(B_{\mathrm{ext}})|}{s}
\le\beta\,9(2+\log2)\kappa
+\frac{\beta^2}{2}\mathfrak r_N
\sqrt{9(2+\log2)\kappa}.}
\tag{10}
\]

This is an actual signed comparison, not a comparison between selected gauge or horizontal terms. It includes all changes of active partition through the weak current definition.

Using the established \(t_N+v_N\le C_I s^{-1/2}\ell(s)^{1/2}\), with \(\ell(s)=\log(e/s)\), yields

\[
\boxed{
\frac{|k_N(X)-k_N(B_{\mathrm{ext}})|}{s}
\le C_I\left[\kappa+\sqrt\kappa\,s^{-1/4}\ell(s)^{1/4}\right].}
\tag{11}
\]

For \(\kappa=s^{-2\alpha}\), every \(0<\alpha<1/2\) makes this envelope mass integrable, uniformly in rank. Thus the active-center gap may grow while the entire internal source is removed at an integrable cost.

The retained \(Y\) has not been bounded or discarded. Equation (11) does not identify \(k_N(B_{\mathrm{ext}})\) with the current of the centroids alone.

## Optional operator-norm compaction

For a threshold \(a>0\), intersect the nine spectral good subspaces \(|E_I|\le a\) inside a block. Denote the resulting projection by \(P\), its complement by \(Q\), and the omitted rank by \(r\). Equation (6) gives

\[
r\le n\,\delta,\qquad
\delta=\min\{1,18e\,e^{-a^2/(2\kappa)}\}.
\tag{12}
\]

When \(n-r>0\), define

\[
T_I=PE_IP-\frac{\operatorname{Tr}(PE_IP)}{n-r}P;
\qquad T=0\quad(r=n).
\tag{13}
\]

This is the Hilbert–Schmidt orthogonal projection onto traceless matrices supported on \(P\). It preserves the original block mean, vanishes on the omitted colors, and has \(\|T_I\|_{\mathrm{op}}\le2a\).

For \(0<r<n\), its squared error satisfies

\[
|E-T|^2
\le2\sum_I\operatorname{Tr}(QE_I^2)
+\frac{|\operatorname{Tr}(QE)|_{\mathbb R^9}^2}{n-r}.
\tag{14}
\]

The spectral estimate (6) bounds the first term by
\(36\kappa r\log(2e^2n/r)\);
(5) bounds the second by \(2\kappa r h_2(r/n)\).
The endpoint cases follow directly from (7). In all cases,

\[
\boxed{|E-T|^2\le100\kappa r\log(en/r),}
\tag{15}
\]

with value zero when \(r=0\).

Summing the blocks and using concavity of \(u\log(e/u)\), the total omitted rank \(r_{\mathrm{tot}}\) and correction obey

\[
\frac{r_{\mathrm{tot}}}{N}\le\delta,\qquad
\frac{\sum_p|E_p-T_p|^2}{2N}
\le50\kappa\,\delta\log(e/\delta).
\tag{16}
\]

Replacing \(X\) by \(C+Y+\sum_pT_p\) is again an orthogonal full source replacement, so (10) applies with the squared error in (16). This provides an exponentially small alternative when \(a^2/\kappa\) is large. No large center is charged to the omitted rank.

## Derivative and transition

On a smooth unique active branch with fixed block ranks, the centroid field is the nearest projection onto the smooth manifold of commuting tuples with those multiplicities and distinct centers. Its tangent space contains the \(9(k-1)\) block-scalar directions and the \(N^2-\sum_pn_p^2\) gauge-orbit directions. If \(S_E\) is the normal shape operator, its local derivative is

\[
DC=(I-S_E)^{-1}P_T,\qquad
\operatorname{rank}DC=9(k-1)+N^2-\sum_pn_p^2.
\tag{17}
\]

Every traceless internal block direction is normal to this tangent space and is killed by the local derivative. The formula applies only on the smooth nonfocal branch. The penalty does not remove partition transitions.

In particular, suppose two smooth optimized branches \(\phi_\pm\) meet along a regular interface \(\Sigma\), with \(C_\pm=\nabla\phi_\pm\) and \(\Delta C=C_+-C_-\ne0\). The distributional Hessian of their maximum has the exact interface term

\[
d(DC)_{\mathrm{jump}}
=\frac{\Delta C\otimes\Delta C}{|\Delta C|}\,dS_\Sigma.
\tag{18}
\]

Both branches are gauge invariant, so \(A_X^*C_\pm=0\) and \(A_X^*\Delta C=0\). Thus this jump is entirely horizontal for every full soft gauge filter: its scalar contact is \(\frac12|\Delta C|\,dS_\Sigma\) and is not removed by the gauge projection.

For a nested refinement interface, orthogonality of the two centroid projections and equality of their scores give
\(|\Delta C|^2=2(p_{\mathrm{fine}}-p_{\mathrm{coarse}})\).
For a single binary split this is \(2\kappa n h_2(j/n)\).
The weak comparison (10) already retains these contributions. A local orbit-plus-center derivative formula alone does not estimate them or the complete retained current.
