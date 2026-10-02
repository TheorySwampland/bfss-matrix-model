# Adaptive normal vacuum derivative

The actual compressed Gaussian of [normal-screen.md](normal-screen.md#contraction-and-static-squeeze) has a useful summed covariant derivative bound on the corner radial core. The estimate retains the variation of the normal space and requires no bound on the corner operator norm. It controls the Gaussian vacuum only. The derivative of an excited, charged screen and the derivative of the full tube measure remain separate.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) fix the research scope and kinetic normalization. The normal frame is the exact isometry of [normal-screen-frame.md](normal-screen-frame.md). All traces below are complex traces unless explicitly stated otherwise.

All twenty equations passed the [independent review](adaptive-normal-vacuum-review.md), including the physical rectangular-coordinate normalization and the extrinsic trace estimate. That review also gives a sharper constant after replacing the intrinsic inverse trace by its uniform upper bound.

## Statement

Put \(W=M_{n,q}(\mathbb C)\), \(\mathscr W=W^{\oplus9}\), and

\[
L_I Z=A_I Z-ZB_I,\qquad
LZ=(L_IZ)_I,\qquad
G=L^*L\ge c1_W,\quad c>0.
\tag{1}
\]

The fixed tuple \(B\) is not differentiated. Let \(V:W^{\oplus8}\to\mathscr W\) be any smooth isometry onto \(\ker L^*\), including the explicit global frame in the frame source. Fix \(\omega>0\), \(\kappa>0\), and define

\[
p=\omega^2 1_n+\kappa\sum_{I=1}^9 A_I^2,\qquad
P=1_9\otimes p\otimes1_q,\qquad
F=V^*PV,\qquad
\Omega=F^{1/2}.
\tag{2}
\]

The tensor order in \(P\) means that \(p\) acts on the left color of each rectangular matrix. In particular \(F\ge\omega^2\). Let \(\phi_\Omega\) be the normalized centered pure complex Gaussian in the rectangular-coordinate convention of the screen source, where \(M\ge n\) is the total BFSS rank:

\[
\phi_\Omega(z)
=\left(\frac{\det(2M\Omega)}{\pi^{8nq}}\right)^{1/2}
\exp\left(-M z^*\Omega z\right),
\qquad z\in\mathbb C^{8nq}.
\tag{3}
\]

Thus the position covariance is \((2M\Omega)^{-1}\), as for \(z=(a+b^\dagger)/\sqrt{2M}\) at unit precision. A constant normalization change between rectangular coordinates and real Hilbert–Schmidt coordinates has no effect on the derivative bound. Denote by \(\nabla\) the normal-bundle metric connection and its induced connection on fiber wavefunctions. For a real trace-orthonormal basis of the nine traceless Hermitian corner variations, write \(\nabla_a\) for the associated derivatives and \(h=n-n^{-1}\). Then

\[
\boxed{
\mathcal D_0:=\sum_a\|\nabla_a\phi_\Omega\|^2
\le
64\kappa hq\,\operatorname{Tr}p^{-1}
+\frac{32hq}{\omega^2c}\operatorname{Tr}p.
}
\tag{4}
\]

For full Hermitian corner variations, replace \(h\) by \(n\). Restriction to any linear subspace of the variations preserves the bound.

On the radial core \(\sum_I\operatorname{Tr}A_I^2\le K n\), the physical corner kinetic coefficient gives

\[
\frac{\mathcal D_0}{2M}
\le nq\left[
\frac{32\kappa}{\omega^2}
+\frac{16(\omega^2+\kappa K)}{\omega^2c}
\right].
\tag{5}
\]

Thus, with fixed \(\omega,\kappa,K\), a cross gap \(c\gtrsim\Lambda^2q/n\) costs at most \(C(nq+n^2/\Lambda^2)\). This conclusion concerns the normal Gaussian vacuum contribution to the corner covariant kinetic form, before the full tube metric and measure are included.

## Covariant compression derivative

Set \(\alpha_a=V^*\partial_aV\), an anti-Hermitian matrix. Differentiating \(L^*V=0\) and \(V^*V=1\) gives the orthogonal decomposition

\[
\partial_aV=V\alpha_a-LG^{-1}D_a^*V,
\qquad D_a=\partial_aL.
\tag{6}
\]

There is no bound or approximation in (6). The normal covariant derivative of an endomorphism in the \(V\)-frame is \(\nabla_aF=\partial_aF+[\alpha_a,F]\). In differentiating \(F=V^*PV\), the intrinsic frame terms cancel against this commutator:

\[
\boxed{
\nabla_aF
=V^*(\partial_aP)V
-V^*PLG^{-1}D_a^*V
-V^*D_aG^{-1}L^*PV.
}
\tag{7}
\]

This identity retains both extrinsic terms. A calculation using only the derivative of \(P\), or treating \(V\) as constant, would not estimate the actual normal Gaussian.

Let \(t_b\) be the trace-orthonormal traceless Hermitian basis of \(M_n\), so \(\sum_b t_b^2=h1_n\). For \(a=(I,b)\), the map \(D_a\) inserts \(t_b\otimes1_q\) in spatial coordinate \(I\). Consequently

\[
\sum_aD_a^*D_a=9h1_W,\qquad
\sum_aD_aD_a^*=h1_{\mathscr W}.
\tag{8}
\]

## Weighted intrinsic derivative

Define

\[
Q_a=F^{-1/2}(\nabla_aF)F^{-1/2},\qquad
Y=P^{1/2}VF^{-1/2}.
\tag{9}
\]

The matrix \(Y\) is an isometry. For the intrinsic term \(I_a=F^{-1/2}V^*(\partial_aP)VF^{-1/2}\), compression by \(Y\) therefore gives

\[
\|I_a\|_{\rm HS}
\le\|P^{-1/2}(\partial_aP)P^{-1/2}\|_{\rm HS}.
\tag{10}
\]

Now \(\partial_{I,b}p=\kappa\{A_I,t_b\}\). The inequality \(p\ge\kappa A_I^2\) implies \(\|p^{-1/2}A_I\|^2\le\kappa^{-1}\), including when \(A_I\) has a kernel, by positive regularization or the contraction factorization. The two anticommutator summands are adjoints after weighting. Hence

\[
\begin{aligned}
\|p^{-1/2}(\partial_{I,b}p)p^{-1/2}\|_{\rm HS}^2
&\le4\kappa^2
\|p^{-1/2}A_It_bp^{-1/2}\|_{\rm HS}^2\\
&\le4\kappa\,\operatorname{Tr}(p^{-1}t_b^2).
\end{aligned}
\tag{11}
\]

Summing over the nine \(I\), summing over \(b\), and multiplying by the spatial and spectator trace multiplicity \(9q\) of \(P\) proves

\[
\sum_a\|I_a\|_{\rm HS}^2
\le324\kappa hq\,\operatorname{Tr}p^{-1}.
\tag{12}
\]

## Weighted extrinsic derivative

Put

\[
X=F^{-1/2}V^*PLG^{-1},\qquad
Y_0=VF^{-1/2},\qquad
E_a=XD_a^*Y_0.
\tag{13}
\]

Then \(Q_a=I_a-E_a-E_a^*\). The isometry \(Y\) in (9) implies the positive operator inequality

\[
PVF^{-1}V^*P\le P.
\tag{14}
\]

Let \(\Pi=LG^{-1}L^*\) be the orthogonal projection onto the orbit image. Using \(G^{-2}\le c^{-1}G^{-1}\), (14) yields

\[
\begin{aligned}
\|X\|_{\rm HS}^2
&\le\operatorname{Tr}(G^{-1}L^*PLG^{-1})\\
&=\operatorname{Tr}(PLG^{-2}L^*)\\
&\le c^{-1}\operatorname{Tr}(P\Pi)
\le c^{-1}\operatorname{Tr}P.
\end{aligned}
\tag{15}
\]

The estimate uses a trace of \(P\), not its largest eigenvalue. This distinction is what prevents an additional power of rank on a radial core.

Since \(Y_0Y_0^*=VF^{-1}V^*\le\omega^{-2}1_{\mathscr W}\), equations (8) and (15) give

\[
\begin{aligned}
\sum_a\|E_a\|_{\rm HS}^2
&=\operatorname{Tr}\left(
X^*X\sum_aD_a^*Y_0Y_0^*D_a
\right)\\
&\le\frac{9h}{\omega^2}\|X\|_{\rm HS}^2
\le\frac{9h}{\omega^2c}\operatorname{Tr}P.
\end{aligned}
\tag{16}
\]

The squared three-term triangle inequality, together with \(\operatorname{Tr}P=9q\operatorname{Tr}p\), now proves

\[
\sum_a\|Q_a\|_{\rm HS}^2
\le972\kappa hq\,\operatorname{Tr}p^{-1}
+\frac{486hq}{\omega^2c}\operatorname{Tr}p.
\tag{17}
\]

## Gaussian derivative

In an orthonormal normal frame the infinitesimal horizontal transport of \(z\) is \(\partial_a z=-\alpha_a z\). Thus the derivative of \(z^*\Omega z\) is \(z^*(\nabla_a\Omega)z\). The determinant derivative has the usual trace, since a commutator contributes zero. Gaussian Wick contraction gives the exact centered variance identity

\[
\|\nabla_a\phi_\Omega\|^2
=\frac14
\operatorname{Tr}\left(
\Omega^{-1}(\nabla_a\Omega)
\Omega^{-1}(\nabla_a\Omega)
\right).
\tag{18}
\]

Here \(M\) cancels between the covariance and the quadratic derivative. In real coordinates the equivalent coefficient is \(1/8\) times the real trace.

The covariant product rule gives
\(\Omega(\nabla_a\Omega)+(\nabla_a\Omega)\Omega=\nabla_aF\).
Diagonalize \(\Omega\) at the point, with positive eigenvalues \(\mu_j\). Entrywise,

\[
\left(
\Omega^{-1/2}(\nabla_a\Omega)\Omega^{-1/2}
\right)_{jk}
=
\frac{\sqrt{\mu_j\mu_k}}{\mu_j+\mu_k}(Q_a)_{jk}.
\tag{19}
\]

The scalar multiplier is at most \(1/2\). Equations (18)–(19) therefore imply

\[
\mathcal D_0\le\frac1{16}\sum_a\|Q_a\|_{\rm HS}^2.
\tag{20}
\]

Combining (17) and (20), and rounding \(972/16<64\), \(486/16<32\), proves (4). Finally \(\operatorname{Tr}p^{-1}\le n/\omega^2\), \(\operatorname{Tr}p\le n(\omega^2+\kappa K)\), and \(h\le n\le M\) prove (5).

## Scope

The proof estimates the original compressed Gaussian, including the extrinsic variation of the actual normal space. It is independent of the particular smooth orthonormal frame. No amplitude-independent estimate at a fixed gap is asserted: the trace of \(p\) retains the corner amplitude, which is then controlled by the radial core.

If a smooth base section is multiplied by this unit Gaussian, the squared triangle inequality bounds its base derivative by \(1+\eta\) times the original derivative form and adds \(1+\eta^{-1}\) times (5). The statement is valid on compactly supported smooth sections in the gapped base and extends under the corresponding form norm whenever the displayed scalar bound is integrable. It does not remove the normal-support cutoff or the horizontal tube-Jacobian derivative.

For a charged excited carrier, the squeeze generates both number-preserving and pair-creation terms. Its unsqueezed fixed-degree color Casimir is not automatically a Casimir bound after squeezing. The vacuum trace bound (4) does not estimate these excitation terms and does not yet establish an entropy-preserving physical rank comparison.
