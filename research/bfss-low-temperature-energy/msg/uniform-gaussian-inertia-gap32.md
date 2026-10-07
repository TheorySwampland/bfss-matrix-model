# Uniform Gaussian inertia gap

## Statement

Let \(\mathfrak h_N\) be the real Hilbert space of traceless Hermitian \(N\times N\) matrices, with \(\langle s,t\rangle=\operatorname{Tr}(st)\), and let \(N\ge2\). For a Hermitian nine-tuple \(A\), put

\[
L_A t=(-i[A_I,t])_{I=1}^9,\qquad
\mathcal I_A=L_A^*L_A,\qquad
\mathcal E_A(t)=\|L_A t\|_{\mathrm{HS}}^2.
\tag{1}
\]

The smallest eigenvalue below is on \(\mathfrak h_N\); the scalar matrix direction is excluded. Fix an arbitrary deterministic original tuple \(X\in\mathfrak h_N^9\). Let \(Y_1,\ldots,Y_9\) be independent centered Gaussians on \(\mathfrak h_N\), each with covariance \((\gamma/N)I\), where \(\gamma>0\). These are traceless GUE matrices in the original orthonormal-coordinate convention.

**Theorem.** The absolute constant

\[
c_*=\frac{e^{-80}}{256}
\tag{2}
\]

satisfies

\[
\boxed{\displaystyle
\mathbb P_Y\!\left\{
\lambda_{\min}(\mathcal I_{X+Y})\ge c_*\gamma
\right\}
\ge1-2e^{-6N}.}
\tag{3}
\]

The probability is conditional on each fixed \(X\), with no bound on its norm or inertia. The constants are deliberately conservative. Scaling \(Y=\sqrt\gamma\,G\) and \(X=\sqrt\gamma\,(X/\sqrt\gamma)\) reduces the proof to \(\gamma=1\).

The proof has three ingredients: a spectral filter with constant energy loss, a covering estimate in a norm that retains all background commutators, and a Gaussian estimate that uses the filter's constant-eigenvalue subspace.

## Spectral filter

Fix any Hermitian tuple \(A\) and any \(t\in\mathfrak h_N\) with \(\|t\|_{\mathrm{HS}}=1\). Choose a median \(\mu\) of its eigenvalues so that both \((t-\mu I)_+\) and \((\mu I-t)_+\) have rank at most \(\lfloor N/2\rfloor\). Since \(t\) is traceless,

\[
\|(t-\mu I)_+\|_{\mathrm{HS}}^2+
\|(\mu I-t)_+\|_{\mathrm{HS}}^2
=1+N\mu^2\ge1.
\tag{4}
\]

Choose one of these positive parts, denoted \(h\), with squared norm at least \(1/2\). Scalar Lipschitz functional calculus contracts the commutator Hilbert--Schmidt form: in an eigenbasis of \(t\), this follows entry by entry from the scalar Lipschitz inequality. Consequently \(\mathcal E_A(h)\le\mathcal E_A(t)\).

Set \(\beta=\sqrt{3/2}\), \(s_j=\beta^j\), and, for every \(j\in\mathbb Z\), define

\[
f_j(x)=\min\{(x-s_j)_+,(\beta-1)s_j\},\qquad
M_j=f_j(h),\qquad
n_j=\#\{\text{eigenvalues of }h\text{ at least }s_j\}.
\tag{5}
\]

For \(x\ge y\ge0\), the number \(f_j(x)-f_j(y)\) is the length of \([y,x]\cap[s_j,s_{j+1}]\). These intervals have disjoint interiors and cover \((0,\infty)\), so

\[
\sum_{j\in\mathbb Z}|f_j(x)-f_j(y)|^2\le|x-y|^2,
\qquad
\sum_{j\in\mathbb Z}\mathcal E_A(M_j)
\le\mathcal E_A(h)\le\mathcal E_A(t).
\tag{6}
\]

Write \(w_j=s_j^2n_j\) and \(Q=\sum_jw_j\). Summing the geometric series separately for each positive eigenvalue of \(h\) gives a finite sum and

\[
Q\ge\frac{\|h\|_{\mathrm{HS}}^2}{\beta^2-1}.
\tag{7}
\]

Call \(j\) good if \(n_j\le2n_{j+1}\). For every remaining index, \(w_{j+1}<\tfrac34w_j\). Because \(\sum_jw_{j+1}=Q\), this implies

\[
\sum_{j\ {\rm good}}w_{j+1}
=Q-\sum_{j\ {\rm not\ good}}w_{j+1}
\ge\frac Q4.
\tag{8}
\]

Let \(P_0M=M-(\operatorname{Tr}M/N)I\). Every \(M_j\) has rank at most \(N/2\). Cauchy--Schwarz on its support therefore gives

\[
\begin{aligned}
\|P_0M_j\|_{\mathrm{HS}}^2
&=\|M_j\|_{\mathrm{HS}}^2-\frac{(\operatorname{Tr}M_j)^2}{N}
\ge\frac12\|M_j\|_{\mathrm{HS}}^2,\\
\sum_{j\ {\rm good}}\|P_0M_j\|_{\mathrm{HS}}^2
&\ge
\frac{(\beta-1)^2}{8\beta^2}\,Q
\ge
\frac{(\beta-1)^2}{16\beta^2(\beta^2-1)}
>\frac1{256}.
\end{aligned}
\tag{9}
\]

The first lower bound in the second line uses the \(n_{j+1}\) eigenvalues on which \(M_j\) equals \((\beta-1)s_j\). Centering does not change commutators. The weighted-average comparison between (6) and (9) selects a good index with \(P_0M_j\ne0\) for which

\[
u=\frac{P_0M_j}{\|P_0M_j\|_{\mathrm{HS}}},\qquad
\|u\|_{\mathrm{HS}}=1,\qquad
\mathcal E_A(u)\le256\mathcal E_A(t).
\tag{10}
\]

This also holds when \(\mathcal E_A(t)=0\), since every term on the left of (6) then vanishes.

More precisely, \(u=P_0M\), where \(M\ge0\) has actual rank \(r\in\{1,\ldots,\lfloor N/2\rfloor\}\), its largest eigenvalue \(b>0\) has multiplicity \(k\ge r/2\), and

\[
\frac1{\sqrt r}\le b\le\frac2{\sqrt r}.
\tag{11}
\]

Indeed, take \(M=M_j/\|P_0M_j\|_{\mathrm{HS}}\). Its support rank obeys \(r\le n_j\le2n_{j+1}\), and all \(n_{j+1}\) plateau eigenvalues equal \(b\). The lower bound follows from \(1=\|P_0M\|^2\le\|M\|^2\le rb^2\); the upper bound follows from \(1\ge\frac12\|M\|^2\ge\frac12kb^2\). Possible eigenvalues of \(h\) exactly at a threshold cause no problem: the support of \(M_j\) is contained in the set counted by \(n_j\), and its plateau includes the set counted by \(n_{j+1}\).

## Covering estimate

For the fixed original tuple \(X\), extend commutators complex linearly and define the graph norm

\[
\|z\|_{*,X}^2=\|z\|_{\mathrm{HS}}^2+\|L_Xz\|_{\mathrm{HS}}^2
\quad\text{on }\mathfrak{sl}_N(\mathbb C).
\tag{12}
\]

The following estimate is uniform in \(X\). If a set \(S\) consists of traceless projections of complex matrices of rank at most \(r<N\), and \(\|z\|_{*,X}\le R\) on \(S\), then for every \(\delta>0\) it has a \(\delta\)-net in the graph norm, with centers in \(S\), of cardinality at most

\[
\mathcal N(S,\|\cdot\|_{*,X},\delta)
\le2^{2Nr}\left(1+\frac{2R}{\delta}\right)^{2m_r},
\qquad m_r=2Nr-r^2.
\tag{13}
\]

Here \(S\) may be any subset, including one with exact Hermitian, positivity, normalization, rank, and plateau constraints.

To prove (13), start with the complex determinantal cone \(\mathcal D_r=\{M:\operatorname{rank}M\le r\}\). It is irreducible of complex dimension \(m_r\). Its degree, with \(p=N-r\), is

\[
\begin{aligned}
D_r
&=\prod_{i=0}^{p-1}
\frac{(N+i)!\,i!}{(r+i)!\,(p+i)!}\\
&=\prod_{j=1}^{r}
\frac{\binom{2p+j-1}{p}}{\binom{p+j-1}{p}}
\le2^{2Nr}.
\end{aligned}
\tag{14}
\]

The dimension and degree formulas are recorded in (2.26)--(2.27) of [Kohn, Sattelberger, and Shahverdi, *Geometry of Linear Neural Networks*](https://epubs.siam.org/doi/10.1137/24M166053X). The second product follows by rearranging factorials; its numerator factors are at most \(2^{2N}\), while its denominator factors are at least one.

The projective projection induced by \(P_0\) has center \([I]\), which misses the projectivization of \(\mathcal D_r\) because \(r<N\). Its image is therefore a closed projective variety. The fibers are finite: over a nonzero traceless matrix \(z\), every preimage is represented by \(z+aI\), and \(\det(z+aI)=0\) has at most \(N\) solutions. Thus the affine image \(P_0\mathcal D_r\) is a closed complex cone of dimension \(m_r\) and degree at most \(D_r\). The degree bound follows by pulling back a generic complementary linear section; the projection is linear and has no base point on this projective variety.

The injective complex linear graph map \(z\mapsto(z,L_Xz)\) sends that cone to a cone \(V_X\) of the same dimension and degree. Put \(D_X=\deg V_X\le D_r\), and let \(\omega_{2m_r}\) be the Euclidean volume of the unit ball in \(\mathbb R^{2m_r}\). Its intrinsic complex volume satisfies

\[
\begin{aligned}
\operatorname{vol}_{2m_r}\!\left(V_X\cap B(0,R)\right)
&=D_X\omega_{2m_r}R^{2m_r},\\
\operatorname{vol}_{2m_r}\!\left(V_X\cap B(v,s)\right)
&\ge\omega_{2m_r}s^{2m_r}
\qquad(v\in V_X,\ s>0).
\end{aligned}
\tag{15}
\]

The first equality follows by radial integration of the Hopf circle fibration over the projectivized cone: its Fubini--Study volume is its degree times that of projective space. The second is the complex-volume monotonicity theorem at a regular point, extended to any singular center by approaching it through regular points and using smaller contained balls. The required monotonicity is [Lelong, *Intégration sur un ensemble analytique complexe*, Theorem 11 and Corollary 3, pp. 260--261](https://www.numdam.org/article/BSMF_1957__85__239_0.pdf).

A maximal \(\delta\)-separated subset of the graph image of \(S\) has disjoint ambient balls of radius \(\delta/2\), all inside \(B(0,R+\delta/2)\). Intersect with \(V_X\), apply both lines of (15), and divide volumes. This gives at most \(D_X(1+2R/\delta)^{2m_r}\) points and proves (13). Boundedness makes the separated set finite, and maximality makes it a net. Its centers stay in the original set \(S\).

## Gaussian estimate

For the rest of the proof let \(\gamma=1\). Fix a deterministic \(u=P_0M\) with all the properties following (10). Diagonalize \(M\). There are \(k\) plateau indices with eigenvalue \(b\) and \(N-r\) zero indices. Subtracting the trace does not change differences between these eigenvalues.

For each flavor \(I\), each plateau--zero pair gives two independent real orthonormal off-diagonal coordinates of \(-i[Y_I,u]\). Each has variance \(b^2/N\ge1/(Nr)\). The coordinates remain independent under the traceless Gaussian law because its trace constraint only affects diagonal coordinates. Over the nine independent flavors, this selects

\[
K=18k(N-r)\ge9r(N-r)\ge\frac92Nr
\tag{16}
\]

independent real Gaussian coordinates of \(L_{X+Y}u\), with arbitrary deterministic means from \(L_Xu\).

The joint density of these coordinates is at most \((2\pi/(Nr))^{-K/2}\), regardless of their means. The volume bound \(\operatorname{vol} B_K(a)\le(2\pi e/K)^{K/2}a^K\) then gives, for \(0<a\le1\),

\[
\mathbb P\{\|L_{X+Y}u\|_{\mathrm{HS}}\le a\}
\le\left(\sqrt{\frac{eNr}{K}}\,a\right)^K
\le a^K
\le a^{9r(N-r)}.
\tag{17}
\]

This is a bound for each fixed candidate. Its use at finitely many deterministic net centers below involves no independence between the centers.

We also need a uniform bound on the noise operator norm. A \(1/4\)-net of the unit sphere in \(\mathbb C^N\), regarded as a real \(2N\)-dimensional sphere, has at most \(9^{2N}\) points. For Hermitian \(Y_I\), its operator norm is at most twice the largest absolute quadratic form on that net. Each quadratic form \(v^*Y_Iv\) is a real Gaussian of variance \((1-1/N)/N\le1/N\). A scalar Gaussian tail and the union bound therefore give

\[
\begin{aligned}
\mathbb P(\mathcal B^c)
&\le18\exp\!\left[\left(2\log9-\frac{100}{8}\right)N\right]
\le e^{-6N},\\
\mathcal B&=\{\max_{1\le I\le9}\|Y_I\|_{\mathrm{op}}\le10\}.
\end{aligned}
\tag{18}
\]

For the last inequality use \(2\log9-100/8<-8\) and \(N\ge2\). On \(\mathcal B\),

\[
\|L_Yz\|_{\mathrm{HS}}\le60\|z\|_{\mathrm{HS}},
\qquad
\|L_{X+Y}z\|_{\mathrm{HS}}\le61\|z\|_{*,X}.
\tag{19}
\]

The first inequality is the ordinary commutator norm bound summed over nine flavors; the second follows by Cauchy--Schwarz from \(\|L_Xz\|+60\|z\|\).

## Union bound

Set \(a_*=e^{-40}\). Suppose \(\mathcal B\) holds and \(\lambda_{\min}(\mathcal I_{X+Y})\le a_*^2/256\). Applying (10) to a normalized eigenvector of that smallest eigenvalue produces an \(r\) and a candidate \(u=P_0M\) with the rank and plateau properties in (11), and

\[
\|L_{X+Y}u\|_{\mathrm{HS}}\le a_*,
\qquad
\|L_Xu\|_{\mathrm{HS}}\le61,
\qquad
\|u\|_{*,X}\le62.
\tag{20}
\]

For each \(1\le r\le\lfloor N/2\rfloor\), let \(S_{r,X}\) be the deterministic set of all \(u=P_0M\) with \(\|u\|_{\mathrm{HS}}=1\), \(M\ge0\) of exact rank \(r\), largest-eigenvalue multiplicity at least \(r/2\), and \(\|L_Xu\|\le61\). In particular, every center in this set satisfies (16)--(17).

Apply (13) with \(R=62\) and \(\delta=a_*/61\). We obtain a net \(\mathcal T_{r,X}\subset S_{r,X}\) with

\[
|\mathcal T_{r,X}|
\le2^{2Nr}\left(\frac{7565}{a_*}\right)^{4Nr-2r^2}.
\tag{21}
\]

For the candidate in (20), (19) supplies a net point \(v\) with \(\|L_{X+Y}v\|\le2a_*\). The net was chosen from \(X\) alone. Applying (17) at its centers, followed by the union bound, bounds the probability for this rank by

\[
2^{2Nr}
\left(\frac{7565}{a_*}\right)^{4Nr-2r^2}
(2a_*)^{9r(N-r)}
\le e^{-16Nr}.
\tag{22}
\]

Indeed,

\[
\begin{aligned}
9r(N-r)-(4Nr-2r^2)
&=5Nr-7r^2\ge\frac32Nr,\\
11\log2+4\log7565&<44,\qquad
\log a_*=-40.
\end{aligned}
\tag{23}
\]

Thus the logarithm of the left side of (22) is at most \((44-60)Nr\). Sum over \(r\) and restore the complement of \(\mathcal B\):

\[
\begin{aligned}
\mathbb P\!\left\{
\lambda_{\min}(\mathcal I_{X+Y})\le\frac{a_*^2}{256}
\right\}
&\le e^{-6N}+
\sum_{r=1}^{\lfloor N/2\rfloor}e^{-16Nr}\\
&\le e^{-6N}+2e^{-16N}
\le2e^{-6N}.
\end{aligned}
\tag{24}
\]

All inequalities include \(N=2\). This proves (3) when \(\gamma=1\), and the scaling following (3) proves the full statement.

## Scope

If an original random tuple \(X\) is independent of this noise, (3) also holds conditionally on \(X\) and hence after averaging any original law. In particular, with \(d_N=N^2-1\) and \(\mathcal G=\{\mathcal I_{X+Y}\ge c_*\gamma I\}\), define the restricted inverse below to be zero on \(\mathcal G^c\). Then

\[
\mathbb P(\mathcal G\mid X)\ge1-2e^{-6N},\qquad
\mathbf 1_{\mathcal G}\operatorname{Tr}_{\mathfrak h_N}
\mathcal I_{X+Y}^{-1}
\le\frac{d_N}{c_*\gamma}.
\tag{25}
\]

The inverse estimate is restricted to this good event; no untruncated inverse moment is inferred from the probability bound. The theorem supplies the previously missing conditional probability input in [the continuation-31 Gaussian-displacement probe](../work/journal.md#shrinking-gap-and-localization-probe). It is a finite-dimensional Gaussian theorem. The physical kinetic remainder of that displacement construction, its global singlet realization, and an actual charged heat-trace comparison remain separate requirements. No planar pressure, energy, mass-removal, or low-temperature conclusion follows here.

## Provenance

The argument was developed collaboratively in continuation 32. The reviewer contributed the complex-cone covering proof and the weighted good-scale selection, then freshly read every paragraph and all 25 displays of the assembled source; this was shared development followed by complete verification, rather than blind independent discovery. The sole [full-file review](uniform-gaussian-inertia-gap-review32.md) passed without mathematical correction. The root also read the complete source, checked every displayed inequality, and independently verified the cited primary geometric statements. The geometric inputs are the determinantal dimension and degree formula, the cone-volume identity, and complex-volume monotonicity identified at (14)--(15); all rank, Gaussian, and numerical constants used in the theorem are displayed above.
