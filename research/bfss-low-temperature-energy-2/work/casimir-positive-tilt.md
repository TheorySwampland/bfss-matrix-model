# Positive Casimir tilt

The actual maximally mixed fermion-singlet trace has a full-sequence limit for every finite positive intermediate-Casimir source:
\[
\boxed{
h_N^+(a):=\frac1{N^2}\log\left\langle e^{aC_+/N}\right\rangle_s
\longrightarrow h^+(a),\qquad a\ge0.
}
\tag{1}
\]
Convergence is uniform on every bounded source interval. The proof uses an exact nonnegative Gaussian–Fourier integral on a cylinder. It does not continue the negative-heat formula to a region where its stochastic proof no longer applies.

The [entry](../ENTRY.md) was reread in full. The exact finite-rank coefficient law comes from [fermion Casimir character](fermion-casimir-character.md); the positive integral's complete mean-field proof is given in [positive-tilt variational limit](casimir-positive-tilt-variational.md). The deductions await independent review.

The result concerns the intermediate gauge Casimir \(C_+\). On fermion singlets, the one-direction Yukawa square is \(C_1=4C_+\), so (1) also gives that positive reference pressure after rescaling the source. The full nine-direction square \(S_9\) has a known variance relation to \(C_+\), but no equality of their full spectral distributions is asserted.

## Cylinder formula

Let \(\mathbb T=\mathbb R/(2\pi\mathbb Z)\), let \(\lambda(d\theta)=d\theta/(2\pi)\), and write \(z=(x,\theta)\in\mathbb R\times\mathbb T\). Define the pair kernel
\[
\begin{aligned}
L(z,z')
={}&\log\left|2\sinh\frac{x-x'+i(\theta-\theta')}{2}\right|^2\\
&+8\log\left|2\cosh\frac{x-x'+i(\theta-\theta')}{2}\right|^2.
\end{aligned}
\tag{2}
\]
Equivalently,
\[
\begin{aligned}
L(z,z')
={}&\log[2(\cosh(x-x')-\cos(\theta-\theta'))]\\
&+8\log[2(\cosh(x-x')+\cos(\theta-\theta'))].
\end{aligned}
\tag{3}
\]
It has logarithmic negative singularities at coincidence and antipodal coincidence, and grows at most linearly with the real-coordinate difference.

For \(a>0\), define the finite positive integral
\[
\begin{aligned}
I_N(a)
={}&\left(\frac{N}{\pi a}\right)^{N/2}
\int_{\mathbb R^N}\int_{\mathbb T^N}
\exp\left[
-\frac Na\sum_i x_i^2
+\sum_{i<j}L((x_i,\theta_i),(x_j,\theta_j))
\right]
\,d\lambda^{\otimes N}(\theta)\,dx,\\
I_N(0)
={}&\int_{\mathbb T^N}
\exp\left[\sum_{i<j}L((0,\theta_i),(0,\theta_j))\right]
d\lambda^{\otimes N}(\theta).
\end{aligned}
\tag{4}
\]
These are labeled integrals, with no factorial. The Gaussian in (4) is normalized. The exact source identity is
\[
\boxed{
\left\langle e^{aC_+/N}\right\rangle_s
=
e^{-a(N^2-1)/12}\frac{I_N(a)}{I_N(0)}.
}
\tag{5}
\]

Here is the finite-rank derivation. Put \(d=N^2-1\), \(m=9(N-1)/2\), and use the coefficient polynomial
\[
\mathcal P_N(z)=\prod_{i<j}(z_i-z_j)(z_i+z_j)^8
=\sum_e a_e z^e.
\tag{6}
\]
Its centered exponent is \(\mu(e)=e-m(1,\ldots,1)\), with \(\sum_i\mu_i=0\). The exact probability law for \(C_+\) is
\[
\mathbb P(C_+=|\mu(e)|^2-|\rho|^2)
=\frac{a_e^2}{\sum_f a_f^2},
\qquad
|\rho|^2=\frac{Nd}{12},
\tag{7}
\]
with coincident values combined.

For \(w_i=x_i+i\theta_i\), the centered analytic polynomial is
\[
\begin{aligned}
\widetilde{\mathcal P}_N(w)
&:=e^{-m\sum_iw_i}\mathcal P_N(e^{w_1},\ldots,e^{w_N})\\
&=\prod_{i<j}
2\sinh\frac{w_i-w_j}{2}
\left(2\cosh\frac{w_i-w_j}{2}\right)^8\\
&=\sum_e a_e e^{\mu(e)\cdot w}.
\end{aligned}
\tag{8}
\]
When the exponents are half-integral, their differences are still integral. Thus ordinary torus Parseval applies to the modulus square:
\[
\int_{\mathbb T^N}
|\widetilde{\mathcal P}_N(x+i\theta)|^2
\,d\lambda^{\otimes N}(\theta)
=\sum_e a_e^2e^{2\mu(e)\cdot x}.
\tag{9}
\]
Under the real Gaussian in (4), each coordinate has variance \(a/(2N)\). Its moment-generating function gives
\[
\left(\frac N{\pi a}\right)^{N/2}
\int_{\mathbb R^N}e^{-N|x|^2/a+2\mu\cdot x}\,dx
=e^{a|\mu|^2/N}.
\tag{10}
\]
Equations (7)–(10) prove (5). The common real translation drops out of the polynomial because \(\sum_i\mu_i=0\); integrating its normalized Gaussian is exactly one. Hence the use of all \(N\) real coordinates introduces no unwanted center factor or approximation.

At \(a=0\), (9) gives \(I_N(0)=\sum_ea_e^2\). If \(M_N\) is the actual fermion-singlet dimension, then
\[
M_N=\frac{2^{8(N-1)}}{N!}I_N(0).
\tag{11}
\]
The factors in (11) have logarithm \(o(N^2)\), so the established static entropy limit is
\[
s_F=\lim_{N\to\infty}\frac1{N^2}\log M_N
=\lim_{N\to\infty}\frac1{N^2}\log I_N(0).
\tag{12}
\]

## Variational limit

For a probability measure \(\nu\) on the cylinder with finite real-coordinate second moment, define
\[
\mathcal F_a(\nu)
=\frac12\iint L(z,z')\,d\nu(z)d\nu(z')
-\frac1a\int x^2\,d\nu(x,\theta),
\qquad a>0.
\tag{13}
\]
The value is \(-\infty\) if the negative logarithmic part is not integrable. The positive part is integrable whenever the second moment is finite.

The [variational proof](casimir-positive-tilt-variational.md) establishes
\[
\lim_{N\to\infty}\frac1{N^2}\log I_N(a)
=\mathcal S(a):=\sup_{\nu}\mathcal F_a(\nu),
\qquad a>0.
\tag{14}
\]
The supremum is finite and attained. Translating the real coordinate leaves the pair energy unchanged and decreases its quadratic moment when centered. Thus maximizers can be taken to satisfy \(\int x\,d\nu=0\), without imposing a finite-\(N\) center constraint.

For clarity, the three steps behind (14) are elementary. First,
\[
L(z,z')\le9|x-x'|+18\log2
\tag{15}
\]
gives quadratic coercivity. Second, truncate the logarithmic kernel from below, retain a small part of the Gaussian confinement as an integrable reference, and bound the remaining empirical energy by its supremum. Tightness and uniform integrability of first moments remove the truncation. Third, compactly truncate a finite-energy trial measure and smooth it in the two real coordinates. The logarithm of the modulus of an analytic function is subharmonic, so radial smoothing raises the pair energy while increasing the quadratic moment by a quantity tending to zero. A product trial measure and Jensen's inequality then give the matching lower bound; their entropy cost is only \(O(N)\).

Combining (5), (12), and (14) gives the promised explicit result:
\[
\boxed{
h^+(a)
=-\frac a{12}-s_F
+\sup_{\nu\in\mathcal P(\mathbb R\times\mathbb T)}
\left[
\frac12\iint L(z,z')\,d\nu(z)d\nu(z')
-\frac1a\int x^2\,d\nu
\right],
\qquad a>0,
}
\tag{16}
\]
with the finite-second-moment convention above. At zero, \(h^+(0)=0\). The representation uses a two-dimensional positive equilibrium problem; it requires no sign choice for individual Fourier coefficients \(a_e\).

## Exact spectral endpoint

The half-fermion character is a scalar multiple of \(\chi_\rho^8\). Write
\[
\chi_\rho^8=\sum_\lambda n_\lambda\chi_\lambda.
\tag{17}
\]
Every occurring highest weight satisfies
\[
8\rho-\lambda=\sum_i k_i\alpha_i,\qquad k_i\ge0,
\tag{18}
\]
because it is a highest weight of \(V_\rho^{\otimes8}\). The Casimir normalization is \(C_2(\lambda)=(\lambda,\lambda+2\rho)\), with roots of squared norm two. Therefore
\[
\begin{aligned}
C_2(8\rho)-C_2(\lambda)
&=(8\rho-\lambda,10\rho+\lambda)\\
&=\sum_i k_i\,[10+(\alpha_i,\lambda)]\ge0.
\end{aligned}
\tag{19}
\]
Dominance of \(\lambda\) makes every bracket positive, so equality requires \(\lambda=8\rho\). That highest weight occurs once: its tensor highest-weight space is the tensor product of eight one-dimensional highest-weight spaces. The exact spectral endpoint is consequently
\[
\boxed{
0\le C_+\le\frac{20}{3}Nd,
\qquad
\max C_+=C_2(8\rho)=80|\rho|^2=\frac{20}{3}Nd.
}
\tag{20}
\]
The zero endpoint also occurs because \(V_\rho\) is self-dual and \(V_\rho^{\otimes8}\) contains an invariant pairing of four pairs.

Let
\[
b_N=\frac{20}{3}(1-N^{-2}),
\qquad
m_N=\frac{16}{15}(1-N^{-2}).
\]
The exact mean \(\langle C_+\rangle_s=(16/15)Nd\), Jensen's inequality, and (20) imply
\[
am_N\le h_N^+(a)\le ab_N,
\qquad
m_N\le(h_N^+)'(a)\le b_N,
\qquad
(h_N^+)''(a)\ge0
\quad(a\ge0).
\tag{21}
\]
The functions are uniformly \(20/3\)-Lipschitz. Pointwise convergence on \(a>0\), together with their common value zero at the origin, therefore proves uniform convergence on every interval \([0,A]\). It also shows that \(h^+\) is convex, nondecreasing, and \(20/3\)-Lipschitz.

At every positive source where \(h^+\) is differentiable, convex convergence gives
\[
\lim_{N\to\infty}
\frac{\langle C_+\rangle_{s,a}}{N^3}
=(h^+)'(a),
\tag{22}
\]
where the expectation is tilted by \(e^{aC_+/N}\). The proof does not establish differentiability at every source or convergence of higher derivatives.

## Large-source slope

The top representation has multiplicity one, so its probability in the intermediate singlet law is \(S_N^{-1}\), where
\[
S_N=\sum_\lambda n_\lambda^2
=\int_{SU(N)}|\chi_\rho(U)|^{16}\,dU.
\]
Since \(\dim V_\rho=2^{N(N-1)/2}\), the character bound and Schur orthogonality give
\[
1\le S_N
\le(\dim V_\rho)^{14}
=2^{7N(N-1)}.
\tag{23}
\]
Thus, with \(s_N=N^{-2}\log S_N\to s_F\),
\[
h_N^+(a)\ge ab_N-s_N,
\qquad
0\le b_N-\frac{h_N^+(a)}a
\le\frac{7\log2}{a},
\qquad a>0.
\tag{24}
\]
Convexity also gives \(h_N'(a)\ge h_N(a)/a\), so the same bound controls \(b_N-(h_N^+)'(a)\). Passing to the rank limit yields
\[
\max\left\{\frac{16a}{15},\,\frac{20a}{3}-s_F\right\}
\le h^+(a)\le\frac{20a}{3},
\qquad
\lim_{a\to\infty}\frac{h^+(a)}a=\frac{20}{3}.
\tag{25}
\]
Both one-sided derivatives have the same large-source limit. The asymptotic intercept is not determined here.

## Scope

The positive-source pressure (16) is a genuine full-sequence result for the actual intermediate-Casimir distribution, and (21) gives locally uniform convergence including zero. In particular, it supplies the positive one-direction effective reference pressure. The [negative-source heat limit](casimir-finite-heat-limit.md) concerns the opposite sign and uses a different representation.

The proof does not establish the full noncommuting nine-direction effective pressure. A variance identity between that operator and \(C_+\) does not identify their finite-source traces. Nor does this result supply a uniform large-mass interacting remainder, the original fixed-mass BFSS rank limit, infrared removal, or the low-temperature energy coefficient.
