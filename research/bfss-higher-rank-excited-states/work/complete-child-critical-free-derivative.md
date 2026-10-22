# Complete child critical free derivative

Date: 2026-10-22. Batch: 074. Status: an actual endpoint estimate for the free nine-dimensional exterior center with an unrestricted nonnegative child. The squared resolvent has a uniform weight-two bound through every shifted threshold, including the positive real boundary. A slightly stronger output weight gives operator-norm boundary convergence and a quantitative Hölder modulus. This is a product-channel theorem, not a differentiated global inverse for the interacting parent. The unit [ENTRY](../ENTRY.md) was read in full. The deduction awaits independent review.

The only radial input is the already established all-angular kernel bound in [uniform free radial derivative](uniform-free-radial-derivative.md), equation (22). Its Bessel coefficient calculation is not rerun. The new point is that a Hardy bound reaches the critical weight where the earlier Hilbert–Schmidt estimate diverged.

## Hardy endpoint

Let \(R\ge1\) and use the actual Dirichlet radial operator

$$
H_\nu=-\frac12\partial_r^2+\frac{\nu^2-1/4}{2r^2},
\qquad r>R,\qquad
\nu=\ell+\frac72,\qquad n=\nu-\frac12=\ell+3.
\tag{1}
$$

Write \(G_\nu(\zeta;r,t)\) for its outgoing resolvent kernel; incoming values are adjoints. The accepted estimates hold throughout each closed physical half-plane:

$$
\begin{aligned}
|G_\nu(\zeta;r,t)|&\le2r_<,\\
|G_\nu'(\zeta;r,t)|&\le c_n r_<^2r_>,
\qquad c_n=\frac4{\sqrt{B_n}},
\qquad B_n=\frac{n(n+1)}2\ge6,\\
|G_\nu''(\zeta;r,t)|&\le3r_<^3r_>^2 .
\end{aligned}
\tag{2}
$$

Here \(G_\nu'\) is the actual derivative of the resolvent, or the selected derivative boundary kernel; it is not a composition of two weighted boundary operators.

At weight two the middle bound in (2) becomes

$$
r^{-2}|G_\nu'(\zeta;r,t)|t^{-2}
\le\frac{c_n}{\max(r,t)}.
\tag{3}
$$

The kernel \(K(r,t)=1/\max(r,t)\) is bounded on \(L^2((R,\infty),dr)\), although it is not Hilbert–Schmidt. For the Schur function \(w(r)=r^{-1/2}\),

$$
\begin{aligned}
\int_R^\infty K(r,t)w(t)\,dt
&=\frac1r\int_R^r t^{-1/2}\,dt
+\int_r^\infty t^{-3/2}\,dt\\
&=4r^{-1/2}-2R^{1/2}r^{-1}
\le4w(r).
\end{aligned}
\tag{4}
$$

The same inequality holds after interchanging the two variables. Therefore, uniformly in \(R,\nu\), every real shift \(a\), and the full physical parameter half-plane,

$$
\boxed{
\left\|r^{-2}(H_\nu+a-z)^{-2}r^{-2}\right\|
\le4c_n
=\frac{16}{\sqrt{B_n}}
\le b_*:=\frac{16}{\sqrt6}.
}
\tag{5}
$$

The earlier restriction \(q>2\) was sufficient for its Hilbert–Schmidt proof; it is not an obstruction to the endpoint operator bound (5).

For clarity, the selected limit in (5) exists strongly at every real parameter. On compactly supported inputs, the pointwise continuous kernels from (2) converge in \(L^2\) on bounded output intervals. Beyond the input support their weighted modulus is at most \(c_n/r\) times the input's \(L^1\) norm, giving a uniformly vanishing \(L^2\) output tail. The uniform bound (5) then extends convergence to every input by density. This does not claim operator-norm continuity at the exact critical endpoint.

There is also an asymmetric critical line. If \(p+q=4\) and \(3/2<p,q<5/2\), the same Schur function gives

$$
\boxed{
\left\|r^{-p}(H_\nu+a-z)^{-2}r^{-q}\right\|
\le c_n
\left(\frac1{p-3/2}+\frac1{q-3/2}\right).
}
\tag{6}
$$

For example, on \(t\le r\) the weighted kernel is bounded by \(c_n r^{1-p}t^{2-q}\), while on \(t\ge r\) it is bounded by \(c_n r^{2-p}t^{1-q}\). Both Schur integrals converge under the displayed strict inequalities, and their two constants are exchanged on taking the adjoint.

## Complete product form

Let \(A\ge0\) be any self-adjoint child on its complete Hilbert space, and set

$$
K=A\otimes1+1\otimes T_D,\qquad
T_D=-\frac12\Delta_D
\quad\text{on }\{|y|>R\}\subset\mathbb R^9 .
\tag{7}
$$

No projection on the child spectrum is made. Define the full product form norm and its radial weighted versions by

$$
\begin{aligned}
\|u\|_{\mathcal V}^2
&=\|u\|^2+\|A^{1/2}u\|^2+\|\nabla_yu\|^2,\\
X_s&=\{u:r^su\in\mathcal V,\ \text{zero Dirichlet trace}\},
\qquad
Y_s=(X_{-s})^* .
\end{aligned}
\tag{8}
$$

The spectral representation of \(A\), followed by the angular decomposition of the actual center, gives the operators \(H_\nu+a\) with every \(a\ge0\), all angular degrees and all multiplicities. The uniform component bound (5) therefore gives

$$
\boxed{
\|r^{-2}(K-z)^{-2}r^{-2}\|\le b_*.
}
\tag{9}
$$

Both positive and negative shifted energies \(z-a\) are included in this direct integral. No minimum child gap or count of child states enters.

The critical form lift also has a numerical constant. Put
\(B=K+3\) and \(c=z+3\).
Conjugating \(B\) by \(r^{\pm2}\), or applying the same calculation in its radial fibers, subtracts only \(2/r^2\) in the real quadratic form. Since \(R\ge1\), the massive term pays this subtraction, and the retained gradient and child terms give

$$
\|B^{-1}\|_{Y_2\to L^2_2}\le2,
\qquad
\|B^{-1}\|_{L^2_{-2}\to X_{-2}}\le2.
\tag{10}
$$

The accepted first-resolvent estimate at weight two is
\(\|r^{-2}(K-z)^{-1}r^{-2}\|\le b_0R^{-2}\),
where \(b_0=2/\sqrt6\).
Use the exact scalar identity, justified first off the spectrum,

$$
(K-z)^{-2}
=B^{-1}
\left[I+2c(K-z)^{-1}+c^2(K-z)^{-2}\right]
B^{-1}.
\tag{11}
$$

Only the middle squared resolvent uses the Hilbert-space estimate (9); thus (11) is not a circular form estimate. For
\(0\le\operatorname{Re}z\le E_*\), \(0<|\operatorname{Im}z|\le1\), let \(m_*=E_*+4\). Equations (9)–(11) imply

$$
\begin{aligned}
\|(K-z)^{-2}\|_{Y_2\to X_{-2}}
&\le4\left[
R^{-4}+2m_*b_0R^{-2}+m_*^2b_*
\right]\\
&\le C_*(E_*):=
4\left[
1+\frac4{\sqrt6}(E_*+4)
+\frac{16}{\sqrt6}(E_*+4)^2
\right].
\end{aligned}
\tag{12}
$$

The selected physical boundary limit exists strongly in this form placement by (11) and the strong component limits, with the same constant. The child form term has been retained throughout, so this assertion also covers unbounded child energies in the direct integral.

## Stronger output and norm boundary

Fix \(0<\delta<1/2\). Multiplication by \(r^{-\delta}\) on the Hilbert output of (9) first gives

$$
\|r^{-2-\delta}(K-z)^{-2}r^{-2}\|
\le b_*R^{-\delta}.
\tag{13}
$$

This stronger output admits a uniform norm modulus. Interpolate the first derivative bound in (2) with its change bounded by the second derivative. On either one closed physical half-plane, for \(0<\alpha<\delta/2\),

$$
\begin{aligned}
|G_\nu'(\zeta;r,t)-G_\nu'(\xi;r,t)|
&\le C_\alpha|\zeta-\xi|^\alpha
r_<^{2+\alpha}r_>^{1+\alpha},\\
C_\alpha&=\left(\frac8{\sqrt6}\right)^{1-\alpha}3^\alpha .
\end{aligned}
\tag{14}
$$

The weighted Hilbert–Schmidt integral now converges, with an explicit uniform bound

$$
\begin{aligned}
&\left\|
r^{-2-\delta}
\bigl[(H_\nu+a-z)^{-2}-(H_\nu+a-w)^{-2}\bigr]
r^{-2}
\right\|\\
&\qquad\le
C_\alpha D_{\delta,\alpha}
|z-w|^\alpha R^{2\alpha-\delta},\\
&D_{\delta,\alpha}^2
=\frac1{2(\delta-2\alpha)}
\left(
\frac1{1-2\alpha}
+\frac1{1+2\delta-2\alpha}
\right).
\end{aligned}
\tag{15}
$$

Indeed, split the two radial integrals into \(t\ge r\) and \(r\ge t\). Their outer integrals have exponent \(-1-2\delta+4\alpha\), while the two inner denominators are \(1-2\alpha\) and \(1+2\delta-2\alpha\). This gives (15) directly. The shift \(a\) changes neither the energy difference nor the bound, so the complete direct integral satisfies the same estimate.

For the corresponding form placement choose
\(B_\delta=K+\kappa_\delta\), with
\(\kappa_\delta=1+(2+\delta)^2/2\).
The massive inverse has norm at most two on both weighted endpoints \(2\) and \(2+\delta\), by the calculation behind (10). Apply (11) with \(B_\delta\) and \(c=z+\kappa_\delta\). The middle identity, first resolvent and squared resolvent have respective bounds
\(R^{-4-\delta}\), \(b_0R^{-2-\delta}\), and \(b_*R^{-\delta}\).
Consequently, for \(m_\delta=E_*+2+(2+\delta)^2/2\),

$$
\boxed{
\|(K-z)^{-2}\|_{Y_2\to X_{-2-\delta}}
\le
4\left[1+2m_\delta b_0+m_\delta^2b_*\right]R^{-\delta}.
}
\tag{16}
$$

Subtract the massive identities at \(z,w\). The first-resolvent difference is bounded by integrating (13), and the squared-resolvent difference is (15). The scalar coefficients in (11) have bounded first derivatives on the energy rectangle. Thus, for \(|z-w|\le1\),

$$
\left\|
(K-z)^{-2}-(K-w)^{-2}
\right\|_{Y_2\to X_{-2-\delta}}
\le
C_{\delta,\alpha}(1+E_*)^2
|z-w|^\alpha R^{2\alpha-\delta}.
\tag{17}
$$

This proves the selected operator-norm boundary limit through every opening, not just componentwise existence. In particular, if \(0<\epsilon<1/4\), take
\(\delta=1/2-\epsilon\).
The actual product square then maps \(Y_2\) uniformly to \(X_{-5/2+\epsilon}\), with a norm modulus for every
\(0<\alpha<1/4-\epsilon/2\).

## Relation to the interacting source

For a physical child coordinate \(x\), let
\(\rho=(1+|x|^2+r^2)^{1/2}\).
The Hilbert-space result (9) immediately implies the complete total-weight sandwich

$$
\boxed{
\|\rho^{-2}(K-z)^{-2}\rho^{-2}\|\le b_*.
}
\tag{18}
$$

Indeed, insert the contraction multipliers \(\rho^{-2}r^2\) and \(r^2\rho^{-2}\) on the two sides of the bracket in (9). They need not commute with \(K\), and no such commutation is used. For a total-weight graph or form-dual endpoint one must also retain the actual multiplier estimates in those form spaces; (18) by itself is a Hilbert-space statement.

The new two-weight source placement in [original opening cut overlap](su3-original-opening-cut-overlap.md) is therefore compatible with the actual free product derivative at the endpoint, including its positive shifted side. The stronger output in (16) is the weight appearing in the [low probe dyadic criterion](su4-low-probe-dyadic-criterion.md). This removes the free product's former strict \(q>2\) input restriction.

It does not prove the same derivative bound for the full interacting \(H_3\) or the unchanged penalized \(h_3\). Their differentiated physical gluing, persistent source system, finite ground reconstruction and literal oblique endpoints must still be estimated. The first zero-uniform LAP and the off-axis zero inverse alone do not supply that differentiated global construction.
