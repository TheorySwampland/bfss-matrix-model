# Two-block canonical connection comparison

This note converts the actual covariant internal Hamiltonian of [two-block covariant kinetic control](two-block-covariant-kinetic.md) into a coherent canonical internal Hamiltonian. A radial normal frame, an exact angular annihilation identity, and comparison of the complete internal supercharges give an error of order \(N^2/\rho^2\). In particular, the comparison does not pay an error of order \(N^2\rho\) from reducing the internal kinetic coefficient alone.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [block normal geometry](block-normal-geometry.md), [two-block quadratic comparison](block-normal-quadratic.md), [covariant source](two-block-covariant-kinetic.md), and its [review](two-block-covariant-review.md) were read. The new radial-frame, operator-norm, angular, and Clifford estimates were independently checked before this source was written. The complete twenty-equation source subsequently passed the [independent canonical connection review](two-block-canonical-connection-review.md), including the uniform form coefficient, real normalization, actual excitation gaps, and domain scope.

## Statement

Fix two blocks \(N=n_1+n_2\), and write
\[
d=N^2-1,\qquad q=2n_1n_2,\qquad n_{\rm f}=8q.
\]
At a center configuration \(C\), let \(r_0=|c_1-c_2|\). Write the block background as \(X=C+A\), with each \(A_I\) block traceless. Work on an injective normal patch of a chosen reducible branch and assume
\[
\max_I\|A_I\|_{\rm op}\le a\le\frac{r_0}{64},
\qquad
\rho=r_0-6a\ge8,
\qquad
a_Y=\max_I\|Y_I\|_{\rm op}\le\frac{\rho}{32}.
\tag{1}
\]
Here \(a\) is a fixed bound for the entire internal Dirichlet domain at each fixed center, not the variable amplitude evaluated at an individual internal configuration. Thus \(\rho\) and the coefficient \(\theta\) below may depend on the center parameter only and commute with the internal derivatives. The normal condition is \(L_X^*Y=0\), where \(L_XK=([K,X_I])_I\). The internal amplitude domain is contained in the indicated cone; the radial frame used below is defined on the entire cone, whether or not the chosen Dirichlet domain is star-shaped.

Let \(N_{\rm b}\) be the excitation operator of the actual normal quadratic Hessian, and let \(F_{\rm exc}\) be the actual cross fermion operator minus its lowest eigenvalue. Both depend on the block background. Put \(c_*=1+2\sqrt2\) and
\[
\theta=\frac12-\frac{2c_*}{\rho^3}.
\]
After flattening the physical tube measure and using the radial normal frame, the compact-core singlet comparison is
\[
\boxed{
\widetilde H_{N,m}^{\rm tube}
\ge
T_{\rm center}^{\nabla}
+\theta H_{{\rm int},m}^{\rm can}
+\frac14N_{\rm b}+F_{\rm exc}
+M_m(C)+M_m(Y)
-\frac{802d}{\rho^2}.
}
\tag{2}
\]
Here \(H_{{\rm int},m}^{\rm can}\) is the sum of the canonical internal block BFSS Hamiltonians, all with ambient coupling \(1/N\), acting by flat internal derivatives at fixed reference fast coordinate. In particular, \(\theta\ge1/4\). The center kinetic form remains covariant and nonnegative. This statement identifies the internal comparison required for a subsequent heat argument; it does not itself replace the center kinetic form by a scalar center heat kernel.

The argument is pointwise in the center parameter. It applies over a center patch whenever the displayed assumptions have common bounds; estimates with a varying pointwise \(\rho\) can be weakened using a positive lower bound for it. All ordinary and fast fermion states are retained.

## Real normalization

Use the full Hilbert–Schmidt norm on Hermitian and anti-Hermitian \(N\times N\) matrices. An off-block Hermitian or anti-Hermitian matrix determined by a rectangular block \(Z\) has squared norm \(2\operatorname{Tr}Z^*Z\). Thus passage to rectangular complex notation multiplies both the orbit norm and each normal-coordinate norm by the same factor \(\sqrt2\). The maps \(L_X\), their adjoints, their singular values, and the estimates below are unchanged by this simultaneous isometry. Traces and the dimension \(n_{\rm f}\) in oscillator formulas are real traces and real dimensions.

The internal coordinate basis is fixed and Hilbert–Schmidt orthonormal. Internal fermions are kept in the corresponding fixed frame. The normal-frame rotation acts only on the fast bosonic coordinates.

## Radial normal frame

Let \(X_t=C+tA\), \(0\le t\le1\). Define
\[
L_t=L_{X_t},\qquad
S_t=L_t^*L_t,\qquad
P_t=I-L_tS_t^{-1}L_t^*.
\]
The range of \(P_t\) is the true normal space. Set
\[
A_2=\left(\sum_I\|A_I\|_{\rm op}^2\right)^{1/2}\le3a,
\qquad
\delta=\frac{2A_2}{r_0}\le\frac3{32},
\qquad
g_t=1-2t\delta-t^2\delta^2.
\tag{3}
\]
The least singular value of \(L_t\) is at least \(r_0-2A_2\ge\rho\).

For an ambient nine-tuple, use
\[
\|Y\|_{\infty,2}
=\left(\sum_I\|Y_I\|_{\rm op}^2\right)^{1/2}.
\]
The center map has norm \(r_0\), and the internal perturbation has norm at most \(2A_2\), both between the appropriate operator-norm spaces. Consequently
\[
\|S_t-r_0^2I\|_{\infty\to\infty}
\le(2t\delta+t^2\delta^2)r_0^2.
\]
Neumann inversion gives
\[
\|S_t^{-1}\|_{\infty\to\infty}
\le\frac1{g_t r_0^2},
\qquad
\|P_t\|_{\infty,2\to\infty,2}
\le1+\frac{(1+t\delta)^2}{g_t}=\frac2{g_t}.
\tag{4}
\]
In particular, \(g_t\ge g_1\ge823/1024>4/5\).

Let \(U_t\) be ambient Kato transport:
\[
\dot U_t=[\dot P_t,P_t]U_t,\qquad U_0=I.
\]
It is orthogonal in the Hilbert–Schmidt metric, intertwines \(P_0\) and \(P_t\), and restricts to normal parallel transport \(Q_t\). Its generator is
\[
[\dot P_t,P_t]
=P_tL_AS_t^{-1}L_t^*
-L_tS_t^{-1}L_A^*P_t.
\]
Therefore
\[
\|[\dot P_t,P_t]\|_{\infty,2\to\infty,2}
\le\frac{4\delta(1+t\delta)}{g_t^2},
\qquad
\int_0^1\frac{4\delta(1+t\delta)}{g_t^2}\,dt
=2(g_1^{-1}-1)<\frac12.
\tag{5}
\]
Every relative transport \(U_tU_s^{-1}\) thus has operator-tuple norm less than \(2\). The full ambient connection \(U^*dU\) has off-diagonal tangent-normal components; the connection used below is only its normal compression.

Choose the reference fast space \(\operatorname{Ran}P_0\) and write \(Y=Q_1y\). In the resulting flat reference fiber, let
\[
\nabla_i=\partial_i+M_i,\qquad
M_i=(\omega_i y)\cdot\nabla_y
\tag{6}
\]
be the actual internal horizontal derivative. Each \(\omega_i\) is real skew. With the convention \(\nabla=\partial-\langle Q^*dQ\,y,\nabla_y\rangle\), \(\omega=-Q^*dQ\). Reversing this common connection convention only reverses the radial curvature formula and does not change any bound below.

For \(U=L_XS^{-1/2}\), define \(E_H=P L_HS^{-1/2}\). The normal curvature, up to that common sign, is
\[
\mathcal F_X(H,K)
=E_HE_K^*-E_KE_H^*
=P(L_HS^{-1}L_K^*-L_KS^{-1}L_H^*)P.
\]
Radial gauge gives
\[
\omega_H(A)
=\pm\int_0^1t\,Q_t^*\mathcal F_{X_t}(A,H)Q_t\,dt.
\tag{7}
\]
The first curvature slot is \(A\), not \(tA\). The construction is equivariant under the residual block conjugation group because the center is block scalar and the Kato equation is conjugation covariant.

## Operator and Casimir bound

For normal \(Y\) at \(X_t\), put \(Y_2=\|Y\|_{\infty,2}\). The two terms in the curvature formula obey
\[
\|E_AE_H^*Y\|
\le\frac{4A_2Y_2}{\rho^2}\|H\|,
\qquad
\|P L_HS_t^{-1}L_A^*Y\|
\le\frac{4A_2Y_2}{g_t r_0^2}\|H\|.
\tag{8}
\]
The first estimate uses \(\|E_A\|\le2A_2/\rho\) and
\(\|L_H^*Y\|\le2Y_2\|H\|\). The second uses
\(\|L_A^*Y\|_{\rm op}\le2A_2Y_2\), (4), and
\(\|L_HZ\|\le2\|Z\|_{\rm op}\|H\|\).
Since
\[
4\left[\left(\frac{32}{29}\right)^2+\frac{1024}{823}\right]<10,
\]
their sum is at most \(10A_2Y_2\|H\|/r_0^2\).

Along (7), relative transport bounds \(Y_2(t)\) by twice its physical endpoint value. Integration of \(t\) cancels this factor two. Thus the operator norm of the entire internal row satisfies
\[
\boxed{
\|H\longmapsto\omega_Hy\|
\le\frac{90a\,a_Y}{r_0^2}
=:v(Y).
}
\tag{9}
\]
Equivalently,
\(\sum_i|\langle\omega_i y,\xi\rangle|^2\le v(Y)^2|\xi|^2\).
The estimate is independent of rank and uses the physical endpoint cone, not an assumed operator-norm bound on the reference coordinate.
For all subsequent form estimates, use the constant cone bound
\[
v_*=\frac{90a\rho}{32r_0^2},
\qquad v(Y)\le v_*.
\]
It is independent of the internal and fast coordinates at each fixed center.

The internal color completeness estimates are
\[
\sum_iL_iL_i^*\le N I,\qquad
\sum_iL_i^*L_i\le9N I.
\]
They imply
\[
\sum_i\|\mathcal F_{X_t}(A,H_i)Y\|^2
\le\frac{576Na^2}{\rho^4}|Y|^2.
\]
For example, the two squared row bounds before taking their square roots are \(36Na^2/\rho^4\) and \(324Na^2/\rho^4\); their square-root sum is \(24\sqrt N a/\rho^2\). Minkowski in (7), using \(\int_0^1t\,dt=1/2\), gives
\[
\boxed{
\sum_i\omega_i^*\omega_i
\le\frac{144Na^2}{\rho^4}I.
}
\tag{10}
\]
Restricting the coordinate sum to block-traceless internal directions only decreases these bounds.

## Angular annihilation identity

At fixed background, let \(\Omega\) be the actual positive real fast frequency matrix, with
\[
r_{\rm f}=\lambda_{\min}(\Omega)\ge\frac{\rho}{\sqrt2},
\qquad
w=\lambda_{\max}(\Omega),\qquad
\frac{w}{r_{\rm f}}\le2.
\tag{11}
\]
These hypotheses follow on (1) from the actual Hessian. Indeed, the spatial curvature matrix obeys \(\|2\mathscr C\|\le128a^2\), while the intertwiner singular values lie between \(r_0-6a\) and \(r_0+6a\). Hence
\[
\Omega^2\ge\rho^2-128a^2\ge\frac{\rho^2}{2},
\qquad
\Omega^2\le(r_0+6a)^2+128a^2\le2\rho^2,
\]
which proves (11). The frozen quadratic hypotheses in the cited source hold as well.

The cross fermion excitation gap has the same lower bound. On the rectangular color space, let \(D_I Z=X_I^1Z-ZX_I^2\). Since the scalar center commutes, the curvature is
\[
[D_I,D_J]Z=[A_I^1,A_J^1]Z-Z[A_I^2,A_J^2],
\qquad
\|[D_I,D_J]\|\le4a^2.
\]
The square of the one-particle fermion operator \(\sum_I\Gamma^I\otimes D_I\) is \(I_{16}\otimes S+\sum_{I<J}\Gamma^I\Gamma^J\otimes[D_I,D_J]\). Its curvature term has norm at most
\[
36\cdot4a^2=144a^2
\le\frac{144}{58^2}\rho^2<\frac{\rho^2}{2}.
\]
Therefore every cross fermion excitation frequency is at least \(\rho/\sqrt2\). This conclusion does not require an upper bound on the center separation.

Put
\[
b=\nabla_y+N\Omega y,\qquad
N_{\rm b}=\frac1{2N}\sum_jb_j^*b_j,
\qquad
q_i=N(\omega_i y)\cdot\Omega y,
\qquad
B_i=(\omega_i y)\cdot b=M_i+q_i.
\]
Since \(M_i^*=-M_i\), the exact identity is
\[
B_i^*B_i=M_i^*M_i-[M_i,q_i]+q_i^2,
\qquad
M_i^*M_i\le B_i^*B_i+[M_i,q_i].
\tag{12}
\]
The favorable negative quartic term is the reason this estimate preserves the fast zero-point cancellation.

Write \(k=144Na^2/\rho^4\). Equation (10) gives
\[
\sum_i[M_i,q_i]
=N\sum_i\left[
(\omega_i^2y)\cdot\Omega y
+(\omega_i y)\cdot\Omega(\omega_i y)
\right]
\le2Nwk|y|^2.
\]
The row bound (9) gives \(\sum_iB_i^*B_i\le2Nv_*^2N_{\rm b}\) as forms on the cone. Therefore
\[
T_\omega:=\frac1{2N}\sum_iM_i^*M_i
\le v_*^2N_{\rm b}+wk|y|^2.
\]
Using
\[
|y|^2\le\frac{2}{Nr_{\rm f}^2}N_{\rm b}
+\frac{n_{\rm f}}{Nr_{\rm f}},
\]
one obtains
\[
\boxed{
T_\omega
\le
\left[v_*^2+\frac{288wa^2}{\rho^4r_{\rm f}^2}\right]N_{\rm b}
+\frac{144w a^2n_{\rm f}}{\rho^4r_{\rm f}}.
}
\tag{13}
\]
No Gaussian restriction or transport estimate is used. This is an all-state form inequality.

## Connection-only supercharge

For each fixed \(\alpha\), let \(c_{\alpha i}\) be the fixed internal Clifford coefficients, so
\(\{c_{\alpha i},c_{\alpha j}\}=\delta_{ij}\). The previously audited fundamental-color estimate in [the covariant source](two-block-covariant-kinetic.md#internal-supercharge-curvature) gives
\[
\left\|\sum_i c_{\alpha i}E_i\right\|
\le\frac{6\sqrt N}{\rho}.
\]
Its use along the radial path is legitimate: internal Clifford coefficients commute with all normal maps and with Kato transport. Together with \(\|E_A\|\le6a/\rho\), equation (7) yields
\[
\left\|\sum_i c_{\alpha i}\omega_i\right\|
\le\frac{36\sqrt N\,a}{\rho^2}.
\tag{14}
\]

Set \(W_\alpha^\omega=\sum_i c_{\alpha i}\omega_i\), a skew-Hermitian operator on the tensor product of normal-index and internal Clifford spaces. The contracted commutator is
\[
\begin{aligned}
Z_\omega
&=\sum_{\alpha,i,j}c_{\alpha i}c_{\alpha j}[\omega_i,\omega_j]\\
&=2\sum_\alpha(W_\alpha^\omega)^2-16\sum_i\omega_i^2\\
&=-2\sum_\alpha(W_\alpha^\omega)^*W_\alpha^\omega
+16\sum_i\omega_i^*\omega_i.
\end{aligned}
\]
The last line is a difference of positive operators. Equations (10), (14) consequently imply
\[
\|Z_\omega\|
\le\max(32\cdot36^2,16\cdot144)\frac{Na^2}{\rho^4}
=\frac{41472Na^2}{\rho^4}.
\tag{15}
\]

Define
\[
\mathcal L_\alpha=-\frac i{\sqrt N}\sum_i c_{\alpha i}M_i,
\qquad
\mathcal E_\omega[u]=\frac1{16}\sum_\alpha\|\mathcal L_\alpha u\|^2.
\]
Expanding this square gives \(T_\omega\) plus a signed angular operator with coefficient \(Z_\omega/(32N)\). The sign depends on the linear-vector-field representation convention and is immaterial for the following upper bound. On the normal-index and complete Clifford tensor product, Cauchy–Schwarz gives
\[
|\langle u,d\rho(Z_\omega)u\rangle|
\le\|Z_\omega\|\|yu\|\|\nabla_yu\|
\le\frac{\|Z_\omega\|}{r_{\rm f}}
\left\langle N_{\rm b}+\frac{\operatorname{Tr}_{\mathbb R}\Omega}{2}\right\rangle_u.
\]
Thus (13)–(15) prove
\[
\boxed{
\mathcal E_\omega
\le
\left[
v_*^2+
\left(\frac{288w}{r_{\rm f}^2}+\frac{1296}{r_{\rm f}}\right)
\frac{a^2}{\rho^4}
\right]N_{\rm b}
+\frac{792w a^2 n_{\rm f}}{\rho^4r_{\rm f}}.
}
\tag{16}
\]

The parameters in (1) give \(a/\rho\le1/58\) and
\[
v_*^2\le\left(\frac{90}{64\cdot32}\right)^2<\frac1{512}.
\]
Using (11) and \(n_{\rm f}\le8d\), the convenient rounded consequence is
\[
\boxed{
\mathcal E_\omega
\le\left(\frac1{512}+\frac1{\rho^3}\right)N_{\rm b}
+\frac{4d}{\rho^2}.
}
\tag{17}
\]
Indeed, \(1872\sqrt2/58^2<1\) and \(1584\cdot8/58^2<4\).

## Coherent canonical comparison

Let \(Q_\alpha^\nabla\) and \(Q_\alpha^0\) be the complete covariant and canonical internal supercharges, with the same internal quartic superpotential. Their difference is exactly
\[
Q_\alpha^\nabla-Q_\alpha^0=\mathcal L_\alpha.
\]
Comparing the complete squares, rather than their kinetic parts separately, gives
\[
\frac1{16}\sum_\alpha\|Q_\alpha^\nabla u\|^2
\ge\frac1{32}\sum_\alpha\|Q_\alpha^0u\|^2-\mathcal E_\omega[u]
=\frac12\langle H_{{\rm int},0}^{\rm can}\rangle_u-\mathcal E_\omega[u].
\tag{18}
\]
The canonical identity is valid before imposing an internal singlet constraint.

The covariant supercharge curvature estimate in [the audited source](two-block-covariant-kinetic.md#internal-supercharge-curvature) is two-sided, with allowance
\[
\frac{36\sqrt2}{\rho^3}N_{\rm b}+\frac{288d}{\rho^2}.
\]
Combining it with (17)–(18), and then adding the nonnegative internal mass, yields
\[
\boxed{
H_{{\rm int},m}^{\nabla}
\ge\frac12H_{{\rm int},m}^{\rm can}
-\left(\frac1{512}+\frac{52}{\rho^3}\right)N_{\rm b}
-\frac{292d}{\rho^2}.
}
\tag{19}
\]
The fixed factor \(1/2\) is coherent across internal kinetic, quartic, and fermionic terms. No estimate of a fixed fraction of the internal fermionic potential by itself was used.

The actual geometric and frozen-fiber comparison, equation (25) of the covariant source, contributes \(\tfrac12N_{\rm b}+F_{\rm exc}\), an internal quartic loss
\[
\varepsilon V_{\rm int},
\qquad \varepsilon=\frac{2c_*}{\rho^3},
\]
and scalar cost \(500d/\rho^2\). Since \(\rho\ge8\),
\[
\frac12-\frac1{512}-\frac{52}{\rho^3}
\ge\frac12-\frac{53}{512}>\frac14.
\]
Finally,
\[
\frac12H_{{\rm int},m}^{\rm can}-\varepsilon V_{\rm int}
=\left(\frac12-\varepsilon\right)H_{{\rm int},m}^{\rm can}
+\varepsilon(T_{\rm int}+F_{\rm int}+M_{\rm int})
\ge\theta H_{{\rm int},m}^{\rm can}
-72\varepsilon d_{\rm int}a,
\]
where \(d_{\rm int}=\sum_s(n_s^2-1)\le d\). The internal fermion bound is the same one used in [coherent block stability](coherent-block-stability.md). Its new scalar cost is
\[
72\varepsilon d_{\rm int}a
\le\frac{72c_*}{29}\frac d{\rho^2}
<\frac{10d}{\rho^2}.
\]
The total allowance is \(500+292+10=802\), which proves (2).

## Uniform patch consequence

Suppose a center patch has \(|c_1-c_2|\ge R\), and the internal domain has \(a_A\le M\le R/64\). Set
\[
r=R-6M\ge8,
\qquad
a_Y\le r/32.
\]
At each center, use the radial construction with its actual center gap \(r_0=|c_1-c_2|\) and the common cap \(a=M\). Its local \(\rho=r_0-6M\) is at least \(r\). Equations (2), (17), and (19) can therefore be weakened to common constants. In particular,
\[
\boxed{
\widetilde H_{N,m}^{\rm tube}
\ge T_{\rm center}^{\nabla}
+\frac14H_{{\rm int},m}^{\rm can}
+\frac14N_{\rm b}+F_{\rm exc}
+M_m(C)+M_m(Y)-\frac{802d}{r^2}.
}
\tag{20}
\]
Reducing the internal coefficient to \(1/4\) is allowed by the full-space nonnegativity of the canonical internal BFSS Hamiltonian, including its positive scalar mass. The actual cross excitation operators remain in (20); the argument does not replace their variable eigenbases by fixed ones.

## Domain and scope

All identities first hold on smooth compactly supported equivariant sections of an injective normal patch. Kato transport is an orthogonal change of fast coordinates and preserves flat fiber measure. The reference normal space depends on the center parameter but is independent of the internal coordinates. Thus the canonical internal derivatives in (18) are actual flat derivatives at fixed reference fast coordinate.

The physical fast cone becomes a possibly internal-coordinate-dependent Dirichlet domain in this frame. The proof does not replace that domain by a product before establishing (2). Subsequent domain enlargement for a heat estimate must use zero extension from the Dirichlet form domain. On relatively compact internal and center subpatches with a uniform gap, the displayed compact-core bounds extend to the corresponding local closed forms by the oscillator control above and the standard Dirichlet core approximation.

The theorem retains a covariant center kinetic form. It supplies the canonical internal factor that was missing from the earlier physical two-block comparison. A heat-trace factorization, global branch selection, collision cover, rank-uniform localization, and the prescribed ordered thermal limits remain separate steps.
