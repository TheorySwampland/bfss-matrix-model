# Fermion equilibrium limit

The actual singlet angular law has a deterministic full-sequence limit after removing its common rotation. On the event that all angles fit in an open semicircle, cut at the unique gap larger than \(\pi\), center the resulting real lifts \(x_i\), and set

\[
\widehat\mu_N=\frac1N\sum_{i=1}^N\delta_{x_i}.
\]

Set \(\widehat\mu_N=\delta_0\) on the exceptional event. Then there is a unique centered equilibrium measure \(\mu_*\) such that

\[
\boxed{
\widehat\mu_N\longrightarrow\mu_*
\quad\text{in probability in }W_2.
}
\tag{1}
\]

The measure \(\mu_*\) is even, nonatomic, and supported in \([-5/4,5/4]\). Its characterization and the singular-kernel proof of convergence are given below.

The [entry](../ENTRY.md) was read in full. The actual cluster probability and the stronger arc-length tail are established in [fermion angular clustering](fermion-angular-clustering.md). No uniqueness assumption for an unrestricted circle variational problem is used. These deductions have not undergone independent review.

## Centered energy

Define the extended pair potential

\[
V(u)=
\begin{cases}
-\log\!\left[\sin^2(u/2)\cos^{16}(u/2)\right],
&0<|u|<\pi,\\
+\infty,&u=0\text{ or }|u|\ge\pi.
\end{cases}
\tag{2}
\]

It is nonnegative and lower semicontinuous. Let

\[
\mathcal C=
\left\{
\mu\in\mathcal P([-\pi,\pi]):
\int x\,d\mu(x)=0,\quad
\operatorname{diam}(\operatorname{supp}\mu)\le\pi
\right\},
\]

\[
I(\mu)=\frac12\iint V(x-y)\,d\mu(x)d\mu(y).
\tag{3}
\]

The set \(\mathcal C\) is compact in the weak topology, equivalently in \(W_2\) on this bounded interval. The support-diameter condition is closed: two support neighborhoods separated by more than \(\pi\) retain positive mass under sufficiently close weak approximations.

The functional \(I\) is lower semicontinuous. It is finite, for example, on a uniform law in a sufficiently short interval. Thus it attains a finite minimum

\[
I_*=\min_{\mu\in\mathcal C}I(\mu).
\tag{4}
\]

Every finite-energy measure is nonatomic, since an atom would give positive product mass to the infinite diagonal value in (2).

## Quantile convexity and uniqueness

For \(0<u<\pi\),

\[
V''(u)=\frac12\csc^2(u/2)+4\sec^2(u/2)\ge4.
\tag{5}
\]

Let \(Q_\mu,Q_\nu\) be the increasing quantile functions of two finite-energy measures in \(\mathcal C\), and let \(\mu_t\) have quantile

\[
Q_t=(1-t)Q_\mu+tQ_\nu,\qquad 0\le t\le1.
\tag{6}
\]

This measure remains centered and has support diameter at most \(\pi\). For almost every \(s<r\), the two quantile differences \(Q_\mu(r)-Q_\mu(s)\) and \(Q_\nu(r)-Q_\nu(s)\) lie in \((0,\pi)\). Their interpolation therefore stays on the same convex branch of \(V\), without crossing its singularity at zero.

Applying (5) to each such pair gives

\[
\begin{aligned}
I(\mu_t)
\le{}&(1-t)I(\mu)+tI(\nu)\\
&-2t(1-t)
\int_{0<s<r<1}
\left[
(Q_\mu-Q_\nu)(r)-(Q_\mu-Q_\nu)(s)
\right]^2\,ds\,dr.
\end{aligned}
\]

The integral in the last line equals \(W_2(\mu,\nu)^2\), because \(\int_0^1(Q_\mu-Q_\nu)=0\). Hence

\[
\boxed{
I(\mu_t)
\le(1-t)I(\mu)+tI(\nu)
-2t(1-t)W_2(\mu,\nu)^2.
}
\tag{7}
\]

Two distinct minimizers would contradict (7). Write \(\mu_*\) for the unique minimizer. Taking \(\mu=\mu_*\), using minimality, and then letting \(t\downarrow0\), also proves

\[
\boxed{
I(\nu)-I_*\ge2W_2(\nu,\mu_*)^2,
\qquad \nu\in\mathcal C.
}
\tag{8}
\]

The statement is automatic when \(I(\nu)=+\infty\). Reflection \(x\mapsto-x\) preserves both \(\mathcal C\) and \(I\), so uniqueness makes \(\mu_*\) even.

## Conditional chamber law

Let

\[
\mathcal D_N=
\left\{x_1<\cdots<x_N,\quad
\sum_i x_i=0,\quad x_N-x_1<\pi\right\},
\]

\[
H_N(x)=\sum_{i<j}V(x_i-x_j),
\qquad
\mathcal Z_N=
\int_{\mathcal D_N}e^{-H_N(x)}\,d\sigma_N(x),
\tag{9}
\]

where \(d\sigma_N\) is Euclidean volume on the trace-zero hyperplane. The centered, ordered lift of the actual angular law conditioned on clustering is exactly \(e^{-H_N}d\sigma_N/\mathcal Z_N\).

The empirical measure \(L_N(x)=N^{-1}\sum_i\delta_{x_i}\) belongs to \(\mathcal C\). It is atomic, so \(I(L_N)=+\infty\); one must retain the excluded diagonal in the discrete energy. The following truncation argument does so explicitly.

## Upper partition bound

For \(M>0\), set \(V_M=\min\{V,M\}\) and

\[
I_M(\mu)=\frac12\iint V_M(x-y)\,d\mu(x)d\mu(y).
\]

The kernel \(V_M\) is bounded and continuous, including at zero and at \(\pm\pi\). Since \(V_M(0)=M\),

\[
H_N(x)\ge
N^2I_M(L_N(x))-\frac{NM}{2}.
\tag{10}
\]

Also \(\mathcal D_N\subset[-\pi,\pi]^N\cap\{\sum_i x_i=0\}\), and its volume is at most \(\sqrt N(2\pi)^{N-1}\). For a closed set \(A\subset\mathcal C\), (10) gives

\[
\limsup_{N\to\infty}\frac1{N^2}
\log\int_{\{x\in\mathcal D_N:L_N(x)\in A\}}
e^{-H_N(x)}\,d\sigma_N(x)
\le-\inf_{\mu\in A}I_M(\mu).
\tag{11}
\]

Compactness of \(A\), continuity of \(I_M\), and \(I_M\uparrow I\) imply

\[
\lim_{M\to\infty}\inf_A I_M=\inf_A I.
\tag{12}
\]

For example, choose approximate minimizers along \(M\to\infty\), extract a convergent subsequence, and test it against each fixed lower truncation before sending that truncation to infinity. Thus the right side of (11) may be replaced by \(-\inf_A I\).

## Bounded-density approximation

The lower bound can be proved without smoothing across either logarithmic wall. Fix a centered uniform law \(\sigma\) on \([-a,a]\), with \(0<2a<\pi\). Given any finite-energy \(\mu\in\mathcal C\), define \(\nu_t\) by

\[
Q_{\nu_t}=(1-t)Q_\mu+tQ_\sigma,
\qquad 0<t<1.
\tag{13}
\]

For \(s<r\),

\[
Q_{\nu_t}(r)-Q_{\nu_t}(s)\ge2at(r-s).
\]

Hence \(\nu_t\) is absolutely continuous with density bounded by \(M_t=(2at)^{-1}\). It is centered, and its support has diameter at most \((1-t)\pi+2at<\pi\). Moreover, (7) and lower semicontinuity give

\[
\nu_t\longrightarrow\mu\text{ in }W_2,
\qquad
I(\nu_t)\longrightarrow I(\mu).
\tag{14}
\]

Thus every finite-energy competitor admits bounded-density, strictly subcritical-span approximations with convergent energy.

## Lower partition bound

Take such a bounded density \(\rho\), with law \(\nu\), mean zero, support diameter below \(\pi\), and \(\|\rho\|_\infty=M_\nu<\infty\). Let \(X_1,\ldots,X_N\) be independent samples from \(\nu\), and center them:

\[
Y_i=X_i-\overline X.
\]

The vector \(Y\) lies in the unordered trace-zero chamber. Its density there is, by the orthogonal center decomposition,

\[
g_N(y)=
\sqrt N\int_{\mathbb R}\prod_{i=1}^N\rho(y_i+s)\,ds
\le\sqrt N\,M_\nu^{N-1}.
\tag{15}
\]

The last inequality retains one density factor for integration and bounds the other \(N-1\) factors. Pair differences are unchanged by centering, so

\[
\mathbb E H_N(Y)=N(N-1)I(\nu).
\]

Jensen's inequality with respect to \(g_Nd\sigma_N\), followed by division by the \(N!\) orderings, yields

\[
\boxed{
\mathcal Z_N\ge
\frac{\exp[-N(N-1)I(\nu)]}
{N!\sqrt N\,M_\nu^{N-1}}.
}
\tag{16}
\]

The logarithm of the denominator is \(O(N\log N)\). Apply (16) to the approximations (13) of \(\mu_*\), and then let \(t\downarrow0\). Combining with the upper bound proves

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}\log\mathcal Z_N=-I_*.
}
\tag{17}
\]

The same construction gives the local lower bound. If \(O\subset\mathcal C\) is open and contains \(\nu\), then

\[
p_N:=\mathbb P(L_N(Y)\in O)\longrightarrow1
\]

by the independent-sample law of large numbers and \(\overline X\to0\). Since \(H_N\ge0\), restricting the Jensen argument to this event gives

\[
\int_{\{x\in\mathcal D_N:L_N(x)\in O\}}
e^{-H_N(x)}\,d\sigma_N(x)
\ge
\frac{p_N}{N!\sqrt N\,M_\nu^{N-1}}
\exp\left[-\frac{N(N-1)I(\nu)}{p_N}\right].
\tag{18}
\]

Approximating any finite-energy \(\mu\in O\) by (13) proves the open-set lower bound with \(-\inf_O I\). Together with (11)–(12) and (17), this establishes a full conditional empirical-measure large-deviation principle at speed \(N^2\), with good rate

\[
\mathcal J(\mu)=I(\mu)-I_*,
\qquad \mu\in\mathcal C.
\tag{19}
\]

## Full-sequence concentration

Apply the conditional upper bound to the closed set \(W_2(\mu,\mu_*)\ge\varepsilon\), and use (8). Then

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log
\mathbb P\left(
W_2(L_N,\mu_*)\ge\varepsilon
\mid\mathcal G_N
\right)
\le-2\varepsilon^2.
}
\tag{20}
\]

The actual law has \(\mathbb P(\mathcal G_N^c)=O(e^{-cN})\) by the global clustering theorem. Consequently, for every \(\varepsilon>0\) and \(0<\eta<2\varepsilon^2\), eventually

\[
\mathbb P_{\nu_N}
\left(W_2(\widehat\mu_N,\mu_*)\ge\varepsilon\right)
\le O(e^{-cN})
+\exp[-(2\varepsilon^2-\eta)N^2].
\tag{21}
\]

This proves (1) for the full sequence, with no subsequence choice. The speed-\(N^2\) statement (20) is conditional; (21) transfers it to the actual law using the separate exponential cluster estimate.

The same clustering theorem gives \(\mathbb P(L>5/2)=O(e^{-c'N})\). Measures of support diameter at most \(5/2\) form a closed subset of \(\mathcal C\). Since \(\widehat\mu_N\) converges to the deterministic \(\mu_*\), it follows that

\[
\operatorname{diam}(\operatorname{supp}\mu_*)\le\frac52.
\]

Evenness then gives

\[
\boxed{\operatorname{supp}\mu_*\subset[-5/4,5/4].}
\tag{22}
\]

In particular, every bounded continuous fixed-degree empirical kernel has a deterministic limit obtained by replacing \(\widehat\mu_N\) with \(\mu_*\). Singular observables require their own uniform-integrability argument; the available antipodal moment and tail bounds provide that input for the separately studied Casimir functional.

## Circle normalization

For completeness, let \(Z_N^\circ\) be the labeled circle integral \(\int W_N\,d\lambda^{\otimes N}\) with the unscaled pair factor in (2). The clustered part satisfies the exact center-and-ordering relation

\[
Z_N^\circ\,\mathbb P_{\nu_N}(\mathcal G_N)
=N!\sqrt N\,(2\pi)^{1-N}\mathcal Z_N.
\tag{23}
\]

Here \(\sqrt N\) is the center-coordinate Jacobian, \(2\pi\) is the common-rotation interval, and \(N!\) counts label orderings. Since the cluster probability tends to one, (17) implies

\[
\lim_{N\to\infty}\frac1{N^2}\log Z_N^\circ=-I_*.
\tag{24}
\]

Restoring the factors in Weyl integration and \(\chi_\rho^{16}\) gives the static character entropy

\[
\lim_{N\to\infty}\frac1{N^2}
\log\int_{SU(N)}\chi_\rho(U)^{16}\,dU
=9\log2-I_*.
\tag{25}
\]

The neutral factor in the full fermion singlet dimension has logarithm \(O(N)\), so it has the same normalized entropy limit. No fixed-positive-time heat pressure or interacting BFSS limit is inferred from this static result.
