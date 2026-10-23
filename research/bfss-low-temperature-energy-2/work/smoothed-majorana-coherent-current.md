# Smoothed Majorana coherent current

The globally filtered three-creation source with the bounded spectral probe can be estimated in the actual Gibbs state with an infrared window \(R(s)=s^{-\alpha}\), \(\alpha>1/4\). In particular, the estimate permits \(1/4<\alpha<1/2\). It improves the radius-limited exponent in [soft current Yukawa transfer](soft-current-yukawa-transfer.md) for the same source. Uniform clipping extends the estimate to globally Lipschitz probes of at most linear growth, with constants depending only on their Lipschitz constant.

The source is an ordinary commutator of a slow Majorana and a bounded cubic fermion operator. Ordinary KMS transfers the Hamiltonian commutator to that Majorana. Gaussian smoothing of the Majorana, followed by the completely positive anti-Wick inequality, controls its full kinetic thermal norm. The Yukawa commutator is bounded by the physical commutator potential, and equivariance preserves this bound exactly after smoothing. No spectral gap for the full Yukawa operator is assumed.

The [entry](../ENTRY.md) was read in full. The source and fixed filter convention are from [soft spectral coherent current](soft-spectral-coherent-current.md). The coherent-state normalization is that of [coherent-state current transfer](coherent-state-current-transfer.md). The separate [linear Majorana calculation](linear-majorana-coherent-current.md) needs no smoothing and has a simpler bound; its probe is \(v=X_1\), rather than the bounded probe treated here.

## Exact source commutator

Let \(x=X_1\), \(n=N^2-1\), and use the three fixed filters supported respectively in \([-3,-2]\), \([-1/2,1/2]\), and \([2,3]\). For a scale \(R>0\) and shift \(\theta\), put

\[
v(x)=\left[Rf\!\left(\frac{x-\theta I}{R}\right)\right]_0,
\qquad L_f=\|f'\|_\infty,
\qquad \zeta_\beta(x)=v(x)\cdot\psi_\beta.
\tag{1}
\]

Here \(f\) is the same bounded smooth real probe used in the soft spectral note. The trace-free projection is orthogonal in Hilbert–Schmidt norm. Functional calculus gives

\[
\|dv(x)[h]\|_{\rm HS}\le L_f\|h\|_{\rm HS},
\qquad [x,v(x)]=0,
\qquad
\|v(x)\|_{\rm HS}\le R\sqrt N\|f\|_\infty.
\tag{2}
\]

Use \(q_{abc;\beta\gamma}^\dagger\) for the creator triple of the soft spectral note and \(q_{abc;\beta\gamma}\) for its adjoint. For each of the sixteen slow spin labels, define the odd anti-Hermitian operator

\[
K_{R,\beta}(x)
=\sum_{\substack{a,b,c\\s_\gamma=-s_\beta}}
\frac{\varphi_{1,a}\varphi_{2,b}\varphi_{3,c}}{8r_{ac}}
\left(q_{abc;\beta\gamma}^\dagger
-q_{abc;\beta\gamma}\right).
\tag{3}
\]

The filters and denominator in (3) are exactly those in the original source; \(K_{R,\beta}\) is not smoothed. It is globally smooth and gauge invariant through its intrinsic matrix-functional-calculus formula.

Every creator in (3) is off diagonal in the eigenframe of \(x\), while the coefficient of \(\zeta_\beta\) is diagonal. Hence

\[
\{\zeta_\beta,K_{R,\beta}\}=0,
\qquad
\boxed{
\mathcal A_R
=\sum_{\beta=1}^{16}K_{R,\beta}\zeta_\beta
=-\frac12\sum_{\beta=1}^{16}
[\zeta_\beta,K_{R,\beta}].
}
\tag{4}
\]

This is the ordinary commutator. For example, the adjoint of \(q^\dagger\zeta\) is \(\zeta q=-q\zeta\), which fixes the minus sign in (3)–(4). Both sides of (4) are Hermitian.

The full cubic CAR norm and the separation \(r_{ac}\ge4R\) give

\[
\boxed{
\|K_{R,\beta}(x)\|
\le\frac{N^{3/2}}{12\sqrt3\,R}.
}
\tag{5}
\]

Indeed each opposite-spin quadrature has norm at most \(N^{3/2}/(3\sqrt3)\), its coefficient is bounded by \(1/(32R)\), and there are eight opposite-spin labels. The positive filter factors are CAR contractions. Equation (5) is a full fermion-operator bound, not a vacuum-column or fermion-trace estimate.

## Smoothing only the slow Majorana

Let \(\sigma^2=a/N\), where \(a>0\), and let \(\gamma_\sigma\) be the centered Gaussian on the real traceless-Hermitian coordinate space with covariance \((\sigma^2/2)I\). Define

\[
v_\sigma(x)=\int v(x-z)\,d\gamma_\sigma(z),
\qquad
\zeta_{\beta,\sigma}=v_\sigma\cdot\psi_\beta.
\tag{6}
\]

The Gaussian is invariant under color conjugation, so \(v_\sigma\) is gauge equivariant. Every unitary commuting with \(x\) therefore also commutes with \(v_\sigma(x)\). This implies

\[
\boxed{[x,v_\sigma(x)]=0}
\tag{7}
\]

also when \(x\) has degenerate eigenvalues: its centralizer forces \(v_\sigma\) to be scalar on each degenerate eigenspace. Consequently \([F_1,\zeta_{\beta,\sigma}]=0\). The smoothed Majorana remains bounded, Hermitian, odd, and physical.

By the Majorana norm identity and (2),

\[
\begin{aligned}
\|\zeta_{\beta,\sigma}-\zeta_\beta\|
&=\frac1{\sqrt2}\|v_\sigma-v\|_{\rm HS}\\
&\le\frac{L_f}{\sqrt2}\mathbb E|Z|
\le\frac{L_f}{2}\sqrt{\frac{an}{N}}.
\end{aligned}
\tag{8}
\]

Set

\[
\widetilde{\mathcal A}_{R,\sigma}
=-\frac12\sum_\beta
[\zeta_{\beta,\sigma},K_{R,\beta}].
\]

Equations (5) and (8) give the explicit source error

\[
\boxed{
\frac{\|\mathcal A_R-\widetilde{\mathcal A}_{R,\sigma}\|}{N^2}
\le\frac{2L_f}{3\sqrt3\,R}\sqrt a.
}
\tag{9}
\]

Thus the final estimate below concerns the original unsmoothed source (4). No derivative of \(K_{R,\beta}\), and hence no derivative of its spectral filters, is introduced by this source replacement.

## Completely positive kinetic estimate

Use the coherent states in the \(n\) real \(X_1\) coordinates,

\[
\phi_{x,p}(y)
=(\pi\sigma^2)^{-n/4}
e^{-|y-x|^2/(2\sigma^2)+ip\cdot(y-x)},
\qquad d\mu=\frac{dx\,dp}{(2\pi)^n}.
\]

The coherent-state transform \(V\), defined by \((V\Psi)(x,p)=\langle\phi_{x,p},\Psi\rangle_{X_1}\), is an isometry. For an operator-valued symbol \(b(x,p)\), its anti-Wick quantization is

\[
\mathcal Q_\sigma(b)=V^*M_bV.
\tag{10}
\]

This map is unital and completely positive on bounded symbols. On the natural form domain the same isometry proves the inequality needed for an unbounded linear momentum symbol:

\[
\boxed{
\|\mathcal Q_\sigma(b)\Psi\|^2
\le\langle\Psi,\mathcal Q_\sigma(b^*b)\Psi\rangle.
}
\tag{11}
\]

It follows directly from \(\|V^*\|=1\); no scalar-direction-to-block-matrix implication is involved.

For

\[
b_\beta(x,p)=p\cdot\nabla_x\zeta_\beta(x),
\]

the exact anti-Wick identity gives

\[
[T_1,\zeta_{\beta,\sigma}]
=-\frac iN\mathcal Q_\sigma(b_\beta),
\qquad T_1=\frac{P_1^2}{2N}.
\tag{12}
\]

The square of a real Majorana linear combination is scalar. Equations (2) and (12) therefore imply pointwise

\[
b_\beta(x,p)^2
=\frac12\|dv(x)[p]\|_{\rm HS}^2I
\le\frac{L_f^2}{2}|p|^2I.
\]

Moreover \(\mathcal Q_\sigma(|p|^2)=P_1^2+n/(2\sigma^2)\). Applying (11) proves the full quadratic-form estimate

\[
\boxed{
[T_1,\zeta_{\beta,\sigma}]^*
[T_1,\zeta_{\beta,\sigma}]
\le\frac{L_f^2}{2N^2}
\left(P_1^2+\frac{n}{2\sigma^2}\right).
}
\tag{13}
\]

The commutator is the full Cartesian kinetic commutator. Its second derivative, orbit derivative and moving-frame contributions have all been included by (12). Since the Majorana depends only on \(X_1\), it commutes with the other eight kinetic blocks.

For the actual physical Gibbs density, write

\[
\|A\|_+^2=\frac12\operatorname{Tr}\rho(A^*A+AA^*),
\qquad t_N=\frac{\langle T\rangle}{N^2}.
\]

The kinetic commutator is anti-Hermitian, so its symmetrized thermal norm equals its ordinary squared norm. Equation (13) gives

\[
\boxed{
\|[T,\zeta_{\beta,\sigma}]\|_+^2
\le L_f^2N\left(t_N+\frac1{4a}\right).
}
\tag{14}
\]

The coherent-state transform acts on the ambient Cartesian Hilbert space. Extending the actual singlet density by zero gives a positive ambient density, so (11)–(14) apply to it. Gauge equivariance of the Majorana ensures that the subsequent KMS identity remains an identity on the physical singlet space.

## Potential-weighted Yukawa estimate

For any Hermitian \(Y\) and \(A\), the divided-difference formula gives

\[
\|[Y,v(A)]\|_{\rm HS}\le L_f\|[Y,A]\|_{\rm HS}.
\tag{15}
\]

The smoothed field is gauge equivariant and has the same global Hilbert–Schmidt Lipschitz constant. Apply its Lipschitz inequality to \(x\) and \(e^{itY}xe^{-itY}\), use equivariance, divide by \(|t|\), and send \(t\to0\). Thus

\[
\boxed{
\|[Y,v_\sigma(x)]\|_{\rm HS}\le L_f\|[Y,x]\|_{\rm HS}.
}
\tag{16}
\]

This orbit argument removes the radius error of the earlier Gaussian Jensen bound. The [full tuple estimate](equivariant-majorana-current.md) uses the same mechanism.

The Yukawa commutator with a Majorana is again Majorana-linear. For a fixed spin label \(\beta\), the vectors \(\Gamma^i e_\beta\) are orthonormal: when \(i\ne j\), \(\Gamma^i\Gamma^j\) is real antisymmetric. Together with (7), this gives the exact scalar square

\[
[F,\zeta_{\beta,\sigma}]^*
[F,\zeta_{\beta,\sigma}]
=\frac12\sum_{i=2}^9
\|[X_i,v_\sigma(X_1)]\|_{\rm HS}^2I.
\tag{17}
\]

Put

\[
V=\frac N2\sum_{i<j}\|[X_i,X_j]\|_{\rm HS}^2,
\qquad
v_N=\frac{\langle V\rangle}{N^2}.
\]

Equations (16)–(17) prove

\[
\boxed{
\|[F,\zeta_{\beta,\sigma}]\|_+^2
\le L_f^2N v_N.
}
\tag{18}
\]

The complete Yukawa bound uses only the actual commutator potential. No radius moment remains.

## Ordinary KMS transfer

For the actual ordinary Gibbs trace, use the Duhamel convention

\[
(A,B)_{\rm D}
=\int_0^1\operatorname{Tr}
\bigl(\rho^{1-u}A^*\rho^uB\bigr)\,du.
\]

The usual spectral identity is

\[
\langle[A,B]\rangle
=\beta\,([H,A^*],B)_{\rm D}.
\tag{19}
\]

Duhamel Cauchy–Schwarz and the logarithmic-mean bound by the arithmetic mean give

\[
|\langle[A,B]\rangle|
\le\beta\|[H,A^*]\|_+\|B\|_+.
\tag{20}
\]

This is the ordinary, ungraded identity, also when both observables are odd. No supertrace or parity cancellation is used. The bounded physical \(\zeta_{\beta,\sigma}\), bounded physical \(K_{R,\beta}\), and the finite thermal commutator norms in (14), (18) justify (19)–(20) by energy truncation. In particular, (20) does not require estimating \([H,K_{R,\beta}]\).

Scalar bosonic potentials commute with the Majorana. Combining (14) and (18) by the thermal triangle inequality yields

\[
\|[H,\zeta_{\beta,\sigma}]\|_+
\le L_f\sqrt N
\left[\sqrt{t_N+\frac1{4a}}
+\sqrt{v_N}\right].
\tag{21}
\]

Apply (20) to the sixteen commutators in \(\widetilde{\mathcal A}_{R,\sigma}\), use (5), and finally restore the original source by (9). The complete estimate is

\[
\boxed{
\frac{|\langle\mathcal A_R\rangle_{\beta,s}|}{N^2}
\le\frac{2L_f}{3\sqrt3\,R}
\left\{
\beta\left[\sqrt{t_N+\frac1{4a}}
+\sqrt{v_N}\right]
+\sqrt a
\right\}.
}
\tag{22}
\]

This controls the same bounded-probe source as the soft spectral note, with its original filters and slow coefficient. The source error, complete kinetic commutator, and complete Yukawa commutator are all included. Every expectation is taken in the original interacting singlet Gibbs state.

## Probe of at most linear growth

The bound extends to

\[
v(x)=[g(x)]_0
\tag{22a}
\]

for any globally Lipschitz real scalar function \(g\), with \(L_f\) in (22) replaced by \(\operatorname{Lip}(g)\). No bound on \(\sup|g|\) enters the final estimate. This includes functions depending on the mass or band parameters, provided their stated Lipschitz constants are retained.

For a precise reduction, choose smooth bounded scalar clipping functions \(\eta_M\) with \(|\eta_M'|\le1\) and \(\eta_M(u)\to u\), and set \(g_M=\eta_M\circ g\). If needed, a scalar convolution first makes \(g_M\) smooth without increasing its Lipschitz constant. Subtracting the scalar \(g_M(0)I\) before the orthogonal trace-free projection proves

\[
\boxed{
\|[g_M(x)]_0\|_{\rm HS}
\le \operatorname{Lip}(g)\|x\|_{\rm HS},
}
\tag{22b}
\]

uniformly in \(M\). At each fixed matrix, \([g_M(x)]_0\to[g(x)]_0\). Since the cubic operators \(K_{R,\beta}\) are bounded and the actual positive-mass Gibbs state has a finite second position moment, dominated convergence gives convergence of the corresponding source expectations. Apply (22) to the bounded probes and pass to this limit. All constants in that inequality depend only on the Lipschitz constant, so the same bound follows for (22a). This avoids assuming an unbounded KMS identity before its thermal domain is established.

For completeness, the smoothed field itself still has at most linear growth with the same constant. Equivariance and trace removal give \(v_\sigma(0)=0\), while Gaussian convolution preserves the Hilbert–Schmidt Lipschitz constant. Thus \(\|v_\sigma(x)\|_{\rm HS}\le\operatorname{Lip}(g)\|x\|_{\rm HS}\). The commutation argument (7) and the potential estimate (16) remain valid.

The proof uses the cubic source only through the ordinary-commutator representation (4), physical boundedness, and the norm estimate (5). Keep the cubic norm scale \(G\) independent of the scalar probe scale: if a family with the same sixteen slow-spin labels satisfies

\[
\|K_\beta\|\le\kappa\frac{N^{3/2}}G,
\qquad \operatorname{Lip}(g)\le L_f,
\]

then the same proof gives

\[
\boxed{
\frac{|\langle\mathcal A\rangle|}{N^2}
\le\frac{8\kappa L_f}{G}
\left\{
\beta\left[\sqrt{t_N+\frac1{4a}}
+\sqrt{v_N}\right]+\sqrt a
\right\}.
}
\tag{22c}
\]

The special case (22) has \(G=R\) and \(\kappa=1/(12\sqrt3)\). The present note does not infer a bound independent of the number of spectral bands from the three-filter calculation.

## Mass scale below the mass length

Let \(L(s)=1+\log(1/s)\), \(0<s\le1\). The established actual Gibbs moment estimates on a compact positive temperature interval are

\[
t_N+v_N\le C s^{-1/2}L(s)^{1/2},
\tag{23}
\]

Choose

\[
\boxed{a(s)=1.}
\tag{24}
\]

The kinetic localization cost and source smoothing error are then bounded constants. Equation (22) therefore yields

\[
\boxed{
\frac{|\langle\mathcal A_R\rangle_{\beta,s}|}{N^2}
\le\frac{C_f}{R}\,s^{-1/4}L(s)^{1/4}.
}
\tag{25}
\]

The constant is independent of rank and the spectral shift \(\theta\), and is uniform on that temperature interval. For \(R(s)=s^{-\alpha}\),

\[
\boxed{
\frac{|\langle\mathcal A_{R(s)}\rangle_{\beta,s}|}{N^2s}
\le C_f s^{\alpha-5/4}L(s)^{1/4},
\qquad \alpha>\frac14.
}
\tag{26}
\]

This is integrable at zero. It permits every \(1/4<\alpha<1/2\), so this filtered-channel estimate no longer conflicts with a separate condition \(sR(s)^2\to0\).

The fixed smoothing scale already gives this exponent. No radius estimate is required by the sharpened bound.

There is a useful conditional version for a smooth staircase probe. Suppose a source has the commutator representation (4), a cubic bound \(\|K_\beta\|\le\kappa N^{3/2}/G\) uniform in the number of bands, and a scalar probe with

\[
\operatorname{Lip}(g)\le C_g\frac{\mathsf L}{R},
\]

where \(\mathsf L\) is the band spacing and \(R\) is the transition or separation scale. The at-most-linear extension then gives

\[
\boxed{
\frac{|\langle\mathcal A\rangle|}{N^2s}
\le C\frac{\mathsf L}{GR}
s^{-5/4}L(s)^{1/4}.
}
\tag{27}
\]

If only \(G=R\) is available, setting \(R=s^{-\alpha}\), \(\mathsf L=s^{-\gamma}\) gives the sufficient condition \(2\alpha-\gamma>1/4\). If the cubic outer-edge separation instead supplies \(G=\mathsf L\), the factor in (27) improves to \(1/R\), and it is enough to choose

\[
\boxed{\frac14<\alpha<\gamma<\frac12.}
\tag{28}
\]

This permits both \(R<\mathsf L\) and \(s\mathsf L^2\to0\). For example, \(\alpha=3/8\), \(\gamma=7/16\) gives \(Cs^{-7/8}L(s)^{1/4}\) under the stronger \(G=\mathsf L\) cubic bound; with only \(G=R\), the same exponents give \(Cs^{-15/16}L(s)^{1/4}\). The uniform cubic bound and source reconstruction in this corollary are explicit additional premises; their validity for an all-band cover is not proved by (27).

## Scope

This argument controls a specified globally filtered three-creation channel. Recovering the full coherent current still requires a filter cover with controlled overlap and source reconstruction. The pair, number-conserving, angular and potential pieces of the complete current remain separate.

The proof neither assumes a full-\(F\) frequency gap nor constructs a full-\(F\) homological inverse. It retains the ordinary thermal coherence through KMS and uses positivity of the actual density in the completely positive kinetic estimate. No claim about the original ordered low-temperature limits follows from this channel estimate alone.
