# Normal cutoff Gram

A compact matrix source admits an operator lower bound for the flavor-averaged cutoff Gram matrix, uniformly over every vector and every external correlation in that source. Its normalization defines an equivariant quantum channel with a controlled entropy loss. The channel need not be an isometry into the physical Hilbert space. This conditional result does not supply the required compact charged source at the useful BFSS energy scale.

The complete [entry](../ENTRY.md) was read. The normal frame and static dilation are those of [normal-screen-frame.md](normal-screen-frame.md) and [normal-screen.md](normal-screen.md). Their Gaussian carrier is not assumed to have compact matrix support.

The complete equations (1)–(19) passed the [independent review](normal-cutoff-gram-review.md).

The later [compact screen source](compact-screen-source.md) constructs such a charged source in the reference coordinate space, with a Casimir-linear kinetic bound. Its transport still incurs the scale loss identified below, so that construction does not close the physical application of this theorem.

## Haar estimate

Equip complex rectangular matrices with the Hilbert–Schmidt norm. Let \(T:M_{n,r}(\mathbb C)\to M_{n,s}(\mathbb C)\) be complex linear, with Hilbert-space operator norm at most \(t>0\). For fixed \(Y\) with \(\|Y\|_{\rm op}\le b\), Haar measure on \(U(r)\) satisfies

\[
\int_{U(r)}
\mathbf1_{\{\|T(Yg)\|_{\rm op}>a\}}\,dg
\le
2\exp\left\{2(n+s)\log9-\frac{ra^2}{16b^2t^2}\right\}.
\tag{1}
\]

There is no assumption that \(T\) respects the left matrix index.

Let \(G\) be a square complex Gaussian matrix with independent entry variance \(1/r\). Its polar decomposition is \(G=gP\), where \(g\) is Haar and independent of \(P\). Unitary invariance gives \(\mathbb EP=\alpha1\). For an eigenvalue chosen uniformly from the empirical singular-value distribution, denoted \(S\), Wick contraction gives

\[
\mathbb ES^2=1,\qquad \mathbb ES^4=2,\qquad
\alpha=\mathbb ES\ge\frac{(\mathbb ES^2)^{3/2}}
{(\mathbb ES^4)^{1/2}}=\frac1{\sqrt2}.
\tag{2}
\]

The inequality is interpolation between the first, second, and fourth moments. Jensen, conditional on \(g\), therefore gives for every \(\theta\ge0\)

\[
\int \exp\{\theta\|T(Yg)\|_{\rm op}^2\}\,dg
\le
\mathbb E\exp\{2\theta\|T(YG)\|_{\rm op}^2\}.
\tag{3}
\]

The complex Gaussian vector \(X=T(YG)\) has covariance bounded by
\(\sigma^2 1\), where \(\sigma^2=b^2t^2/r\). Take \(1/4\)-nets of the complex unit spheres of \(\mathbb C^n,\mathbb C^s\), with respective sizes at most \(9^{2n},9^{2s}\). The elementary bilinear approximation gives
\(\|X\|_{\rm op}\le2\max_{u,v}|u^*Xv|\).
Each scalar \(u^*Xv\) is a proper centered complex Gaussian of variance at most \(\sigma^2\); hence

\[
\mathbb E\exp\left\{\frac{\|X\|_{\rm op}^2}{8\sigma^2}\right\}
\le
\sum_{u,v}\mathbb E\exp\left\{\frac{|u^*Xv|^2}{2\sigma^2}\right\}
\le 2\,9^{2(n+s)}.
\tag{4}
\]

Set \(\theta=(16\sigma^2)^{-1}\) in (3) and use Markov's inequality. This proves (1) by finite-dimensional Gaussian calculations.

## Operator Gram

Let \(E\) be a finite-dimensional Hilbert space, including any finite fermion factor, and let
\(Q:E\to L^2(M_{n,r})\otimes\mathcal F\) be an isometry whose image is supported in \(\|Y\|_{\rm op}\le b\). All its vectors have this support; an expectation bound for one density matrix does not suffice.

Let \(T_A\) be a smooth injective complex-linear coordinate map onto its image, with \(\|T_A\|\le t\). Its coordinate pushforward, including the positive determinant normalization, is a unitary map \(\mathfrak U_{T_A}\) onto the corresponding normal fiber. Let \(R_g\) be the coordinate right action and put

\[
J_g(A)=\mathfrak U_{T_A}R_gQ,\qquad
K_g(A)=\chi J_g(A),\qquad
\mathsf G(A)=\int K_g(A)^*K_g(A)\,dg.
\tag{5}
\]

The cutoff \(0\le\chi\le1\) equals one for \(\|Z\|_{\rm op}\le a_0\) and vanishes for \(\|Z\|_{\rm op}\ge a_1\), where \(0<a_0<a_1\). Pulling the coordinate integral back gives exactly

\[
\mathsf G(A)
=Q^*\left[\int M_{\chi(T_A(Yg))^2}\,dg\right]Q.
\tag{6}
\]

The convention for \(R_g\) can replace \(g\) by \(g^{-1}\), which does not affect Haar integration. Applying (1) pointwise in \(Y\), then integrating against arbitrary \(E\)-valued coordinate densities, proves

\[
(1-\varepsilon)1_E\le\mathsf G(A)\le1_E,\qquad
\varepsilon=
2\exp\left\{2(n+s)\log9-\frac{ra_0^2}{16b^2t^2}\right\}<1.
\tag{7}
\]

This is an operator inequality before choosing a density matrix. It remains valid after tensoring with an arbitrary external Hilbert space.

Put \(s_0=1-\varepsilon\) and

\[
\widetilde K_g(A)=K_g(A)\mathsf G(A)^{-1/2},\qquad
\Phi_A(\rho)=\int\widetilde K_g(A)\rho\widetilde K_g(A)^*\,dg.
\tag{8}
\]

Then \(\Phi_A\) is completely positive and trace preserving. The family \((\widetilde K_g)_g\) defines an isometry into the direct integral of copies of the output fiber, but an individual \(\widetilde K_g\) need not be isometric. No auxiliary \(g\)-coordinate is asserted to be a physical BFSS degree of freedom. The physical output in (8) is the mixture obtained after discarding that label.

There is nevertheless the useful operator bound

\[
\Phi_A(1_E)
\le s_0^{-1}\int \chi J_gJ_g^*\chi\,dg
\le s_0^{-1}1.
\tag{9}
\]

Monotonicity of relative entropy, applied to \(\rho\) and \(1_E/\dim E\), now gives

\[
S(\Phi_A(\rho))\ge S(\rho)+\log s_0.
\tag{10}
\]

If the output entropy is infinite the inequality has the usual extended meaning. The proof applies to every finite-dimensional restriction of a larger source space, including finite-rank trial densities in the full corner-plus-carrier Hilbert space. Extension to infinite-rank states requires the corresponding entropy-domain argument; it is not inferred merely from trace-norm convergence.

Suppose the input embedding, coordinate map, and cutoff intertwine the retained \(U(n)\times U(1)\) action, and the flavor rotations commute with this action. More explicitly, if \(V_h\) and \(U_h\) are the input and output actions, require \(J_g(hA)V_h=U_hJ_g(A)\) for each \(g\), and require the corresponding cutoff covariance. Then (6) is covariant in \(A\), its inverse square root is covariant, and every normalized Kraus map preserves the required residual equivariance of sections. This is stronger than covariance of the averaged channel: covariance alone would preserve invariant density matrices but need not preserve singlet support. No color average is made.

## Gram derivative

There is a derivative bound which does not confuse normalization with the derivative energy of the whole output state. Suppose \(Q\) is independent of \(A\). Write
\(\chi_{A,g}(Y)=\chi(T_A(Yg))\), and assume on its fixed compact source

\[
\sum_j|\partial_j\chi_{A,g}(Y)|^2\le B_A
\quad\text{for all }g,Y.
\tag{11}
\]

The index \(j\) runs over an orthonormal real corner-coordinate frame. Since the cutoff has a constant plateau, its derivative vanishes wherever \(\|T_A(Yg)\|_{\rm op}\le a_0\). Differentiating (6) and using the operator Cauchy inequality gives the stronger estimate

\[
\partial_j\mathsf G
=2Q^*\int M_{\chi_{A,g}\partial_j\chi_{A,g}}\,dg\,Q,
\qquad
\sum_j(\partial_j\mathsf G)^2\le4B_A\varepsilon^2 1_E.
\tag{12}
\]

For detail, define \(W_{\rm bad}v(g,Y)=\mathbf1_{\rm bad}\chi_{A,g}(Y)(Qv)(Y)\) and \(Z_jv(g,Y)=(\partial_j\chi_{A,g})(Y)(Qv)(Y)\), with the direct-integral Hilbert space over \(g,Y\) as target. Equation (1) gives \(W_{\rm bad}^*W_{\rm bad}\le\varepsilon1\), while (11) and the same bad-set estimate give \(\sum_j Z_j^*Z_j\le B_A\varepsilon1\). Since \(\partial_j\mathsf G=2W_{\rm bad}^*Z_j\), (12) follows. Without a plateau-supported derivative the weaker factor \(4B_A\) remains valid.

The resolvent representation of the inverse square root then proves

\[
\sum_j\|(\partial_j\mathsf G^{-1/2})v\|^2
\le\frac{B_A\varepsilon^2}{s_0^3}\|v\|^2.
\tag{13}
\]

Indeed,
\[
D\mathsf G^{-1/2}[H]
=-\frac1\pi\int_0^\infty
u^{-1/2}(\mathsf G+u)^{-1}H(\mathsf G+u)^{-1}\,du,
\]
and Minkowski's inequality for the direct sum over \(j\), (12), and
\(\pi^{-1}\int_0^\infty u^{-1/2}(s_0+u)^{-2}du=(2s_0^{3/2})^{-1}\)
give (13).

For a cutoff with Hilbert–Schmidt Lipschitz constant \(L_\chi\), a sufficient condition for (11) is

\[
\sum_j(D_jT_A)^*D_jT_A\le d_A1,
\qquad
B_A=L_\chi^2d_A r b^2.
\tag{14}
\]

This follows from \(\|Y\|_{\rm HS}^2\le rb^2\). Smooth invariant approximations to an operator-norm cutoff may be used with slightly separated inner and outer radii. The derivative of the actual coordinate map \(J_g(A)\), including its adaptive dilation, is absent from (12) only because (6) is an exact pulled-back identity. It is still present in the kinetic energy of \(\widetilde K_g(A)\psi(A)\). Equations (11)–(14) do not bound that derivative.

For example, after a squared triangle estimate with parameter \(\eta>0\), the contribution from differentiating \(\mathsf G^{-1/2}\) alone is at most
\[
\frac{1+\eta^{-1}}{2M}\frac{B_A\varepsilon^2}{s_0^3}\|\psi(A)\|^2.
\tag{15}
\]
The other differentiated factor must be estimated separately on \(\mathsf G^{-1/2}\psi\); replacing it by the old averaged density without justification is not allowed.

## Full normal support and scale

Assume \(1\le q\le n\) and \(M=n+q\). The cross fiber is only part of the actual normal space. Its real dimension is \(16nq\), while the fixed-spectator normal block has dimension \(8(q^2-1)\) and the relative center has dimension nine. At a fixed block representative the latter two spaces are independent of \(A\). Choose smooth normalized scalar functions in those spaces whose respective block operator norms are less than \(a/3\). Taking the cross cutoff radius \(a_1<a/3\) makes the tensor product supported in
\[
\max_I\|Y_I^{\rm full}\|_{\rm op}<a.
\tag{16}
\]
These extra normalized factors do not alter the Gram matrix or its corner derivative. Their extension along the group orbit is by the actual adjoint action; discarding either normal space would fail to define a wavefunction for the full ambient Lebesgue measure.

They can be chosen with kinetic energy at most
\[
\frac{C}{M}\left(\frac{q^3+1}{a^2}+
\frac1{qa^2}\right).
\tag{17}
\]
For the spectator normal block, start with the Euclidean Gaussian of precision \(Cq/a^2\). Projection onto this fixed linear normal space decreases its covariance. A \(1/4\)-net of the complex \(q\)-sphere gives an exponentially small tail outside a fixed fraction of the desired operator-norm radius, once the numerical precision constant is large. Multiplication by a smooth cutoff of gradient \(O(a^{-1})\), followed by scalar normalization, costs \(O((Ma^2)^{-1})\). Its uncut kinetic energy is \(O(q^3/(Ma^2))\). For \(q=1\) this block is absent.

For the center use the unit Hilbert–Schmidt generator
\(\operatorname{diag}(\sqrt{q/(nM)}1_n,-\sqrt{n/(qM)}1_q)\).
Its operator norm is at most \(q^{-1/2}\) when \(n\ge q\). A nine-dimensional smooth scalar function supported at Euclidean radius \(O(a\sqrt q)\) has kinetic energy \(O((Mqa^2)^{-1})\), proving (17). These are support and kinetic estimates only; the complete potential and orbit-connection energy remain separate.

Let \(h>0\) be a uniform lower bound for \(\min(c(A),g)\) on the chosen corner support. The [improved reach](fixed-spectator-reach.md) and shape bound allow
\[
a=\frac{\kappa\sqrt h}{24},\qquad 0<\kappa<\frac12,
\qquad \|S_Y\|\le\kappa.
\tag{18}
\]
The radii in the derivative statement are fixed from this uniform lower bound. If they are instead chosen to depend on \(A\), their derivatives must be included in (11); (14) alone no longer suffices. Choose fixed inner and outer fractions, for example \(a_0=a/8\), \(a_1=a/4\). For the scaled expander regime \(h\asymp\Lambda^2\zeta\), \(\zeta=q/n\), the cross part of (7) with \(r=8q,s=9q\) becomes exponentially effective when
\[
b^2t^2\le C_*\frac{r}{n+s}a^2
\asymp C_*\kappa^2\Lambda^2\zeta^2
\tag{19}
\]
for a sufficiently small absolute \(C_*>0\). This is a sufficient compact-source condition, not a statement about the Gaussian carrier in the screen source.

The loss of a factor \(\zeta\) in (19) is material. If a compact source has the usual localization kinetic scale \(qn/b^2\), imposing (19) with fixed \(t\) leads to normalized cost of order \(1/(\kappa^2\Lambda^2\zeta)\). That cost is incompatible with simultaneously making the spectator classical cost \(\zeta\Lambda^4\) tend to zero. Thus this generic Haar estimate does not by itself provide the needed recovery theorem. A sharper representation-sensitive support estimate, or a different charged source with an appropriate kinetic bound, is still necessary.

The geometric horizontal comparison remains the one in [spectator-horizontal-jacobian.md](spectator-horizontal-jacobian.md): its bare kinetic coefficient can be \((1+\delta)/(1-\kappa)^2\), with scalar allowance \(288(1+\delta^{-1})(1-\kappa)^{-2}\mathcal R(D)\). Sending \(\kappa,\delta\) to zero therefore also requires control of the source, Gram, adaptive derivative, and this growing scalar allowance in one trial state. No complete BFSS energy or entropy recovery is established here.
