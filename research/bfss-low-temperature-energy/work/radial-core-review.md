# Radial core review

This review checks the actual singlet Gibbs reduction in [radial-core-reduction.md](radial-core-reduction.md). The argument passes at fixed \(m>0\), uniformly on a compact inverse-temperature interval \(I\Subset(0,\infty)\), provided the radius parameter \(K\) is chosen once on a slightly larger compact interval. The logarithmic partition-function error is exponentially small at speed \(N^2\); the embedded Gibbs state and normalized energy have exponentially small errors as well. The conclusion concerns the full interacting BFSS operator and all its fermions. It is a spatial Dirichlet restriction, not a tensor-product oscillator truncation, and proves no rank limit.

The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were read. Write \(d=N^2-1\), \(D=9d\), \(r^2=\sum_I\operatorname{Tr}X_I^2\), and \(Z=\operatorname{Tr}_s e^{-\beta H_{N,m}}\).

## Heat-kernel domination

The pointwise bound \(\|F(X)\|\le\sqrt{32Nd}\,r\) gives
\[
V+F+M\ge\frac{Nm^2}{4}r^2-\frac{32d}{m^2}.
\tag{R1}
\]
For the kernel estimate one must use matrix Feynman–Kac or its Trotter approximation, rather than exponentiating an operator-order inequality. Taking the norm of the time-ordered fermion factor and using (R1) along each path gives
\[
\|\mathsf K_H(\beta;x,y)\|
\le e^{32\beta d/m^2}\,
\mathsf K_{\Omega}(\beta;x,y),
\qquad \Omega=\frac{m}{\sqrt2},
\tag{R2}
\]
where the scalar comparison oscillator has mass \(N\), frequency \(\Omega\), and \(D\) real coordinates. The same bound applies to a Dirichlet domain with the killed oscillator kernel; dropping the killing then bounds that kernel by the full oscillator kernel.

Let
\[
q(\beta)=\Omega\tanh(\beta\Omega/2)>0,\qquad
Z_\Omega=[2\sinh(\beta\Omega/2)]^{-D}.
\]
The normalized diagonal oscillator density is
\[
\frac{\mathsf K_\Omega(\beta;x,x)}{Z_\Omega}
=\left(\frac{Nq(\beta)}{\pi}\right)^{D/2}
e^{-Nq(\beta)r^2}.
\tag{R3}
\]
Its exponential moment at \(Nq(\beta)/2\) is \(2^{D/2}\). Therefore
\[
\int_{r^2\ge KN}\mathsf K_\Omega(\beta;x,x)\,dx
\le Z_\Omega\,2^{D/2}e^{-q(\beta)KN^2/2}.
\tag{R4}
\]
This verifies both the factor \(2^{9d/2}\) and the exponent in the proposed tail bound.

The radial indicator commutes with the full singlet projection \(P_s\), and \(P_s\) commutes with the heat operator. For \(A=\mathbf1_{\{r^2\ge KN\}}\),
\[
0\le\operatorname{Tr}(P_sAe^{-\beta H})
\le\operatorname{Tr}(Ae^{-\beta H}).
\tag{R5}
\]
For example, \(P_sAP_s\le A\); sandwich this inequality by the positive heat square root and take its trace. This step does not require \(A\) to commute with \(H\).

The ambient fermion dimension is \(2^{8d}\). The normalized frequency-two bosonic Gaussian times the invariant fermion vacuum is a genuine singlet trial vector with mean energy \(d e_0\), where
\[
e_0=\frac{27}{4}+\frac{9m^2}{8}.
\]
Scalar Jensen on this vector gives \(Z\ge e^{-\beta d e_0}\). Thus (R2)–(R5) imply
\[
\boxed{
\operatorname{Tr}(\rho\,\mathbf1_{\{r^2\ge KN\}})
\le \exp\!\left[dC_0(\beta)-\frac{q(\beta)KN^2}{2}\right],
}
\tag{R6}
\]
\[
C_0(\beta)=8\log2+\frac{32\beta}{m^2}+\beta e_0
+\frac92\log2-9\log[2\sinh(\beta\Omega/2)].
\tag{R7}
\]
No sign assumption on a gauge-twisted fermion trace is used.

## Dirichlet trace and IMS

The ball \(B_K=\{r<\sqrt{2KN}\}\) and exterior \(E_K=\{r>\sqrt{KN}\}\) are invariant under the full gauge action. Their Dirichlet singlet forms are closed restrictions of the original form, with zero extension to the full singlet Hilbert space. They retain the complete fermion space. Zero extension preserves the form energy; an inclusion of the corresponding operator domains is neither needed nor generally true.

Applying (R2) to the exterior Dirichlet kernel, forgetting singlet projection there, and using the same full-trace lower bound yields
\[
\frac{Z_E}{Z}
\le r_N(\beta):=
\exp\!\left[dC_0(\beta)-\frac{q(\beta)KN^2}{2}\right].
\tag{R8}
\]
The right side is the same upper bound as in (R6). This does not identify the exterior Gibbs trace with the position-tail probability.

Choose a Lipschitz angle \(\theta(r)\) which is zero up to \(\sqrt{KN}\), increases linearly to \(\pi/2\) on the interval of length \((\sqrt2-1)\sqrt{KN}\), and is constant thereafter. Put \(\chi_B=\cos\theta\), \(\chi_E=\sin\theta\). These bounded radial multipliers preserve the form domain and have zero boundary trace on their respective Dirichlet domains. The IMS identity is
\[
q_B[\chi_Bu]+q_E[\chi_Eu]
=q_H[u]+\frac1{2N}\int|\theta'(r)|^2|u|^2
\le q_H[u]+\delta_N\|u\|^2,
\]
\[
\boxed{\delta_N=
\frac{\pi^2}{8(\sqrt2-1)^2KN^2}.}
\tag{R9}
\]
Lipschitz cutoffs suffice for this form identity; smoothing and a limit give the same constant if desired. All multiplication potentials cancel exactly under \(\chi_B^2+\chi_E^2=1\).

The map \(u\mapsto(\chi_Bu,\chi_Eu)\) is an isometry into the direct sum of the two Dirichlet spaces. Min–max applied to this map gives
\[
Z\le e^{\beta\delta_N}(Z_B+Z_E),\qquad Z_B\le Z.
\tag{R10}
\]
The second inequality is ordinary min–max under restriction of the form domain. Combining (R8) and (R10), whenever \(e^{\beta\delta_N}r_N<1\), proves
\[
\boxed{
0\le\log Z-\log Z_B
\le\beta\delta_N-\log(1-e^{\beta\delta_N}r_N).
}
\tag{R11}
\]

For uniformity, fix a larger compact interval \(J\Subset(0,\infty)\) whose interior contains \(I\). On \(J\), \(q\) has a positive minimum and \(C_0\) is bounded. A single sufficiently large \(K=K(m,J)\) makes \(r_N\le e^{-\kappa N^2}\) for some \(\kappa>0\), and ensures \(e^{\beta\delta_N}r_N\le1/2\). Therefore
\[
0\le\log Z-\log Z_B\le C_{m,J,K}N^{-2}
\quad(\beta\in J).
\tag{R12}
\]
Keeping this one \(K\) fixed as \(\beta\) varies is essential for the derivative argument below.

## Entropy localization

The actual IMS error has more information than its supremum in (R9). Up to the sphere boundaries, which have zero Lebesgue measure, it is multiplication by
\[
W=\delta_N\mathbf1_{\{\sqrt{KN}<r<\sqrt{2KN}\}}
\le\delta_N\mathbf1_{\{r^2\ge KN\}}.
\tag{R12a}
\]
Let \(t_N=e^{-\kappa N^2}\), choosing the same \(K\) on \(J\) as above, and let
\[
p=\operatorname{Tr}(\chi_E^2\rho),\qquad
\tau_B=\chi_B\rho\chi_B,
\qquad \tau_E=\chi_E\rho\chi_E.
\]
Then \(p\le t_N\), \(\operatorname{Tr}(\rho W)\le\delta_Nt_N\), and the two conditional states \(\sigma_B=\tau_B/(1-p)\), \(\sigma_E=\tau_E/p\) belong to their actual Dirichlet singlet spaces. Zero-weight terms are omitted.

The map \(u\mapsto(\chi_Bu,\chi_Eu)\) is an isometry. Pinching its Gibbs state into the two summands gives \(\tau_B\oplus\tau_E\), with
\[
S(\rho)\le h(p)+(1-p)S(\sigma_B)+pS(\sigma_E)
\le S(\rho)+\log2.
\tag{R12b}
\]
Here \(h(p)=-p\log p-(1-p)\log(1-p)\). The full Gibbs entropy is finite because the full heat trace is finite at \(\beta/2\). The binary-pinching bound thus also gives finite conditional entropies. One rigorous route is to approximate \(\rho\) by normalized spectral truncations, apply the finite-rank entropy-of-mixture inequality, use lower semicontinuity for the upper bound, and then entropy concavity for the lower bound. This is precisely the finite-entropy justification in [the existing localization proof](weighted-tube-gibbs-localization.md#entropy-localization-lemma).

The form-domain assertions above give the exact conditional energy identity
\[
(1-p)\operatorname{Tr}(H_B\sigma_B)
+p\operatorname{Tr}(H_E\sigma_E)
=\operatorname{Tr}(H\rho)+\operatorname{Tr}(\rho W).
\tag{R12c}
\]
The conditional energies are finite since both Dirichlet forms are nonnegative. Applying the Gibbs variational inequality in each conditional space to (R12b)–(R12c) yields
\[
\log Z-\beta\operatorname{Tr}(\rho W)
\le h(p)+(1-p)\log Z_B+p\log Z_E.
\]
Ordinary Dirichlet min–max gives \(Z_E\le Z\). Rearranging, using \(t_N\le1/2\) and the increase of \(h\) on \([0,1/2]\), proves the sharper estimate
\[
\boxed{
0\le\log(Z/Z_B)
\le\frac{h(t_N)+\beta\delta_Nt_N}{1-t_N}
=O_{m,J,K}(N^2e^{-\kappa N^2}).
}
\tag{R12d}
\]
The denominator is valid because \(1-p\ge1-t_N\), and all numerators are nonnegative. This argument uses the actual tail probability for the original Gibbs state; it does not identify a position probability with a local Dirichlet trace. The separate trace estimate (R8) is needed only for the coarse min–max check (R11).

## Gibbs state

Let \(\rho_B=e^{-\beta H_B}/Z_B\), embedded by zero extension. Dirichlet eigenvectors need only belong to the full form domain. For their Gibbs mixture the form-energy identity gives
\[
\operatorname{Tr}(H\rho_B)
:=\operatorname{Tr}(H^{1/2}\rho_BH^{1/2})
=\operatorname{Tr}(H_B\rho_B).
\tag{R13}
\]
Positivity is used here on the full singlet space and its form restriction. The energies and entropies are finite: the Dirichlet heat trace is finite at \(\beta/2\), and \(x e^{-\beta x}\) is bounded by a constant times \(e^{-\beta x/2}\) for \(x\ge0\).

The full Gibbs state is faithful on the singlet Hilbert space. Using \(\log\rho=-\beta H-\log Z\), with its expectation interpreted through (R13), gives the exact identity
\[
\boxed{D(\rho_B\|\rho)=\log(Z/Z_B).}
\tag{R14}
\]
There is no commutation assumption between \(\rho_B\) and \(H\). Quantum Pinsker, with natural logarithms, now implies
\[
\|\rho_B-\rho\|_1
\le\sqrt{2\log(Z/Z_B)}
=O_{m,I,K}(Ne^{-\kappa N^2/2}).
\tag{R15}
\]
An independent audit rederived the form-domain identity and this relative-entropy conclusion.

## Energy

Write \(f(\beta)=\log Z(\beta)\), \(g(\beta)=\log Z_B(\beta)\). These are differentiable convex functions, and their derivatives are minus their respective thermal energies. The already established full Gibbs moment bound gives
\[
f''(\beta)=\operatorname{Var}_\rho(H)\le C_{m,J}N^4.
\tag{R16}
\]
It is enough to use the full variance; no Dirichlet variance estimate is required.

Let \(\epsilon_N=C_{m,J,K}N^2e^{-\kappa N^2}\) denote the bound in (R12d). For \(\beta\in I\), take \(a_N=N^{-1}e^{-\kappa N^2/2}\); for all sufficiently large \(N\), \(\beta\pm a_N\in J\). Convexity sandwiches \(g'(\beta)\) between the two secants of \(g\). Because \(0\le f-g\le\epsilon_N\), replacing a secant of \(g\) by the corresponding secant of \(f\) costs at most \(\epsilon_N/a_N\). Taylor's integral remainder bounds either secant's difference from \(f'(\beta)\) by \((a_N/2)\sup_Jf''\). Hence
\[
|g'(\beta)-f'(\beta)|
\le\frac{\epsilon_N}{a_N}+\frac {a_N}2\sup_J f''
=O_{m,I,K}(N^3e^{-\kappa N^2/2}).
\tag{R17}
\]
Dividing by \(N^2\) yields the claimed uniform \(O(Ne^{-\kappa N^2/2})\) difference of thermal energy densities. This argument does not assume differentiability of a limiting pressure. The same reasoning with the coarse bound (R12) and \(a_N=N^{-3}\) independently gives the weaker \(O(N^{-1})\) energy-density error.

## Weighted row consequence

In the globally injective normal cone of [weighted-tube-gibbs-localization.md](weighted-tube-gibbs-localization.md#mass-comparison), let \(X=C+Y\), with commuting \(C\), normal \(Y\), centered joint eigenvalues \(d_a\), and \(r_*(C)=\max_a\sum_{b\ne a}|d_a-d_b|^{-2}\). If \(r_*(C)\le L\), Cauchy–Schwarz for each row and then summation give
\[
N(N-1)^2\le L\sum_{a\ne b}|d_a-d_b|^2
=2LN|C|^2.
\]
The radial vector \(C\) is tangent to the commuting cone, so the normal vector \(Y\) is orthogonal to it. Consequently \(r^2=|C|^2+|Y|^2\ge(N-1)^2/(2L)\). Substituting this threshold directly into the Gaussian tail proof gives
\[
\Pr_\rho\{X\in\Omega_*:r_*(\pi(X))\le L\}
\le\exp\!\left[dC_0(\beta)
-\frac{q(\beta)N(N-1)^2}{4L}\right].
\tag{R18}
\]
For every positive \(L_N=o(N)\), its logarithm divided by \(N^2\) tends to \(-\infty\). No fermion row condition or small-mass hypothesis is used; the constants retain their dependence on the fixed positive mass.

The constants and the necessary \(K\) may diverge as \(m\downarrow0\). The reduction therefore supplies an actual bounded normalized-radius workspace at each fixed positive mass, with controlled pressure, state, and energy errors. It does not provide an \(N\)-independent operator-norm bound for individual matrices, preserve a tensor-product factorization, or establish convergence of the remaining Dirichlet problem.
