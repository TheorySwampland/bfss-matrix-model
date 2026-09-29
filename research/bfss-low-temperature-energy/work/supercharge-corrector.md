# Common supercharge corrector

This note proves an exact algebraic criterion for one first correction to cancel the off-vacuum residuals of all sixteen supercharges. It gives the least-squares correction even when that criterion fails, identifies the resulting second-order vacuum Schur form, and derives the term lost when the Cartesian supercharges are restricted to a frozen normal fiber. These statements do not establish a rank-uniform Born–Oppenheimer trial bound.

The [entry](../ENTRY.md), [problem](../input/problem.md), [operator audit](operator-audit.md), [frozen normal comparison](normal-fiber-completion.md), and [actual macrocloud construction](macrocloud-vacuum.md) fix the setting and its limitations. The identities below are derived on common cores with the self-adjoint assumptions stated below. The complete source passed [independent review](supercharge-corrector-review.md).

## Leading algebra

Let \(H_0\) be nonnegative and self-adjoint. Let \(q_\alpha\), \(1\le\alpha\le16\), be self-adjoint leading charges satisfying \(q_\alpha^2=H_0\) as self-adjoint operator identities. Assume a common invariant core on which the off-diagonal anticommutators also give

\[
\{q_\alpha,q_\beta\}=2\delta_{\alpha\beta}H_0.
\tag{1}
\]

Let \(P\) be the orthogonal projection onto \(\ker H_0\), and assume

\[
H_0\ge g(1-P),\qquad g>0.
\]

Define the reduced inverse

\[
R=H_0^{-1}(1-P).
\tag{2}
\]

Then \(q_\alpha P=0\), and the self-adjoint square identity implies that \(q_\alpha\) strongly commutes with every spectral function of \(H_0\). The operator \(q_\alpha R\) is bounded, with norm at most \(g^{-1/2}\); throughout, \(Rq_\alpha\) denotes its bounded extension from \(\operatorname{Dom}q_\alpha\). In particular,

\[
q_\alpha Rq_\alpha=1-P.
\tag{3}
\]

The gap need not be uniform in rank for the algebraic statements. In a fast oscillator application, the leading algebra must hold on the relevant residual-gauge subspace. It cannot be inferred merely from the identity obtained by summing the squares of all charges.

Fix \(\psi\in\operatorname{Ran}P\), and let \(r_\alpha\) be first-order perturbations such that the following vectors and products exist:

\[
v_\alpha=r_\alpha\psi,\qquad
h_\alpha=q_\alpha v_\alpha,\qquad
\bar h=\frac1{16}\sum_\alpha h_\alpha.
\tag{4}
\]

For example, in oscillator coordinates the natural algebraic domain consists of Schwartz fast vectors with smooth compactly supported slow envelopes in a regular chart. Every \(h_\alpha\) is orthogonal to \(\operatorname{Ran}P\).

## Exact correction and compatibility defect

**Theorem.** Among corrections \(\eta\in\operatorname{Ran}(1-P)\) in the \(H_0\) form domain, the functional

\[
\mathcal E_1(\eta)
=\frac1{16}\sum_\alpha\|q_\alpha\eta+v_\alpha\|^2
\tag{5}
\]

has the unique minimizer

\[
\boxed{\eta_\ast=-R\bar h.}
\tag{6}
\]

Its residual for each charge is exactly

\[
q_\alpha\eta_\ast+v_\alpha
=Pv_\alpha+Rq_\alpha(h_\alpha-\bar h).
\tag{7}
\]

Consequently,

\[
\boxed{
\min_\eta\mathcal E_1(\eta)
=\frac1{16}\sum_\alpha\|Pv_\alpha\|^2
+\frac1{16}\sum_\alpha
\|R^{1/2}(h_\alpha-\bar h)\|^2.
}
\tag{8}
\]

One correction cancels all off-vacuum residuals if and only if \(h_1=\cdots=h_{16}\). It cancels the complete first residuals if and only if this condition holds and \(Pr_\alpha\psi=0\) for every \(\alpha\).

**Proof.** Expanding (5) gives

\[
\mathcal E_1(\eta)
=\|H_0^{1/2}\eta\|^2
+2\operatorname{Re}\langle\eta,\bar h\rangle
+\frac1{16}\sum_\alpha\|v_\alpha\|^2.
\]

Completing the square proves (6) and its uniqueness on \(\operatorname{Ran}(1-P)\). For (7), use

\[
(q_\alpha R)h_\alpha
=(q_\alpha R)(q_\alpha v_\alpha)=(1-P)v_\alpha.
\]

This is the bounded spectral identity applied to \(v_\alpha\in\operatorname{Dom}q_\alpha\); it does not require \(v_\alpha\in\operatorname{Dom}H_0\).

Its two terms lie in orthogonal \(P\) and \(1-P\) sectors. Also, for \(z\perp\operatorname{Ran}P\),

\[
\|Rq_\alpha z\|^2=\langle z,Rz\rangle.
\]

This proves (8). Since \(R\) is strictly positive on \(\operatorname{Ran}(1-P)\), the second term vanishes precisely when all \(h_\alpha\) coincide. \(\square\)

The second term in (8) is a compatibility defect. Sixteen separately chosen single-charge inverses do not define a common correction unless this defect vanishes.

For an exact split \(Q_\alpha(\varepsilon)=q_\alpha+\varepsilon r_\alpha\), additionally assume \(\eta_\ast\in\bigcap_\alpha\operatorname{Dom}r_\alpha\), and put \(\Psi_{\rm raw}=\psi+\varepsilon\eta_\ast\). There is the exact vector identity

\[
Q_\alpha(\varepsilon)\Psi_{\rm raw}
=\varepsilon\bigl(Pv_\alpha+
Rq_\alpha(h_\alpha-\bar h)\bigr)
+\varepsilon^2r_\alpha\eta_\ast.
\tag{9}
\]

If \(\|\psi\|=1\), its squared norm is \(1+\varepsilon^2\|\eta_\ast\|^2\). Thus (9) gives an actual normalized form expectation for the sum-of-squares Hamiltonian after division by this squared norm. It does not justify treating the norm correction as small uniformly in \(N\).

If the physical charge has an additional \(\varepsilon^2s_\alpha\) term and \(\psi,\eta_\ast\in\bigcap_\alpha\operatorname{Dom}s_\alpha\), the right side of (9) additionally contains \(\varepsilon^2s_\alpha\psi+\varepsilon^3s_\alpha\eta_\ast\). These extra domain conditions do not follow from the least-squares theorem, which only ensures \(\eta_\ast\in\operatorname{Dom}H_0\). Higher coordinate terms must likewise be retained. There is no claim that the physical normal-coordinate charge is exactly a two-term polynomial in \(\varepsilon\).

## Graded supersymmetry and the Schur form

Suppose a common physical-coordinate expansion has been established,

\[
Q_\alpha(\varepsilon)
=q_\alpha+\varepsilon r_\alpha+\varepsilon^2s_\alpha+\cdots,
\qquad
H(\varepsilon)=H_0+\varepsilon H_1+\varepsilon^2H_2+\cdots.
\tag{10}
\]

The coefficients are symmetric on the common core. The coefficient identities may be read formally there; applications to remainders require separate analytic estimates. Compressions and reduced-resolvent products below are quadratic forms on the indicated vacuum-sector working domain: for example, \(PH_1RH_1P\) means the polarized form with diagonal \(\|R^{1/2}H_1P\psi\|^2\). Projected-charge squares and anticommutators likewise denote polarized forms unless their operator domains have separately been established. First consider only the averaged sum-of-squares identity

\[
H(\varepsilon)=\frac1{16}\sum_\alpha Q_\alpha(\varepsilon)^2.
\tag{11}
\]

It gives

\[
H_1P=\frac1{16}\sum_\alpha q_\alpha r_\alpha P,\qquad
PH_2P=\frac1{16}\sum_\alpha Pr_\alpha^2P.
\tag{12}
\]

Terms containing \(q_\alpha s_\alpha\) disappear after compression by \(P\). Therefore the second-order vacuum Schur form

\[
\mathcal K_2=PH_2P-PH_1RH_1P
\tag{13}
\]

is exactly the minimum (8), as a quadratic form on the vacuum sector. In particular it is nonnegative and contains both the projected-charge energy and the compatibility defect. This conclusion uses a genuine sum-of-squares expansion; it does not apply to an arbitrary frozen Hamiltonian with the same harmonic part.

If the stronger first-order supersymmetry coefficient identity holds,

\[
\{q_\alpha,r_\beta\}+\{r_\alpha,q_\beta\}
=2\delta_{\alpha\beta}H_1,
\tag{14}
\]

then \(q_\alpha r_\alpha P=H_1P\) for every \(\alpha\). The compatibility defect vanishes identically, and the common correction operator is

\[
\boxed{
\mathcal A=-RH_1P
=-\frac1{16}R\sum_\alpha q_\alpha r_\alpha P,
\qquad
q_\beta\mathcal A=-(1-P)r_\beta P.
}
\tag{15}
\]

If the second-order coefficient of the full supersymmetry algebra is also retained, then, for each \(\alpha\),

\[
\boxed{
\mathcal K_2=(Pr_\alpha P)^2
=\frac1{16}\sum_\beta(Pr_\beta P)^2.
}
\tag{16}
\]

To check the equality directly, the diagonal second-order identity gives \(PH_2P=Pr_\alpha^2P\), while (15) and (3) give

\[
PH_1RH_1P
=Pr_\alpha q_\alpha Rq_\alpha r_\alpha P
=Pr_\alpha(1-P)r_\alpha P.
\]

Subtracting proves (16). The off-diagonal second-order identities similarly show that the effective charges \(Pr_\alpha P\) obey

\[
\{Pr_\alpha P,Pr_\beta P\}
=2\delta_{\alpha\beta}\mathcal K_2.
\tag{17}
\]

Thus second-order cancellation leaves the effective slow supercharge energy. It gives zero on a vector only when all projected first charges annihilate that vector. A formal constant slow wavefunction is not, by itself, a normalized physical trial state.

The algebra explains the common first correction in [Lin–Yin, Section 4.1](https://arxiv.org/html/1402.0055v2#S4.SS1), after converting their anti-Hermitian charge convention. The explicit fixed-rank cancellation to a free slow Hamiltonian was calculated in [Konechny, Sections 3–4](https://arxiv.org/abs/hep-th/9805046). Neither reference supplies the rank-uniform physical remainder required here.

## Frozen projection identity

There is an exact way to see why a frozen normal Hamiltonian cannot automatically inherit these conclusions. Use the Cartesian notation of the operator audit:

\[
G_{\alpha,(I,a)}=\Gamma^I_{\alpha\beta}\psi_\beta^a,
\qquad
W_\alpha(X)=\frac{\sqrt N}{2}
f^{abc}x_I^bx_J^c\Gamma^{IJ}_{\alpha\beta}\psi_\beta^a.
\tag{18}
\]

Let \(\Pi\) be a constant real orthogonal projection in the ambient bosonic coordinate space. On \(Y\in\operatorname{Ran}\Pi\), define the frozen projected charges

\[
Q_\alpha^\Pi
=N^{-1/2}\sum_jG_{\alpha,e_j}p_j+W_\alpha(D+Y),
\tag{19}
\]

where \((e_j)\) is an orthonormal basis of \(\operatorname{Ran}\Pi\), \(G_{\alpha,e_j}=\sum_\mu(e_j)_\mu G_{\alpha,\mu}\), and \(p_j=-i\partial_{Y_j}\). Their exact averaged square is

\[
\boxed{
\frac1{16}\sum_\alpha(Q_\alpha^\Pi)^2
=T_\Pi+V(D+Y)+F_\Pi(D+Y),
}
\tag{20}
\]

with

\[
F_\Pi(X)
=-\frac{i}{16\sqrt N}
\sum_{\alpha,\mu,\nu}
G_{\alpha,\mu}\Pi_{\mu\nu}\,\partial_\nu W_\alpha(X).
\tag{21}
\]

Here \(\partial_\nu W\) is the ambient derivative before restriction. The expression is basis independent.

For the proof, the gamma traces in the operator audit give the normal kinetic term and the full scalar potential. The first-order differential term in the mixed square vanishes because

\[
\sum_\alpha\{G_{\alpha,e_j},W_\alpha\}=0,
\]

which follows from \(\operatorname{tr}(\Gamma^I\Gamma^{JK})=0\). Commuting \(p_j\) through \(W_\alpha\) leaves exactly (21). Differentiating the same zero anticommutator also shows that (21) is Hermitian.

The full Cartesian Yukawa term is \(F=F_{\mathrm{id}}\), corresponding to the identity projection. Thus the frozen Hamiltonian retaining the complete Yukawa term satisfies

\[
\boxed{
T_\Pi+V+F
=\frac1{16}\sum_\alpha(Q_\alpha^\Pi)^2+\Delta F_\Pi,
\qquad
\Delta F_\Pi
=-\frac{i}{16\sqrt N}
\sum_{\alpha,\mu,\nu}
G_{\alpha,\mu}(1-\Pi)_{\mu\nu}\,
\partial_\nu W_\alpha.
}
\tag{22}
\]

In particular the missing term is a Clifford-valued multiplication operator, not merely a scalar Jacobian potential.

At a commuting \(D\), the derivative of \(W(D)\) along a tangent to the commuting manifold vanishes: it is the linearization of \([X_I,X_J]\), which vanishes on a curve of commuting tuples. This applies in particular to every tangent of the fixed orbit. Therefore, if \(\Pi^\perp\) is such a tangent space, \(\Delta F_\Pi(D)=0\); the remaining discrepancy is linear in \(Y\). Both the regular-commuting fast normal projection and the fixed-orbit normal projection have this property. They have different normal fibers: the latter also retains block-diagonal slow coordinates.

Equation (22) does not include the compensating orbital derivatives of an actual singlet wavefunction. Those derivatives, the normal connection, and the Jacobian conjugation belong to the full physical charge and must be included before applying (14)–(17).

## Physical use and remaining condition

The actual fixed-orbit chart now has a [global isometry](fixed-orbit-tube.md), so pulling back the massless physical supercharges preserves their algebra on a compact smooth equivariant core. It does not make their dependence on the normal coordinate polynomial: inverse tangent metrics and connection terms remain. Nor does it, by itself, identify a single graded expansion with a gapped fast \(H_0\). In a macroblock construction the internal coordinates and their supercharges remain slow; they cannot be silently placed in the kernel of a free normal momentum operator.

For a Born–Oppenheimer application, the required next step is to identify \(q_\alpha,r_\alpha,s_\alpha\) from that exact physical pullback, verify the coefficient identities on a common domain, and compute \(Pr_\alpha P\). Equations (15)–(17) then settle the algebraic cancellation. Bounds on the norm of \(\mathcal A\), derivatives of its coefficients, all remaining terms, and compact-support errors are additional analytic work. A normalized additive correction may have extensive norm and need not give a rank-uniform gain.

The positive scalar regulator is added as its own quadratic-form term. It breaks the massless supercharge identity and is not included in a supersymmetric cancellation. No improved planar vacuum exponent or extensive low-energy entropy follows from the present algebraic theorem alone.
