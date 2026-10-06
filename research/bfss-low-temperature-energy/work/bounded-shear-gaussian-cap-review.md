# Bounded shear Gaussian cap review

The covariance estimate, net tail, and coefficient-one flat child embedding in [Bounded shear Gaussian cap](bounded-shear-gaussian-cap.md) pass this independent review. The complete [entry](../ENTRY.md) and [problem](../input/problem.md) fix the normalization. The normalized cutoff Fisher cost is inflated by at most the reciprocal retained mass. A direct Wick calculation also gives an extensive raw Gaussian cross-quartic expectation, without a cap.

The physical gradient of a cutoff must include the oblique metric factor. A supported cutoff also needs distinct inner and outer cap radii: its normalization bound uses the tail at the inner radius. Both details are explicit in the source statement.

## Covariance

Let \(\mathcal H=\operatorname{Mat}_{p\times q}(\mathbb C)\), \(N=p+q\), and let the transverse multiplicity be \(1\le s\le8\). Assume

\[
e=e^*\ge rI>0,\qquad M=De^{-1},\qquad \|M\|_{\rm op}\le S,
\qquad G=I+MM^*,\qquad K=C^*C\ge r^2I.
\]

Write \(g=1+S^2\). For the positive solution \(AGA=K\),

\[
r^2I\le K=AGA\le gA^2.
\]

Since \(A>0\), the spectral theorem implies

\[
A\ge\frac r{\sqrt g}I,
\qquad
\boxed{\quad \Sigma=(2NA)^{-1}\le vI,
\qquad v=\frac{\sqrt g}{2Nr}.\quad}
\tag{1}
\]

No commutation between \(A\) and \(G\) was used. This is the covariance of the proper complex Gaussian with density \(|\phi_A|^2\), where \(\phi_A(z)\propto e^{-Nz^*Az}\). The real physical coordinate is \(x=\sqrt2(\operatorname{Re}z,\operatorname{Im}z)\); its covariance is the realification of \(\Sigma\), rather than one half of that matrix.

## Net tail

For a tuple \(Z=(Z_1,\ldots,Z_s)\), put

\[
H(Z)=[Z_1\ \cdots\ Z_s]\in\mathbb C^{p\times sq},
\qquad
V(Z)=\begin{bmatrix}Z_1\\ \vdots\\ Z_s\end{bmatrix}\in\mathbb C^{sp\times q},
\qquad
T(Z)=\max\{\|H(Z)\|_{\rm op},\|V(Z)\|_{\rm op}\}.
\]

Each complex unit sphere in dimension \(d\) has a \(1/4\)-net of cardinality at most \(9^{2d}\), by the usual disjoint-ball volume comparison in real dimension \(2d\). For a matrix \(W\), approximating its two unit test vectors gives

\[
\|W\|_{\rm op}\le2\max_{u,w\ \text{in the two nets}}|u^*Ww|.
\]

For fixed unit \(u,w\), the scalar \(u^*H(Z)w\) is proper complex Gaussian with variance at most \(v\) from (1): its coefficient vector in the full tuple has Euclidean norm one. The same holds for the vertical stack. Thus

\[
\Pr\{|u^*Ww|>a\}\le e^{-a^2/v}.
\]

The horizontal pair of nets has cardinality at most \(9^{2(p+sq)}\); the vertical pair at most \(9^{2(sp+q)}\). Both are bounded by \(9^{2sN}\). A union bound therefore gives exactly

\[
\boxed{\quad
\Pr\left\{T(Z)>\frac L{\sqrt r}\right\}
\le \delta_L
:=2\exp\left[-N\left(\frac{L^2}{2\sqrt{1+S^2}}-2s\log9\right)\right].
\quad}
\tag{2}
\]

The sharper intermediate bound is the same scalar tail multiplied by \(9^{2(p+sq)}+9^{2(sp+q)}\). Correlations among entries and transverse components do not change the estimate. For later normalization one chooses \(L\) such that \(\delta_L<1\). For instance, \(L^2=4\sqrt g(s\log9+1)\) gives \(\delta_L\le2e^{-2N}\).

## Cutoff gradient

Fix constants \(0<L_0<L_1\), independent of \(B\), and define the Lipschitz cutoff

\[
\chi(Z)=
\begin{cases}
1,&\sqrt r\,T(Z)\le L_0,\\
\dfrac{L_1-\sqrt r\,T(Z)}{L_1-L_0},&L_0<\sqrt r\,T(Z)<L_1,\\
0,&\sqrt r\,T(Z)\ge L_1.
\end{cases}
\tag{3}
\]

The two stack operator norms, and their maximum, are 1-Lipschitz in the complex tuple Hilbert--Schmidt norm. Consequently \(T\) is \(1/\sqrt2\)-Lipschitz in the physical real coordinate, and almost everywhere

\[
\boxed{\quad
|\nabla_Y\chi|^2\le\frac{r}{2(L_1-L_0)^2}
\mathbf1_{\{L_0<\sqrt rT<L_1\}}.
\quad}
\tag{4}
\]

The cutoff is compactly supported in the cross space: on its support, \(\sum_i\|Z_i\|_{\rm HS}^2\le\min(p,q)L_1^2/r\). It is invariant under residual block conjugation and real transverse spatial rotation. Its weak derivative suffices for the quadratic-form domain; smooth form-core approximation can be taken after restricting to compact block-coordinate support.

For the full physical principal metric in the ordered chart, \(\partial_B\chi=0\) and the orbital derivative of this invariant scalar is zero, but the cross derivative still enters the oblique square. The exact metric therefore gives

\[
|\nabla_X\chi|^2
=|\nabla_Y\chi|^2+|e^{-1}D^*\nabla_Y\chi|^2
=\langle\nabla_Y\chi,G_{\mathbb R}\nabla_Y\chi\rangle
\le\frac{gr}{2(L_1-L_0)^2}\mathbf1_{\{L_0<\sqrt rT<L_1\}}.
\tag{5}
\]

The real identifications between cross Hermitian and anti-Hermitian coordinates preserve the displayed norm. Equation (5) includes the motion of the ordered spectral projection under a change of the original matrices. Omitting the factor \(g\) would only control the flat cross derivative. This statement controls the cutoff derivative alone; it does not control the live angular derivative of a general child state.

## Normalization and Fisher cost

Let

\[
m(B)=\int\chi^2\phi_{A(B)}^2\,dz,
\qquad
\psi_B(z)=m(B)^{-1/2}\chi(z)\phi_{A(B)}(z).
\tag{6}
\]

On a block domain satisfying the hypotheses above, (2) gives

\[
1-\delta_{L_0}\le m(B)\le1.
\tag{7}
\]

The inner radius \(L_0\), rather than the support radius \(L_1\), appears here. In particular, if the final support cap is \(L/\sqrt r\) and the cutoff is one only up to \(L/(2\sqrt r)\), then the retained-mass exponent uses \(L^2/(8\sqrt g)\), not \(L^2/(2\sqrt g)\).

Because the raw cutoff is independent of \(B\), for any real block direction \(\partial\), differentiation of a normalized vector gives the exact identity

\[
\begin{aligned}
\|\partial\psi_B\|^2
&=\frac{\|\chi\partial\phi_A\|^2}{m}
-\frac{\left(\int\chi^2\phi_A\partial\phi_A\,dz\right)^2}{m^2}\\
&\le\frac{\|\partial\phi_A\|^2}{1-\delta_{L_0}}.
\end{aligned}
\tag{8}
\]

The second term is nonnegative before its subtraction; no estimate of \(\partial m\) is necessary. The Gaussian, cutoff, and normalization are real, so

\[
\langle\psi_B,\partial\psi_B\rangle=0.
\tag{9}
\]

The established [ordered Gaussian Fisher bound](ordered-gaussian-fisher.md) consequently yields

\[
\boxed{\quad
\frac1{2N}\sum_{I,a}\|\partial_{B_I^a}\psi_B\|^2
\le\frac{16pq}{(1-\delta_{L_0})r^2}.
\quad}
\tag{10}
\]

For a child wavefunction \(f(B)\), define \(J_\chi f=f(B)\psi_B(z)\). It is an exact isometry. Equation (9) cancels all mixed flat block derivatives, and every multiplication operator depending only on \(B\) retains its expectation. Thus on the compact child core, and then on its nonnegative complete form closure,

\[
q_{H_{\rm ch}\otimes I}[J_\chi f]
=q_{H_{\rm ch}}[f]
+\int \|f(B)\|^2\frac1{2N}\sum_{I,a}\|\partial_{B_I^a}\psi_B\|^2\,dB.
\tag{11}
\]

This retains the complete flat child Hamiltonian with coefficient one and adds at most (10). The closure assertion concerns that flat child form only. For the full physical form, the source limits its approximation statement to compact child-coordinate support and the compact-core coherent-curvature theorem. It does not estimate the actual additional angular square containing \(C_Y^*P_B\), the fermion-vacuum derivative, or the signed curvature multiplication term.

At fixed \(B\), the positive curl oscillator has ground state \(\phi_A\). Its ground-state transform and (5) also give the precise cutoff excess

\[
q_{H_0}[\psi_B]-E_0(B)
=\frac1{2Nm(B)}\int\phi_A^2\langle\nabla_Y\chi,G_{\mathbb R}\nabla_Y\chi\rangle\,dz
\le\frac{gr\,\delta_{L_0}}{4N(L_1-L_0)^2(1-\delta_{L_0})}.
\tag{12}
\]

This is an oscillator form identity and does not assert cancellation for the full interacting model.

## Quartic moment

There is a useful direct identity for an arbitrary centered proper complex Gaussian \(m\times n\) matrix \(W\), even with correlated entries:

\[
\boxed{\quad
\mathbb E\operatorname{Tr}(WW^*)^2
=\operatorname{Tr}(\mathbb EWW^*)^2
+\operatorname{Tr}(\mathbb EW^*W)^2.
\quad}
\tag{13}
\]

Indeed, expand the left side as \(\sum_{i,j,a,b}\mathbb E[W_{ia}\overline{W_{ja}}W_{jb}\overline{W_{ib}}]\). Proper complex Wick contraction gives

\[
\Sigma_{ia,ja}\Sigma_{jb,ib}+\Sigma_{ia,ib}\Sigma_{jb,ja}.
\]

Summing the first pairing gives the first trace in (13); summing the second gives the second trace. Properness is essential for this exact identity: a nonzero pseudocovariance would add another pairing.

If the full entry covariance obeys \(\Sigma\le vI\), then

\[
\mathbb EWW^*\le nvI_m,\qquad
\mathbb EW^*W\le mvI_n,
\qquad
\mathbb E\operatorname{Tr}(WW^*)^2\le mn(m+n)v^2.
\tag{14}
\]

Apply (14) to the horizontal and vertical stacks, whose entry covariances are unitary reorderings of the same \(\Sigma\). With

\[
R_+=\sum_iZ_iZ_i^*,\qquad R_-=\sum_iZ_i^*Z_i,
\qquad Q=\operatorname{diag}(R_+,R_-),
\]

one obtains

\[
\mathbb E\operatorname{Tr}Q^2
\le psq(p+sq)v^2+spq(sp+q)v^2
=s(s+1)Npqv^2.
\tag{15}
\]

The deterministic [cross-quartic estimate](cross-operator-cap.md#quartic-estimate) is \(V_Y\le N(1-1/s)\operatorname{Tr}Q^2\). Combining it with (1) and (15) proves

\[
\boxed{\quad
\mathbb E_{\phi_A^2}V_Y
\le\frac{(s^2-1)(1+S^2)}4\frac{pq}{r^2}
\le\frac{63(1+S^2)}4\frac{pq}{r^2}.
\quad}
\tag{16}
\]

The first coefficient correctly vanishes for \(s=1\). For the normalized cutoff Gaussian, positivity and \(0\le\chi\le1\) give the same bound divided by \(1-\delta_{L_0}\). Thus the cap is unnecessary for this particular Gaussian expectation, although it still supplies a deterministic support statement and angular coefficient bound needed by other arguments.

The Wick route in (13)–(16) also passed a separate subagent's independent verification, including the reversed index orientation in the second contraction. A second valid proof of (14) adds independent proper Gaussian noise to complete the covariance to \(vI\), then uses convexity of \(\|W\|_{S_4}^4\) and the iid Wick value. Neither proof assumes independent entries of the original Gaussian.

## Scope

The bounded shear condition \(\|De^{-1}\|\le S\) repairs the known raw axial Gaussian cap failure on backgrounds whose obliquity grows with rank. It is an additional domain hypothesis, not a consequence of the ordered gap or maximal distinguished Hilbert--Schmidt coordinate. The results above therefore establish cap support and scalar moment control on that domain, with a compatible coefficient-one flat child embedding. They do not provide coverage of its complement, a uniform live angular estimate, fermion dressing, or the rank-first thermal limit requested by the original problem.
