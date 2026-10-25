# Spinor-averaged charged heat

For a frozen separated block configuration, the full charged linear fast operator has a finite ordinary heat trace for almost every real unit spinor. Its logarithm has a rank-defect bound after spinor averaging, even when the internal block matrices do not commute. The proof uses an elementary logarithmic estimate for homogeneous polynomials in a fixed number of variables. It avoids a minimum angular clearance shared by all roots.

The [entry](../ENTRY.md) was read in full, and the style-markdown skill was applied. The coefficient perturbation and exact slice convention are those of [neutral fast oscillator heat](neutral-fast-oscillator-heat.md). The deduction below concerns frozen coefficients. It does not bound a moving-parameter local Dirichlet heat trace, and it has not undergone independent review.

## Logarithm of a homogeneous polynomial

Let \(P\) be a nonzero real homogeneous polynomial of degree \(L\) on \(\mathbb R^{16}\). Fix \(v_0\in S^{15}\) with \(P(v_0)\ne0\), and use normalized sphere measure. Then

\[
\boxed{
\int_{S^{15}}\log|P(v)|\,dv
\ge \log|P(v_0)|-8L.
}
\tag{1}
\]

In particular the logarithm is integrable and \(P\) is nonzero almost everywhere on the sphere. A constant polynomial is immediate; assume \(L\ge1\).

Write

\[
v=\cos\theta\,v_0+\sin\theta\,u,
\qquad u\in S^{14}\subset v_0^\perp.
\]

Homogeneity gives \(|P(-v)|=|P(v)|\), so the two hemispheres have the same integral. On \(0\le\theta<\pi/2\), set \(t=\tan\theta\). Its probability density is

\[
\rho(t)=K\frac{t^{14}}{(1+t^2)^8},
\qquad t\ge0,
\qquad
K=\frac{32768}{3432\pi}<4.
\tag{2}
\]

For each fixed \(u\), the polynomial \(P(v_0+tu)\) has nonzero constant term \(P(v_0)\). Factoring it over \(\mathbb C\) therefore gives

\[
P(v_0+tu)=P(v_0)\prod_{j=1}^{l(u)}(1-t/z_j),
\qquad l(u)\le L,
\qquad z_j\ne0.
\tag{3}
\]

No uniform control of these roots is needed. Let \(T\) have density (2), and let \(z\ne0\) be arbitrary. If \(0<\varepsilon\le1/2\), then

\[
|1-T/z|<\varepsilon
\quad\Longrightarrow\quad
(1-\varepsilon)|z|<T<(1+\varepsilon)|z|.
\]

The allowed real interval has length at most \(2\varepsilon|z|\). Also

\[
\sup_{t\ge0}t\rho(t)
=K\sup_{t\ge0}\frac{t^{15}}{(1+t^2)^8}
\le\frac K2,
\]

because \(t/(1+t^2)\le1/2\) and \(t^{14}/(1+t^2)^7\le1\). Thus

\[
\mathbb P(|1-T/z|<\varepsilon)\le2K\varepsilon,
\qquad 0<\varepsilon\le1/2.
\tag{4}
\]

Integration of this sublevel bound proves

\[
\begin{aligned}
\mathbb E\,[ -\log|1-T/z|]_+
&=\int_0^\infty
\mathbb P(|1-T/z|<e^{-s})\,ds\\
&\le\log2+K.
\end{aligned}
\tag{5}
\]

The positive part is integrable as well: for fixed \(z\), it is bounded by a constant plus \(\log(1+T)\), and \(\rho(t)=O(t^{-2})\) at infinity. The angular scalar satisfies

\[
\mathbb E[-\log\cos\theta]
=\frac{H_7+2\log2}{2}<2.2,
\qquad H_7=\sum_{j=1}^7\frac1j.
\tag{6}
\]

For example, (6) follows by differentiating the beta integral for \(\cos^2\theta\), whose density has parameters \(1/2\) and \(15/2\); the displayed harmonic-number value also follows by repeated integration by parts. Combining homogeneity, (3), (5), and (6) yields

\[
\mathbb E_\theta\log|P(v)|
\ge\log|P(v_0)|
-L\left(2.2+\log2+K\right)
\ge\log|P(v_0)|-8L.
\]

The bound is uniform in \(u\), so it can be integrated over \(S^{14}\). Each one-variable polynomial in (3) has finitely many real zeros, which also proves the almost-everywhere assertion without a separate algebraic zero-set theorem.

## Linear Dirac square

Let \(D\ge1\), let \(\theta_1,\ldots,\theta_{2D}\) be Majoranas with \(\{\theta_a,\theta_b\}=\delta_{ab}\), and let \(\Xi\) be \(2D\) canonical position and momentum operators with

\[
[\Xi_\mu,\Xi_\nu]=i\mathbb J_{\mu\nu}.
\]

For \(v\in S^{15}\), suppose \(C_v\) is a real \(2D\times2D\) matrix depending linearly on \(v\). Define

\[
E_v=\sqrt r\,\theta^{\mathsf T}C_v\Xi,
\qquad r>0.
\tag{7}
\]

Assume the two dimension-independent coefficient conditions

\[
\boxed{
\sup_{v\in S^{15}}\|C_v\|\le K_0,
\qquad
s_{\min}(C_{v_0})\ge\kappa>0
\quad\text{for at least one }v_0.
}
\tag{8}
\]

The nonzero polynomial \(\det C_v\) has degree \(2D\). Equation (1) gives

\[
\boxed{
\int\log|\det C_v|\,dv
\ge2D\log\kappa-16D.
}
\tag{9}
\]

For almost every \(v\), \(C_v\) is invertible. On such a fiber, the exact square is

\[
E_v^2
=\frac r2\Xi^{\mathsf T}G_v\Xi
+\frac{ir}{2}\theta^{\mathsf T}
(C_v\mathbb J C_v^{\mathsf T})\theta,
\qquad G_v=C_v^{\mathsf T}C_v>0.
\tag{10}
\]

The first term is Weyl ordered. The polar factorization \(C_v=O_vG_v^{1/2}\) implies

\[
C_v\mathbb J C_v^{\mathsf T}
=O_v(G_v^{1/2}\mathbb JG_v^{1/2})O_v^{\mathsf T}.
\tag{11}
\]

Therefore the bosonic symplectic frequencies and fermionic frequencies are exactly the same positive numbers \(\omega_{v,1},\ldots,\omega_{v,D}\), with physical frequency \(r\omega_{v,l}\). This is equality of the complete spectra of the two frequency matrices; it is stronger than cancellation of only their ground-energy sums. In particular,

\[
0<\omega_{v,l}\le K_0^2,
\qquad
\prod_{l=1}^D\omega_{v,l}
=\sqrt{\det G_v}=|\det C_v|.
\tag{12}
\]

The ordinary trace over the full charged boson–fermion space is consequently

\[
\boxed{
Z_v(\beta)=\operatorname{Tr}_{\rm full}e^{-\beta E_v^2}
=\prod_{l=1}^D
\coth\!\left(\frac{\beta r\omega_{v,l}}2\right).
}
\tag{13}
\]

No singlet or neutral projection is imposed. The scalar zero-point terms cancel before the trace is estimated. The self-adjoint oscillator realizations in (10) agree with the squares of the linear Dirac closures; this follows on the common analytic Hermite–Clifford core as in the earlier neutral calculation.

If \(\beta r\ge b_0>0\), then

\[
\begin{aligned}
\log\coth\!\left(\frac{\beta r\omega}2\right)
&\le\log\left(1+\frac2{\beta r\omega}\right)\\
&\le\log(K_0^2+2/b_0)-\log\omega,
\qquad 0<\omega\le K_0^2.
\end{aligned}
\]

Using (9) and (12) proves

\[
\boxed{
\int_{S^{15}}\log Z_v(\beta)\,dv
\le D\left[
\log(K_0^2+2/b_0)+16-2\log\kappa
\right].
}
\tag{14}
\]

The constants depend on the fixed spinor dimension, \(K_0\), \(\kappa\), and \(b_0\), but not on \(D\).

## Frozen block application

Consider finitely many separated block pairs, with sizes \(n_i,n_j\), reference vectors \(\lambda_{ij}\), and \(r_{ij}=|\lambda_{ij}|\). For each pair put

\[
D_{ij}=16n_in_j,
\qquad
\Delta=2\sum_{i<j}n_in_j,
\qquad
\sum_{i<j}D_{ij}=8\Delta.
\tag{15}
\]

Use the exact spectral-slice linear fast operator and the canonical coordinate and frequency rescaling from [neutral fast oscillator heat](neutral-fast-oscillator-heat.md#regular-cone-and-internal-block-perturbation). Its coefficient matrix \(C_{v,ij}(b)\) is linear in the real unit spinor \(v\). Under that note's separating-axis condition and relative internal-block condition,

\[
|\lambda_{ij}\cdot e|\ge\sigma r_{ij},
\qquad
\|\delta D_{\mu,ij}\|\le\varepsilon r_{ij},
\tag{16}
\]

its coefficient estimate is uniform in \(v\):

\[
\|C_{v,ij}(b)-C_{v,ij}(c)\|
\le C\varepsilon\sigma^{-2}.
\tag{17}
\]

For each pair separately, choose a unit spinor \(v_{ij}\) whose associated vector \(a(v_{ij})=v_{ij}^{\mathsf T}\Gamma v_{ij}\) is orthogonal to \(\lambda_{ij}\). Such spinors exist by Spin(9) covariance: the vector associated with a reference unit spinor can be rotated to any direction in \(S^8\). At this reference direction the central gauge term is zero, and the scalar-center bosonic quadratic matrix is the identity in the normalized canonical coordinates. Equivalently,

\[
C_{v_{ij},ij}(c)^{\mathsf T}C_{v_{ij},ij}(c)=I.
\tag{18}
\]

For \(C\varepsilon\sigma^{-2}\le1/2\), equations (17)–(18) imply (8) with, for example, \(K_0=2\) and \(\kappa=1/2\). The witness spinor \(v_{ij}\) may depend on the pair; equation (14) integrates over the same sphere for every pair and therefore does not require the witnesses to agree.

Different pair supercharges use disjoint Clifford and oscillator variables and anticommute. For almost every common spinor \(v\), their squared sum has full trace equal to the product of their traces. If \(\beta_0r_{ij}\ge b_0\) for all retained pairs, summing (14) at \(\beta_0\) gives

\[
\boxed{
\int_{S^{15}}
\log\operatorname{Tr}_{\rm full}e^{-\beta_0E_v(b)^2}\,dv
\le C_{b_0}\Delta.
}
\tag{19}
\]

There is consequently at least one common spinor \(v_*\) for which

\[
\boxed{
\operatorname{Tr}_{\rm full}e^{-\beta E_{v_*}(b)^2}
\le e^{C_{b_0}\Delta},
\qquad \beta\ge\beta_0.
}
\tag{20}
\]

The same \(v_*\) works for all those inverse temperatures because each heat trace of the nonnegative square decreases with \(\beta\). The common spinor can be chosen outside every singular-determinant set. This result permits all charged fast sectors at the frozen point and has no factor depending on the number of roots or the worst rootwise angle.

## Transfer boundary

Equations (19)–(20) are frozen-coefficient statements. In particular:

* The estimate controls the average of the logarithm, not the average of the trace. Jensen's inequality does not turn it into an upper bound for \(\int Z_v\,dv\).
* A single favorable spinor is obtained for one entire frozen block configuration. It is not proved to remain favorable uniformly as the internal block coefficients vary throughout a chart.
* Selecting \(v_*(b)\) pointwise would introduce a varying spinor and new derivatives in the slow kinetic operator. No estimate for those derivatives is included here.
* The normal-coordinate remainder, the actual chart metric, and the retained slow dynamics are still required in an ordinary local Dirichlet heat comparison.

The result removes the charged-sector divergence from a frozen fast comparison by selecting the supercharge direction. It does not discard the full physical Gauss constraint, assert tensor-product factorization of the full system, or establish the desired angular heat bound.
