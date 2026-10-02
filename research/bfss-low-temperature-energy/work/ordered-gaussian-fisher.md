# Ordered Gaussian Fisher estimate

The normalized Gaussian vacuum of the positive axial curl oscillator has a rank-uniform, amplitude-independent block-derivative cost. The first difference must be positive and bounded below; all eight transverse differences may be noncommuting. The proof differentiates the actual oblique Gaussian precision through its Riccati equation. It does not replace the oblique kinetic metric by the Euclidean one.

For physical blocks, the flat block kinetic contribution of this normalized vacuum is at most \(16pq/r^2\). Multiplying a child wavefunction by the vacuum therefore preserves its complete child Hamiltonian with coefficient one and adds only this scalar allowance. This statement concerns the flat block derivatives. The angular term containing \(C_Y^*P_B\), cross interactions, cap support, and the full heat comparison remain separate.

The [problem](../input/problem.md) fixes the physical normalization. The [ordered oblique kinetic source](ordered-oblique-block-kinetic.md) supplies the oscillator metric, and [ordered scalar block energy](ordered-scalar-block-energy.md#exact-quartic) identifies the positive curl potential used here. The full quadratic Hessian can contain an additional signed curvature term; it is not the matrix differentiated in this note.

All seventeen equations, the physical derivative coefficient, and the child-form closure passed the [independent review](ordered-gaussian-fisher-review.md).

## Gaussian

Let \(\mathcal H\) be a complex Hilbert space of dimension \(h\), and assume

\[
D_1=e=e^*\ge rI>0,\qquad
D_j=D_j^*\quad(2\le j\le9),
\qquad
D=(D_2,\ldots,D_9)^{\mathsf T}.
\tag{1}
\]

There is no commutation hypothesis. For \(z=(z_2,\ldots,z_9)\in\mathcal H^8\), let \(C:\mathcal H^8\to\mathcal H^{36}\) be the curl map with components \(ez_j\) and \(D_i z_j-D_j z_i\), \(2\le i<j\le9\). Put

\[
K=C^*C\ge r^2I,
\qquad
G=I+De^{-2}D^*,
\qquad
A=G^{-1/2}(G^{1/2}KG^{1/2})^{1/2}G^{-1/2}>0.
\]
\[
AGA=K.
\tag{2}
\]

The matrix \(A\) is the unique positive solution of this Riccati equation. It is the precision of the Gaussian ground state of the realified oscillator with kinetic coefficient \(G/(2N)\) and potential coefficient \(NK/2\). All matrices in (2) depend smoothly on the Hermitian parameters while \(e>0\).

Write \(d=8h\) in this section only. With complex Lebesgue measure on \(\mathbb C^d\), the normalized real-positive vacuum is

\[
\phi_A(z)
=\left(\frac{\det(2NA)}{\pi^d}\right)^{1/2}
e^{-Nz^*Az},
\qquad
\mathbb E_{|\phi_A|^2}(zz^*)=(2NA)^{-1}.
\tag{3}
\]

The physical real coordinates are \(\sqrt2\operatorname{Re}z\) and \(\sqrt2\operatorname{Im}z\). Their volume element differs by a constant independent of every block parameter, so the corresponding normalized physical wavefunction has the same derivative norms. For any Hermitian variation \(\dot A\), Gaussian differentiation gives

\[
\langle\phi_A,\dot\phi_A\rangle=0,
\qquad
\|\dot\phi_A\|^2
=\frac14\operatorname{Tr}_{\mathbb C^d}
\left(A^{-1}\dot A A^{-1}\dot A\right)
=\frac14\|A^{-1/2}\dot A A^{-1/2}\|_{\rm HS}^2.
\tag{4}
\]

Indeed, the logarithmic derivative is \(\tfrac12\operatorname{Tr}(A^{-1}\dot A)-Nz^*\dot A z\). It has mean zero. The proper complex Gaussian quadratic-form variance supplies the factor \(1/4\). Equivalently, the real Gaussian formula has factor \(1/8\), and realification doubles the Hilbert--Schmidt trace. The ambient coefficient \(N\) cancels in (4).

## Relative Riccati derivative

The following estimate holds for any differentiable positive finite matrices \(G,K\) and their positive Riccati solution:

\[
\boxed{
\|A^{-1/2}\dot A A^{-1/2}\|_{\rm HS}
\le\frac12\left(
\|K^{-1/2}\dot K K^{-1/2}\|_{\rm HS}
+\|G^{-1/2}\dot G G^{-1/2}\|_{\rm HS}
\right).
}
\tag{5}
\]

Here is a direct proof, including the noncommuting factors. Put

\[
L=A^{1/2}GA^{1/2}>0,
\qquad B=A^{-1/2}\dot A A^{-1/2},
\qquad
Q_K=K^{-1/2}\dot K K^{-1/2},\quad
Q_G=G^{-1/2}\dot G G^{-1/2}.
\]
\[
BL+LB=A^{-1/2}\dot K A^{-1/2}-A^{1/2}\dot G A^{1/2}.
\tag{6}
\]

Since \(A^{-1/2}KA^{-1/2}=L\), the polar decomposition gives a unitary \(U\) with \(A^{-1/2}K^{1/2}=L^{1/2}U\). Likewise there is a unitary \(V\) with \(A^{1/2}G^{1/2}=L^{1/2}V\). Thus the right side of (6) equals

\[
L^{1/2}(UQ_KU^*-VQ_GV^*)L^{1/2}.
\]
\[
B_{ab}
=\frac{\sqrt{\lambda_a\lambda_b}}{\lambda_a+\lambda_b}
(UQ_KU^*-VQ_GV^*)_{ab}
\quad\text{in an eigenbasis }L=\operatorname{diag}(\lambda_a).
\tag{7}
\]

Every multiplier in (7) is at most \(1/2\). Hilbert--Schmidt contraction, the triangle inequality, and unitary invariance prove (5). Neither the condition number of \(G\) nor that of \(K\) enters.

## Curl coefficient

For the actual curl, \(\dot K=\dot C^*C+C^*\dot C\), while \(CK^{-1/2}\) is an isometry. Hence

\[
\|K^{-1/2}\dot K K^{-1/2}\|_{\rm HS}
\le2\|\dot C K^{-1/2}\|_{\rm HS}
\le\frac2r\|\dot C\|_{\rm HS},
\]
\[
\|\dot C\|_{\rm HS}^2
=8\|\dot e\|_{\rm HS}^2
+7\sum_{j=2}^9\|\dot D_j\|_{\rm HS}^2.
\tag{8}
\]

The coefficient eight counts the first eight row blocks. Each transverse difference occurs in seven unordered curl pairs, in separate matrix entries. This proves the second equality without any commutation or cancellation assumption.

For the metric, set \(M=De^{-1}\). Its exact ordered variation and contraction are

\[
G=I+MM^*,\qquad
\dot M=(\dot D-M\dot e)e^{-1},
\qquad
\|G^{-1/2}M\|_{\rm op}\le1.
\tag{9}
\]

The order \(M\dot e e^{-1}\) must be kept; \(\dot e\) need not commute with \(e\). Differentiating \(G\) and using (9) gives

\[
\begin{aligned}
\|G^{-1/2}\dot G G^{-1/2}\|_{\rm HS}
&\le2\|G^{-1/2}\dot M\|_{\rm HS}\\
&\le\frac2r\left(\|\dot D\|_{\rm HS}+\|\dot e\|_{\rm HS}\right).
\end{aligned}
\tag{10}
\]

Combining (5), (8), and (10) gives a convenient general directional bound,

\[
\boxed{
\|A^{-1/2}\dot A A^{-1/2}\|_{\rm HS}^2
\le\frac{18}{r^2}\sum_{I=1}^9\|\dot D_I\|_{\rm HS}^2,
\qquad
\|\dot\phi_A\|^2
\le\frac9{2r^2}\sum_{I=1}^9\|\dot D_I\|_{\rm HS}^2.
}
\tag{11}
\]

For the first inequality use \(\sqrt{8a^2+7b^2}+a+b\le3\sqrt2\sqrt{a^2+b^2}\), where \(a=\|\dot e\|_{\rm HS}\) and \(b^2=\sum_{j\ge2}\|\dot D_j\|_{\rm HS}^2\). For the physical derivative sum it is useful to keep the sharper single-coordinate estimates:

\[
\|A^{-1/2}\dot A A^{-1/2}\|_{\rm HS}
\le
\begin{cases}
(\sqrt8+1)\|\dot D_1\|_{\rm HS}/r,
&\dot D_j=0\ (j\ne1),\\
(\sqrt7+1)\|\dot D_I\|_{\rm HS}/r,
&I\ge2,\ \dot D_j=0\ (j\ne I).
\end{cases}
\tag{12}
\]

## Physical block sum

Now take \(\mathcal H=\operatorname{Hom}(\mathbb C^q,\mathbb C^p)\), \(h=pq\), \(N=p+q\), and \(D_I Z=B_I^+Z-ZB_I^-\). Differentiate in a real Hilbert--Schmidt orthonormal basis of the complete traceless block-diagonal color space. For each spatial index \(I\), the exact identity is

\[
\sum_a\|\partial_{B_I^a}D_I\|_{{\rm HS}(\mathcal H)}^2
=q(p^2-1)+p(q^2-1)+N
=Npq.
\tag{13}
\]

The first two terms come from traceless Hermitian bases in the two blocks: left multiplication by \(t\) has squared Hilbert--Schmidt norm \(q\operatorname{Tr}t^2\), and right multiplication has squared norm \(p\operatorname{Tr}t^2\). The remaining normalized color direction is
\(\operatorname{diag}(\sqrt{q/(pN)}I_p,-\sqrt{p/(qN)}I_q)\).
Its difference operator is \(\sqrt{N/(pq)}I_{\mathcal H}\), with squared Hilbert--Schmidt norm \(N\). This includes rank-one children and the relative center exactly.

Using (4), (12), and (13), the physical flat block kinetic contribution satisfies

\[
\boxed{
\begin{aligned}
\frac1{2N}\sum_{I,a}\|\partial_{B_I^a}\phi_{A(B)}\|^2
&\le\frac{(\sqrt8+1)^2+8(\sqrt7+1)^2}{8}\,
\frac{pq}{r^2}\\
&=\frac{73+4\sqrt2+16\sqrt7}{8}\,
\frac{pq}{r^2}
\le16\frac{pq}{r^2}.
\end{aligned}
}
\tag{14}
\]

For the last inequality, \((\sqrt8+1)^2\le15\) and \((\sqrt7+1)^2\le14\) already bound the numerator by \(127<128\). No internal amplitude, spectral width, transverse commutator, or upper bound on an oscillator frequency occurs. If the ambient coefficient is a larger \(M\) at a nested split, the Gaussian Fisher norm is unchanged and the final kinetic bound acquires the factor \((p+q)/M\).

## Child embedding

Let \(\mathcal O\) be an open block-coordinate domain with ordered gap at least \(r\), and let \(f(B)\) be a smooth compactly supported child wavefunction with any finite fermion and coefficient factors. On the full axial cross space define

\[
(Jf)(B,z)=f(B)\phi_{A(B)}(z),
\qquad
\|Jf\|=\|f\|.
\tag{15}
\]

The pointwise normalization and the first identity in (4) cancel every kinetic cross term. Thus, with \(T_B=-\Delta_B/(2N)\),

\[
q_{T_B}[Jf]
=q_{T_B}[f]
+\int_{\mathcal O}\|f(B)\|^2
\left[\frac1{2N}\sum_{I,a}
\|\partial_{B_I^a}\phi_{A(B)}\|^2\right]dB.
\tag{16}
\]

Every multiplication operator depending only on \(B\), including the slow Yukawa operator on all child fermions, has unchanged expectation. Let \(H_{{\rm ch},m}=T_B+V_{\rm int}+F_{\rm s}+M_m(B)\) be the complete ambient-normalized child operator, including the free relative-center factor, as in the [coherent curvature source](coherent-curvature-form.md#fixed-block-variable). Then

\[
\boxed{
q_{H_{{\rm ch},m}}[f]
\le q_{H_{{\rm ch},m}\otimes I}[Jf]
\le q_{H_{{\rm ch},m}}[f]
+\frac{16pq}{r^2}\|f\|^2.
}
\tag{17}
\]

This is first an identity and inequality on the indicated child core. The nonnegative child Dirichlet form and the bounded added scalar in (16) extend the isometry and (17) to its form closure. No estimate of the bare kinetic term by the child energy is used. The covariance construction transforms naturally under residual block conjugation, so the positive Gaussian and the isometry preserve the corresponding equivariance. This does not impose or recover the full ambient singlet constraint by itself.

## Scope

The estimate differentiates the positive curl precision in fixed raw axial coordinates. It does not differentiate the signed full Hessian, a chosen fermion ground state, or a moving physical normal frame. The earlier [adaptive normal derivative obstruction](adaptive-normal-derivative-obstruction.md) concerns a different compressed oscillator and a weaker rectangular-gap hypothesis; its first difference is not positive invertible, so it does not satisfy (1).

The new isometry uses the full unbounded cross space. The [operator-cap vacuum example](cross-operator-cap.md#frozen-vacuum-and-coverage) shows that its raw-coordinate Gaussian need not have appreciable mass in a fixed row and column cap, even at a commuting background with a strictly maximal distinguished coordinate. Equation (17) therefore does not insert this vacuum into the capped coherent-form theorem without a new support argument.

Finally, the actual angular square contains block derivatives acting on both factors in (15), and those terms are not counted by (16). The scalar curl zero point, the complete fermion dressing, cross quartic and mixed Yukawa terms, and all orbital contributions require their own estimates in a full physical trial state or heat comparison. The result supplies an extensive flat block-derivative bound and a coefficient-one child embedding, while leaving the prescribed thermal limits open.
