# SU(2) global heat upper bound

This note proves a full-trace upper bound for the regulated \(SU(2)\) singlet Hamiltonian in [the problem](../input/problem.md). For every fixed \(\beta>0\),

\[
\boxed{\displaystyle
\limsup_{m\downarrow0}m^9
\operatorname{Tr}_{\rm singlet}e^{-\beta H_{2,m}}
\le128\,\beta^{-9}.}
\tag{1}
\]

In particular the trace is \(O_\beta(m^{-9})\). All fast bosonic and fermionic states are retained. The factor \(128\) is half the \(256\)-dimensional Cartan fermion space; its half is obtained by retaining the color Weyl condition and bounding its twisted heat trace separately.

The [local cluster trace](cluster-local-trace.md) supplies the finite-fiber trace method and reviewed fermion Casimir estimate. The new coordinate chooses a principal color direction from all nine matrices. A matching lower count is proved separately in [SU(2) infrared count](su2-infrared-count.md).

## Principal coordinate

Use \(t^a=\sigma^a/\sqrt2\), and arrange the nine color vectors as a real \(3\times9\) matrix \(X\). Then

\[
T=-\frac14\Delta_{\mathbb R^{27}},\qquad
V=2\sum_{I<J}|x_I\times x_J|^2,\qquad
M=m^2|X|_{\rm HS}^2.
\tag{2}
\]

Let \(r^2\) be the largest eigenvalue of \(XX^{\mathsf T}\). Where it is simple, choose its unit eigenvector \(n\) and an oriented color frame \((e_1,e_2,n)\), and write

\[
X=e_1a^{\mathsf T}+e_2b^{\mathsf T}+nz^{\mathsf T},
\qquad r=|z|,\qquad a\cdot z=b\cdot z=0.
\tag{3}
\]

Put \(u=z/r\), \(A=(a^{\mathsf T},b^{\mathsf T})^{\mathsf T}\), \(G=AA^{\mathsf T}\), and \(s=\operatorname{Tr}G\). Thus \(a,b\in u^\perp\): there are sixteen fast and nine slow real coordinates. For \(0<\eta<1\), define

\[
\Omega_{\eta,R}=\{r>R,\ s<\eta^2r^2\}.
\tag{4}
\]

The principal eigenline is smooth locally on this cone. The two signs of \(n\), and changes of the transverse color frame by \(SO(2)\), are kept in the physical coordinate identification. The potential is exactly

\[
V=2r^2s+2\det G,\qquad M=m^2(r^2+s).
\tag{5}
\]

Indeed \(XX^{\mathsf T}\) has blocks \(G,r^2\), and \(V=(\operatorname{Tr}XX^{\mathsf T})^2-\operatorname{Tr}(XX^{\mathsf T})^2\).

## Metric and measure

Use local orthonormal frames in \(u^\perp\) and \(n^\perp\), parallel at the point of calculation. Set \(v=du\), \(w_1=Da\), \(w_2=Db\), and let \(\xi_1,\xi_2\) be the components of \(dn\) toward \(e_1,e_2\). Thus \(dz=u\,dr+rv\), \(da=w_1-u(a\cdot v)\), and similarly for \(b\). Direct differentiation of (3) gives

\[
\begin{aligned}
|dX|^2={}&dr^2+|w_1|^2+|w_2|^2+r^2|v|^2+|Av|^2\\
&+\xi^{\mathsf T}(r^2I_2+G)\xi-4r\,\xi^{\mathsf T}Av.
\end{aligned}
\tag{6}
\]

Write \(M_c=r^2I_2+G\). Completing the color-angular square leaves the horizontal angular metric

\[
\mathsf H=r^2I_{u^\perp}+A^{\mathsf T}A
-4r^2A^{\mathsf T}M_c^{-1}A.
\tag{7}
\]

On a singular direction of \(A\) with squared singular value \(\lambda\), its eigenvalue is \((r^2-\lambda)^2/(r^2+\lambda)\); on \(\ker A\) it is \(r^2\). Hence on (4),

\[
0<\mathsf H\le r^2I,\qquad \mathsf H^{-1}\ge r^{-2}I.
\tag{8}
\]

The fast metric is exactly Euclidean, so this comparison loses no fast kinetic coefficient. The angular determinant in (6) is \(r^{12}\det(r^2I_2-G)^2\). Dividing its square root by the \(r^8\) in \(dz=r^8dr\,d\Omega_8(u)\) gives

\[
dX=J(r,A)\,dz\,d^{16}A\,d\Omega_2(n),
\qquad
J(r,A)=\frac{\det(r^2I_2-G)}{r^2}.
\tag{9}
\]

Frame transition functions are orthogonal and preserve these fiber measures.

### Gauge reduction

A singlet is equivariant in the color-frame variable, with its \(n\)-dependence determined by the finite fermion representation. Integration over this variable gives a fixed normalization factor. The reduced functions depend on \((z,A)\), have values in the complete fermion space \(\mathcal F\), and satisfy residual \(SO(2)\) equivariance and the Weyl condition. Their measure is \(J\,dz\,dA\).

Inverting (6) gives a nonnegative vertical color-charge form plus a horizontal covariant form. The connection comes from the completed square

\[
\xi-2rM_c^{-1}A\,du.
\tag{10}
\]

After singlet reduction the vertical generators act through finite-dimensional fermion color generators. Thus the mechanical connection on the slow coordinate is, with a consistent choice of derivative sign,

\[
\mathcal A_{\rm mech}(dz)
=2\sum_{i=1}^2[M_c^{-1}A\,dz]_i\,\mathcal T_i.
\tag{11}
\]

Here \(\mathcal T_i\) are the anti-Hermitian generators defined by the two \(dn\) directions. In conventional angular-momentum notation these directions are \((J_2,-J_1)\), since \(\omega\times e_3=(\omega_2,-\omega_1)\). There is also the usual metric connection of the fast bundle \(u^\perp\oplus u^\perp\). It rotates the fast coordinates orthogonally. A transverse-color frame connection can equivalently be represented using the residual equivariance condition.

Dropping the separate positive vertical form and applying (8) gives

\[
q_T[\phi]\ge\frac14\int J
\left(|\nabla_A\phi|^2+|\nabla_z^{\mathcal A}\phi|^2\right)\,dz\,dA.
\tag{12}
\]

This is an inverse-metric comparison with the connection retained, rather than an omission of the mixed terms in (6).

### Jacobian removal

Apply the unitary map \(f=J^{1/2}\phi\). Fast-frame and residual color rotations preserve \(J\), while the mechanical connection acts on fermions and commutes with this scalar function. Its angular covariant derivatives therefore vanish. Integration by parts on the compactly supported cone core yields

\[
q_T[J^{-1/2}f]\ge
\frac14\int\left(|\nabla_Af|^2+|\nabla_z^{\mathcal A}f|^2\right)\,dz\,dA
+\int V_J|f|^2\,dz\,dA,
\tag{13}
\]

where

\[
V_J=\frac14\left[
\frac12\left(\partial_r^2+\frac8r\partial_r+\Delta_A\right)\log J
+\frac14\left(|\partial_r\log J|^2+|\nabla_A\log J|^2\right)
\right].
\tag{14}
\]

Writing \(\kappa_i=\lambda_i(G)/r^2\), direct differentiation gives the exact expression

\[
V_J=-\frac1{r^2}
\left[\frac32+\frac14\sum_{i=1}^2
\frac{1+\kappa_i}{(1-\kappa_i)^2}\right]
\ge-\frac{C_\eta}{r^2},
\qquad
C_\eta=\frac32+\frac{1+\eta^2}{2(1-\eta^2)^2}.
\tag{15}
\]

For example \(V_J=-2/r^2\) at \(A=0\). Alternatively, the bound follows without computing the constant by writing \(J=r^2\det(I_2-(A/r)(A/r)^{\mathsf T})\); every coefficient in (14) is \(r^{-2}\) times a bounded smooth function on \(|A/r|\le\eta<1\). Dirichlet closure extends (13) to the closed forms.

## Complete fast fiber

Decompose the Yukawa potential as \(F_0(z)+F_1(A)\) by principal and transverse colors. Set

\[
\omega=\sqrt2r,\qquad
H_{\rm fast}(z)=-\frac14\Delta_A+2r^2|A|^2+F_0(z).
\tag{16}
\]

The sixteen real bosonic oscillators have total ground energy \(8\omega\), and the charged fermions have ground energy \(-8\omega\) with sixteen excitation modes of frequency \(\omega\). The sixteen Cartan Majoranas give a \(256\)-dimensional factor. Consequently

\[
H_{\rm fast}=N_b+F_{\rm exc}\ge0,\qquad
\operatorname{Tr}_{L^2(\mathbb R^{16})\otimes\mathcal F}
e^{-\tau H_{\rm fast}(z)}
=256\,\coth(\tau\omega/2)^{16},
\tag{17}
\]

where \(N_b=\sum_j\omega c_j^\dagger c_j\) denotes the bosonic excitation energy.

In a frozen orthonormal frame of \(u^\perp\),

\[
F_1=\sum_{j=1}^{16}q_jB_j,\qquad
q_j=\frac{c_j+c_j^\dagger}{2\sqrt\omega}.
\]

The reviewed [color Casimir estimate](cluster-trace-upper.md#cross-coordinate-yukawa-estimate) at \(N=2\) gives \(\sum_aB_{Ia}^2\le160\). Restricting to two colors and summing eight orthogonal spatial directions gives \(\sum_jB_j^2\le1280\). For \(0<\delta<1\),

\[
\begin{aligned}
&\delta\omega c_j^\dagger c_j+q_jB_j+\frac{B_j^2}{4\delta\omega^2}\\
&\quad=
\left(\sqrt{\delta\omega}\,c_j+
\frac{B_j}{2\sqrt\delta\,\omega}\right)^\dagger
\left(\sqrt{\delta\omega}\,c_j+
\frac{B_j}{2\sqrt\delta\,\omega}\right)\ge0.
\end{aligned}
\tag{18}
\]

The \(B_j\) commute with bosonic operators; mutual commutation among the \(B_j\) is unnecessary. Since \(F_{\rm exc}\ge0\),

\[
H_{\rm fast}+F_1
\ge(1-\delta)H_{\rm fast}-\frac{160}{\delta r^2}.
\tag{19}
\]

This is an all-state form inequality. It differentiates no slow coordinate and imposes no fast-vacuum assumption.

## Exterior comparison

Let \(H^D_{\eta,R,m}\) be the original regulated singlet Hamiltonian restricted by the Dirichlet form to (4). Put \(\gamma=1-\delta\) and \(C_{\eta,\delta}=C_\eta+160/\delta\). Combining (5), (13), and (19), and dropping \(2\det G\) and \(m^2s\), gives

\[
H^D_{\eta,R,m}\ge
-\frac14(\nabla_z^{\mathcal A})^2
+m^2r^2+\gamma H_{\rm fast}(z)-\frac{C_{\eta,\delta}}{R^2}.
\tag{20}
\]

The covariant Laplacian notation refers to its positive form \(\frac14\|\nabla_z^{\mathcal A}f\|^2\).

For the trace comparison, enlarge to the full fast fiber \(A\in u^\perp\oplus u^\perp\) at every \(|z|>R\). Formula (11) extends smoothly to that complete fiber: \(M_c=r^2I_2+G>0\) everywhere and

\[
\|M_c^{-1}A\|\le\frac1{2r}.
\tag{21}
\]

The fast-frame connection also exists on the complete bundle. The enlarged auxiliary operator is

\[
\mathcal L_{R,m}
=-\frac14(\nabla_z^{\mathcal A})^2
+m^2r^2+\gamma H_{\rm fast}(z),
\tag{22}
\]

with slow Dirichlet boundary \(r=R\). Extension by zero embeds the cone Dirichlet form into this form domain. Outside the cone, (22) need not coincide with the physical geometry. Residual \(SO(2)\) equivariance can be dropped to enlarge its space, but the Weyl condition will be kept.

Let \(g\) be the color rotation by \(\pi\) about \(e_1\). On the enlarged bundle define

\[
(\mathcal Wf)(z,a,b)=U_F(g)f(-z,a,-b).
\tag{23}
\]

This is an involution: a \(2\pi\) color rotation acts trivially in the complete fermion representation with sixteen adjoint Majorana copies. The physical space is contained in the \(\mathcal W=+1\) space. The operator (22) commutes with \(\mathcal W\). For the mechanical connection, set \(D=\operatorname{diag}(1,-1)\); its transformation is \(A\mapsto DA\), \(dz\mapsto-dz\), \(\mathcal T_i\mapsto(-D)_{ii}\mathcal T_i\), which proves equivariance of (11). The fiber potential and remaining terms have the same property.

## Connection heat estimate

The estimate needed for (22) is

\[
\boxed{
\operatorname{Tr}_{\mathcal W=+1}e^{-\beta\mathcal L_{R,m}}
\le\frac{C_{\beta,R,\gamma}}2
\left\{[2\sinh(\beta m/2)]^{-9}+2^{-9}\right\},
\quad
C_{\beta,R,\gamma}=256\,\coth(\gamma\beta\sqrt2R/2)^{16}.
}
\tag{24}
\]

The connection need not preserve, or commute with, the fast Hamiltonian.

Here is a finite-dimensional approximation proof. Take increasing projections \(P_\ell\) onto total Hermite levels of a fixed-frequency isotropic oscillator on \(\mathbb R^{16}\), tensored with the complete fermion space. These projections are invariant under fast-frame rotations, residual color rotations, and \(\mathcal W\); their ranges form finite-rank bundles over the slow exterior.

Restrict the form (22) to this range. Its covariant kinetic form is the compressed-connection kinetic form plus a nonnegative matrix potential,

\[
P_\ell(\nabla^{\mathcal A})^*\nabla^{\mathcal A}P_\ell
=(\nabla^{P_\ell\mathcal AP_\ell})^*
\nabla^{P_\ell\mathcal AP_\ell}
+\sum_\mu P_\ell\mathcal A_\mu^*(1-P_\ell)
\mathcal A_\mu P_\ell.
\tag{25}
\]

The natural fast-frame connection preserves \(P_\ell\). The mechanical coefficients are bounded multiplication operators on the fast fiber by (21), so the remaining compressed coefficients are smooth finite anti-Hermitian matrices. Drop the last term in (25) by min–max on the Weyl-even sector. This is a comparison of positive heat traces on that sector, not a monotonicity claim for a twisted trace.

The compressed fiber potential \(B_\ell(z)=\gamma P_\ell H_{\rm fast}(z)P_\ell\) is nonnegative, and fiberwise min–max gives

\[
\operatorname{Tr}e^{-\beta B_\ell(z)}
\le C_{\beta,R,\gamma}
\tag{26}
\]

uniformly in \(\ell,z\). The finite-rank covariant heat kernel is represented by scalar Brownian transport with unitary parallel transport. One precise source is Theorem 2.11 of [Güneysu, On generalized Schrödinger semigroups](https://arxiv.org/pdf/1109.0151), which applies to finite Hermitian bundles on arbitrary open manifolds and nonnegative locally integrable matrix potentials. Its Friedrichs realization on the open exterior gives killing at \(r=R\); the kinetic normalization is adjusted by a constant rescaling. Include \(m^2r^2\) in the scalar kernel. After Trotter multiplication with the \(B_\ell\) factors, Schatten Hölder bounds the fiber trace of each ordered product, including any endpoint unitary, by

\[
\prod_{j=1}^n
\left(\operatorname{Tr}e^{-\beta B_\ell(z_j)}\right)^{1/n}
\le C_{\beta,R,\gamma}.
\tag{27}
\]

Thus the ordinary trace is at most \(C_{\beta,R,\gamma}\operatorname{Tr}e^{-\beta A^D_{R,m}}\), where \(A^D_{R,m}=-\Delta_z/4+m^2|z|^2\) on \(|z|>R\). For the Weyl-twisted trace the path joins \(z\) to \(-z\), and (23) supplies an additional unitary endpoint identification. The same Hölder estimate gives

\[
\left|\operatorname{Tr}\bigl(\mathcal W e^{-\beta L_\ell}\bigr)\right|
\le C_{\beta,R,\gamma}
\int_{|z|>R}k^D_{R,m}(\beta;z,-z)\,dz
\le C_{\beta,R,\gamma}\,2^{-9}.
\tag{28}
\]

Here \(L_\ell\) denotes the finite compressed-connection operator after the positive term in (25) is dropped. The last inequality follows from scalar domination by the free kernel,

\[
k^D_{R,m}(\beta;z,-z)
\le(\pi\beta)^{-9/2}e^{-4|z|^2/\beta},
\qquad
\int_{\mathbb R^9}(\pi\beta)^{-9/2}e^{-4|z|^2/\beta}\,dz=2^{-9}.
\]

Since the Weyl projection is \((1+\mathcal W)/2\), these estimates and the full-space oscillator trace prove (24) for each finite compression.

For the infinite-fiber passage, compact-base smooth sections which are Schwartz in the fast coordinates form a form core. First truncate the base smoothly; then apply the Hermite projections. The natural connection preserves each Hermite range, and the mechanical connection is bounded on \(|z|>R\), so its commutator with \(P_\ell\) converges strongly to zero on each vector. The fixed Hermite truncations converge in the fast derivative and oscillator-moment graph norms; on a compact base the frequency \(r\) is bounded. These observations prove convergence in the complete comparison form norm. Weyl-invariant cutoffs and projections give the same core on the even sector.

The Galerkin forms therefore converge in strong resolvent sense. Lower semicontinuity of the positive Weyl-even heat trace passes (24) to the full fiber and proves trace class. No separate convergence assertion is needed for the signed twisted traces.

Consequently (20) gives the genuine exterior Dirichlet estimate

\[
\boxed{
\operatorname{Tr}e^{-\beta H^D_{\eta,R,m}}
\le128\,e^{\beta C_{\eta,\delta}/R^2}
\coth(\gamma\beta\sqrt2R/2)^{16}
\left\{[2\sinh(\beta m/2)]^{-9}+2^{-9}\right\}.
}
\tag{29}
\]

## Global cover

Fix \(0<\varepsilon<1/4\). Set \(\rho=|X|_{\rm HS}\) and, away from zero,

\[
\kappa(X)=\frac{\rho^2-r^2}{r^2}.
\tag{30}
\]

Choose smooth angle functions \(\alpha(\rho/(\sqrt3R))\) and \(\vartheta(\kappa)\). Let \(\alpha=0\) below one and \(\alpha=\pi/2\) above two; let \(\vartheta=0\) for \(\kappa\le\varepsilon^2\) and \(\vartheta=\pi/2\) for \(\kappa\ge4\varepsilon^2\). Define

\[
\chi_{\rm c}=\cos\alpha,\qquad
\chi_{\rm v}=\sin\alpha\cos\vartheta,\qquad
\chi_{\rm o}=\sin\alpha\sin\vartheta.
\tag{31}
\]

These are gauge-invariant smooth functions with summed square one. Degeneracy of the largest singular value implies \(\kappa\ge1\), where the \(\kappa\)-dependent factors are constant. On the support of \(\vartheta'\), the largest eigenvalue has gap at least a fixed multiple of \(r^2\). There \(|\nabla r|\le1\) and \(|\nabla\kappa|\le C_\varepsilon/r\). The central cutoff handles the origin. Hence the exact kinetic IMS error satisfies

\[
W_{\rm IMS}=\frac14\sum_{\nu={\rm c,v,o}}|\nabla\chi_\nu|^2
\le\frac{C_\varepsilon'}{R^2}.
\tag{32}
\]

Enlarge each support slightly to an open Dirichlet region. The valley support has \(r>R\), \(\kappa<4\varepsilon^2\), so use \(\Omega_{\rm v}=\Omega_{3\varepsilon,R/2}\). The central support lies in \(\rho<2\sqrt3R\), so use a larger fixed ball. For the outer support use \(\kappa>\varepsilon^2/2\).

Both bad regions have a mass-independent finite Dirichlet heat trace. The one-particle fermion matrix has Hilbert–Schmidt norm squared \(64|X|^2\) and dimension \(48\); its Fock ground energy is minus one quarter of its trace norm. Therefore

\[
F(X)\ge-8\sqrt3\,|X|\ge-24r.
\tag{33}
\]

Since \(|X|^2\le3r^2\), on \(\kappa\ge\varepsilon^2/2\),

\[
V\ge\varepsilon^2r^4\ge\frac{\varepsilon^2}{9}|X|^4.
\tag{34}
\]

Absorbing the linear term into this scalar quartic, and increasing an additive constant on the fixed central ball, gives on each bad region

\[
H^D_{\rm bad,m}\ge-\frac14\Delta^D+
c_\varepsilon|X|^4-C_{\varepsilon,R},
\tag{35}
\]

where \(c_\varepsilon>0\), independently of \(m\). Drop the singlet constraint to enlarge the Hilbert space and use its finite fermion dimension \(2^{24}\). The scalar trace Golden–Thompson inequality, followed by the free diagonal bound for the Dirichlet kinetic kernel, yields

\[
\operatorname{Tr}e^{-\beta H^D_{\rm bad,m}}
\le2^{24}e^{\beta C_{\varepsilon,R}}(\pi\beta)^{-27/2}
\int_{\mathbb R^{27}}e^{-\beta c_\varepsilon|X|^4}\,dX<\infty.
\tag{36}
\]

The IMS map into the direct sum of the three enlarged Dirichlet spaces is an isometry. Equation (32) gives \(\lambda_k(H_{2,m})+C_\varepsilon'/R^2\ge\lambda_k(\bigoplus_\nu H^D_{\nu,m})\) by min–max. Summing the scalar eigenvalue exponentials therefore gives

\[
Z_{2,m}(\beta)\le e^{\beta C_\varepsilon'/R^2}
\sum_{\nu={\rm c,v,o}}\operatorname{Tr}e^{-\beta H^D_{\nu,m}}.
\tag{37}
\]

This includes the full ordinary singlet trace. Apply (29) with aperture \(3\varepsilon\) and radius \(R/2\) to the valley piece, and (36) to the other pieces. At fixed \(R\), multiplying by \(m^9\) and sending \(m\downarrow0\) removes the bad-region bounds and the twisted term. Since \(m^9[2\sinh(\beta m/2)]^{-9}\to\beta^{-9}\),

\[
\limsup_{m\downarrow0}m^9Z_{2,m}(\beta)
\le128\,\beta^{-9}
e^{\beta C_{\varepsilon,\delta}''/R^2}
\coth(\gamma\beta\sqrt2R/4)^{16}.
\tag{38}
\]

For any fixed \(0<\delta<1\), letting \(R\to\infty\) proves (1).

## Scope and validation

This is a fixed-rank result for the actual regulated \(SU(2)\) Hamiltonian, with no fast-vacuum or phase restriction. It does not establish the prescribed rank-first limit or the black-D0 coefficient.

The fast-fiber algebra was independently derived, including the exact square in (18) and its Casimir constant. A separate calculation checked the metric Schur complement, Jacobian and exact scalar correction, generator convention, Weyl action, and finite-Hermite heat argument. The [complete independent review](su2-global-heat-review.md) then checked the final written source, including Dirichlet support enlargement, the full IMS cover, comparison directions, positive Weyl-even Galerkin passage, twisted heat kernel, constants, and global leading coefficient. The proof passed all checks. The finite-bundle Feynman–Kac source was checked against its stated hypotheses and normalization; no infinite-dimensional bundle theorem is assumed.
