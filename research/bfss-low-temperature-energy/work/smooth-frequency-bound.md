# Vanishing regulated vacuum bound

An explicit smooth-frequency singlet state proves that the regulated ground-energy density tends to zero with the scalar mass, uniformly in matrix rank. In the prescribed rank-first order it gives a stronger \(O(m\log(1/m))\) upper bound. These are variational results for the original, unshifted Hamiltonian. They do not assert existence of its fixed-mass planar ground-energy limit or any of the requested thermal limits.

Write

\[
g_N(m)=\frac1{N^2}\inf\sigma(H_{N,m}|_{\rm singlet}),
\qquad
g_+(m)=\limsup_{N\to\infty}g_N(m),
\quad
g_-(m)=\liminf_{N\to\infty}g_N(m).
\tag{1}
\]

The exact trial state and energy identity are proved in [smooth-frequency-trial.md](smooth-frequency-trial.md). Its inverse-gap expectations are controlled in [inverse-gap-bound.md](inverse-gap-bound.md). Independent review of the construction and limit passage is recorded in [smooth-frequency-review.md](smooth-frequency-review.md).

## Energy reduction

Let \(L,a>0\). The distinguished matrix \(X=X_1\) has traceless Gaussian density proportional to \(e^{-N\operatorname{Tr}X^2/L^2}\). The other eight matrices have conditional oscillator precision \(N\Omega_X\), where

\[
D_X=i\bigl(i[X,\cdot]\bigr),
\qquad
\Omega_X=(D_X^2+a^2)^{1/2},
\qquad R_X=\Omega_X^{-1}.
\tag{2}
\]

A matching pure fermion covariance is

\[
Q_a(X)=iJ\otimes aR_X-\Gamma^1\otimes D_XR_X,
\qquad J=\Gamma^1\Gamma^2.
\tag{3}
\]

This covariance has a globally normalized smooth vector representative. All conditional factors have unit norm, so they leave the stated Gaussian \(X\)-marginal unchanged. The complete state is a singlet and belongs to the original Hamiltonian form domain.

For eigenvalues \(\lambda_i\) of \(X\), set

\[
r_{ij}=\bigl((\lambda_i-\lambda_j)^2+a^2\bigr)^{-1/2},
\qquad s_i=\sum_jr_{ij},
\qquad \mathcal B(X)=\sum_i s_i^2-\frac N{a^2}.
\tag{4}
\]

The exact variational energy is

\[
\boxed{
\langle H_{N,m}\rangle_{L,a}
=\frac{N^2-1}{4}(L^{-2}+m^2L^2)
+2(a^2+m^2)\mathbb E_L\operatorname{Tr}_{\rm ad}R_X
+\frac8N\mathbb E_L\mathcal B(X).
}
\tag{5}
\]

The coefficient \(8\) includes both the transverse quartic interaction and the derivative energy of the conditional state. In particular, (5) retains changes in eigenvectors and small eigenvalue gaps. No Born–Oppenheimer remainder has been discarded.

## Bound at every rank

Define

\[
C=\frac e{\sqrt{2\pi}},
\qquad B(a,L)=\frac{2C}{L}
\operatorname{arsinh}\left(\frac{L}{2Ca}\right).
\tag{6}
\]

The finite-rank Gaussian estimates in [inverse-gap-bound.md](inverse-gap-bound.md) imply

\[
\frac1{N^2}\mathbb E_L\operatorname{Tr}_{\rm ad}R_X
\le B(a,L)+\frac{N-1}{N^2a},
\tag{7}
\]

\[
\frac1{N^3}\mathbb E_L\mathcal B(X)
\le B(a,L)^2+\frac{2B(a,L)}{Na}
+\frac{\pi C}{NaL}.
\tag{8}
\]

For (7), the omitted scalar identity mode subtracts \(1/(aN^2)\) from the full pair sum. For (8), the repeated triple \(i=j=k\) contributes \(1/(N^2a^2)\), which cancels exactly against the subtraction in \(\mathcal B/N^3\). This cancellation matters when parameters vary with mass.

Combining (5)–(8) and the variational principle proves

\[
\begin{aligned}
0\le g_N(m)\le{}&
\frac{1-N^{-2}}4(L^{-2}+m^2L^2)\\
&+2(a^2+m^2)\left[B(a,L)+\frac{N-1}{N^2a}\right]\\
&+8\left[B(a,L)^2+\frac{2B(a,L)}{Na}
+\frac{\pi C}{NaL}\right].
\end{aligned}
\tag{9}
\]

The lower inequality follows from the previously checked supersymmetry and positivity of the scalar regulator. Since \((N-1)/N^2\le1/4\) and \(1/N\le1/2\) for \(N\ge2\), (9) gives the explicit bound independent of rank

\[
\begin{aligned}
\sup_{N\ge2}g_N(m)\le{}&
\frac14(L^{-2}+m^2L^2)
+2(a^2+m^2)B(a,L)+\frac{a^2+m^2}{2a}\\
&+8B(a,L)^2+\frac{8B(a,L)}a
+\frac{4\pi C}{aL}.
\end{aligned}
\tag{10}
\]

For \(0<m\le e^{-1}\), choose

\[
L=m^{-4/5},\qquad a=L^{-1/2}=m^{2/5}.
\tag{11}
\]

Then \(B(a,L)=O(m^{4/5}\log(1/m))\). Every term in (10) is at most \(O(m^{2/5}\log(1/m))\); for example \(B/a=O(m^{2/5}\log(1/m))\), \(1/(aL)=m^{2/5}\), and \(m^2L^2=m^{2/5}\). Thus

\[
\boxed{
0\le\sup_{N\ge2}g_N(m)
\le96\,m^{2/5}\log(1/m),
\qquad
\lim_{m\downarrow0}\sup_{N\ge2}g_N(m)=0.
}
\tag{12}
\]

For the displayed explicit constant, \(B(a,L)\le4m^{4/5}\ell\) on the stated interval, where \(\ell=\log(1/m)\). Using \(m^{6/5}\le1/3\), \(\ell m^{6/5}\le1/3\), and \(\pi C<3.5\), the six terms of (10), divided by \(m^{2/5}\ell\), are at most \(1/2,16/3,1,128/3,32,14\). Their sum is \(95.5<96\). The [independent review](smooth-frequency-review.md#uniform-mass-removal) records the elementary inequalities in detail. No exchange of limits was used to prove (12).

## Sharper planar envelope

For fixed \(a,L>0\), the Gaussian empirical measure converges to the semicircle density

\[
\rho_L(x)=\frac1{\pi L^2}\sqrt{2L^2-x^2}
\,\mathbf1_{|x|\le\sqrt2L}.
\tag{13}
\]

The kernels in (4) are bounded and continuous at fixed \(a\), so their pair and triple averages have full-sequence expectation limits. In particular, with

\[
b(a,L)=\frac{2\sqrt2}{\pi L}
\operatorname{arsinh}\left(\frac{\sqrt2L}{a}\right),
\tag{14}
\]

the two normalized averages in (5) have limiting upper bounds \(b(a,L)\) and \(b(a,L)^2\). Therefore

\[
\boxed{
0\le g_-(m)\le g_+(m)
\le\frac14(L^{-2}+m^2L^2)
+2(a^2+m^2)b(a,L)+8b(a,L)^2.
}
\tag{15}
\]

Here \(a,L\) are chosen independently of \(N\). They may depend on \(m\), because the limit in (15) is taken at that fixed mass. The Gaussian limits used to prove (15) do not prove convergence of the interacting ground-energy sequence.

To extract a simple small-mass rate, put \(\ell=\log(1/m)\) and choose

\[
L^2=\frac{\kappa\ell}{m},\qquad a=L^{-1/2},\qquad \kappa>0.
\tag{16}
\]

Then \(\log L/\ell\to1/2\), and

\[
\frac{\operatorname{arsinh}(\sqrt2L/a)}\ell\longrightarrow\frac34.
\]

The envelope term in (15), divided by \(m\ell\), tends to \(\kappa/4\). The term \(2(a^2+m^2)b\) is \(o(m\ell)\), and \(8b^2/(m\ell)\to36/(\pi^2\kappa)\). Minimizing this explicit upper envelope at \(\kappa=12/\pi\) gives

\[
\boxed{
\limsup_{m\downarrow0}
\frac{g_+(m)}{m\log(1/m)}\le\frac6\pi.
}
\tag{17}
\]

This is an upper-bound coefficient for one trial family, not an asymptotic equality for the vacuum energy. Together with the existing [vacuum floor](vacuum-floor.md), the proved planar envelopes satisfy

\[
c_*m^2\le g_-(m)\le g_+(m)
\le\left(\frac6\pi+o(1)\right)m\log(1/m),
\qquad c_*=16\sqrt{30}-\frac{173}{2}.
\tag{18}
\]

In particular both envelopes tend to zero. No fixed-positive-mass equality \(g_-=g_+\) is required or asserted.

## Thermal implication and remaining gap

For the original normalized pressure \(p_{N,m}(\beta)=N^{-2}\log\operatorname{Tr}_{\rm singlet}e^{-\beta H_{N,m}}\), the ground-state term gives

\[
p_{N,m}(\beta)\ge-\beta g_N(m).
\tag{19}
\]

Thus (12) also proves, for each fixed \(\beta>0\),

\[
\liminf_{m\downarrow0}\inf_{N\ge2}p_{N,m}(\beta)\ge0.
\tag{20}
\]

This is a lower bound only. It controls neither the upper pressure nor its temperature derivative. The trial supplies one low-energy singlet vector at each rank; it does not supply exponentially many states near zero energy. Consequently the requested full-sequence planar thermal energy, finite thermal mass removal, and the \(14/5\) law with its exact coefficient remain unresolved. The new result removes the possible obstruction of a positive vacuum-energy density persisting after mass removal.
