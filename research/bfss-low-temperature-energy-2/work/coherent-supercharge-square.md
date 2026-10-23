# Coherent supercharge square

A fixed-width Gaussian smoothing of a bounded real matrix field admits a positive estimate for its complete symmetrized Clifford kinetic operator. The bound uses the pointwise CAR identity before quantization. It controls the full square, including the connection and curvature terms that arise when the square is expanded.

The [entry](../ENTRY.md) was read in full. The Gaussian convention agrees with [coherent-state current transfer](coherent-state-current-transfer.md). The kinetic operator is the one used in [balanced supercharge split](balanced-supercharge-split.md). This note proves only the positive-map estimate and its domain and gauge statements; an actual weighted Gibbs bound for the kinetic and potential energies is a separate input.

## Ambient formulation

Fix \(N\), let \(D=9(N^2-1)\), and work on the full Cartesian boson–fermion Hilbert space

\[
\mathcal H=L^2(\mathbb R^D)\otimes\mathcal F_N,
\qquad
P=-i\nabla,
\qquad
T=\frac{|P|^2}{2N}.
\tag{1}
\]

For a fixed spinor label \(\alpha\), let the Hermitian matrices \(c_{A,\alpha}\) on the original finite-dimensional fermion module satisfy

\[
\{c_{A,\alpha},c_{B,\alpha}\}=\delta_{AB}I_{\mathcal F_N}.
\tag{2}
\]

Let \(H_0(X)\) be any real measurable \(D\times D\) matrix field such that \(\|H_0(X)\|_{\rm op}\le L\) almost everywhere. The positive Hessian hypothesis \(0\le H_0\le LI\), available for the normalized Moreau field, is stronger than what this lemma needs. No derivative of \(H_0\) is assumed.

For \(\sigma>0\), use the normalized coherent vector

\[
\phi_{x,p}(y)
=(\pi\sigma^2)^{-D/4}
\exp\!\left[-\frac{|y-x|^2}{2\sigma^2}
+ip\cdot(y-x)\right],
\qquad
d\mu(x,p)=\frac{dx\,dp}{(2\pi)^D}.
\tag{3}
\]

The coherent transform

\[
(V\psi)(x,p)
=\int_{\mathbb R^D}\overline{\phi_{x,p}(y)}\psi(y)\,dy
\tag{4}
\]

is an isometry from \(\mathcal H\) into \(L^2(d\mu;\mathcal F_N)\). For a bounded matrix-valued symbol \(a\), its anti-Wick quantization is

\[
\operatorname{AW}_\sigma(a)=V^*M_aV.
\tag{5}
\]

This is a unital completely positive map: the same compression formula remains positive after adjoining any auxiliary finite-dimensional matrix factor. In particular, a bounded Hermitian symbol obeys the Kadison inequality

\[
\operatorname{AW}_\sigma(a)^2
\le\operatorname{AW}_\sigma(a^2).
\tag{6}
\]

## Exact symbol

Define the Hermitian symbol

\[
A_\alpha(x,p)
=\frac1{\sqrt N}\sum_{A,B}
c_{A,\alpha}H_{0,AB}(x)p_B.
\tag{7}
\]

The fixed-label CAR identity gives the scalar square

\[
\boxed{
A_\alpha(x,p)^2
=\frac{|H_0(x)p|^2}{2N}I_{\mathcal F_N}
\le\frac{L^2|p|^2}{2N}I_{\mathcal F_N}.
}
\tag{8}
\]

Thus the fermion-module dimension does not enter this estimate.

The smoothed coefficient field is

\[
H_\sigma
=e^{\sigma^2\Delta/4}H_0
=\int_{\mathbb R^D}H_0(\,\cdot-z)
(\pi\sigma^2)^{-D/2}e^{-|z|^2/\sigma^2}\,dz.
\tag{9}
\]

Each coordinate of the convolution displacement has variance \(\sigma^2/2\). On compact smooth vectors,

\[
\boxed{
\operatorname{AW}_\sigma(A_\alpha)
=K_{\sigma,\alpha}
:=\frac1{2\sqrt N}\sum_{A,B}
c_{A,\alpha}\{H_{\sigma,AB},P_B\}.
}
\tag{10}
\]

The equality is exact for bounded measurable \(H_0\). In the coherent-state kernel, set \(m=(y+z)/2\) and \(r=y-z\). The two Gaussian factors are proportional to \(e^{-|m-x|^2/\sigma^2}e^{-|r|^2/(4\sigma^2)}\). Integrating \(p_Be^{ip\cdot r}\) produces \(-i\partial_{r_B}\delta(r)\); the derivative of the even second factor vanishes at \(r=0\). The remaining coefficient is \(H_\sigma(m)\), which is exactly the symmetrized first-order operator in (10).

If \(H_0\) is a weak Hessian, then \(H_\sigma\) is a smooth Hessian and

\[
K_{\sigma,\alpha}
=\frac1{\sqrt N}\sum_A c_{A,\alpha}
\left(
\sum_BH_{\sigma,AB}P_B
-\frac i2\,\partial_A\operatorname{Tr}H_\sigma
\right).
\tag{11}
\]

Equation (10) therefore retains the complete scalar connection in the Hessian formula.

## Quadratic-form bound

The momentum second-moment identity, with the width in (3), is

\[
\int |p|^2\|(V\psi)(x,p)\|^2\,d\mu
=\|P\psi\|^2+\frac{D}{2\sigma^2}\|\psi\|^2,
\qquad \psi\in H^1(\mathbb R^D;\mathcal F_N).
\tag{12}
\]

Since \(V^*\) is a contraction, (8) and (12) imply

\[
\begin{aligned}
\|K_{\sigma,\alpha}\psi\|^2
&=\|V^*M_{A_\alpha}V\psi\|^2\\
&\le\|M_{A_\alpha}V\psi\|^2\\
&\le L^2
\left(
\frac{\|P\psi\|^2}{2N}
+\frac{D}{4N\sigma^2}\|\psi\|^2
\right).
\end{aligned}
\tag{13}
\]

Equivalently, in quadratic-form order,

\[
\boxed{
K_{\sigma,\alpha}^2
\le L^2\left(T+\frac{D}{4N\sigma^2}I\right).
}
\tag{14}
\]

There is no additional derivative, Clifford-curvature, or inverse-Hessian term in this inequality. The symbols in (7) are linear in momentum; the right side is their full positive second moment.

For completeness, the unbounded-symbol step can be formulated without extending the bounded-symbol map by assertion. The multiplication operator \(M_{A_\alpha}\) is self-adjoint on its maximal phase-space domain. The operator

\[
R_\alpha=M_{A_\alpha}V,
\qquad
\mathcal D(R_\alpha)
=\{\psi:A_\alpha V\psi\in L^2(d\mu;\mathcal F_N)\}
\tag{15}
\]

is closed and densely defined, with \(H^1\subset\mathcal D(R_\alpha)\). Its closed nonnegative form is

\[
q_\alpha[\psi]=\|R_\alpha\psi\|^2.
\tag{16}
\]

The compression \(V^*R_\alpha\) is symmetric on this domain and has square norm at most \(q_\alpha\). Alternatively, apply (6) to the bounded Hermitian symbols \(\mathbf1_{\{|p|\le R\}}A_\alpha\), and let \(R\) tend to infinity on \(\mathcal D(R_\alpha)\). The compressed operators converge strongly on each vector in that domain, while their positive-square expectations converge to (16). Either argument proves the required unbounded Kadison inequality.

The coefficients \(H_\sigma\) are smooth, bounded, and have bounded derivatives of every positive order. Consequently (10) defines a symmetric operator from \(H^1\) to \(\mathcal H\), and its equality with the compression extends from compact smooth vectors by \(H^1\) density. This is the entire operator-domain input needed here. For a real bounded Lipschitz multiplier \(\chi\), the elementary commutator identity is

\[
[K_{\sigma,\alpha},\chi]
=-\frac i{\sqrt N}\sum_A
c_{A,\alpha}(H_\sigma\nabla\chi)_A,
\qquad
\|[K_{\sigma,\alpha},\chi]\|
\le\frac{L}{\sqrt{2N}}\|\nabla\chi\|_\infty.
\tag{17}
\]

In (14), the left side denotes the square form \(\psi\mapsto\|K_{\sigma,\alpha}\psi\|^2\) on \(H^1\). No assertion that the maximal operator domain equals \(H^1\), and no essential-self-adjointness result, is needed for (13) or its weighted application. No lower eigenvalue bound for \(H_\sigma\) is required.

## Gauge restriction and weight

Assume that \(H_0\) is equivariant under the orthogonal action of \(SU(N)\) on the bosonic coordinates, and use the corresponding original action on the fermion module. The symbol (7) is covariant under simultaneous transformation of \(x\), \(p\), and the fermions. The Gaussian coherent family and its measure are orthogonally invariant. Consequently \(K_{\sigma,\alpha}\) commutes with the gauge action on \(H^1\) and maps physical singlet vectors there to physical singlet vectors. Inequality (13), proved on the ambient space, therefore restricts to that subspace. The individual coherent vectors need not be singlets.

For any real bounded Lipschitz multiplier \(f\) and \(\psi\in H^1\), the direct weighted consequence is

\[
\boxed{
\|K_{\sigma,\alpha}(f\psi)\|^2
\le L^2
\left(
\frac{\|P(f\psi)\|^2}{2N}
+\frac{D}{4N\sigma^2}\|f\psi\|^2
\right).
}
\tag{18}
\]

This statement also applies whenever \(f\psi\in H^1\), even if the multiplier itself is unbounded. Any later reordering of \(f\) and \(K_{\sigma,\alpha}\) must retain their commutator (17); no such reordering is made in (18).

For a positive density operator \(\rho\) such that \(f\rho f\) is trace class and \(\operatorname{Tr}(f\rho f\,T)<\infty\), (18) gives

\[
\operatorname{Tr}\!\left(f\rho f\,K_{\sigma,\alpha}^2\right)
\le L^2
\left[
\operatorname{Tr}(f\rho f\,T)
+\frac{D}{4N\sigma^2}\operatorname{Tr}(f\rho f)
\right].
\tag{19}
\]

The traces are interpreted through the corresponding nonnegative quadratic forms. A physical density may first be extended by zero to the ambient space. No factorization or conditional fast Gibbs state is involved. Since (13) holds for every spinor label separately, it also holds after averaging over the sixteen labels.

Finally, for the normalized Moreau cap \(L=4/3\) and the width \(\sigma^2=a/N\),

\[
\boxed{
\frac{\|K_{\sigma,\alpha}(f\psi)\|^2}{N^2}
\le\frac{16}{9}\frac{\|P(f\psi)\|^2}{2N^3}
+\frac4a(1-N^{-2})\|f\psi\|^2.
}
\tag{20}
\]

The same constants hold for the density form of (19). This closes the kinetic-square step once the actual weighted kinetic moment is controlled; the potential contribution to a slow supercharge remains to be added separately.
