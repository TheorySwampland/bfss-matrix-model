# Bosonic heat review

This independent audit read [bosonic-heat-bound.md](bosonic-heat-bound.md) in full, including its moving-secant estimate and asymptotic coefficient statement. The repository instruction, [entry](../ENTRY.md), and [complete problem](../input/problem.md) were read. The scalar heat-trace estimate and its BFSS consequences pass without a mathematical correction. A delegated audit separately checked the pair integral, including its trace-hyperplane measure and Weyl constant. The independent derivation below also checks the scope of the conclusions.

Write $d=N^2-1$, $p=N(N-1)/2$, and $n=9d$. All Lebesgue measures use orthonormal Hilbert--Schmidt coordinates, as in the problem. Constants denoted by $C$ are independent of $N\ge2$ and the positive heat time.

## Frozen oscillator comparison

Let $T_I=P_I^2/(2N)$ and $V_{IJ}=N\|[X_I,X_J]\|_{\rm HS}^2/2$ for $I<J$, so $T=\sum_I T_I$ and $V=\sum_{I<J}V_{IJ}$. Freeze $X_I$ and put

\[
L_I=\sum_{J\ne I}T_J+\sum_{J\ne I}V_{IJ}.
\]

For each other matrix, the two real root coordinates have frequency $|\lambda_a(X_I)-\lambda_b(X_I)|$. The Cartan kinetic directions have nonnegative energy. Thus, as a direct-integral form inequality,

\[
L_I\ge8\sum_{a<b}|\lambda_a(X_I)-\lambda_b(X_I)|.
\]

Since $\sum_I L_I=8T+2V$, positivity of $V$ gives

\[
T+V\ge\frac T2+\frac V2+
\frac12\sum_I\sum_{a<b}|\lambda_a(X_I)-\lambda_b(X_I)|.
\]

Trace removal is essential for the last step. For traceless eigenvalues,

\[
2\sum_{a<b}|\lambda_a-\lambda_b|
\ge\sum_a\left|\sum_b(\lambda_a-\lambda_b)\right|
=N\sum_a|\lambda_a|.
\]

Consequently the proposed form bound

\[
H_b=T+V\ge\frac T2+\frac V2+
\frac N4\sum_{I=1}^9\operatorname{Tr}|X_I|
\tag{1}
\]

is valid on the full scalar Hilbert space. Diagonalization in this argument does not discard derivatives: $L_I$ has no derivative in the frozen variable. No minimum gap is assumed.

## Pair integral normalization

For fixed $c>0$ and every $q>0$, consider

\[
I_N(c,q)=\int dA\,dB\,
e^{-cN(\operatorname{Tr}|A|+\operatorname{Tr}|B|)-qN\|[A,B]\|_{\rm HS}^2}.
\]

Use unordered eigenvalues, probability Haar measure, and Euclidean measure $d\sigma$ on $\sum_i a_i=0$. The exact Weyl constant is

\[
C_N^{\rm Weyl}=\frac{(2\pi)^p}{\prod_{j=1}^N j!}.
\tag{2}
\]

It follows by comparing the full matrix and eigenvalue Gaussian integrals. Removing the orthonormal trace coordinate $\operatorname{Tr}A/\sqrt N$ leaves the same constant; no extra power of $N$ appears.

In the eigenbasis of $A$, write $B_{ij}=(x_{ij}+iy_{ij})/\sqrt2$. Then

\[
\|[A,B]\|_{\rm HS}^2
=\sum_{i<j}(a_i-a_j)^2(x_{ij}^2+y_{ij}^2).
\]

Pinching gives $\operatorname{Tr}|B|\ge\sum_i|B_{ii}|$. For distinct eigenvalues, each off-diagonal Gaussian integral is $\pi/[qN(a_i-a_j)^2]$, cancelling the squared Vandermonde exactly. The collision set has zero eigenvalue measure. Tonelli's theorem therefore yields

\[
I_N(c,q)\le C_N^{\rm Weyl}
\left(\frac\pi{qN}\right)^p J_N(cN)^2,
\qquad
J_N(t)=\int_{\sum_i a_i=0}e^{-t\sum_i|a_i|}\,d\sigma(a).
\tag{3}
\]

Eliminating $a_N$ gives the metric factor $\sqrt N$ and the useful bound

\[
J_N(t)\le\sqrt N(2/t)^{N-1}.
\]

The elementary factorial bound $\prod_{j=1}^N j!\ge e^{-N^2}N^p$ then gives

\[
I_N(c,q)\le e^{N^2}(2\pi^2)^p(2/c)^{2(N-1)}
q^{-p}N^{-N^2-N+3}
\le e^{C_cN^2}N^{-d}q^{-p}.
\tag{4}
\]

For example, $C_c=1+\tfrac12\log(2\pi^2)+\max\{0,\log(2/c)\}$ suffices. This proves the needed bound for every $q>0$, not just in one asymptotic regime. There is no hidden $N^2\log N$ loss.

The source note uses the weaker Euclidean radial estimate $J_N(cN)\le C_c^{N-1}N^{-(N-1)/2}$ instead of the displayed trace-hyperplane estimate. That estimate also passes: the sphere integral is $2\pi^{r/2}\Gamma(r)/[\Gamma(r/2)(cN)^r]$, where $r=N-1$, and the gamma ratio is at most $C^rr^{r/2}$. Its two factors still supply exactly the $N^{-r}$ needed in (4).

## Cycle and heat trace

Retain the nine edges of a cycle in the nonnegative quartic potential. With

\[
K(A,B)=e^{-cN(\operatorname{Tr}|A|+\operatorname{Tr}|B|)/2-qN\|[A,B]\|_{\rm HS}^2},
\]

the cycle integral is $\operatorname{Tr}K^9$ and $\|K\|_{\rm HS}^2=I_N(c,2q)$. Pointwise positivity of the kernel is not an assertion that its operator is positive. Nevertheless,

\[
0\le\operatorname{Tr}K^9\le\|K\|_{\rm HS}^9.
\tag{5}
\]

One rigorous justification uses the Hilbert--Schmidt pairing of $K^4$ and $K^5$. Their nonnegative convolution kernels give the nine-cycle integral by Tonelli; Cauchy--Schwarz and $\|K\|_{\rm op}\le\|K\|_{\rm HS}$ give (5). This avoids any assumption of positive semidefiniteness or an unsupported diagonal trace formula.

The source note's finite symmetric matrix approximation is independently valid: on a compact ball its weighted cycle sums are ordinary Riemann sums, and its finite spectral inequality does not require nonnegative eigenvalues. Increasing the ball then uses monotone convergence for the nonnegative integrands.

Apply Golden--Thompson to (1). The free kernel for $T/2$ is $(N/(\pi s))^{n/2}$. Under $X=s^{-1}Y$, the measure contributes $s^{-n}$, the linear potential becomes $N\sum_I\operatorname{Tr}|Y_I|/4$, and each retained edge has coefficient $qN$ with $q=s^{-3}/4$. Equations (4)--(5) cancel the complete $N^{n/2}$ factor. The remaining power is

\[
-\frac{3n}{2}+\frac{27p}{2}
=-\frac{27}{4}(N^2+N-2).
\]

Thus, for every $N\ge2$ and $s>0$,

\[
\boxed{\operatorname{Tr}_{\rm scalar}e^{-sH_b}
\le e^{CN^2}s^{-\kappa_N},\qquad
\kappa_N=\frac{27}{4}(N^2+N-2).}
\tag{6}
\]

All constants absorbed above are exponential in at most $N^2$ and independent of $s$. No interchange of a rank limit and a heat-time limit is used.

## BFSS consequence

The previously verified singlet interpolation and min-max comparison give

\[
p_{N,m}(\beta)\le C+
\frac d{N^2}\left(8\log2+\frac{32\beta\delta^2}{m^2}\right)
-a_N\log(\beta\delta),\qquad
a_N=\frac{\kappa_N}{N^2},\quad0<\delta\le1.
\tag{7}
\]

The full scalar heat trace enters only after this singlet form comparison; no nonsinglet supersymmetric positivity is required. The coefficient obeys

\[
\sup_{N\ge2}a_N=\frac{243}{32}\quad(N=4),
\qquad \lim_{N\to\infty}a_N=\frac{27}{4}.
\]

The stronger moving-secant consequence proposed by the parent agent also checks. Put $\ell=\log(1/m)\ge2$, $\theta=1/\ell$, and $\alpha=\theta\beta$. At fixed $t=1/\beta$, the choice $\delta=m/\sqrt\alpha$ is admissible for all sufficiently small $m$, uniformly in rank. Equation (7) gives

\[
p_{N,m}(\alpha)\le C+8\log2+32+
a_N\ell+\frac{a_N}{2}\log(\ell t).
\]

Using $p_{N,m}(\beta)\ge-\beta g_N(m)$ and the backward convex secant yields

\[
E_{N,m}(t)\le
\frac{t}{1-1/\ell}\left[C+8\log2+32+a_N\ell+
\frac{a_N}{2}\log(\ell t)\right]
+\frac{g_N(m)}{1-1/\ell}.
\]

The proved uniform vacuum estimate, or simply its bounded Gaussian upper estimate, controls the last term. Expanding the prefactor gives

\[
\boxed{E_{N,m}(t)\le
a_Nt\left[\ell+\frac12\log\ell\right]+O_t(1),}
\tag{8}
\]

with a remainder uniform in $N$. Taking the rank limsup at fixed mass replaces $a_N$ by $27/4$. No pressure limit or energy limit is assumed in this argument.

The source note obtains the same estimate from the optimized pressure bound and the elementary Gaussian ground-energy bound. Its admissibility condition $m\le(8/3)\sqrt{\beta/\ell}$ holds for all sufficiently small mass at fixed temperature. Its equations (24)--(25) correctly retain the explicit $\log\log(1/m)$ term: it cannot be absorbed into an additive $O_t(1)$ at the exact leading coefficient. Dividing by $\log(1/m)$ gives the asserted coefficients $243t/32$ for the all-rank supremum and $27t/4$ for the rank-first limsup.

## Scope

The direct heat estimate makes the improved BFSS logarithmic upper bound unconditional. It bypasses the missing rank-uniform bound on the static integral $A_N$ in [thermal-infrared-bound.md](thermal-infrared-bound.md); it does not prove that static bound. Indeed, at fixed rank the exponent in (6) exceeds $27d/4$ by $27(N-1)/4$, so sending $s\downarrow0$ does not recover a finite bound on $A_N$ from (6).

The new result still permits logarithmic thermal-energy growth as the regulator is removed. It establishes neither mass-uniform boundedness nor a full-sequence planar thermal limit, and it does not identify the low-temperature exponent or coefficient.
