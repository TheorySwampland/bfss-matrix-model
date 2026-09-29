# Two-block bosonic squeeze

An equivariant Gaussian squeeze identifies the actual two-block bosonic vacuum with the scalar-center Gaussian and turns the actual fast excitation into an operator preserving reference occupation number. Its internal derivative is a half-density dilation. An exact annihilation identity controls that dilation on every fast state, with scalar cost \(O(N^2/r_0^2)\).

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [canonical connection source](two-block-canonical-connection.md), and [canonical heat source](two-block-canonical-heat.md) were read. The physical Hessian derivative bounds are proved separately in [two-block squeeze derivative](two-block-squeeze-derivative.md), which passed its [complete derivative review](two-block-squeeze-derivative-review.md). The differential and Clifford arguments below concern the complete fast Hilbert space and preserve residual block equivariance. All thirteen equations and the local physical consequence passed the [independent bosonic squeeze review](two-block-bosonic-squeeze-review.md).

## Reference oscillator

Fix two blocks and a center \(C\), with
\[
r_0=|c_1-c_2|,\qquad
d=N^2-1,\qquad q=2n_1n_2,\qquad n_{\rm f}=8q.
\]
Let \(A\) range over a block-traceless internal domain with a fixed cap
\[
\max_I\|A_I\|_{\rm op}\le a\le r_0/64.
\]
Use the radial Kato frame of [canonical connection comparison](two-block-canonical-connection.md). At fixed \(C\), its reference normal space \(E_C\) is independent of \(A\). Let
\[
K(C,A)=\Omega(C,A)^2
\]
be the actual positive normal Hessian in this frame, including its internal-curvature term. All matrices below act on the real \(n_{\rm f}\)-dimensional space \(E_C\).

Define
\[
S=r_0^{1/2}K^{-1/4}=r_0^{1/2}\Omega^{-1/2},
\qquad
(\mathcal U_Bu)(z)=(\det_{\mathbb R}S)^{1/2}u(Sz).
\tag{1}
\]
The determinant factor makes \(\mathcal U_B\) unitary from the old flat fast space to the reference flat fast space. In particular,
\[
\mathcal U_B
\left[
\det\!\left(\frac{N\Omega}{\pi}\right)^{1/4}
e^{-Ny^T\Omega y/2}
\right]
=
\left(\frac{Nr_0}{\pi}\right)^{n_{\rm f}/4}
e^{-Nr_0|z|^2/2}
=:g_0(z).
\tag{2}
\]
This is an exact identity, not an approximation to the fast vacuum.

Let
\[
b_0=\nabla_z+Nr_0z,\qquad
a_0=\frac{b_0}{\sqrt{2Nr_0}},\qquad
Q_{\rm b}=\sum_j a_{0,j}^*a_{0,j},\qquad
N_0=r_0Q_{\rm b}.
\]
The actual bosonic excitation satisfies
\[
\boxed{
\mathcal U_BN_{\rm b}(\Omega)\mathcal U_B^{-1}
=\frac1{2Nr_0}b_0^*\Omega b_0
=\sum_{j,k}a_{0,j}^*\Omega_{jk}a_{0,k}
\ge\frac{\lambda_{\min}(\Omega)}{r_0}N_0.
}
\tag{3}
\]
Indeed, \(S\) commutes with \(\Omega\), and the old annihilator transforms to \(S^{-1}b_0\). Equation (3) commutes with \(Q_{\rm b}\). Its zero space is exactly the line spanned by \(g_0\).

## Residual equivariance

Let \(H=S(U(n_1)\times U(n_2))\) be the residual block group. It acts on internal coordinates by conjugation and orthogonally on the reference normal space. Radial Kato transport is \(H\)-equivariant, and the actual Hessian therefore obeys
\[
K(C,hAh^{-1})=\rho_C(h)K(C,A)\rho_C(h)^{-1}.
\]
The same identity holds for \(S\). Its determinant is invariant, so \(\mathcal U_B\) intertwines the combined \(H\) action on the internal coordinate and fast function.

Consequently all form comparisons below may be restricted to the residual-equivariant subspace without enlarging it to an ordinary internal trace. The scalar Gaussian \(g_0\) is \(H\)-invariant. The reference sector \(Q_{\rm b}=0\) thus has exactly trivial residual bosonic representation. This statement concerns the bosonic factor; the charge of a cross-fermion vacuum is a separate question.

The center reference space and \(r_0\) may vary with \(C\). The center connection conjugated by \(\mathcal U_B\) remains unitary on the full fast Hilbert space, but need not preserve finite reference Hermite-degree cutoffs. No such preservation is assumed here.

## Derivative input

Let \(i\) run over flat block-traceless internal coordinates, and put
\[
J_i=S^{-1}\partial_iS.
\]
The [actual Hessian derivative proof](two-block-squeeze-derivative.md) gives
\[
\boxed{
\sum_iJ_i^*J_i\le\frac{9N}{r_0^2}I,\qquad
\sum_iJ_iJ_i^*\le\frac{9N}{r_0^2}I,\qquad
\left\|\sum_i c_{\alpha i}J_i\right\|
\le\frac{7\sqrt N}{r_0}
}
\tag{4}
\]
for each fixed supercharge index \(\alpha\). The internal Clifford coefficients satisfy
\(\{c_{\alpha i},c_{\alpha j}\}=\delta_{ij}\) and commute with every bosonic matrix in (4).

Let \(Y=Q(C,A)S(C,A)z\) be the physical normal tuple, and \(a_Y=\max_I\|Y_I\|_{\rm op}\). The same proof gives the full internal row estimate
\[
\boxed{
\|H\longmapsto J_Hz\|
\le\frac{720a_Y}{r_0}.
}
\tag{5}
\]
It uses the row-column matrix norm to control the Kato frame and all fractional powers independently of rank. The bounds refer to the true compressed Hessian, rather than a scalar replacement of it.

On a physical normal cone \(a_Y\le\varepsilon r_0\), define the constant \(v_*=720\varepsilon\). Then the row in (5) is at most \(v_*\). This constant, not the pointwise amplitude, is used beside oscillator forms below.

## Half-density identity

Conjugating an internal derivative by (1) gives
\[
\mathcal U_B\partial_i\mathcal U_B^{-1}
=\partial_i+M_i,
\qquad
M_i=(T_i z)\cdot\nabla_z+\frac12\operatorname{Tr}T_i,
\qquad T_i=-J_i.
\tag{6}
\]
The matrices \(T_i\) need not be skew. Nevertheless, \(M_i^*=-M_i\) on the compact fast core because of the displayed half-divergence term.

At fixed internal coordinate, set
\[
q_i=Nr_0 z^TT_i z-\frac12\operatorname{Tr}T_i,
\qquad
B_i=(T_i z)\cdot b_0=M_i+q_i.
\]
The scalar \(q_i\) is real, and its expectation in \(g_0\) is zero. More importantly, the exact operator identity is
\[
\boxed{
B_i^*B_i=M_i^*M_i-[M_i,q_i]+q_i^2,
\qquad
M_i^*M_i\le B_i^*B_i+[M_i,q_i].
}
\tag{7}
\]
Thus the half-density trace is included in the centered quadratic multiplication term; it does not produce a separate squared trace cost.

Let \(k=9N/r_0^2\). Both row and column sums in (4) are needed here. Direct differentiation gives
\[
\sum_i[M_i,q_i]
=Nr_0\sum_i\left[
|T_i z|^2+(T_i z)\cdot T_i^Tz
\right]
\le2Nr_0k|z|^2.
\]
The row bound (5) gives
\(\sum_i\|B_i u\|^2\le v_*^2\sum_j\|b_{0,j}u\|^2\).
Using
\[
|z|^2\le\frac{2}{Nr_0^2}N_0+\frac{n_{\rm f}}{Nr_0},
\]
equation (7) yields
\[
\boxed{
T_{\rm sq}:=\frac1{2N}\sum_iM_i^*M_i
\le\left(v_*^2+\frac{18}{r_0^3}\right)N_0
+\frac{9n_{\rm f}}{r_0^2}.
}
\tag{8}
\]
This is an all-state form bound. It does not use Gaussian concentration, a vacuum projection, or a bound on a squared trace of \(J_i\).

## Clifford contraction

Define the connection-only supercharge and its form by
\[
\mathcal L_\alpha=-\frac i{\sqrt N}\sum_i c_{\alpha i}M_i,
\qquad
\mathcal E_{\rm sq}[u]
=\frac1{16}\sum_\alpha\|\mathcal L_\alpha u\|^2.
\]
Put \(A_\alpha=\sum_i c_{\alpha i}T_i\). The elementary Clifford identity gives
\[
Z=\sum_{\alpha,i,j}c_{\alpha i}c_{\alpha j}[T_i,T_j]
=2\sum_\alpha A_\alpha^2-16\sum_iT_i^2.
\]
Here \(T_i\) need not be normal, so no positivity shortcut is applied to this expression. The row-column Cauchy inequality and (4) give
\[
\left\|\sum_iT_i^2\right\|\le\frac{9N}{r_0^2},
\qquad
\|Z\|
\le\left(32\cdot7^2+16\cdot9\right)\frac N{r_0^2}
=\frac{1712N}{r_0^2}.
\tag{9}
\]

The square defining \(\mathcal E_{\rm sq}\) equals \(T_{\rm sq}\) plus a signed linear-vector-field operator with coefficient \(Z/(32N)\). Indeed, commutators of half-density generators are the half-density generators of the matrix commutators, up to the common representation sign, and each matrix commutator has zero trace. Matrix-valued Cauchy–Schwarz therefore gives
\[
\left|\left\langle u,\frac1{32N}d\rho(Z)u\right\rangle\right|
\le\frac{\|Z\|}{32Nr_0}
\left\langle N_0+\frac{n_{\rm f}r_0}{2}\right\rangle_u.
\]
Together with (8), this proves
\[
\boxed{
\mathcal E_{\rm sq}
\le
\left(v_*^2+\frac{143}{2r_0^3}\right)N_0
+\frac{143n_{\rm f}}{4r_0^2}
\le
\left(v_*^2+\frac{143}{2r_0^3}\right)N_0
+\frac{286d}{r_0^2}.
}
\tag{10}
\]
Every bound acts on the complete internal Clifford space and all bosonic fast states.

## Coherent internal comparison

The transformed internal connection in (6) is pure gauge on the full fast Hilbert space:
\[
[\mathcal U_B\partial_i\mathcal U_B^{-1},
 \mathcal U_B\partial_j\mathcal U_B^{-1}]=0.
\]
The squeeze commutes with the internal superpotential and with the fixed internal Clifford coefficients. Hence it conjugates the entire canonical internal supercharge, and the averaged supercharge identity remains exact without a curvature correction.

Let \(H_{{\rm int},m}^{\rm can}\) have the ambient coupling \(1/N\). The inequality
\(\|x+z\|^2\ge\frac12\|x\|^2-\|z\|^2\),
applied to complete internal supercharges, gives
\[
\boxed{
\mathcal U_BH_{{\rm int},m}^{\rm can}\mathcal U_B^{-1}
\ge\frac12H_{{\rm int},m}^{\rm can}-\mathcal E_{\rm sq}.
}
\tag{11}
\]
The internal scalar mass commutes with the squeeze and is nonnegative, so the same coherent factor \(1/2\) is valid at positive mass. No fixed fraction of the internal Yukawa multiplication operator is estimated by itself.

For a further unitary acting only on the independent fast-fermion factor and commuting with the internal superpotential and internal Clifford coefficients, the two connection-only operators act on different fast factors. Their combined form is therefore bounded by twice the form (10) plus twice the corresponding fermion form. This follows directly from \(\|x+y\|^2\le2\|x\|^2+2\|y\|^2\); the required fermion dressing estimate remains a separate input.

## Physical bosonic consequence

Use the uniform physical domain of [canonical connection comparison](two-block-canonical-connection.md#uniform-patch-consequence), now with
\[
|c_1-c_2|\ge R,\qquad
a_A\le M\le R/64,\qquad
r=R-6M\ge16,\qquad
a_Y\le r/4096.
\tag{12}
\]
Let \(\mathcal U_B\) act after the Kato normal-coordinate change. Since \(r\le r_0\), equation (5) gives \(v_*\le720/4096<1/4\).

The physical form already retains one quarter of the canonical internal Hamiltonian and one quarter of the actual bosonic excitation. Equations (3), (10), and (11) therefore yield
\[
\boxed{
\mathcal U_B\widetilde H_{N,m}^{\rm tube}\mathcal U_B^{-1}
\ge
T_C^{\mathcal U_B\nabla\mathcal U_B^{-1}}
+\frac18H_{{\rm int},m}^{\rm can}
+\frac18N_0
+F_{\rm exc}
+M_m(C)
-\frac{874d}{r^2}.
}
\tag{13}
\]
The nonnegative transformed normal mass has been discarded.

To check the numerical margin, the actual frequency satisfies
\[
\frac{\lambda_{\min}(\Omega)}{r_0}
\ge\frac{r_0-6M}{\sqrt2\,r_0}
\ge\frac{29}{32\sqrt2}.
\]
The coefficient of \(N_0\) before rounding is at least
\[
\frac14\left(
\frac{29}{32\sqrt2}
-\frac1{16}
-\frac{143}{2\cdot16^3}
\right)>\frac18.
\]
The scalar cost is at most \(802d/r^2+\frac14\cdot286d/r_0^2\le873.5d/r^2\), explaining the rounded constant \(874\).

Equation (13) holds with residual block equivariance retained. The operator \(N_0=r_0Q_{\rm b}\) uses a fixed occupation grading at each center, independent of the internal coordinate, and its zero sector is the invariant Gaussian line. No claim concerning the residual charge of the still-undressed fast fermion vacuum is included.

## Domain and scope

All differential identities are first proved on compact smooth sections in the actual Dirichlet tube. The squeeze is a smooth unitary change of fast coordinates, and the transformed physical domain can depend on the internal coordinate. The row estimate is applied on that transformed domain before any enlargement. On relatively compact center and internal subdomains, the oscillator estimates control the connection forms and permit the corresponding local Friedrichs closure.

All gauge actions, domains, and unitary transformations in the statement are equivariant. In particular, no ordinary internal trace replaces a residual-equivariant one in this note. A projected heat estimate must still justify its own domain enlargement, finite-dimensional approximation, and center connection step. The center connection need not preserve the reference occupation cutoff after squeezing.

The result supplies the bosonic part of a Gauss-preserving local comparison. It does not supply a global collision cover, a complete mass-uniform thermal estimate, or any prescribed rank-first limit.
