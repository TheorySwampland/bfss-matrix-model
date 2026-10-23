# Angular current Dyson remainder

The ordinary current in the exact physical angular Gibbs state has a controlled expansion about the positive angular supercharge square. Its linear term is a radial derivative of the positive-square heat trace. The normalized cubic remainder is bounded by \(C_I\sqrt{\log(e+y)/y}\), uniformly in rank at large normalized radius. The proof bounds each ordered Duhamel product by Schatten Hölder and integrates its endpoint singularities; it never replaces a noncommuting product by a product of thermal means.

The [entry](../ENTRY.md) was read in full, and the style-markdown skill was applied. The angular domains and reflected-square identity are those of [angular square counting transfer](angular-square-counting-transfer.md). The graph estimate and uniform thermal-energy input are recorded in [angular reflection entropy](angular-reflection-entropy.md), using the actual physical angular operator. The new deduction below has not undergone independent review.

## Angular family

Fix a spinor index \(\alpha\), \(N\ge2\), and normalized radius \(y>0\). Suppress \(\alpha\), and put

\[
\eta=\frac1{2N},\qquad
S(y)=iU A(y),\qquad
M(y)=A(y)^2=S(y)^2,
\qquad
V(y)=-\eta S'(y).
\tag{1}
\]

The operator denoted \(V\) in this note is the angular reflection perturbation, not the quartic bosonic potential. The exact physical angular Hamiltonian and current are

\[
B_N(y)=M(y)+V(y),
\qquad
J(y)=\frac12-\frac y\eta S(y).
\tag{2}
\]

Consider the ordinary Gibbs family

\[
H_t=M+tV,\qquad
Z(t)=\operatorname{Tr}_{\mathrm{ang}}e^{-\beta H_t},
\qquad
\rho_t=Z(t)^{-1}e^{-\beta H_t}.
\tag{3}
\]

Here \(U\) is a gauge-invariant angular multiplication unitary, independent of \(y\), and

\[
USU=-S,\qquad UMU=M,\qquad UVU=-V,
\qquad UH_tU=H_{-t}.
\tag{4}
\]

At each fixed \(N,y\), \(M\) is a nonnegative elliptic square on the compact physical angular Hilbert space. The operator \(V\) is a symmetric first-order perturbation with the graph bound below. Thus every real \(H_t\) is self-adjoint, semibounded, and has finite heat traces at positive inverse temperature. All traces retain the original singlet constraint and fermion module.

Define

\[
F(t)=\operatorname{Tr}(\rho_tS),
\qquad
\mathfrak j_t=\frac1{N^2}\operatorname{Tr}(\rho_tJ).
\tag{5}
\]

The result proved below is

\[
\boxed{
\mathfrak j_t
=\frac1{2N^2}
+\frac{ty}{2N^2}\,\partial_y\log Z_M(\beta,y)
+\mathcal R_N(\beta,y,t),
\qquad
|\mathcal R_N(\beta,y,t)|
\le C_I|t|^3\sqrt{\frac{\log(e+y)}y}
}
\tag{6}
\]

for \(y\ge1\), \(\beta\) in a fixed compact positive interval \(I\), and \(|t|\le1\). At \(t=1\), this is the current in the Gibbs state of the full physical angular operator \(B_N(y)\). The precise finite-parameter remainder is given in (27).

## Graph and thermal input

The actual polar algebra gives the stronger graph estimate

\[
\boxed{
\|V\psi\|\le\gamma\|S\psi\|+\delta\|\psi\|,
\qquad
\gamma=\frac2{Ny},
\qquad
\delta=
3\sqrt2\left(\frac{N^2-1}{N^2}\right)^{1/4}y^{-1/2}
+\frac3{2N^2y^2}.
}
\tag{7}
\]

For clarity, this is not inferred solely from a bound on \(|\langle V\rangle|\). In the original radius \(r=\sqrt{2N}\,y\), the actual second polar square implies

\[
\|L\psi\|
\le\|A\psi\|
+\left(\sqrt{f_Nr}+\frac{2c}{r}\right)\|\psi\|,
\quad
c=(2N)^{-1/2},\quad
f_N=\sqrt{32N(N^2-1)}.
\]

Apply the triangle inequality to
\(V=-i\eta U A'\) and \(A'=(-A+3L)/y\). This yields (7), with the displayed constants. In particular, \(V\) has relative \(M\)-bound zero and
\(V^2\preceq2\gamma^2M+2\delta^2\) as a quadratic-form statement.

For fixed \(\beta\), choose

\[
K\ge
\frac{\operatorname{Tr}(M e^{-\beta M/2})}
{\operatorname{Tr}e^{-\beta M/2}},
\qquad
k=\sqrt{K+\frac2\beta},
\qquad
\epsilon=\gamma k+\delta.
\tag{8}
\]

The uniform angular thermal estimate supplies

\[
K\le C_I N^2\ell(y),
\qquad \ell(y)=\log(e+y),
\qquad y\ge1,
\tag{9}
\]

after expanding the compact inverse-temperature interval to include \(\beta/2\). Only the untilted square \(M\) is used in (8)–(9); the argument does not require moments in the family \(H_t\).

## Thermal Schatten estimate

Let \(Z_0=Z_M(\beta,y)\), and let expectation \(\mathbb E_\beta\) refer to the spectral probability measure of \(M\) with density \(Z_0^{-1}e^{-\beta M}\). Monotonicity of the thermal mean energy gives

\[
\log\frac{Z_M(\beta/2,y)}{Z_0}
=\int_{\beta/2}^{\beta}
\langle M\rangle_b\,db
\le\frac{\beta K}{2}.
\]

Consequently,

\[
\mathbb P_\beta(M\ge K+r)
\le e^{-\beta r/2},
\qquad r\ge0.
\tag{10}
\]

For \(q\ge1\), integration of this tail and Minkowski's inequality give

\[
\bigl(\mathbb E_\beta M^q\bigr)^{1/q}
\le K+\frac2\beta\Gamma(q+1)^{1/q}
\le K+\frac{4q}{\beta}.
\tag{11}
\]

The last, deliberately loose bound uses
\(\Gamma(q+1)^{1/q}\le2q\). For \(0<q<1\), concavity gives
\((\mathbb E_\beta M^q)^{1/q}\le\mathbb E_\beta M\le K\).
Thus the small-\(q\) endpoint does not use the gamma-function estimate.

For \(0<s\le\beta\), set \(p=\beta/s\ge1\). Since \(S^2=M\),

\[
\frac{\|S e^{-sM}\|_p}{Z_0^{1/p}}
=\bigl(\mathbb E_\beta M^{p/2}\bigr)^{1/p}
\le\sqrt{K+\frac2s}
\le k\sqrt{\frac\beta s}.
\tag{12}
\]

The graph estimate also gives the necessary one-sided Schatten bound for \(V\). For every \(\lambda>0\), Cauchy–Schwarz in (7) implies

\[
\|V(M+\lambda)^{-1/2}\|
\le\sqrt{\gamma^2+\frac{\delta^2}{\lambda}}.
\tag{13}
\]

Apply the same moment estimate to \(M+\lambda\), then optimize \(\lambda\):

\[
\begin{aligned}
\frac{\|V e^{-sM}\|_p}{Z_0^{1/p}}
&\le
\inf_{\lambda>0}
\sqrt{\left(\gamma^2+\frac{\delta^2}{\lambda}\right)
\left(K+\lambda+\frac2s\right)}\\
&=\gamma\sqrt{K+\frac2s}+\delta
\le\epsilon\sqrt{\frac\beta s}.
\end{aligned}
\tag{14}
\]

The infimum formula also holds by a limit if either coefficient vanishes. Equations (12) and (14) control the ordered products below without assuming that \(V\) commutes with \(M\), or that higher powers of \(V\) are bounded by corresponding powers of \(M\).

## Ordered coefficient

Write

\[
\frac{\operatorname{Tr}(S e^{-\beta H_t})}{Z_0}
=\sum_{n=0}^{\infty}a_nt^n,
\qquad
\frac{Z(t)}{Z_0}
=\sum_{n=0}^{\infty}b_nt^n.
\tag{15}
\]

For \(n\ge0\), the numerator coefficient is the ordered Duhamel integral

\[
a_n=\frac{(-1)^n}{Z_0}
\int_{\Delta_n(\beta)}
\operatorname{Tr}\!\left(
S e^{-s_0M}V e^{-s_1M}\cdots
V e^{-s_nM}\right)\,ds,
\tag{16}
\]

where \(s_i\ge0\), \(\sum_{i=0}^ns_i=\beta\), and \(ds\) is the usual \(n\)-dimensional simplex measure. The partition coefficient has the same expression with the initial \(S\) omitted.

For an interior point of the simplex, use Schatten Hölder with \(p_i=\beta/s_i\), so \(\sum_i p_i^{-1}=1\). The normalization factors in (12)–(14) multiply to \(Z_0\). Therefore

\[
\frac1{Z_0}
\left|\operatorname{Tr}
\left(S e^{-s_0M}V e^{-s_1M}\cdots V e^{-s_nM}\right)\right|
\le
k\epsilon^n\beta^{(n+1)/2}
\prod_{i=0}^ns_i^{-1/2}.
\tag{17}
\]

All endpoint singularities are integrable. The Dirichlet simplex integral gives

\[
\boxed{
|a_n|\le
k(\beta\epsilon)^n
\frac{\pi^{(n+1)/2}}{\Gamma((n+1)/2)}.
}
\tag{18}
\]

For the partition coefficient, the initial factor \(e^{-s_0M}\) has Schatten norm exactly \(Z_0^{s_0/\beta}\), without a singular factor. Hence

\[
\boxed{
|b_n|\le
(\beta\epsilon)^n
\frac{\pi^{n/2}}{\Gamma(1+n/2)}.
}
\tag{19}
\]

These coefficient bounds have infinite radius of convergence. They bound the complete noncommuting traces; no commutation of \(V\) through a heat factor has been used.

Here is one way to justify the expansion and its unbounded insertion. First compress to a finite spectral subspace \(P_\Lambda\) of \(M\), including complete eigenspaces. The projection commutes with \(S\) and \(U\), the graph bound survives compression, and the truncated thermal mean at \(\beta/2\) is at most the full one. Thus (18)–(19) hold uniformly in \(\Lambda\). For positive simplex times, the compressed factors converge in the indicated Schatten classes; (17) and its partition counterpart provide integrable domination. The series therefore converge uniformly for \(t\) in a bounded interval.

The finite spectral subspaces form a core for \(M\) and hence for every real \(H_t\). Min–max gives convergence of the Galerkin eigenvalues and heat traces to those of \(H_t\). The form bound \(M\preceq C_t(H_t+C_t)\), with constants independent of the Galerkin cutoff, also gives a uniform bound on \(\operatorname{Tr}(M e^{-\beta H_t})\). To pass the \(S\) insertion, first cut it at \(M\le R\). Its omitted trace has absolute value at most

\[
\left[\operatorname{Tr}(M e^{-\beta H_t})\right]^{1/2}
\left[\operatorname{Tr}
\bigl(\mathbf1_{\{M>R\}}e^{-\beta H_t}\bigr)\right]^{1/2}
\le\frac{\operatorname{Tr}(M e^{-\beta H_t})}{\sqrt R},
\tag{20}
\]

and the same estimate holds uniformly for the Galerkin operators. This identifies the limiting numerator with the actual trace in (15). Thus neither a bounded-current approximation nor a formal exchange of divergent products is implicit in the expansion.

## Odd quotient and cubic remainder

Equation (4) implies that the numerator in (15) is odd in \(t\), whereas \(Z(t)\) is even. In addition, \(t\mapsto\log Z(t)\) is convex and even, so

\[
Z(t)\ge Z_0\qquad(t\in\mathbb R).
\tag{21}
\]

Put \(x=\pi\beta^2\epsilon^2t^2\). Summing the odd terms of (18) beyond order one and the even terms of (19) beyond order zero gives

\[
\begin{aligned}
\left|
\frac{\operatorname{Tr}(S e^{-\beta H_t})}{Z_0}
-ta_1\right|
&\le\pi\beta k\epsilon |t|\,(e^x-1),\\
\left|\frac{Z(t)}{Z_0}-1\right|
&\le e^x-1.
\end{aligned}
\tag{22}
\]

Since \(S\) commutes with \(M\), the first coefficient is

\[
a_1=-\beta\langle SV\rangle_0,
\qquad
|a_1|\le\beta k\epsilon.
\tag{23}
\]

The last estimate is thermal Cauchy–Schwarz and the graph bound. Divide the first line of (22) by \(Z(t)/Z_0\), use (21), and retain the normalization correction. The result is

\[
\boxed{
|F(t)-ta_1|
\le
2\pi^2\beta^3k\epsilon^3|t|^3
\exp(\pi\beta^2\epsilon^2t^2).
}
\tag{24}
\]

The denominator correction is part of this estimate. No lower bound on a complex partition function is needed.

## Exact radial derivative

At fixed \(N,y\), smooth coefficient dependence and the angular heat trace justify differentiation in \(y\). Since \(M=S^2\) and \(V=-\eta S'\),

\[
\partial_y\log Z_M(\beta,y)
=-\beta\langle SS'+S'S\rangle_0
=-2\beta\langle SS'\rangle_0,
\qquad
a_1=\beta\eta\langle SS'\rangle_0.
\tag{25}
\]

The equality of the two trace orderings follows because \(S\) commutes with \(e^{-\beta M}\), not because \(S\) commutes with \(S'\). Thus

\[
-\frac y\eta a_1
=\frac y2\,\partial_y\log Z_M(\beta,y).
\tag{26}
\]

Combining (2), (5), and (24)–(26) proves the expansion in (6), with the explicit remainder

\[
\boxed{
|\mathcal R_N(\beta,y,t)|
\le
4\pi^2\beta^3\frac yN\,
k\epsilon^3|t|^3
\exp(\pi\beta^2\epsilon^2t^2).
}
\tag{27}
\]

Finally, (7)–(9) imply, uniformly on a compact positive inverse-temperature interval,

\[
\frac kN\le C_I\sqrt{\ell(y)},
\qquad
\epsilon\le
C_I\left(\frac{\sqrt{\ell(y)}}y+\frac1{\sqrt y}\right)
\le\frac{C_I}{\sqrt y},
\qquad y\ge1.
\tag{28}
\]

Substitution in (27), for \(|t|\le1\), gives the rank-uniform bound in (6).

This result reduces the actual angular current at large radius to a radial derivative of the ordinary heat trace of the positive angular square, with a remainder tending to zero after division by \(N^2\). It does not bound that derivative by a Cartan-sized exponent, evaluate the full radial Gibbs average, or establish the massless planar limit. Those steps still require the ordinary angular counting or heat estimate across all commuting strata.
