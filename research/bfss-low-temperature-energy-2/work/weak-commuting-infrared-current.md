# Actual infrared current of the commuting probe

The commuting-valued weak probe does not have an absolutely mass-integrable current at fixed rank. For the actual ordinary \(SU(2)\) Gibbs state,
\[
\mathcal K_{2,\beta,s}(C)\longrightarrow\frac98
\qquad(s\downarrow0,\ \beta>0).
\]
Thus exact commutativity of the selected probe does not cancel the \(1/s\) infrared response. The leading coefficient is temperature independent, and the signed two-temperature current has a convergent improper mass integral at \(N=2\).

More generally, the carried-forward Cartan heat lower bound rules out an absolute integrable envelope for this weak current at every finite rank. These statements preserve the order-of-limits distinction: they do not rule out a rank-first estimate or prove the required planar signed cancellation.

## Actual-state input

Use the actual positive-mass singlet Hamiltonian
\[
H_{N,s}=H_N+sW,\qquad
Z_N(\beta,s)=\operatorname{Tr}_{\rm singlet}e^{-\beta H_{N,s}},
\]
with the original energy zero and \(s=m^2>0\).

Let \(C=C_N(X)\) be the Borel, gauge-equivariant commuting field in [commuting probe reduction](commuting-probe-reduction.md), chosen independently of temperature. Its current is the weak Ward functional from that note, not a potential-current truncation or a replacement Gibbs model. Write
\[
K_N(\beta,s)=\mathcal K_{N,\beta,s}(C).
\]

The [equal-time correction](supercharge-mass-response.md#integrable-equal-time-correction) and commuting-probe estimate give
\[
\frac{\beta}{N^2}\langle W\rangle_{\beta,s}
=\frac{K_N(\beta,s)}s+\eta_N(\beta,s),
\tag{1}
\]
where the possibly signed error satisfies, uniformly in rank and for \(\beta\) in a compact positive interval \(I\),
\[
\begin{aligned}
|\eta_N(\beta,s)|&\le F_I(s),\\
F_I(s)&\le C_I\left[
\ell(s)+s^{-1/2}\ell(s)^{1/2}
+s^{-1+\nu}\ell(s)^{1-\nu}\right],\\
\ell(s)&=\log(e/s),\qquad \nu=\frac1{17496}.
\end{aligned}
\tag{2}
\]
In particular,
\[
F_I\in L^1(0,1),\qquad sF_I(s)\longrightarrow0.
\tag{3}
\]
Explicitly, \(\eta_N\) is the equal-time error plus
\((j_N-K_N)/s\). No differentiability of the Borel field is used.

Two prior results about the *full actual trace* are used under their recorded fixed-rank scope:

* The [SU(2) relative spectral theorem](../../bfss-low-temperature-energy/work/relative-spectral-bound.md) gives
\[
Z_2(\beta,s)=128\,\beta^{-9}s^{-9/2}(1+o(1))
\quad(s\downarrow0)
\tag{4}
\]
for every fixed positive \(\beta\).
* The [fixed-rank Cartan lower theorem](../../bfss-low-temperature-energy/work/fixed-rank-cartesian-infrared.md) gives, for every fixed \(N\ge2\),
\[
\liminf_{s\downarrow0}
s^{9(N-1)/2}Z_N(\beta,s)
\ge\frac{256^{N-1}}{N!\,\beta^{9(N-1)}}>0.
\tag{5}
\]

Neither statement is an exchange of rank and mass limits. Their unchanged geometric proofs are carried forward rather than independently re-audited here.

## Radius derivative from the heat asymptotic

For fixed positive mass the ordinary trace is differentiable in \(s\), and
\[
\partial_s\log Z_N(\beta,s)=-\beta\langle W\rangle_{\beta,s}.
\tag{6}
\]
The logarithm is convex in \(s\): its second derivative is the nonnegative Duhamel variance of \(\beta W\). The finite-mass weighted-domain and moment input used in the Ward identities also justifies these derivatives.

For \(N=2\), set \(f_\beta(s)=\log Z_2(\beta,s)\). Formula (4) gives, for every fixed \(q>1\),
\[
f_\beta(qs)-f_\beta(s)\longrightarrow-\frac92\log q.
\tag{7}
\]
Convex secants imply
\[
\frac{f_\beta(s)-f_\beta(qs)}{q-1}
\le-s f_\beta'(s)
\le\frac{f_\beta(s/q)-f_\beta(s)}{1-1/q}.
\tag{8}
\]
First take \(s\downarrow0\) and then \(q\downarrow1\). Both limiting bounds converge to \(9/2\). Consequently,
\[
\boxed{\lim_{s\downarrow0}s\beta\langle W\rangle_{2,\beta,s}=\frac92.}
\tag{9}
\]
This secant proof avoids differentiating an uncontrolled \(o(1)\) remainder in (4).

Multiplying (1) by \(s\), using \(N^2=4\), (3), and (9), proves
\[
\boxed{
\lim_{s\downarrow0}K_2(\beta,s)=\frac98,\qquad
\frac{K_2(\beta,s)}s=\frac{9+o(1)}{8s}.}
\tag{10}
\]
In particular, \(K_2(\beta,s)\) is positive for all sufficiently small \(s\), even though a general mixed weak Ward functional has no sign a priori. Its absolute integral diverges:
\[
\int_0^\sigma\frac{|K_2(\beta,s)|}{s}\,ds=\infty
\qquad(\sigma>0).
\tag{11}
\]

The value \(9/8\) agrees with the nine free relative Cartan coordinates after division by \(N^2=4\). Here it is deduced from the actual full singlet heat asymptotic and the actual weak-current reduction; no factorization into a free Cartan Gibbs state is assumed.

## Absolute obstruction at every fixed rank

A weaker integrated statement needs only (5), so it holds at every fixed \(N\). Integrating (1) and using (6) gives the exact identity
\[
\int_\varepsilon^\sigma\frac{K_N(\beta,s)}s\,ds
=
\frac{\log Z_N(\beta,\varepsilon)-\log Z_N(\beta,\sigma)}{N^2}
-\int_\varepsilon^\sigma\eta_N(\beta,s)\,ds.
\tag{12}
\]
The last integral has a finite limit by (2). Formula (5) therefore yields
\[
\boxed{
\liminf_{\varepsilon\downarrow0}
\frac1{\log(1/\varepsilon)}
\int_\varepsilon^\sigma\frac{K_N(\beta,s)}s\,ds
\ge\frac{9(N-1)}{2N^2}>0.}
\tag{13}
\]
In particular, the signed integral in (12) diverges to \(+\infty\), and
\[
\int_0^\sigma\frac{|K_N(\beta,s)|}{s}\,ds=\infty
\tag{14}
\]
at every fixed rank.

This does not assert a higher-rank pointwise limit for \(K_N\); the matching heat upper asymptotic is only supplied at \(N=2\). It does show that excluding finitely many small ranks cannot make a rank-uniform *absolute* \(L^1\) envelope possible.

The coefficient in the lower bound (13) is \(O(1/N)\). Therefore this obstruction alone leaves the prescribed rank-first limit entirely open. An estimate that keeps a temperature-independent rank-linear Cartan term, or directly estimates a signed temperature difference, is not excluded.

## Actual signed cancellation at \(N=2\)

Fix \(\beta,\beta_*>0\), and use the same field \(C_2(X)\) at both temperatures. Define
\[
R(s)=\frac14\left[\log Z_2(\beta,s)-\log Z_2(\beta_*,s)\right].
\tag{15}
\]
The actual heat asymptotic gives
\[
R(s)\longrightarrow R(0):=-\frac94\log\frac{\beta}{\beta_*}.
\tag{16}
\]
By (1) and (6),
\[
\frac{K_2(\beta,s)-K_2(\beta_*,s)}s
=-R'(s)-\eta_2(\beta,s)+\eta_2(\beta_*,s).
\tag{17}
\]
Hence the improper integral exists, with the exact endpoint formula
\[
\boxed{
\begin{aligned}
\int_0^\sigma
\frac{K_2(\beta,s)-K_2(\beta_*,s)}s\,ds
={}&R(0)-R(\sigma)\\
&-\int_0^\sigma
\left[\eta_2(\beta,s)-\eta_2(\beta_*,s)\right]\,ds.
\end{aligned}}
\tag{18}
\]
In particular,
\[
\left|
\int_0^\sigma
\frac{K_2(\beta,s)-K_2(\beta_*,s)}s\,ds
\right|
\le |R(\sigma)-R(0)|+2\int_0^\sigma F_I(s)\,ds
\longrightarrow0.
\tag{19}
\]

This is actual Gibbs cancellation without a thin separated cover. It establishes convergence of the signed improper integral at \(N=2\). It does not establish absolute integrability of its integrand: the endpoint heat asymptotic supplies no rate or bounded-variation estimate for \(R(s)\).

## Consequence for the remaining route

The assertion “the probe commutes exactly, therefore its complete current vanishes or has an absolute mass-integrable bound” is false for the actual BFSS Gibbs trace. The weak definition retains the kinetic and geometric contributions, and (10) gives their surviving infrared scale without separating them.

The result does not supply a large-rank joint spectral occupancy estimate or a uniform control of the actual conditional fermion covariance. It also does not justify moving nearest-commuting normality identities through an undefined ordinary commutator. The current is controlled here through the established weak Ward functional.

A viable continuation must preserve the temperature-independent infrared term until the rank limit removes it, or prove the required signed two-temperature cancellation with constants and tails uniform in rank. Equations (13) and (18) distinguish those possibilities from an impossible absolute estimate.
