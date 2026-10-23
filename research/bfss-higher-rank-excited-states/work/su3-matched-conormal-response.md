# SU(3) matched conormal response

Date: 2026-10-23. Batch: 089. The complete physical core/exterior matching cancels the Dirichlet pole on its actual conormal source range with a quantitative finite-height estimate. If \(B_\lambda\) is the conormal of the unit-ball Dirichlet eigenspace, \(\mathcal M(z)\) is the actual matched boundary operator, \(p=1+\lambda\), and \(0<\zeta\le2^{-78}\), then

\[
2^{-80}\zeta p^{-2}I
\preceq\operatorname{Im}\bigl[B_\lambda^*\mathcal M(\lambda+i\zeta)^{-1}B_\lambda\bigr]
\preceq\zeta I,
\qquad
\|B_\lambda^*\mathcal M(\lambda+i\zeta)^{-1}B_\lambda\|\le\zeta
\]

for \(\lambda\ge90\). This is an estimate of the actual matched inverse on a specified source space, retaining every child branch and the full physical spectral measure. Its damping vanishes with the height. The same source annihilates every physical eigenstate at energy \(\lambda\), so it cannot provide a positive real-axis radiation bound on that eigenspace.

The research [entry](../ENTRY.md) and the accepted [core conormal](su3-retained-core-conormal.md) and [core residue](su3-retained-core-residue.md) notes were read fully. The latter supplies the numerical conormal floor used below. The new comparison concerns complete matching, not the unscreened interior response. The companion [exterior conormal height](su3-exterior-conormal-height.md) estimates the different problem in which the same vector is prescribed as an exterior boundary value. These deductions await independent review.

## Actual matching domain

Keep the fixed physical ball \(\Omega=\{\rho<1\}\), its boundary \(\Sigma\), the complete physical Hilbert space, and the original global retained construction. Let \(H=H_3^{\mathrm{phys}}\), and put

\[
\mathscr V=D(H^{1/2}),
\qquad
\|v\|_\mathscr V^2=\|v\|^2+q_H[v].
\tag{1}
\]

The trace \(\tau v=v|_\Sigma\) is locally defined in the physical Cartesian collar. It is continuous from \(\mathscr V\) into the fixed trace space \(\mathcal T\) of core residue, equation (12): a compact cutoff in this collar and the charge product rule control the local \(H^1\) norm. This does not assume a global unweighted kinetic estimate.

For nonreal \(z\), let \(\Lambda_\Omega(z)\) and \(\Lambda_{\rm ext}(z)\) be the actual interior and full physical exterior Dirichlet-to-Neumann maps, each with its own outward normal and conormal \(\partial_n/2\). The exterior Poisson solution is selected by its \(L^2\) condition at this nonreal energy. The exterior includes all binary children, regular directions and physical point or continuum branches. Define

\[
\mathcal M(z)=\Lambda_\Omega(z)+\Lambda_{\rm ext}(z).
\tag{2}
\]

No real-energy limiting absorption assertion is needed to construct these maps: the two Dirichlet operators are self-adjoint, and compact collar extensions together with their nonreal form resolvents solve the Poisson problems.

For \(g\in\mathcal T^*\), the complete field with surface source \(\tau^*g\) is \((H-z)^{-1}\tau^*g\). Its trace is continuous across \(\Sigma\), and the sum of its two outward conormals is \(g\). Thus the literal matched boundary inverse satisfies

\[
\mathcal M(z)^{-1}=\tau(H-z)^{-1}\tau^*.
\tag{3}
\]

The resolvent in (3) is used from \(\mathscr V^*\) to \(\mathscr V\); it is bounded there for every nonreal \(z\). Equation (3) specifies the actual transmission operator, not a criterion for its unknown real-energy inverse.

The same exterior map is obtained by the established retained Schur construction. Removing \(\Omega\) changes only the \(P_c=1\) physical core row. The global fast space has no component there, so its single compression \(D_f\) and its inverse are unchanged. The retained exterior Poisson field is completed by

\[
w=-R_f(z)(b_\chi-\gamma E_\chi)f.
\tag{4}
\]

The row connection and full coherence Gram stay in this equation. In the flat collar the boundary source is coherent, and the exact row isometry reconstructs the physical field in (3). There is no sum of separate channel inverses or replacement of a conic domain by a product domain.

## Complete conormal source

Let \(\mathcal E_\lambda\) be the entire unit-ball Dirichlet eigenspace, and let \(J_\lambda:\mathcal E_\lambda\to\mathscr V\) be zero extension into the physical space. It is a Hilbert-space isometry and obeys

\[
J_\lambda^*J_\lambda=I,
\qquad q_H[J_\lambda a,J_\lambda b]=\lambda\langle a,b\rangle,
\qquad \tau J_\lambda=0.
\tag{5}
\]

With \(B_\lambda a=\partial_n a/2\), the actual surface column is

\[
\boxed{
F_\lambda=\tau^*B_\lambda=(H-\lambda)J_\lambda
\quad\text{as a map into }\mathscr V^*.
}
\tag{6}
\]

It is generally not an \(L^2\) source, and \(J_\lambda a\) is generally not in \(D(H)\). The form-dual statement in (6), including its surface distribution, is essential. It is exactly the boundary source retained in batch 088.

Set \(\delta=z-\lambda\), \(R(z)=(H-z)^{-1}\), and define the actual matched field and conormal response by

\[
U_\lambda(z)=R(z)F_\lambda,
\qquad
N_\lambda(z)=B_\lambda^*\mathcal M(z)^{-1}B_\lambda.
\tag{7}
\]

Spectral calculus on the full physical operator, using the finite first moment in (5), gives the exact identities

\[
\boxed{\begin{aligned}
U_\lambda(z)&=J_\lambda+\delta R(z)J_\lambda,\\
\mathcal M(z)^{-1}B_\lambda
&=\delta\tau R(z)J_\lambda,\\
N_\lambda(z)
&=\delta I+\delta^2J_\lambda^*R(z)J_\lambda.
\end{aligned}}
\tag{8}
\]

For the last line, the spectral integral of \((t-\lambda)^2/(t-z)\) is finite because it grows only linearly in \(t\), and its affine term \(J_\lambda^*(H-\lambda)J_\lambda\) is zero by (5). This proves (8) directly in the correct domain. The general exact-range mechanism was recorded for operator-domain sources in [matching source pole cancellation](matching-source-pole-cancellation.md); here (6)--(8) evaluate it for the actual conormal distribution and its complete eigenspace.

## Finite-height upper bound

Put \(z=\lambda+i\zeta\), \(\zeta>0\). The scalar multiplier of the first line of (8) is

\[
\frac{t-\lambda}{t-\lambda-i\zeta},
\tag{9}
\]

whose modulus is at most one. Consequently

\[
\boxed{
U_\lambda(z)^*U_\lambda(z)\preceq I,
\qquad
q_H[U_\lambda(z)a]\le\lambda\|a\|^2.
}
\tag{10}
\]

These bounds concern the complete reconstructed physical field. In particular they keep its exterior mass and the fast component (4).

The actual optical identity and (8) give

\[
\operatorname{Im}N_\lambda(z)
=\zeta U_\lambda(z)^*U_\lambda(z),
\qquad
N_\lambda(z)
=i\zeta J_\lambda^*(H-\lambda)R(z)J_\lambda.
\tag{11}
\]

The second multiplier has modulus at most \(\zeta\). Also, since the first centered moment of \(J_\lambda\) vanishes, the real part can be written as the compression of
\(-\zeta^2(t-\lambda)/((t-\lambda)^2+\zeta^2)\). Therefore

\[
\boxed{
\|N_\lambda(z)\|\le\zeta,
\quad
0\preceq\operatorname{Im}N_\lambda(z)\preceq\zeta I,
\quad
-\tfrac\zeta2 I\preceq\operatorname{Re}N_\lambda(z)\preceq\tfrac\zeta2 I.
}
\tag{12}
\]

The unscreened core pole has size \(\zeta^{-1}\). Its actual matched conormal-force response instead has the evaluated size (12), without a bound on an arbitrary exterior inverse.

## Fixed global trace extension

The accepted core residue bound gives, for \(\lambda\ge90\),

\[
\|B_\lambda a\|_{\mathcal T^*}\ge\tfrac14\|a\|.
\tag{13}
\]

We now transfer it to the physical form dual with a numerical fixed-collar constant. For a physical \(H^1(\Omega)\) extension \(v\) of a boundary value \(g\), reflect it radially into \(1<r<5/4\) using \(r'=2-r\), and multiply by a cutoff equal to one at \(r=1\), zero at \(r=5/4\), and with derivative at most eight. Glue this to \(v\) inside the ball and set it to zero beyond \(5/4\).

The volume ratio in the reflected annulus is at most

\[
\left(\frac{r}{2-r}\right)^{71}
\le(5/3)^{71}<2^{53}.
\tag{14}
\]

Radial derivatives have the same size, and the reflected tangential derivative factor is at most one. The cutoff derivative and (14) therefore give a full \(H^1\) norm at most \(2^{31}\|v\|_{H^1(\Omega)}\). The construction commutes with the physical gauge action. On its support, the literal bounds \(V\le\rho^4\) and \(\|F\|\le28\rho\) give

\[
\|u\|_\mathscr V^2
\le\tfrac12\|\nabla u\|^2+39\|u\|^2
\le2^6\|u\|_{H^1}^2.
\tag{15}
\]

Taking the infimum over the interior extension, and rounding upward, proves that every \(g\in\mathcal T\) has a global physical extension with

\[
\tau\mathcal E g=g,
\qquad
\|\mathcal E g\|_\mathscr V\le2^{36}\|g\|_\mathcal T.
\tag{16}
\]

Only the existence and this bound are used; no particular minimizing extension is required. Its support is inside the unchanged flat core, so no exterior fast or conic coefficient enters (15).

By duality, (6), (13) and (16) give the actual global source floor

\[
\boxed{
\|F_\lambda a\|_{\mathscr V^*}
=\|(H+1)^{-1/2}F_\lambda a\|
\ge2^{-38}\|a\|,
\qquad\lambda\ge90.
}
\tag{17}
\]

## Finite-height lower bound

The source floor also controls the complete matched field at the specified height. For \(u=U_\lambda(\lambda+i\zeta)a\), its exact spectral representation gives

\[
q_H[u]-\lambda\|u\|^2
=\langle a,\operatorname{Re}N_\lambda(\lambda+i\zeta)a\rangle
\le\tfrac\zeta2\|a\|^2.
\tag{18}
\]

Moreover \(F_\lambda a=(H-\lambda-i\zeta)u\). For \(t\ge0\),

\[
\frac{(t-\lambda)^2+\zeta^2}{1+t}
\le t+\lambda^2+\zeta^2.
\tag{19}
\]

Integrating (19) against the actual spectral measure of \(u\), then using (17)--(18), gives

\[
2^{-76}\|a\|^2
\le(\lambda(1+\lambda)+\zeta^2)\|u\|^2
+\tfrac\zeta2\|a\|^2.
\tag{20}
\]

For \(0<\zeta\le2^{-78}\), the last term is absorbed. Since \(\lambda(1+\lambda)+\zeta^2\le(1+\lambda)^2\), a sufficient rounded bound is

\[
\boxed{
2^{-80}p^{-2}I
\preceq U_\lambda(\lambda+i\zeta)^*U_\lambda(\lambda+i\zeta)
\preceq I,
\qquad p=1+\lambda,\quad\lambda\ge90.
}
\tag{21}
\]

Combining (11) and (21) proves the advertised actual matched estimate

\[
\boxed{
2^{-80}\zeta p^{-2}I
\preceq\operatorname{Im}N_\lambda(\lambda+i\zeta)
\preceq\zeta I,
\qquad \|N_\lambda(\lambda+i\zeta)\|\le\zeta.
}
\tag{22}
\]

There is no threshold separation, finite child spectral window, or assumed absence of physical point spectrum in (20)--(22). The estimate is uniform on the entire finite-dimensional Dirichlet eigenspace and has no multiplicity factor.

Along the actual unbounded Dirichlet sequence take \(M=\lambda\), \(p=1+M\), and the active physical height \(\zeta=2^{-19500}\sqrt M\,p^{-5}\). Then

\[
2^{-19580}\sqrt M\,p^{-7}I
\preceq\operatorname{Im}N_M(M+i\zeta)
\preceq2^{-19500}\sqrt M\,p^{-5}I.
\tag{23}
\]

These are boundary-source response bounds. They are not bounds for the full resolvent observed on arbitrary captured physical states.

## Point branch and radiation distinction

Let \(P_\lambda^{\rm phys}\) be the full physical eigenprojection at exactly \(\lambda\), including all multiplicities; it may be zero. Dominated spectral convergence in (9) gives

\[
U_\lambda(\lambda+i\zeta)
\longrightarrow(1-P_\lambda^{\rm phys})J_\lambda,
\qquad
\frac{N_\lambda(\lambda+i\zeta)}{i\zeta}
\longrightarrow I-J_\lambda^*P_\lambda^{\rm phys}J_\lambda.
\tag{24}
\]

The convergence is in norm on the finite-dimensional source space. Thus (21) also proves the numerical overlap deficit

\[
\boxed{
I-J_\lambda^*P_\lambda^{\rm phys}J_\lambda
\succeq2^{-80}(1+\lambda)^{-2}I.
}
\tag{25}
\]

It excludes complete concentration of a full physical energy-\(\lambda\) eigenstate in this fixed interior Dirichlet eigenspace. It does not force \(P_\lambda^{\rm phys}=0\).

The surface source (6) has an exact compactly supported distributional solution \(J_\lambda a\) at the real energy \(\lambda\), whose exterior is zero. Also \(P_\lambda^{\rm phys}F_\lambda=0\) in the form-dual pairing. Any physical eigenstate at that same energy is therefore invisible to this matched source. The strong vertical limit in (24) retains the possible eigenprojection subtraction; it is not replaced by \(J_\lambda\).

This is the structural reason that the lower bound in (22), despite using the full exterior, is only proportional to \(\zeta\). It is a mass estimate for a globally matched conormal force, not a positive real outgoing flux. Prescribing \(B_\lambda a\) as an exterior boundary value is a different problem, treated in the companion note. Neither input can be substituted for the other.

The same proof applies to the positive retained principal \(A_{\rm ret}\) before its fast-return subtraction: its form agrees with the physical form on the entire fixed collar, and the source, trace extension and moment identity are unchanged. Its projection in (24)--(25) must then be its own eigenprojection. For the actual Schur problem, equations (3)--(4) instead give the physical reconstruction used throughout this note.

No quantitative projection of a general core state onto the real radiating channels, no inverse bound for arbitrary matching data, and no positive-point-spectrum exclusion follows from these results. The new evaluated estimate closes the conormal-force pole cancellation at the active height. The missing step is radiation or matching control on data that do not carry the exact annihilation (6).
