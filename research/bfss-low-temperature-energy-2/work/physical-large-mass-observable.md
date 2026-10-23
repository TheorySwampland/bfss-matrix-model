# Physical large-mass observable

The rank-uniform physical large-mass remainder also controls actual interacting Gibbs expectations. With \(d=N^2-1\), \(g=m^{-3}\), and \(\tau=\beta m\), introduce real sources

\[
H_{N,m}(\xi,\lambda)
\simeq m\left(H_0+\xi\sqrt gF+\lambda gV\right),
\qquad \lambda>0.
\tag{1}
\]

Uniformly over \(N\ge2\), over \(\beta\) in a compact positive interval, over \(\xi\) in a compact real interval, and over \(\lambda\) in a compact subset of \((0,\infty)\),

\[
\boxed{
\begin{aligned}
\frac{\langle V\rangle}{N^2}
&=9\left(1-N^{-2}\right)+o(1),\\
\frac{\langle F\rangle}{\sqrt g\,N^2}
&=-\frac{192}{5}\xi\left(1-N^{-2}\right)+o(1),\\
\frac{\langle N_{\mathrm B}\rangle}{gN^2}
&=\frac{96}{5}\xi^2\left(1-N^{-2}\right)+o(1),
\qquad m\longrightarrow\infty.
\end{aligned}
}
\tag{2}
\]

Every expectation is in the full simultaneous-singlet Gibbs state of (1). In particular the physical model is \(\xi=\lambda=1\). These are limits in the mass parameter uniform in rank; they do not assert a rank limit at fixed mass or an operator-norm concentration estimate for an individual matrix.

The [entry](../ENTRY.md) was reread in full. The proof is a real-source extension of [physical large-mass first remainder](physical-large-mass-first-remainder.md), using exactly the same operator and variational estimates. No new free perturbative coefficient is used. These deductions await independent review.

## Uniform source pressure

Let \(Z_N(\beta,m;\xi,\lambda)\) denote the partition function of (1), and put \(e_0=9d/2\). The source extension is

\[
\boxed{
\log Z_N(\beta,m;\xi,\lambda)
=\log M_N-\beta m e_0
+\frac{\beta d}{m^2}
\left(\frac{96}{5}\xi^2-9\lambda\right)
+o\!\left(\frac{N^2}{m^2}\right).
}
\tag{3}
\]

The remainder is uniform on the compact parameter sets stated above. To verify this extension explicitly, the upper square completion and quartic form inequality become

\[
H_0+\xi\sqrt gF+\lambda gV
\ge e_0+\lambda g(9-\varepsilon)d
+\left(\delta-\frac{17280\lambda g}{\varepsilon}\right)N_{\mathrm B}
-\frac{\xi^2gS}{2N(1-\delta)}.
\tag{4}
\]

The exact charged trace comparison in the preceding note now uses

\[
u=\frac{\tau\xi^2g}{2(1-\delta)},
\qquad
t=\tau\left(\delta-\frac{17280\lambda g}{\varepsilon}\right),
\]

and bounds the trace by the same half-Casimir singlet source \(\mathcal Z_0^+(36u/N)\) times \((1-e^{-t})^{-9d}\). The factor \(\xi^2\) keeps this source nonnegative for every real \(\xi\).

Taking \(\delta=\varepsilon=m^{-1/2}\) makes \(t\ge c\sqrt m\) uniformly on the compact source set for sufficiently large \(m\). The positive-source edge remainder is bounded by

\[
C\xi^2\omega(C\xi^2m^{-2}),
\]

after division by \(\tau gN^2\); it vanishes uniformly, including at \(\xi=0\).

For the lower bound use the physical trial state dressed by \(U_{\xi\sqrt g}\). Its entropy is still \(\log M_N\). The preceding displacement and quartic estimates give

\[
\operatorname{Tr}\rho_{\xi\sqrt g}
\left(H_0+\xi\sqrt gF+\lambda gV\right)
\le e_0+g\left(9\lambda-\frac{96}{5}\xi^2\right)d
+C_Kg^{3/2}d,
\tag{5}
\]

where \(C_K\) depends only on the compact source set. Equations (4)–(5) prove (3), with the entire boson occupation sum retained in the upper bound.

## Source derivative

Define

\[
\Phi_{N,m}(\beta,\xi,\lambda)
=\frac{m^2}{\beta N^2}
\left[\log Z_N(\beta,m;\xi,\lambda)
+\beta m e_0-\log M_N\right].
\tag{6}
\]

For fixed \(\beta,m,N\), this is convex and differentiable in each of \(\xi\) and \(\lambda\), because the Hamiltonian depends affinely on those real sources. The limiting comparison in (3) is the smooth function

\[
\left(1-N^{-2}\right)
\left(\frac{96}{5}\xi^2-9\lambda\right).
\]

Work on a slightly larger compact source set. Uniform function convergence, convex secant inequalities, and uniform continuity of the derivative of this displayed quadratic imply uniform convergence of the corresponding first derivatives on the original set. The exact Gibbs derivative identities are

\[
\partial_\lambda\Phi_{N,m}
=-\frac{\langle V\rangle}{N^2},
\qquad
\partial_\xi\Phi_{N,m}
=-\frac{\langle F\rangle}{\sqrt g\,N^2}.
\tag{7}
\]

They give the first two claims in (2). The condition that the \(\lambda\)-compact set lie inside \((0,\infty)\) permits both secant directions without requiring any unstable negative quartic source.

## Energy and occupation

Convexity in \(\beta\), applied on a slightly larger compact positive interval as in the preceding note, yields

\[
\frac{\langle H_{N,m}(\xi,\lambda)\rangle}{mN^2}
=\frac{e_0}{N^2}
+g\left(9\lambda-\frac{96}{5}\xi^2\right)\frac d{N^2}
+o(g).
\tag{8}
\]

The exact energy decomposition is

\[
\frac{\langle H_{N,m}(\xi,\lambda)\rangle}{m}
=e_0+\langle N_{\mathrm B}\rangle
+\xi\sqrt g\langle F\rangle
+\lambda g\langle V\rangle.
\tag{9}
\]

Insert (7) and its limiting values into (8)–(9). The quartic contribution cancels, leaving

\[
\frac{\langle N_{\mathrm B}\rangle}{gN^2}
=\frac{96}{5}\xi^2\frac d{N^2}+o(1),
\]

which is the third claim in (2). This also includes \(\xi=0\); no division by \(\xi\) is used.

The same pressure and energy bounds imply

\[
S_N(\beta,m;\xi,\lambda)
=\log M_N+o\!\left(\frac{N^2}{m^2}\right),
\tag{10}
\]

uniformly on the stated compact sets, since the first correction in (3) is linear in \(\beta\).

These actual Gibbs estimates can be used as extensive occupation and interaction inputs in subsequent arguments. They do not bound \(\langle\|y_I\|_{\mathrm{op}}^k\rangle\), a positive-coupling connected susceptibility, or any fixed-mass planar limit.
