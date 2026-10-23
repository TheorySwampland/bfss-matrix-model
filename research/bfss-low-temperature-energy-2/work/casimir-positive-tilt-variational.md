# Casimir positive tilt variational limit

Status: a full-sequence variational limit for the positive cylinder integral supplied by the Gaussian–Fourier representation of the intermediate-Casimir positive tilt. The proof below treats the noncompact real coordinate, both logarithmic zero sets, and the rank-dependent Gaussian normalization directly. It uses no dynamical large-deviation theorem. The deduction has not undergone independent review.

The [entry](../ENTRY.md) was reread in full. The AI forum is closed and no partner unit was used. The coefficient polynomial motivating the integral is recorded in [fermion Casimir character](fermion-casimir-character.md#positive-coefficient-formula). This note proves the integral asymptotic; the exact conversion from the Casimir generating function fixes any scalar prefactor separately.

## Integral and theorem

Let \(\Omega=\mathbb R\times\mathbb T\), write \(w=x+i\theta\), and use the reference measure

\[
dm(w)=dx\,\frac{d\theta}{2\pi}.
\]

The imaginary coordinate is understood modulo \(2\pi\). Define the translation-invariant pair kernel

\[
L(w)
=\log|2\sinh(w/2)|^2
+8\log|2\cosh(w/2)|^2.
\tag{1}
\]

It is well-defined on the cylinder. Its negative logarithmic singularities are at \((x,\theta)=(0,0)\) and \((0,\pi)\), respectively. Set \(L=-\infty\) at these points. For each fixed \(a>0\), put

\[
\begin{aligned}
\mathcal I_N(a)
&=\left(\frac{N}{\pi a}\right)^{N/2}
\int_{\Omega^N}
\exp\left[
\sum_{i<j}L(w_i-w_j)
-\frac Na\sum_i x_i^2
\right]\prod_i dm(w_i),\\
\mathcal F_a(\nu)
&=\frac12\iint L(w-w')\,d\nu(w)d\nu(w')
-\frac1a\int x^2\,d\nu(w),\\
\mathcal S(a)
&=\sup_{\substack{\nu\in\mathcal P(\Omega)\\\nu(x^2)<\infty}}
\mathcal F_a(\nu).
\end{aligned}
\tag{2}
\]

The pair integral is well-defined as a finite value or \(-\infty\): its positive part is integrable under the second-moment condition. The theorem is

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}\log\mathcal I_N(a)
=\mathcal S(a),\qquad a>0.
}
\tag{3}
\]

The supremum is finite and attained. Every maximizer has zero real-coordinate mean, so restricting the supremum to \(\nu(x)=0\) gives the same answer. The function \(\alpha\mapsto\mathcal S(1/\alpha)\) is locally Lipschitz for \(\alpha>0\).

## Confinement

For every complex \(w=x+i\theta\),

\[
|2\sinh(w/2)|\le2e^{|x|/2},
\qquad
|2\cosh(w/2)|\le2e^{|x|/2}.
\]

Therefore

\[
L(w-w')\le9|x-x'|+18\log2.
\tag{4}
\]

Writing \(m_2=\nu(x^2)\) and \(\alpha=1/a\), this gives

\[
\mathcal F_a(\nu)
\le9\log2+9\sqrt{m_2}-\alpha m_2
\le9\log2+\frac{81}{4\alpha}.
\tag{5}
\]

The measure with \(x=0\) and uniform angular coordinate has pair energy zero, so \(\mathcal S(a)\ge0\). Consequently all near-maximizers have uniformly bounded second moments when \(\alpha\) ranges in a compact subset of \((0,\infty)\). This also proves that the finite-rank integral in (2) is finite: its interaction grows at most linearly in each \(|x_i|\), whereas its confining exponent is quadratic.

The same bounds hold for the truncated kernels

\[
L_M=\max(L,-M),\qquad M>0,
\tag{6}
\]

which are continuous on the whole cylinder and still satisfy (4).

## Truncated variational limit

Write

\[
S_\alpha=\sup_\nu
\left\{\tfrac12\iint L\,d\nu^2-\alpha\nu(x^2)\right\},
\qquad
S_{\alpha,M}=\sup_\nu
\left\{\tfrac12\iint L_M\,d\nu^2-\alpha\nu(x^2)\right\}.
\]

Then

\[
S_{\alpha,M}\downarrow S_\alpha
\quad(M\to\infty).
\tag{7}
\]

To prove this without assuming compactness of \(\Omega\), choose near-maximizers \(\nu_M\). By (5) their second moments are bounded. Extract a weakly convergent subsequence, with limit \(\nu\) having finite second moment. The first moments are uniformly integrable because

\[
\int_{|x|>R}|x|\,d\nu_M\le R^{-1}\sup_M\nu_M(x^2).
\]

For every fixed \(K\), continuity of \(L_K\), its lower bound, and its at-most-linear upper growth give

\[
\iint L_K\,d\nu_M^2\longrightarrow\iint L_K\,d\nu^2.
\]

Lower semicontinuity of the second moment then makes the functional with kernel \(L_K\) upper semicontinuous along this subsequence. Since \(L_M\le L_K\) for \(M\ge K\),

\[
\limsup_M S_{\alpha,M}
\le\frac12\iint L_K\,d\nu^2-\alpha\nu(x^2).
\]

Let \(K\to\infty\). Monotone convergence after subtracting an integrable linear upper bound gives the right side with \(L\), proving (7). The same argument applied directly to a maximizing sequence for \(S_\alpha\) proves attainment.

If a maximizing measure has real mean \(b\), translating \(x\mapsto x-b\) leaves its pair energy unchanged and reduces its second moment by \(b^2\). Thus \(b=0\). Finally, (5) bounds the second moment of near-maximizers uniformly for \(\alpha\) in any compact positive interval. Comparing the same measures at two values of \(\alpha\) proves the asserted local Lipschitz property of \(S_\alpha\).

## Upper bound

Let \(\widehat\nu_N=N^{-1}\sum_i\delta_{w_i}\). Since \(L_M(0)=-M\),

\[
\sum_{i<j}L(w_i-w_j)
\le\frac{N^2}{2}\iint L_M\,d\widehat\nu_N^2+\frac{NM}{2}.
\tag{8}
\]

Fix \(0<\varepsilon<\alpha\), and retain a small part of the confining Gaussian to make the infinite-volume integral finite. Equations (2) and (8) imply the exact bound

\[
\begin{aligned}
\mathcal I_N(1/\alpha)
&\le
\exp\left[N^2S_{\alpha-\varepsilon,M}+\frac{NM}{2}\right]
\left(\frac{N\alpha}{\pi}\right)^{N/2}
\left(\int_{\mathbb R}e^{-N\varepsilon x^2}dx\right)^N\\
&=
\exp\left[N^2S_{\alpha-\varepsilon,M}+\frac{NM}{2}\right]
\left(\frac\alpha\varepsilon\right)^{N/2}.
\end{aligned}
\tag{9}
\]

The angular measure has total mass one. First take \(N\to\infty\), then \(M\to\infty\) using (7), and finally \(\varepsilon\downarrow0\) using local Lipschitz continuity. This proves

\[
\limsup_NN^{-2}\log\mathcal I_N(1/\alpha)\le S_\alpha.
\tag{10}
\]

In particular, no informal finite-volume factor has been substituted for the noncompact real integral.

## Smooth trial approximation

Every measure \(\nu\) with finite second moment and finite pair energy admits compact smooth approximations whose second moments and pair energies converge. First condition on \(|x|\le R\). Bound (4) makes the positive part of \(L\) integrable, and finite pair energy makes its negative part integrable too. Dominated convergence therefore gives pair-energy convergence as \(R\to\infty\); the second moments converge as well.

For each compactly supported conditional measure, convolve on the cylinder with a radial smooth compactly supported probability density on \(\mathbb R^2\), projected modulo \(2\pi\) in the second coordinate. Denote its noise by \(U_\delta\), and an independent copy by \(U'_\delta\). The functions

\[
\log|2\sinh(w/2)|^2,
\qquad
\log|2\cosh(w/2)|^2
\]

are subharmonic on the complex plane and periodic in the imaginary coordinate. The difference \(U_\delta-U'_\delta\) is radial, so the submean inequality gives

\[
L_\delta(w):=\mathbb E L(w+U_\delta-U'_\delta)\ge L(w).
\tag{11}
\]

On a fixed compact real-coordinate range, these averages have a common finite upper bound and converge to \(L\) off its zero set. A finite-energy measure assigns zero product mass to that zero set, and its negative logarithm is integrable. Equation (11) thus supplies an integrable lower bound for dominated convergence of the pair energies. The real noise is centered and its variance tends to zero, which gives second-moment convergence.

The resulting measures \(\sigma=p\,m\) have smooth bounded densities, compact real support, finite pair energy, and finite entropy

\[
\operatorname{Ent}_m(\sigma)=\int p\log p\,dm.
\tag{12}
\]

The reference measure \(m\) is not a probability measure, but this entropy is finite for these compact bounded densities. If zero real mean is desired throughout the approximation, recenter after conditional truncation; pair energies are unchanged, and the mean correction tends to zero. Radial smoothing then preserves that mean.

## Lower bound

Use \(\sigma^{\otimes N}\) as an independent-product trial law in (2). Restricting the integral to the support of that law and applying Jensen's inequality gives

\[
\begin{aligned}
\log\mathcal I_N(1/\alpha)
\ge{}&\frac N2\log\frac{N\alpha}{\pi}
+\frac{N(N-1)}2\iint L\,d\sigma^2\\
&-N^2\alpha\sigma(x^2)
-N\operatorname{Ent}_m(\sigma).
\end{aligned}
\tag{13}
\]

All expectations in this inequality are finite by the properties just proved. The normalization and entropy terms are \(o(N^2)\), so

\[
\liminf_NN^{-2}\log\mathcal I_N(1/\alpha)
\ge\frac12\iint L\,d\sigma^2-\alpha\sigma(x^2).
\tag{14}
\]

Approximate any finite-energy \(\nu\) by the smooth trial measures above, then take the supremum. This proves the lower bound matching (10), and hence the full-sequence result (3).

## Normalization scope

The Gaussian in (2) has variance \(a/(2N)\) in each real coordinate. There is no constraint on the sum of those coordinates. Because the pair interaction depends only on differences, the normalized Gaussian integral over their common center equals one. This agrees with, but does not require, imposing a trace-zero representation of the coefficient law.

The theorem controls precisely \(N^{-2}\log\mathcal I_N(a)\). The scalar Casimir shift and the zero-tilt normalizing coefficient sum are included in [positive Casimir tilt](casimir-positive-tilt.md#cylinder-formula), which converts (3) into the actual full-sequence physical generating-function limit. Neither the smooth-trial argument nor the truncation argument changes those prefactors. The kernel is positive-integrand data throughout; no replacement by an absolute value of an interacting BFSS fermion trace has been made.
