# Charge orbit finite propagation capture

Date: 2026-10-22. Batch: 074. Status: an exact conversion from the actual complete charge-orbit core bound to physical core mass, preserving its mass constant and giving explicit radius padding. This removes the nested-cutoff loss in the earlier conversion. It does not evaluate the remaining physical exterior budgets or establish a positive eigenvalue. The unit [ENTRY](../ENTRY.md) was read in full. The deduction awaits independent review.

The input is the actual physical charge system used in [degree-four physical core current](degree-four-physical-core-current.md), especially its equations (13)–(16) and (22). The argument uses the original self-adjoint physical supercharges. It does not apply a self-adjoint extension to the separate quartic minimal normal operator.

## Exact propagation speed

On the physical Hilbert space write

$$
Q_\alpha=Q_\alpha^*,\qquad
Q_\alpha^2=H,\qquad \alpha=1,\ldots,16,
\qquad
|[Q_\alpha,\chi]v|
=\frac{|\nabla\chi|}{\sqrt2}|v|
\tag{1}
$$

for real scalar gauge-invariant multipliers. Here the norm identity in (1) is the actual principal Clifford identity; the matrix potential commutes with the scalar multiplier. Set

$$
U_\alpha(t)=e^{-itQ_\alpha},\qquad v_Q=\frac1{\sqrt2}.
\tag{2}
$$

For gauge-invariant measurable sets \(A,B\) in the original matrix-coordinate space, the exact finite propagation statement is

$$
\boxed{
\mathbf1_AU_\alpha(t)\mathbf1_B=0
\quad\text{if}\quad
\operatorname{dist}(A,B)>v_Q|t|.
}
\tag{3}
$$

It holds on the full physical space, before any spectral restriction. In particular it is not a finite propagation assertion for an energy-filtered charge.

For completeness, take a bounded real gauge-invariant Lipschitz function \(\phi\). The first-order product rule on the physical core, and closure using the bounded commutator, give

$$
\left\|e^\phi U_\alpha(t)e^{-\phi}\right\|
\le
\exp\!\left(v_Q|t|\,\|\nabla\phi\|_\infty\right).
\tag{4}
$$

One way to obtain (4) is to differentiate the squared norm of the weighted evolution on the charge domain. The conjugated generator differs from the skew-adjoint unweighted generator by a bounded multiplication operator of norm at most \(v_Q\|\nabla\phi\|_\infty\). Grönwall gives the norm bound. Bounded Lipschitz multipliers preserve the closed charge domain by (1); approximation of \(\phi\) and domain vectors gives the general statement. The unbounded local matrix potential contributes no term to this estimate.

Use \(\phi(X)=\lambda\min\{\operatorname{dist}(X,B),d\}\), with \(d\le\operatorname{dist}(A,B)\). Distance to an invariant set is invariant because gauge transformations act orthogonally. Equation (4) bounds the operator in (3) by
\(\exp[-\lambda(d-v_Q|t|)]\).
Let \(\lambda\to\infty\) and then \(d\uparrow\operatorname{dist}(A,B)\). This proves (3). For the radial sets below one can instead use bounded truncations of the radial distance directly.

If \(U_I=U_{\alpha_k}(t_k)\cdots U_{\alpha_1}(t_1)\), the same conclusion holds with propagation radius
\(v_Q\sum_{j=1}^k|t_j|\).
Apply (3) successively to the support neighborhoods. This conclusion does not require commutation of the different supercharges.

## A charge word is a finite flight

Let \(H\psi=E\psi\), \(E>0\). Each actual supercharge preserves this eigenspace, and there

$$
c_\alpha=\frac{Q_\alpha}{\sqrt E},\qquad
c_\alpha^2=1,\qquad
U_\alpha(t)\psi
=\cos(t\sqrt E)\psi-i\sin(t\sqrt E)c_\alpha\psi.
\tag{5}
$$

Consequently, with \(t_E=\pi/(2\sqrt E)\),

$$
c_\alpha\psi=iU_\alpha(t_E)\psi,\qquad
c_I\psi=i^{|I|}
U_{\alpha_{|I|}}(t_E)\cdots U_{\alpha_1}(t_E)\psi.
\tag{6}
$$

The ordering on the right is exactly that of the chosen charge word. Every intermediate vector stays at energy \(E\), which justifies applying (5) at each step. No cutoff is moved through a normalized charge.

The largest word in the complete \(2^{16}\)-member orbit has length sixteen. Its maximum propagation radius is therefore

$$
\boxed{
d_E=16v_Qt_E=\frac{4\sqrt2\,\pi}{\sqrt E}.
}
\tag{7}
$$

Let \(\rho=\langle X\rangle\). Since \(\rho\) is one-Lipschitz in the original Euclidean coordinates, (3) and unitarity imply for every orbit word

$$
\|\mathbf1_{\rho\le R}c_I\psi\|
\le
\|\mathbf1_{\rho\le R+d_E}\psi\|.
\tag{8}
$$

To avoid a boundary-distance equality in the support argument, first use \(R+d_E+\varepsilon\) on the right and let \(\varepsilon\downarrow0\). Scalar radial boundaries have zero Lebesgue measure in the physical \(L^2\) realization. Equation (8) also follows with any contraction multiplier supported in \(\{\rho\le R\}\) on its left.

This step is specific to a single energy eigenspace. On a superposition of different energies the time \(t_E\) varies; the normalized charge \(Q_\alpha H^{-1/2}\) is not assigned finite propagation on a spectral band.

## Core mass with no orbit loss

Suppose the actual current argument has established, uniformly for the positive band \(a\le E\le M\), an invariant cutoff \(0\le\chi\le1\), supported in \(\{\rho\le R_{\rm in}\}\), and

$$
\sum_{I\subset\{1,\ldots,16\}}
\|\chi c_I\psi\|^2
\ge
\kappa_{\rm orb}\sum_I\|c_I\psi\|^2
=2^{16}\kappa_{\rm orb}\|\psi\|^2.
\tag{9}
$$

Sum (8) over exactly those words. Because \(d_E\le d_a\), this gives the physical core estimate

$$
\boxed{
\|\mathbf1_{\rho\le R_{\rm cap}}\psi\|^2
\ge\kappa_{\rm orb}\|\psi\|^2,
\qquad
R_{\rm cap}=R_{\rm in}+\frac{4\sqrt2\,\pi}{\sqrt a}.
}
\tag{10}
$$

Thus the orbit conversion preserves the full mass constant. The number of words cancels; it introduces neither a multiplicity factor nor an additional smallness requirement.

For the degree-four inequality, after its tail error has been made at most \(\gamma/2\), the accepted orbital input is

$$
\kappa_{\rm orb}
=\frac{\gamma}{2(\gamma+B_M(R))},
\qquad
\gamma=\frac{11}{4}.
\tag{11}
$$

Equation (10) replaces the older factor
\((512/545)^{16}\kappa_{\rm orb}\)
and its seventeen successive cutoff transitions by \(\kappa_{\rm orb}\) and the single padding in (10). The support radius \(R_{\rm in}\) must still include the original physical inner-source annulus and every padding already needed to establish (9). This conversion removes none of those source budgets.

The mass constant in (10) has no dependence on the lower band endpoint. The explicitly displayed radius padding still depends on \(a\). At \(E=0\) the normalized orbit is undefined, and the separate singleton convention applies; no uniform zero-energy padding follows from this argument.

## Complete Hermite observation

For a normalized eigenvector, (10) is directly admissible in [physical core to Hermite capture](physical-core-hermite-capture.md). For an entirely specified Lipschitz cutoff take one on \(|X|\le R_{\rm cap}\), decrease linearly to zero by \(2R_{\rm cap}\), and put

$$
\begin{gathered}
d=9(n^2-1),\qquad c_n=4\sqrt{2n(n^2-1)},\\
R_1=2R_{\rm cap},\qquad l=R_{\rm cap}^{-1},
\qquad
A(\omega)=
\left(M+c_nR_1+\frac{l^2}{2}
+\frac{\omega^2R_1^2}{2}\right)^{1/2},\\
B(\omega)=A(\omega)+\sqrt d\,l .
\end{gathered}
\tag{12}
$$

The ball \(\{\rho\le R_{\rm cap}\}\) in (10) lies inside the plateau \(\{|X|\le R_{\rm cap}\}\), so this cutoff has mass at least \(\kappa_{\rm orb}\). The full physical Hermite projection through degree \(L\), at frequency \(\omega>0\), then satisfies

$$
\boxed{
\|\Pi_L\psi\|^2\ge\frac{\kappa_{\rm orb}}8
\quad\text{if}\quad
L+1+\frac d2
\ge
\frac{2B(\omega)^2}{\kappa_{\rm orb}\omega}
\log\frac8{\kappa_{\rm orb}}.
}
\tag{13}
$$

Every physical fermion and ordinary representation remains in this observation. The frequency optimization in the cited conversion applies unchanged. All formulas are explicit in the original orbital core inputs. A numerical complete capture certificate still requires the remaining physical extraction, overlap, exceptional-collar and onset budgets in (11).
