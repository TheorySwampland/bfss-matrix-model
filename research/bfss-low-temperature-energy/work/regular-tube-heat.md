# Regular-tube heat bound

This note proves a heat-trace upper bound for the actual singlet Dirichlet Hamiltonian on an injective regular normal tube. It retains the complete transverse oscillator and fermion spectrum. The root gap is independent of the scalar mass, and the mass-dependent oscillator factor has only \(9(N-1)\) coordinates. A sharper packing estimate proves that the normalized local logarithmic trace tends to \(-\infty\) when rank tends to infinity at fixed positive mass and root gap.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The geometric input is the [normal-tube form](normal-tube-lift.md), its [metric derivation](normal-tube-metric-review.md), and the [horizontal Jacobian bound](horizontal-jacobian-bound.md). The complete fast spectrum comes from the [normal-fiber comparison](normal-fiber-completion.md). Global injectivity, a complete localization cover, and collision control remain separate requirements.

The full quotient and infinite-fiber heat argument passed an [independent review](regular-tube-heat-review.md). The packing constants were also checked separately.

## Statement

Let \(N\ge2\), \(d=N^2-1\), \(m>0\), and \(\rho_0>0\). Use the regular commuting manifold \(\mathcal M_N\) and normal bundle from the geometric source. Let \(\mathscr U\) be a gauge-invariant open normal-bundle domain on which \(\Phi(C,Y)=C+Y\) is injective, and assume

\[
\rho(C)=\min_{a<b}|\Delta_{ab}(C)|\ge\rho_0,
\qquad
\max_I\|Y_I\|_{\rm op}<\rho(C)/32.
\tag{1}
\]

Write \(\Omega=\Phi(\mathscr U)\), and let \(H^D_{\Omega,N,m}\) be the original BFSS Hamiltonian with Dirichlet form domain in \(\Omega\), restricted to all gauge singlets. Then, for every \(\beta>0\),

\[
\boxed{
\operatorname{Tr}_{\rm singlet}e^{-\beta H^D_{\Omega,N,m}}
\le
e^{987\beta d/\rho_0^2}
256^{N-1}
\coth\!\left(\frac{\beta\rho_0}{8}\right)^{8N(N-1)}
\left[2\sinh\!\left(\frac{\beta m}{4}\right)\right]^{-9(N-1)}.
}
\tag{2}
\]

No upper bound on the commuting background or on the ratios of its root frequencies is needed. The assertion is about the full local Dirichlet trace, with every transverse excitation present.

## Singlet quotient

The cited horizontal theorem gives, after the unitary flattening of the normal-fiber Jacobian,

\[
\widetilde H^D_{\Omega,N,m}
\ge
\frac1{8N}\sum_{\mu}\mathcal H_\mu^*\mathcal H_\mu
+\frac14H_{\rm fast}^{(0)}(C)
+\frac{Nm^2}{2}(|C|^2+|Y|^2)
-\frac{987d}{\rho_0^2}.
\tag{3}
\]

Here the horizontal derivative contains the orthogonal normal-bundle connection and, if used, a unitary fermion-frame connection. Equation (3) follows by rounding \(64/(441N)\) down to \(1/(8N)\). Its measure is \(d\mathrm{vol}_{\mathcal M_N}(C)\,dY\); the real normal-Jacobian drift has already been controlled in the source.

Represent a commuting tuple by labeled joint eigenvalues

\[
D=(D_1,\ldots,D_N),\qquad D_a\in\mathbb R^9,
\qquad \sum_aD_a=0,
\]

with \(D_a\ne D_b\). These coordinates lie in a Euclidean space \(\mathcal C_N\cong\mathbb R^{9(N-1)}\). There is no ordering by a selected spatial component and hence no artificial ordering hyperplane. Put \(\omega_{ab}=|D_b-D_a|\).

The tangent metric on \(\mathcal M_N\) is the orthogonal sum of the flat Cartan metric and the gauge-orbit metric. Each positive root has two real orbit directions of length factor \(\omega_{ab}\). Thus

\[
d\mathrm{vol}_{\mathcal M_N}
=c_NJ_0(D)\,dD\,d\mu_{SU(N)/T},
\qquad
J_0(D)=\prod_{a<b}\omega_{ab}^2,
\tag{4}
\]

locally, with the usual finite Weyl multiplicity on the labeled cover. The constant \(c_N\) and that multiplicity are absorbed into the constant normalization of the quotient isometry.

A singlet section is determined by its restriction to diagonal \(D\). That restriction is neutral under the residual torus and equivariant under the Weyl permutation of labels, with the induced action on normal coordinates and fermions. Its squared norm uses the measure \(J_0(D)\,dD\,dY\). In (3), the sum over horizontal directions splits into Cartan and orbit squares. Drop only the nonnegative orbit squares. The remaining Cartan derivative, denoted \(\nabla^{\mathcal E}\), is a unitary connection on the normal-fiber Hilbert bundle, with fiber

\[
\mathcal E_D=L^2(\mathcal S_D,dY)\otimes\mathcal F_N.
\tag{5}
\]

Here \(\mathcal F_N\) is the complete fermion space. In a fixed Cartesian fermion frame, its Cartan connection is zero; changing that frame only adds a unitary matrix connection. The normal part acts by orthogonal transport of the real Euclidean space \(\mathcal S_D\).

## Base Jacobian

Let \(\ell_0=\log J_0\) and multiply the quotient section by \(J_0^{1/2}\). On a compact smooth core,

\[
\begin{aligned}
\frac1{8N}\int J_0|\nabla^{\mathcal E}u|^2\,dD
={}&\frac1{8N}\int|\nabla^{\mathcal E}(J_0^{1/2}u)|^2\,dD\\
&+\int V_0(D)|J_0^{1/2}u|^2\,dD,
\end{aligned}
\]

where

\[
V_0(D)=\frac1{16N}\Delta_D\ell_0
+\frac1{32N}|\nabla_D\ell_0|^2.
\tag{6}
\]

The connection is unitary, so differentiation of the fiber norm is the ordinary scalar differentiation needed for this integration by parts.

For one pair, \(\Delta_{\mathbb R^9}\log|z|=7/|z|^2\). The two eigenvalue coordinates give a further factor two; restricting to the center-free hyperplane does not change the Laplacian of a function of their difference. Consequently

\[
\Delta_D\log J_0
=28\sum_{a<b}\omega_{ab}^{-2}>0,
\qquad V_0\ge0.
\tag{7}
\]

Thus flattening the gauge-orbit volume produces no negative scalar cost. Drop \(V_0\) and the nonnegative normal regulator \(Nm^2|Y|^2/2\).

Let \(B\subset\mathcal C_N\) be the labeled base projection of \(\mathscr U\). Extend compact-core sections by zero from the actual normal domain to the complete normal fibers over \(B\). This is a Dirichlet domain enlargement: the horizontal and vertical forms of the extended sections are unchanged. The fast form is local in \(Y\), so its kinetic and multiplication terms also agree on the compact core. Form closure gives the same comparison for the Dirichlet domain. Enlarge further by forgetting the residual torus and Weyl conditions. Min–max then bounds the trace in (2) by \(e^{987\beta d/\rho_0^2}\) times the trace of

\[
L_B=
\frac1{8N}(\nabla^{\mathcal E})^*\nabla^{\mathcal E}
+\frac{Nm^2}{2}|D|^2
+\frac14H_{\rm fast}^{(0)}(D)
\tag{8}
\]

on the complete bundle over \(B\), with base Dirichlet realization. Forgetting the finite Weyl condition enlarges the Hilbert space; it introduces no extra multiplicative \(N!\) in this upper bound.

## Complete fiber trace

Each positive root has sixteen real transverse bosonic coordinates of frequency \(\omega_{ab}\) and sixteen complex fermion excitation modes of the same frequency. The bosonic and fermionic ground energies cancel in \(H_{\rm fast}^{(0)}\). There are also \(8(N-1)\) complex Cartan fermion zero modes. Therefore

\[
\begin{aligned}
\operatorname{Tr}_{\mathcal E_D}
e^{-\beta H_{\rm fast}^{(0)}(D)/4}
&=256^{N-1}
\prod_{a<b}
\frac{(1+e^{-\beta\omega_{ab}/4})^{16}}
{(1-e^{-\beta\omega_{ab}/4})^{16}}\\
&=256^{N-1}\prod_{a<b}
\coth\!\left(\frac{\beta\omega_{ab}}8\right)^{16}\\
&\le C_{N,\beta,\rho_0},
\end{aligned}
\tag{9}
\]

where

\[
C_{N,\beta,\rho_0}
=256^{N-1}
\coth\!\left(\frac{\beta\rho_0}{8}\right)^{8N(N-1)}.
\]

This formula uses the full fiber, including the Cartan fermions. It does not impose neutrality or select a fast vacuum.

## Finite-bundle heat estimate

For each integer \(R\ge0\), let \(P_R(D)\) be the projection onto total Hermite levels at most \(R\) of a fixed-frequency isotropic oscillator on \(\mathcal S_D\), tensored with the complete fermion space. Its construction is intrinsic to the Euclidean fiber. Orthogonal normal parallel transport preserves it, and any unitary fermion-frame transport also preserves it. The projections therefore define nested finite-rank Hermitian bundles and commute with \(\nabla^{\mathcal E}\).

Compress (8) to this bundle. It has the form

\[
L_R=A_R+B_R(D),
\qquad
A_R=\frac1{8N}\nabla_R^*\nabla_R+\frac{Nm^2}{2}|D|^2,
\qquad
B_R(D)=\frac14P_RH_{\rm fast}^{(0)}(D)P_R\ge0.
\tag{10}
\]

The compression is of the complete fast operator. The projection need not commute with its variable-frequency spectral projections. Fiber min–max gives

\[
\operatorname{Tr}_{\operatorname{Ran}P_R(D)}e^{-\beta B_R(D)}
\le\operatorname{Tr}_{\mathcal E_D}e^{-\beta H_{\rm fast}^{(0)}(D)/4}
\le C_{N,\beta,\rho_0}.
\tag{11}
\]

For clarity, the trace estimate can be proved directly with finite-dimensional parallel transport. The finite-bundle Feynman–Kac theorem applies to \(A_R+B_R\); see [Güneysu, Theorem 2.11](https://arxiv.org/pdf/1109.0151). Its hypotheses allow arbitrary open Riemannian manifolds and nonnegative locally integrable matrix potentials. The Friedrichs realization on \(B\) gives killing at its boundary, and a constant metric rescaling gives the coefficient \(1/(8N)\). The scalar mass potential is included in the scalar heat kernel.

Along a surviving closed base path, discretize the ordered matrix exponential into \(r\) equal time steps. Its fiber trace is a product of \(e^{-\beta B_R(D_j)/r}\), interleaved with unitary parallel transports and an endpoint unitary. Schatten Hölder gives

\[
\left|\operatorname{tr}\prod_{j=1}^r
\left(U_j e^{-\beta B_R(D_j)/r}\right)\right|
\le\prod_{j=1}^r
\left(\operatorname{tr}e^{-\beta B_R(D_j)}\right)^{1/r}
\le C_{N,\beta,\rho_0}.
\tag{12}
\]

All fibers can be identified along the path by the same unitary transport. A surviving path on a fixed compact time interval has compact image inside \(B\), so the finite matrix coefficients are bounded along it. Ordered-product convergence then preserves (12). Local base exhaustion gives the same statement without a global boundedness assumption on the connection or frequencies.

Let

\[
A_B^{\rm sc}=-\frac1{8N}\Delta_D+\frac{Nm^2}{2}|D|^2
\]

be the scalar Dirichlet operator on \(B\). Integrating the diagonal kernel estimate proves

\[
\operatorname{Tr}e^{-\beta L_R}
\le C_{N,\beta,\rho_0}\operatorname{Tr}e^{-\beta A_B^{\rm sc}}
\le C_{N,\beta,\rho_0}
\left[2\sinh\!\left(\frac{\beta m}{4}\right)\right]^{-9(N-1)}.
\tag{13}
\]

The last comparison enlarges the scalar Dirichlet domain to all \(\mathcal C_N\). Its oscillator frequency is \(m/2\). Equivalently, one can obtain the finite-bundle estimate by trace Golden–Thompson and unitary-connection heat-kernel domination. Equation (12) explicitly shows why varying fast eigenbases and noncommuting parallel transports cause no extra multiplicity factor.

## Infinite-fiber passage

The Dirichlet form in (8) is the Friedrichs closure of smooth sections compactly supported in the base and normal variables. Its form core can be exhausted explicitly. Let \(Q_{\rm iso}=-\Delta_Y+|Y|^2\). On every compact base set \(K\Subset B\), the upper and lower root-frequency bounds and the bounded fermion matrices give constants \(c_K,C_K>0\) such that

\[
c_KQ_{\rm iso}-C_K
\le\frac14H_{\rm fast}^{(0)}(D)
\le C_K(Q_{\rm iso}+1),
\qquad D\in K,
\tag{14}
\]

as fiber forms. These constants may depend on the fixed rank and on \(K\); the heat bound (13) does not.

First approximate from the defining Dirichlet/Friedrichs core, giving sections whose base supports are compact subsets of \(B\). For a section \(u\) with such support, (14) gives \(Q_{\rm iso}^{1/2}u\in L^2\). Spectral truncation implies \(P_Ru\to u\) in this norm and in \(L^2\), hence in the fast form norm. Since \(P_R\) commutes with the connection,

\[
\nabla^{\mathcal E}P_Ru=P_R\nabla^{\mathcal E}u,
\]

so convergence holds in the horizontal form norm as well. The scalar mass term is bounded on the compact base support. For fixed \(R\), ordinary smooth approximation in the finite-rank bundle completes the base form approximation.

Equivalently, beginning with the defining compact smooth core, Hermite projection converges in the displayed oscillator and base-derivative norms. The resulting finite-Hermite sections belong to the original form closure: multiply them by smooth radial cutoffs in \(Y\) and pass to the limit. Orthogonal normal transport preserves \(|Y|\), so these radial cutoffs commute with its connection; their normal derivative errors vanish by Gaussian Hermite decay. This also verifies the exhaustion without assuming density of a Schwartz core in advance.

Thus the union of the compressed form domains is dense in the full form domain. Galerkin form convergence gives strong convergence of the compressed heat semigroups, extended by zero outside their ranges, to \(e^{-\beta L_B}\).

Lower semicontinuity of the positive trace passes the uniform estimate (13) to \(L_B\). It also proves that the full heat operator is trace class. Combining this with the physical min–max comparison (3)–(8) proves (2). No infinite-dimensional bundle Feynman–Kac theorem is assumed.

## Rank-first consequence

For any sequence of regions satisfying (1), equation (2) implies, at each fixed \(m,\beta,\rho_0>0\),

\[
\limsup_{N\to\infty}\frac1{N^2}
\log\operatorname{Tr}_{\rm singlet}e^{-\beta H^D_{\Omega_N,N,m}}
\le\frac{987\beta}{\rho_0^2}
+8\log\coth\!\left(\frac{\beta\rho_0}{8}\right).
\tag{15}
\]

The right side is independent of \(m\) and tends to zero as \(\rho_0\to\infty\). The same bound holds after the mass upper limit following the rank upper limit. It also survives a sum over a family whose cardinality has logarithm \(o(N^2)\), provided the same hypotheses and constants hold on every member.

## Packing consequence

Fixed positive separation of all \(N\) joint eigenvalues gives a stronger conclusion at fixed positive mass. The following elementary bound uses their full nine-dimensional geometry:

\[
\boxed{
\sum_{a=1}^N|D_a|^2
\ge\frac{9\rho_0^2}{44}
N\bigl(N^{2/9}-1\bigr).
}
\tag{16}
\]

To prove it, put \(r=\rho_0/2\), let \(v\) be the volume of the nine-dimensional radius-\(r\) ball, and take the union \(U\) of the balls centered at \(D_a\). Their interiors are disjoint. Translation and symmetry of each ball give

\[
\int_U|z|^2\,dz
=v\sum_a|D_a|^2+\frac9{11}Nvr^2.
\]

Among measurable sets of volume \(Nv\), the ball centered at zero minimizes the integral of \(|z|^2\). Its radius is \(rN^{1/9}\), so that integral is \((9/11)Nvr^2N^{2/9}\). Subtracting the within-ball contribution proves (16).

Reserve half of the slow regulator in (8). Equation (16) supplies the scalar floor

\[
\frac{Nm^2}{4}|D|^2
\ge\frac{9m^2\rho_0^2}{176}
N^2\bigl(N^{2/9}-1\bigr).
\]

The remaining scalar slow operator is \(-\Delta_D/(8N)+Nm^2|D|^2/4\), with oscillator frequency \(m/(2\sqrt2)\). Repeating the same finite-bundle heat proof yields

\[
\boxed{\begin{aligned}
\operatorname{Tr}_{\rm singlet}e^{-\beta H^D_{\Omega,N,m}}
\le{}&
\exp\!\left[
\frac{987\beta d}{\rho_0^2}
-\frac{9\beta m^2\rho_0^2}{176}
N^2\bigl(N^{2/9}-1\bigr)\right]\\
&\times256^{N-1}
\coth\!\left(\frac{\beta\rho_0}{8}\right)^{8N(N-1)}
\left[2\sinh\!\left(\frac{\beta m}{4\sqrt2}\right)\right]^{-9(N-1)}.
\end{aligned}}
\tag{17}
\]

For every fixed \(m,\beta,\rho_0>0\), the negative term in the normalized logarithm grows as \(-N^{2/9}\), whereas every other term in that logarithm is bounded. Therefore any sequence of regions under the same hypotheses satisfies

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\operatorname{Tr}_{\rm singlet}e^{-\beta H^D_{\Omega_N,N,m}}
=-\infty.
}
\tag{18}
\]

The conclusion also holds for a subexponential sum of such local traces. It uses fixed positive mass before the rank limit. It gives no analogous conclusion when \(m\) or the gap \(\rho_0\) vanishes with rank. Thus a proof of the full thermal limit must retain collision or shrinking-gap regimes; the fixed-gap tube theorem alone does not cover those regimes.

This is a local trace theorem. A collection of arbitrary injective patches is not yet a controlled IMS decomposition, and a local Dirichlet trace estimate alone is not an estimate of the original Gibbs probability of that region. Collision strata, global coverage, and localization costs remain necessary for a full thermal upper bound or the prescribed sequence of limits.
