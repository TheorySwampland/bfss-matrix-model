# Shifted core curvature heat

A constant curvature shift preserves positivity of the ordinary core Hamiltonian. It gives an actual uniform heat bound, but the bound pays the full core dimension. Relative comparison with the unshifted core has a quartic radius cost, and an explicit rank-one Gram example proves that this cost cannot be replaced by a logarithmic radius cost on arbitrary localized fibers.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The normalization is from [Hamiltonian normalization](normalization.md); the curvature setting is from [protected core buffer peeling](protected-core-buffer-peeling.md) and [low rank buffer curvature](low-rank-buffer-curvature.md). The absolute heat argument is the core version of [fixed core external heat](fixed-core-external-heat.md). The shifted comparison and Gram heat counterexample below are direct derivations and have not undergone independent review.

## Core operator

Let \(2\le n\le N\), let \(B\in\mathfrak{su}(n)^9\), and let \(\Omega\) be a bounded open Dirichlet domain in this real space. Retain the complete core Clifford module \(\mathscr F_n\), of dimension \(2^{8(n^2-1)}\). The ambient mass parameter is \(N\), even when the core rank is \(n<N\). Write

\[
\mathcal C_{IJ}(B)=[B_I,B_J]_R=-i[B_I,B_J].
\tag{1}
\]

For a constant Hermitian two-form \(K=(K_{IJ})_{I<J}\), define

\[
\begin{aligned}
H_K^D={}&-\frac1{2N}\Delta_\Omega^D
+\frac N2\sum_{I<J}\|\mathcal C_{IJ}(B)+K_{IJ}\|_{\rm HS}^2
+F_n(B),\\
\kappa={}&\frac N2\sum_{I<J}\|K_{IJ}\|_{\rm HS}^2,
\qquad
Z_K(\beta)=\operatorname{Tr}e^{-\beta H_K^D}.
\end{aligned}
\tag{2}
\]

The Yukawa term has the original BFSS coefficient and all core fermions. The trace in (2) is ordinary; no separate core neutrality is imposed. Boundedness of \(\Omega\) makes the matrix potentials bounded and the Dirichlet resolvent compact. All form statements below hold on \(H_0^1(\Omega;\mathscr F_n)\). The same identities also hold on a common compactly supported form core on an unbounded domain; a heat trace then requires additional confinement.

## Positive form

First suppose \(K\) is traceless in color. Using the supercharge convention of the normalization note, set

\[
\begin{aligned}
Q_\alpha&=\frac1{\sqrt N}p_I^a\Gamma^I_{\alpha\beta}\psi_\beta^a
+\sqrt N\sum_{I<J}\mathcal C_{IJ}^a(B)
\Gamma^{IJ}_{\alpha\beta}\psi_\beta^a,\\
S_\alpha(K)&=\sqrt N\sum_{I<J}K_{IJ}^a
\Gamma^{IJ}_{\alpha\beta}\psi_\beta^a.
\end{aligned}
\tag{3}
\]

The spinor-averaged identity is valid on the full ordinary space:

\[
\boxed{
H_K^D=\frac1{16}\sum_{\alpha=1}^{16}(Q_\alpha+S_\alpha(K))^2\succeq0
}
\tag{4}
\]

in form sense. Indeed, the average of the unshifted squares is \(H_0\): the gauge term in an individual supercharge square vanishes after the spinor trace. The constant shift satisfies

\[
\frac1{16}\sum_\alpha S_\alpha(K)^2=\kappa\,1.
\tag{5}
\]

Polarization of the potential square gives \(N\sum_{I<J}\langle\mathcal C_{IJ},K_{IJ}\rangle\). The averaged momentum–shift cross term vanishes because \(K\) is constant and \(\operatorname{tr}_{16}(\Gamma^I\Gamma^{JK})=0\). Thus neither a Gauss constraint nor a Jacobi identity for the shifted curvature is needed. This claim concerns the average of all sixteen squares; it does not identify an individual shifted square with (2).

For general Hermitian \(K\), write \(K=K^{\rm tf}+K^{\rm cen}\). Since every \(\mathcal C_{IJ}\) is traceless,

\[
H_K^D=H_{K^{\rm tf}}^D+\kappa_{\rm cen},
\qquad
\kappa_{\rm cen}=\frac N2\sum_{I<J}\|K_{IJ}^{\rm cen}\|_{\rm HS}^2\ge0.
\tag{6}
\]

No extra central fermion is required. The shifted-charge column may equivalently be augmented by the scalar component \(\sqrt{\kappa_{\rm cen}}\), which preserves all norm comparisons below.

## Relative heat comparison

The triangle inequality for the sixteen-charge column gives

\[
\left|\sqrt{q_K[\phi]}-\sqrt{q_0[\phi]}\right|
\le\sqrt\kappa\,\|\phi\|.
\tag{7}
\]

Consequently, for \(0<\varepsilon<1\),

\[
\boxed{
H_K^D\succeq(1-\varepsilon)H_0^D
-\frac{1-\varepsilon}{\varepsilon}\kappa.
}
\tag{8}
\]

The same comparison holds after interchanging \(0\) and \(K\). Min–max, rather than operator monotonicity of the exponential, gives

\[
\boxed{
Z_K(\beta)\le
\exp\!\left(\beta\frac{1-\varepsilon}{\varepsilon}\kappa\right)
Z_0((1-\varepsilon)\beta).
}
\tag{9}
\]

More precisely, the ordered eigenvalues obey

\[
\begin{aligned}
\left|\sqrt{\lambda_j(H_K^D)}-\sqrt{\lambda_j(H_0^D)}\right|
&\le\sqrt\kappa,\\
\mathcal N_K(E)&\le\mathcal N_0((\sqrt E+\sqrt\kappa)^2),\\
Z_K(\beta)&\le\sum_j
\exp\!\left[-\beta\bigl(\sqrt{\lambda_j(H_0^D)}-\sqrt\kappa\bigr)_+^2\right].
\end{aligned}
\tag{10}
\]

These statements retain the fermionic operator rather than first replacing it by a scalar floor.

Suppose additionally that \(\max_I\|B_I\|_{\rm op}\le R\) on \(\Omega\). A useful comparison at the original inverse temperature follows by retaining the positive \(K^2\) term. For Hermitian \(A,K\) and \(r=\operatorname{rank}K\),

\[
\langle A,K\rangle+\frac12\|K\|_{\rm HS}^2
\ge-\sqrt r\,\|A\|_{\rm op}\|K\|_{\rm HS}
+\frac12\|K\|_{\rm HS}^2
\ge-\frac r2\|A\|_{\rm op}^2.
\tag{11}
\]

Since \(\|\mathcal C_{IJ}\|_{\rm op}\le2R^2\), this proves

\[
\boxed{
H_K^D\succeq H_0^D-2NR^4\sum_{I<J}\operatorname{rank}K_{IJ},
\quad
Z_K(\beta)\le
e^{2\beta NR^4\sum_{I<J}\operatorname{rank}K_{IJ}}Z_0(\beta).
}
\tag{12}
\]

This estimate is uniform in the amplitude of the constant shift. In particular, \(\operatorname{rank}K_{IJ}\le2\ell\) gives a scalar debt at most \(144N\ell R^4\). The peeled-column bounds \(\|K_{IJ}\|_{\rm op}\le2R^2\) and \(\operatorname{rank}K_{IJ}\le2\ell\) also imply \(\kappa\le72N\ell R^4\) in (9).

There is a separate rank issue when the actual core potential uses \(\operatorname{tf}K\): taking the tracefree part need not preserve low rank. Nevertheless, the raw rank still controls the loss with a factor two. For traceless \(A\), raw Hermitian \(K\) of rank \(r<n\), and its support projection \(P\), minimizing over all Hermitian matrices supported on \(P\) gives

\[
\begin{aligned}
\langle A,\operatorname{tf}K\rangle
+\frac12\|\operatorname{tf}K\|_{\rm HS}^2
&\ge-\frac12\left(
\|PAP\|_{\rm HS}^2+
\frac{(\operatorname{Tr}PA)^2}{n-r}\right)\\
&\ge-r\|A\|_{\rm op}^2.
\end{aligned}
\tag{13}
\]

The last step uses \(|\operatorname{Tr}PA|\le\min\{r,n-r\}\|A\|_{\rm op}\). For \(r=n\), completing the unrestricted tracefree square gives the same final bound directly. Therefore (12) holds for \(H_{\operatorname{tf}K}\) with coefficient \(4NR^4\sum\operatorname{rank}K_{IJ}\), where the ranks are those of the raw Gram curvature. For raw rank at most \(2\ell\), the debt is at most \(288N\ell R^4\).

## Absolute heat bound

For fixed \(\beta_0>0\), assume

\[
\Omega\subset\{|B|_{\rm HS}^2\le C_0nR^2\}.
\tag{14}
\]

Then, uniformly in every constant Hermitian \(K\), in \(2\le n\le N\), and in \(\beta\ge\beta_0\),

\[
\boxed{
\log Z_K(\beta)
\le C_{\beta_0,C_0}n^2
\left[1+\log(\mathrm e+R)+\log\frac Nn\right].
}
\tag{15}
\]

To prove this, put \(g=n^2-1\), \(d=9g\), and choose \(0<b\le\min\{1,\beta_0\}\). The standard Clifford trace-norm estimate gives

\[
\|F_n(B)\|\le4\sqrt{2ng}\,|B|_{\rm HS}
\le C_{C_0}n^2R=:M.
\tag{16}
\]

Take \(\tau=b/(1+R)\le\beta\). Positivity of the actual shifted operator is used before discarding its quartic:

\[
\begin{aligned}
Z_K(\beta)&\le Z_K(\tau)\\
&\le2^{8g}e^{\tau M}
\operatorname{Tr}e^{\tau\Delta_\Omega^D/(2N)}\\
&\le2^{8g}e^{C n^2}
\left(\frac{\mathrm e C_0NnR^2}{d\tau}\right)^{d/2}\\
&\le2^{8g}e^{C n^2}
\left[C_{C_0,b}\frac Nn(1+R)^3\right]^{9g/2}.
\end{aligned}
\tag{17}
\]

The third line is the Euclidean Dirichlet heat-kernel and ball-volume bound. This proves (15). It has logarithmic radius dependence but pays the entire core dimension \(n^2\); it is not a relative defect estimate of size \(N\ell\). For the full original fermion module, add the complementary multiplicity \(8(N^2-n^2)\log2\) once. A later core–external factorization must not count that multiplicity twice.

## Gram heat counterexample

Let \(n=2\), let \(a>0\), and use the standard Pauli matrices. Set

\[
B_{0,1}=\frac a{\sqrt2}\sigma_1,
\qquad
B_{0,2}=\frac a{\sqrt2}\sigma_2,
\qquad B_{0,I}=0\quad(I>2),
\tag{18}
\]

and take

\[
K_{12}=-a^2\sigma_3,
\qquad K_{IJ}=0\quad((I,J)\ne(1,2)).
\tag{19}
\]

Thus \(\mathcal C_{12}(B_0)=a^2\sigma_3=-K_{12}\), \(\operatorname{rank}K_{12}=2\), and \(\kappa=Na^4\). On the Dirichlet ball

\[
\Omega_a=\{B:|B-B_0|_{\rm HS}<a/16\},
\tag{20}
\]

the elementary commutator estimate gives

\[
\|\mathcal C_{12}(B)-\mathcal C_{12}(B_0)\|_{\rm HS}
\le4a(a/16)+2(a/16)^2
=\frac{33}{128}a^2
<\frac14\|\mathcal C_{12}(B_0)\|_{\rm HS}.
\tag{21}
\]

Only the \((1,2)\) potential component changes, so

\[
\begin{aligned}
V_K(B)-V_0(B)
&=-N\langle\mathcal C_{12}(B),\mathcal C_{12}(B_0)\rangle
+\frac N2\|\mathcal C_{12}(B_0)\|_{\rm HS}^2\\
&\le-\frac{Na^4}{2}.
\end{aligned}
\tag{22}
\]

The kinetic and Yukawa terms are identical. Hence, on exactly the same full fermion module and Dirichlet domain,

\[
\boxed{
H_K^D\preceq H_0^D-\frac{Na^4}{2},
\qquad
Z_K(\beta)\ge e^{\beta Na^4/2}Z_0(\beta)
\quad(\beta>0).
}
\tag{23}
\]

There is no semiclassical approximation or ground-state assumption in (23). Both operators are positive; the unshifted operator on this noncommuting localized ball has the larger positive floor. The domain obeys \(\max_I\|B_I\|_{\rm op}<a\).

The shift is realized by actual rank-one incident columns:

\[
A_1=\frac a{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix},
\qquad
A_2=\frac {ia}{\sqrt2}\begin{pmatrix}1\\-1\end{pmatrix},
\qquad A_I=0\quad(I>2).
\tag{24}
\]

They satisfy

\[
\begin{gathered}
-i(A_1A_2^\dagger-A_2A_1^\dagger)=-a^2\sigma_3=K_{12},
\qquad\|A_1\|_{\rm op}=\|A_2\|_{\rm op}=a,\\
B_{0,1}A_2=B_{0,2}A_1,
\qquad A_1^\dagger A_2=A_2^\dagger A_1=0.
\end{gathered}
\tag{25}
\]

Consequently the traceless Hermitian \(3\times3\) matrices

\[
X_I=\begin{pmatrix}B_{0,I}&A_I\\A_I^\dagger&0\end{pmatrix}
\tag{26}
\]

commute exactly. Their operator norms are at most \(2a\), so they also satisfy an unpeeled core-width bound with radius \(2a\). The failure of monotonicity therefore occurs for a genuine low-rank compression curvature, not only for an arbitrary two-form.

The use of a noninvariant ball is not essential for ordinary heat nonmonotonicity. Let \(\widetilde\Omega_a\) be the \(a/16\)-tube about the full \(SU(2)\) orbit of \(B_0\). It is a bounded invariant domain. Equation (21), after conjugation, gives \(\|\mathcal C_{12}(B)\|_{\rm HS}\ge(3/4)\sqrt2a^2\) there. Thus

\[
H_0^D\succeq\frac{9N}{16}a^4-Ca
\quad\text{on }\widetilde\Omega_a.
\tag{27}
\]

A normalized smooth trial state supported within distance \(a^{-1/2}\) of \(B_0\) has kinetic energy \(O(a/N)\), shifted quartic energy \(O(Na)\), and Yukawa expectation \(O(a)\). For large \(a\) it lies inside the tube, so \(\lambda_1(H_K^D)\le C_Na\). At each fixed \(N\), (27) implies \(Z_K(\beta)>Z_0(\beta)\) for all sufficiently large \(a\) and then sufficiently large \(\beta\). This observation still concerns ordinary traces; it does not impose a spurious full core-singlet restriction on fixed \(K\).

## Gauge scope

For a core gauge transformation \(g\), the exact covariance is

\[
U_gH_{K,\Omega}^DU_g^{-1}=H_{gKg^{-1},\,g\Omega g^{-1}}^D.
\tag{28}
\]

On an invariant domain, the ordinary trace is therefore constant on simultaneous color-conjugacy classes of \(K\). A fixed generic \(K\) preserves only its stabilizer. The heat comparisons above restrict to any common reducing symmetry sector of the two operators. For a compact group preserving \(K\) and \(\Omega\), a singlet trace with an auxiliary unitary representation and a commuting nonnegative auxiliary operator is bounded by the ordinary core trace times the auxiliary weighted trace, by inserting its reducing Haar projection.

There is a potentially misleading formal compression. If \(\Omega\) is \(SU(n)\)-invariant and one restricts the fixed-\(K\) quadratic form to full core-singlet wavefunctions, Haar averaging annihilates the linear term \(\langle\mathcal C(B),K\rangle\). That artificially compressed form is exactly

\[
q_K\big|_{\rm core\ singlet}
=q_0\big|_{\rm core\ singlet}+\kappa\|\cdot\|^2.
\tag{29}
\]

In general the fixed-\(K\) operator does not preserve this subspace. Equation (29) is consequently not the heat of the actual joint gauge system and cannot be used to prove its monotonicity.

For comparison, let \(K\) itself range over a conjugacy orbit with normalized invariant measure, with no derivatives in the \(K\) variable. The jointly invariant direct integral of the fiber operators is identified, after fixing \(K_0\), with the \(H_{K_0}\) operator on wavefunctions invariant under the stabilizer \(G_{K_0}\). It is not identified with the full \(SU(n)\)-singlet compression (29). If the curvature instead comes from dynamical incident columns, their derivatives, mixed Yukawa terms, and gauge action must all be retained.

## Remaining consequence

The positive shifted core has a rigorous absolute heat estimate uniform in the curvature, and it has relative comparisons with a sharp quartic radius scale on localized domains. The Gram counterexample rules out replacing those relative losses by an \(O(N\ell\log(\mathrm e+R))\) scalar heat exponent uniformly over arbitrary localized fibers at fixed positive inverse temperature. It does not disprove a more global estimate on a centered invariant core ball containing the commuting set, nor a joint core–external estimate exploiting integration over the incident columns. None of (9), (12), or (15) alone factor the heat of that coupled differential operator.
