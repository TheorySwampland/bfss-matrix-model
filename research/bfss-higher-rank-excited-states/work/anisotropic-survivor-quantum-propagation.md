# Quantum propagation along the classical survivor

Date: 2026-10-20. Batch: 069. The unit [ENTRY](../ENTRY.md) was reread in full.

The nonzero classical infinite survivor from [batch 068](anisotropic-critical-return-assembly.md) is an accepted input. This note gives an actual propagation theorem for the scalar quantization of its four-degree-of-freedom classical Hamiltonian. It also gives an exact zero-point-energy obstruction to radial quantum escape at fixed Planck constant in that scalar model.

The model is specified below. It is not identified with an invariant quantum subspace of the BFSS Hamiltonian. Its antisymmetric child coordinate is retained, so the propagation theorem includes the positive normal instability found in the [normal-variation note](anisotropic-survivor-normal-hyperbolicity.md).

## Scalar Hamiltonian

In the constrained classical system, write the two child coordinates as

$$
v=w+z,\qquad d=w-z.
$$

Use canonical coordinates \(q=(e,u,w,z)\) and momenta

$$
p_e=2e',\qquad p_u=4u',\qquad
p_w=4w',\qquad p_z=4z'.
\tag{1}
$$

The exact Hamiltonian of this classical subsystem is

$$
\begin{aligned}
\mathcal H(q,p)
={}&\frac{p_e^2}{4}
+\frac{p_u^2+p_w^2+p_z^2}{8}+V(q),\\
V(q)
={}&u^4+4u^2w^2+4u^2z^2+6e^2u^2
+4(w^2-z^2)^2.
\end{aligned}
\tag{2}
$$

The invariant symmetric-child submanifold is \(z=p_z=0\). The accepted survivor lies there, with a fixed positive energy \(H\). Choose one fixed point on that orbit as time zero, and denote the subsequent full phase-space orbit by \(\zeta_*(t)=(q_*(t),p_*(t))\). This starting point is independent of \(\hbar\).

Define the scalar quantum Hamiltonian on \(L^2(\mathbb R^4)\) by the closed nonnegative quadratic form of

$$
\widehat{\mathcal H}_\hbar
=-\frac{\hbar^2}{4}\partial_e^2
-\frac{\hbar^2}{8}
(\partial_u^2+\partial_w^2+\partial_z^2)+V(e,u,w,z).
\tag{3}
$$

Its Friedrichs realization is selfadjoint and generates a unitary group. Every Gaussian used below lies in its operator domain. No projection onto \(z=0\) is made: such a configuration constraint would not define an \(L^2(\mathbb R^4)\) state.

The normal variational equation along the orbit is

$$
\delta z''=(4w_*^2-2u_*^2)\delta z.
\tag{4}
$$

Let

$$
a_H=(H/4)^{1/4},\qquad
K=K(1/2),\qquad
\lambda_*=
\frac{a_H}{K}
\operatorname{arcosh}
\left(\sqrt2\cosh\frac{\pi\sqrt7}{4}\right)>0.
\tag{5}
$$

The normal-variation theorem proves that the full physical canonical stability matrix

$$
\mathcal F(t)=D\Phi_t(\zeta_*(0))
\tag{6}
$$

satisfies

$$
c e^{\lambda_*t}\le\|\mathcal F(t)\|
\le C e^{\lambda_*t},\qquad t\ge0.
\tag{7}
$$

The upper bound includes the six-dimensional symmetric tangent block. Its fast transverse oscillator is treated in its energy norm, while its radial and limiting child blocks are parabolic. Their Lyapunov exponents are zero. In particular, the increasing coefficient \(3e_*^2\) is not used as a spurious exponential-growth rate in (7).

The [section-linearization note](anisotropic-survivor-section-linearization.md) gives the actual flight clock and radial location:

$$
t_n\asymp\mathcal S_n^{-1},\qquad
e_*(t)=\frac{L_*}{2\pi}\log(2+t)+O(1),
\qquad
L_*=\frac{2a_H\alpha}{\sqrt3}.
\tag{8}
$$

Here \(\alpha=\pi/(2K)\), so the physical child angle has period \(2\pi\). Changing the fixed origin of time only changes the bounded error in (8).

## Gaussian comparison

Let \(\psi_{\hbar,0}\) be a standard normalized coherent state centered at \(\zeta_*(0)\). A fixed positive Gaussian covariance shape could be used instead, with different constants. Let

$$
\psi_\hbar(t)
=\exp(-it\widehat{\mathcal H}_\hbar/\hbar)\psi_{\hbar,0}.
\tag{9}
$$

Taylor-expand the classical Hamiltonian to degree two about the moving center \(\zeta_*(t)\), and Weyl-quantize that real quadratic polynomial. Denote its exact time-dependent unitary evolution of the same initial Gaussian by \(\psi_\hbar^{(2)}(t)\). This state is a normalized Gaussian centered at \(\zeta_*(t)\); its centered canonical covariance is

$$
\Sigma(t)=\frac{\hbar}{2}\mathcal F(t)\mathcal F(t)^T.
\tag{10}
$$

An irrelevant scalar phase has been suppressed. Real quadratic propagation and its use in coherent-state comparison are described in [Robert, §1–2](https://www.math.sciences.univ-nantes.fr/~robert/proc_cimpa.pdf). The error estimate needed here follows directly from the quartic polynomial (2), as shown next; no global bounded-Hessian assumption is imposed on \(V\).

For \(x=q-q_*(t)\), the exact potential Taylor remainder obeys

$$
|R_t(x)|
\le C\bigl[(1+e_*(t))|x|^3+|x|^4\bigr].
\tag{11}
$$

Indeed, third derivatives of the homogeneous quartic \(V\) are linear in the center, and fourth derivatives are constant. The center's \(u,w,z\) coordinates are bounded. There is no kinetic remainder because the kinetic energy is exactly quadratic.

Gaussian moments, (7), and (10) give

$$
\begin{aligned}
\|R_t\psi_\hbar^{(2)}(t)\|
\le C\bigl[
&(1+e_*(t))\hbar^{3/2}e^{3\lambda_*t}\\
&+\hbar^2e^{4\lambda_*t}
\bigr].
\end{aligned}
\tag{12}
$$

Both evolutions are unitary. Applying Duhamel's formula to their difference therefore proves, for every finite \(T\),

$$
\boxed{
\sup_{0\le t\le T}
\|\psi_\hbar(t)-\psi_\hbar^{(2)}(t)\|
\le C\left[
\hbar^{1/2}\bigl(1+\log(2+T)\bigr)e^{3\lambda_*T}
+\hbar e^{4\lambda_*T}
\right].
}
\tag{13}
$$

To obtain (13), integrate (12) after division by \(\hbar\), use (8), and bound the slowly increasing logarithm by its value at \(T\). The constants may depend on the fixed starting orbit and energy, but not on \(T\) or \(\hbar\). This is an estimate for the actual nonlinear scalar evolution (9).

The argument only uses finite-time Gaussian solutions in the domain of (3). For example it can first be applied on a finite interval with a common Schwartz core and then extended by the unitary Duhamel identity. No convergence of a formal infinite wave-packet expansion is required.

The exchange symmetry gives a sharper estimate than (13). Put \(x_s=(\delta e,\delta u,\delta w)\), and let \(R_{{\rm sym},t}\) be the Taylor remainder of \(V(e,u,w,0)\). Since the normal center is exactly \(z=0\), the complete remainder is

$$
\begin{aligned}
R_t(x_s,z)={}&R_{{\rm sym},t}(x_s)
+(8u_*\delta u-16w_*\delta w)z^2\\
&+(4\delta u^2-8\delta w^2)z^2+4z^4.
\end{aligned}
\tag{13a}
$$

There is no pure normal cubic term. The symmetric tangent estimate gives
\(\|\mathcal F_{\rm sym}(t)\|\le C_\varepsilon e^{\varepsilon t}\) for every \(\varepsilon>0\): absorb its square-root spatial prefactor into a slightly larger arbitrarily small exponent. The quadratic Hamiltonian splits into symmetric and normal blocks. The initially standard Gaussian remains a product for these two blocks, with their respective coordinate moment scales bounded by \(C_\varepsilon\sqrt\hbar e^{\varepsilon t}\) and \(C\sqrt\hbar e^{\lambda_*t}\).

Apply these moment bounds to each term of (13a). For \(0<\varepsilon<\lambda_*\), the cubic terms, after division by \(\hbar\), are bounded by
\(C_\varepsilon\sqrt\hbar(1+e_*(t))e^{(2\lambda_*+\varepsilon)t}\). The quartic terms are bounded by \(C_\varepsilon\hbar e^{4\lambda_*t}\). Duhamel's formula therefore strengthens (13) to

$$
\boxed{
\sup_{0\le t\le T}
\|\psi_\hbar(t)-\psi_\hbar^{(2)}(t)\|
\le C_\varepsilon\left[
\hbar^{1/2}(1+\log(2+T))e^{(2\lambda_*+\varepsilon)T}
+\hbar e^{4\lambda_*T}
\right].
}
\tag{13b}
$$

This improvement uses the actual normal parity and the zero exponents of the symmetric block. A bound using only the largest full stability norm would give the weaker cubic exponent in (13).

## Actual logarithmic propagation

Fix

$$
0<c<\frac1{4\lambda_*},\qquad
T_\hbar=c\log(1/\hbar).
\tag{14}
$$

Choose \(0<\varepsilon<\lambda_*\) so that \(c(2\lambda_*+\varepsilon)<1/2\). Then (13b) becomes

$$
\sup_{0\le t\le T_\hbar}
\|\psi_\hbar(t)-\psi_\hbar^{(2)}(t)\|
\le C_\varepsilon\left[
\hbar^{1/2-c(2\lambda_*+\varepsilon)}
(1+\log\log(1/\hbar))
+\hbar^{1-4c\lambda_*}
\right]
=o(1).
\tag{15}
$$

Thus the exact quantum evolution follows the same nonzero classical survivor on this growing physical-time interval. The constant in (14) is a sufficient coefficient for a leading Gaussian approximation. It is not asserted to be the optimal Ehrenfest coefficient.

For any

$$
0<\eta<\frac12-c\lambda_*,
\tag{16}
$$

the Gaussian covariance gives, uniformly on the interval,

$$
\int_{|q-q_*(t)|>\hbar^\eta}
|\psi_\hbar^{(2)}(t,q)|^2\,dq
\le C\hbar^{1-2c\lambda_*-2\eta}.
\tag{17}
$$

The same statement holds for momentum probabilities with the corresponding momentum ball. The norm error in (15) transfers these probability statements to the exact state, with an additional \(o(1)\). Hence the theorem gives actual concentration in shrinking neighborhoods of the escaping orbit, not just convergence of its expected position.

At the terminal time, (8) gives

$$
e_*(T_\hbar)
=\frac{L_*}{2\pi}\log\log(1/\hbar)+O(1).
\tag{18}
$$

There is therefore a fixed constant \(C_0\) such that

$$
\boxed{
\left\|
\mathbf1_{\{e\ge R_\hbar\}}\psi_\hbar(T_\hbar)
\right\|^2\longrightarrow1,\qquad
R_\hbar=
\frac{L_*}{2\pi}\log\log(1/\hbar)-C_0
\longrightarrow+\infty.
}
\tag{19}
$$

The initial coherent state remains centered at the same finite classical point. Its energy is concentrated near \(H\):

$$
\langle\psi_{\hbar,0},
\widehat{\mathcal H}_\hbar\psi_{\hbar,0}\rangle
=H+O(\hbar),\qquad
\|(\widehat{\mathcal H}_\hbar-H)\psi_{\hbar,0}\|
=O(\sqrt\hbar).
\tag{20}
$$

Equation (19) is a joint semiclassical and long-time statement. It does not send time to infinity at a fixed value of \(\hbar\).

The number of critical passages visible at this time is only

$$
n(T_\hbar)
=\frac1{2\pi}\log\log(1/\hbar)+O(1).
\tag{21}
$$

This is much smaller than what a phase-space-volume estimate alone permits. The [Gaussian-budget note](anisotropic-survivor-gaussian-budget.md) explains the normal instability's necessary logarithmic confinement ceiling, including \(\hbar\)-dependent squeezing. That ceiling and (14) agree in their order of physical time, while their constants concern different sufficient and necessary statements.

The term \(\hbar e^{4\lambda_*T}\) in (13b) identifies the remaining approximation budget: the actual potential contains the normal quartic \(4z^4\), whose phase is absent from a single quadratic Gaussian. Approaching the bounded-shape Gaussian width ceiling \(T=(2\lambda_*)^{-1}\log(1/\hbar)+O(1)\) would therefore require a more accurate normal evolution, rather than only replacing the symmetric-section volume bound.

## Exact zero-point obstruction at fixed \(\hbar\)

The scalar model has an additional obstruction which does not require a Gaussian approximation. For every fixed \(e\), the \(u\) oscillator satisfies the operator inequality

$$
-\frac{\hbar^2}{8}\partial_u^2+6e^2u^2
\ge\frac{\sqrt3}{2}\hbar|e|.
\tag{22}
$$

Its mass is four and its angular frequency is \(\sqrt3|e|\). Integrate this fiber inequality over the other coordinates. Every remaining term in the quadratic form (3) is nonnegative, because \(V\) is written as the sum in (2). Therefore

$$
\boxed{
\widehat{\mathcal H}_\hbar
\ge\frac{\sqrt3}{2}\hbar|e|
}
\tag{23}
$$

as a quadratic-form inequality.

If a normalized initial state has finite energy expectation \(E_\hbar\), conservation of that expectation gives the exact all-time bound

$$
\boxed{
\sup_{t\in\mathbb R}
\left\|\mathbf1_{\{|e|\ge R\}}
e^{-it\widehat{\mathcal H}_\hbar/\hbar}\psi_0
\right\|^2
\le\frac{2E_\hbar}{\sqrt3\,\hbar R}.
}
\tag{24}
$$

Thus for each fixed \(\hbar>0\), every such scalar quantum state has a radial probability distribution that is uniformly tight in time. It cannot transport a fixed positive fraction of its norm to arbitrarily large \(|e|\). The exact classical infinite survivor does not invalidate this zero-point bound.

There is no conflict with (19): its radius grows only like \(\log\log(1/\hbar)\), whereas the energy bound allows a semiclassical radial scale of order \(\hbar^{-1}\). Nor does (24) by itself determine the point or continuous spectrum of (3) in all coordinates.

## Consequence for the BFSS question

The new positive result is a genuine finite-time quantum propagation and radial escape statement, (13)–(21), for the explicitly defined scalar Hamiltonian (3). The new negative result is the fixed-\(\hbar\) radial tightness theorem (24) for that same model.

Neither statement is transferred to the BFSS operator. A classical invariant ansatz does not identify a quantum invariant Hilbert space; full transverse bosonic coordinates, the gauge constraint, and the fermionic Yukawa operator are absent from (3). In particular the positivity argument leading to (23) does not survive merely by adding the BFSS Yukawa term: its possible zero-point cancellation has to be treated in the actual operator.

The semiclassical clock should also be distinguished from the clock of the scalar operator at unit Planck constant. Since the potential is homogeneous of degree four, the unitary dilation \(x=\hbar^{-1/3}q\) identifies that operator with \(\hbar^{-4/3}\widehat{\mathcal H}_\hbar\). Under this identification the physical energy is of order \(\hbar^{-4/3}H\), the initial center already recedes by the factor \(\hbar^{-1/3}\), and a time \(T\) in (9) corresponds to unit-Planck time \(\hbar^{1/3}T\). Thus (19) is not a fixed-energy escape theorem for the unit-Planck operator in different notation.

The classical normal instability supplies a concrete additional budget for any attempted full-model packet construction. It does not produce a positive-energy normalizable state. To use this trajectory in the BFSS problem, the next quantum construction would have to retain its full physical normal sector and the fermionic cancellation while controlling transport beyond the elementary scalar comparison.
