# Ordered Gaussian Fisher review

The complete [ordered Gaussian Fisher estimate](ordered-gaussian-fisher.md), equations (1)–(17), passes this independent audit. The general directional constant, the sharper physical sum strictly below \(16pq/r^2\), and the coefficient-one child embedding are correct. No missing realification factor or noncommutative ordering assumption was found.

The complete [entry](../ENTRY.md) was read. The physical normalization was checked against the [problem](../input/problem.md), the fixed axial metric against [ordered oblique block kinetic form](ordered-oblique-block-kinetic.md), and the child operator and its nonnegative form against [coherent curvature form](coherent-curvature-form.md#fixed-block-variable). The positive curl potential agrees with the linear-commutator square in [ordered scalar block energy](ordered-scalar-block-energy.md#exact-quartic). This review concerns the frozen positive curl pair and the flat child contribution stated in the source.

## Gaussian normalization

The first eight rows of \(C\) give \(K=C^*C\ge r^2I\), independently of every transverse commutator. The displayed formula for \(A\) is positive and solves \(AGA=K\); conjugating this equation by \(G^{1/2}\) reduces uniqueness to uniqueness of the positive square root of \(G^{1/2}KG^{1/2}\). These operations are smooth on the positive cone.

In raw complex coordinates the physical oscillator is

\[
-\frac1{4N}\nabla_z\cdot G_{\mathbb R}\nabla_z
+N z^*Kz.
\]

Here \(\nabla_z\) means the ordinary real gradient in \((\operatorname{Re}z,\operatorname{Im}z)\). Its Gaussian equation is precisely \(AGA=K\). In physical real coordinates \(x=\sqrt2(\operatorname{Re}z,\operatorname{Im}z)\), the same coefficients are \(G_{\mathbb R}/(2N)\) and \(NK_{\mathbb R}/2\), as stated in the source. The coordinate-volume conversion is constant in the block parameters.

For the normalized wavefunction in source (3), put

\[
B=A^{-1/2}\dot A A^{-1/2},\qquad
\eta=\sqrt{2N}\,A^{1/2}z.
\]

Under its squared density, \(\eta\) is a standard proper complex Gaussian and

\[
\partial\log\phi_A
=\frac12\left(\operatorname{Tr}B-\eta^*B\eta\right),
\qquad
\mathbb E\left(\eta^*B\eta-\operatorname{Tr}B\right)^2
=\operatorname{Tr}B^2.
\]

This proves both identities in source (4), without requiring \([A,\dot A]=0\). Realification doubles the operator Hilbert–Schmidt square, while the real Gaussian derivative formula has coefficient \(1/8\); the resulting complex coefficient is exactly \(1/4\).

## Riccati derivative

Source (6) follows by differentiating \(AGA=K\) and multiplying on both sides by \(A^{-1/2}\). The exact polar factors used in (7) can be written

\[
U=L^{-1/2}A^{-1/2}K^{1/2},\qquad
V=L^{-1/2}A^{1/2}G^{1/2}.
\]

Both are unitary because

\[
A^{-1/2}KA^{-1/2}=A^{1/2}GA^{1/2}=L.
\]

Therefore the normalized Sylvester equation is

\[
BL+LB=L^{1/2}(UQ_KU^*-VQ_GV^*)L^{1/2}.
\]

In an eigenbasis of \(L\), the solution \(B\) multiplies entry \((a,b)\) of \(UQ_KU^*-VQ_GV^*\) by \(\sqrt{\lambda_a\lambda_b}/(\lambda_a+\lambda_b)\le1/2\). This is a Hilbert–Schmidt contraction and proves source (5). The argument applies to arbitrary positive \(G,K\), with no condition-number bound. The constant \(1/2\) is already sharp for a scalar variation with \(\dot G=0\).

## Coefficient derivative

Since \(CK^{-1/2}\) is an isometry, the relative derivative of \(K\) has norm at most \(2\|\dot C\|_{\rm HS}/r\). Each \(\dot e\) occurs in eight separate blocks of \(\dot C\); each transverse \(\dot D_j\) occurs in seven separate curl entries. Thus the multiplicities \(8\) and \(7\) in source (8) are exact.

The inverse derivative in source (9) retains its required order:

\[
\dot M=\dot D e^{-1}-D e^{-1}\dot e e^{-1}
=(\dot D-M\dot e)e^{-1}.
\]

No factor is commuted through \(e\). Moreover,

\[
\|G^{-1/2}\|_{\rm op}\le1,
\qquad
\|G^{-1/2}M\|_{\rm op}\le1,
\qquad
\|e^{-1}\|_{\rm op}\le r^{-1}.
\]

Applying these inequalities to \(\dot G=\dot M M^*+M\dot M^*\) proves (10). With \(a=\|\dot e\|_{\rm HS}\) and \(b^2=\sum_{j=2}^9\|\dot D_j\|_{\rm HS}^2\), combining the two relative derivatives with (5) gives

\[
\|A^{-1/2}\dot A A^{-1/2}\|_{\rm HS}
\le\frac{\sqrt{8a^2+7b^2}+a+b}{r}
\le\frac{3\sqrt2}{r}\sqrt{a^2+b^2}.
\]

This checks the squared constant \(18\) and the Gaussian constant \(9/2\) in (11). Setting \(b=0\), or allowing only one transverse spatial variation and setting \(a=0\), gives the sharper constants in (12).

## Physical sum

The complex operator Hilbert–Schmidt contributions of orthonormal traceless Hermitian bases in the two blocks are \(q(p^2-1)\) and \(p(q^2-1)\). The normalized relative-center direction displayed in the source induces

\[
\dot D=\sqrt{\frac{N}{pq}}I_{\mathcal H},
\qquad
\|\dot D\|_{{\rm HS}(\mathcal H)}^2=N.
\]

Their sum is exactly \(Npq\), including \(p=1\) or \(q=1\). There is no extra factor of two: the parameter basis is orthonormal in the physical real trace metric, while the operator trace here is over the complex rectangular space.

The Gaussian factor \(1/4\), the physical block kinetic coefficient \(1/(2N)\), and source (13) give

\[
\frac1{2N}\sum_{I,a}\|\partial_{B_I^a}\phi_A\|^2
\le
\frac{(\sqrt8+1)^2+8(\sqrt7+1)^2}{8}
\frac{pq}{r^2}
=\frac{73+4\sqrt2+16\sqrt7}{8}\frac{pq}{r^2}.
\]

The first square is less than \(15\), and the second is less than \(14\), so the numerator is less than \(127<128\). This proves the stated bound strictly below \(16pq/r^2\). Replacing the ambient coefficient by \(M\) leaves the Gaussian derivative unchanged and multiplies this kinetic allowance by \((p+q)/M\), as claimed.

## Child embedding

Pointwise normalization proves the isometry (15). For every real block coordinate, differentiation gives

\[
\partial(Jf)=(\partial f)\phi_A+f\,\partial\phi_A.
\]

After integration in \(z\), the mixed term is zero because \(\langle\phi_A,\partial\phi_A\rangle=0\). This proves the exact identity (16) for arbitrary finite fermion and coefficient factors. Multiplication operators depending only on \(B\) retain their expectations whenever those expectations are defined; this includes the complete slow Yukawa operator, internal quartic, and regulator on the stated compact child core.

Consequently, with

\[
F(B)=\frac1{2N}\sum_{I,a}\|\partial_{B_I^a}\phi_A\|^2,
\qquad 0\le F(B)\le\frac{16pq}{r^2},
\]

the complete child form has the exact core identity

\[
q_{H_{{\rm ch},m}\otimes I}[Jf]
=q_{H_{{\rm ch},m}}[f]
+\int_{\mathcal O}F(B)\|f(B)\|^2\,dB.
\]

This proves both sides of (17). In particular the lower bound concerns the complete child form; it does not require its signed fermion multiplication term to be nonnegative separately.

The asserted form extension is valid. For compactly supported smooth \(f\), the matrices \(A(B)\) have uniformly positive lower bounds on its support. Cutoffs in \(z\), independent of \(B\), approximate \(Jf\) in the target child form because this form differentiates only \(B\). Thus \(Jf\) belongs to the target form domain even though its Gaussian factor is not compactly supported. For a sequence Cauchy in the nonnegative complete child form norm, the last identity and the uniform bound on \(F\) make its images Cauchy in the target form norm. Closure gives (17) for the stated Dirichlet form realization. No bound of the bare kinetic energy by the child energy is used.

Residual block conjugation acts unitarily on \(\mathcal H\), conjugates \(G,K,A\) by the induced eightfold action, and preserves the Gaussian determinant. Hence \(\phi_{A(B^g)}(gz)=\phi_{A(B)}(z)\), proving the asserted preservation of residual equivariance on invariant domains.

## Scope

The source consistently uses the positive curl matrix \(K=C^*C\), not the signed full quadratic Hessian. Its derivative is taken in fixed raw axial coordinates. The [earlier moving-normal obstruction](adaptive-normal-derivative-obstruction.md) uses a different compressed oscillator and a singular first difference, so it does not contradict this theorem.

Equations (15)–(17) use the full unbounded cross space and estimate only the flat child form. They provide no cap localization, live angular estimate, fermion-vacuum derivative bound, complete interacting trial-energy bound, or heat comparison. The stated limitations are necessary and retained. All seventeen equations pass; no source correction is required.
