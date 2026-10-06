# Actual physical domain closure

## Result

This note completes two domain steps requested in the [physical closure task](live-graph-physical-closure-task18.md), with the [axial scope instruction](live-axial-subfamily-root18.md) included. The complete entry and problem were read. No frozen source, status, journal, or commit is changed.

The actual Haar-normalized graph restriction has a concrete, state-independent closed-domain estimate at fixed rank. The [normalized IMS proof](live-graph-normalized-ims18.md) preserves fast kinetic coefficient one, while the independent [Fisher proof](live-graph-closure-domain-check18.md) gives a second route to the same domain inclusion. The constants of this general localizer are not yet controlled at the required rank scale.

For the separate empty-graph axial family below, the physical isometry has exactly the Vandermonde density. Its harmonic half-density removes that drift completely. At positive regulator mass, the actual physical Dirichlet domain maps into the closed flat base-plus-fiber Dirichlet form, and the direct bundle trace bound applies with no kinetic loss. This is a finite local theorem on a far-out family, not a planar cover.

## General threshold localization

Use the actual injective graph chart, its positive finite-angle Jacobian \(j(K,q)\), and its metric normal-connection fields \(D_a\) and vertical fields \(E_\mu\). Let \(c=(1+4\tau^2/r^2)^{-1}\). Choose a nonzero real bump \(\chi_0\) supported compactly inside the chart with projection compactly inside the actual total cap. With full normalized \(SU(N)\) Haar measure, put

\[
a(X)=\int_G\chi_0(\operatorname{Ad}_gX)^2\,dg,\qquad
0<\delta<\max a,\qquad \Omega_\delta=\{a>\delta\}.
\tag{1}
\]

Choose a smooth threshold \(\theta\), zero on \((-\infty,\delta]\) and positive above \(\delta\), and set \(\eta=\chi_0^2\theta(a)^2\). Then \(\bar\eta=a\theta(a)^2\), so the actual weight and isometry are

\[
W(q)=\frac{\int\chi_0(\Phi(K,q))^2j(K,q)\,dK}{a(X(q))},
\qquad V\Psi=\sqrt W f,\qquad \|V\Psi\|=\|\Psi\|.
\tag{2}
\]

The threshold cancels exactly. Its derivatives do not occur in the density estimate. Define

\[
I_\chi=\frac{\int_G|\nabla(\chi_0\circ\operatorname{Ad}_g)|^2\,dg}{a}
-\frac{|\nabla a|^2}{4a^2},\qquad
0\le I_\chi\le \frac{\|\nabla\chi_0\|_\infty^2}{\delta}.
\tag{3}
\]

For physical core states, normalized ambient IMS gives

\[
q_T[\chi_0\Psi/\sqrt a]
=q_T[\Psi]+\frac1{2N}\int I_\chi|\Psi|^2.
\tag{4}
\]

All scalar fields \(D_a,E_\mu\) have zero divergence for the product slice measure. Put \(\ell=\log j\) and

\[
J_j=c\sum_a\left(\frac12D_a^2\ell+\frac14(D_a\ell)^2\right)
+\sum_\mu\left(\frac12E_\mu^2\ell+\frac14(E_\mu\ell)^2\right),
\qquad
\Lambda_j=\sup_{\Phi^{-1}(\operatorname{supp}\chi_0)}[-J_j]_+.
\tag{5}
\]

Applying the actual ambient gradient projection to the localized vector in (4), conjugating by \(\sqrt j\) at fixed angle, and then contracting the real scalar angle factor in Hilbert norm proves

\[
\boxed{
q_T[\Psi]\ge
\frac1{2N}\int\left(c|D_B(V\Psi)|^2+|\nabla_Y(V\Psi)|^2\right)dq
-\frac{\|\nabla\chi_0\|_\infty^2/\delta+\Lambda_j}{2N}\|\Psi\|^2.
}
\tag{6}
\]

The compact support and positivity of the actual Jacobian make \(\Lambda_j\) finite. The projected cutoff support gives zero extension inside the actual cap, while the physical compact core vanishes near \(a=\delta\). These are separate boundary conditions. Applying (6) to differences of physical core approximants proves the closed moving-cap sum-domain inclusion. The physical domain is bounded, so the original multiplication potential is bounded there and the same conclusion holds for its physical Hamiltonian form closure.

This controls the true full-Haar derivative and actual finite-angle numerator together; it does not substitute a zero-angle determinant. The remaining generic quantitative condition is a useful bound on the scalar allowance in (6). Compactness supplies none of the needed \(N,r\) scaling, and no transported coherent graph comparison is inferred from (6).

## Axial physical domain

Fix \(N\ge2\), \(r,b,\tau,m>0\). Write \(n=N-1\), \(d=N^2-1\), and \(d_F=N(N-1)\). In the physical Hilbert–Schmidt metric choose the ordered axial slice

\[
X_1=\operatorname{diag}(\lambda_1,\ldots,\lambda_N),\qquad
X_j=\operatorname{diag}(b_{1j},\ldots,b_{Nj})+Y_j,\quad 2\le j\le9,
\tag{7}
\]

where the diagonal tuples are traceless, \(Y_1=0\), and every \(Y_j\) is off diagonal. Set

\[
\mathcal B_{r,b}
=\{\lambda_{i+1}-\lambda_i>r,\ \max_i|b_i|<b\},
\qquad
\mathcal C_\tau=\{Y:\rho(Y)<\tau\},\qquad
\mathcal P=\mathcal B_{r,b}\times\mathcal C_\tau.
\tag{8}
\]

Here \(b_i\in\mathbb R^8\), and \(\rho\) is the actual simultaneous Gram norm of the eight fast matrices. The cap is a fixed bounded open subset of the real \(8d_F\)-dimensional axial fast space, invariant under the diagonal torus \(T\). Define the physical open invariant domain

\[
\Omega_{\rm ax}
=\{\operatorname{Ad}_g(D(B)+Y):g\in SU(N),\ (B,Y)\in\mathcal P\}.
\tag{9}
\]

Ordered simple eigenvalues of \(X_1\) give the exact associated-bundle description \(G\times_T\mathcal P\); no additional Weyl multiplicity remains after choosing this chamber. This domain is nonempty. Its conditions are defined by the ordered eigenspaces of \(X_1\) and are invariant under the full physical group.

It also supports nonzero physical core states. Multiply the invariant adjoint Fock vacuum by the invariant extension of a nonzero torus-invariant scalar bump compactly supported in \(\mathcal P\); compactness of the group preserves compact support.

Use the complete fermion module \(\mathcal F_N\), with representation \(R\). A physical singlet becomes a slice function obeying

\[
f(B,\operatorname{Ad}_tY)=R(t)f(B,Y),\qquad t\in T.
\tag{10}
\]

This includes the actual stabilizer conditions. It is not a pointwise torus singlet constraint at every \(Y\).

Let

\[
p(\lambda)=\prod_{i<j}(\lambda_j-\lambda_i)>0.
\tag{11}
\]

Weyl's ordinary change of variables for \(X_1\), with the remaining eight matrices transported by the same color frame, gives an exact constant \(c_W>0\) such that

\[
\|\Psi\|^2=c_W\int_{\mathcal P}p(\lambda)^2|f(B,Y)|^2\,dB\,dY,
\qquad
U\Psi=u=\sqrt{c_W}\,p f.
\tag{12}
\]

The value of \(c_W\) depends only on the chosen Haar and coordinate normalizations and disappears from every comparison after the isometry. The Jacobian is independent of \(b\) and \(Y\). This uses the actual full group and its actual torus stabilizer, rather than the partial graph coordinates of (1).

## Axial core and closure

At a fixed color frame, the tangent vectors to (7) are orthonormal ambient coordinate vectors. Orthogonal projection of the full physical gradient onto this linear slice therefore gives

\[
q_T[\Psi]\ge
\frac{c_W}{2N}\int_{\mathcal P}p^2
\left(|\nabla_B f|^2+|\nabla_Yf|^2\right)dB\,dY.
\tag{13}
\]

No angular fermion derivative is set equal to zero. The full kinetic energy bounds its slice projection below even when the omitted angular and slice coordinate columns are not orthogonal.

The Vandermonde \(p\) is harmonic on the traceless Cartan. Indeed, its ordinary Laplacian is an alternating polynomial of degree two less than the minimum degree of a nonzero alternating polynomial, hence vanishes. Translation invariance of \(p\) identifies that ordinary Laplacian with the traceless-Cartan Laplacian. Integration by parts on the physical compact core gives

\[
\frac{c_W}{2N}\int p^2
\left(|\nabla_B f|^2+|\nabla_Yf|^2\right)
=\frac1{2N}\int
\left(|\nabla_Bu|^2+|\nabla_Yu|^2\right).
\tag{14}
\]

Thus the exact fast and slow coefficients in this comparison are one.

For a smooth physical core state compactly supported in \(\Omega_{\rm ax}\), the slice support is compactly contained in \(\mathcal P\). This follows from compactness of the group, continuity of the ordered spectral data away from collisions, and the strict domain inequalities. Multiplication by \(p\) preserves compact smoothness on that support. Consequently \(u\in C_c^\infty(\mathcal P;\mathcal F_N)\) with the residual condition (10); its zero extension belongs to the actual base and fiber Dirichlet forms.

The unbounded axial spectrum does not obstruct closure at positive \(m\). Since the Yukawa operator is linear on a finite-dimensional matrix space, there is a finite \(c_{F,N}\) such that \(\|F(X)\|\le c_{F,N}|X|\). On the core,

\[
\boxed{
q_{H_{N,m}}[\Psi]+\frac{c_{F,N}^2}{Nm^2}\|\Psi\|^2
\ge q_T[\Psi]+\langle V_N\rangle_\Psi
+\frac{Nm^2}{4}\||X|\Psi\|^2.
}
\tag{15}
\]

This follows directly by completing the scalar square against half the original regulator. It is a coercivity statement for domain convergence. Its constant is not inserted into the heat allowance. Equivalence of the corresponding shifted form norms, followed by completion of the physical compact core, proves that (13)–(14) extend to the actual regulated physical Dirichlet domain. In particular \(U\Psi\) lies in the flat base-plus-fiber Dirichlet domain and has finite base regulator norm.

The same argument controls the positive axial oscillator potential used below because it is bounded above by \(V_N\), and it controls the multiplication \(F(D)\) because \(|D|\le|X|\). Thus the image belongs to the actual closed base-plus-fiber form sum, including these potentials, rather than only its kinetic domain. No boundedness of \(p\) on the full domain is needed. No analogous separate-integral assertion is made here for the massless supersymmetric form domain.

## Actual axial comparator

Set \(e_{ij}=\lambda_j-\lambda_i\) and \(\omega_{ij}=(e_{ij}^2+|b_i-b_j|^2)^{1/2}\). The terms of the bosonic potential involving direction one give the exact axial quadratic potential; all other commutator squares are nonnegative. Therefore

\[
V_N(D+Y)\ge V_{\rm ax}(B,Y)
=\frac N2\sum_{\text{real axial fast coordinates }\mu}
e_{\operatorname{root}(\mu)}^2\,y_\mu^2.
\tag{16}
\]

The fiber used here is \(Y_1=0\). It is not identified with the earlier moving normal fiber \(d_{ij}\cdot Y_{ij}=0\), and no frozen coherent graph operator is inserted.

The physical Yukawa splitting is exactly \(F(D+Y)=F(D)+F(Y)\). The standard full-Clifford Gram bound gives

\[
F(Y)\ge-C_Y,\qquad C_Y=16\sqrt2\,d\,\tau.
\tag{17}
\]

For completeness, the simultaneous Gram cap implies \(\|\sum_{j=2}^9(\operatorname{ad}_{Y_j})^2\|\le4\tau^2\) on Hilbert–Schmidt color space. The row norm of the eight Clifford matrices is \(\sqrt8\), so the full Hermitian one-particle Yukawa matrix has norm at most \(4\sqrt2\,\tau\). Its dimension is \(16d\), and the full-Clifford quadratic operator has norm one quarter of its trace norm. This gives (17) without replacing a many-body norm by a one-particle norm.

For each unordered root pair the axial bosonic ground energy is \(8e_{ij}\), while the actual diagonal Yukawa ground energy is \(-8\omega_{ij}\). Since \(\sum_i b_i=0\),

\[
8\sum_{i<j}(\omega_{ij}-e_{ij})
\le\frac4r\sum_{i<j}|b_i-b_j|^2
=\frac{4N}{r}\sum_i|b_i|^2
\le C_b,\qquad C_b=\frac{4N^2b^2}{r}.
\tag{18}
\]

Let \(h_B\) be the actual Dirichlet realization of \(-\Delta_Y/(2N)+V_{\rm ax}(B,Y)+F(D)\) on \(\mathcal C_\tau\), with the full fermion module. It has uniform lower bound \(-C_b\). Let \(A=-\Delta_{\mathcal B_{r,b}}^{\rm D}/(2N)\), acting trivially on the fixed fast fiber. On its natural closed form sum, (13)–(18) prove

\[
\boxed{
H_{N,m,\Omega_{\rm ax}}^{\rm sing}
\ \ge_U\
A+h_B+\frac{Nm^2}{2}|B|^2-C_Y.
}
\tag{19}
\]

The notation means an isometric form comparison with the domain inclusion already proved; it does not claim that the comparison operator preserves the physical residual subspace. Enlarge that subspace only after this comparison.

There are \(8d_F=16\binom N2\) real fast bosonic modes and the same number of complex fast fermionic modes. Dirichlet restriction decreases the fiber heat trace. Pairwise diagonal evaluation on the unrestricted oscillator space gives

\[
\operatorname{Tr}e^{-\beta h_B}
\le 2^{8n}e^{\beta C_b}
\prod_{i<j}
\left(\frac{1+e^{-\beta\omega_{ij}}}{1-e^{-\beta e_{ij}}}\right)^{16}
\le
2^{8n}e^{\beta C_b}
\coth(\beta r/2)^{8d_F}.
\tag{20}
\]

The first inequality has already bounded the vacuum defect by \(C_b\); the slow Cartan Clifford module contributes \(2^{8n}\). No upper fast-frequency bound is used.

## Finite trace and scope

Apply the checked direct bundle trace theorem with this fixed fiber and the ordinary base Dirichlet heat kernel. Its scalar diagonal is at most \((N/(2\pi\beta))^{9n/2}\). Equations (19)–(20) then give the actual finite physical inequality

\[
\boxed{
\operatorname{Tr}_{\rm sing,\Omega_{\rm ax}}e^{-\beta H_{N,m}}
\le
2^{8n}(\beta^2m^2)^{-9n/2}
\exp[\beta(C_b+C_Y)]
\coth(\beta r/2)^{8d_F},\qquad \beta,m>0.
}
\tag{21}
\]

This integrates the base regulator against the free diagonal on the whole traceless \(\mathbb R^{9n}\), enlarging the actual base domain in the upper-bound direction. No diagonalizing eigenvector of \(F(D)\) is differentiated.

The stated family lies far out in the regulated configuration space. Tracelessness and the adjacent gap imply

\[
\sum_i\lambda_i^2
=\frac1N\sum_{i<j}(\lambda_j-\lambda_i)^2
\ge\frac{r^2N(N^2-1)}{12}.
\tag{22}
\]

Keeping half the original base regulator for this lower bound and integrating the other half gives the additional estimate retaining mass suppression

\[
\boxed{
\operatorname{Tr}_{\rm sing,\Omega_{\rm ax}}e^{-\beta H_{N,m}}
\le
2^{8n}\left(\frac{\beta^2m^2}{2}\right)^{-9n/2}
\exp\left\{\beta(C_b+C_Y)
-\frac{\beta m^2r^2N^2(N^2-1)}{48}\right\}
\coth(\beta r/2)^{8d_F}.
}
\tag{23}
\]

One may take the minimum of (21) and (23). The right side of (23) by itself is smaller than that of (21) only when its extra negative exponent exceeds \((9n/2)\log2\).

With fixed \(b,L\) and \(\tau=L/\sqrt r\), the scalar allowance obeys

\[
\frac{C_b+C_Y}{N^2}
\le \frac{4b^2}{r}+\frac{16\sqrt2\,L}{\sqrt r},
\tag{24}
\]

and tends to zero with the gap. Equations (22)–(23), however, show mass energy of order \(m^2r^2N^4\) in the prescribed fixed-mass, rank-first order. This explicit finite local closure theorem neither covers the planar thermal region nor proves the global energy-density limit. A general sparse-graph closure and a controlled global cover remain separate tasks.

## Independent check

The threshold-domain and normalized-IMS proofs received separate checks. The [whole-note review](live-graph-closure-domain-review18.md) passed all 24 displays, including the full closed-form inclusion and the Clifford norm proof. A separate bundle-theorem reviewer passed (19)–(23), the unbounded-base closure, every heat factor, and the corrected comparison between the two mass estimates. No mathematical correction remains.
