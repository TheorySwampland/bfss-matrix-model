# SU(2) low-child product resolvent

Date: 2026-10-22. Batch: 076. Status: an actual first-resolvent bound for a low-energy physical SU(2) child tensored with an arbitrary self-adjoint nonnegative spectator, including uniform selected boundaries and a half-Hölder modulus. This is a focused extension of the new spectral-density calculation. The unit [ENTRY](../ENTRY.md) was read in full for this batch. The deduction awaits independent review.

The input is [SU(2) low-energy spectral density](su2-low-energy-spectral-density.md), especially its Hilbert-valued Fourier estimates (15)–(17). The tensor argument below uses those estimates themselves; a general bounded map into a time-\(L^1\) space cannot simply be assumed to have the same Hilbert amplification.

## Product and norm

Let \(H=H_2\) act on the complete physical child Hilbert space \(\mathcal H_2\). Fix
\(0<\delta<1/2\), \(b=2-\delta\), and retain the child spaces
\(\mathcal Y_b=(\mathcal D_{-b})^*\) and
\(\mathcal D_{-b}=\{u:\rho^{-b}u\in D(H^{1/2})\}\), with the physical charge-form norm from the density note.

Let \(A\ge0\) be any self-adjoint operator on a Hilbert space \(\mathcal H_A\). No boundedness, spectral type, or finite multiplicity assumption is imposed. Define the actual uncoupled product by the joint spectral calculus,

$$
\begin{aligned}
K&=H\otimes1+1\otimes A
&&\text{on }\mathcal H_2\widehat\otimes\mathcal H_A,\\
\mathscr Y_b&=\mathcal Y_b\widehat\otimes\mathcal H_A,
&\mathscr D_{-b}&=\mathcal D_{-b}\widehat\otimes\mathcal H_A.
\end{aligned}
\tag{1}
$$

The tensor products are Hilbert tensor products. Their child norms are the vector-valued versions of the original physical form and its dual. The spectator norm is only its Hilbert norm. In particular, \(\mathscr D_{-b}\) imposes neither a spectator charge norm nor a spectator spatial weight.

Choose the same smooth child cutoff as in the density note:
\(\chi\in C_c^\infty([0,1))\), real and equal to one near zero. Let \(0<\varepsilon<\eta\), where \(\eta\) lies below the child positive point-energy gap. Put

$$
Q_\varepsilon=\chi(H/\varepsilon)P\otimes1,
\qquad P=1-\Pi_0\ \text{or}\ P=P_{\mathrm c},
\qquad
W_A(t)=e^{-itK}Q_\varepsilon.
\tag{2}
$$

The two choices of \(P\) agree after this cutoff. \(Q_\varepsilon\) is a smooth spectral cutoff, not a sharp interval projection. Smoothness at its upper edge is used in the time estimate.

The complete child spectral-factor estimate supplies
\(Q_\varepsilon:\mathscr Y_b\to\mathcal H_2\widehat\otimes\mathcal H_A\).
Thus \(W_A(t)f\) is an actual product Hilbert vector for every
\(f\in\mathscr Y_b\), even when \(f\) is initially only a child form source.

## Hilbert amplification

Write \(F_\varepsilon(\lambda)=\mathbf1_{\{\lambda\ge0\}}
\chi(\lambda/\varepsilon)A_2(\lambda)\), where \(A_2\) is the actual child density from the companion note. For finite tensor sums, its Hilbert-valued Fourier integral has integrand
\((F_\varepsilon(\lambda)\otimes1)f\).
The operator norms of \(F_\varepsilon\otimes1\) and
\(F_\varepsilon'\otimes1\) equal the corresponding child norms. Therefore the same Hilbert-valued Plancherel proof, now in \(\mathscr D_{-b}\), gives

$$
\int_{\mathbb R}(1+\varepsilon^2t^2)
\left\|\bigl(e^{-itH}\chi(H/\varepsilon)P\otimes1\bigr)f
\right\|_{\mathscr D_{-b}}^2dt
\le C_{\delta,\chi}\varepsilon^{3-2\delta}
\|f\|_{\mathscr Y_b}^2.
\tag{3}
$$

Density of finite tensor sums extends this estimate to every
\(f\in\mathscr Y_b\), including entangled sources.

The product evolution is
\[
W_A(t)f=(1\otimes e^{-itA})
\bigl(e^{-itH}\chi(H/\varepsilon)P\otimes1\bigr)f.
\]
The first factor is unitary on \(\mathscr D_{-b}\), because it acts only on its unweighted spectator factor. This is a pointwise equality of norms, valid for unbounded \(A\) by its unitary spectral calculus. Consequently

$$
\boxed{
\begin{aligned}
\int_{\mathbb R}(1+\varepsilon^2t^2)
\|W_A(t)f\|_{\mathscr D_{-b}}^2dt
&\le C_{\delta,\chi}\varepsilon^{3-2\delta}
\|f\|_{\mathscr Y_b}^2,\\
\int_{\mathbb R}\|W_A(t)f\|_{\mathscr D_{-b}}dt
&\le C_{\delta,\chi}\varepsilon^{1-\delta}
\|f\|_{\mathscr Y_b}.
\end{aligned}}
\tag{4}
$$

All constants are independent of \(A\), of its spectrum, and of the dimension of \(\mathcal H_A\).

The time moment also controls the tail uniformly in the source:

$$
\boxed{
\int_{|t|>T}\|W_A(t)f\|_{\mathscr D_{-b}}dt
\le C_{\delta,\chi}\varepsilon^{1/2-\delta}T^{-1/2}
\|f\|_{\mathscr Y_b},
\qquad T>0.
}
\tag{5}
$$

This follows by Cauchy–Schwarz with \(t^{-2}\). It is stronger than merely knowing that each fixed source has an integrable response, and will justify the operator-norm boundary limit.

## Actual first resolvent

For \(\operatorname{Im}z>0\), the scalar Laplace identity in the joint spectral calculus gives

$$
\mathcal R_{\varepsilon,A}^{+}(z)
:=(K-z)^{-1}Q_\varepsilon
=i\int_0^\infty e^{itz}W_A(t)\,dt.
\tag{6}
$$

For \(\operatorname{Im}z<0\), the corresponding identity is

$$
\mathcal R_{\varepsilon,A}^{-}(z)
:=(K-z)^{-1}Q_\varepsilon
=-i\int_0^\infty e^{-itz}W_A(-t)\,dt.
\tag{7}
$$

For nonreal \(z\), these are the ordinary product resolvent applied to the actual Hilbert source \(Q_\varepsilon f\). The damped integrals converge in the product Hilbert space and, by (4), absolutely for each source in \(\mathscr D_{-b}\). Their two interpretations agree in the common weaker weighted child \(L^2\) space.

At real \(E\), the same formulas without damping define the two selected limits. Finite-time integrals are strong vector integrals. An unbounded spectator group need not be operator-norm continuous, so no operator-norm Bochner integrability is asserted. Instead (5) makes the truncated integrals converge in
\(\mathcal B(\mathscr Y_b,\mathscr D_{-b})\).

It follows that, on the whole closed half-plane of its respective sign,

$$
\boxed{
\|\mathcal R_{\varepsilon,A}^{\pm}(z)\|_{\mathscr Y_b\to\mathscr D_{-b}}
\le C_{\delta,\chi}\varepsilon^{1-\delta}.
}
\tag{8}
$$

The bound is uniform in every real spectral energy and every allowed imaginary height. In particular, it remains uniform when a spectator spectral value approaches that real energy. This assertion concerns the first resolvent with a low-child cutoff and child observation weights.

## Selected boundary modulus

For \(z,w\) in the same closed upper half-plane,
\(|e^{itz}-e^{itw}|\le\min\{2,t|z-w|\}\) for \(t\ge0\). Since

$$
\int_0^\infty
\frac{\min\{2,ht\}^2}{t^2}\,dt=4h,\qquad h>0,
\tag{9}
$$

Cauchy–Schwarz and the time moment in (4) give

$$
\boxed{
\|\mathcal R_{\varepsilon,A}^{\pm}(z)
-\mathcal R_{\varepsilon,A}^{\pm}(w)\|_{\mathscr Y_b\to\mathscr D_{-b}}
\le C_{\delta,\chi}\varepsilon^{1/2-\delta}|z-w|^{1/2}.
}
\tag{10}
$$

For the minus sign both parameters belong to the closed lower half-plane. The two signs are separate selected families; (10) does not compare opposite boundary values across the continuous spectrum.

In particular the actual Abel limits exist in operator norm, uniformly in \(E\in\mathbb R\) and in the spectator:

$$
\|\mathcal R_{\varepsilon,A}^{\pm}(E\pm i\tau)
-\mathcal R_{\varepsilon,A}^{\pm}(E)\|
\le C_{\delta,\chi}\varepsilon^{1/2-\delta}\tau^{1/2},
\qquad \tau\ge0.
\tag{11}
$$

The proof has used the uniform vector tail and time moment, not
\(\int\|W_A(t)\|_{\mathscr Y_b\to\mathscr D_{-b}}dt\).
Such an operator-norm \(L^1\) assertion is unnecessary and has not been established.

## Ground branch and scope

The zero-child branch is kept exactly. For nonreal \(z\),

$$
\boxed{
(K-z)^{-1}\bigl(\chi(H/\varepsilon)\otimes1\bigr)
=\Pi_0\otimes(A-z)^{-1}
+\mathcal R_{\varepsilon,A}^{\pm}(z).
}
\tag{12}
$$

The ground projection has its full physical tails and is not replaced by a normalized scalar probe. The first term remains principal: an arbitrary \(A\) can have a threshold or atom at the queried energy, and no uniform estimate like (8) is claimed for it. No ground-state existence or uniqueness assumption is added.

The result is for the actual uncoupled product \(H_2\otimes1+1\otimes A\). It gives no uniform spectator charge or momentum norm, no total-radius weight, and no squared-resolvent estimate. The available \(t^2L^2_t\) moment proves the half-Hölder modulus but does not provide \(tL^1_t\), which differentiation of (6) would require. No exponent above \(1/2\), critical \(\delta=0\) statement, or global interacting SU(3) channel conclusion is asserted here.

No previous proof or calculation was rerun. Only this new product argument and its source-level checks were performed.
