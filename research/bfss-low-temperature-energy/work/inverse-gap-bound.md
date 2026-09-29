# Inverse-gap bound

This note proves the inverse-gap estimates needed for a conditional oscillator trial with frequency \(\sqrt{(\lambda_i-\lambda_j)^2+a^2}\). The bounds hold uniformly at finite rank, with explicit terms that vanish as \(N\to\infty\), and the corresponding full-sequence limits are also identified. These are Gaussian-envelope expectations, not thermal-energy limits.

The [entry](../ENTRY.md), [complete problem](../input/problem.md), and repository instruction were read. Let \(N\ge2\), \(a,L>0\), and let \(X\) be a traceless Hermitian Gaussian matrix with probability density proportional to

\[
\exp\left(-\frac N{L^2}\operatorname{Tr}X^2\right)
\tag{1}
\]

on the orthonormal traceless coordinates fixed in the problem. For its eigenvalues \(\lambda_i\), write

\[
k_a(u)=\frac1{\sqrt{u^2+a^2}},
\qquad
\Omega_{ij}=\sqrt{(\lambda_i-\lambda_j)^2+a^2},
\qquad
R_i=\sum_{j=1}^Nk_a(\lambda_i-\lambda_j),
\tag{2}
\]

and

\[
S_{1,N}=\frac1{N^2}\sum_{i,j}\Omega_{ij}^{-1},
\qquad
S_{2,N}=\frac1{N^3}\sum_iR_i^2.
\tag{3}
\]

## Finite-rank estimate

Set

\[
C=\frac e{\sqrt{2\pi}},
\qquad
B(a,L)=\frac{2C}{L}
\operatorname{arsinh}\left(\frac{L}{2Ca}\right).
\tag{4}
\]

Then, for every \(N\ge2\),

\[
\boxed{\quad
\mathbb E S_{1,N}\le B(a,L)+\frac1{Na},
\quad}
\tag{5}
\]

and

\[
\boxed{\quad
\mathbb E S_{2,N}
\le B(a,L)^2
+\frac{2B(a,L)}{Na}
+\frac{\pi C}{NaL}
+\frac1{N^2a^2}.
\quad}
\tag{6}
\]

In particular, at fixed \(a\), the leading bounds vanish as \(O_a(\log L/L)\) and \(O_a(\log^2L/L^2)\) when \(L\to\infty\). No minimum eigenvalue spacing is assumed.

## Trace removal

Let \(G\) be the ordinary Hermitian Gaussian matrix with density proportional to (1) on all \(N^2\) real orthonormal coordinates. Its orthogonal decomposition

\[
G=X+\frac{\operatorname{Tr}G}{N}1_N
\tag{7}
\]

has independent scalar and traceless Gaussian parts. In particular, the law of the traceless part is exactly (1). Every eigenvalue difference of \(G\) equals the corresponding difference of \(X\), so \(S_{1,N}\) and \(S_{2,N}\) have exactly the same distribution in the two ensembles. The determinantal process below is used only for \(G\); no determinantal assertion about the traceless eigenvalue process is needed.

## One-point density

Put \(\alpha=N/L^2\), and use the normalized Hermite functions

\[
\varphi_n^\alpha(x)
=\frac{\alpha^{1/4}}{\pi^{1/4}\sqrt{2^n n!}}
H_n(\sqrt\alpha\,x)e^{-\alpha x^2/2}.
\tag{8}
\]

The GUE correlation kernel is

\[
K_N(x,y)=\sum_{n=0}^{N-1}\varphi_n^\alpha(x)\varphi_n^\alpha(y).
\tag{9}
\]

Its ordered distinct-index correlation function is

\[
\rho_N^{(k)}(x_1,\ldots,x_k)
=\det[K_N(x_i,x_j)]_{i,j=1}^k.
\tag{10}
\]

Thus integration of a test function against \(\rho_N^{(k)}\) equals the expectation of its sum over ordered distinct eigenvalue indices. These formulas follow from the orthogonal-polynomial determinant for the GUE eigenvalue density; see equations (15)–(22) of Tao's [Gaussian ensembles](https://terrytao.wordpress.com/2010/02/23/254a-notes-6-gaussian-ensembles/).

For \(t>0\), the diagonal Mehler identity gives

\[
\sum_{n=0}^\infty e^{-(2n+1)t}|\varphi_n^\alpha(x)|^2
=\sqrt{\frac{\alpha}{2\pi\sinh(2t)}}
\exp[-\alpha x^2\tanh t].
\tag{11}
\]

This follows by putting \(z=e^{-2t}\), with equal arguments, in the [DLMF Mehler formula 18.18.28](https://dlmf.nist.gov/18.18.E28) and multiplying by the Gaussian factors in (8).

Since \(2n+1\le2N-1\) in (9), taking \(t=1/(2N)\) in (11) yields

\[
\begin{aligned}
K_N(x,x)
&\le e^{(2N-1)t}
\sqrt{\frac{\alpha}{2\pi\sinh(2t)}}\\
&\le e\sqrt{\frac{\alpha N}{2\pi}}
=\frac{CN}{L}.
\end{aligned}
\tag{12}
\]

Here \(\sinh(1/N)\ge1/N\). Therefore the mean empirical density

\[
p_N(x)=\frac1N K_N(x,x)
\tag{13}
\]

has total mass \(1\) and satisfies \(0\le p_N(x)\le C/L\) uniformly in \(N,x\). Hadamard's determinant inequality applies to the positive Gram matrix in (10), giving

\[
0\le\frac{\rho_N^{(k)}(x_1,\ldots,x_k)}{N^k}
\le\prod_{j=1}^k p_N(x_j).
\tag{14}
\]

## Convolution estimate

If \(p\) is any probability density bounded by \(M\), then

\[
\sup_x\int k_a(x-y)p(y)\,dy
\le 2M\operatorname{arsinh}\left(\frac1{2Ma}\right).
\tag{15}
\]

To verify (15) directly, fix \(x\), put \(r=(2M)^{-1}\), and compare \(p(y)\) with \(M\mathbf1_{\{|y-x|\le r\}}\). The two densities have equal total mass. Inside this interval their difference is nonpositive and \(k_a(x-y)\ge k_a(r)\); outside it the difference is nonnegative and \(k_a(x-y)\le k_a(r)\). Integrating the product therefore cannot increase the convolution. Integrating the interval density gives (15).

Taking \(M=C/L\) shows

\[
\sup_x\int k_a(x-y)p_N(y)\,dy\le B(a,L).
\tag{16}
\]

One also has

\[
\sup_x\int k_a(x-y)^2p_N(y)\,dy
\le\frac CL\int_{\mathbb R}\frac{du}{u^2+a^2}
=\frac{\pi C}{aL}.
\tag{17}
\]

## Repeated index

The contribution of \(i=j\) to \(S_{1,N}\) is exactly \(1/(Na)\). For \(i\ne j\), use (14) with \(k=2\) and then (16):

\[
\frac1{N^2}\mathbb E\sum_{i\ne j}k_a(\lambda_i-\lambda_j)
\le\iint p_N(x)p_N(y)k_a(x-y)\,dx\,dy
\le B(a,L).
\tag{18}
\]

This proves (5).

To prove (6), expand

\[
S_{2,N}
=\frac1{N^3}\sum_{i,j,k}
k_a(\lambda_i-\lambda_j)k_a(\lambda_i-\lambda_k).
\tag{19}
\]

For three distinct indices, (14) with \(k=3\) and (16) give an upper bound \(B(a,L)^2\). There are three disjoint types of repeated index:

* The two types \(i=j\ne k\) and \(i=k\ne j\) together contribute at most \(2B(a,L)/(Na)\), by (18).
* The type \(j=k\ne i\) contributes at most \(\pi C/(NaL)\), by (14) with \(k=2\) and (17).
* The type \(i=j=k\) contributes exactly \(1/(N^2a^2)\).

Their sum proves (6). Alternatively, simply counting repeated ordered triples and using \(k_a\le1/a\) bounds their total by \(3/(Na^2)-2/(N^2a^2)\).

## Full-sequence limit

The limits can also be identified without using any correlation-function asymptotics. The GUE with density (1) is \(L/\sqrt2\) times a standard Wigner matrix scaled by \(N^{-1/2}\). The semicircle theorem therefore gives almost-sure weak convergence of its empirical measure to

\[
\rho_L(x)\,dx
=\frac1{\pi L^2}\sqrt{2L^2-x^2}\,
\mathbf1_{\{|x|\le\sqrt2L\}}\,dx.
\tag{20}
\]

The normalization follows from off-diagonal complex variance \(L^2/(2N)\). For a precise theorem see Theorem 1 of Tao's [The semi-circular law](https://terrytao.wordpress.com/2010/02/02/254a-notes-4-the-semi-circular-law/). The common infinite-matrix coupling in that statement suffices, since every finite-\(N\) marginal is the GUE law required here.

Weak convergence of probability measures implies weak convergence of their fixed finite tensor products. The functions \(k_a(x-y)\) and \(k_a(x-y)k_a(x-z)\) are bounded and continuous when \(a>0\). Thus the exact identities

\[
S_{1,N}=\iint k_a(x-y)\,d\mu_N(x)d\mu_N(y),
\]

\[
S_{2,N}=\iiint k_a(x-y)k_a(x-z)\,
d\mu_N(x)d\mu_N(y)d\mu_N(z)
\]

converge almost surely under this coupling. Since \(S_{1,N}\le1/a\) and \(S_{2,N}\le1/a^2\), bounded convergence passes these limits through expectation. Consequently,

\[
\boxed{\quad
\begin{aligned}
\lim_{N\to\infty}\mathbb E S_{1,N}
&=\int \rho_L(x)q_{a,L}(x)\,dx,\\
\lim_{N\to\infty}\mathbb E S_{2,N}
&=\int \rho_L(x)q_{a,L}(x)^2\,dx,
\end{aligned}
\qquad
q_{a,L}(x)=\int\frac{\rho_L(y)\,dy}{\sqrt{(x-y)^2+a^2}}.
\quad}
\tag{21}
\]

For an especially simple limiting bound, use \(\|\rho_L\|_\infty=\sqrt2/(\pi L)\) and its support in \([-\sqrt2L,\sqrt2L]\). The integral of \(k_a(x-y)\) over this interval is largest when \(x=0\). Hence

\[
\sup_x q_{a,L}(x)
\le B_{\rm sc}(a,L)
:=\frac{2\sqrt2}{\pi L}
\operatorname{arsinh}\left(\frac{\sqrt2L}{a}\right).
\tag{22}
\]

The limits in (21) are therefore at most \(B_{\rm sc}(a,L)\) and \(B_{\rm sc}(a,L)^2\), respectively. For the requested logarithmic form, if \(L\ge2a\), the elementary bound \(\operatorname{arsinh}(\sqrt2r)\le3\log r\), \(r\ge2\), gives

\[
\lim_{N\to\infty}\mathbb E S_{1,N}
\le\frac{6\sqrt2}{\pi L}\log\frac La,
\qquad
\lim_{N\to\infty}\mathbb E S_{2,N}
\le\frac{72}{\pi^2L^2}\log^2\frac La.
\tag{23}
\]

Both vanish when \(L\to\infty\) at fixed \(a>0\). This order of limits is sufficient for a rank-limsup variational estimate; it does not require any simultaneous limit of \(a,L,N\).
