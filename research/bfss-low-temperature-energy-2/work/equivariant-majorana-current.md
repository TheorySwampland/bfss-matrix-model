# Equivariant Majorana current

A globally Hilbert–Schmidt Lipschitz, gauge-equivariant nine-matrix field gives a Majorana whose complete thermal Hamiltonian commutator is controlled by the actual kinetic and commutator potential energies. Gaussian smoothing preserves the equivariance estimate exactly. No radius moment or momentum–position product is needed.

Combined with an ordinary-commutator representation whose odd cubic has norm \(O(N^{3/2}/R)\), this gives a rank-uniform actual-Gibbs current estimate proportional to \(R^{-1}(1+\sqrt{t_N}+\sqrt{v_N})\). The mass-integrable window is \(R(s)=s^{-\alpha}\), \(\alpha>1/4\), and can lie below the mass length. The statement controls the represented current component; it does not discard a complementary physical horizontal current.

The [entry](../ENTRY.md) was read in full. The completely positive coherent-state argument refines [smoothed Majorana coherent current](smoothed-majorana-coherent-current.md). The new observation is that gauge covariance itself preserves the potential-weighted Yukawa bound after smoothing, avoiding the earlier Gaussian radius error.

## Equivariant field

Let \(\mathcal V=(\mathfrak{su}(N)_{\rm Herm})^9\), with real Hilbert–Schmidt norm

\[
|X|^2=\sum_{I=1}^9\operatorname{Tr}X_I^2,
\qquad d=\dim\mathcal V=9(N^2-1).
\]

Suppose \(B:\mathcal V\to\mathcal V\) is gauge equivariant and globally Lipschitz with constant \(L_B\):

\[
B(UXU^*)=UB(X)U^*,
\qquad |B(X)-B(Y)|\le L_B|X-Y|.
\tag{1}
\]

For any traceless Hermitian color matrix \(h\), apply (1) along \(U_t=e^{ith}\), divide by \(|t|\), and take \(t\to0\). This proves

\[
\boxed{
\sum_I\|[h,B_I(X)]\|_{\rm HS}^2
\le L_B^2\sum_I\|[h,X_I]\|_{\rm HS}^2.
}
\tag{2}
\]

Differentiability of \(B\) is not needed for this orbit difference-quotient proof. At differentiability points it is the identity \(DB_X(i[h,X])=i[h,B(X)]\), followed by the operator bound on \(DB_X\).

Let \(\gamma_\sigma\) be the isotropic Gaussian on \(\mathcal V\) with coordinate variance \(\sigma^2/2\), and set

\[
B_\sigma=e^{\sigma^2\Delta/4}B,
\qquad \sigma^2=\frac aN,\qquad a>0.
\tag{3}
\]

Convolution preserves both assertions in (1), with the same constant. Consequently

\[
\boxed{
\sum_I\|[h,(B_\sigma)_I(X)]\|_{\rm HS}^2
\le L_B^2\sum_I\|[h,X_I]\|_{\rm HS}^2.
}
\tag{4}
\]

There is no term proportional to \(a|X|^2\) in (4). A direct Jensen estimate against \(X-Z\) would introduce such a term, but it is unnecessary because the smoothed field is itself equivariant and Lipschitz.

If \(B=\nabla\Phi\) for a gauge-invariant scalar \(\Phi\), smoothing also preserves this gradient structure. Gauge invariance then gives the exact normality condition

\[
\sum_I[X_I,(B_\sigma)_I]=0.
\tag{5}
\]

This removes the scalar-gamma part of the Yukawa commutator below. The coarse norm estimate will already follow from (4).

## Majorana and kinetic form

For a fixed spinor index \(\alpha\), define the odd Hermitian multiplier

\[
\zeta_{B,\alpha}(X)
=\sum_{I,\beta,a}
\Gamma^I_{\alpha\beta}B_I^a(X)\psi_\beta^a,
\qquad
\zeta_{B_\sigma,\alpha}=e^{\sigma^2\Delta/4}\zeta_{B,\alpha}.
\tag{6}
\]

For fixed \(\alpha\), the nine row vectors \(\Gamma^I_{\alpha\cdot}\) are orthonormal. Indeed \(\Gamma^I\Gamma^J\) is real antisymmetric for \(I\ne J\). Thus the coefficient map from the nine-matrix tuple to this Majorana is an isometry before the CAR factor of one half:

\[
\zeta_{B,\alpha}^2=\frac12|B|^2I,
\qquad
\bigl(d\zeta_{B,\alpha}[Y]\bigr)^2
=\frac12|DB[Y]|^2I
\le\frac{L_B^2}{2}|Y|^2I.
\tag{7}
\]

Use coherent states in all \(d\) real matrix coordinates. Their analysis map \(V\) is an isometry, and anti-Wick quantization is \(\mathcal Q_\sigma(b)=V^*M_bV\). Consequently

\[
\|\mathcal Q_\sigma(b)\Psi\|^2
\le\langle\Psi,\mathcal Q_\sigma(b^*b)\Psi\rangle.
\tag{8}
\]

The exact coherent-state identity and momentum second moment are

\[
[T,\zeta_{B_\sigma,\alpha}]
=-\frac iN\mathcal Q_\sigma
\bigl(p\cdot\nabla\zeta_{B,\alpha}\bigr),
\qquad
\mathcal Q_\sigma(|p|^2)=P^2+\frac d{2\sigma^2},
\qquad T=\frac{P^2}{2N}.
\tag{9}
\]

Apply (7)–(8) to the symbol in (9). On the kinetic form domain this gives

\[
\boxed{
[T,\zeta_{B_\sigma,\alpha}]^*
[T,\zeta_{B_\sigma,\alpha}]
\le\frac{L_B^2}{2N^2}
\left(P^2+\frac d{2\sigma^2}\right).
}
\tag{10}
\]

Every ambient derivative occurs in (9)–(10). The estimate includes all nine orbital directions, second derivatives, and moving-frame effects. It is not an estimate of only a horizontal principal symbol.

For the actual singlet Gibbs state let

\[
\|A\|_+^2=\frac12\operatorname{Tr}\rho(A^*A+AA^*),
\qquad
t_N=\frac{\langle T\rangle}{N^2}.
\]

The commutator is anti-Hermitian. Equation (10), with (3), proves

\[
\boxed{
\|[T,\zeta_{B_\sigma,\alpha}]\|_+^2
\le L_B^2N\left(t_N+\frac9{4a}\right).
}
\tag{11}
\]

As in the preceding coherent-state notes, the physical density is extended by zero to the ambient Cartesian space when applying the positive operator inequality. Gauge equivariance makes the Majoranas physical, so ordinary KMS can subsequently be used on the singlet space.

## Complete Yukawa form

The original Yukawa operator is quadratic in the Majoranas. Its commutator with (6) is Majorana-linear, with coefficient, up to the common harmless phase of the real-color convention,

\[
c_{\alpha\delta}^a
=\sum_{I,J}(\Gamma^I\Gamma^J)_{\alpha\delta}
\bigl([X_J,(B_\sigma)_I]\bigr)^a.
\tag{12}
\]

For a gradient field, (5) makes the \(I=J\) scalar-gamma sum vanish. The remaining coefficient is the antisymmetric two-gamma contraction of \([X_J,(B_\sigma)_I]-[X_I,(B_\sigma)_J]\). No term is omitted from (12).

A simple bound avoids an additional spin decomposition. For each fixed \(J\), right multiplication by \(\Gamma^J\) preserves the orthonormality of the nine rows used in (7). Cauchy–Schwarz over the nine values of \(J\) therefore gives

\[
\sum_{\delta,a}|c_{\alpha\delta}^a|^2
\le9\sum_{I,J}
\|[X_J,(B_\sigma)_I]\|_{\rm HS}^2.
\]

The Majorana square contributes a further factor of one half. Apply (4) with \(h=X_J\), and sum \(J\). In the convention

\[
V=\frac N2\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2,
\]

the result is the pointwise positive estimate

\[
\boxed{
[F,\zeta_{B_\sigma,\alpha}]^*
[F,\zeta_{B_\sigma,\alpha}]
\le\frac92L_B^2\sum_{I,J}\|[X_I,X_J]\|_{\rm HS}^2I
=18L_B^2\frac VN I.
}
\tag{13}
\]

Writing \(v_N=\langle V\rangle/N^2\), this implies

\[
\boxed{
\|[F,\zeta_{B_\sigma,\alpha}]\|_+^2
\le18L_B^2N v_N.
}
\tag{14}
\]

The numerical constant is not optimized. Its rank and energy powers are the relevant features: neither a radius moment nor a product of a radius and a kinetic observable occurs.

## Current represented by an odd cubic

Suppose the current component of interest has the physical ordinary-commutator representation

\[
\mathcal E_B=-\frac12\sum_{\alpha=1}^{16}
[\zeta_{B,\alpha},K_\alpha],
\qquad
\sup_X\|K_\alpha(X)\|
\le\kappa\frac{N^{3/2}}R,
\tag{15}
\]

where the odd operators \(K_\alpha\) are bounded and physical. The cubic may depend on the full configuration, and its derivatives are not required in this theorem.

For a bounded field, Gaussian smoothing changes the slow Majorana by at most

\[
\|\zeta_{B_\sigma,\alpha}-\zeta_{B,\alpha}\|
\le\frac{L_B}{\sqrt2}\mathbb E|Z|
\le\frac{3L_B}{2}\sqrt{aN}.
\tag{16}
\]

Combining this with (15) bounds the normalized source change by \(24\kappa L_B\sqrt a/R\). Ordinary KMS and Duhamel Cauchy–Schwarz give

\[
|\langle[A,C]\rangle|
\le\beta\|[H,A^*]\|_+\|C\|_+.
\tag{17}
\]

The scalar potentials commute with the Majorana. Apply (11), (14), the thermal triangle inequality, and (17), and then restore the source by (16). This proves

\[
\boxed{
\frac{|\langle\mathcal E_B\rangle|}{N^2}
\le\frac{8\kappa L_B}{R}
\left\{
\beta\left[
\sqrt{t_N+\frac9{4a}}+\sqrt{18v_N}
\right]+3\sqrt a
\right\}.
}
\tag{18}
\]

This is an actual ordinary-Gibbs estimate for the unsmoothed source in (15). It does not rely on a full fermionic frequency gap, a fast marginal, or a bosonic angular-weight bound.

The bounded-field restriction can be removed. Gauge equivariance and trace removal give \(B(0)=0\), hence \(|B(X)|\le L_B|X|\). Compose \(B\) with a smooth radial contraction of the output tuple space onto a bounded ball, with Lipschitz constant at most one. The resulting \(B_M\) are bounded, equivariant, have the same Lipschitz bound, converge pointwise to \(B\), and satisfy \(|B_M(X)|\le L_B|X|\). Apply (18) to the sources formed with \(B_M\) and the original fixed \(K_\alpha\), then pass to the limit using the actual positive-mass position moment. No gradient property is needed for this approximation because (13) already follows from equivariance. Thus (18) applies to the globally Lipschitz fields of at most linear growth used in the projection construction.

## Full-inertia coefficient and mass scale

The [full-inertia fermionic-current reduction](full-inertia-fermionic-current.md) supplies (15) with

\[
\kappa=\frac9{4\sqrt2}.
\tag{19}
\]

For that represented gauge-projected component, (18) becomes

\[
\boxed{
\frac{|\langle\mathcal E_B\rangle|}{N^2}
\le\frac{9\sqrt2\,L_B}{R}
\left\{
\beta\left[
\sqrt{t_N+\frac9{4a}}+3\sqrt{2v_N}
\right]+3\sqrt a
\right\}.
}
\tag{20}
\]

The source identification and cubic constant in (19) belong to that separate algebraic reduction; (18) is the independent thermal transfer theorem. In particular, applying a simultaneous nine-matrix gauge projection is not an estimate of the distinguished-matrix mixed orbital term by itself. Its complementary physical horizontal contribution remains in the complete current.

Choose \(a=1\). On the established compact positive temperature interval,

\[
t_N+v_N\le C s^{-1/2}L(s)^{1/2},
\qquad L(s)=1+\log(1/s).
\]

If \(L_B\) is bounded independently of rank and mass, (18) implies

\[
\boxed{
\frac{|\langle\mathcal E_B\rangle|}{N^2s}
\le\frac{C L_B}{R}
s^{-5/4}L(s)^{1/4}.
}
\tag{21}
\]

For \(R=s^{-\alpha}\), this is integrable at zero for every \(\alpha>1/4\). A field with \(L_B\le4/3\) therefore has a uniform envelope throughout \(1/4<\alpha<1/2\), without an additional radius hypothesis. More general scale-dependent Lipschitz constants must remain in (21).

## Single-matrix refinement

The same orbit argument improves the earlier single-matrix Majorana theorem. Its Gaussian-smoothed spectral field is gauge equivariant and has Hilbert–Schmidt Lipschitz constant \(L_f\), so

\[
\|[Y,v_\sigma(x)]\|_{\rm HS}
\le L_f\|[Y,x]\|_{\rm HS}
\]

holds exactly. The old term \(a w_{\perp,N}\) can therefore be removed from its Yukawa bound. The single-matrix abstract current estimate is

\[
\boxed{
\frac{|\langle\mathcal A\rangle|}{N^2}
\le\frac{8\kappa L_f}{G}
\left\{
\beta\left[\sqrt{t_N+\frac1{4a}}+\sqrt{v_N}\right]
+\sqrt a
\right\}.
}
\tag{22}
\]

Again \(a=1\) suffices. This refinement changes no source, filter, or Gibbs density. The full-nine theorem and this special case still leave source reconstruction and any current component outside the specified ordinary-commutator representation to be controlled separately.
