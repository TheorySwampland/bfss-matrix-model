# Quantized commuting probe

A closed-set version of the scaled Moreau construction gives a global Lipschitz gradient whose source error is bounded by the distance to a chosen target set. Applied to commuting tuples with quantized joint spectra, it retains the mass-integrable source replacement and freezes sufficiently small within-block fluctuations exactly, including arbitrary noncommuting fluctuations. The latter condition can be expressed in operator norm without a factor of \(\sqrt N\).

The construction does not establish a small complete current globally. The scalar calibration below shows that the interpolation region occupies a fixed fraction of each lattice cell when the Moreau parameter is fixed.

## Closed-set approximation

Let \(S\) be any nonempty closed subset of a finite-dimensional Euclidean space. Define

\[
\begin{aligned}
\Phi_S(Z)
&=\sup_{D\in S}\left(Z\cdot D-\frac12|D|^2\right)
=\frac12\left(|Z|^2-d_S(Z)^2\right),\\
(\Phi_S)_\lambda(X)
&=\inf_Z\left(\Phi_S(Z)+\frac{|X-Z|^2}{2\lambda}\right),\\
q(X)&=\nabla(\Phi_S)_\lambda(X),&
B(X)&=(1+\lambda)q(X),\qquad \lambda>0.
\end{aligned}
\tag{1}
\]

The supremum is attained, \(\Phi_S\) is finite and convex, and the proximal minimizer \(Z\) is unique. Its optimality equation is

\[
q\in\partial\Phi_S(Z),\qquad X=Z+\lambda q.
\tag{2}
\]

Set \(W=X/(1+\lambda)\), and choose \(D_0\in S\) nearest to \(W\). A maximizer of the supremum is a subgradient, so \(D_0\in\partial\Phi_S(W)\). Monotonicity and \(Z-W=\lambda(W-q)\) give

\[
\langle q-D_0,W-q\rangle\ge0.
\]

Expanding \(|W-D_0|^2\) therefore proves the stronger distance inequality

\[
\boxed{
|X-B(X)|^2+|B(X)-(1+\lambda)D_0|^2
\le d_{(1+\lambda)S}(X)^2.}
\tag{3}
\]

In particular,

\[
|X-B(X)|\le d_{(1+\lambda)S}(X),\qquad
B(X)=X\quad(X\in(1+\lambda)S).
\tag{4}
\]

Also \(B=\nabla[(1+\lambda)(\Phi_S)_\lambda]\) is globally Lipschitz, with

\[
0\le DB\le L_\lambda I\quad\text{almost everywhere},
\qquad L_\lambda=\frac{1+\lambda}{\lambda}.
\tag{5}
\]

No conic or star-shaped assumption on \(S\) was used. In general \(B\) is not homogeneous and need not obey \(|B(X)|\le|X|\); these properties of the commuting-cone construction do not transfer.

## Centered lattice

In the traceless Hermitian nine-tuple space, define the target

\[
\Lambda_L=
\left\{
U\,\operatorname{diag}\bigl(L(k_a-\overline k)\bigr)_{a=1}^N U^*:
k_a\in\mathbb Z^9,\quad
\overline k=N^{-1}\sum_a k_a
\right\}.
\tag{6}
\]

The same unitary acts in every spatial component. A common integer translation of all \(k_a\) leaves the tuple unchanged. After fixing one \(k_a\) to zero by that translation, bounded centered spectra have only finitely many possible integer differences. Compactness of the unitary group then proves that \(\Lambda_L\) is closed. It is gauge invariant, centrally symmetric, and contains zero. It has the spatial symmetries of the cubic lattice, rather than full spatial rotation invariance.

Use

\[
S=\frac{\Lambda_L}{1+\lambda}
\tag{7}
\]

in (1), so that the fixed-point target in (4) is precisely \(\Lambda_L\). The resulting field is odd and gauge equivariant, is a convex gradient, and satisfies \(B(0)=0\). In particular it has linear growth and exact gauge normality \(\sum_I[X_I,B_I(X)]=0\).

For any nearest commuting tuple \(C\) to \(X\), round each coordinate of each joint eigenvalue of \(C\) to the nearest multiple of \(L\), then subtract the common mean. Subtracting that mean is an orthogonal projection and can only decrease the rounding error. Hence

\[
\boxed{
|X-B(X)|
\le d_{\Lambda_L}(X)
\le d_{\mathcal M}(X)+\frac32\sqrt N\,L.}
\tag{8}
\]

## Actual source replacement

Let \(G\) be a standard Gaussian in dimension \(D=9(N^2-1)\), let \(\sigma_N=\delta/\sqrt N\), and put
\(\overline B(X)=\mathbb E_G B(X+\sigma_NG)\).
This is an ordinary smooth equivariant gradient, with the same Hessian bound (5). For any nearest lattice point \(D_X\) to the original \(X\), Jensen's inequality and (4) give

\[
\begin{aligned}
|X-\overline B(X)|^2
&\le\mathbb E_G|X+\sigma_NG-B(X+\sigma_NG)|^2\\
&\le\mathbb E_G|X+\sigma_NG-D_X|^2\\
&=d_{\Lambda_L}(X)^2+D\sigma_N^2.
\end{aligned}
\tag{9}
\]

Consequently, in the actual Gibbs state,

\[
\left\langle\frac{|X-\overline B|^2}{2N}\right\rangle^{1/2}
\le
\left\langle\frac{d_{\mathcal M}(X)^2}{2N}\right\rangle^{1/2}
+\frac{3L}{2\sqrt2}+\frac{3\delta}{\sqrt2}.
\tag{10}
\]

Use the complete ordinary current \(k_N(b)\), \(s=m^2\), \(w=|X|^2/(2N)\), and the source Ward inequality from [regularized commuting probe](regularized-commuting-probe.md). Equations (8)–(10) and the existing actual-state commuting approximation imply, with \(\ell(s)=\log(e/s)\) and \(\varepsilon=1/17496\),

\[
\boxed{
\frac{|j_N-k_N(\overline B)|}{s}
\le C_I s^{-1+\varepsilon}\ell(s)^{1-\varepsilon}
+C_I(L+\delta)s^{-1/2}\ell(s)^{1/2}.}
\tag{11}
\]

This bound is uniform in rank on compact positive inverse-temperature intervals \(I\), and its approximation constants do not depend on \(\lambda\). For example, \(L(s)=s^{-\alpha}\) with \(0<\alpha<1/2\) and fixed \(\delta\) retains integrability at zero mass. Making \(\lambda\) small does increase the derivative bound \(L_\lambda\); it has no free derivative advantage. The Ward identity is applied at each fixed mass and does not differentiate these parameter choices.

## Local orbit geometry

For two commuting tuples with joint spectra \(c_a,d_b\),

\[
\inf_U\sum_I\|C_I-UD_IU^*\|_{\mathrm{HS}}^2
=\min_\pi\sum_a|c_a-d_{\pi(a)}|^2.
\tag{12}
\]

Indeed the left objective is \(\sum_{a,b}|U_{ab}|^2|c_a-d_b|^2\); the weights are doubly stochastic, and its minimum over that larger convex set is attained at a permutation, which is itself unitary. Distinct orbits in \(\Lambda_L\) are separated by

\[
\delta_L=L\sqrt{\frac{N-1}{N}}\ge\frac L{\sqrt2}.
\tag{13}
\]

To see this, after any matching the difference is a centered integer array times \(L\). A nonconstant integer coordinate has variance sum at least \((N-1)/N\). Equality is attained between the zero spectrum and one shifted lattice point followed by trace removal.

Let \(C\in\Lambda_L\) have distinct joint centers \(c_p\) with multiplicities \(n_p\), and let \(\mathcal O_C\) be its gauge orbit. This is a smooth compact submanifold, including at internal joint degeneracy. The local nearest-set map at \(C/(1+\lambda)\) is the projection onto that single orbit scaled by \(1/(1+\lambda)\). Its Hessian is the orbit tangent projection. Differentiating the proximal equation as in [regular commuting normal geometry](regular-commuting-normal-geometry.md) therefore gives

\[
\boxed{
DB(C)=P_{T_C\mathcal O_C},\qquad
\operatorname{rank}DB(C)=N^2-\sum_p n_p^2.}
\tag{14}
\]

There is no Cartan or within-block tangent contribution. With the full soft gauge projection \(P_{g,R}\), the exact contact at this base point is

\[
\operatorname{Tr}[(I-P_{g,R}(C))DB(C)]
=\sum_{p<q}\frac{2n_pn_qR^2}{|c_p-c_q|^2+R^2}.
\tag{15}
\]

A sufficient condition for arbitrary normal displacement is

\[
n\perp T_C\mathcal O_C,\qquad
|n|<\frac{L}{2\sqrt2(1+\lambda)}
\quad\Longrightarrow\quad B(C+n)=C.
\tag{16}
\]

For completeness, a same-orbit chord \(H=UCU^*-C\) has interblock transverse normal part at most \(|H|^2/g_C\), by the commutator identity (9)–(10) in the cited geometry note, where \(g_C=\min_{p\ne q}|c_p-c_q|\ge L\). Its block-diagonal part obeys the same bound: write \(H_{pp}=\sum_q(c_q-c_p)U_{pq}U_{pq}^*\), use \(\|U_{pq}U_{pq}^*\|_{\mathrm{HS}}\le\|U_{pq}\|_{\mathrm{HS}}^2\), and use \(|H|^2=\sum_{p,q}|c_p-c_q|^2\|U_{pq}\|_{\mathrm{HS}}^2\). These two normal parts are orthogonal, giving \(|P_{\mathcal O_C}^\perp H|\le\sqrt2|H|^2/g_C\). Distance comparison excludes competitors in the same orbit when \(|n|<g_C/(2\sqrt2)\); (13) excludes other orbits when \(|n|<\delta_L/2\). Scale both statements by \(1/(1+\lambda)\) in the proximal equation to obtain (16). The zero orbit is handled directly by (13).

Condition (16) is in total Hilbert–Schmidt norm. The rounding bound \(O(\sqrt N L)\) in (8) does not imply it.

## Internal block freezing

There is a stronger condition for block-diagonal displacement. Let \(P_p\) be the joint eigenspace projections of \(C\in\Lambda_L\), and suppose

\[
n_I=\sum_pP_pn_IP_p,\qquad
a=\max_I\|n_I\|_{\mathrm{op}}.
\]

The nine matrices \(P_pn_IP_p\) need not commute with one another. Then

\[
\boxed{4(1+\lambda)a<L\quad\Longrightarrow\quad B(C+n)=C.}
\tag{17}
\]

Here is the global nearest-point comparison proving (17). Take any \(D\in\Lambda_L\), write its joint eigenvectors as \(u_b\), and set
\(w_{pb}=\|P_pu_b\|^2\), \(h_{pb,I}=d_{b,I}-c_{p,I}\).
The weights \(w_{pb}/N\) form a probability distribution. For each \(I\), the corresponding random variable \(h\) has mean zero because both tuples are traceless. Its pairwise differences lie in \(L\mathbb Z\). For an independent copy \(h'\),

\[
\mathbb E|h|
\le\mathbb E|h-h'|
\le L^{-1}\mathbb E(h-h')^2
=2L^{-1}\mathbb E h^2.
\tag{18}
\]

Also

\[
P_p(D_I-C_I)P_p
=\sum_bh_{pb,I}(P_pu_b)(P_pu_b)^*.
\]

Taking trace norms, summing, and using (18) gives

\[
\begin{aligned}
|\langle n,D-C\rangle|
&\le a\sum_{I,p}\|P_p(D_I-C_I)P_p\|_1\\
&\le a\sum_{I,p,b}w_{pb}|h_{pb,I}|\\
&\le\frac{2a}{L}\sum_{I,p,b}w_{pb}|h_{pb,I}|^2
=\frac{2a}{L}|D-C|^2.
\end{aligned}
\tag{19}
\]

Thus

\[
|C+n-D|^2-|n|^2
\ge\left(1-\frac{4a}{L}\right)|D-C|^2.
\tag{20}
\]

The nearest lattice point is uniquely \(C\) if \(4a<L\). Apply (20) to the source lattice of spacing \(L/(1+\lambda)\), at \(C/(1+\lambda)+n\). Its proximal equation identifies the original input as \(C+n\) and proves (17). The argument handles the common trace subtraction exactly and has no rank-dependent constant.

The strict comparison also gives local smoothness on the selected orbit. Taking a same-orbit second variation in (19) bounds its shape operator by \(\|S_n\|\le4a/L\). The strict margin in (20), together with the separation (13), excludes other lattice orbits under sufficiently small perturbations. Thus under (17) the field agrees locally with the nearest projection onto \(\mathcal O_C\), and \(DB(C+n)=(I-S_n)^{-1}P_{T_C\mathcal O_C}\). This local derivative conclusion remains valid even when \(|n|\) is of order \(\sqrt N L\).

## Scalar calibration and scope

For the scalar target \(L\mathbb Z\), with source \(S=L\mathbb Z/(1+\lambda)\), the field is constant \(B(x)=Lk\) on

\[
|x-Lk|\le\frac{L}{2(1+\lambda)}.
\tag{21}
\]

Between consecutive constant intervals it is affine with derivative \((1+\lambda)/\lambda\). Therefore the constant fraction of a cell is \(1/(1+\lambda)\), and the transition fraction is \(\lambda/(1+\lambda)\). At \(\lambda=3\), transitions occupy three quarters of every cell. The derivative averaged over one period is exactly one. Averaging a lattice shift does not make this scalar contact small.

Equations (11), (14), and (17) give a source approximation and an exact local mechanism for freezing internal blocks. They do not show that the actual Gibbs state lies in those regions. In particular, (8) gives no operator-norm bound of the form (17), nor does (17) cover transverse interblock displacement. Gaussian smoothing averages beyond each frozen region, and the transition regions retain additional derivatives. A recursive reduction still needs an actual-state source decomposition with controlled interblock and transition remainders in the Ward norm. Its complete current must remain coupled; the pointwise trace (15) alone does not supply that reduction.
